import sys; sys.path.insert(0, '/tmp/claude-0/s/482643153806/scratchpad/gen')
from gen import Deck, note_html
d = Deck(3, '03 第3時限 コーポレートセキュリティの位置づけ（12/13 新任教育）', '12:00–12:50',
 '第3時限｜コーポレートセキュリティ A 位置づけ / Period 3 | Corporate Security A: What It Is',
 '位置づけ', 'What It Is', '/_blob/69bd1fd72f265b883dc7a817ecdf704c')
DEF = '社内の定義（指導教育責任者、2026年12月12日）'
d.section('表紙と、この時限で身につくこと')
d.cover('第3時限 ｜ コーポレートセキュリティ A', 'Period 3 | Corporate Security A', 'コーポレートセキュリティ', 'Corporate Security',
 '専有部の警備と、守るもの', 'Security for a Company’s Own Space, and What We Protect',
 '12:00–12:50（50分）。ここから第7時限まで、コーポレートセキュリティの要素を別の時限として扱う（A 位置づけ／B・C 情報資産と外部からの接触／E 出入管理／De-escalation／D 放置物・私物・不審物）。定義は指導教育責任者が定めたもの（2026年12月12日）。教育実施簿への記録の区分は指導教育責任者が決める。', sm=True)
d.goals([
 ('コーポレートセキュリティが、専有部の警備であることを言える', 'Explain that corporate security is security for the company’s own space.'),
 ('People / Asset / Reputation を、具体例で言える', 'Give examples of People, Assets and Reputation.'),
 ('判断の順序を言える', 'Explain the order in which you make decisions.'),
], 'A（この時限）の上に、次の時限が続く ／ Built on A (this period)',
 [('B・C', '情報資産と外部からの接触 → 第4時限', 'Information and outside contact → Period 4'),
  ('E', '出入管理（Access Control）→ 第5時限', 'Access control → Period 5'),
  ('D', '放置物・私物・不審物 → 第7時限', 'Left items, personal items and suspicious objects → Period 7')],
 '0–5分。第1・2時限で確かめた「警備員に特別な権限はない」は、ここからも前提になる。De-escalation は第6時限。')
d.section('専有部の警備と、守るもの')
d.cards('p3-area', '共用部と専有部', 'Common Areas and the Company’s Own Space', [
 {'num':'01','h':'共用部','hen':'Common Areas','items':[
  ('ロビー、エレベーターホール、共用の廊下など','The lobby, elevator halls, shared corridors, and so on.'),
  ('ビルの利用者が共同で使う場所','Places that everyone in the building shares.')]},
 {'num':'02','h':'専有部','hen':'The Company’s Own Space','items':[
  ('テナント企業が使う場所。受付、執務フロア、会議室など','Space a tenant company uses: reception, office floors, meeting rooms.'),
  ('私たちが警備するのはここ。企業が事業をしている場所','This is where we work. The company does its business here.')]},
], DEF,
 '5–13分。用語は「共用部」「専有部」で統一する。現場ごとの境界（どこからが専有部か）は、契約内容とそれに基づく Site SOP で確認する。',
 after=note_html('定義','コーポレートセキュリティは、専有部の警備。企業のビジネスを守る','Corporate security protects the company’s own space and its business.'))
d.cards('p3-par', '守るもの', 'What We Protect', [
 {'num':'P','h':'People','hen':'人','items':[
  ('社員','Employees'),('来訪者','Visitors'),('自分自身','Yourself')]},
 {'num':'A','h':'Asset','hen':'資産','items':[
  ('物（設備・備品）','Things: equipment and supplies'),
  ('情報資産（書類、画面、会議、来訪者の名前）','Information: papers, screens, meetings, visitor names')]},
 {'num':'R','h':'Reputation','hen':'信用','items':[
  ('企業の信用','The company’s good name'),
  ('来訪者は、警備員の対応を企業の対応として見る','Visitors see how a guard acts as how the company acts.')]},
], DEF,
 '13–21分。受講者に、自分の現場でそれぞれ何が当たるかを1つずつ挙げてもらう（例は講師が補う）。', three=True)
d.cards('p3-info', '情報資産と来訪者', 'Information and Visitors', [
 {'num':'01','h':'情報資産を大事に扱う','hen':'Handle Information with Care','items':[
  ('専有部には、企業の情報がある。書類、画面、会議、来訪者の名前','The company’s information is in its own space: papers, screens, meetings, visitor names.'),
  ('警備員は、業務の中でそれを見聞きする → 第4時限','Guards see and hear it while working. → Period 4')]},
 {'num':'02','h':'来訪者から見られる','hen':'Visitors Are Watching','items':[
  ('来訪者は、警備員の対応を、その企業の対応として見る','Visitors see how a guard acts as how the company acts.'),
  ('受付での確認と案内 → 第5時限','Checking and guiding visitors at reception → Period 5')]},
], DEF,
 '21–32分。「企業の顔」という比喩は使わず、「来訪者は、警備員の対応をその企業の対応として見る」と言う。')
