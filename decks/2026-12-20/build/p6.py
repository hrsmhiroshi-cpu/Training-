import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Deck
from common import SOP_JA, DEC, DEC14, LOGO, out
MPD_S = '警視庁「警備に伴うお願い」（2025年8月20日更新）'
d = Deck(6, '06 第6時限 巡回（12/20 現任教育）', '14:00–14:55',
 '第6時限｜業務別教育 ロ 巡回の方法 / Period 6 | Job-Specific Training: Patrol',
 '巡回', 'Patrol', LOGO)
d.section('表紙')
d.cover('第6時限 ｜ 業務別教育 ロ', 'Period 6 | Job-Specific Training, Item Ro', '巡回', 'Patrol',
 '人・物・情報を見て、記録し、報告する', 'Look at People, Things and Information — Then Record and Report',
 '14:00–14:55（55分）。施行規則第38条第3項の表（法第2条第1項第1号の警備業務）の業務別教育 ロ「巡回の方法に関すること」。')
d.section('巡回で何を見るか')
d.rows('p6-scope', '巡回で見るもの', 'What to Look at on Patrol', [
 ('人：不自然な行動をしている人、体調の悪い人、立入りできない場所にいる人', 'People: anyone acting oddly, anyone unwell, anyone in an area they may not enter.'),
 ('物：避難経路をふさぐ物、放置された物・落とし物、設備の異常', 'Things: items blocking escape routes, left or lost items, equipment problems.'),
 ('情報：机の上に出たままの書類、施錠されていない書庫、ロックされていない画面', 'Information: papers left on desks, unlocked cabinets, unlocked screens.'),
 ('巡回で担当する範囲は、契約の概要の書面の「担当業務」に基づく（施行規則第33条第1号ニ）', 'What you cover on patrol is based on the “tasks” in the contract summary (Ordinance Art. 33, No. 1, Ni).'),
], '警備業法施行規則 第33条第1号ニ、第38条第3項。' + DEC,
 '0–4分。01〜03は3つの問いの①「何を守っているのか（People / Asset / Reputation）」に対応する（指導教育責任者の方針）。不審者・不審物の詳細は第7時限、消防用設備は第8時限、情報資産は第9時限で扱う。',
 sop=('巡回の範囲と経路は、' + SOP_JA, 'For your patrol area and route, follow the contract and the Site SOP based on it.'))
d.rows('p6-plan', '自分の現場で確かめる：巡回の前に', 'Check at Your Own Site: Before Patrol', [
 ('巡回の経路と時刻。立ち入ってはいけない区域はどこか', 'What is the route and timing? Which areas must you not enter?'),
 ('施錠・消灯は、確認だけか、自分で行うか。鍵の受け渡しの手順は', 'Do you only check locks and lights, or do them yourself? How are keys handed over?'),
 ('異常を見つけたとき、誰に、何で連絡するか（無線・電話・防災センター）', 'If you find a problem, who do you contact, and how (radio, phone, control room)?'),
 ('巡回記録の様式と、引継ぎの方法', 'What is the patrol record form, and how do you hand over?'),
], '警備業法施行規則 第33条第1号ニ・チ・ヌ',
 '4–8分。1問ずつ受講者に答えさせる。答えられない項目は、上長と Site SOP で確かめるよう伝える。施行規則第33条第1号：ニ 警備員の人数及び担当業務、チ 鍵の管理に関する事項、ヌ 報告の方法、頻度及び時期。',
 sop=('巡回の手順と記録は、' + SOP_JA, 'For patrol procedures and records, follow the contract and the Site SOP based on it.'))
