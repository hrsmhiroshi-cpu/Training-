import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Deck
from common import SOP_JA, DEC, LOGO, out
d = Deck(1, '01 第1時限 警備業務実施の基本原則（12/20 現任教育）', '08:00–08:55',
 '第1時限｜基本教育 イ 警備業務実施の基本原則 / Period 1 | Basic Training: Basic Principles of Security Work',
 '基本原則', 'Basic Principles', LOGO)
d.section('表紙と、この時限で身につくこと')
d.cover('第1時限 ｜ 基本教育 イ', 'Period 1 | Basic Training, Item I', '警備業務実施の基本原則', 'Basic Principles of Security Work',
 '警備業法第15条と、判断の順序', 'Article 15 of the Security Business Act, and the Order of Judgment',
 '08:00–08:55（55分）。施行規則第38条第2項の表 二の項（現任）の基本教育 イ「警備業務実施の基本原則に関すること」。現任教育は毎年度10時間以上（同条第5項）。受講者は今年度の現任教育を受けていない警備員。', sm=True)
d.goals([
 ('法第15条が禁じていることを、3つに分けて条文で言える', 'Explain the three things Article 15 forbids, using the law.'),
 ('警察庁が示す法第15条違反の例を挙げ、自分の現場に当てはめられる', 'Give the National Police Agency’s examples of violations, and apply them to your site.'),
 ('依頼者の指示と法令がぶつかるとき、判断の順序で動ける', 'Act in the order of judgment when the client’s request conflicts with the law.'),
], 'この時限で扱う教育事項（施行規則第38条第2項の表 二の項）／ Training item in this period',
 [('イ', '警備業務実施の基本原則', 'Basic principles of security work')],
 '0–4分。現任の受講者には「知っている」前提で進め、条文の言葉で言えるかを確かめる。法令の各論（警備業法・刑法など）は第2・第3時限。')
d.section('法第15条と、警察業務との違い')
d.rows('p1-principle', '警備業務実施の基本原則（法第15条）', 'Basic Principles of Security Work (Article 15)', [
 ('特別な権限はない：この法律により特別に権限を与えられているものでないことに留意する', 'No special powers: remember that this Act gives you no special powers.'),
 ('権利・自由を侵害しない：他人の権利及び自由を侵害してはならない', 'Do not violate the rights and freedom of others.'),
 ('正当な活動に干渉しない：個人若しくは団体の正当な活動に干渉してはならない', 'Do not interfere with the lawful activities of people or groups.'),
], '警備業法 第15条',
 '4–10分。条文を全員で読む。3つの要素に分けて、受講者に1つずつ言わせる。英訳は講師用の参考訳。',
 law=('警備業法 第15条', '警備業者及び警備員は、警備業務を行うに当たつては、この法律により特別に権限を与えられているものでないことに留意するとともに、他人の権利及び自由を侵害し、又は個人若しくは団体の正当な活動に干渉してはならない。',
      'Security companies and guards must remember that this Act gives them no special powers. They must not violate the rights and freedom of others, or interfere with the lawful activities of people or groups.'))
d.rows('p1-police', '警察業務との違い（解釈運用基準 第14 1）', 'How Security Work Differs from Police Work', [
 ('警備業務は、他人の身体・財産等を守るので、一見、警察業務に似ている', 'Security work protects people and property, so it can look like police work.'),
 ('しかし、営利を目的として、特定人の依頼に基づいて、特定人のためにのみ行う', 'But it is done for business, at the request of a specific client, and only for that client.'),
 ('公共の安全と秩序の維持に当たる警察業務とは、本質を異にする', 'It is different in nature from police work, which keeps public safety and order.'),
 ('飽くまでも、私人のいわゆる管理権等の範囲内で行う', 'It must stay within the rights of a private party to manage its property (kanriken).'),
], '警備業法 第15条。警察庁「警備業法等の解釈運用基準について」第14 1',
 '10–15分。「管理権等の範囲内」：施設の管理権者（依頼者）が持つ権限の範囲で、その補助者として動く。3つの問いの②「どの立場で動くのか」につながる。')
