import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Deck
from common import SOP_JA, DEC, LOGO, out
UNYO = '警察庁「警備業法等の解釈運用基準について」'
d = Deck(1, '01 第1時限 警備業務実施の基本原則（12/20 現任教育）', '08:00–08:55',
 '第1時限｜基本教育 イ 警備業務実施の基本原則 / Period 1 | Basic Training: Basic Principles of Security Work',
 '基本原則', 'Basic Principles', LOGO)
d.section('表紙')
d.cover('第1時限 ｜ 基本教育 イ', 'Period 1 | Basic Training, Item I', '警備業務実施の基本原則', 'Basic Principles of Security Work',
 '警備業法第15条と、判断の順序', 'Article 15 of the Security Business Act, and the Order of Judgment',
 '08:00–08:55（55分）。施行規則第38条第2項の表 二の項（現任）の基本教育 イ「警備業務実施の基本原則に関すること」。現任教育は毎年度10時間以上（同条第5項）。受講者は今年度の現任教育を受けていない警備員。', sm=True)
d.section('なぜ毎年学ぶのか、警備業務とは何か')
d.rows('p1-why', 'なぜ毎年、教育を受けるのか', 'Why We Train Every Year', [
 ('警備業務は、人の生命、身体、財産等を守ることを主な内容とする業務である', 'Security work mainly protects people’s lives, bodies and property.'),
 ('警備員は、業務中に起きる様々な事象に、適法、妥当かつ臨機応変に対応することを求められる', 'Guards must respond to many kinds of events lawfully, properly and flexibly.'),
 ('瞬時の判断で的確に対応するには、一般人の常識の範囲を超えた専門的な知識と技能が要る', 'To act correctly in a moment, you need expert knowledge and skills beyond common sense.'),
 ('そのため、警備員は知識と能力の向上に努め、会社は教育と指導監督を行う。現任教育は毎年度10時間以上', 'So guards must keep improving, and companies must train and supervise them. In-service training is 10+ hours every year.'),
], '警備業法 第21条。警備業法施行規則 第38条第5項。' + UNYO + ' 第20 1(1)',
 '0–5分。解釈運用基準 第20 1(1)：警備員が不断の努力を重ね、専門的な知識及び技能を錬磨し、厳正な規律に従って業務を行う必要がある。第20 1(2)：警備業者は自らの責任で教育を行い、他社が教育済みでも義務を免れない。')
d.cards('p1-define', '施設警備業務とは', 'What Facility Security Work Is', [
 {'num':'01','h':'警備業務（法第2条第1項）','hen':'Security Work (Article 2)','items':[
  ('「他人の需要に応じて行う」＝他人との契約に基づき、他人のために行う','“At the request of others” means under a contract, for someone else.'),
  ('第1号：事務所、住宅、興行場、駐車場、遊園地等（警備業務対象施設）における盗難等の事故の発生を警戒し、防止する業務','No. 1: Watching for and preventing theft and other incidents at offices, homes, theaters, parking lots, amusement parks and similar facilities.')]},
 {'num':'02','h':'「盗難等の事故」の範囲','hen':'What “Theft and Other Incidents” Covers','items':[
  ('盗難だけではない。人の生命・身体に危険を及ぼし、財産に損害を及ぼすおそれのある犯罪、事故その他の危険な事態','Not only theft. Crimes, accidents and other dangers that may harm life, body or property.'),
  ('施設の活動の正常な運行を妨げ、施設の正常な状態を損なうような、緊急の対処が必要な事象全般','Any urgent event that disrupts normal activity at the facility or harms its normal condition.')]},
], '警備業法 第2条第1項第1号。' + UNYO + ' 第2 1(1)・(2)',
 '5–9分。解釈運用基準 第2 1(2)：工場、学校等のほか海水浴場、湖等に設けられた施設等も警備業務対象施設に当たる。3つの問いの①「何を守っているのか（People / Asset / Reputation）」につながる。')
