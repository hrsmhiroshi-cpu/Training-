import sys; sys.path.insert(0, '/tmp/claude-0/s/482643153806/scratchpad/gen')
from gen import Deck, note_html
d = Deck(7, '07 第7時限 放置物・私物・不審物（12/13 新任教育）', '16:50–17:40',
 '第7時限｜コーポレートセキュリティ D 放置物・私物・不審物 / Period 7 | Left Items and Suspicious Objects',
 '放置物・不審物', 'Left and Suspicious Items', '/_blob/2675b029e7b900a6569acdbdf6170421')
SOP_JA = '契約内容とそれに基づく Site SOP に従う'
MPD = '警視庁「警備に伴うお願い」（2025年8月20日更新）'
PAMPH = '警視庁パンフレット「テロを未然に防ぐ小さな勇気」13〜15頁'
d.section('表紙と、この時限で身につくこと')
d.cover('第7時限 ｜ コーポレートセキュリティ D', 'Period 7 | Corporate Security D', '放置物・私物・不審物', 'Left Items and Suspicious Objects',
 '区別して、流れに沿って扱う', 'Tell Them Apart, and Handle Each One Step by Step',
 '16:50–17:40（50分）。第2時限の遺失物法の続き。特例施設占有者（遺失物法第17条）は扱わない。このあと 17:40–18:00 に確認テストと教育実施簿の記入。', sm=True)
d.goals([
 ('遺失物・置き去り物／社員の私物／不審物を区別できる', 'Tell apart lost or left items, employees’ personal items, and suspicious objects.'),
 ('拾得物を受け取ってからの流れを言える', 'Explain the steps after you receive a found item.'),
 ('不審物を見つけたときの三原則と、通報で伝える事項を言える', 'Explain the three rules for suspicious objects, and what to tell the police.'),
], 'この時限で扱う要素 ／ Elements in this period',
 [('D', '放置物・私物・不審物（不審物を発見した場合の措置を含む）', 'Left items, personal items and suspicious objects (including what to do when you find one)'),
  ('第2時限', '遺失物法の条文を、現場の流れに当てはめる', 'Applying the Lost Property Act from Period 2 to the workplace')],
 '0–5分。施行規則第38条第3項の業務別教育「ニ 不審者・不審物を発見した場合の措置」に関わる内容。教育実施簿への記録は指導教育責任者が決める。')
d.section('区別と、遺失物の流れ')
d.cards('p7-kinds', '3つを区別する', 'Three Kinds of Items', [
 {'num':'01','h':'遺失物・置き去り物','hen':'Lost and Left Items','items':[
  ('置き去り物は、見つけた時点で「拾得」（遺失物法第2条第2項）','For a left item, finding it counts as “finding” (shūtoku) (Art. 2).'),
  ('所持禁止物と、犯人が持っていたと認められる物は、警察へ（第4条第1項ただし書）','Illegal items, or items a criminal seems to have held, go to the police (Art. 4).')]},
 {'num':'02','h':'社員の私物','hen':'Employees’ Personal Items','items':[
  ('触るか、記録と報告だけかは、契約内容による','Whether you touch them, or only record and report, depends on the contract.'),
  ('個人情報が入った物は、情報資産として扱う → 第4時限','Items with personal information are information assets. → Period 4')]},
 {'num':'03','h':'不審物','hen':'Suspicious Objects','items':[
  ('持ち主が分からない放置された荷物、機械音、薬品の臭いなど','A bag with no owner, a machine sound, a chemical smell, and so on.'),
  ('触らない。すぐ110番を','Do not touch it. Call 110 right away.')]},
], '遺失物法 第2条第2項・第4条第1項ただし書。' + MPD + '。契約内容',
 '5–12分。03の「すぐ110番を」は警視庁「警備に伴うお願い」の表現。現場で誰が110番するかは Site SOP による。', three=True)
