import sys; sys.path.insert(0, '/tmp/claude-0/s/482643153806/scratchpad/gen')
from gen import Deck, E

class TestDeck(Deck):
    def rail(s, num=None, sm=False, q=False, lab='DAY 1 REVIEW'):
        cls = 'rail-num' if num and num[0] in 'QA' else 'rail-num sm'
        num = num or 'TEST'
        return (f'<div class="rail"></div>\n<p class="{cls}" lang="en">{num}</p>\n<p class="rail-lab" lang="en">{lab}</p>\n'
                f'<p class="rail-ja">{s.rail_ja}<br>{s.rail_en}</p>\n' + s.logo_tag())
    def cover(s, *a, **k):
        super().cover(*a, **k)
        sid, h = s.slides[-1]
        h = h.replace('<p class="cv-num" lang="en">08</p>', '<p class="cv-num sm" lang="en">TEST</p>').replace('<p class="cv-per" lang="en">PERIOD 8</p>', '<p class="cv-per" lang="en">DAY 1 REVIEW</p>')
        s.slides[-1] = (sid, h)
    def question(s, n, per, q, note):
        sid = f'p8-q{n:02d}'
        body = (s.head(f'問題 {n} ／ 10', f'Question {n} of 10') +
                f'\n<p class="qk">{per[0]}から ／ <span lang="en">From {per[1]}</span></p>\n'
                f'<div class="bigq"><p class="ja">{q[0]}</p><p class="en" lang="en">{q[1]}</p></div>\n'
                '<div class="think"><p class="think-k">30秒</p><div class="item"><p class="ja">考えてから、指名された人が口頭で答える。日本語でも英語でもよい</p>'
                '<p class="en" lang="en">Think, then answer aloud when called on. Japanese or English is fine.</p></div></div>')
        s.add(sid, s.sec(sid, body, note=note, rail=s.rail(f'Q{n}', lab=f'QUESTION {n}')))
    def answer(s, n, q, ans, src, note):
        sid = f'p8-a{n:02d}'
        a = '\n'.join(s.je(j, e) for j, e in ans)
        body = (s.head(f'問題 {n} の答え', f'Answer {n}') +
                f'\n<div class="aq"><p class="ja">{q[0]}</p><p class="en" lang="en">{q[1]}</p></div>\n'
                f'<div class="ans">\n{a}\n</div>\n' + s.src(src))
        s.add(sid, s.sec(sid, body, note=note, rail=s.rail(f'A{n}', lab=f'ANSWER {n}')))

d = TestDeck(8, '08 確認テスト（12/13 新任教育）', '17:40–18:00',
 '確認テスト｜新任教育 1日目 / Review Test | New-Hire Training, Day 1',
 '確認テスト', 'Review Test', '/_blob/13cf29ce8abd2ccea36e2643ff4aa25e')

d.section('表紙と、実施の方法')
d.cover('確認テスト ｜ 1日目のまとめ', 'Review Test | Day 1 Review', '確認テスト', 'Review Test',
 '第1〜7時限の要点を、自分の言葉で答える', 'Answer the Key Points of Periods 1–7 in Your Own Words',
 '17:40–18:00（20分）。用紙は配らない。スライドで1問ずつ出し、口頭で答えてもらう。17:40–17:56 問題と答え（10問、1問あたり約1分30秒）、17:56–17:57 まとめ、17:57–18:00 教育実施簿の記入。')
d.rows('p8-how', '実施の方法', 'How This Test Works', [
 ('スライドで1問ずつ出す。考える時間は30秒', 'One question at a time on the screen. You have 30 seconds to think.'),
 ('講師が指名する。口頭で答える。日本語でも英語でもよい', 'The instructor calls on someone. Answer aloud, in Japanese or English.'),
 ('評価するのは、結論よりも根拠（条文や理由）', 'We look at your reasons (the law or the rule), more than your conclusion.'),
 ('答えたあと、次のスライドで答えと根拠を確かめる', 'After each answer, the next slide shows the answer and the reason.'),
], '指導教育責任者の決定',
 '0–1分。全員が少なくとも1回は答えるように指名する。答えられなかった受講者には、答えのスライドを一緒に読んでもらう。得点を記録するか、記録するならどの様式に書くかは指導教育責任者が決める（[要確認]）。途中から参加した受講者には、受けた時限の問題を当てる。')