d.section('法第15条と、警察業務との違い')
d.rows('p1-principle', '警備業務実施の基本原則（法第15条）', 'Basic Principles of Security Work (Article 15)', [
 ('特別な権限はない：この法律により特別に権限を与えられているものでないことに留意する', 'No special powers: remember that this Act gives you no special powers.'),
 ('権利・自由を侵害しない：他人の権利及び自由を侵害してはならない', 'Do not violate the rights and freedom of others.'),
 ('正当な活動に干渉しない：個人若しくは団体の正当な活動に干渉してはならない', 'Do not interfere with the lawful activities of people or groups.'),
], '警備業法 第15条',
 '9–14分。条文を全員で読む。3つの要素に分けて、受講者に1つずつ言わせる。英訳は講師用の参考訳。',
 law=('警備業法 第15条', '警備業者及び警備員は、警備業務を行うに当たつては、この法律により特別に権限を与えられているものでないことに留意するとともに、他人の権利及び自由を侵害し、又は個人若しくは団体の正当な活動に干渉してはならない。',
      'Security companies and guards must remember that this Act gives them no special powers. They must not violate the rights and freedom of others, or interfere with the lawful activities of people or groups.'))
d.rows('p1-police', '警察業務との違い（解釈運用基準 第14 1）', 'How Security Work Differs from Police Work', [
 ('警備業務は、他人の身体・財産等を守るので、一見、警察業務に似ている', 'Security work protects people and property, so it can look like police work.'),
 ('しかし、営利を目的として、特定人の依頼に基づいて、特定人のためにのみ行う', 'But it is done for business, at the request of a specific client, and only for that client.'),
 ('公共の安全と秩序の維持に当たる警察業務とは、本質を異にする', 'It is different in nature from police work, which keeps public safety and order.'),
 ('飽くまでも、私人のいわゆる管理権等の範囲内で行う', 'It must stay within the rights of a private party to manage its property (kanriken).'),
], '警備業法 第15条。警察庁「警備業法等の解釈運用基準について」第14 1',
 '14–18分。「管理権等の範囲内」：施設の管理権者（依頼者）が持つ権限の範囲で、その補助者として動く。3つの問いの②「どの立場で動くのか」につながる。')
d.rows('p1-examples', '法第15条違反の具体例（解釈運用基準 第14 2）', 'Examples of Violating Article 15 (National Police Agency)', [
 ('労働組合の適法な集会・デモ行進等の周辺で、大勢で長時間ば声を浴びせ、唾を吐きかけるなどの嫌がらせをする', 'Around a lawful union meeting or demonstration, many guards shout abuse for a long time or spit at people.'),
 ('買物中の客に、疑うべき具体的な理由がないのに、携帯品の提出と、盗んだ物でないことの証明を求める', 'Asking a shopper, with no specific reason to suspect them, to show their belongings and prove they did not steal.'),
 ('依頼者の店頭に違法駐車をした者に、長時間の説教をする。始末書の提出を求める', 'Lecturing a person who parked illegally in front of the client’s shop for a long time, or demanding a written apology.'),
 ('窃盗犯人を現行犯逮捕して、長時間にわたり、所持品・身元等について調べる', 'Arresting a thief in the act, then spending a long time checking their belongings and identity.'),
], '警備業法 第15条。警察庁「警備業法等の解釈運用基準について」第14 2',
 '18–22分。各例について「自分の現場なら、どの場面に当たるか」を1人ずつ挙げさせる（例：受付での手荷物、駐車場、退職者の来訪）。')
