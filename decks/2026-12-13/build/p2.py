import sys; sys.path.insert(0, '/tmp/claude-0/s/482643153806/scratchpad/gen')
from gen import Deck, note_html
d = Deck(2, '02 第2時限 警備員の権限と限界（12/13 新任教育）', '11:00–11:50',
 '第2時限｜基本教育 ハ 警備員の権限と限界 / Period 2 | Basic Training: Powers and Limits',
 '権限と限界', 'Powers and Limits', '/_blob/dd362f08f8c2c536f4e44ee50943513b')
SOP_JA = '契約内容とそれに基づく Site SOP に従う'
d.section('表紙と、この時限で身につくこと')
d.cover('第2時限 ｜ 基本教育 ハ②', 'Period 2 | Basic Training, Item Ha (Part 2)', '権限と限界', 'Powers and Limits',
 '憲法・刑事訴訟法・刑法・遺失物法', 'The Constitution, Criminal Procedure, the Penal Code and the Lost Property Act',
 '11:00–11:50（50分）。施行規則第38条第2項 ハ「警備業法その他の法令」のうち、警備業法以外の法令を扱う。解釈運用基準 第20 2(3)は「その他の法令」の例として、憲法（基本的人権）、刑法（正当防衛・緊急避難等）、刑事訴訟法（現行犯人の逮捕・引渡し等）、遺失物法等を挙げている。')
d.goals([
 ('現行犯人とは誰かを、条文で言える', 'Explain, using the law, who counts as a person caught in the act.'),
 ('私人が現行犯人を逮捕したら、何をしなければならないか言える', 'Explain what a private person must do after arresting someone.'),
 ('正当防衛と緊急避難の要件を言える', 'Explain the conditions for self-defense and necessity.'),
 ('施設で物を拾ったとき、誰に、いつまでに渡すか言える', 'Explain who to give found items to, and by when, in a facility.'),
], 'この時限で扱う教育事項（施行規則第38条第2項。解釈運用基準 第20 2(3)）／ Training items in this period',
 [('ハ', '警備業法その他の法令（憲法・刑事訴訟法・刑法・遺失物法）', 'Other laws: the Constitution, Criminal Procedure, Penal Code, Lost Property Act')],
 '0–3分。第1時限で「警備員に特別な権限はない（法第15条）」を確認した。この時限は、警備員が私人として使える法令上の根拠と、その限界を確かめる。')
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
d.cards('p2-arrest', '逮捕と、その後', 'Arrest and What Comes Next', [
 {'num':'01','h':'誰でも逮捕できる','hen':'Anyone May Arrest (Art. 213)','items':[
  ('現行犯人は、何人でも、逮捕状なくして逮捕することができる','Anyone may arrest a person caught in the act without a warrant.'),
  ('「できる」と定めている。逮捕しなければならない、とは定めていない','The law says “may.” It does not say “must.”')]},
 {'num':'02','h':'直ちに引き渡す','hen':'Hand Over at Once (Art. 214)','items':[
  ('検察官・司法警察職員以外の人が逮捕したら、直ちに検察官又は司法警察職員に引き渡す','A private person who makes an arrest must hand the person over at once to a prosecutor or police officer.'),
  ('110番して、来た警察官に引き渡す','Call 110 and hand the person to the police officer who comes.')]},
 {'num':'03','h':'軽い罪の制限','hen':'Limit for Minor Crimes (Art. 217)','items':[
  ('30万円以下の罰金・拘留・科料に当たる罪は、住居・氏名が明らかでないか、逃亡のおそれがある場合に限る','For crimes with a fine of 300,000 yen or less, detention or a petty fine, arrest is allowed only if the address or name is unknown, or the person may run away.')]},
], '刑事訴訟法 第213条・第214条・第217条',
 '12–17分。第217条のかっこ書き：刑法・暴力行為等処罰に関する法律・経済関係罰則の整備に関する法律の罪以外の罪は、当分の間2万円。司法警察職員には警察官が含まれる。', three=True)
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
d.ttx('財布の抜き取り', 'A Wallet Taken from a Bag',
 '平日14時、受付ロビー。あなたは、来訪者Cが、隣に座る来訪者Dの鞄から財布を抜き取り、自分のコートに入れるのを見た。Cは立ち上がり、出口へ歩き出す。Dは気づいていない。同僚は巡回中で、受付はあなた一人。ロビーには他の来訪者が3人いる。',
 'Weekday, 2 p.m., reception lobby. You see Visitor C take a wallet from the bag of Visitor D, who is sitting next to C, and put it in C’s coat. C stands up and walks toward the exit. D has not noticed. Your coworker is on patrol, so you are alone at reception. Three other visitors are in the lobby.',
 [('Cは現行犯人に当たるか。根拠は何か', 'Is C a person caught in the act? On what basis?'),
  ('Cを逮捕するか。判断するとき何を考えるか', 'Do you arrest C? What do you consider?'),
  ('逮捕した場合、その後に何をしなければならないか', 'If you arrest C, what must you do next?'),
  ('Cが殴りかかってきたら、身を守る行為は法律上どう扱われるか', 'If C tries to hit you, how does the law treat defending yourself?')],
 '35–42分（TTX 約7分）。班は入社1日目と3日目の人を混ぜる。判断が分かれる要素：一人勤務で持ち場を離れること、ロビーの来訪者の安全、逮捕が義務ではないこと。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'Cは現行犯人に当たるか ／ Is C a person caught in the act?','a':[
  ('当たりうる。財布を抜き取り、コートに入れるのを見ている。「現に罪を行い終つた者」（第212条第1項）','It can apply. You saw C take the wallet and put it in the coat: a person who has just committed a crime (Art. 212, para. 1).'),
  ('盗んだ物を持っていることは、第2項第2号の場合にも当たる','Carrying the stolen item also fits para. 2, item 2.')]},
 {'num':'02','q':'Cを逮捕するか ／ Do you arrest C?','a':[
  ('逮捕は「できる」で、義務ではない（第213条）。一人勤務で、ロビーには来訪者がいる','Arrest is allowed, not required (Art. 213). You are alone, and visitors are in the lobby.'),
  ('逮捕しないときも、Cの特徴と向かった方向を覚え、110番と上長に連絡し、Dに知らせる','If you do not arrest, remember C’s features and direction, call 110, tell your supervisor, and tell D.')]},
], '刑事訴訟法 第212条・第213条。架空シナリオ',
 '解答例（講師確認用の案）。42–47分。逮捕するかどうかに正解は一つではない。条文の要件と、自分と周りの人の安全から判断することを確認する。')