# (時限, 問題, 答え, ソース, ノート)
ITEMS = [
 (('第1時限','Period 1'),
  ('警備業法第2条第1項は、警備業務を4つに分けている。私たちの業務は第何号か', 'Article 2 of the Security Business Act divides security work into four types. Which number is our work?'),
  [('第1号（施設）。事務所などの施設で警備する','No. 1 (facilities): security work at offices and other facilities.')],
  '警備業法 第2条第1項', '第2号は雑踏・交通、第3号は運搬、第4号は身辺。'),
 (('第1時限','Period 1'),
  ('来訪者に「あの人の鞄を調べて」と頼まれた。相手に鞄を開けさせることができるか。根拠の条文は', 'A visitor asks you to check another person’s bag. Can you make that person open it? Which article?'),
  [('できない。警備員に特別な権限はない（警備業法第15条）','No. Guards have no special powers (Art. 15).'),
   ('協力をお願いすることはできる。見せるかどうかは相手が決める','You may ask. The other person decides whether to show it.')],
  '警備業法 第15条。警察庁「警備業法等の解釈運用基準について」第14',
  '第1時限の TTX「鞄の中を見てくれ」と同じ論点。疑うべき具体的な理由なく携帯品の提出を求めることは、第15条違反の例に挙がっている（解釈運用基準 第14 2）。'),
 (('第2時限','Period 2'),
  ('現行犯人の逮捕。①誰ができるか　②義務か　③逮捕したら何をするか', 'Arrest of a person caught in the act: (1) Who may do it? (2) Is it a duty? (3) What must you do after?'),
  [('①誰でもできる（刑事訴訟法第213条）　②義務ではない','(1) Anyone may (Art. 213). (2) It is not a duty.'),
   ('③直ちに警察官に引き渡す（第214条）','(3) Hand the person over to the police at once (Art. 214).')],
  '刑事訴訟法 第213条・第214条',
  '逮捕したあと、長時間にわたり所持品や身元を調べることは、警備業法第15条違反の例に挙がっている（解釈運用基準 第14 2）。'),
 (('第2時限','Period 2'),
  ('施設の中で物を拾った人は、その物を誰に、いつまでに渡すか', 'A person finds an item inside a facility. Who do they give it to, and by when?'),
  [('施設占有者に、速やかに渡す（遺失物法第4条第2項）','To the facility occupant, promptly (Lost Property Act, Art. 4).'),
   ('24時間以内に渡さないと、報労金などの権利を失う（第34条第3号）','If not within 24 hours, the finder loses rights such as the reward (Art. 34).')],
  '遺失物法 第4条第2項・第34条第3号',
  '遺失物を警備員が受け取るときの立場（拾得者か、施設占有者の側か）は、第2時限で [要確認] とした。'),
 (('第3時限','Period 3'),
  ('コーポレートセキュリティで大事にする3つを、英語で言う', 'Say, in English, the three things corporate security protects.'),
  [('People / Asset / Reputation','People, Assets and Reputation.'),
   ('来訪者は、警備員の対応を企業の対応として見る','Visitors see a guard’s response as the company’s response.')],
  '社内の定義（指導教育責任者、2026年12月12日）',
  'コーポレートセキュリティは、ビルの共用部ではなく専有部の警備。企業のビジネスを守る。'),
 (('第4時限','Period 4'),
  ('夜、記者から電話で「今日、救急車で運ばれたのは誰か」と聞かれた。何と答え、そのあと何をするか', 'At night a reporter calls: “Who was taken away by ambulance today?” What do you say, and what do you do next?'),
  [('答えない。「この場ではお答えできません。担当からご連絡します」','Do not answer: “I can’t answer here. The person in charge will contact you.”'),
   ('依頼者の担当窓口に回す。相手の名前・所属・連絡先・用件・日時を記録し、上長に報告する','Pass it to the client’s contact. Record name, organization, contact details, request and time. Report to your supervisor.')],
  '個人情報の保護に関する法律 第2条第1項・第3項',
  '誰が運ばれたかは個人情報、病歴は要配慮個人情報（個人情報保護法第2条第3項）。'),
 (('第4時限','Period 4'),
  ('守秘の根拠は、警備業法の条文か、契約か', 'Is the duty to keep secrets based on the Security Business Act or on a contract?'),
  [('契約。警備業法には守秘義務の条文がない','A contract. The Security Business Act has no article on keeping secrets.'),
   ('自分が署名した書面で、何が秘密か・誰に・いつまで・違反したら、の4点を確かめる','Check four points in what you signed: what is secret, to whom, for how long, and what happens if you break it.')],
  '警備業法（守秘義務の条文がないことを全文で確認）',
  '社内の書面の名前や条項には触れない。各自が署名した書面で確かめるよう伝える。'),
 (('第5時限','Period 5'),
  ('「社員だ」「警察だ」と名乗る人を、名乗りだけで通してよいか', 'Someone says, “I’m an employee” or “I’m the police.” Do you let them in on their word alone?'),
  [('通さない。名乗っただけで本人として扱わない','No. Saying who you are is not proof.'),
   ('身分証の確認などを徹底する。手順は、契約内容とそれに基づく Site SOP に従う','Check ID. The steps follow the contract and the Site SOP.')],
  '指導教育責任者の決定（2026年12月12日）。契約内容とそれに基づく Site SOP',
  '第5時限の TTX「予定にない点検業者」と同じ論点。'),
 (('第6時限','Period 6'),
  ('帰るよう求めても帰らず、大声を出す人がいる。①してはいけない対応を1つ　②身の危険を感じたらどうするか', 'A person will not leave and is shouting. (1) Name one thing you must not do. (2) What do you do if you feel in danger?'),
  [('①怒鳴り返す、威圧する、長時間説教する、始末書を求める（警備業法第15条）','(1) Shouting back, intimidating, lecturing at length, or demanding a written apology (Art. 15).'),
   ('②その場を離れて安全を確保する。通報は原則上長に上げる','(2) Step away and stay safe. Report to your supervisor first.')],
  '警備業法 第15条。警察庁「警備業法等の解釈運用基準について」第14',
  '一人勤務・夜勤などで上長にすぐ連絡がつかないときは、自分で110番するなどの判断が必要になりうる（ケースバイケース）。'),
 (('第7時限','Period 7'),
  ('持ち主の分からない紙袋がある。爆発物の場合の三原則と、110番で伝える事項を3つ言う', 'There is a paper bag with no owner. Say the three rules for explosives, and three facts to tell 110.'),
  [('さわるな・ふむな・けとばすな（sawaruna, fumuna, ketobasuna）','Do not touch, step on, or kick it.'),
   ('種類・色・模様・形・大きさ・置いてある場所・見つけた時間','Type, color, pattern, shape, size, where it is, and when you found it.')],
  '警視庁「警備に伴うお願い」（2025年8月20日更新）',
  '化学剤等の場合は「さわるな・かぐな・うごかすな」。誰が110番し、避難を誰が判断するかは、契約内容とそれに基づく Site SOP による。'),
]
d.section('問題と答え（1問ずつ）')
for i, (per, q, ans, src, note) in enumerate(ITEMS, 1):
    t = 1 + (i-1)*1.5
    d.question(i, per, q, f'{t:g}–{t+0.75:g}分。読み上げて30秒待ち、指名する。')
    d.answer(i, q, ans, src, f'{t+0.75:g}–{t+1.5:g}分。{note}')

