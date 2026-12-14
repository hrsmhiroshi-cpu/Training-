import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Deck
from common import SOP_JA, DEC, LOGO, out
d = Deck(3, '03 第3時限 権限と限界（12/20 現任教育）', '10:00–10:55',
 '第3時限｜基本教育 ロ 警備業法その他の法令 / Period 3 | Basic Training: Laws — Powers and Limits',
 '権限と限界', 'Powers and Limits', LOGO)
d.section('表紙と、この時限で身につくこと')
d.cover('第3時限 ｜ 基本教育 ロ②', 'Period 3 | Basic Training, Item Ro (Part 2)', '権限と限界', 'Powers and Limits',
 '憲法・刑事訴訟法・刑法・遺失物法', 'The Constitution, Criminal Procedure, the Penal Code and the Lost Property Act',
 '10:00–10:55（55分）。施行規則第38条第2項の表 二の項（現任）の基本教育 ロ「警備業法その他警備業務の適正な実施に必要な法令に関すること」のうち、警備業法以外の法令を扱う。解釈運用基準 第20 2(3)は「その他の法令」の例として、憲法（基本的人権）、刑法（正当防衛・緊急避難等）、刑事訴訟法（現行犯人の逮捕・引渡し等）、遺失物法等を挙げている。')
d.goals([
 ('現行犯人とは誰かを、条文で言える', 'Explain, using the law, who counts as a person caught in the act.'),
 ('私人が現行犯人を逮捕したら、何をしなければならないか言える', 'Explain what a private person must do after arresting someone.'),
 ('正当防衛と緊急避難の要件を言える', 'Explain the conditions for self-defense and necessity.'),
 ('施設で物を拾ったとき、誰に、いつまでに渡すか言える', 'Explain who to give found items to, and by when, in a facility.'),
], 'この時限で扱う教育事項（施行規則第38条第2項の表 二の項。解釈運用基準 第20 2(3)）／ Training item in this period',
 [('ロ', '警備業法その他の法令（憲法・刑事訴訟法・刑法・遺失物法）', 'Other laws: the Constitution, Criminal Procedure, Penal Code, Lost Property Act')],
 '0–3分。役割分担：教育事項 ロ のうち、警備業法は第2時限、それ以外の法令はこの時限。第1時限で「警備員に特別な権限はない（法第15条）」を確認した。この時限は、私人として使える法令上の根拠と、その限界を確かめる。')
d.section('憲法と、現行犯人の逮捕')
d.cards('p2-const', '憲法が守る権利', 'Rights Protected by the Constitution', [
 {'num':'01','h':'個人の尊重と基本的人権','hen':'Respect for Individuals and Human Rights','items':[
  ('国民は、すべての基本的人権の享有を妨げられない（第11条）','No one may be prevented from enjoying fundamental human rights (Article 11).'),
  ('すべて国民は、個人として尊重される（第13条）','All people are respected as individuals (Article 13).'),
  ('人を止める・所持品を見ることは、これらの権利に関わる','Stopping a person or looking at their belongings touches these rights.')]},
 {'num':'02','h':'身体と所持品','hen':'Body and Belongings','items':[
  ('現行犯として逮捕される場合を除き、令状がなければ逮捕されない（第33条）','Except when caught in the act, no one is arrested without a warrant (Article 33).'),
  ('住居・書類・所持品は、第33条の場合を除き、令状がなければ侵入・捜索・押収を受けない（第35条）','Except under Article 33, no one’s home, papers or belongings are entered, searched or seized without a warrant (Article 35).')]},
], '日本国憲法 第11条・第13条・第33条・第35条。警備業法等の解釈運用基準 第20 2(3)',
 '3–7分。憲法の条文は国家と個人の関係を定めたもの。警備員が人を止める、所持品を見る、という行為は、これらの権利に関わる行為であることを確認する。だから第1時限の法第15条（特別な権限はない、他人の権利・自由を侵害しない）がある。')