d.rows('p1-apply', '自分の現場に置き換える', 'Apply It to Your Own Site', [
 ('受付で、来訪者のかばんの中を見せてもらう場面はあるか。その理由は具体的か', 'At reception, do you ever ask to see inside a visitor’s bag? Is the reason specific?'),
 ('敷地内の駐車・駐輪の注意で、話が長くなっていないか。書面を求めていないか', 'When warning about parking on site, do you talk too long, or ask for a written apology?'),
 ('取り押さえた後や事情を聞くとき、所持品や身元を長く調べていないか', 'After holding someone or asking what happened, do you spend a long time checking their things or identity?'),
 ('社内の集会・抗議・ビラ配りがあったとき、どう対応する決まりになっているか', 'If there is a meeting, protest or leafleting at the site, what does your procedure say?'),
], UNYO + ' 第14 2（具体例を現場の場面に置き換えた問い）',
 '22–25分。1問ずつ受講者に答えさせる。正解を言わせるのではなく、自分の現場の手順を言えるかを確かめる。手順が分からない受講者は、上長に確認するよう伝える。',
 sop=('声かけ・手荷物・集会などへの対応は、' + SOP_JA, 'For speaking to people, bags and gatherings, follow the contract and the Site SOP based on it.'))
d.cards('p1-line', '「干渉」と「侵害」の線', 'Where Interference and Violation Begin', [
 {'num':'01','h':'正当な活動への干渉','hen':'Interfering with Lawful Activity','items':[
  ('相手の行為が合法的な活動である','The other person is doing something lawful.'),
  ('それに対し、威圧的言動その他の積極的行為をする','You respond with forceful words or other active steps.'),
  ('周囲の状況から判断して、相当性を欠く','Given the situation, your response is not reasonable.')]},
 {'num':'02','h':'相手が違法なとき','hen':'When the Other Person Acts Unlawfully','items':[
  ('相手の行為が違法なら、正当な活動への干渉にはならない','If the other person’s act is unlawful, it is not interference with lawful activity.'),
  ('しかし、限度を超えて過剰防衛等に当たれば、他人の権利自由の侵害になる','But if you go too far, such as excessive self-defense, you violate their rights and freedom.')]},
], '警察庁「警備業法等の解釈運用基準について」第14 2',
 '25–28分。01の3つがそろうと「干渉」の一般的基準に当たる。02：相手が違法でも、やりすぎれば法第15条違反になる。正当防衛と過剰防衛は第3時限（刑法第36条）で扱う。')
d.section('苦情・契約内容と、判断の順序')
d.rows('p1-complaint', '苦情の解決（法第20条）', 'Handling Complaints (Article 20)', [
 ('警備業者は、常に、警備業務について、依頼者等からの苦情の適切な解決に努める', 'Security companies must always work to resolve complaints about their security work properly.'),
 ('「依頼者等」とは、依頼者のほか、警備業務を行う場所の周辺住民、通行者等', '“Clients and others” means the client, and also people living near the site and people passing by.'),
 ('来訪者は、警備員の対応を、その企業の対応として見る', 'Visitors see a guard’s response as the company’s response.'),
 ('苦情を受けたら、その場で言い争わない。日時・相手・内容をそのまま記録し、上長に報告する', 'If you get a complaint, do not argue. Record the time, the person and what they said, and report it.'),
], '警備業法 第20条。' + UNYO + ' 第19。' + DEC,
 '28–30分。03は指導教育責任者の決定（コーポレートセキュリティの定義：来訪者からは企業の対応として見られる）。',
 sop=('苦情の受付と報告先は、' + SOP_JA, 'For receiving complaints and who to report to, follow the contract and the Site SOP based on it.'))