d.rows('p7-lost', '遺失物の流れ', 'Steps for Found Items', [
 ('受け取る', 'Receive the item.'),
 ('記録する：物件の種類と特徴、受け取った日時、拾った人と場所', 'Record it: type and features, date and time received, who found it and where.'),
 ('保管する。身分証明書・個人の秘密・連絡先などが記録された物は、情報資産として扱う（第35条）', 'Store it. Treat items with IDs, private matters or contact details as information assets (Art. 35).'),
 ('引き継ぐ：遺失者への返還、又は警察署長への提出（第13条）', 'Hand it over: return it to the owner, or submit it to the police (Art. 13).'),
], '遺失物法 第4条第2項・第13条・第14条・第35条。警備業法施行規則 第33条第1号',
 '12–24分。施設占有者は、交付を受けた日から1週間以内に提出しないと権利を失う（第34条第4号）。拾った人の請求があれば、物件の種類・特徴、交付を受けた日時、施設の名称などを書いた書面を交付する（第14条）。',
 sop=('誰が施設占有者で、警備員がどこまで扱うかは、' + SOP_JA, 'Who the facility occupant is, and how far guards handle items, follow the contract and the Site SOP.'))
d.section('不審物の初動')
d.cards('p7-susp', '不審物の初動', 'First Steps for Suspicious Objects', [
 {'num':'01','h':'不審物の例','hen':'Examples','items':[
  ('持ち主が分からない放置された荷物','A bag or package with no owner'),
  ('機械音、火薬や薬品の臭い','A machine sound, or a smell of gunpowder or chemicals')]},
 {'num':'02','h':'三原則','hen':'Three Rules','items':[
  ('爆発物：さわるな・ふむな・けとばすな','Explosives: do not touch, step on or kick it (sawaruna, fumuna, ketobasuna).'),
  ('化学剤等：さわるな・かぐな・うごかすな','Chemicals: do not touch, smell or move it (sawaruna, kaguna, ugokasuna).')]},
 {'num':'03','h':'通報で伝えること','hen':'What to Tell the Police','items':[
  ('種類（かばん・段ボール・紙袋など）、色、模様、形、大きさ','Type (bag, box, paper bag…), color, pattern, shape, size'),
  ('置いてある場所、見つけた時間','Where it is, and when you found it')]},
], '警視庁「警備に伴うお願い」、同「テロを未然に防ぐ小さな勇気」13〜15頁',
 '24–33分。不審物の例はほかに「隠して置いてある」「テープや紐で厳重に包装」「脅迫・トラブルの後に発見」「身に覚えのない荷物」など（警視庁「警備に伴うお願い」）。避難を誰が判断するかは、契約内容（施行規則第33条第1号リ「盗難等の事故発生時の措置」）とそれに基づく Site SOP による。',
 three=True, tight=True,
 sop=('誰が110番し、避難を誰が判断するかは、' + SOP_JA, 'Who calls 110, and who decides on evacuation, follow the contract and the Site SOP.'))
