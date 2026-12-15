import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Deck
from common import SOP_JA, DEC, LOGO, out
MPD_S = '警視庁「警備に伴うお願い」（2025年8月20日更新）'
PAMPH = '警視庁パンフレット「テロを未然に防ぐ小さな勇気」'
d = Deck(7, '07 第7時限 不審者・不審物（12/20 現任教育）', '15:00–15:55',
 '第7時限｜業務別教育 ニ 不審者・不審物を発見した場合の措置 / Period 7 | Job-Specific Training: Suspicious People and Objects'.replace('を発見した場合の措置','').replace('Suspicious People and Objects','Suspicious Persons/Objects'),
 '不審者・不審物', 'Suspicious People and Objects', LOGO)
d.section('表紙')
d.cover('第7時限 ｜ 業務別教育 ニ', 'Period 7 | Job-Specific Training, Item Ni', '不審者・不審物', 'Suspicious People and Objects',
 '何を不審と見て、何を伝え、何をしないか', 'What Counts as Suspicious, What to Report, and What Not to Do',
 '15:00–15:55（55分）。施行規則第38条第3項の表（法第2条第1項第1号の警備業務）の業務別教育 ニ「不審者又は不審な物件を発見した場合にとるべき措置に関すること」。')
d.section('この時限の範囲と、不審者')
d.rows('p7-scope', 'この時限の範囲', 'Scope of This Period', [
 ('教育事項 ニ：不審者又は不審な物件を発見した場合にとるべき措置', 'Item Ni: what to do when you find a suspicious person or object.'),
 ('警視庁：不審者、不審物を発見した時などは、すぐに110番または最寄りの警察署まで通報を', 'Tokyo police: when you find a suspicious person or object, call 110 or the nearest police station right away.'),
 ('役割分担：権限の限界は第1・第3時限、110番は第4時限、遺失物は第3・第6時限', 'Division of topics: limits of powers in Periods 1 and 3, calling 110 in Period 4, lost items in Periods 3 and 6.'),
 ('この時限は、不審と見る目安、伝える特徴、してはいけないことを扱う', 'This period covers signs of suspicion, what details to report, and what not to do.'),
], '警備業法施行規則 第38条第3項。' + MPD_S,
 '0–3分。警視庁のページは、テロ等を未然に防ぐための情報提供と通報連絡の徹底を求めている。')
d.cards('p7-person', '「不審者」の例', 'Examples of Suspicious People', [
 {'num':'01','h':'行動','hen':'Behavior','items':[
  ('同じ場所を行ったり来たりするなど、不自然な行動をしている','Walking back and forth in the same place, or acting oddly.'),
  ('周囲を気にしながら施設の様子を窺っている','Watching the facility while looking around nervously.'),
  ('施設の防犯カメラ等の向きや、警備員の配置状況を確認している','Checking where cameras point or where guards are placed.')]},
 {'num':'02','h':'服装・車両・記録','hen':'Clothes, Vehicles, Recording','items':[
  ('場所や気候にそぐわない格好をしている','Wearing clothes that do not fit the place or weather.'),
  ('見慣れない車両が長時間駐車している','An unfamiliar vehicle parked for a long time.'),
  ('見慣れない人が施設周辺でメモや録音、写真やビデオ撮影をしている','An unfamiliar person taking notes, recording, photographing or filming near the facility.')]},
], MPD_S + '。' + PAMPH + ' 15頁',
 '3–8分。パンフレット15頁はほかに「服の下に何かを隠しているなど、見た目や動作が不自然である」「家庭ゴミに大量の薬品ビンなどを捨てている」「レンタカーや普段見ない車両が長時間駐車している」を挙げ、「上記の特徴は例示であり、これに限定するものではありません」としている。')