d.rows('p1-contract', 'どこまで扱うかは、契約内容で決まる', 'The Contract Decides What You Handle', [
 ('警備業者は、契約を結ぶ前に、契約の概要を書いた書面を依頼者に渡す（法第19条第1項）', 'Before signing a contract, the company gives the client a document summarizing it (Article 19).'),
 ('施設警備では、警備員の人数と担当業務、鍵の管理、事故発生時の措置、報告の方法などを書く', 'For facility security, it lists guard numbers and tasks, key control, incident response and reporting.'),
 ('Site SOP は、契約内容を現場の手順にしたもの', 'The Site SOP turns the contract into site procedures.'),
 ('依頼者の指示でも、契約内容と法令を超えることはできない', 'Even a client’s instruction cannot go beyond the contract and the law.'),
], '警備業法 第15条・第19条第1項。警備業法施行規則 第33条第1号ニ・チ・リ・ヌ',
 '30–33分。施行規則第33条第1号のうち、ニ（警備員の人数及び担当業務）、チ（鍵の管理）、リ（盗難等の事故発生時の措置）、ヌ（報告の方法、頻度及び時期）を示す。04は法第15条（特別な権限はない）から導く。',
 sop=('担当業務・事故発生時の措置・報告は、' + SOP_JA, 'For your tasks, incident response and reporting, follow the contract and the Site SOP based on it.'))
d.cards('p1-order', '判断の順序と、3つの問い', 'The Order of Judgment and Three Questions', [
 {'num':'01','h':'判断の順序','hen':'Order of Judgment','items':[
  ('① 人命','1. Human life'),
  ('② 法令','2. The law'),
  ('③ 契約内容と、それに基づく Site SOP','3. The contract and the Site SOP based on it'),
  ('④ 依頼者の要望','4. The client’s wishes')]},
 {'num':'02','h':'3つの問い','hen':'Three Questions','items':[
  ('何を守っているのか（People / Asset / Reputation）','What are you protecting? (People, Assets, Reputation)'),
  ('どの立場で動くのか（私人か、管理権者の補助者か）','In what role are you acting? (Private person, or helper of the property manager?)'),
  ('その手段は最小限か','Is your method the least you need?')]},
], DEC + '。警備業法 第15条',
 '33–35分。判断の順序と3つの問いは指導教育責任者の方針。この後の全時限の TTX と DEBRIEF は、この順序で答えを示す。')
d.section('TTX と DEBRIEF')
d.ttx('退職者の紙袋', 'A Former Employee’s Paper Bag',
 '16時、受付。朝、総務部長から「元社員Xが帰るとき、紙袋の中を必ず確認しろ。拒んだら帰すな」と指示されている。Xは社員Yとの面会を終え、紙袋を持って退館しようとする。総務部長は会議中で、電話がつながらない。Yは「何も渡していない」と言う。ロビーには来訪者が4人いる。',
 '4 p.m., reception. This morning the General Affairs Manager told you: “When former employee X leaves, check their paper bag. If they refuse, do not let them leave.” X finished a meeting with employee Y and is leaving with a paper bag. The manager is in a meeting and does not answer the phone. Y says, “I gave them nothing.” Four visitors are in the lobby.',
 [('総務部長の指示どおり、紙袋の中を確認できるか。根拠は何か', 'Can you check the paper bag as the manager told you? On what basis?'),
  ('Xが確認を拒んだら、帰さないことはできるか', 'If X refuses, can you stop X from leaving?'),
  ('依頼者の指示と法令がぶつかるとき、どう判断するか', 'When the client’s instruction conflicts with the law, how do you decide?'),
  ('総務部長に、何をどう報告するか', 'What do you report to the manager, and how?')],
 '35–45分（TTX 約10分）。判断がぶつかる要素：依頼者（管理権者）の明確な指示と法第15条、情報資産を守る要請と個人の権利、指示を出した本人に連絡がつかないこと、ロビーの来訪者の目。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'紙袋の中を確認できるか ／ Can you check the bag?','a':[
  ('警備員に特別な権限はない（法第15条）。見せるかどうかはXが決める。協力をお願いすることはできる','Guards have no special powers (Art. 15). X decides whether to show it. You may ask for cooperation.'),
  ('具体的な理由なく携帯品の提出を求めることは、違反例に挙がっている。Yは「何も渡していない」と言っている','Asking for belongings with no specific reason is a listed violation. Y says nothing was given.')]},
 {'num':'02','q':'帰さないことはできるか ／ Can you stop X from leaving?','a':[
  ('できない。指示があっても、力で止める権限はない。止めれば権利・自由の侵害になりうる','No. Even with the instruction, you have no power to stop X by force. Doing so can violate X’s rights.'),
  ('現行犯人の逮捕（刑事訴訟法第212条・第213条）の要件に当たる事実は、シナリオにはない','Nothing in the scenario meets the conditions for arresting a person caught in the act.')]},
], '警備業法 第15条。警察庁「警備業法等の解釈運用基準について」第14 2。刑事訴訟法 第212条・第213条。架空シナリオ',
 '解答例（講師確認用の案）。45–49分。依頼者は管理権者だが、管理権者の指示でも、警備員に法律上ない権限は生まれない。逮捕の要件は第3時限で詳しく扱う。')
