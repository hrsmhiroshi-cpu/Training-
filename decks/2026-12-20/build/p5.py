import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Deck
from common import SOP_JA, DEC, DEC14, LOGO, out
d = Deck(5, '05 第5時限 出入管理（12/20 現任教育）', '13:00–13:55',
 '第5時限｜業務別教育 イ 出入の管理の方法 / Period 5 | Job-Specific Training: Access Control',
 '出入管理', 'Access Control', LOGO)
d.section('表紙')
d.cover('第5時限 ｜ 業務別教育 イ', 'Period 5 | Job-Specific Training, Item I', '出入管理', 'Access Control',
 '来訪者・業者・VIP', 'Visitors, Contractors and VIPs',
 '13:00–13:55（55分）。施行規則第38条第3項の表（法第2条第1項第1号の警備業務）の業務別教育 イ「警備業務対象施設における人又は車両等の出入の管理の方法に関すること」。この時限から業務別教育。')
d.section('出入管理の基本と、権限の範囲')
d.rows('p5-basic', '出入管理の基本', 'Access Control Basics', [
 ('誰が、誰に、何の用で来たか。約束があるか', 'Who has come, to see whom, and why? Do they have an appointment?'),
 ('名乗りだけで本人として扱わない。社員・警察などを名乗っても身分証などで確かめる', 'Do not accept people just because of who they say they are, even staff or police. Check ID.'),
 ('入館証を貸し出し、退館のときに返してもらう', 'Lend a visitor pass, and get it back when they leave.'),
 ('来訪者名簿は個人情報。他の来訪者に見せない', 'The visitor list is personal information. Do not let other visitors see it.'),
], DEC + '。施行規則 第38条第3項。個人情報保護法 第2条第1項',
 '0–5分。02は指導教育責任者の決定（身分証の確認などを徹底し、出入管理を保つ）。確認に使う書類や方法は現場ごとに違うため、Site SOP で確認する。',
 sop=('確認の手順は、' + SOP_JA, 'For how to check, follow the contract and the Site SOP based on it.'))
d.rows('p5-law', '出入管理の根拠と限界', 'The Basis and Limits of Access Control', [
 ('出入管理は、施設の管理権者（依頼者）の管理権等の範囲内で、その補助者として行う', 'Access control is done within the property manager’s (client’s) rights, as their helper.'),
 ('誰の入館を認めるかは、契約内容とそれに基づく Site SOP に沿って判断する', 'Who may enter is decided by the contract and the Site SOP based on it.'),
 ('正当な理由なく建造物に侵入すること、退去を求められても退去しないことは、刑法第130条の罪', 'Entering a building without good reason, or not leaving when asked, is a crime (Penal Code Art. 130).'),
 ('それでも警備員に特別な権限はない。力で排除せず、記録して上長と依頼者に報告する。危険があれば110番', 'Still, guards have no special powers. Do not remove people by force. Record and report. Call 110 if there is danger.'),
], '警察庁「警備業法等の解釈運用基準について」第14 1。警備業法 第15条。刑法 第130条。' + DEC,
 '5–10分。01・02：3つの問いの②「どの立場で動くのか（管理権者の補助者）」。03：第3時限で確認した刑法の罪。現行犯人に当たるか、逮捕するかの判断は第3時限の要件による。帰らない相手への対応は第10時限（De-escalation）。')
d.rows('p5-bag', '手荷物の確認と、入館を断るとき', 'Bag Checks and Refusing Entry', [
 ('疑うべき具体的な理由なく、携帯品の提出や、盗んだ物でないことの証明を求めない', 'Do not ask people to show belongings or prove they stole nothing without a specific reason.'),
 ('入館を断るときも、力で止める権限はない。威圧せず、理由と相手の様子を記録して上長に報告する', 'Even when refusing entry, you have no power to stop people by force. Do not threaten. Record why and how they acted, and report it.'),
], '警備業法 第15条。警備業法等の解釈運用基準 第14 1・2',
 '10–15分。断ったあと相手が帰らないときの対応は第10時限（De-escalation）で扱う。解釈運用基準 第14 2は、法第15条違反の例として「デパートで買物中の客に対し、疑うべき具体的な理由がないにもかかわらず、携帯品の提出を求め、窃取したものでないことの証明を求めること」を挙げている。',
 law=('解釈運用基準 第14 1', '警備業務は、飽くまでも、私人のいわゆる管理権等の範囲内で行われるべきもの', 'Security work must be done only within the scope of a private party’s rights to manage its property.'),
 sop=('手荷物の確認と、入館を断る手順は、' + SOP_JA, 'For bag checks and refusing entry, follow the contract and the Site SOP based on it.'))
