import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Deck
from common import SOP_JA, DEC, LOGO, out
NAVI = '初田製作所 Bosai Navit「消火器の種類＆設置基準をくわしく解説いたします。」（指導教育責任者提供）'
HYD = '全国消防点検.com「屋内消火栓とはどんなもの？画像付きで解説」（指導教育責任者提供）'
JMA = '気象庁「地震から身を守るために」'
TFD_J = '東京消防庁「自衛消防活動要領　自衛消防活動の基本的な流れ～避難誘導～」'
DEC0813 = '指導教育責任者の確認（2026年8月13日）'
d = Deck(8, '08 第8時限 警報装置その他の機器（12/20 現任教育）', '16:00–16:55',
 '第8時限｜業務別教育 ハ 警報装置その他の機器の使用方法 / Period 8 | Job-Specific Training: Alarms and Equipment',
 '警報装置その他の機器', 'Alarms and Equipment', LOGO)
d.section('表紙')
d.cover('第8時限 ｜ 業務別教育 ハ', 'Period 8 | Job-Specific Training, Item Ha', '警報装置その他の機器', 'Alarms and Other Equipment',
 '消防用設備・防犯の機器と、地震のときの行動', 'Fire Equipment, Security Equipment, and What to Do in an Earthquake',
 '16:00–16:55（55分）。施行規則第38条第3項の表（法第2条第1項第1号の警備業務）の業務別教育 ハ「警報装置その他当該警備業務を実施するために使用する機器の使用方法に関すること」。')
d.section('この時限の範囲と、消防用設備等')
d.rows('p8-scope', 'この時限の範囲', 'Scope of This Period', [
 ('教育事項 ハ：警報装置その他当該警備業務を実施するために使用する機器の使用方法', 'Item Ha: how to use alarms and other equipment used in security work.'),
 ('警備業務で使用する機器又は各種資機材は、契約の概要の書面に書く事項の一つ（施行規則第33条第1号ト）', 'Equipment used in the work is one of the items in the contract summary (Ordinance Art. 33, No. 1, To).'),
 ('この時限：消防用設備等（消火器・屋内消火栓・自動火災報知設備）、防犯の機器、地震', 'This period: fire equipment (extinguishers, hydrants, fire alarms), security equipment, earthquakes.'),
 ('役割分担：119番と避難誘導は第4時限、巡回での設備の確認は第6時限', 'Division of topics: 119 and evacuation in Period 4; checking equipment on patrol in Period 6.'),
], '警備業法施行規則 第33条第1号ト、第38条第3項',
 '0–3分。機器の種類と操作は現場ごとに違う。この時限は、法令と公的資料・提供資料で共通する内容を確かめ、現場の機器は「自分の現場で確かめる」問いで扱う。')
d.rows('p8-types', '消防用設備等の種類（消防法施行令第7条）', 'Types of Fire Equipment (Fire Service Order Art. 7)', [
 ('消火設備：消火器、屋内消火栓設備、スプリンクラー設備、屋外消火栓設備など', 'Firefighting equipment: extinguishers, indoor hydrants, sprinklers, outdoor hydrants, etc.'),
 ('警報設備：自動火災報知設備、漏電火災警報器、非常ベル、自動式サイレン、放送設備など', 'Alarm equipment: automatic fire alarms, earth leakage alarms, emergency bells, sirens, PA systems, etc.'),
 ('避難設備：避難はしご・救助袋・緩降機などの避難器具、誘導灯及び誘導標識', 'Escape equipment: ladders, chutes, descending devices, exit lights and signs.'),
 ('消火活動上必要な施設：排煙設備、連結散水設備、連結送水管、非常コンセント設備、無線通信補助設備', 'Facilities for firefighters: smoke exhaust, sprinkler connections, standpipes, emergency outlets, radio support.'),
], '消防法 第17条第1項。消防法施行令 第7条',
 '3–7分。関係者は、消防用設備等を技術上の基準に従って設置し、維持する（消防法第17条第1項）。定期の点検は資格者などが行う（第17条の3の3。第6時限）。')