d.rows('p2-genkou', '現行犯人とは', 'Who Is a Person Caught in the Act?', [
 ('犯人として追呼されているとき', 'They are being chased and called out as the offender.'),
 ('贓物（盗んだ物など）や、明らかに犯罪に使ったと思われる兇器その他の物を持っているとき', 'They are carrying stolen goods, or a weapon or other item clearly used for the crime.'),
 ('身体や服に、犯罪の顕著な証跡があるとき', 'There are clear traces of the crime on their body or clothes.'),
 ('誰何（すいか）されて逃げようとするとき', 'They try to run away when asked who they are.'),
], '刑事訴訟法 第212条第1項・第2項',
 '7–12分。第1項が本来の現行犯人、第2項の4つが「みなす」場合（準現行犯）。第2項は「罪を行い終つてから間がないと明らかに認められるとき」に限る。読み方：贓物＝ぞうぶつ、誰何＝すいか。',
 law=('刑事訴訟法 第212条', '現に罪を行い、又は現に罪を行い終つた者を現行犯人とする（第1項）。罪を行い終つてから間がないと明らかに認められる次の者は、現行犯人とみなす（第2項）',
      'A person committing a crime, or who has just committed it, is a person caught in the act (para. 1). The following people are treated the same, when it is clear the crime has just ended (para. 2):'))
d.rows('p2-arrest', '逮捕と、その後', 'Arrest and What Comes Next', [
 ('現行犯人は、何人でも、逮捕状なくして逮捕できる（第213条）。「できる」であり、義務ではない', 'Anyone may arrest a person caught in the act without a warrant (Art. 213). It is allowed, not required.'),
 ('私人が逮捕したら、直ちに検察官又は司法警察職員に引き渡す（第214条）。110番して、来た警察官に引き渡す', 'A private person who arrests must hand the person over at once (Art. 214). Call 110 and hand them to the police.'),
 ('30万円以下の罰金・拘留・科料に当たる罪は、住居・氏名が明らかでないか、逃亡のおそれがある場合に限る（第217条）', 'For crimes with a fine of 300,000 yen or less, arrest only if the name or address is unknown, or they may run away (Art. 217).'),
], '刑事訴訟法 第213条・第214条・第217条',
 '12–17分。第217条のかっこ書き：刑法・暴力行為等処罰に関する法律・経済関係罰則の整備に関する法律の罪以外の罪は、当分の間2万円。司法警察職員には警察官が含まれる。', tight=False)
d.rows('p2-business', '警備業法に照らして', 'Applying the Security Business Act', [
 ('逮捕するときも、警備員は私人として第213条の範囲で行う（第15条）', 'Even when arresting, a guard acts as a private person under Article 213 (Article 15).'),
 ('逮捕したら直ちに警察官に引き渡す。長時間にわたって所持品や身元を調べない', 'After an arrest, hand the person to the police at once. Do not spend a long time checking their belongings or identity.'),
 ('使う力は必要な範囲にとどめる。他人の権利を侵害しない（第15条）', 'Use only the force that is needed. Do not violate the person’s rights (Article 15).'),
 ('一人勤務・夜勤では、逮捕か、離れて110番かはケースバイケース。安全を先に考える', 'On solo or night shifts, arresting or stepping back to call 110 depends on the case. Safety comes first.'),
], '警備業法 第15条。刑事訴訟法 第213条・第214条。警備業法等の解釈運用基準 第14 2',
 '17–21分。解釈運用基準 第14 2は、法第15条違反の例として「窃盗犯人を現行犯逮捕して、長時間にわたり所持品や身元を調べる」を挙げている（第1時限で確認済み）。04の一人勤務・夜勤の扱いは、指導教育責任者の方針（ケースバイケース）。',
 sop=('逮捕・引渡し・通報の手順は、' + SOP_JA, 'For arrests, handovers and calls, follow the contract and the Site SOP based on it.'))
