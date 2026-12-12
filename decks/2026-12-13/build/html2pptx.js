// Slides（project/ フォルダ）の HTML をブラウザで描画し、位置そのままに PPTX へ変換する
// 使い方: node html2pptx.js <deckフォルダ> <出力.pptx> <logo.png>
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const pptxgen = require('pptxgenjs');

const [deckDir, outFile, logoFile] = process.argv.slice(2);
const deck = JSON.parse(fs.readFileSync(path.join(deckDir, 'deck.json'), 'utf8'));
const css = fs.readFileSync(path.join(deckDir, 'deck.css'), 'utf8');
const PX = 144; // 1920px = 13.333in
const FJA = 'Yu Gothic', FEN = 'Calibri', FNUM = 'Arial Narrow';

const slidesHtml = deck.order.map(id => fs.readFileSync(path.join(deckDir, 'slides', id + '.html'), 'utf8')
  .replace(/src="\/_blob\/[0-9a-f]+"/g, `src="file://${logoFile}"`));
const links = Object.values(deck.faces || {}).filter(f => f.href).map(f => `<link rel="stylesheet" href="${f.href}">`).join('');
const page = `<!DOCTYPE html><html><head><meta charset="utf-8">${links}<style>
body{margin:0} ${css}
section{width:1920px;height:1080px;position:relative;overflow:hidden;margin:0 0 40px}
aside{display:none} p,h1,h2,h3{margin:0}
</style></head><body>${slidesHtml.join('\n')}</body></html>`;

