import sys; sys.path.insert(0, '/tmp/claude-0/s/482643153806/scratchpad/gen')
from gen import Deck, E

ANS = []
class TestDeck(Deck):
    def rail(s, num=None, sm=False, q=False):
        num = num or 'TEST'
        return (f'<div class="rail"></div>\n<p class="rail-num sm" lang="en">{num}</p>\n<p class="rail-lab" lang="en">DAY 1 REVIEW</p>\n'
                f'<p class="rail-ja">{s.rail_ja}<br>{s.rail_en}</p>\n' + s.logo_tag())
    def cover(s, *a, **k):
        super().cover(*a, **k)
        sid, h = s.slides[-1]
        h = h.replace('<p class="cv-num" lang="en">08</p>', '<p class="cv-num sm" lang="en">TEST</p>').replace('<p class="cv-per" lang="en">PERIOD 8</p>', '<p class="cv-per" lang="en">DAY 1 REVIEW</p>')
        s.slides[-1] = (sid, h)
    def questions(s, sid, t, ten, qs, start, note):
        rs = '\n'.join(f'<div class="row"><p class="num q" lang="en">Q{start+i}</p><div class="row-t"><p class="ja">{j}</p><p class="en" lang="en">{e}</p></div></div>' for i,(j,e) in enumerate(qs))
        body = s.head(t, ten) + f'\n<div class="rows">\n{rs}\n</div>\n' + s.src('第1〜7時限の本文（各時限のソース一覧を参照）')
        s.add(sid, s.sec(sid, body, cls='dc', note=note))
    def answers(s, sid, part, items, src, note):
        ANS.append((items, src))
        rs = []
        for d in items:
            a = '\n'.join(f'<p class="ja">{j}</p>\n<p class="en" lang="en">{e}</p>' for j,e in d['a'])
            rs.append(f'<div class="dq"><p class="num q" lang="en">{d["num"]}</p><div class="dq-a">\n<p class="dq-q">{d["q"]}</p>\n{a}\n</div></div>')
        body = s.head(f'解答と解説 {"①②③④⑤"[part-1]}', f'Answers {part}', row=True) + '\n<div class="rows">\n' + '\n'.join(rs) + '\n</div>\n' + s.src(src)
        s.add(sid, s.sec(sid, body, cls='dc tight', note=note, rail=s.rail('ANS')))

d = TestDeck(8, '08 確認テスト（12/13 新任教育）', '17:40–18:00',
 '確認テスト｜新任教育 1日目 / Review Test | New-Hire Training, Day 1',
 '確認テスト', 'Review Test', '/_blob/13cf29ce8abd2ccea36e2643ff4aa25e')

d.section('表紙と、実施の方法')
d.cover('確認テスト ｜ 1日目のまとめ', 'Review Test | Day 1 Review', '確認テスト', 'Review Test',
 '第1〜7時限の要点を、自分の言葉で書く', 'Write the Key Points of Periods 1–7 in Your Own Words',
 '17:40–18:00（20分）。解答10分、解答と解説7分、教育実施簿の記入3分。配布用の問題用紙（和英併記）がある。投射だけで実施してもよい。')
d.rows('p8-how', '実施の方法', 'How This Test Works', [
 ('17:40–17:50　解答する（10問）', '17:40–17:50: Answer the 10 questions.'),
 ('答えは日本語でも英語でもよい。短い答えでよい', 'Answer in Japanese or English. Short answers are fine.'),
 ('評価するのは、結論よりも根拠（条文や理由）', 'We assess your reasons (the law or the rule), more than your conclusion.'),
 ('17:50–17:57　解答と解説 ／ 17:57–18:00　教育実施簿の記入', '17:50–17:57: answers. 17:57–18:00: training record.'),
], '指導教育責任者の決定',
 '0–1分。得点は1問1点の10点満点。合否の基準を置くかどうかは指導教育責任者が決める（[要確認]）。途中から参加した受講者は、受けていない時限の問題を空欄でよいとするか、指導教育責任者が決める。')

