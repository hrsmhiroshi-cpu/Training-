import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Deck
from common import SOP_JA, DEC, DEC14, LOGO, out
UNYO = '警察庁「警備業法等の解釈運用基準について」'
JIKO = '警察庁「警備業者の事件事故等に関する報告について」（2024年3月8日）'
d = Deck(2, '02 第2時限 警備業法（12/20 現任教育）', '09:00–09:55',
 '第2時限｜基本教育 ロ 警備業法 / Period 2 | Basic Training: The Security Business Act',
 '警備業法', 'Security Business Act', LOGO)
d.section('表紙')
d.cover('第2時限 ｜ 基本教育 ロ①', 'Period 2 | Basic Training, Item Ro (Part 1)', '警備業法', 'The Security Business Act',
 '警備員のきまりと、会社への処分', 'Rules for Guards, and Penalties for the Company',
 '09:00–09:55（55分）。施行規則第38条第2項の表 二の項（現任）の基本教育 ロ「警備業法その他警備業務の適正な実施に必要な法令に関すること」のうち、警備業法の部分。刑法・刑事訴訟法などは第3時限。')
d.section('警備業法の全体像')
d.rows('p2-map', '警備業法の全体像と、この時限の範囲', 'The Security Business Act: Overview and Scope', [
 ('第1章 総則（第1〜2条）：法の目的、警備業務・警備員などの定義', 'Chapter 1 (Art. 1–2): purpose and definitions, such as security work and guards.'),
 ('第2章 警備業の認定等（第3〜13条）、第5章 機械警備業（第40〜44条）：会社の要件と手続', 'Chapters 2 and 5: requirements and procedures for companies.'),
 ('第3章 警備業務（第14〜20条）：警備員の制限、基本原則、服装、護身用具、書面の交付、苦情の解決', 'Chapter 3 (Art. 14–20): who can be a guard, basic principles, uniforms, equipment, contract documents, complaints.'),
 ('第4章 教育等（第21〜39条）、第6章 監督（第45〜51条）、第8章 罰則（第56条〜）', 'Chapter 4: training and certification. Chapter 6: supervision. Chapter 8: penalties.'),
 ('役割分担：第15条（基本原則）は第1時限、警備業法以外の法令は第3時限', 'Division of topics: Article 15 was Period 1. Other laws are in Period 3.'),
], '警備業法（目次）',
 '0–4分。教育事項 ロ「警備業法その他警備業務の適正な実施に必要な法令」を、第2時限（警備業法）と第3時限（その他の法令）に分ける。この時限は第3章を中心に、警備員が守る規定を確かめる。')
d.section('法の目的と、警備員になれない人')
d.cards('p2-purpose', '法の目的と、私たちの業務', 'Purpose of the Act, and Our Work', [
 {'num':'01','h':'法の目的（第1条）','hen':'Purpose (Article 1)','items':[
  ('警備業について必要な規制を定め、警備業務の実施の適正を図る','The Act sets rules for the security business so that security work is done properly.')]},
 {'num':'02','h':'1号業務（第2条第1項第1号）','hen':'No. 1 Work (Article 2)','items':[
  ('事務所、住宅、興行場、駐車場、遊園地等における盗難等の事故の発生を警戒し、防止する業務','Watching for and preventing theft and other incidents at offices, homes, theaters, parking lots, amusement parks, etc.'),
  ('警備員とは、警備業者の使用人その他の従業者で警備業務に従事する者（第2条第4項）','A guard is an employee or other worker of a security company who does security work (Article 2, para. 4).')]},
], '警備業法 第1条、第2条第1項第1号・第4項',
 '4–7分。現任者には「自分の業務が第1号である」ことと、法の目的が「規制」であることを確認する。')