d.rows('p7-tell', '不審者を見つけた時に伝える特徴', 'Details to Report About a Suspicious Person', [
 ('年齢（見た目）、性別、服装（色、模様等）', 'Age (how old they look), sex, clothes (color, pattern).'),
 ('所持品、髪型、背格好、態度', 'What they carry, hair style, height and build, attitude.'),
 ('立ち去った方向', 'Which way they went.'),
 ('車両を使っている場合は、車種、色、型、ナンバー', 'If they use a vehicle: type, color, model and plate number.'),
], PAMPH + ' 14頁',
 '8–12分。パンフレット14頁：無理に追いかけたり、捕まえようとしたりしないようにお願いします。110番で伝える事項（何があったか、何分前か、場所など）は第4時限。',
 sop=('無理に追いかけない。誰が110番するかは、' + SOP_JA, 'Do not chase. Who calls 110 follows the contract and the Site SOP based on it.'))
d.rows('p7-limit', '不審者への対応の限界', 'Limits When Dealing with Suspicious People', [
 ('警備員に特別な権限はない（警備業法第15条）。声かけは協力のお願い', 'Guards have no special powers (Art. 15). Speaking to someone is a request.'),
 ('職務質問は、警察官の権限（警察官職務執行法第2条第1項）。警備員にはない', 'Questioning people on the street is a police power (Police Duties Act Art. 2). Guards do not have it.'),
 ('疑うべき具体的な理由なく、携帯品の提出を求めない（解釈運用基準 第14 2）', 'Do not ask for belongings without a specific reason to suspect someone.'),
 ('逮捕できるのは現行犯人だけ（刑事訴訟法第212条・第213条）。不審というだけでは逮捕できない', 'You may arrest only a person caught in the act (CCP Art. 212, 213). Being suspicious is not enough.'),
], '警備業法 第15条。警察官職務執行法 第2条第1項。警察庁「警備業法等の解釈運用基準について」第14 2。刑事訴訟法 第212条・第213条',
 '12–16分。現行犯人の要件は第3時限で扱った。不審者に声をかけるか、遠くから見て通報するかは、現場の状況と Site SOP による。')
d.rows('p7-laws', '不審者に関わる法令', 'Laws Related to Suspicious People', [
 ('刑法第130条：正当な理由なく建造物に侵入する。退去を求められても退去しない', 'Penal Code Art. 130: entering a building without good reason, or not leaving when asked.'),
 ('軽犯罪法第1条第2号：正当な理由なく、刃物・鉄棒など人の生命を害し身体に重大な害を加える器具を隠して携帯する', 'Minor Offenses Act Art. 1(2): secretly carrying knives, iron bars or similar weapons without good reason.'),
 ('軽犯罪法第1条第3号：正当な理由なく、合かぎ・のみ・ガラス切りなど建物に侵入する器具を隠して携帯する', 'Art. 1(3): secretly carrying duplicate keys, chisels, glass cutters or similar break-in tools without good reason.'),
 ('銃刀法第22条：業務その他正当な理由なく、刃体の長さが6cmを超える刃物を携帯してはならない（例外あり）', 'Swords Act Art. 22: carrying a knife with a blade over 6 cm without good reason is banned (with exceptions).'),
], '刑法 第130条。軽犯罪法 第1条第2号・第3号。銃砲刀剣類所持等取締法 第22条',
 '16–20分。条文の要約。これらに当たるかどうかを確かめるために、警備員が所持品を調べることはできない（第1時限・法第15条）。見たことを記録し、警察に伝える。銃刀法第22条ただし書：刃体8cm以下のはさみ・折りたたみ式ナイフなどで政令で定めるものは除く。')
d.section('不審物')
d.cards('p7-object', '「不審物」の例', 'Examples of Suspicious Objects', [
 {'num':'01','h':'置き方・包み方','hen':'How It Is Left or Wrapped','items':[
  ('放置された荷物等で、持ち主が不明である','A bag or package left with no known owner.'),
  ('発見されにくいように隠匿して置いてある','Hidden so it is hard to find.'),
  ('テープや紐等で厳重に包装、固定されている','Tightly wrapped or tied with tape or string.')]},
 {'num':'02','h':'音・臭い・いきさつ','hen':'Sound, Smell, Background','items':[
  ('中から機械音のようなものが聞こえる。火薬や薬品の臭いがする','A machine-like sound inside, or a smell of gunpowder or chemicals.'),
  ('脅迫やトラブルの後に不審物が発見された','Found after a threat or trouble.'),
  ('身に覚えがない荷物で、差出人もはっきりしない','A package you did not expect, with an unclear sender.')]},
], MPD_S,
 '20–24分。警視庁のページは「等」として例を挙げている。これに当たる物を見つけたら、すぐに110番または最寄りの警察署へ通報する（同ページ）。')