d.section('問題')
Q = [
 ('警備業法第2条第1項は、警備業務を4つに分けている。私たちの業務は第何号か', 'Article 2 of the Security Business Act divides security work into four types. Which number is our work?'),
 ('来訪者に「あの人の鞄を調べて」と頼まれた。警備員は、相手に鞄を開けさせることができるか。根拠の条文も書く', 'A visitor asks you to check another person’s bag. Can you make that person open it? Give the article.'),
 ('現行犯人の逮捕について書く。①誰ができるか　②義務か　③逮捕したら何をするか', 'Arrest of a person caught in the act: (1) who may do it? (2) is it a duty? (3) what must you do after?'),
 ('施設の中で物を拾った人は、その物を誰に、いつまでに渡すか', 'A person finds an item inside a facility. Who do they give it to, and by when?'),
 ('コーポレートセキュリティで大事にする3つを、英語で書く', 'Write, in English, the three things corporate security protects.'),
 ('夜、記者から電話で「今日、救急車で運ばれたのは誰か」と聞かれた。何と答え、そのあと何をするか', 'At night a reporter calls: “Who was taken away by ambulance today?” What do you say, and what do you do next?'),
 ('守秘の根拠は、警備業法の条文か、契約か', 'Is the duty to keep secrets based on the Security Business Act or on a contract?'),
 ('「社員だ」「警察だ」と名乗る人を、名乗りだけで通してよいか', 'Someone says, “I’m an employee” or “I’m the police.” Do you let them in on their word alone?'),
 ('帰るよう求めても帰らず、大声を出す人がいる。①してはいけない対応を1つ　②身の危険を感じたらどうするか', 'A person will not leave and is shouting. (1) Name one thing you must not do. (2) What do you do if you feel in danger?'),
 ('持ち主の分からない紙袋がある。爆発物の場合の三原則と、110番で伝える事項を3つ書く', 'There is a paper bag with no owner. Write the three rules for explosives, and three facts to tell 110.'),
]
d.questions('p8-q1', '問題 ①', 'Questions 1', Q[0:4], 1, '1–4分。Q1・Q2 は第1時限、Q3・Q4 は第2時限。')
d.questions('p8-q2', '問題 ②', 'Questions 2', Q[4:7], 5, '4–7分。Q5 は第3時限、Q6・Q7 は第4時限。')
d.questions('p8-q3', '問題 ③', 'Questions 3', Q[7:10], 8, '7–10分。Q8 は第5時限、Q9 は第6時限、Q10 は第7時限。')

d.section('解答と解説')
d.answers('p8-a1', 1, [
 {'num':'Q1','q':'業務の区分 ／ Type of work','a':[
  ('第1号（施設）。事務所などの施設で警備する','No. 1 (facilities): security work at offices and other facilities.')]},
 {'num':'Q2','q':'鞄を開けさせられるか ／ The bag','a':[
  ('できない。警備員に特別な権限はない（警備業法第15条）。協力をお願いすることはできるが、見せるかどうかは相手が決める','No. Guards have no special powers (Art. 15). You may ask; the other person decides.'),
  ('疑うべき具体的な理由なく携帯品の提出を求めることは、第15条違反の例に挙がっている','Asking for belongings without a concrete reason is listed as a violation of Art. 15.')]},
], '警備業法 第2条第1項・第15条。警察庁「警備業法等の解釈運用基準について」第14',
 '10–11分。第1時限の TTX「鞄の中を見てくれ」と同じ論点。')
d.answers('p8-a2', 2, [
 {'num':'Q3','q':'現行犯人の逮捕 ／ Arrest in the act','a':[
  ('①誰でもできる（刑事訴訟法第213条）　②義務ではない','(1) Anyone may (Art. 213). (2) It is not a duty.'),
  ('③直ちに警察官に引き渡す（第214条）。長時間、所持品や身元を調べない（警備業法第15条）','(3) Hand them over to the police at once (Art. 214). Do not search them or question them for a long time (Art. 15).')]},
 {'num':'Q4','q':'施設で拾った物 ／ Items found in a facility','a':[
  ('施設占有者に、速やかに渡す（遺失物法第4条第2項）','Give it to the facility occupant promptly (Lost Property Act, Art. 4).'),
  ('24時間以内に渡さないと、報労金などの権利を失う（第34条第3号）','If not within 24 hours, the finder loses rights such as the reward (Art. 34).')]},
], '刑事訴訟法 第213条・第214条。警備業法 第15条。遺失物法 第4条第2項・第34条第3号',
 '11–12分。遺失物を警備員が受け取るときの立場（拾得者か、施設占有者の側か）は第2時限で [要確認] とした。')
d.answers('p8-a3', 3, [
 {'num':'Q5','q':'守る3つ ／ Three things to protect','a':[
  ('People / Asset / Reputation。来訪者は、警備員の対応を企業の対応として見る','People / Asset / Reputation. Visitors see a guard’s response as the company’s response.')]},
 {'num':'Q6','q':'記者からの電話 ／ The reporter','a':[
  ('答えない。「この場ではお答えできません。担当からご連絡します」','Do not answer: “I can’t answer here. The person in charge will contact you.”'),
  ('依頼者の担当窓口に回す。相手の名前・所属・連絡先・用件・日時を記録し、上長に報告する','Pass it to the client’s contact. Record name, organization, contact details, request and time; report to your supervisor.')]},
], '社内の定義（指導教育責任者、2026年12月12日）。個人情報の保護に関する法律 第2条第1項・第3項',
 '12–14分。誰が運ばれたかは個人情報、病歴は要配慮個人情報（個人情報保護法第2条第3項）。')