d.section('避難経路と消防用設備')
d.rows('p6-fire', '避難経路と防火戸（消防法第8条の2の4）', 'Escape Routes and Fire Doors (Fire Service Act Art. 8-2-4)', [
 ('廊下・階段・避難口などに、避難の支障になる物件が放置されないよう管理する', 'Corridors, stairs and exits must be kept free of items that block escape.'),
 ('防火戸について、閉鎖の支障になる物件が放置されないよう管理する', 'Fire doors must be kept free of items that stop them from closing.'),
 ('この管理は、防火対象物の管理について権原を有する者（管理権原者）の義務', 'This is a duty of the person with authority to manage the building.'),
 ('非常口や避難経路を点検し、実際に避難できるか確かめる（警視庁）', 'Check exits and escape routes to make sure people can actually escape (Tokyo police).'),
], '消防法 第8条の2の4。' + MPD_S,
 '8–13分。04は警視庁「警備に伴うお願い」の「避難誘導等の準備」の記載（施設管理者へのお願い）。同ページ：避難する際、経路に物が置いてあったり、破損しているとスムーズに避難することができない。警備員は、管理権原者の補助者として、見つけた物件を記録し報告する。物を動かすか、誰が動かすかは Site SOP による。',
 sop=('見つけたときの対応は、' + SOP_JA, 'When you find items on escape routes or fire door problems, follow the contract and the Site SOP based on it.'))
d.cards('p6-equip', '消防用設備等を巡回で見る', 'Checking Fire Equipment on Patrol', [
 {'num':'01','h':'消防用設備等の種類（消防法施行令第7条）','hen':'Types of Fire Equipment','items':[
  ('消火設備：消火器、屋内消火栓設備、スプリンクラー設備など','Firefighting: extinguishers, indoor hydrants, sprinklers, etc.'),
  ('警報設備：自動火災報知設備、非常ベル、放送設備など','Alarms: automatic fire alarms, emergency bells, PA systems, etc.'),
  ('避難設備：避難器具、誘導灯及び誘導標識','Escape: escape equipment, exit lights and exit signs.')]},
 {'num':'02','h':'設置・維持と点検','hen':'Installation, Maintenance and Inspection','items':[
  ('関係者は、技術上の基準に従って設置し、維持しなければならない（消防法第17条第1項）','The people concerned must install and maintain it to technical standards (Art. 17).'),
  ('定期の点検と報告は、消防設備士などの資格者又は関係者が行う（第17条の3の3）','Regular inspection is done by qualified people or the people concerned (Art. 17-3-3).')]},
], '消防法 第17条第1項、第17条の3の3。消防法施行令 第7条',
 '13–16分。警備員の巡回では、設備の前に物が置かれていないか、表示灯や設備に見て分かる異常がないかを見る。点検そのものは資格者などが行う。操作の方法は第8時限。どこまで見るかは Site SOP による。')
d.section('人・物・情報')
d.rows('p6-person', '巡回中に人に声をかけるとき', 'Speaking to People on Patrol', [
 ('警備員に特別な権限はない。声かけは、協力のお願いとして行う（警備業法第15条）', 'Guards have no special powers. Speaking to someone is a request for cooperation (Art. 15).'),
 ('疑うべき具体的な理由なく、携帯品の提出や身元の説明を求めない', 'Do not ask for belongings or identity without a specific reason to suspect someone.'),
 ('立入りできない場所にいる人には、用件を聞き、許可された場所へ案内する', 'If someone is in an area they may not enter, ask why, and guide them to an allowed area.'),
 ('体調の悪い人を見つけたら、人命を先にする。119番と上長への連絡（第4時限）', 'If someone is unwell, life comes first: call 119 and contact your supervisor (Period 4).'),
], '警備業法 第15条。警察庁「警備業法等の解釈運用基準について」第14 2。' + DEC,
 '16–19分。03は、施設の管理権者の補助者として行う案内。相手が退去の求めに応じない場合は刑法第130条（不退去）に当たりうるが、警備員が力で排除しない。対応は第10時限（De-escalation）。04は判断の順序（人命が先）。',
 sop=('声かけと案内の手順は、' + SOP_JA, 'For speaking to and guiding people, follow the contract and the Site SOP based on it.'))
d.rows('p6-info', '巡回で見つけた情報資産', 'Information Assets Found on Patrol', [
 ('机の上に出たままの書類、施錠されていない書庫、ロックされていない画面を見つけたら記録する', 'Record any papers left on desks, unlocked cabinets or unlocked screens.'),
 ('書類の中身を読まない。画面を操作しない', 'Do not read the documents. Do not touch the screen.'),
 ('書類を片付けるか、そのまま報告するかは、Site SOP の定めによる', 'Whether to put papers away or only report them follows the Site SOP.'),
 ('来訪者名簿など個人情報を含む物は、特に注意して扱う（個人情報保護法第2条第1項）', 'Take special care with items containing personal information, such as visitor lists (APPI Art. 2).'),
], DEC + '。個人情報の保護に関する法律 第2条第1項',
 '19–23分。コーポレートセキュリティは企業のビジネスを守る。そのため情報資産を大事に扱う（指導教育責任者の定義）。営業秘密（不正競争防止法）など情報資産の詳細は第9時限。',
 sop=('情報資産を見つけたときの扱いは、' + SOP_JA, 'For handling information assets you find, follow the contract and the Site SOP based on it.'))