d.rows('p5-info', '来訪者の情報を守る', 'Protecting Visitor Information', [
 ('来訪者名簿・入館記録には、個人情報（氏名など特定の個人を識別できる情報）が含まれる', 'Visitor lists and entry records contain personal information, such as names.'),
 ('名簿は他の来訪者に見えない位置に置く。記帳後は閉じる', 'Keep the list out of other visitors’ sight. Close it after each sign-in.'),
 ('「◯◯さんはいますか」という問い合わせに、在席や予定を答えるかは Site SOP による', 'Whether to answer “Is … here?” follows the Site SOP.'),
 ('相手が警察・社員・取引先を名乗っても、その場で答えず、依頼者の担当者に取り次ぐ', 'Even if the person says they are police, staff or a business partner, do not answer on the spot. Pass it to the client’s contact.'),
], '個人情報の保護に関する法律 第2条第1項、第27条第1項。' + DEC,
 '15–19分。第27条第1項：個人情報取扱事業者は、あらかじめ本人の同意を得ないで、個人データを第三者に提供してはならない（例外あり。第3時限）。例外に当たるかを警備員がその場で判断しない。04の取次ぎ先は Site SOP で確認する [要確認]。',
 sop=('問い合わせへの対応と取次ぎ先は、' + SOP_JA, 'For inquiries and who to pass them to, follow the contract and the Site SOP based on it.'))
d.cards('p5-vendor', '業者と VIP', 'Contractors and VIPs', [
 {'num':'01','h':'業者（清掃・設備点検・配送）','hen':'Contractors: Cleaning, Maintenance, Delivery','items':[
  ('作業の予定と作業者を確認する','Check the work schedule and who the workers are.'),
  ('立ち入れる範囲を伝える','Tell them where they may go.'),
  ('作業中の書類や画面に注意する → 第9時限','Watch for papers and screens during the work. → Period 9')]},
 {'num':'02','h':'役員・VIP の来訪','hen':'Executive and VIP Visits','items':[
  ('来訪予定は秘密情報として扱う → 第9時限','Treat visit plans as confidential. → Period 9'),
  ('誰が案内し、どの動線を使うかは、事前に確認する','Check in advance who will guide them and which route they will use.')]},
], '契約内容とそれに基づく Site SOP',
 '19–23分。',
 sop=('業者と VIP の受け入れ手順は、' + SOP_JA, 'For receiving contractors and VIPs, follow the contract and the Site SOP based on it.'))
d.rows('p5-vehicle-key', '自分の現場で確かめる：車両と鍵', 'Check at Your Own Site: Vehicles and Keys', [
 ('教育事項 イは「人又は車両等の出入の管理の方法」。車両は、何で確かめて入れるか（予定表・入構証・車両番号など）', 'Item I covers people and vehicles. How do you check a vehicle before letting it in (schedule, pass, plate number)?'),
 ('鍵の管理は、契約の概要の書面に書く事項の一つ（施行規則第33条第1号チ）', 'Key control is one of the items written in the contract summary (Ordinance Art. 33, No. 1, Chi).'),
 ('どの鍵を、誰に、どの手続で貸し出し、返却をどう記録するか', 'Which keys, to whom, by what procedure? How do you record their return?'),
 ('鍵が返らないとき・紛失したとき、誰に連絡するか', 'If a key is not returned or is lost, who do you contact?'),
], '警備業法施行規則 第33条第1号チ、第38条第3項',
 '23–28分。1問ずつ受講者に答えさせる。自分の現場の手順を言えない受講者は、上長と Site SOP で確認するよう伝える。',
 sop=('車両の入構と鍵の管理は、' + SOP_JA, 'For vehicles and key control, follow the contract and the Site SOP based on it.'))
