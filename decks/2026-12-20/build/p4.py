import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Deck
from common import SOP_JA, DEC, DEC14, LOGO, out
UNYO = '警察庁「警備業法等の解釈運用基準について」'
MPD = '警視庁「こんなときこそ110番」'
TFD = '東京消防庁「119番通報の仕組み」'
KOSYU = '警察庁「警備員指導教育責任者講習及び機械警備業務管理者講習の運用について」（2024年6月27日）'
d = Deck(4, '04 第4時限 通報と現場保存（12/20 現任教育）', '11:00–11:55',
 '第4時限｜基本教育 ハ 応急の措置 / Period 4 | Basic Training: Emergency Response',
 '通報と現場保存', 'Calling and the Scene', LOGO)
d.section('表紙')
d.cover('第4時限 ｜ 基本教育 ハ', 'Period 4 | Basic Training, Item Ha', '通報と現場保存', 'Calling for Help and Keeping the Scene',
 '110番・119番と、警察官が来るまでに行うこと', 'Calling 110 and 119, and What to Do Until the Police Arrive',
 '11:00–11:55（55分）。施行規則第38条第2項の表 二の項（現任）の基本教育 ハ「事故の発生時における警察機関への連絡その他応急の措置に関すること」。同表の備考二により、ハは講義と実技訓練で行う。この講習では応急手当の実技は行わない（指導教育責任者の決定、2026年12月14日）。実技の部分をどこで行うかは指導教育責任者が決める。')
d.section('応急の措置と、110番')
d.cards('p4-scope', '「応急の措置」とは', 'What “Emergency Response” Means', [
 {'num':'01','h':'教育事項の中身','hen':'What the Item Covers','items':[
  ('警察機関への連絡のほか、負傷者に対する応急手当、避難誘導等をいう','It covers contacting the police, first aid for injured people, guiding evacuation, and so on.')]},
 {'num':'02','h':'警察庁が示す講義の内容','hen':'Lecture Topics Set by the National Police Agency','items':[
  ('警察機関への連絡の方法','How to contact the police'),
  ('現場保存の方法','How to keep the scene as it is'),
  ('避難誘導の方法','How to guide evacuation')]},
], UNYO + ' 第20 2(4)。' + KOSYU + ' 別添',
 '0–3分。02は、警備員指導教育責任者講習の講習科目「警備業務に係る基本的な知識及び技能に関すること」の講義内容。警備員教育の内容の参考として示す。救急法・護身術は同講習では実技訓練。')
d.rows('p4-110', '110番で伝えること', 'What to Tell 110', [
 ('何があったのか。通報の何分前のことか', 'What happened, and how many minutes ago.'),
 ('場所（住所や目標となる店舗・建物、階数など）', 'Where: the address, a nearby shop or building, the floor.'),
 ('被害や目撃の状況、けが人は', 'The damage, what was seen, and whether anyone is hurt.'),
 ('犯人を覚えているか（性別、人数、年齢、服装や逃走方向など）', 'What the offender looks like: sex, number, age, clothes, direction they went.'),
], MPD + '（2026年1月1日更新）',
 '3–7分。警視庁：110番通報の際には係員が以下のようなことを質問するので、落ち着いて話す。110番は緊急時のためのダイヤル。110番につながらないときは、他のキャリアの携帯電話・固定電話・公衆電話を使う、近くの警察署・交番に直接訴え出る。', nums=True,
 sop=('誰が110番するかは、' + SOP_JA, 'Who calls 110 follows the contract and the Site SOP based on it.'))
d.rows('p4-110b', '110番は緊急通報', '110 Is for Emergencies', [
 ('110番は、警察官にすぐ現場に駆けつけてほしい事件や事故のときにかける', 'Call 110 when you need police officers to come to the scene right away.'),
 ('年間約211万件（15秒に1件）。うち約33万件は、問合せや相談、いたずらなど緊急性のないもの', 'About 2.11 million calls a year (one every 15 seconds). About 330,000 are not urgent: questions, advice or pranks.'),
 ('つながらないとき：他のキャリアの携帯電話・固定電話・公衆電話を使う。警察署・交番やパトロール中の警察官に直接訴え出る', 'If you cannot get through: use another carrier, a landline or a pay phone. Or go to a police station, a koban, or a patrolling officer.'),
 ('110番映像通報システム：通報者の任意の協力で、スマートフォン等で撮影した現場の写真・映像を送る。送信の費用は通報者の負担', '110 video reporting: you may choose to send photos or video from your phone. You pay the data cost.'),
], MPD + '（2026年1月1日更新）',
 '7–10分。数値は同ページの記載による（対象の範囲は [要確認]）。緊急でない相談の窓口として、同ページは「警察相談ダイヤル#9110」へのリンクを置いている。職場の近くの警察署・交番の所在地は、あらかじめ確認しておく（同ページ）。')
