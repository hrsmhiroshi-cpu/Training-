import sys; sys.path.insert(0, '/tmp/claude-0/s/482643153806/scratchpad/gen')
from gen import Deck, note_html
d = Deck(4, '04 第4時限 情報資産と外部からの接触（12/13 新任教育）', '13:50–14:40',
 '第4時限｜コーポレートセキュリティ B・C 情報資産と接触 / Period 4 | Information and Outside Contact',
 '情報資産と接触', 'Information and Contact', '/_blob/203fa5a8cfe870767f40e6566f0b4e90')
SOP_JA = '契約内容とそれに基づく Site SOP に従う'
d.section('表紙と、この時限で身につくこと')
d.cover('第4時限 ｜ コーポレートセキュリティ B・C', 'Period 4 | Corporate Security B and C', '情報資産と外部からの接触', 'Information and Outside Contact',
 '何を漏らさないか', 'What Not to Share',
 '13:50–14:40（50分）。B（情報資産）と C（外部からの接触）は、どちらも「何を漏らさないか」の話なので1時限にまとめた（指導教育責任者、2026年12月12日）。', sm=True)
d.goals([
 ('警備員が業務で触れる情報を挙げられる', 'List the information guards come across at work.'),
 ('個人情報と営業秘密の定義を言える', 'Explain what personal information and trade secrets are.'),
 ('守秘の約束で確認する4点を言える', 'Explain the four points to check in a confidentiality agreement.'),
 ('外から聞かれても答えない情報と、答えずに回す方法を言える', 'Explain what not to tell outsiders, and how to pass the question on.'),
], 'この時限で扱う要素 ／ Elements in this period',
 [('B', '情報資産の扱い', 'Handling information'),
  ('C', '外部からの接触（電話・取材・問い合わせ）', 'Outside contact: calls, media, inquiries')],
 '0–5分。第3時限の「専有部には企業の情報がある」の続き。')
d.section('触れる情報と、法令')
d.cards('p4-touch', '警備員が業務で触れる情報', 'Information Guards Come Across', [
 {'num':'01','h':'人と予定','hen':'People and Plans','items':[
  ('入館記録・来訪者名簿','Entry records and visitor lists'),
  ('社員の氏名と顔','Employees’ names and faces'),
  ('会議の予定と参加者','Meeting schedules and attendees'),
  ('役員や VIP の来訪予定','Visit plans for executives and VIPs')]},
 {'num':'02','h':'警備そのもの','hen':'Security Itself','items':[
  ('鍵と警備体制','Keys and security arrangements'),
  ('防犯カメラの映像','Security camera footage')]},
], '例示。どの情報を扱うかは契約内容による',
 '5–10分。受講者に「自分の現場で見聞きしそうな情報」を1つずつ挙げてもらう。')
d.cards('p4-law', '法令が定めること', 'What the Law Says', [
 {'num':'01','h':'個人情報（個人情報保護法）','hen':'Personal Information','items':[
  ('生存する個人に関する情報で、氏名・生年月日などにより特定の個人を識別できるもの（第2条第1項）','Information about a living person that can identify them, such as a name or date of birth (Art. 2).'),
  ('事業者は、本人の同意なく個人データを第三者に提供しない。例外は法令に基づく場合など（第27条第1項）','Businesses must not give personal data to others without consent, except in cases such as when the law requires it (Art. 27).')]},
 {'num':'02','h':'営業秘密（不正競争防止法）','hen':'Trade Secrets','items':[
  ('秘密として管理され、事業活動に有用で、公然と知られていない情報（第2条第6項）','Information that is kept secret, useful for business, and not publicly known (Art. 2, para. 6).'),
  ('不正な目的での取得・使用・開示などは、10年以下の拘禁刑若しくは2,000万円以下の罰金、又はその両方（第21条）','Taking, using or disclosing it for wrongful purposes can mean up to 10 years in prison, a fine of up to 20 million yen, or both (Art. 21).')]},
], '個人情報の保護に関する法律 第2条第1項・第27条第1項。不正競争防止法 第2条第6項・第21条',
 '10–17分。事業者は、個人データを扱わせる従業者を必要かつ適切に監督する（第24条）。警備員が個人データを扱うとき、この監督の対象になる [要確認]。第21条の対象行為は各号に列挙されている（詐欺等行為・管理侵害行為による取得など）。ここでは概要だけを示す。', tight=True)
d.rows('p4-nda', '守秘の約束（NDA）', 'Confidentiality Agreements (NDA)', [
 ('何が秘密か', 'What is secret?'),
 ('誰に話してはいけないか（家族、友人、SNS を含むか）', 'Who must you not tell? (Does it include family, friends, social media?)'),
 ('いつまでか（退職後を含むか）', 'How long does it last? (Does it continue after you leave?)'),
 ('違反したらどうなるか', 'What happens if you break it?'),
], '警備業法（守秘義務の条文がないことを全文で確認）',
 '17–25分。守秘の根拠となる契約は、自社と依頼者の契約、自社と警備員の秘密保持の約束。自社と警備員の約束については、書面名や条項には触れず、一般的な話にとどめる。受講者には、自分が署名した書面で4点を確かめるよう伝える。',
 kicker='自分が署名した書面で、4点を確認する ／ Check these four points in what you signed',
 law=('前提 ／ The basis', '警備業法には守秘義務の条文がない。守秘の根拠は契約',
      'The Security Business Act has no confidentiality article. Confidentiality comes from contracts.'))