d.debrief(2, [
 {'num':'03','q':'逮捕したら何をするか ／ What must you do after an arrest?','a':[
  ('直ちに警察官に引き渡す（第214条）。110番する','Hand C to the police at once (Art. 214). Call 110.'),
  ('長時間にわたって所持品や身元を調べない（法第15条。解釈運用基準 第14 2）','Do not spend a long time checking belongings or identity (Article 15).')]},
 {'num':'04','q':'殴りかかられたら ／ If C tries to hit you','a':[
  ('急迫不正の侵害に対して、やむを得ずにした行為は、正当防衛として罰しない（刑法第36条）','An unavoidable act against an imminent, unlawful attack is self-defense and is not punished (Art. 36).'),
  ('防衛の程度を超えた行為は、刑の減軽・免除の対象にとどまる（第36条第2項）','An act beyond what defense needs may only have its punishment reduced or waived (para. 2).')]},
], '刑事訴訟法 第214条。刑法 第36条。警備業法 第15条。警備業法等の解釈運用基準 第14 2。架空シナリオ',
 '解答例（講師確認用の案）。正当防衛に当たるかどうかは、個別の事情で判断される。断言しない。',
 final=('条文で判断し、安全を先に考える。逮捕するかどうかに関わらず、記録して、110番し、報告する', 'Decide by the law and put safety first. Whether or not you arrest, record what happened, call 110 and report.'))
d.section('まとめとソース')
d.summary([
 ('現行犯人は誰でも逮捕できる。義務ではない。逮捕したら直ちに警察官に引き渡す', 'Anyone may arrest a person caught in the act. It is not a duty. After an arrest, hand the person to the police at once.'),
 ('正当防衛・緊急避難には要件がある。程度を超えた行為は、罰を免れるとは限らない', 'Self-defense and necessity have conditions. An act that goes too far may still be punished.'),
 ('施設で拾った物は、速やかに施設占有者へ。24時間以内', 'Items found in a facility go quickly to the facility occupant, within 24 hours.'),
], ('次の時限','NEXT'), '第3時限：コーポレートセキュリティとは何か。専有部の警備と、守るもの（People / Asset / Reputation）',
 'Period 3: What corporate security is: security for a company’s own space, and what we protect (People, Assets, Reputation).',
 '47–50分。休憩 11:50–12:00。')
d.sources([
 ('日本国憲法　第11条、第13条、第33条、第35条', 'Constitution of Japan'),
 ('刑事訴訟法　第212条、第213条、第214条、第217条', 'Code of Criminal Procedure'),
 ('刑法　第36条、第37条', 'Penal Code'),
 ('警察官職務執行法　第2条', 'Police Duties Execution Act'),
 ('遺失物法　第2条、第4条、第13条、第14条、第34条、第35条', 'Lost Property Act'),
 ('警備業法　第15条。警察庁「警備業法等の解釈運用基準について」（2024年6月27日）第14 2、第20 2(3)', 'Security Business Act; National Police Agency, Interpretation and Application Standards (June 27, 2024)'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
ids = d.write('/tmp/claude-0/s/482643153806/scratchpad/p2', '/tmp/claude-0/s/482643153806/scratchpad/p1/project/deck.css', '2026-12-12T13:32:12Z')
print(ids)