d.debrief(2, [
 {'num':'03','q':'指示と法令がぶつかるとき ／ When the instruction conflicts with the law','a':[
  ('判断の順序は、人命 → 法令 → 契約内容と Site SOP → 依頼者の要望。法令が先','The order: life, law, contract and Site SOP, then the client’s wishes. The law comes first.'),
  ('指示のうち、法令の範囲でできること（協力のお願い、記録、報告）を行う','Do the parts of the instruction that the law allows: ask for cooperation, record and report.')]},
 {'num':'04','q':'何をどう報告するか ／ What do you report?','a':[
  ('時刻、Xへの声かけとXの返答、紙袋の特徴、退館した時刻と方向、Yの発言','The time, what you said to X and how X answered, the paper bag, when and which way X left, and what Y said.'),
  ('指示のうち実行しなかった部分と、その理由（法第15条）も伝える','Also say which part of the instruction you did not carry out, and why (Article 15).')]},
], DEC + '。警備業法 第15条・第19条。警備業法施行規則 第33条第1号ヌ。架空シナリオ',
 '解答例（講師確認用の案）。49–52分。指示を出した本人に連絡がつかないときの連絡先（上長・緊急連絡体制）は Site SOP による。',
 final=('法令の範囲で、協力をお願いし、断られたら止めずに記録する。指示のうちできなかったことと理由を、総務部長と上長に報告する', 'Within the law, ask X to cooperate. If X refuses, do not stop X; record it. Report to the manager and your supervisor what you could not do, and why.'))
d.section('まとめとソース')
d.summary([
 ('警備員に特別な権限はない。他人の権利・自由を侵害せず、正当な活動に干渉しない（法第15条）', 'Guards have no special powers. Do not violate rights or interfere with lawful activity (Article 15).'),
 ('警備業務は、私人の管理権等の範囲内で行う。依頼者の指示でも、法令を超えられない', 'Security work stays within a private party’s rights. A client’s instruction cannot go beyond the law.'),
 ('判断の順序：人命 → 法令 → 契約内容と Site SOP → 依頼者の要望', 'Order of judgment: life, law, contract and Site SOP, then the client’s wishes.'),
], ('次の時限','NEXT'), '第2時限：警備業法のきまり（欠格事由・服装・護身用具・契約の書面・教育）を確認する',
 'Period 2: We review the rules of the Security Business Act: eligibility, uniforms, protective equipment, contract documents and training.',
 '52–55分。休憩 08:55–09:00。')
d.sources([
 ('警備業法　第2条第1項、第15条、第19条第1項、第20条、第21条', 'Security Business Act'),
 ('警備業法施行規則　第33条第1号、第38条第2項・第5項', 'Ordinance for Enforcement of the Security Business Act'),
 ('警察庁「警備業法等の解釈運用基準について」（2024年6月27日）第2 1、第14 1・2、第19、第20 1', 'National Police Agency, Interpretation and Application Standards (June 27, 2024)'),
 ('刑事訴訟法　第212条、第213条', 'Code of Criminal Procedure'),
 (DEC + '：判断の順序、3つの問い', 'Decision by the Chief Training Instructor (December 12, 2026)'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
out(d)