d.cards('p7-three', '不審物発見時の三原則と、伝えること', 'Three Rules for Suspicious Objects, and What to Report', [
 {'num':'01','h':'三原則','hen':'Three Rules','items':[
  ('爆発物：さわるな、ふむな、けとばすな','Explosives: do not touch, step on or kick (sawaruna, fumuna, ketobasuna).'),
  ('化学剤等：さわるな、かぐな、うごかすな','Chemicals: do not touch, smell or move (sawaruna, kaguna, ugokasuna).')]},
 {'num':'02','h':'通報で伝えること','hen':'What to Tell the Police','items':[
  ('種類（かばんやダンボール、紙袋など）、色、模様、形、大きさ','Type (bag, cardboard box, paper bag…), color, pattern, shape, size.'),
  ('置いてある場所、見つけた時間','Where it is, and when you found it.')]},
], PAMPH + ' 14頁',
 '24–28分。三原則と伝える事項は、パンフレット14頁「見つけた時は」の記載。',
 sop=('誰が110番し、周囲の人を誰が離すかは、' + SOP_JA, 'Who calls 110, and who moves people away, follow the contract and the Site SOP based on it.'))
d.rows('p7-kinds', '落とし物・私物・不審物を区別する', 'Telling Lost Items, Personal Items and Suspicious Objects Apart', [
 ('置き去られた物は、発見した時点で「拾得」になる（遺失物法第2条第2項）', 'An item left behind is “found” (shūtoku) when you discover it (Lost Property Act Art. 2).'),
 ('施設で拾得した物は施設占有者へ。所持禁止物・犯人が占有していたと認められる物は警察署長へ（第4条）', 'Items found in a facility go to the facility occupant. Illegal items, or a criminal’s items, go to the police (Art. 4).'),
 ('社員の私物に触るか、記録と報告だけかは、契約内容と Site SOP による', 'Whether you touch employees’ personal items, or only record and report, depends on the contract and SOP.'),
 ('不審物の例に当たる様子があれば、落とし物として扱わない。触らずに通報する', 'If it looks like a suspicious object, do not treat it as a lost item. Do not touch it; report it.'),
], '遺失物法 第2条第2項、第4条。' + MPD_S,
 '28–30分。持ち主を名乗る人が現れても、不審物の例に当たる様子があるときは、その場で渡さない・触らせない対応を Site SOP で確かめる [要確認]。')
d.section('TTX と DEBRIEF')
d.ttx('ソファの下の紙袋', 'The Paper Bag Under the Sofa',
 '17時、ロビー。受付横のソファの下に、テープで巻かれた紙袋がある。持ち主は分からない。社員Jが「私の忘れ物かも」と言って手を伸ばす。同じとき、1時間前に入館を断った男が、ガラス越しにロビーと防犯カメラを撮影している。ロビーには来訪者が5人いる。',
 '5 p.m., the lobby. Under the sofa next to reception there is a paper bag wrapped in tape. No one knows whose it is. Employee J says, “It might be mine,” and reaches for it. At the same time, a man you refused entry an hour ago is filming the lobby and cameras through the glass. Five visitors are in the lobby.',
 [('紙袋に、どう対応するか', 'How do you deal with the paper bag?'),
  ('手を伸ばした社員Jを、どうするか', 'What do you do about employee J reaching for it?'),
  ('撮影している男に、何をするか。何をしないか', 'What do you do about the man filming? What do you not do?'),
  ('誰に、何を、どの順で伝えるか', 'Who do you tell, what, and in what order?')],
 '30–40分（TTX 約10分）。判断がぶつかる要素：社員の私物かもしれない物と不審物の三原則、撮影している男への対応と警備員の権限の限界、一人で二つが同時に起きていること、来訪者がいること。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'紙袋 ／ The paper bag','a':[
  ('持ち主不明、テープで厳重に包装：不審物の例に当たる。三原則（さわるな、ふむな、けとばすな）','Unknown owner, tightly taped: it fits the examples. Follow the three rules.'),
  ('110番：種類（紙袋）、色、模様、形、大きさ、置いてある場所、見つけた時間','Call 110: type (paper bag), color, pattern, shape, size, place, time found.')]},
 {'num':'02','q':'社員J ／ Employee J','a':[
  ('「触らないでください」と止める。袋の特徴と中身を、触らずに言ってもらう','Say “Please don’t touch it.” Ask J to describe the bag and contents without touching.'),
  ('Jの物と確かめられないうちは、触らせない。判断は上長と Site SOP による','Until it is confirmed as J’s, do not let J touch it. Your supervisor and the SOP decide.')]},
], MPD_S + '。' + PAMPH + ' 14頁。架空シナリオ',
 '解答例（講師確認用の案）。40–45分。')
