'use strict';
// Day 3（別講習）は Day 1-2 とは受講者も講師も別。内容が重複しないので、
// 既存の時限モジュールをそのまま素材として使い、表紙・フッタ・締めだけ差し替える。
const { META_JA3, META_EN3, slot3 } = require('../common');

module.exports = function adapt(base, n, o) {
  let slides = base.slides.map((s) => {
    if (s.type === 'title') {
      return Object.assign({}, s, {
        kicker: `第${n}時限　${slot3(n)}`, kickerEn: `Period ${n}`,
        metaJa: META_JA3, metaEn: META_EN3,
        titleJa: o.titleJa || s.titleJa,
        titleEn: o.titleEn || s.titleEn,
      });
    }
    if (s.type === 'close') {
      return Object.assign({}, s, {
        titleJa: `第${n}時限 まとめ`, titleEn: `Period ${n} — Summary`,
        rows: o.rows || s.rows,
        next: o.next, nextEn: o.nextEn,
      });
    }
    return s;
  });
  if (o.drop) slides = slides.filter((s) => !o.drop(s));
  return {
    file: o.file,
    footJa: `第${n}時限｜${o.footJa}`,
    footEn: `Period ${n} | ${o.footEn}`,
    slides,
  };
};