d.rows('p6-lost', '巡回中に見つけた物（遺失物法）', 'Items Found on Patrol (Lost Property Act)', [
 ('他人の置き去った物は、発見した時点で「拾得」になる（第2条第2項）', 'For an item someone left behind, finding it counts as “finding” (shūtoku) (Art. 2, para. 2).'),
 ('施設で拾得した人は、速やかに施設占有者に交付する（第4条第2項）', 'A person who finds an item in a facility must quickly hand it to the facility occupant (Art. 4, para. 2).'),
 ('所持が禁止されている物、犯人が占有していたと認められる物は、速やかに警察署長に提出する（第4条第1項ただし書）', 'Illegal items, or items a criminal seems to have held, go quickly to the police (Art. 4, para. 1).'),
 ('持ち主が分からず、不審物に当たる様子があるときは、触らない（第7時限）', 'If the owner is unknown and it looks like a suspicious object, do not touch it (Period 7).'),
], '遺失物法 第2条第2項、第4条第1項・第2項。' + MPD_S,
 '23–26分。施設占有者の義務（1週間以内の提出など）は第3時限で扱った。誰が施設占有者に当たるか、警備員がどこまで扱うかは Site SOP による。04の不審物の例（持ち主が不明な放置された荷物など）は警視庁「警備に伴うお願い」。',
 sop=('拾得物の受け取りと引継ぎは、' + SOP_JA, 'For receiving and handing over found items, follow the contract and the Site SOP based on it.'))
d.rows('p6-record', '巡回の記録と報告', 'Patrol Records and Reports', [
 ('時刻と場所', 'The time and place.'),
 ('見たもの・聞いたこと（分けて書く）', 'What you saw and what you heard — written separately.'),
 ('とった措置（誰に連絡したか、何を動かしたか）', 'What you did: who you contacted, what you moved.'),
 ('次の勤務者へ引き継ぐこと', 'What the next guard needs to know.'),
], '警備業法施行規則 第33条第1号ヌ。' + DEC,
 '26–29分。報告の方法、頻度及び時期は、契約の概要の書面に書く事項（施行規則第33条第1号ヌ）。記録の項目と様式は Site SOP による。見たことと聞いたことを分けるのは第3・第4時限と同じ。',
 sop=('記録の様式と報告の時期は、' + SOP_JA, 'For record forms and when to report, follow the contract and the Site SOP based on it.'))
d.section('TTX と DEBRIEF')
d.ttx('開いたままの防火戸', 'The Fire Door Held Open',
 '22時、一人で夜間巡回。12階の非常階段の防火戸が、ドアストッパーで開いたまま固定されている。近くで社員Hが段ボールを運び出していて「あと30分で終わるから外さないで」と言う。段ボールは避難口の前に積まれている。Hの机には「社外秘」と書かれた書類が広がっている。',
 '10 p.m. You are patrolling alone. On the 12th floor, the fire door to the emergency stairs is held open with a door stop. Employee H is carrying out boxes and says, “I’ll be done in 30 minutes. Don’t remove it.” Boxes are piled in front of the exit. On H’s desk, papers marked “Confidential” are spread out.',
 [('防火戸のストッパーを、どうするか', 'What do you do about the door stop on the fire door?'),
  ('Hの「外さないで」に、どう応えるか', 'How do you answer H’s “Don’t remove it”?'),
  ('机の上の「社外秘」の書類を、どうするか', 'What do you do about the “Confidential” papers on the desk?'),
  ('何を記録し、誰に報告するか', 'What do you record, and who do you report to?')],
 '29–39分（TTX 約10分）。判断がぶつかる要素：消防法上の管理（防火戸・避難口）と社員の作業の要望、情報資産の放置と社員本人がその場にいること、一人勤務で巡回の時刻が遅れること。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'防火戸のストッパー ／ The door stop','a':[
  ('防火戸に閉鎖の支障になる物件を置かないよう管理するのは、管理権原者の義務（消防法第8条の2の4）','Keeping fire doors free of obstacles is the building manager’s legal duty (Art. 8-2-4).'),
  ('Hに理由を伝え、ストッパーを外すよう頼む。避難口の前の段ボールも移してもらう','Explain why, and ask H to remove the door stop and move the boxes from the exit.')]},
 {'num':'02','q':'「外さないで」 ／ “Don’t remove it”','a':[
  ('判断の順序：人命（避難）→ 法令（消防法）→ 契約内容と Site SOP → 社員の要望','Order of judgment: life (escape), law (Fire Service Act), contract and SOP, then the employee’s wishes.'),
  ('Hが応じないときは、力で外させず、すぐ上長と防火管理の担当者に連絡して判断を仰ぐ','If H refuses, do not force it. Contact your supervisor and the fire safety person at once.')]},
], '消防法 第8条の2の4。' + DEC + '（判断の順序）。架空シナリオ',
 '解答例（講師確認用の案）。39–45分。警備員が自分でストッパーを外してよいか、誰が防火管理の担当者かは Site SOP による [要確認]。')