d.section('正当防衛・緊急避難と、警察官との違い')
d.cards('p2-defense', '正当防衛と緊急避難', 'Self-Defense and Necessity', [
 {'num':'01','h':'正当防衛（刑法第36条）','hen':'Self-Defense (Article 36)','items':[
  ('急迫不正の侵害に対して、自己又は他人の権利を防衛するため、やむを得ずにした行為は、罰しない','An act done unavoidably to defend your own or another person’s rights against an imminent, unlawful attack is not punished.'),
  ('防衛の程度を超えた行為は、情状により刑を減軽し、又は免除することができる（第2項）','If the act goes beyond what defense needs, the punishment may be reduced or waived (para. 2).')]},
 {'num':'02','h':'緊急避難（刑法第37条）','hen':'Necessity (Article 37)','items':[
  ('生命・身体・自由・財産への現在の危難を避けるため、やむを得ずにした行為は、生じた害が避けようとした害を超えない場合に限り、罰しない','An act done unavoidably to avoid a present danger to life, body, freedom or property is not punished, only if the harm caused is not greater than the harm avoided.'),
  ('業務上特別の義務がある者には、適用しない（第2項）','This does not apply to people with special duties in their work (para. 2).')]},
], '刑法 第36条・第37条。警備業法等の解釈運用基準 第20 2(3)',
 '21–26分。第37条第1項ただし書：程度を超えた行為は、情状により刑を減軽し、又は免除することができる。第37条第2項の「業務上特別の義務がある者」に警備員が当たるかどうかは [要確認]（指導教育責任者に確認）。断言しない。')
d.cards('p2-police', '警察官との違い', 'How Guards Differ from Police Officers', [
 {'num':'01','h':'警察官','hen':'Police Officers','items':[
  ('罪を犯した、又は犯そうとしていると疑うに足りる相当な理由のある者を、停止させて質問できる（第2条第1項）','May stop and question a person when there is good reason to suspect a crime (Article 2, para. 1).'),
  ('その人も、刑事訴訟に関する法律によらない限り、身柄の拘束・連行・答弁の強要を受けない（第2条第3項）','Even then, unless criminal procedure law allows it, the person cannot be held, taken away or forced to answer (para. 3).')]},
 {'num':'02','h':'警備員','hen':'Security Guards','items':[
  ('停止させて質問する権限はない','Guards have no power to stop and question people.'),
  ('協力をお願いすることはできる。協力するかどうかは相手が決める','You can ask for cooperation. The other person decides whether to cooperate.')]},
], '警察官職務執行法 第2条第1項・第3項。警備業法 第15条',
 '26–29分。警察官にも限界がある（第3項）。警備員には、その「停止させて質問する」権限もない。')
d.section('遺失物法')
d.rows('p2-lost1', '遺失物法 ①　拾った人', 'Lost Property Act (1): The Finder', [
 ('「施設」とは、建築物などで、その管理に当たる者が常駐するもの（第2条第5項）', 'A “facility” (shisetsu) is a building or similar place where a manager is always present (Article 2, para. 5).'),
 ('「物件」には、他人が置き去った物も含む。置き去った物は、見つけることが「拾得」（第2条第1項・第2項）', '“Property” includes things others left behind. For those, finding them counts as “finding” (shūtoku) (Article 2).'),
 ('施設で物件を拾った人は、速やかに施設占有者に交付する（第4条第2項）', 'A person who finds property in a facility must quickly hand it to the facility occupant (Article 4, para. 2).'),
 ('拾ってから24時間以内に交付しないと、費用・報労金を請求する権利などを失う（第34条第3号）', 'If not handed over within 24 hours, the finder loses rights such as claiming a reward (Article 34, item 3).'),
], '遺失物法 第2条・第4条第2項・第34条第3号',
 '29–32分。施設占有者＝施設を占有する者（第2条第6項）。警備員が物を受け取るとき、「拾得者」として扱うのか、施設占有者の側で受け取るのかは、契約内容による [要確認]。',
 sop=('拾得物の受け取り・記録・保管の手順は、' + SOP_JA, 'For receiving, recording and storing found items, follow the contract and the Site SOP based on it.'))