d.rows('p2-eligible', '警備員になれない人（第14条）', 'Who Cannot Be a Guard (Article 14)', [
 ('18歳未満の者', 'People under 18.'),
 ('破産手続開始の決定を受けて復権を得ない者（第3条第1号）', 'People declared bankrupt who have not had their rights restored (Art. 3, item 1).'),
 ('拘禁刑以上の刑、又は警備業法違反の罰金刑を受け、執行を終わるなどして5年たたない者（第3条第2号）', 'Sentenced to imprisonment or more, or fined under this Act, less than 5 years ago (item 2).'),
 ('アルコール、麻薬、大麻、あへん又は覚醒剤の中毒者（第3条第6号）ほか、第3条第3号〜第5号・第7号', 'People addicted to alcohol or drugs (item 6), and others in items 3–5 and 7.'),
], '警備業法 第3条第1号〜第7号、第14条',
 '7–11分。第14条第2項：警備業者は、これらの者を警備業務に従事させてはならない。第3号は最近5年間の重大な不正行為、第4号は暴力的不法行為のおそれ、第5号は暴力団対策法の命令・指示、第7号は心身の障害（いずれも国家公安委員会規則で定めるもの）。第2号の「拘禁刑」は刑法改正後の条文の表記（e-Gov、2025年6月1日施行の版）。')
d.section('服装と護身用具')
d.cards('p2-uniform', '服装（第16条）', 'Uniforms (Article 16)', [
 {'num':'01','h':'警察官等と区別できる服装','hen':'Clearly Different from Police','items':[
  ('公務員（警察官・海上保安官）の制服と、色、型式又は標章により、明確に識別できる服装を用いる','Wear clothing clearly different in color, style or badge from police and coast guard uniforms.'),
  ('一般の人が一見して警察官等と誤認しない程度に異なること','People must not mistake you for a police officer at a glance.')]},
 {'num':'02','h':'服装は届け出る','hen':'Uniforms Are Registered','items':[
  ('警備業者は、服装の色、型式などを公安委員会に届け出る（第16条第2項）','The company registers the color, style, etc. of uniforms with the Public Safety Commission (para. 2).'),
  ('服装の変更の届出は、使用を始める日の前日までに行う','A change must be registered by the day before the new uniform is used.')]},
], '警備業法 第16条第1項・第2項。警備業法施行規則 第27条。' + UNYO + ' 第15 1・2(3)',
 '11–15分。解釈運用基準 第15 1：(1)色彩、(2)型式、(3)相当程度の大きさの標章のいずれか。(3)は警備業者の名称を表示した標章（60平方センチメートル以上）を上衣の胸部及び上腕部に付けるよう指導する。府令第27条：公務員とは警察官及び海上保安官。')
d.rows('p2-uniform2', '「明確に識別できる服装」の基準', 'Standards for Clearly Different Uniforms', [
 ('服装の色彩が、警察官等の制服の色彩と明らかに異なる', 'The color is clearly different from police uniforms.'),
 ('服装の型式が、詰襟その他、警察官等の制服の型式と明らかに異なる', 'The style, such as a stand-up collar, is clearly different from police uniforms.'),
 ('警備員であることを示す相当程度の大きさの標章を、服装の見やすい場所に付ける', 'A badge large enough to show you are a guard is worn where it is easy to see.'),
 ('標章は、警備業者の名称を表示したもの（60平方センチメートル以上）を、上衣の胸部と上腕部に付けるよう指導される', 'The badge shows the company name, is 60 cm² or larger, and is worn on the chest and upper arm.'),
], UNYO + ' 第15 1・2(2)',
 '15–18分。01〜03の「いずれか」に当たれば「明確に識別することができる服装」になる。04は03の運用。届出書には、その服装を用いる業務の内容も書く（例：「高層ビルにおける常駐警備」。第15 2(2)）。',
 sop=('着用する服装と標章は、' + SOP_JA, 'For your uniform and badge, follow the contract and the Site SOP based on it.'))