d.debrief(2, [
 {'num':'03','q':'「社外秘」の書類 ／ The papers','a':[
  ('書類を読まない。Hがその場にいるので、出たままであることをHに伝える','Do not read them. H is there, so tell H the papers are left out.'),
  ('Hが離れたあとも出たままなら、Site SOP に沿って記録し報告する','If they are still out after H leaves, record and report as the Site SOP says.')]},
 {'num':'04','q':'記録と報告 ／ Records and reports','a':[
  ('時刻、場所、防火戸と段ボールの状態、Hへの依頼とHの返答（そのまま）、書類の状態','Time, place, the door and boxes, what you asked and H’s exact answer, the papers.'),
  ('上長と防火管理の担当者へ。巡回の時刻が遅れたことも記録する','Report to your supervisor and the fire safety person. Also record that your patrol ran late.')]},
], '警備業法施行規則 第33条第1号ヌ。' + DEC + '。架空シナリオ',
 '解答例（講師確認用の案）。45–50分。',
 final=('避難と防火戸が先。理由を伝えて外してもらい、応じなければ力で外させず上長へ。書類は読まず、伝えて記録する', 'Escape and the fire door come first. Explain and ask; if refused, do not force it — call your supervisor. Do not read the papers; tell H and record.'))
d.section('まとめとソース')
d.summary([
 ('巡回では、人・物・情報を見る。範囲は契約内容と Site SOP による', 'On patrol, look at people, things and information. Your area follows the contract and SOP.'),
 ('避難経路と防火戸に物を置かせない管理は、消防法上の管理権原者の義務。見つけたら記録し報告する', 'Keeping escape routes and fire doors clear is a legal duty of the building manager. Record and report what you find.'),
 ('声かけはお願い。拾得物は施設占有者へ。不審物には触らない', 'Speaking to people is a request. Found items go to the facility occupant. Do not touch suspicious objects.'),
], ('次の時限','NEXT'), '第7時限：不審者・不審物。何を不審と見て、どう通報し、何をしてはいけないか',
 'Period 7: Suspicious people and objects — what counts as suspicious, how to report, and what not to do.',
 '50–55分。休憩 14:55–15:00。')
d.sources([
 ('警備業法　第15条。警備業法施行規則　第33条第1号、第38条第3項', 'Security Business Act; Ordinance for Enforcement'),
 ('消防法　第8条の2の4、第17条第1項、第17条の3の3。消防法施行令　第7条', 'Fire Service Act; Order for Enforcement of the Fire Service Act'),
 ('遺失物法　第2条第2項、第4条第1項・第2項。個人情報の保護に関する法律　第2条第1項', 'Lost Property Act; Act on the Protection of Personal Information'),
 ('警察庁「警備業法等の解釈運用基準について」（2024年6月27日）第14 2', 'National Police Agency, Interpretation and Application Standards (June 27, 2024)'),
 (MPD_S, 'Metropolitan Police Department, Requests Regarding Security'),
 (DEC + '：判断の順序、コーポレートセキュリティの定義', 'Decision by the Chief Training Instructor (December 12, 2026)'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
out(d)