d.rows('p1-examples', '法第15条違反の具体例（解釈運用基準 第14 2）', 'Examples of Violating Article 15 (National Police Agency)', [
 ('労働組合の適法な集会・デモ行進等の周辺で、大勢で長時間ば声を浴びせ、唾を吐きかけるなどの嫌がらせをする', 'Around a lawful union meeting or demonstration, many guards shout abuse for a long time or spit at people.'),
 ('買物中の客に、疑うべき具体的な理由がないのに、携帯品の提出と、盗んだ物でないことの証明を求める', 'Asking a shopper, with no specific reason to suspect them, to show their belongings and prove they did not steal.'),
 ('依頼者の店頭に違法駐車をした者に、長時間の説教をする。始末書の提出を求める', 'Lecturing a person who parked illegally in front of the client’s shop for a long time, or demanding a written apology.'),
 ('窃盗犯人を現行犯逮捕して、長時間にわたり、所持品・身元等について調べる', 'Arresting a thief in the act, then spending a long time checking their belongings and identity.'),
], '警備業法 第15条。警察庁「警備業法等の解釈運用基準について」第14 2',
 '15–21分。各例について「自分の現場なら、どの場面に当たるか」を1人ずつ挙げさせる（例：受付での手荷物、駐車場、退職者の来訪）。',
 sop=('手荷物の確認や声かけの手順は、' + SOP_JA, 'For bag checks and speaking to people, follow the contract and the Site SOP based on it.'))
d.cards('p1-line', '「干渉」と「侵害」の線', 'Where Interference and Violation Begin', [
 {'num':'01','h':'正当な活動への干渉','hen':'Interfering with Lawful Activity','items':[
  ('相手の行為が合法的な活動である','The other person is doing something lawful.'),
  ('それに対し、威圧的言動その他の積極的行為をする','You respond with forceful words or other active steps.'),
  ('周囲の状況から判断して、相当性を欠く','Given the situation, your response is not reasonable.')]},
 {'num':'02','h':'相手が違法なとき','hen':'When the Other Person Acts Unlawfully','items':[
  ('相手の行為が違法なら、正当な活動への干渉にはならない','If the other person’s act is unlawful, it is not interference with lawful activity.'),
  ('しかし、限度を超えて過剰防衛等に当たれば、他人の権利自由の侵害になる','But if you go too far, such as excessive self-defense, you violate their rights and freedom.')]},
], '警察庁「警備業法等の解釈運用基準について」第14 2',
 '21–26分。01の3つがそろうと「干渉」の一般的基準に当たる。02：相手が違法でも、やりすぎれば法第15条違反になる。正当防衛と過剰防衛は第3時限（刑法第36条）で扱う。')
d.section('契約内容と、判断の順序')
d.rows('p1-contract', 'どこまで扱うかは、契約内容で決まる', 'The Contract Decides What You Handle', [
 ('警備業者は、契約を結ぶ前に、契約の概要を書いた書面を依頼者に渡す（法第19条第1項）', 'Before signing a contract, the company gives the client a document summarizing it (Article 19).'),
 ('施設警備では、警備員の人数と担当業務、鍵の管理、盗難等の事故発生時の措置、報告の方法などを書く', 'For facility security, it states the number of guards and their tasks, key control, what to do when theft or other incidents occur, and how to report.'),
 ('Site SOP は、契約内容を現場の手順にしたもの', 'The Site SOP turns the contract into site procedures.'),
 ('依頼者の指示でも、契約内容と法令を超えることはできない', 'Even a client’s instruction cannot go beyond the contract and the law.'),
], '警備業法 第15条・第19条第1項。警備業法施行規則 第33条第1号ニ・チ・リ・ヌ',
 '26–31分。施行規則第33条第1号のうち、ニ（警備員の人数及び担当業務）、チ（鍵の管理）、リ（盗難等の事故発生時の措置）、ヌ（報告の方法、頻度及び時期）を示す。04は法第15条（特別な権限はない）から導く。',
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
 '31–35分。判断の順序と3つの問いは指導教育責任者の方針。この後の全時限の TTX と DEBRIEF は、この順序で答えを示す。')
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
 ('警備業法　第15条、第19条第1項', 'Security Business Act'),
 ('警備業法施行規則　第33条第1号、第38条第2項・第5項', 'Ordinance for Enforcement of the Security Business Act'),
 ('警察庁「警備業法等の解釈運用基準について」（2024年6月27日）第14 1・2', 'National Police Agency, Interpretation and Application Standards (June 27, 2024)'),
 ('刑事訴訟法　第212条、第213条', 'Code of Criminal Procedure'),
 (DEC + '：判断の順序、3つの問い', 'Decision by the Chief Training Instructor (December 12, 2026)'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
out(d)
