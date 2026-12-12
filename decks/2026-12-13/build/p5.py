import sys; sys.path.insert(0, '/tmp/claude-0/s/482643153806/scratchpad/gen')
from gen import Deck, note_html
d = Deck(5, '05 第5時限 出入管理（12/13 新任教育）', '14:50–15:40',
 '第5時限｜コーポレートセキュリティ E 出入管理 / Period 5 | Corporate Security E: Access Control',
 '出入管理', 'Access Control', '/_blob/2e68509cd329015479a895baaba50e4b')
SOP_JA = '契約内容とそれに基づく Site SOP に従う'
DEC = '指導教育責任者の決定（2026年12月12日）'
d.section('表紙と、この時限で身につくこと')
d.cover('第5時限 ｜ コーポレートセキュリティ E', 'Period 5 | Corporate Security E', '出入管理', 'Access Control',
 '来訪者・業者・VIP', 'Visitors, Contractors and VIPs',
 '14:50–15:40（50分）。施行規則第38条第3項の業務別教育「イ 出入の管理の方法」に当たる内容。教育実施簿への記録は指導教育責任者が決める。')
d.goals([
 ('受付で確認する事項を言える', 'Explain what to check at reception.'),
 ('名乗りだけで判断せず、身分証の確認などで出入管理を保てる', 'Keep access control by checking ID, not just accepting what people say.'),
 ('入館を断る場面での、権限の範囲を言える', 'Explain the limits of your powers when refusing entry.'),
 ('業者と VIP の来訪で注意することを言える', 'Explain what to watch for when contractors and VIPs visit.'),
], 'この時限で扱う要素 ／ Elements in this period',
 [('E', '出入管理（施行規則第38条第3項 イ「出入の管理の方法」に当たる）', 'Access control (training item I: methods of access control)')],
 '0–5分。第3時限の「来訪者は、警備員の対応をその企業の対応として見る」、第4時限の「来訪者名簿・来訪予定は守る情報」とつなげる。')
d.section('出入管理の基本と、権限の範囲')
d.rows('p5-basic', '出入管理の基本', 'Access Control Basics', [
 ('誰が、誰に、何の用で来たか。約束があるか', 'Who has come, to see whom, and why? Do they have an appointment?'),
 ('名乗っただけで本人として扱わない。社員・依頼者・警察・ビル管理を名乗っても、身分証の確認などを徹底する', 'Do not accept people just because of who they say they are, even staff, the client, police or building management. Always check ID.'),
 ('入館証を貸し出し、退館のときに返してもらう', 'Lend a visitor pass, and get it back when they leave.'),
 ('来訪者名簿は個人情報。他の来訪者に見せない', 'The visitor list is personal information. Do not let other visitors see it.'),
], DEC + '。施行規則 第38条第3項。個人情報保護法 第2条第1項',
 '5–14分。02は指導教育責任者の決定（身分証の確認などを徹底し、出入管理を保つ）。確認に使う書類や方法は現場ごとに違うため、Site SOP で確認する。',
 sop=('確認の手順は、' + SOP_JA, 'For how to check, follow the contract and the Site SOP based on it.'))
d.rows('p5-bag', '手荷物の確認と、入館を断るとき', 'Bag Checks and Refusing Entry', [
 ('疑うべき具体的な理由なく、携帯品の提出や、盗んだ物でないことの証明を求めない', 'Do not ask people to show belongings or prove they stole nothing without a specific reason.'),
 ('威圧的な言動をしない', 'Do not speak or act in a forceful way.'),
 ('入館を断るときも、力で止める権限はない。理由と相手の様子を記録し、上長に報告する', 'Even when refusing entry, you have no power to stop people by force. Record why and how they acted, and report it.'),
], '警備業法 第15条。警備業法等の解釈運用基準 第14 1・2',
 '14–21分。断ったあと相手が帰らないときの対応は第6時限で扱う。解釈運用基準 第14 2は、法第15条違反の例として「デパートで買物中の客に対し、疑うべき具体的な理由がないにもかかわらず、携帯品の提出を求め、窃取したものでないことの証明を求めること」を挙げている。',
 law=('解釈運用基準 第14 1', '警備業務は、飽くまでも、私人のいわゆる管理権等の範囲内で行われるべきもの', 'Security work must be done only within the scope of a private party’s rights to manage its property.'),
 sop=('手荷物の確認と、入館を断る手順は、' + SOP_JA, 'For bag checks and refusing entry, follow the contract and the Site SOP based on it.'))
d.cards('p5-vendor', '業者と VIP', 'Contractors and VIPs', [
 {'num':'01','h':'業者（清掃・設備点検・配送）','hen':'Contractors: Cleaning, Maintenance, Delivery','items':[
  ('作業の予定と作業者を確認する','Check the work schedule and who the workers are.'),
  ('立ち入れる範囲を伝える','Tell them where they may go.'),
  ('作業中の書類や画面に注意する → 第4時限','Watch for papers and screens during the work. → Period 4')]},
 {'num':'02','h':'役員・VIP の来訪','hen':'Executive and VIP Visits','items':[
  ('来訪予定は秘密情報として扱う → 第4時限','Treat visit plans as confidential. → Period 4'),
  ('誰が案内し、どの動線を使うかは、事前に確認する','Check in advance who will guide them and which route they will use.')]},
], '契約内容とそれに基づく Site SOP',
 '21–33分。',
 sop=('業者と VIP の受け入れ手順は、' + SOP_JA, 'For receiving contractors and VIPs, follow the contract and the Site SOP based on it.'))