d.section('TTX と DEBRIEF')
d.ttx('「私の客だ」と「警察です」', '“They’re My Guests” and “Police”',
 '18時半、受付は一人。役員Gが来訪者2人を連れて来て「私の客だ。記帳も入館証もいらない」と言い、ゲートへ向かう。Site SOP では全員が記帳し入館証を付ける。同じとき、私服の男性が「警察です。社員Fさんがいるか教えてください。上に通して」と言い、手帳のような物を一瞬見せた。',
 '6:30 p.m. You are alone at reception. Executive G arrives with two visitors and says, “They’re my guests. No sign-in or passes needed,” and walks to the gate. The Site SOP says everyone signs in and wears a pass. At the same time, a man in plain clothes says, “Police. Tell me if employee F is here and let me go up,” and quickly shows something like a badge.',
 [('役員Gの来訪者2人を、どう扱うか', 'How do you handle G’s two visitors?'),
  ('私服の男性に、Fの在席を答えるか。上に通すか', 'Do you tell the man whether F is here? Do you let him go up?'),
  ('二つが同時に起きている。誰に、何を、どの順で連絡するか', 'Both happen at once. Who do you contact, about what, and in what order?'),
  ('Gが制止を聞かずに来訪者を通したら、何をするか', 'If G takes the visitors in anyway, what do you do?')],
 '28–38分（TTX 約10分）。判断がぶつかる要素：依頼者側の役員の指示と Site SOP（契約内容）、警察を名乗る人への協力と社員の情報の扱い、受付が一人で二つが同時に起きていること。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'役員Gの来訪者 ／ G’s visitors','a':[
  ('Gに丁寧に、Site SOP どおり記帳と入館証をお願いする。名乗りや肩書だけで手順を外さない','Politely ask G for sign-in and passes, as the Site SOP says. Do not skip steps because of a title.'),
  ('誰が手順の例外を認められるかは契約内容と Site SOP による [要確認]','Who may allow an exception depends on the contract and the Site SOP [to be confirmed].')]},
 {'num':'02','q':'私服の男性 ／ The plain-clothes man','a':[
  ('名乗りだけで本人として扱わない。所属・氏名を聞き、手帳を確認させてもらう','Do not accept him just because of what he says. Ask his unit and name, and ask to see the badge.'),
  ('Fの在席は答えず、上にも通さず、依頼者の担当者と上長に連絡して判断を仰ぐ','Do not say whether F is here or let him up. Contact the client and your supervisor for a decision.')]},
], DEC + '（身分証の確認などを徹底）。個人情報の保護に関する法律 第2条第1項。架空シナリオ',
 '解答例（講師確認用の案）。38–45分。警察官の身分の確かめ方と、捜査への協力の窓口は Site SOP と依頼者の決まりによる [要確認：指導教育責任者が確認]。')
d.debrief(2, [
 {'num':'03','q':'連絡の順序 ／ Order of contacts','a':[
  ('一人で両方を決めない。上長に二つを同時に伝え、依頼者の担当者にも知らせる','Do not decide both alone. Tell your supervisor about both at once, and inform the client’s contact.'),
  ('どちらも人命の危険はない。判断の順序（人命→法令→契約内容と Site SOP→依頼者の要望）で整理する','No life is at risk. Sort it by the order of judgment: life, law, contract and SOP, then requests.')]},
 {'num':'04','q':'Gが通したら ／ If G takes them in','a':[
  ('力で止める権限はない（法第15条）','You have no power to stop them by force (Article 15).'),
  ('人数・特徴・行き先・時刻と、Gの言葉をそのまま記録し、上長と依頼者の担当者に報告する','Record the number, appearance, destination, time and G’s exact words, and report them.')]},
], '警備業法 第15条。' + DEC + '（判断の順序）。架空シナリオ',
 '解答例（講師確認用の案）。45–50分。',
 final=('肩書や名乗りで手順を外さない。Fの情報は出さない。力で止めず、記録して上長と担当者へ', 'Do not skip steps for titles or claims. Do not give out F’s information. Do not use force; record and report.'))
d.section('まとめとソース')
d.summary([
 ('誰が、誰に、何の用で来たか。名乗っただけで本人として扱わない', 'Who, to see whom, and why. Do not accept people just because of who they say they are.'),
 ('手荷物の確認も、入館を断るときも、特別な権限はない。威圧しない', 'For bag checks and refusing entry, you have no special powers. Do not use force.'),
 ('業者は予定と範囲を確認する。VIP の来訪予定は秘密情報', 'Check contractors’ schedules and areas. VIP visit plans are confidential.'),
], ('次の時限','NEXT'), '第6時限：巡回。何を見て、どこを確かめ、何を記録するか',
 'Period 6: Patrol — what to look at, what to check and what to record.',
 '50–55分。休憩 13:55–14:00。')
d.sources([
 ('警備業法　第15条', 'Security Business Act'),
 ('警備業法施行規則　第33条第1号チ、第38条第3項', 'Ordinance for Enforcement of the Security Business Act'),
 ('刑法　第130条', 'Penal Code'),
 ('警察庁「警備業法等の解釈運用基準について」（2024年6月27日）第14 1・2', 'National Police Agency, Interpretation and Application Standards (June 27, 2024)'),
 ('個人情報の保護に関する法律　第2条第1項、第27条第1項', 'Act on the Protection of Personal Information'),
 (DEC + '：身分証の確認などを徹底し、出入管理を保つ。判断の順序', 'Decision by the Chief Training Instructor (December 12, 2026)'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
out(d)