d.rows('p3-order', '判断の順序', 'The Order of Decisions', [
 ('人命', 'Human life'),
 ('法令（警備業法、刑法、刑事訴訟法など）', 'The law (the Security Business Act, Penal Code, Code of Criminal Procedure, and others)'),
 ('契約内容とそれに基づく Site SOP（警備業法第19条、施行規則第33条第1号）', 'The contract and the Site SOP based on it'),
 ('依頼者の要望', 'Requests from the client'),
], '指導教育責任者の決定（2026年12月12日）。警備業法 第15条・第19条。警備業法施行規則 第33条第1号',
 '32–36分。依頼者の要望であっても、法令や契約内容を超えることはしない。第19条は契約内容の書面交付、施行規則第33条第1号は書面に記載する事項（担当業務、事故発生時の措置、報告など）。',
 after=note_html('注意','母国での警備・警察・軍の経験は、日本での権限の根拠にならない（第15条）','Experience in security, police or the military in your home country gives you no powers in Japan (Article 15).'))
d.section('TTX と DEBRIEF')
d.ttx('共用部からの撮影', 'Filming from a Common Area',
 '平日の朝、テナント企業の受付（専有部の入口）。エレベーターホール（共用部）から、見知らぬ人がスマートフォンで受付とその奥の執務フロアを撮影している。受付では来訪者が2人待っている。声をかけると「ここは共用部だから自由だろう」と言う。',
 'A weekday morning at a tenant company’s reception (the entrance to its own space). From the elevator hall (a common area), a stranger is filming reception and the office floor behind it with a smartphone. Two visitors are waiting at reception. When you speak to the person, they say, “This is a common area, so I can do what I want.”',
 [('撮影している場所と、写っている場所は、それぞれ専有部か共用部か', 'Where is the person filming from, and what is being filmed: common area or the company’s own space?'),
  ('People / Asset / Reputation のどれに関わるか', 'Which of People, Assets and Reputation does this involve?'),
  ('撮影をやめるよう求められるか。根拠は何か', 'Can you ask the person to stop? On what basis?'),
  ('待っている来訪者の前で、どう振る舞うか', 'How do you act in front of the waiting visitors?')],
 '36–42分（TTX 約6分）。判断が分かれる要素：撮影者は共用部にいる、写っているのは専有部、来訪者が見ている。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'場所はどちらか ／ Common area or own space?','a':[
  ('撮影している場所は共用部（エレベーターホール）。写っているのは専有部（受付・執務フロア）','The person is in a common area (the elevator hall). What is filmed is the company’s own space (reception and office floor).')]},
 {'num':'02','q':'何に関わるか ／ What does it involve?','a':[
  ('Asset：画面や書類など、情報資産が写りうる','Assets: screens and papers may be filmed.'),
  ('People：社員と来訪者が写りうる。Reputation：来訪者の前での対応','People: employees and visitors may be filmed. Reputation: how you act in front of visitors.')]},
], DEF + '。架空シナリオ',
 '解答例（講師確認用の案）。42–47分。')
d.debrief(2, [
 {'num':'03','q':'やめるよう求められるか ／ Can you ask them to stop?','a':[
  ('警備員に撮影をやめさせる権限はない（法第15条）。やめるようお願いすることはできる','Guards have no power to make someone stop filming (Article 15). You can ask them to stop.'),
  ('共用部の管理者と依頼者の担当者に連絡する。対応は契約内容と Site SOP による','Contact the building management and the client’s contact person. Follow the contract and the Site SOP.')]},
 {'num':'04','q':'来訪者の前で ／ In front of visitors','a':[
  ('威圧せず、落ち着いた声で話す。待っている来訪者の受付を止めない','Speak calmly, without force. Keep helping the waiting visitors.')]},
], '警備業法 第15条。' + DEF + '。架空シナリオ',
 '解答例（講師確認用の案）。共用部での撮影に誰がどう対応するかは、ビルの管理規則と契約内容による [要確認]。',
 final=('権限がないことを前提に、お願いする。撮影者の特徴と時刻を記録し、ビルの管理者と依頼者の担当者に報告する', 'You have no special powers, so ask politely. Record what the person looks like and the time, and report to the building management and the client’s contact.'))
d.section('まとめとソース')
d.summary([
 ('コーポレートセキュリティは、専有部の警備。企業のビジネスを守る', 'Corporate security protects the company’s own space and its business.'),
 ('守るのは People / Asset / Reputation。来訪者は、警備員の対応を企業の対応として見る', 'We protect People, Assets and Reputation. Visitors see how a guard acts as how the company acts.'),
 ('判断の順序は、人命 → 法令 → 契約内容と Site SOP → 依頼者の要望', 'Decide in this order: life, the law, the contract and Site SOP, then client requests.'),
], ('次の時限','NEXT'), '第4時限（昼休憩のあと 13:50〜）：専有部で見聞きする情報を、どう扱い、外から聞かれたらどう答えるか',
 'Period 4 (after lunch, from 13:50): How to handle information you see and hear, and what to say when outsiders ask.',
 '47–50分。昼休憩 12:50–13:50。')
d.sources([
 (DEF + '：コーポレートセキュリティ、People / Asset / Reputation、判断の順序', 'Company definition by the Chief Training Instructor (December 12, 2026)'),
 ('警備業法　第15条、第19条', 'Security Business Act'),
 ('警備業法施行規則　第33条第1号', 'Ordinance for Enforcement of the Security Business Act'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
print(d.write('/tmp/claude-0/s/482643153806/scratchpad/p3', '/tmp/claude-0/s/482643153806/scratchpad/p1/project/deck.css', '2026-12-12T13:32:22Z'))