d.cards('p2-lost2', '遺失物法 ②　施設占有者', 'Lost Property Act (2): The Facility Occupant', [
 {'num':'01','h':'施設占有者がすること','hen':'What the Facility Occupant Does','items':[
  ('交付を受けた物件は、速やかに遺失者に返還するか、警察署長に提出する（第13条第1項）','Quickly return the item to the owner, or submit it to the police station chief (Article 13).'),
  ('拾った人の請求があれば、物件の種類・特徴、交付を受けた日時、施設の名称などを書いた書面を渡す（第14条）','If the finder asks, give a document with the item’s type and features, the date and time, and the facility name (Article 14).')]},

 {'num':'02','h':'特別な扱いの物','hen':'Items That Need Special Handling','items':[
  ('所持が禁止されている物、犯人が占有していたと認められる物は、速やかに警察署長に提出する（第13条第1項ただし書）','Items that are illegal to possess, or that a criminal seems to have held, go to the police quickly.'),
  ('身分証明書、個人の秘密、住所・連絡先、個人情報データベース等が記録された物は、所有権を取得できない（第35条）','No one can become the owner of IDs, private secrets, addresses or contacts, or personal-data databases (Article 35).')]},
], '遺失物法 第4条第1項ただし書・第13条・第14条・第35条',
 '32–35分。施設占有者は、交付を受けた日から1週間以内に提出しないと権利を失う（第34条第4号）。第34条第4号は特例施設占有者を除く（特例施設占有者は第5号で2週間。ただし書の物件・高額な物件は1週間）。社員証・USBメモリなどの扱いは第7時限で続ける。')
d.section('TTX と DEBRIEF')
d.ttx('「捕まえて！」', '“Catch Him!”',
 '20時、受付。夜間は一人勤務。社員Aが「エレベーターから降りたあの男に財布を盗られた。捕まえて！」と叫ぶ。あなたは盗るところを見ていない。防犯カメラの映像もはっきりしない。男は出口へ早足で向かう。前に立つと、男はあなたの肩を押しのけた。',
 '8 p.m., reception. You work alone at night. Employee A shouts, “That man from the elevator stole my wallet. Catch him!” You did not see it, and the camera image is not clear. The man walks fast to the exit. When you step in front of him, he pushes your shoulder away.',
 [('男は現行犯人に当たるか。何が足りないか', 'Is the man a person caught in the act? What is missing?'),
  ('男を逮捕するか。人違いだったら何が起きるか', 'Do you arrest him? What happens if he is the wrong person?'),
  ('肩を押しのけられた。身を守る行為は、どこまで許されるか', 'He pushed you. How far may you go to protect yourself?'),
  ('110番で何を伝え、何を記録するか', 'What do you tell 110, and what do you record?')],
 '35–45分（TTX 約10分）。判断がぶつかる要素：自分は見ていないこと（申告とはっきりしない映像だけ）、Aの強い求め、一人勤務、人違いの危険、相手からの有形力。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'現行犯人か ／ Caught in the act?','a':[
  ('自分は見ていない。根拠はAの申告と、はっきりしない映像だけ','You did not see it. You have only A’s word and an unclear video.'),
  ('第212条第2項は「罪を行い終つてから間がないと明らかに認められるとき」に限る。明らかとは言い切れない事情がある','Art. 212(2) applies only when it is clear the crime has just ended. Here, it is not clearly so.')]},
 {'num':'02','q':'逮捕するか ／ Do you arrest?','a':[
  ('逮捕は「できる」で、義務ではない（第213条）。人違いなら、他人の権利・自由の侵害になる（法第15条）','Arrest is allowed, not required (Art. 213). Arresting the wrong person violates their rights (Art. 15).'),
  ('止めずに、特徴・服装・向かった方向・時刻を覚え、すぐ110番する。Aから離れない','Do not hold him. Note his features, clothes, direction and the time, and call 110 at once. Stay with A.')]},
], '刑事訴訟法 第212条・第213条。警備業法 第15条。架空シナリオ',
 '解答例（講師確認用の案）。45–50分。第212条第2項第1号「犯人として追呼されているとき」に当たるかどうかは、個別の事情で判断される。断言しない。')