d.cards('p2-goshin', '護身用具（第17条）', 'Protective Equipment (Article 17)', [
 {'num':'01','h':'公安委員会が制限する','hen':'Limited by the Commission','items':[
  ('公安委員会は、規則で、護身用具の携帯を禁止・制限できる（第1項）','The Commission may ban or limit protective equipment by rule (para. 1).'),
  ('会社は、護身用具の種類・規格を届け出る（第2項）','The company registers the type and size (para. 2).')]},
 {'num':'02','h':'警察庁が示す基準','hen':'National Police Agency Standard','items':[
  ('鋭利な部位がない警戒棒・警戒じょう・刺股・非金属製の楯など。長さと重さに上限がある','Items with no sharp parts: batons, staffs, sasumata, non-metal shields, etc., with length and weight limits.')]},
], '警備業法 第17条第1項・第2項。警察庁「警備員等の護身用具の携帯の禁止及び制限に関する都道府県公安委員会規則の基準について」（2024年3月29日）第1',
 '18–21分。基準は都道府県公安委員会規則を定めるときの基準。実際に適用されるのは東京都公安委員会の規則 [要確認：条文は未取得]。会社が届け出ていない護身用具を、警備員が自分の判断で携帯しない。',
 sop=('携帯する護身用具と服装は、' + SOP_JA, 'For the equipment you carry and your uniform, follow the contract and the Site SOP based on it.'))
d.rows('p2-goshin2', '護身用具を携帯するときの留意事項', 'Points to Note When Carrying Protective Equipment', [
 ('制限されていなくても、昼間など必要性の乏しいときは携帯しないよう指導される', 'Even if allowed, do not carry it when there is little need, such as in the daytime.'),
 ('「鋭利な部位」とは、警戒棒・警戒じょうに付けた鋭利なつばや、刺股に付けた棘など', '“Sharp parts” means things like sharp guards on batons or staffs, or spikes on a sasumata.'),
 ('禁止されていない用具でも、使って法第15条に違反すれば、法第48条の指示の対象になる', 'Even allowed equipment can lead to an order (Art. 48) if used to break Article 15.'),
 ('使用基準の例：「夜間の巡回時に携帯する」「不審者に襲撃された場合に、専ら防御のために使用する」', 'Example rules of use: “Carry on night patrols.” “Use only to defend yourself if attacked.”'),
], UNYO + ' 第16 3(1)(2)(6)・4(1)',
 '21–24分。第16 3(6)：指示の例は、その護身用具の使用を一定期間禁止するなど。第16 1：公安委員会規則で禁止・制限するのは、地域の実情により内容を変える必要があるため。今回の講習では護身用具の実技は行わない（' + DEC14 + '）。',
 sop=('護身用具を携帯するか、いつ使うかは、' + SOP_JA, 'Whether to carry equipment and when to use it follows the contract and the Site SOP based on it.'))
d.section('契約の書面・教育・処分')
d.rows('p2-contract', '契約の書面と、教育', 'Contract Documents and Training', [
 ('契約の概要の書面には、警備員の担当業務、用いる服装、使用する機器・資機材などを書く（法第19条、施行規則第33条第1号ニ・ヘ・ト）', 'The contract summary states guards’ tasks, uniforms, and equipment used (Art. 19; Ordinance Art. 33).'),
 ('警備業者と警備員は、知識及び能力の向上に努める（第21条第1項）', 'Companies and guards must work to improve their knowledge and skills (Art. 21, para. 1).'),
 ('現任教育は毎年度10時間以上。教育の実施年月日・内容・時間数・実施者は、警備員の名簿に記載する', 'In-service training is at least 10 hours each year. The date, content, hours and instructor are written in the guard register.'),
 ('営業所ごとに、警備員指導教育責任者を選任し、教育の計画を作る（第22条第1項）', 'Each office appoints a Chief Training Instructor, who makes the training plan (Art. 22, para. 1).'),
], '警備業法 第19条、第21条、第22条第1項。警備業法施行規則 第33条第1号、第38条第5項、第66条第1項第1号ロ',
 '24–28分。施行規則第38条第5項の表：現に従事させている警備員に、毎年度、基本教育及び業務別教育を10時間以上（合格証明書の交付を受けている警備員などの例外あり）。今日の講習がこれに当たる。')