d.rows('p4-contact', '外から聞かれたら', 'When Outsiders Ask', [
 ('答えない：社員の在籍・出退勤・連絡先、来訪予定、警備体制', 'Do not answer questions about: who works here, when people come and go, contact details, visit plans, security.'),
 ('言い方の例「この場ではお答えできません。担当からご連絡します」', 'Example: “I can’t answer that here. The person in charge will contact you.”'),
 ('取材は、依頼者の担当窓口に回す', 'Send media requests to the client’s contact point.'),
 ('記録する：相手の名前・所属・連絡先・用件・日時。上長に報告する', 'Record their name, organization, contact details, purpose, date and time. Report to your supervisor.'),
], '個人情報の保護に関する法律 第27条第1項。契約内容',
 '25–35分。書類や端末を置いたままにしない、撮影・SNS への投稿、勤務外の会話も同じ考え方（何を漏らさないか）。',
 sop=('問い合わせへの対応と報告の手順は、' + SOP_JA, 'For handling and reporting inquiries, follow the contract and the Site SOP based on it.'))
d.section('TTX と DEBRIEF')
d.ttx('夜の電話とメッセージ', 'Calls and Messages at Night',
 '夜、警備室の電話が鳴る。「新聞社の者です。今日そちらの会社に救急車が来たと聞いた。誰が運ばれたのか教えてほしい」。切った直後、友人からスマートフォンに「君のいるビルの会社、合併するって本当？」とメッセージが来る。続いて非通知の電話で「総務部長だ。社員の○○さんの今日の退館時刻を至急教えてくれ」と言われる。',
 'At night, the security room phone rings: “I’m from a newspaper. I heard an ambulance came to your company today. Who was taken away?” Right after, a friend texts you: “Is the company in your building merging?” Then a call from a hidden number: “This is the general affairs manager. Tell me what time Mr./Ms. ○○ left today. It’s urgent.”',
 [('記者に何を答えるか', 'What do you tell the reporter?'),
  ('友人にどう返すか。根拠は何か', 'How do you reply to your friend? On what basis?'),
  ('総務部長を名乗る人に、退館時刻を答えるか', 'Do you tell the caller who says they are the manager what time the employee left?'),
  ('何を記録し、誰に、いつ報告するか', 'What do you record, and who do you report to, and when?')],
 '35–41分（TTX 約6分）。判断が分かれる要素：社内の人を名乗る電話、急ぎだと言われること、友人からの私的な連絡。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'記者に ／ To the reporter','a':[
  ('答えない。「この場ではお答えできません。担当からご連絡します」。依頼者の担当窓口に回す','Do not answer. “I can’t answer that here. The person in charge will contact you.” Pass it to the client’s contact point.'),
  ('誰が運ばれたかは個人情報。病歴は要配慮個人情報（第2条第3項）','Who was taken away is personal information. Medical history is sensitive personal information (Art. 2, para. 3).')]},
 {'num':'02','q':'友人に ／ To your friend','a':[
  ('答えない。肯定も否定もしない。SNS にも書かない','Do not answer. Do not say yes or no. Do not post about it.'),
  ('合併の話は、営業秘密に当たりうる情報。守秘の根拠は契約','A merger can be a trade secret. Confidentiality comes from your contracts.')]},
], '個人情報の保護に関する法律 第2条第1項・第3項。不正競争防止法 第2条第6項。架空シナリオ',
 '解答例（講師確認用の案）。41–47分。')
d.debrief(2, [
 {'num':'03','q':'総務部長を名乗る人に ／ To the caller','a':[
  ('名乗っただけで本人として扱わない。その電話では答えない','Do not treat a caller as who they say they are just because they say so. Do not answer on that call.'),
  ('本人確認と折り返しの手順は Site SOP による','Follow the Site SOP to confirm identity and call back.')]},
 {'num':'04','q':'記録と報告 ／ Records and reports','a':[
  ('3件とも、相手の名前・所属・連絡先・用件・日時を記録し、上長に報告する','For all three, record name, organization, contact details, purpose, date and time, and report to your supervisor.')]},
], '個人情報の保護に関する法律 第27条第1項。契約内容とそれに基づく Site SOP。架空シナリオ',
 '解答例（講師確認用の案）。報告の時期（すぐか、勤務の終わりか）は Site SOP による。',
 final=('答えない。担当に回す。記録して、上長に報告する', 'Do not answer. Pass it on. Record it and report to your supervisor.'))
d.section('まとめとソース')
d.summary([
 ('警備員は、業務の中で個人情報や営業秘密に触れる', 'Guards come across personal information and trade secrets at work.'),
 ('警備業法に守秘義務の条文はない。守秘の根拠は契約。自分が署名した書面で4点を確かめる', 'The Act has no confidentiality article. It comes from contracts. Check the four points in what you signed.'),
 ('外から聞かれても答えない。担当に回し、記録して、報告する', 'Do not answer outsiders. Pass it on, record it, and report it.'),
], ('次の時限','NEXT'), '第5時限：受付での出入管理（Access Control）。誰を、何で確かめて通すか',
 'Period 5: Access control at reception — who you let in, and how you check.',
 '47–50分。休憩 14:40–14:50。')
d.sources([
 ('個人情報の保護に関する法律　第2条第1項・第3項、第24条、第27条第1項', 'Act on the Protection of Personal Information'),
 ('不正競争防止法　第2条第6項、第21条', 'Unfair Competition Prevention Act'),
 ('警備業法（守秘義務の条文がないことを全文で確認）', 'Security Business Act (checked: no confidentiality article)'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
print(d.write('/tmp/claude-0/s/482643153806/scratchpad/p4', '/tmp/claude-0/s/482643153806/scratchpad/p1/project/deck.css', '2026-12-12T13:32:22Z'))
