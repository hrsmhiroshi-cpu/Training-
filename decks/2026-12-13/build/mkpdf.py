import sys, re; sys.path.insert(0, '/tmp/claude-0/s/482643153806/scratchpad/gen')
import p8
out = sys.argv[1]
CSS = '''
@page { size: A4; margin: 14mm 16mm; }
body { font-family: 'IPAPGothic','IPAGothic',sans-serif; color:#1a2733; font-size:10.5pt; line-height:1.5; }
h1 { font-size:16pt; color:#093259; margin:0 0 2mm; border-bottom:2.5pt solid #12B198; padding-bottom:2mm; }
.sub { font-size:9pt; color:#4A5568; margin:0 0 4mm; }
.meta { display:flex; gap:8mm; font-size:10pt; margin:3mm 0 3mm; }
.meta span { flex:1; border-bottom:0.6pt solid #333; padding-bottom:1mm; }
.guide { background:#EEF4F7; padding:2.5mm 4mm; font-size:9.5pt; margin-bottom:4mm; }
.guide p { margin:0.5mm 0; } .en { color:#4A5568; font-size:9pt; }
.q { margin:0 0 3mm; page-break-inside:avoid; }
.q .h { display:flex; gap:3mm; } .q .n { font-weight:700; color:#0D8A76; width:10mm; flex:none; }
.q p { margin:0; }
.line { border-bottom:0.6pt solid #999; height:7.5mm; margin-left:13mm; }
.a { margin:0 0 3.5mm; page-break-inside:avoid; }
.a .ja { margin:0.6mm 0 0 13mm; } .a .en { margin:0 0 0 13mm; }
.src { font-size:8pt; color:#4A5568; margin:0.5mm 0 0 13mm; }
.foot { font-size:8pt; color:#4A5568; margin-top:4mm; border-top:0.5pt solid #ccc; padding-top:1.5mm; }
'''
def strip(t): return re.sub(r'<[^>]+>', '', t)
head = '<p class="sub">2026年12月13日　新任教育（1日目）　17:40–18:00 ／ December 13, 2026 — New-Hire Training, Day 1</p>'
qs = ''.join(f'<div class="q"><div class="h"><p class="n">Q{i+1}</p><div><p>{j}</p><p class="en">{e}</p></div></div><div class="line"></div><div class="line"></div><div class="line"></div></div>' for i,(j,e) in enumerate(p8.Q))
test = f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1>確認テスト ／ Review Test</h1>{head}
<div class="meta"><span>氏名 / Name：</span><span>受講日 / Date：</span><span>得点 / Score：　　／10</span></div>
<div class="guide"><p>答えは日本語でも英語でもよい。短い答えでよい。評価するのは、結論よりも根拠（条文や理由）。</p>
<p class="en">Answer in Japanese or English. Short answers are fine. We assess your reasons (the law or the rule), more than your conclusion.</p></div>
{qs}</body></html>'''
ans = ''
for items, src in p8.ANS:
    for d in items:
        body = ''.join(f'<p class="ja">{j}</p><p class="en">{e}</p>' for j,e in d['a'])
        ans += f'<div class="a"><div class="h" style="display:flex;gap:3mm"><p class="n" style="font-weight:700;color:#0D8A76;width:10mm;margin:0">{d["num"]}</p><p style="margin:0;font-weight:700">{strip(d["q"])}</p></div>{body}</div>'
    ans += f'<p class="src">ソース：{src}</p><div style="height:3mm"></div>'
key = f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1>確認テスト　解答と解説（講師用） ／ Answer Key (for instructors)</h1>{head}
<div class="guide"><p>解答例は講師確認用の案。1問1点。根拠が合っていれば、言い回しは問わない。合否の基準は指導教育責任者が決める［要確認］。</p>
<p class="en">Draft answers for the instructor. 1 point each. Accept any wording if the reason is right.</p></div>
{ans}<p class="foot">TTX・設問の場面は架空。英訳は公式訳ではない。</p></body></html>'''
for name, h in (('test', test), ('key', key)):
    open(f'{out}/{name}.html','w').write(h)
print('ok')