function hex(c) {
  const m = c.match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
  if (!m) return null;
  const a = m[4] === undefined ? 1 : +m[4];
  if (a === 0) return null;
  return { hex: [m[1], m[2], m[3]].map(v => (+v).toString(16).padStart(2, '0')).join('').toUpperCase(), a };
}

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const tmp = path.join(path.dirname(outFile), '_render.html');
  fs.writeFileSync(tmp, page);
  await p.goto('file://' + tmp);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
  const fams = await p.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family)); if (!fams.length) console.warn('web fonts not loaded');
  const data = await p.evaluate(() => {
    const out = [];
    for (const sec of document.querySelectorAll('section')) {
      const o = sec.getBoundingClientRect();
      const box = el => { const r = el.getBoundingClientRect(); return { x: r.left - o.left, y: r.top - o.top, w: r.width, h: r.height }; };
      const items = [];
      const scs = getComputedStyle(sec);
      const walk = el => {
        for (const c of el.children) {
          if (c.tagName === 'ASIDE') continue;
          const cs = getComputedStyle(c);
          if (cs.display === 'none') continue;
          if (c.tagName === 'IMG') { items.push({ t: 'img', ...box(c) }); continue; }
          if (c.tagName === 'DIV') {
            const bx = box(c);
            items.push({ t: 'rect', ...bx, bg: cs.backgroundColor,
              bl: [parseFloat(cs.borderLeftWidth), cs.borderLeftColor, cs.borderLeftStyle],
              bt: [parseFloat(cs.borderTopWidth), cs.borderTopColor, cs.borderTopStyle],
              bb: [parseFloat(cs.borderBottomWidth), cs.borderBottomColor, cs.borderBottomStyle],
              br: [parseFloat(cs.borderRightWidth), cs.borderRightColor, cs.borderRightStyle] });
            walk(c); continue;
          }
          if (/^(P|H1|H2|H3)$/.test(c.tagName)) {
            const runs = [];
            const add = (node, st) => {
              for (const n of node.childNodes) {
                if (n.nodeType === 3) { if (n.textContent.replace(/\s+/g, '')) runs.push({ text: n.textContent.replace(/\s*\n\s*/g, ''), st }); }
                else if (n.tagName === 'BR') runs.push({ br: true });
                else if (n.nodeType === 1) { const s = getComputedStyle(n); add(n, { size: parseFloat(s.fontSize), color: s.color, weight: +s.fontWeight, fam: s.fontFamily, en: n.classList.contains('en') }); }
              }
            };
            const st = { size: parseFloat(cs.fontSize), color: cs.color, weight: +cs.fontWeight, fam: cs.fontFamily, en: c.classList.contains('en') };
            add(c, st);
            const pg = c.classList.contains('pg');
            items.push({ t: 'text', ...box(c), runs, pg, st, lh: parseFloat(cs.lineHeight) || parseFloat(cs.fontSize) * 1.2,
              align: cs.textAlign, ls: parseFloat(cs.letterSpacing) || 0, nowrap: cs.whiteSpace === 'nowrap', bg: cs.backgroundColor });
          }
        }
      };
      walk(sec);
      const aside = sec.querySelector('aside');
      out.push({ id: sec.id, bg: scs.backgroundColor, items, note: aside ? aside.textContent : '' });
    }
    return out;
  });
  await b.close();
  fs.unlinkSync(tmp);

  const pres = new pptxgen();
  pres.layout = 'LAYOUT_WIDE';
  pres.title = deck.title;
  pres.theme = { headFontFace: FJA, bodyFontFace: FJA };
  const startOf = {};
  for (const s of Object.values(deck.sections || {})) startOf[s.start] = s.description;
  let secTitle = null;
  data.forEach((s, i) => {
    if (startOf[s.id]) { secTitle = startOf[s.id]; pres.addSection({ title: secTitle }); }
    const sl = pres.addSlide(secTitle ? { sectionTitle: secTitle } : {});
    const bg = hex(s.bg); if (bg) sl.background = { color: bg.hex };
    const I = v => +(v / PX).toFixed(4);
    for (const it of s.items) {
      if (it.t === 'rect') {
        const f = hex(it.bg);
        if (f && it.w > 0 && it.h > 0) sl.addShape(pres.shapes.RECTANGLE, { x: I(it.x), y: I(it.y), w: I(it.w), h: I(it.h), fill: { color: f.hex, transparency: Math.round((1 - f.a) * 100) }, line: { type: 'none' } });
        const side = (b, x, y, w, h) => { if (b[0] >= 1 && b[2] !== 'none') { const c = hex(b[1]); if (c) sl.addShape(pres.shapes.RECTANGLE, { x: I(x), y: I(y), w: I(w), h: I(h), fill: { color: c.hex }, line: { type: 'none' } }); } };
        side(it.bl, it.x, it.y, it.bl[0], it.h);
        side(it.br, it.x + it.w - it.br[0], it.y, it.br[0], it.h);
        side(it.bt, it.x, it.y, it.w, it.bt[0]);
        side(it.bb, it.x, it.y + it.h - it.bb[0], it.w, it.bb[0]);
      } else if (it.t === 'img') {
        // ロゴ：縦横比を保ったまま枠に収める（object-fit: contain）
        const ar = 1018 / 961; let w = it.w, h = it.w / ar; if (h > it.h) { h = it.h; w = h * ar; }
        sl.addImage({ path: logoFile, x: I(it.x + (it.w - w) / 2), y: I(it.y + (it.h - h) / 2), w: I(w), h: I(h), altText: 'VRMのロゴ' });
      } else if (it.t === 'text') {
        let runs = it.runs;
        if (it.pg) runs = [{ text: String(i + 1), st: null }];
        if (!runs.length) continue;
        const base = it.st;
        const arr = [];
        runs.forEach((r, k) => {
          if (r.br) { if (arr.length) arr[arr.length - 1].options.breakLine = true; return; }
          const st = r.st || base;
          const num = /Oswald/.test(st.fam);
          const c = hex(st.color);
          arr.push({ text: r.text, options: { fontFace: num ? FNUM : (st.en ? FEN : FJA), fontSize: +(st.size * 0.5 * (num ? 0.88 : 0.96)).toFixed(1),
            bold: st.weight >= 600, color: c ? c.hex : '1E2A36', charSpacing: it.ls ? +(it.ls * 0.5).toFixed(1) : undefined } });
        });
        const single = /Oswald/.test(base.fam) || it.nowrap || it.pg || it.h <= it.lh * 1.5;
        const w = single ? it.w + 40 : it.w * 1.03 + 4;
        const x = it.align === 'right' ? it.x + it.w - w : it.x;
        sl.addText(arr, { x: I(x), y: I(it.y), w: I(w), h: I(it.h + 2), margin: 0, valign: 'top', isTextBox: true,
          align: it.align === 'right' ? 'right' : (it.align === 'center' ? 'center' : 'left'),
          lineSpacing: +(it.lh * 0.5).toFixed(1), wrap: !single, fit: 'none' });
      }
    }
    if (s.note) sl.addNotes(s.note);
  });
  await pres.writeFile({ fileName: outFile });
  console.log(outFile, data.length, 'slides');
})();