d.section('消火器と屋内消火栓')
d.cards('p8-ext', '火災の区分と、消火器の種類', 'Types of Fire, and Types of Extinguishers', [
 {'num':'01','h':'火災の区分','hen':'Types of Fire','items':[
  ('A 普通火災：木製品、紙・繊維製品、ゴム、合成樹脂など','A — Ordinary fire: wood, paper, cloth, rubber, plastics.'),
  ('B 油火災：ガソリン、天ぷら油、灯油、アルコール類など','B — Oil fire: gasoline, cooking oil, kerosene, alcohol.'),
  ('C 電気火災：通電中の電線被覆など','C — Electrical fire: live wire coverings, etc.')]},
 {'num':'02','h':'消火器の種類と適応火災','hen':'Extinguishers and the Fires They Fit','items':[
  ('粉末（ABC）：A・B・C。強化液：A・B・C','Powder (ABC): A, B, C. Strengthened liquid: A, B, C.'),
  ('ピュアウォーター（純水）：A・C。残留物がほとんどない（サーバ室など）','Pure water: A, C. Leaves almost nothing behind (server rooms).'),
  ('二酸化炭素：B・C（電気室など）。泡：A・B','Carbon dioxide: B, C (electrical rooms). Foam: A, B.')]},
], NAVI,
 '7–12分。消火器の本体には適応火災の表示がある。設置本数の算定は防火管理者・消防設備士の領域で、警備員は「自分の現場にどの種類の消火器が、どこに、何本あるか」を把握する（' + DEC0813 + '）。二酸化炭素消火器は窒息効果で消火する（同資料）。')
d.rows('p8-hyd1', '屋内消火栓とは', 'What an Indoor Fire Hydrant Is', [
 ('建物内の火災の消火に用いる設備。廊下や階段周辺の壁に埋め込まれるように設置されている', 'Equipment for putting out fires inside a building, set into walls near corridors and stairs.'),
 ('格納箱に開閉弁・ホース・ノズル。消火栓ポンプ・配管・非常用電源などが連結されている', 'The box holds a valve, hose and nozzle, connected to a pump, pipes and emergency power.'),
 ('消火器では消火できないような火災にも対応できることを想定した設備', 'It is meant for fires that extinguishers cannot put out.'),
 ('屋内消火栓は一般の人が操作する初期消火の設備。連結送水管は消防隊が使う設備', 'Indoor hydrants are for first firefighting by ordinary people. Standpipes are for firefighters.'),
], HYD,
 '12–15分。屋内消火栓は消防法施行令第7条第2項第2号の消火設備。')
d.rows('p8-hyd2', '屋内消火栓の4種類', 'Four Types of Indoor Fire Hydrants', [
 ('1号消火栓：2名以上で操作。平型ホース（折りたたみ式）。警戒半径25m', 'No. 1: two or more people. Flat hose (folded). Covers a 25 m radius.'),
 ('易操作性1号消火栓：1名で操作。保形ホース（筒状）。警戒半径25m', 'Easy-to-use No. 1: one person. Round hose. Covers 25 m.'),
 ('2号型消火栓：1名で操作。保形ホース 全長20m。警戒半径15m', 'No. 2: one person. Round hose, 20 m long. Covers 15 m.'),
 ('広範囲型2号消火栓：1名で操作。保形ホース 全長30m', 'Wide-range No. 2: one person. Round hose, 30 m long.'),
], HYD,
 '15–19分。見分け方：1号とその他はホースの形状（平型か保形ホースか）。1号が2名以上なのは、放水の反動で怪我をする恐れがあり、平型ホースの取り回しが困難なため（同資料）。自分の現場の消火栓が何号かを確かめておく。',
 sop=('消火栓を使うか、誰が使うかは、' + SOP_JA, 'Whether and who uses a hydrant follows the contract and the Site SOP based on it.'))