d.section('119番・避難誘導と、現場保存')
d.cards('p4-119', '119番の伝え方', 'How to Call 119', [
 {'num':'01','h':'最初の一言','hen':'The First Words','items':[
  ('「火事ですか、救急ですか」と聞かれる。「火事です」「救急です」とはっきり言う','You will be asked “Fire or ambulance?” Say clearly “Kaji desu” (fire) or “Kyūkyū desu” (ambulance).'),
  ('次に、消防車・救急車が向かう住所を伝える','Next, give the address where the fire truck or ambulance should go.')]},
 {'num':'02','h':'住所と状況','hen':'Address and Situation','items':[
  ('住所は初めに区市町村から。建物名と階・部屋番号まで','Start with the city or ward. Give the building name, floor and room.'),
  ('何が燃えているか。救急は、誰がどうしたのか','Say what is burning. For an ambulance, say who is hurt and how.'),
  ('名前と電話番号を聞かれる。救急隊が着くまで電源を切らない','Give your name and phone number. Keep your phone on until the ambulance arrives.')]},
], TFD + '。総務省消防庁「119番の正しいかけ方」',
 '10–14分。東京消防庁：同じ町名が複数の区市町村にあるため、初めに区市町村から伝える。聞き間違いを防ぐため、住所目標等を2回聞く場合がある。災害救急情報センターには常時英語担当者を配置している。')
d.rows('p4-119b', '携帯電話からの119番と、外国語', 'Calling 119 by Mobile Phone, and Other Languages', [
 ('携帯電話からの通報は、場所の特定に時間がかかる場合がある。住所が言えないときは、建物名称、交差点名、店舗名などを伝える', 'From a mobile phone, finding your location can take time. If you cannot give the address, give the building, crossing or shop name.'),
 ('所在・目標を確かめてから通報する。電話番号はすぐ言えるようにしておく', 'Check where you are before calling. Have your phone number ready.'),
 ('近くに通報できる人がいるときは、その人に通報を頼むことも有効', 'If someone nearby can call, asking them to call is also effective.'),
 ('常時英語担当者を配置。中国語・韓国語・ポルトガル語・スペイン語は電話通訳センターを介した同時通訳で対応', 'English staff are always on duty. Chinese, Korean, Portuguese and Spanish are handled through an interpreting center.'),
], TFD,
 '14–17分。東京都内（稲城市、島しょ地区を除く）の119番は、23区内は千代田区大手町、多摩地区は立川市の災害救急情報センターにつながる。携帯電話では、県境など場所によって近隣の他の消防本部につながることがある（同ページ）。')
d.cards('p4-evac', '避難誘導：自衛消防活動の基本的な流れ', 'Guiding Evacuation: Basic Flow of In-House Firefighting', [
 {'num':'01','h':'本部隊','hen':'Headquarters Team','items':[
  ('警備室や管理人室などに勤務する人で構成','Made up of people working in the security office or the manager’s office.'),
  ('火災の発見、119番通報、避難誘導、消防隊への情報提供','Finding the fire, calling 119, guiding evacuation, giving information to firefighters.')]},
 {'num':'02','h':'地区隊','hen':'Area Team','items':[
  ('火災が発生した場所の事業所に勤務する人で構成','Made up of people working at the business where the fire started.'),
  ('火災の確認、初期消火、避難誘導、防火区画の形成','Checking the fire, first firefighting, guiding evacuation, closing fire compartments.')]},
], '東京消防庁「自衛消防活動要領　自衛消防活動の基本的な流れ～避難誘導～」',
 '17–20分。解釈運用基準 第20 2(4)は「応急の措置」に避難誘導を含める。自分の現場の自衛消防組織で警備員がどの隊・どの役割に入るかは、消防計画と Site SOP で確認する [要確認]。消防用設備と防災センターの機器は第8時限。',
 sop=('自衛消防組織での役割と避難誘導の手順は、' + SOP_JA, 'For your role in the in-house fire team and evacuation, follow the contract and the Site SOP based on it.'))