d.section('TTX と DEBRIEF')
d.ttx('予定にない点検業者', 'A Contractor Not on the Schedule',
 '朝9時、受付が混んでいる。作業着の人が「いつもの点検です。ビル管理会社から来ました」と言って、受付を通らずに奥へ進もうとする。今日の作業予定表には載っていない。10分後には役員の来客（VIP）が到着する予定。別の来訪者が、受付台の来訪者名簿をのぞき込んでいる。',
 '9 a.m., reception is busy. A person in work clothes says, “Just the usual inspection. I’m from the building management company,” and tries to walk past reception. They are not on today’s work schedule. A VIP guest of an executive arrives in 10 minutes. Another visitor is looking at the visitor list on the reception desk.',
 [('作業着の人を通すか。何で確認するか', 'Do you let the worker in? How do you check?'),
  ('名簿をどうするか', 'What do you do about the visitor list?'),
  ('VIP の到着に備えて、誰に何を連絡するか', 'To prepare for the VIP, who do you contact, and what do you tell them?'),
  ('作業着の人が制止を聞かずに奥へ進んだら、何をするか', 'If the worker ignores you and walks in, what do you do?')],
 '33–39分（TTX 約6分）。判断が分かれる要素：「いつもの」と言われること、受付の混雑、VIP の到着が迫っていること、名簿をのぞく来訪者。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'通すか ／ Let them in?','a':[
  ('確認できるまで通さない。作業予定表に載っていない。名乗りだけで判断しない','Not until you can confirm. They are not on the schedule. Do not go by what they say.'),
  ('身分証を確認し、ビル管理会社と依頼者の担当者に問い合わせる','Check their ID, and contact the building management company and the client’s contact person.')]},
 {'num':'02','q':'名簿は ／ The visitor list','a':[
  ('名簿を閉じる。のぞけない位置に置く。来訪者名簿は個人情報','Close it, and move it out of view. The visitor list is personal information.')]},
], DEC + '。個人情報の保護に関する法律 第2条第1項。架空シナリオ',
 '解答例（講師確認用の案）。39–45分。')
d.debrief(2, [
 {'num':'03','q':'誰に何を連絡するか ／ Who do you contact?','a':[
  ('上長と依頼者の担当者に、予定にない作業者が来ていること、受付の状況を伝える','Tell your supervisor and the client’s contact that an unscheduled worker is here, and how busy reception is.')]},
 {'num':'04','q':'奥へ進んだら ／ If they walk in','a':[
  ('力で止める権限はない（法第15条）','You have no power to stop them by force (Article 15).'),
  ('向かった先、服装などの特徴、時刻を記録し、すぐ上長と依頼者の担当者に連絡する','Record where they went, what they looked like and the time, and contact your supervisor and the client at once.')]},
], '警備業法 第15条。契約内容とそれに基づく Site SOP。架空シナリオ',
 '解答例（講師確認用の案）。VIP の案内を誰が引き継ぐかは Site SOP による。',
 final=('確認できるまで通さない。名簿を閉じる。上長と担当者に連絡する。力では止めず、記録して知らせる', 'Do not let them in until confirmed. Close the list. Contact your supervisor and the client. Do not use force; record and report.'))
d.section('まとめとソース')
d.summary([
 ('誰が、誰に、何の用で来たか。名乗っただけで本人として扱わない', 'Who, to see whom, and why. Do not accept people just because of who they say they are.'),
 ('手荷物の確認も、入館を断るときも、特別な権限はない。威圧しない', 'For bag checks and refusing entry, you have no special powers. Do not use force.'),
 ('業者は予定と範囲を確認する。VIP の来訪予定は秘密情報', 'Check contractors’ schedules and areas. VIP visit plans are confidential.'),
], ('次の時限','NEXT'), '第6時限：入館を断った相手が帰らない、怒鳴る。相手を落ち着かせる対応と、離れる・通報する判断',
 'Period 6: When someone you refused will not leave or starts shouting — calming them down, and when to step back and call the police.',
 '45–50分。休憩 15:40–15:50。')
d.sources([
 ('警備業法　第15条', 'Security Business Act'),
 ('警備業法施行規則　第38条第3項', 'Ordinance for Enforcement of the Security Business Act'),
 ('警察庁「警備業法等の解釈運用基準について」（2024年6月27日）第14 1・2', 'National Police Agency, Interpretation and Application Standards (June 27, 2024)'),
 ('個人情報の保護に関する法律　第2条第1項', 'Act on the Protection of Personal Information'),
 (DEC + '：身分証の確認などを徹底し、出入管理を保つ', 'Decision by the Chief Training Instructor (December 12, 2026)'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
print(d.write('/tmp/claude-0/s/482643153806/scratchpad/p5', '/tmp/claude-0/s/482643153806/scratchpad/p1/project/deck.css', '2026-12-12T13:32:23Z'))