d.rows('p2-crime', '警備員の犯罪と、警察内の報告', 'Crimes by Guards and Police Reports', [
 ('警備員による犯罪のうち、勤務中に行われたもの', 'Crimes by guards committed while on duty.'),
 ('勤務外に行われたもののうち、警備業務に関するもの', 'Crimes committed off duty that relate to security work.'),
 ('その他、特異・重要なもの', 'Other unusual or serious crimes.'),
 ('これらは、都道府県警察から警察庁へ、その都度報告される。様式には、勤務中・勤務外の別と、制服着用の有無の欄がある', 'Prefectural police report these to the National Police Agency each time. The form records on or off duty, and whether the guard wore a uniform.'),
], JIKO + ' 別添1(1)・別記様式1。警備業法 第3条第2号、第14条',
 '28–31分。拘禁刑以上の刑に処せられ、執行を終わるなどしてから5年を経過しない者は、警備員になれない（第14条、第3条第2号）。勤務外の行いも、警備員として続けられるかに関わる。')
d.cards('p2-sanction', '違反すると、会社が処分を受ける', 'Violations Lead to Penalties for the Company', [
 {'num':'01','h':'指示（第48条）','hen':'Orders (Article 48)','items':[
  ('警備員が法令に違反し、警備業務の適正な実施が害されるおそれがあるとき','When a guard breaks the law and proper security work may be harmed,'),
  ('公安委員会は、その警備員を警備業務に従事させない措置などを指示できる','the Commission may order the company, for example, to take that guard off security work.')]},
 {'num':'02','h':'営業の停止（第49条）','hen':'Business Suspension (Article 49)','items':[
  ('適正な実施が著しく害されるおそれがあるとき、又は指示に違反したとき','When proper work may be seriously harmed, or the company ignores an order,'),
  ('6月以内の期間を定めて、営業の全部又は一部の停止を命ずることができる','the Commission may suspend all or part of the business for up to 6 months.')]},
], '警備業法 第48条、第49条第1項',
 '31–34分。対象は「この法律、この法律に基づく命令若しくは第17条第1項の都道府県公安委員会規則」の違反と、「警備業務に関し他の法令」の違反。第1時限の法第15条違反もこれに含まれる。')
d.section('TTX と DEBRIEF')
d.ttx('警察官に見える帽子', 'A Cap That Looks Like Police',
 'イベント前日の夕方。依頼者の担当者から「明日は来訪者が多い。紺の帽子と『SECURITY』の腕章を貸すので着けてほしい。念のため、総務にある警棒も持って立ってほしい」と頼まれた。帽子は警察官の制帽に似ている。担当者は「契約の範囲内だ」と言う。上長は今夜、電話に出られない。',
 'The evening before an event, the client’s contact says: “Many visitors are coming tomorrow. Please wear this navy cap and a SECURITY armband. Also, just in case, carry the baton from General Affairs.” The cap looks like a police cap. The contact says, “It’s within the contract.” Your supervisor cannot take calls tonight.',
 [('帽子と腕章を着けてよいか。何を確かめるか', 'May you wear the cap and armband? What do you check?'),
  ('総務の警棒を持って立てるか', 'May you carry the General Affairs baton?'),
  ('「契約の範囲内だ」と言われたとき、何で確かめるか', 'When told “It’s within the contract,” how do you check?'),
  ('担当者に何と答え、誰に、いつ報告するか', 'What do you tell the contact, and who do you report to, and when?')],
 '34–44分（TTX 約10分）。判断がぶつかる要素：依頼者の明確な依頼と法第16条・第17条、上長に連絡がつかないこと、イベントが翌日に迫っていること。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'帽子と腕章 ／ The cap and armband','a':[
  ('警察官と誤認されない服装でなければならない（第16条第1項）。制帽に似た帽子は、その点を確かめる必要がある','Your uniform must not look like a police uniform (Art. 16). A cap like a police cap needs checking.'),
  ('服装は会社が届け出ている。変更の届出は使用の前日まで。着けるかどうかは自分で決めず、会社に確認する','The company registers uniforms, and changes must be registered by the day before. Do not decide yourself; ask the company.')]},
 {'num':'02','q':'総務の警棒 ／ The baton','a':[
  ('護身用具は、会社が種類・規格を届け出ている（第17条第2項）。公安委員会規則で制限される','The company registers protective equipment (Art. 17). The Commission’s rules limit it.'),
  ('依頼者の物を、自分の判断で携帯しない','Do not carry the client’s equipment on your own decision.')]},
], '警備業法 第16条、第17条。' + UNYO + ' 第15 2(3)。架空シナリオ',
 '解答例（講師確認用の案）。44–49分。腕章そのものが届出の対象になるかは、会社の届出内容による [要確認：会社に確認]。断言しない。')