d.rows('p4-scene', '現場保存', 'Keeping the Scene As It Is', [
 ('人命の救護を先にする。救護のために物を動かすことはある', 'Save life first. You may need to move things to help someone.'),
 ('それ以外は、現場の物に触らない・動かさない。人を立ち入らせない', 'Otherwise, do not touch or move anything at the scene. Keep people out.'),
 ('片付けようとする人には、理由を伝えて「そのままにしてください」と頼む', 'If someone starts to clean up, explain why and ask them to leave things as they are.'),
 ('動いた物・動かした物は、何を、どこから、どこへ、誰が、何時に動かしたかを記録する', 'If anything was moved, record what, from where, to where, by whom and when.'),
], '警察庁 講習運用通達（2024年6月27日）別添。解釈運用基準 第29 1。' + DEC,
 '20–24分。警察庁の講習の通達は「現場保存の方法」を講義内容に挙げ、機械警備の初動措置の要領として「現行犯人逮捕、現場保存その他の警察官到着までに講ずる措置」を示す。解釈運用基準 第29 1は、法第43条の「その他の必要な措置」の例に現場保存を挙げる。01〜04の具体的な手順は、公的資料に細目がない [要確認：指導教育責任者が確認]。',
 sop=('立入禁止の範囲と、現場を誰に引き継ぐかは、' + SOP_JA, 'For how wide to close the area and who takes over, follow the contract and the Site SOP based on it.'))
d.rows('p4-card', '通報カード（読み上げてよい）', 'Calling Card (You May Read It Aloud)', [
 ('種別：事件です／火事です／救急です', 'Type: crime / fire / ambulance.'),
 ('場所：◯◯区◯◯ ◯丁目◯番◯号、◯◯ビル ◯階（目標：◯◯）', 'Place: ward, address, building, floor (landmark).'),
 ('いつ：◯分前。何があったか：誰が、どうした', 'When: … minutes ago. What happened: who did what.'),
 ('けが人：◯人。意識あり／なし。犯人：性別・人数・年齢・服装・逃げた方向', 'Injured: … people, conscious or not. Offender: sex, number, age, clothes, direction.'),
 ('通報者：警備員の◯◯。電話番号：◯◯（救急隊が着くまで電源を切らない）', 'Caller: security guard …. Phone: … (keep it on until help arrives).'),
], MPD + '。' + TFD,
 '24–26分。項目は警視庁「110番通報で伝えてほしいこと」と東京消防庁「119番通報の仕方」による。住所・ビル名・目標は、自分の現場の内容をあらかじめ書いておく。この後の通報訓練で使う。')
d.section('通報訓練')
d.rows('p4-drill', '通報訓練：言えるようにすること', 'Calling Drill: Phrases to Say', [
 ('救急です　kyūkyū desu ／ 火事です　kaji desu ／ 事件です　jiken desu', 'It’s an ambulance call. / It’s a fire. / It’s a crime.'),
 ('場所は、◯◯区◯◯、◯◯ビルの◯階です　basho wa … desu', 'The place is … ward, … building, … floor.'),
 ('けが人が1人います。意識があります／ありません　ishiki ga arimasu / arimasen', 'One person is hurt. They are conscious / not conscious.'),
 ('警備員の◯◯です。電話番号は◯◯です　keibiin no … desu', 'I am security guard …. My phone number is ….'),
], MPD + '。' + TFD,
 '26–34分。2人1組。1人が通報者、1人が係員役。係員役は110番・119番の質問を順に聞く。評価は流暢さではなく、伝えるべき事項を網羅できたか。カードを読み上げてもよい。日本語が難しい受講者は、英語担当者がいること（東京消防庁）も確認する。')