d.rows('p8-hyd3', '屋内消火栓：放水までの流れ', 'Indoor Hydrant: Steps to Spray Water', [
 ('自動火災報知設備の作動、又は起動装置の操作で、加圧送水装置（消火栓ポンプ）が起動する', 'The pump starts when the fire alarm works or the start device is used.'),
 ('ホースとノズルを格納箱から取り出す', 'Take the hose and nozzle out of the box.'),
 ('必要に応じて開閉弁を操作し、放水の準備をする', 'Open the valve if needed, and get ready.'),
 ('ノズルのバルブを開いて放水を始める。放水準備までは1分以内に対応できることが求められる', 'Open the nozzle valve to spray. You should be ready within one minute.'),
], HYD,
 '19–22分。同資料の6段階（起動、水源から加圧送水装置、配管で格納箱へ、取り出し、開閉弁、放水）を、操作する人の動きに沿って4つにまとめた。')
d.section('警報設備・防犯の機器・地震')
d.rows('p8-alarm', '自分の現場で確かめる：自動火災報知設備', 'Check at Your Own Site: Automatic Fire Alarm', [
 ('受信機はどこにあり、発報した場所（警戒区域）はどう表示されるか', 'Where is the control panel, and how does it show where the alarm went off?'),
 ('発報したら、誰が現場を確かめに行くか。防災センターを空けてよいか', 'When it goes off, who checks the site? May you leave the control room?'),
 ('ベルの停止・復旧の操作は誰がするか。非常放送は誰が流すか', 'Who stops and resets the bell? Who makes emergency announcements?'),
 ('自衛消防の本部隊の役割：火災の発見、119番通報、避難誘導、消防隊への情報提供', 'Headquarters team roles: finding fire, calling 119, guiding evacuation, informing firefighters.'),
], TFD_J + '。消防法施行令 第7条第3項',
 '22–26分。01〜03は受講者に1問ずつ答えさせる。04は東京消防庁の資料（本部隊は警備室や管理人室などに勤務する人で構成）。自分の現場での役割は消防計画と Site SOP で確かめる [要確認]。',
 sop=('発報時の手順と役割は、' + SOP_JA + '（消防計画を含む）', 'For alarm procedures and roles, follow the contract and the Site SOP, including the fire plan.'))
d.rows('p8-security', '自分の現場で確かめる：防犯の機器', 'Check at Your Own Site: Security Equipment', [
 ('入退室管理（カード・ゲート）、防犯カメラ、警報装置。どの機器を、誰が操作できるか', 'Access control, cameras, alarms: which can you operate, and who else can?'),
 ('警報が出たとき、表示をどう読み、誰に、何で連絡するか', 'When an alarm appears, how do you read it, and who do you contact, and how?'),
 ('防犯カメラの映像を、誰に、どの手続で見せてよいか', 'Who may see camera footage, and by what procedure?'),
 ('機器が故障したとき、どこに連絡し、その間どう代わりに警戒するか', 'If equipment fails, who do you call, and how do you cover in the meantime?'),
], '警備業法施行規則 第33条第1号ト',
 '26–29分。使用する機器は契約の概要の書面に書かれる（施行規則第33条第1号ト）。操作の権限と手順は Site SOP による。映像の提供は第9時限（情報資産）とつながる。',
 sop=('機器の操作と映像の扱いは、' + SOP_JA, 'For using equipment and handling footage, follow the contract and the Site SOP based on it.'))
