import json, os, html
DATE_JA = '2026年12月20日　現任教育'
DATE_EN = 'December 20, 2026 — In-Service Training'
E = html.escape
def T(s):  # allow <b>, <br>, <span> already in text; escape nothing else-sensitive except &
    return s
class Deck:
    def __init__(s, n, title, time, foot, rail_ja, rail_en, logo):
        s.n, s.title, s.time, s.foot, s.logo = n, title, time, foot, logo
        s.rail_ja, s.rail_en = rail_ja, rail_en
        s.slides = []; s.sections = {}
    def section(s, desc): s._sec = desc
    def add(s, sid, html_):
        if getattr(s, '_sec', None):
            s.sections[f's{len(s.sections)+1}'] = {'description': s._sec, 'start': sid}; s._sec = None
        s.slides.append((sid, html_))
    def logo_tag(s): return f'<img class="logo" src="{s.logo}" alt="VRMのロゴ">'
    def rail(s, num=None, sm=False, q=False):
        num = num or f'{s.n:02d}'
        r = f'<div class="rail"></div>\n<p class="rail-num{" sm" if sm else ""}" lang="en">{num}</p>\n<p class="rail-lab" lang="en">PERIOD {s.n}</p>\n<p class="rail-ja">{s.rail_ja}<br>{s.rail_en}</p>\n'
        if q: r += '<p class="rail-q">どう動きますか？</p>\n<p class="rail-q-en" lang="en">What do you do?</p>\n'
        return r + s.logo_tag()
    def footer(s): return f'<div class="foot"><p class="fl">{s.foot}</p><p class="pg"></p></div>'
    def sec(s, sid, body, cls='dc', note=None, rail=None):
        a = f'\n<aside>{E(note)}</aside>' if note else ''
        return f'<section id="{sid}" class="{cls}" lang="ja">\n{rail or s.rail()}\n{body}\n{s.footer()}{a}\n</section>\n'
    @staticmethod
    def je(ja, en, cls='item'):
        return f'<div class="{cls}"><p class="ja">{ja}</p><p class="en" lang="en">{en}</p></div>'
    def head(s, t, ten, kicker=None, row=False):
        k = f'<p class="kicker">{kicker}</p>\n' if kicker else ''
        if row: return f'<div class="head-row">\n<p class="t">{t}</p>\n<p class="t-en" lang="en">{ten}</p>\n</div>'
        return f'<div class="head">\n{k}<p class="t">{t}</p>\n<p class="t-en" lang="en">{ten}</p>\n</div>'
    def sop(s, ja, en):
        return f'<div class="sop">\n<p class="sop-label">Site SOP優先</p>\n<div class="sop-txt"><p class="ja">{ja}</p><p class="en" lang="en">{en}</p></div>\n</div>'
    def src(s, t): return f'<p class="src">ソース：{t}</p>'
    # ---- slide kinds ----
    def cover(s, eb, eb_en, t, t_en, sub, sub_en, note, sm=False):
        sid = f'p{s.n}-cover'
        h = f'''<section id="{sid}" class="dc cover" lang="ja">
<div class="cv-rail"></div>
<p class="cv-num" lang="en">{s.n:02d}</p>
<p class="cv-per" lang="en">PERIOD {s.n}</p>
<p class="cv-time">{s.time}</p>
<p class="cv-date">{DATE_JA}</p>
<p class="cv-date-en" lang="en">{DATE_EN}</p>
{s.logo_tag()}
<p class="eyebrow">{eb}</p>
<p class="eyebrow-en" lang="en">{eb_en}</p>
<p class="cv-t{' sm' if sm else ''}">{t}</p>
<p class="cv-t2" lang="en">{t_en}</p>
<p class="cv-sub">{sub}</p>
<p class="cv-en" lang="en">{sub_en}</p>
<aside>{E(note)}</aside>
</section>
'''
        s.add(sid, h); s.cover_id = sid
    def goals(s, goals, scope_title, scope, note):
        sid = f'p{s.n}-goals'
        g = '\n'.join(f'<div class="goal"><div class="blk"></div>{s.je(j,e)}</div>' for j,e in goals)
        sc = '\n'.join(f'<div class="scope-row"><p class="scope-k">{k}</p><p class="ja">{j} <span class="en" lang="en">／ {e}</span></p></div>' for k,j,e in scope)
        body = s.head('この時限で身につくこと','What You’ll Learn') + f'\n<div class="goals">\n{g}\n</div>\n<div class="scope">\n<p class="kicker">{scope_title}</p>\n{sc}\n</div>'
        s.add(sid, s.sec(sid, body, note=note))
    def cards(s, sid, t, ten, cards, src, note, sop=None, kicker=None, law=None, tight=False, three=False, after=None):
        cs = []
        for c in cards:
            items = '\n'.join(s.je(j,e) for j,e in c['items'])
            num = f'<p class="num" lang="en">{c["num"]}</p>' if c.get('num') else ''
            cs.append(f'<div class="card{" one" if len(c["items"])==1 else ""}">\n<div class="card-top">{num}<div class="card-hs"><h3 class="card-h">{c["h"]}</h3><p class="card-h-en" lang="en">{c["hen"]}</p></div></div>\n{items}\n</div>')
        lw = ''
        if law: lw = f'\n<div class="law">\n<p class="law-tag">{law[0]}</p>\n<p class="ja">{law[1]}</p>\n<p class="en" lang="en">{law[2]}</p>\n</div>'
        body = s.head(t, ten, kicker) + lw + f'\n<div class="cards{" three" if three else ""}">\n' + '\n'.join(cs) + '\n</div>'
        if after: body += '\n' + after
        if sop: body += '\n' + s.sop(*sop)
        body += '\n' + s.src(src)
        s.add(sid, s.sec(sid, body, cls='dc tight' if tight else 'dc', note=note))
    def rows(s, sid, t, ten, rows, src, note, sop=None, kicker=None, law=None, tight=True, nums=True, after=None):
        rs = '\n'.join(f'<div class="row">{f"<p class=\"num\" lang=\"en\">{i+1:02d}</p>" if nums else ""}<div class="row-t"><p class="ja">{j}</p><p class="en" lang="en">{e}</p></div></div>' for i,(j,e) in enumerate(rows))
        lw = ''
        if law: lw = f'\n<div class="law">\n<p class="law-tag">{law[0]}</p>\n<p class="ja">{law[1]}</p>\n<p class="en" lang="en">{law[2]}</p>\n</div>'
        body = s.head(t, ten, kicker) + lw + f'\n<div class="rows">\n{rs}\n</div>'
        if after: body += '\n' + after
        if sop: body += '\n' + s.sop(*sop)
        body += '\n' + s.src(src)
        s.add(sid, s.sec(sid, body, cls='dc tight' if tight else 'dc', note=note))
    def ttx(s, t, ten, scn, scn_en, qs, note):
        sid = f'p{s.n}-ttx'
        q = '\n'.join(f'<div class="q"><p class="qn" lang="en">{i+1:02d}</p><div class="qt"><p class="ja">{j}</p><p class="en" lang="en">{e}</p></div></div>' for i,(j,e) in enumerate(qs))
        body = s.head(t, ten, row=True) + f'''
<div class="ttx-row">
<div class="scn">
<p class="tag">シナリオ（架空） / Scenario (fictional)</p>
<p class="ja">{scn}</p>
<p class="en" lang="en">{scn_en}</p>
</div>
<div class="qs">
{q}
</div>
</div>
''' + s.src('架空シナリオ（実在の事案ではない）／ Source: fictional scenario')
        s.add(sid, s.sec(sid, body, note=note, rail=s.rail('TTX', q=True)))
        s.ttx_title = t
    def debrief(s, part, items, src, note, final=None):
        sid = f'p{s.n}-debrief' + ('' if part == 1 else str(part))
        rs = []
        for d in items:
            a = '\n'.join(f'<p class="ja">{j}</p>\n<p class="en" lang="en">{e}</p>' for j,e in d['a'])
            rs.append(f'<div class="dq"><p class="num" lang="en">{d["num"]}</p><div class="dq-a">\n<p class="dq-q">{d["q"]}</p>\n{a}\n</div></div>')
        body = s.head(f'DEBRIEF {"①②③"[part-1]}　{s.ttx_title}', f'Debrief {part}', row=True) + '\n<div class="rows">\n' + '\n'.join(rs) + '\n</div>'
        if final: body += f'\n<div class="final">\n<p class="final-label">どう動きますか？</p>\n{s.je(*final)}\n</div>'
        body += '\n' + s.src(src)
        s.add(sid, s.sec(sid, body, cls='dc tight', note=note, rail=s.rail('DEBRIEF', sm=True)))
    def summary(s, points, nxt_k, nxt, nxt_en, note):
        sid = f'p{s.n}-summary'
        g = '\n'.join(f'<div class="goal"><div class="blk"></div>{s.je(j,e)}</div>' for j,e in points)
        body = s.head('まとめ','Summary') + f'\n<div class="sum">\n{g}\n</div>\n<div class="bridge">\n<div class="bridge-label"><p class="bridge-k">{nxt_k[0]}</p><p class="bridge-k2" lang="en">{nxt_k[1]}</p></div>\n{s.je(nxt, nxt_en)}\n</div>'
        s.add(sid, s.sec(sid, body, note=note))
    def sources(s, items):
        sid = f'p{s.n}-sources'
        body = s.head('ソース一覧','Source List') + '\n<div class="srcl">\n' + '\n'.join(s.je(j,e) for j,e in items) + '\n</div>'
        s.add(sid, s.sec(sid, body))
    def write(s, root, css_src, now):
        os.makedirs(f'{root}/project/slides', exist_ok=True)
        for sid, h in s.slides:
            open(f'{root}/project/slides/{sid}.html','w').write(h)
        open(f'{root}/project/deck.css','w').write(open(css_src).read())
        d = {"v":5,"createdOnFiles":{"v":1,"at":now},"lists":"css","format":{"v":1,"shared":["project/deck.css"]},
             "title":s.title,"order":[i for i,_ in s.slides],"cover":s.cover_id,"sections":s.sections,
             "faces":{"zen-kaku-gothic-new":{"family":"Zen Kaku Gothic New","href":"https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap"},"oswald":{"family":"Oswald","href":"https://fonts.googleapis.com/css2?family=Oswald:wght@400..700&display=swap"}},"designSystems":[]}
        json.dump(d, open(f'{root}/project/deck.json','w'), ensure_ascii=False, separators=(',',':'))
        return [i for i,_ in s.slides]

def note_html(label, ja, en):
    return f'<div class="note"><p class="note-label">{label}</p><div class="item"><p class="ja">{ja}</p><p class="en" lang="en">{en}</p></div></div>'