d.section('TTX と DEBRIEF')
d.ttx('「警察は呼ばないで」', '“Don’t Call the Police”',
 '18時、オフィスの廊下。社員Cが頭から血を流して座り込み、受け答えがはっきりしない。そばに割れたガラスの置物。同僚Dは「Eと口論していた。Eが殴った」と言う。Eは別の階にいるらしい。駆けつけた人事部長は「社内の問題だ。救急車だけ呼んで、警察は呼ばないで」と言う。清掃員がガラスを片付け始めた。',
 '6 p.m., an office hallway. Employee C sits with blood on their head and cannot answer clearly. Broken glass from an ornament lies nearby. Coworker D says, “C argued with E. E hit C.” E may be on another floor. The HR Manager arrives and says, “This is an internal matter. Call an ambulance, but not the police.” A cleaner starts picking up the glass.',
 [('最初に何をするか。119番で何を伝えるか', 'What do you do first? What do you tell 119?'),
  ('人事部長の「警察は呼ばないで」に、どう対応するか', 'How do you respond to “Don’t call the police”?'),
  ('清掃員の片付けを、どうするか', 'What do you do about the cleaner?'),
  ('上長に何を伝え、何を記録するか', 'What do you tell your supervisor, and what do you record?')],
 '34–44分（TTX 約10分）。判断がぶつかる要素：人命の救護と現場保存、依頼者側の管理職の指示と通報、加害したとされるEが社内にいること、見ていないことを聞いただけであること。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'最初に何をするか ／ What first?','a':[
  ('人命が先。119番：「救急です」、区市町村からの住所、ビル名と階、「頭から出血、受け答えがはっきりしない」、名前と電話番号','Life first. Call 119: “Kyūkyū desu,” the address from the ward, the building and floor, “bleeding from the head, not answering clearly,” your name and number.'),
  ('救急隊の到着口と案内する人を決める','Decide where the ambulance crew will enter, and who will guide them.')]},
 {'num':'02','q':'「警察は呼ばないで」 ／ “Don’t call the police”','a':[
  ('誰が警察に連絡するかは、契約内容（事故発生時の措置）と Site SOP で決まる。部長の言葉だけで決めない','Who contacts the police is set by the contract (incident response) and the Site SOP, not by the manager’s words alone.'),
  ('すぐ上長に伝え、判断を仰ぐ。Eが近づくなど危険が続くときは、人命を守るために110番する','Tell your supervisor at once. If danger continues, for example E comes back, call 110 to protect life.')]},
], DEC + '（判断の順序）。' + TFD + '。警備業法施行規則 第33条第1号リ。架空シナリオ',
 '解答例（講師確認用の案）。44–49分。私人が犯罪を警察に届け出る義務の有無について、ここでは断言しない [要確認]。部長の意向は記録し、報告する。')
d.debrief(2, [
 {'num':'03','q':'清掃員の片付け ／ The cleaner','a':[
  ('「警察や会社が確認するまで、そのままにしてください」と頼む。ガラスでけがをしないよう、周りに人を入れない','Ask: “Please leave it until the company or police check.” Keep people away so no one is cut.'),
  ('すでに動いた物は、何を、どこから、どこへ、誰が、何時に動かしたかを記録する','Record anything already moved: what, from where, to where, by whom and when.')]},
 {'num':'04','q':'伝えることと記録 ／ Report and records','a':[
  ('Cの様子、119番の時刻、Dの発言（そのまま）、部長の発言、Eの所在、ガラスの状態','C’s condition, the time of the 119 call, D’s words exactly, the manager’s words, where E is, and the glass.'),
  ('見たことと、聞いたことを分けて書く','Keep what you saw separate from what you heard.')]},
], '警察庁 講習運用通達（2024年6月27日）別添。警備業法施行規則 第33条第1号リ・ヌ。架空シナリオ',
 '解答例（講師確認用の案）。49–52分。',
 final=('119番で人命を先に。片付けを止めて現場を保つ。部長の意向は記録して上長へ。危険が続けば110番', 'Call 119 first. Stop the cleanup. Record the manager’s wishes and report. Call 110 if danger continues.'))
d.section('まとめとソース')
d.summary([
 ('110番：何があったか、何分前か、場所、被害とけが人、犯人の特徴と逃げた方向', '110: what happened, how long ago, where, damage and injuries, the offender and their direction.'),
 ('119番：「火事です」「救急です」。住所は区市町村から。救急隊が着くまで電源を切らない', '119: say “fire” or “ambulance.” Give the address from the ward. Keep your phone on.'),
 ('人命の救護が先。それ以外は触らない・動かさない・入れない。動いた物は記録する', 'Life first. Otherwise do not touch, move or let people in. Record anything moved.'),
], ('次の時限','NEXT'), '昼休憩のあと、第5時限から業務別教育。出入管理（Access Control）：誰を、何で確かめて通すか',
 'After lunch, Period 5 starts job-specific training: Access Control — who to let in, and how to check.',
 '52–55分。昼休憩 12:00–13:00。')
d.sources([
 ('警備業法施行規則　第33条第1号リ・ヌ、第38条第2項', 'Ordinance for Enforcement of the Security Business Act'),
 (UNYO + '（2024年6月27日）第20 2(4)、第29 1', 'National Police Agency, Interpretation and Application Standards (June 27, 2024)'),
 (KOSYU, 'National Police Agency, Operation of Courses for Chief Training Instructors (June 27, 2024)'),
 (MPD + '（2026年1月1日更新）', 'Metropolitan Police Department, When to Call 110'),
 (TFD + '、「自衛消防活動要領」。総務省消防庁「119番の正しいかけ方」', 'Tokyo Fire Department; Fire and Disaster Management Agency'),
 (DEC + '：判断の順序。' + DEC14 + '：実技は行わない', 'Decisions by the Chief Training Instructor (December 12 and 14, 2026)'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
out(d)