d.debrief(2, [
 {'num':'03','q':'契約の範囲を何で確かめるか ／ How do you check the contract?','a':[
  ('契約の書面に、用いる服装と使用する機器・資機材が書かれている（施行規則第33条第1号ヘ・ト）','The contract document states the uniform and the equipment used (Ordinance Art. 33, item 1).'),
  ('担当者の言葉ではなく、会社と契約の書面で確かめる','Check with the company and the contract document, not the contact’s words.')]},
 {'num':'04','q':'何と答え、誰に報告するか ／ What do you say, and to whom?','a':[
  ('「会社に確認してからお答えします」。依頼の内容、時刻、担当者名を記録する','“I will check with my company and get back to you.” Record the request, the time and the contact’s name.'),
  ('上長に連絡がつかなければ、緊急連絡体制の次の人へ、今夜のうちに伝える','If your supervisor cannot be reached, tell the next person on the emergency contact list tonight.')]},
], '警備業法 第19条。警備業法施行規則 第33条第1号ヘ・ト。架空シナリオ',
 '解答例（講師確認用の案）。49–52分。連絡の順番は Site SOP による。',
 final=('その場で引き受けない。服装と護身用具は会社の届出と契約の書面で決まる。会社に確認してから答え、今夜のうちに報告する', 'Do not agree on the spot. Uniforms and equipment follow the company’s registration and the contract. Check with the company first, and report tonight.'))
d.section('まとめとソース')
d.summary([
 ('18歳未満の者と、第3条第1号〜第7号に当たる者は、警備員になれない（第14条）', 'People under 18, and people in Article 3, items 1–7, cannot be guards (Art. 14).'),
 ('服装と護身用具は、法令・会社の届出・契約の書面で決まる。自分の判断で変えない', 'Uniforms and protective equipment follow the law, the company’s registration and the contract. Do not change them yourself.'),
 ('警備員の違反は、会社への指示・営業停止につながる（第48条・第49条）', 'A guard’s violation can lead to orders or a business suspension for the company (Arts. 48–49).'),
], ('次の時限','NEXT'), '第3時限：警備業法以外の法令（憲法・刑事訴訟法・刑法・遺失物法）で、できること・できないことを確かめる',
 'Period 3: We check what guards can and cannot do under other laws: the Constitution, criminal procedure, the Penal Code and the Lost Property Act.',
 '52–55分。休憩 09:55–10:00。')
d.sources([
 ('警備業法　第1条、第2条、第3条、第14条、第16条、第17条、第19条、第21条、第22条、第48条、第49条', 'Security Business Act'),
 ('警備業法施行規則　第27条、第33条第1号、第38条第2項・第5項、第66条第1項第1号ロ', 'Ordinance for Enforcement of the Security Business Act'),
 (UNYO + '（2024年6月27日）第15、第16、第20', 'National Police Agency, Interpretation and Application Standards (June 27, 2024)'),
 ('警察庁「警備員等の護身用具の携帯の禁止及び制限に関する都道府県公安委員会規則の基準について」（2024年3月29日）', 'National Police Agency, Standard for Rules on Protective Equipment (March 29, 2024)'),
 (JIKO + ' 別添1(1)・別記様式1', 'National Police Agency, Reports on Incidents Involving Security Companies (March 8, 2024)'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
out(d)