d.rows('p8-quake', '地震のとき：まず身の安全', 'In an Earthquake: Protect Yourself First', [
 ('緊急地震速報を見聞きしたり、揺れを感じたりしたら、あわてず、まず身の安全を確保する', 'If you get an earthquake early warning or feel shaking, stay calm and protect yourself first.'),
 ('頭部を保護し、丈夫な机の下など安全な場所に避難する。あわてて外へとびださない', 'Protect your head and get under a strong desk or to a safe place. Do not rush outside.'),
 ('エレベーターでは、最寄の階に停止させ、すぐに降りる', 'In an elevator, stop at the nearest floor and get out at once.'),
 ('屋外では、ブロック塀などの倒壊、看板や割れたガラスの落下に注意する', 'Outside, watch for falling walls, signs and broken glass.'),
], JMA,
 '29–32分。気象庁の「安全を確保するための行動例」（家庭・屋外・エレベーターの例）。揺れが収まった後の点検・館内放送・避難の判断は、消防計画と Site SOP による。',
 sop=('揺れの後の点検と避難は、' + SOP_JA, 'For checks and evacuation after shaking, follow the contract and the Site SOP based on it.'))
d.rows('p8-line', '警備員としての線引き', 'Where Guards Draw the Line', [
 ('自分の現場に、どの種類の消火器がどこに何本あるか、屋内消火栓は何号かを把握する', 'Know which extinguishers are where at your site, and which type of hydrant you have.'),
 ('1号消火栓は2名以上で操作する。一人で扱わない', 'A No. 1 hydrant needs two or more people. Do not use one alone.'),
 ('操作方法を知らない設備には触れない', 'Do not touch equipment you do not know how to use.'),
 ('サーバ室・電気室などの専用の消火器を、持ち出さない・入れ替えない', 'Do not take away or swap the special extinguishers in server or electrical rooms.'),
], DEC0813 + '。' + HYD,
 '32–34分。2026年8月13日に指導教育責任者が確認した「警備員としての線引き」（提供資料の記事外の追記）。')
d.section('TTX と DEBRIEF')
d.ttx('「また誤報でしょう」', '“It’s Another False Alarm”',
 '16時、防災センターに一人。自動火災報知設備の受信機が7階の発報を表示し、ベルが鳴る。総務の社員から内線で「先週も誤報だった。ベルを止めて」。同時に7階の社員から「給湯室が焦げ臭い。煙は見えない」と電話。7階では来訪者10人が会議中。',
 '4 p.m. You are alone in the control room. The fire alarm panel shows an alarm on the 7th floor, and the bell rings. A General Affairs employee calls: “It was a false alarm last week too. Stop the bell.” At the same time, a 7th-floor employee calls: “The kitchenette smells burnt. No smoke.” Ten visitors are in a meeting on the 7th floor.',
 [('「ベルを止めて」に、どう応えるか', 'How do you answer “Stop the bell”?'),
  ('7階の確認を、誰に、どう頼むか。防災センターを空けるか', 'Who checks the 7th floor, and how do you ask? Do you leave the control room?'),
  ('119番を、いつ、何を伝えてかけるか', 'When do you call 119, and what do you say?'),
  ('7階の来訪者と社員に、何を伝えるか', 'What do you tell the visitors and staff on the 7th floor?')],
 '34–44分（TTX 約10分）。判断がぶつかる要素：誤報と決めつけたい依頼者側の要望と火災の可能性（焦げ臭い）、一人で防災センターを離れられないことと現場確認、来訪者がいる階であること。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'「ベルを止めて」 ／ “Stop the bell”','a':[
  ('誤報と決めつけない。焦げ臭いという情報がある。判断の順序は人命が先','Do not assume it is false. There is a burning smell. Life comes first.'),
  ('ベルの停止を誰が判断するかは消防計画と Site SOP による。その場の依頼だけで止めない','Who decides to stop the bell follows the fire plan and SOP — not a request on the phone.')]},
 {'num':'02','q':'7階の確認 ／ Checking the 7th floor','a':[
  ('火災の確認は、火災が発生した場所の事業所の人（地区隊）の役割。7階の社員に確認を頼む','Checking the fire is the area team’s role. Ask the 7th-floor staff to check.'),
  ('防災センターを空けるかは Site SOP による。上長に応援を求める','Whether you may leave the control room follows the SOP. Ask your supervisor for help.')]},
], TFD_J + '。' + DEC + '（判断の順序）。架空シナリオ',
 '解答例（講師確認用の案）。44–48分。地区隊・本部隊の編成は東京消防庁の資料による。自分の現場の自衛消防組織の編成は消防計画で確かめる [要確認]。')