d.debrief(2, [
 {'num':'03','q':'身を守る行為 ／ Protecting yourself','a':[
  ('急迫不正の侵害に対して、やむを得ずにした行為は、正当防衛として罰しない（刑法第36条第1項）','An unavoidable act against an imminent, unlawful attack is self-defense (Art. 36(1)).'),
  ('押しのけられた後に追いかけて力を加えることは、防衛ではない。程度を超えれば減軽・免除の対象にとどまる','Chasing and using force after being pushed is not defense. Going too far may only reduce the penalty (Art. 36(2)).')]},
 {'num':'04','q':'110番と記録 ／ The 110 call and records','a':[
  ('何があったか、何分前か、場所、被害とけが人、男の特徴と逃げた方向','What happened, how many minutes ago, where, the damage and injuries, the man’s features and direction.'),
  ('Aの発言はそのまま記録する。自分が見たことと、聞いたことを分けて書く','Write down A’s words exactly. Keep what you saw separate from what you heard.')]},
], '刑法 第36条。警視庁「こんなときこそ110番」。架空シナリオ',
 '解答例（講師確認用の案）。50–52分。正当防衛に当たるかどうかは、個別の事情で判断される。断言しない。110番の詳細は第4時限。',
 final=('見ていないことで逮捕しない。安全を先に、特徴と方向を覚えて110番し、見たことと聞いたことを分けて記録する', 'Do not arrest on what you did not see. Safety first: note features and direction, call 110, and record what you saw and heard separately.'))
d.section('まとめとソース')
d.summary([
 ('現行犯人は誰でも逮捕できる。義務ではない。逮捕したら直ちに警察官に引き渡す', 'Anyone may arrest a person caught in the act. It is not a duty. After an arrest, hand the person to the police at once.'),
 ('正当防衛・緊急避難には要件がある。程度を超えた行為は、罰を免れるとは限らない', 'Self-defense and necessity have conditions. An act that goes too far may still be punished.'),
 ('施設で拾った物は、速やかに施設占有者へ。24時間以内', 'Items found in a facility go quickly to the facility occupant, within 24 hours.'),
], ('次の時限','NEXT'), '第4時限：事故が起きたときの警察機関への連絡（110番・119番）と、現場保存',
 'Period 4: Calling the police and fire services (110 and 119) when an incident happens, and keeping the scene as it is.',
 '52–55分。休憩 10:55–11:00。')
d.sources([
 ('日本国憲法　第11条、第13条、第33条、第35条', 'Constitution of Japan'),
 ('刑事訴訟法　第212条、第213条、第214条、第217条', 'Code of Criminal Procedure'),
 ('刑法　第36条、第37条', 'Penal Code'),
 ('警察官職務執行法　第2条', 'Police Duties Execution Act'),
 ('遺失物法　第2条、第4条、第13条、第14条、第34条、第35条', 'Lost Property Act'),
 ('警備業法　第15条。警察庁「警備業法等の解釈運用基準について」（2024年6月27日）第14 2、第20 2(3)', 'Security Business Act; National Police Agency, Interpretation and Application Standards (June 27, 2024)'),
 ('警視庁「こんなときこそ110番」（2026年1月1日更新）', 'Metropolitan Police Department, When to Call 110'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
out(d)