d.answers('p8-a4', 4, [
 {'num':'Q7','q':'守秘の根拠 ／ Basis of confidentiality','a':[
  ('契約。警備業法には守秘義務の条文がない','A contract. The Security Business Act has no article on keeping secrets.'),
  ('自分が署名した書面で、何が秘密か・誰に・いつまで・違反したら、の4点を確かめる','Check four points in what you signed: what is secret, to whom, for how long, and what happens if you break it.')]},
 {'num':'Q8','q':'名乗りだけで通すか ／ On their word alone?','a':[
  ('通さない。名乗っただけで本人として扱わない。身分証の確認などを徹底する','No. Saying who you are is not proof. Check ID and follow the steps.'),
  ('確認の手順は、契約内容とそれに基づく Site SOP に従う','The steps follow the contract and the Site SOP.')]},
], '警備業法（守秘義務の条文がないことを全文で確認）。指導教育責任者の決定（2026年12月12日）',
 '14–15分。Q7 は第4時限、Q8 は第5時限。')
d.answers('p8-a5', 5, [
 {'num':'Q9','q':'帰らない人 ／ A person who will not leave','a':[
  ('①怒鳴り返す、威圧する、長時間説教する、始末書を求める（警備業法第15条）','(1) Shouting back, intimidating, lecturing at length, or demanding a written apology (Art. 15).'),
  ('②その場を離れて安全を確保する。通報は原則上長に上げる（一人勤務はケースバイケース）','(2) Step away and stay safe. Report to your supervisor first (case by case when working alone).')]},
 {'num':'Q10','q':'紙袋 ／ The paper bag','a':[
  ('さわるな・ふむな・けとばすな（sawaruna, fumuna, ketobasuna）','Do not touch, step on, or kick it.'),
  ('種類・色・模様・形・大きさ・置いてある場所・見つけた時間','Type, color, pattern, shape, size, where it is, and when you found it.')]},
], '警備業法 第15条。警察庁「警備業法等の解釈運用基準について」第14。警視庁「警備に伴うお願い」（2025年8月20日更新）',
 '15–17分。誰が110番し、避難を誰が判断するかは、契約内容とそれに基づく Site SOP による。このあと教育実施簿を記入する。')

d.section('1日目のまとめとソース')
d.summary([
 ('警備員に特別な権限はない。権限の範囲で、威圧せずに動く（第1・2時限）', 'Guards have no special powers. Act within your limits, without intimidating anyone (Periods 1–2).'),
 ('コーポレートセキュリティは専有部の警備。People / Asset / Reputation を守る（第3・4時限）', 'Corporate security protects People, Assets and Reputation in the company’s own space (Periods 3–4).'),
 ('名乗りだけで判断しない。不審物には触らない。記録して報告する（第5〜7時限）', 'Do not decide on someone’s word alone. Do not touch suspicious objects. Record and report (Periods 5–7).'),
], ('このあと','NEXT'), '教育実施簿の記入（17:57–18:00）。次回はコースの2日目',
 'Fill in the training record (17:57–18:00). Next: Day 2 of the course.',
 '17–20分。教育実施簿の様式と記入の方法は指導教育責任者の指示による。')
d.sources([
 ('警備業法　第2条第1項、第15条', 'Security Business Act'),
 ('警察庁「警備業法等の解釈運用基準について」（2024年6月27日）第14', 'National Police Agency, Interpretation and Operation Standards, Section 14'),
 ('刑事訴訟法　第213条、第214条 ／ 遺失物法　第4条第2項、第34条第3号', 'Code of Criminal Procedure; Lost Property Act'),
 ('個人情報の保護に関する法律　第2条第1項・第3項', 'Act on the Protection of Personal Information'),
 ('警視庁「警備に伴うお願い」（2025年8月20日更新）', 'Tokyo Metropolitan Police Department, Security Requests'),
 ('社内の定義・指導教育責任者の決定（2026年12月12日）', 'Company definitions and decisions by the training manager'),
])
print(d.write('/tmp/claude-0/s/482643153806/scratchpad/p8', '/tmp/claude-0/s/482643153806/scratchpad/gen/deck8.css', '2026-12-12T14:00:22Z'))