d.section('1日目のまとめとソース')
d.summary([
 ('警備員に特別な権限はない。権限の範囲で、威圧せずに動く（第1・2時限）', 'Guards have no special powers. Act within your limits, without intimidating anyone (Periods 1–2).'),
 ('コーポレートセキュリティは専有部の警備。People / Asset / Reputation を守る（第3・4時限）', 'Corporate security protects People, Assets and Reputation in the company’s own space (Periods 3–4).'),
 ('名乗りだけで判断しない。不審物には触らない。記録して報告する（第5〜7時限）', 'Do not decide on someone’s word alone. Do not touch suspicious objects. Record and report (Periods 5–7).'),
], ('このあと','NEXT'), '教育実施簿の記入（17:57–18:00）。次回はコースの2日目',
 'Fill in the training record (17:57–18:00). Next: Day 2 of the course.',
 '16–17分。教育実施簿の様式と記入の方法は指導教育責任者の指示による。')
d.sources([
 ('警備業法　第2条第1項、第15条', 'Security Business Act'),
 ('警察庁「警備業法等の解釈運用基準について」（2024年6月27日）第14', 'National Police Agency, Interpretation and Operation Standards, Section 14'),
 ('刑事訴訟法　第213条、第214条 ／ 遺失物法　第4条第2項、第34条第3号', 'Code of Criminal Procedure; Lost Property Act'),
 ('個人情報の保護に関する法律　第2条第1項・第3項', 'Act on the Protection of Personal Information'),
 ('警視庁「警備に伴うお願い」（2025年8月20日更新）', 'Tokyo Metropolitan Police Department, Security Requests'),
 ('社内の定義・指導教育責任者の決定（2026年12月12日）', 'Company definitions and decisions by the training manager'),
])
print(d.write('/tmp/claude-0/s/482643153806/scratchpad/p8', '/tmp/claude-0/s/482643153806/scratchpad/gen/deck8.css', '2026-12-12T14:00:22Z'))