d.debrief(2, [
 {'num':'03','q':'119番 ／ Calling 119','a':[
  ('火災を確認したら、すぐ119番：「火事です」、区市町村からの住所、ビル名と7階、何が燃えているか','Once fire is confirmed, call 119: “Kaji desu,” the address, the building and 7th floor, what is burning.'),
  ('確認の前に通報するかは消防計画と Site SOP による。迷うときは人命を先にする','Whether to call before confirming follows the fire plan and SOP. When unsure, put life first.')]},
 {'num':'04','q':'7階への連絡 ／ The 7th floor','a':[
  ('事実をそのまま伝える：「7階で火災報知器が作動しました。確認しています」','Say only the facts: “The fire alarm went off on the 7th floor. We are checking.”'),
  ('避難の指示と放送は、消防計画で決められた人が行う。避難誘導は本部隊・地区隊の役割','Evacuation orders and announcements come from the people named in the fire plan.')]},
], '東京消防庁「119番通報の仕組み」。' + TFD_J + '。架空シナリオ',
 '解答例（講師確認用の案）。48–52分。03の伝え方は第4時限。04の放送文の例は講師の案で、実際の放送文は消防計画と Site SOP による [要確認]。',
 final=('誤報と決めつけずベルは独断で止めない。7階に確認を頼み、上長に応援を求める。火災なら119番', 'Do not assume a false alarm or stop the bell on request. Ask the 7th floor to check, call for help, and call 119 if there is fire.'))
d.section('まとめとソース')
d.summary([
 ('消防用設備等は、消火設備・警報設備・避難設備など。自分の現場の消火器と消火栓の種類と場所を把握する', 'Fire equipment includes firefighting, alarm and escape equipment. Know what is at your site and where.'),
 ('1号消火栓は2名以上。操作方法を知らない設備には触れない', 'A No. 1 hydrant needs two or more people. Do not touch equipment you do not know.'),
 ('地震はまず身の安全。発報・揺れの後の手順は消防計画と Site SOP による', 'In an earthquake, protect yourself first. After alarms or shaking, follow the fire plan and SOP.'),
], ('次の時限','NEXT'), '第9時限：コーポレートセキュリティ。専有部の警備で守るもの、情報資産、外部からの接触',
 'Period 9: Corporate security — what we protect in the company’s own space, information assets, and contact from outside.',
 '52–55分。休憩 16:55–17:00。')
d.sources([
 ('警備業法施行規則　第33条第1号ト、第38条第3項', 'Ordinance for Enforcement of the Security Business Act'),
 ('消防法　第17条第1項、第17条の3の3。消防法施行令　第7条', 'Fire Service Act; Order for Enforcement of the Fire Service Act'),
 ('Bosai Navit「消火器の種類＆設置基準」、全国消防点検.com「屋内消火栓とはどんなもの？」（指導教育責任者提供）', 'Bosai Navit; Zenkoku Shobo Tenken.com (provided by the Chief Training Instructor)'),
 (TFD_J + '。東京消防庁「119番通報の仕組み」', 'Tokyo Fire Department'),
 (JMA, 'Japan Meteorological Agency, Protecting Yourself from Earthquakes'),
 (DEC0813 + '。' + DEC + '：判断の順序。TTX：架空シナリオ', 'Chief Training Instructor (Aug 13 and Dec 12, 2026); TTX: fictional scenario'),
])
out(d)