d.debrief(2, [
 {'num':'03','q':'撮影している男 ／ The man filming','a':[
  ('撮影は不審者の例に当たる。撮影をやめさせる権限はない（法第15条）。追いかけない','Filming fits the examples. You have no power to stop it (Art. 15). Do not chase.'),
  ('年齢（見た目）・性別・服装・所持品・立ち去った方向を記録し、110番で伝える','Record age, sex, clothes, belongings and direction, and tell 110.')]},
 {'num':'04','q':'伝える順序 ／ Order','a':[
  ('110番で紙袋と男の両方を伝える。次に上長と依頼者の担当者へ','Tell 110 about both the bag and the man. Then your supervisor and the client.'),
  ('来訪者を紙袋から離すか、誰が判断するかは Site SOP による','Whether to move visitors away, and who decides, follows the Site SOP.')]},
], '警備業法 第15条。' + PAMPH + ' 14・15頁。架空シナリオ',
 '解答例（講師確認用の案）。45–50分。来訪者をどこまで離すか、避難を誰が判断するかは Site SOP と警察の指示による [要確認]。',
 final=('紙袋には触らせず三原則。男は追わず特徴を記録。110番で両方を伝え、上長と依頼者へ', 'Do not let anyone touch the bag. Do not chase the man; record details. Tell 110 about both, then your supervisor and the client.'))
d.section('まとめとソース')
d.summary([
 ('不審者・不審物を見つけたら、すぐ110番。伝える特徴をそろえる', 'If you find a suspicious person or object, call 110 at once with the key details.'),
 ('不審者を無理に追いかけない・捕まえようとしない。所持品を調べる権限はない', 'Do not chase or try to catch a suspicious person. You have no power to search them.'),
 ('不審物は三原則：さわるな、ふむな、けとばすな（化学剤等は、さわるな、かぐな、うごかすな）', 'Three rules: do not touch, step on or kick (chemicals: do not touch, smell or move).'),
], ('次の時限','NEXT'), '第8時限：警報装置その他の機器。消防用設備・防災センターの機器と、地震のときの行動',
 'Period 8: Alarms and other equipment — fire equipment, control room equipment, and what to do in an earthquake.',
 '50–55分。休憩 15:55–16:00。')
d.sources([
 ('警備業法　第15条。警備業法施行規則　第38条第3項。刑法　第130条', 'Security Business Act; Ordinance; Penal Code'),
 ('刑事訴訟法　第212条・第213条。警察官職務執行法　第2条第1項', 'Code of Criminal Procedure; Police Duties Execution Act'),
 ('軽犯罪法　第1条第2号・第3号。銃砲刀剣類所持等取締法　第22条', 'Minor Offenses Act; Swords and Firearms Control Act'),
 ('遺失物法　第2条第2項、第4条', 'Lost Property Act'),
 ('警察庁「警備業法等の解釈運用基準について」（2024年6月27日）第14 2', 'National Police Agency, Interpretation and Application Standards (June 27, 2024)'),
 (MPD_S + '。' + PAMPH + ' 14・15頁', 'Metropolitan Police Department, Requests Regarding Security; anti-terrorism pamphlet'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
out(d)