d.section('TTX と DEBRIEF')
d.ttx('USBメモリ・社員証・紙袋', 'A USB Drive, an ID Card and a Paper Bag',
 '17時すぎ、清掃スタッフが USBメモリ（ラベルに「顧客リスト」）と社員証を受付に持ってきて、「会議室に置いてありました。同じ部屋に、持ち主の分からない紙袋がもう1つあります」と言う。その直後、「それ私のです」と言う人が来るが、社員証の写真と顔が違って見える。',
 'After 5 p.m., a cleaner brings a USB drive (labeled “Customer List”) and an employee ID card to reception: “These were left in a meeting room. There’s also a paper bag in the same room, and nobody knows whose it is.” Right after, someone comes and says, “Those are mine,” but their face looks different from the photo on the ID card.',
 [('USBメモリと社員証について、何を記録するか', 'What do you record about the USB drive and the ID card?'),
  ('名乗り出た人に渡してよいか', 'Do you give them to the person who says they are theirs?'),
  ('紙袋は遺失物として扱うか', 'Do you treat the paper bag as a lost item?'),
  ('誰に、何を報告するか', 'Who do you report to, and what do you tell them?')],
 '33–39分（TTX 約6分）。判断が分かれる要素：「顧客リスト」のラベル、写真と顔が違って見えること、紙袋が同じ部屋にあること。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'何を記録するか ／ What do you record?','a':[
  ('種類と特徴（ラベル「顧客リスト」、社員証の氏名）、受け取った日時、届けた人と見つかった場所','Type and features (the label, the name on the ID), date and time received, who brought them and where they were found.'),
  ('身分証明書や個人情報が記録された物は、情報資産として扱う（遺失物法第35条）','Items with IDs or personal information are information assets (Art. 35).')]},
 {'num':'02','q':'渡してよいか ／ Do you hand them over?','a':[
  ('名乗っただけで渡さない。写真と顔が違って見えるので、本人確認ができるまで渡さない','Not just because they say so. Their face looks different from the photo, so wait until identity is confirmed.')]},
], '遺失物法 第35条。指導教育責任者の決定（2026年12月12日）。架空シナリオ',
 '解答例（講師確認用の案）。39–45分。本人確認と返還の手順は Site SOP による。')
d.debrief(2, [
 {'num':'03','q':'紙袋は ／ The paper bag','a':[
  ('すぐに遺失物と決めない。持ち主が分からない放置された荷物は、不審物の例に当たる','Do not decide right away that it is a lost item. A bag with no owner is an example of a suspicious object.'),
  ('触らない・動かさない。場所と特徴を確かめる','Do not touch or move it. Check where it is and what it looks like.')]},
 {'num':'04','q':'誰に何を ／ Who and what','a':[
  ('上長と依頼者の担当者に、USBメモリ・社員証を受け取ったこと、名乗り出た人の様子、紙袋の場所と特徴を報告する','Tell your supervisor and the client about the USB drive and ID card, the person who came, and the bag’s location and features.')]},
], MPD + '。' + PAMPH + '。架空シナリオ',
 '解答例（講師確認用の案）。紙袋について誰が110番するかは Site SOP による。',
 final=('記録して保管し、本人確認ができるまで渡さない。紙袋には触らず、上長と担当者に報告する', 'Record and store the items, and do not hand them over until identity is confirmed. Do not touch the bag; report to your supervisor and the client.'))
d.section('まとめとソース')
d.summary([
 ('遺失物・置き去り物／社員の私物／不審物を区別する', 'Tell apart lost or left items, personal items and suspicious objects.'),
 ('遺失物は、受け取る → 記録 → 保管 → 引き継ぐ。名乗っただけで渡さない', 'Found items: receive, record, store, hand over. Do not give them out just because someone says they are theirs.'),
 ('不審物には触らない。三原則を守り、伝える事項をそろえて通報する', 'Do not touch suspicious objects. Follow the three rules, and give the police the key facts.'),
], ('このあと','NEXT'), '確認テスト（17:40–18:00）と、教育実施簿の記入',
 'Review test (17:40–18:00), then filling in the training record.',
 '45–50分。このあと確認テスト。')
d.sources([
 ('遺失物法　第2条、第4条、第13条、第14条、第34条、第35条', 'Lost Property Act'),
 ('警備業法施行規則　第33条第1号、第38条第3項', 'Ordinance for Enforcement of the Security Business Act'),
 (MPD, 'Tokyo Metropolitan Police Department, Security Requests (updated Aug. 20, 2025)'),
 (PAMPH, 'Tokyo Metropolitan Police Department pamphlet on preventing terrorism'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
print(d.write('/tmp/claude-0/s/482643153806/scratchpad/p7', '/tmp/claude-0/s/482643153806/scratchpad/p1/project/deck.css', '2026-12-12T13:32:25Z'))
