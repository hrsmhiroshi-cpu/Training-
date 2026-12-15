import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Deck
from common import SOP_JA, DEC, DEC14, LOGO, out
DEF = DEC + '（コーポレートセキュリティの定義）'
d = Deck(9, '09 第9時限 コーポレートセキュリティ（12/20 現任教育）', '17:00–17:55',
 '第9時限｜業務別教育 ホ その他必要な知識及び技能 / Period 9 | Job-Specific Training: Corporate Security',
 'コーポレートセキュリティ', 'Corporate Security', LOGO)
d.section('表紙')
d.cover('第9時限 ｜ 業務別教育 ホ', 'Period 9 | Job-Specific Training, Item Ho', 'コーポレートセキュリティ', 'Corporate Security',
 '専有部の警備で守るもの、情報資産、外部からの接触', 'What We Protect, Information Assets, and Contact from Outside',
 '17:00–17:55（55分）。施行規則第38条第3項の表（法第2条第1項第1号の警備業務）の業務別教育 ホ「その他当該警備業務を適正に実施するため必要な知識及び技能に関すること」。', sm=True)
d.section('コーポレートセキュリティとは')
d.rows('p9-def', 'コーポレートセキュリティとは', 'What Corporate Security Is', [
 ('ビルの共用部ではなく、専有部の警備', 'Security of the company’s own space, not the building’s common areas.'),
 ('企業のビジネスを守る。だから情報資産を大事に扱う', 'It protects the company’s business. So we handle information assets with care.'),
 ('People（人）・Asset（資産）・Reputation（信用）を大事にする', 'We care about People, Assets and Reputation.'),
 ('来訪者からは、警備員の対応が企業の対応として見られる', 'Visitors see a guard’s response as the company’s response.'),
 ('役割分担：教育事項 ホ を第9〜11時限で扱う。第10時限 De-escalation、第11時限 総合TTX', 'Division of topics: Item Ho covers Periods 9–11. Period 10 is de-escalation; Period 11 is the final TTX.'),
], DEF + '。警備業法施行規則 第38条第3項',
 '0–4分。01〜04は指導教育責任者の定義（2026年12月12日）。コーポレートセキュリティの要素は各時限に混ぜず、別の時限として扱う（同）。')
d.cards('p9-area', '共用部と専有部', 'Common Areas and the Company’s Own Space', [
 {'num':'01','h':'共用部','hen':'Common Areas','items':[
  ('ロビー、エレベーターホール、共用の廊下など','The lobby, elevator halls, shared corridors, and so on.'),
  ('ビルの利用者が共同で使う場所','Places everyone in the building shares.')]},
 {'num':'02','h':'専有部','hen':'The Company’s Own Space','items':[
  ('テナント企業が使う場所。受付、執務フロア、会議室など','Space a tenant company uses: reception, office floors, meeting rooms.'),
  ('私たちが警備するのはここ。企業が事業をしている場所','This is where we work. The company does its business here.')]},
], DEF,
 '4–8分。現場ごとの境界（どこからが専有部か）は、契約内容とそれに基づく Site SOP で確かめる。共用部で起きたことへの対応（ビル側の警備・管理との分担）も Site SOP で確かめる [要確認]。',
 sop=('専有部の範囲と、ビル側との分担は、' + SOP_JA, 'For where the company’s space begins and how work is shared with the building, follow the contract and the Site SOP.'))
d.rows('p9-par', '守るもの：People / Asset / Reputation', 'What We Protect: People, Assets, Reputation', [
 ('People（人）：社員、来訪者、自分自身', 'People: employees, visitors, and yourself.'),
 ('Asset（資産）：物（設備・備品）と情報資産（書類、画面、会議、来訪者の名前）', 'Assets: things (equipment, supplies) and information (papers, screens, meetings, visitor names).'),
 ('Reputation（信用）：企業の信用。来訪者は、警備員の対応を企業の対応として見る', 'Reputation: the company’s good name. Visitors see a guard’s response as the company’s response.'),
], DEF,
 '8–12分。受講者に、自分の現場でそれぞれ何が当たるかを1つずつ挙げてもらう。3つの問いの①「何を守っているのか」。')
d.section('情報資産と法令')
d.cards('p9-touch', '警備員が業務で触れる情報', 'Information Guards Come Across', [
 {'num':'01','h':'人と予定','hen':'People and Plans','items':[
  ('入館記録・来訪者名簿','Entry records and visitor lists'),
  ('社員の氏名と顔、在席・出退勤','Employees’ names and faces, who is in, when they come and go'),
  ('会議の予定と参加者、役員や VIP の来訪予定','Meeting schedules and attendees; executive and VIP visits')]},
 {'num':'02','h':'警備そのもの','hen':'Security Itself','items':[
  ('鍵と警備体制（人数、巡回の時刻）','Keys and security arrangements (staffing, patrol times)'),
  ('防犯カメラの映像、入退室の記録','Camera footage and door access records')]},
], '例示。どの情報を扱うかは契約内容による',
 '12–15分。受講者に「自分の現場で見聞きする情報」を1つずつ挙げてもらう。')
d.rows('p9-secret', '営業秘密（不正競争防止法）', 'Trade Secrets (Unfair Competition Prevention Act)', [
 ('営業秘密：秘密として管理されている、事業活動に有用な技術上又は営業上の情報で、公然と知られていないもの（第2条第6項）', 'A trade secret is business or technical information that is kept secret, useful for business, and not publicly known (Art. 2(6)).'),
 ('不正の利益を得る目的などで、管理侵害行為により営業秘密を取得すると罪になる（第21条第1項第1号）', 'Taking a trade secret by breaking the owner’s controls, for wrongful gain or to cause harm, is a crime (Art. 21(1)(i)).'),
 ('管理侵害行為の例：財物の窃取、施設への侵入、不正アクセス行為', 'Breaking controls includes: stealing things, entering the facility, and unauthorized computer access.'),
 ('罰則：10年以下の拘禁刑若しくは2,000万円以下の罰金、又はその両方', 'Penalty: up to 10 years in prison, a fine up to 20 million yen, or both.'),
], '不正競争防止法 第2条第6項、第21条第1項第1号',
 '15–20分。「施設への侵入」が営業秘密を取得する手段として条文に挙がっている。出入管理（第5時限）と巡回（第6時限）は、営業秘密の管理にもつながる。')
d.rows('p9-privacy', '個人情報と、従業者の監督', 'Personal Information and Supervision of Staff', [
 ('個人情報：生存する個人の情報で、氏名・生年月日などで特定の個人を識別できるもの（第2条第1項）', 'Personal information: data about a living person that can identify them (Art. 2(1)).'),
 ('あらかじめ本人の同意を得ずに、個人データを第三者に提供しない。例外は法令に基づく場合など（第27条第1項）', 'Do not give personal data to others without consent, except as the law allows (Art. 27(1)).'),
 ('事業者は、個人データを扱わせる従業者を、必要かつ適切に監督する（第24条）', 'Businesses must properly supervise staff who handle personal data (Art. 24).'),
 ('警備業法には守秘義務の条文がない。業務で知った情報を守る根拠は、契約内容', 'The Security Business Act has no confidentiality article. Your duty to protect information comes from contracts.'),
], '個人情報の保護に関する法律 第2条第1項、第24条、第27条第1項。警備業法（全文に「秘密」の語がないことを確認）',
 '20–24分。04：警備業法の条文に「秘密」の語はない（e-Gov 掲載の全文で確認）。自社と警備員の約束の書面名や条項には触れない（' + DEC + '）。警備員が個人データを扱うとき、誰のどの監督の下にあるかは契約内容による [要確認]。')
d.section('外部からの接触')
d.rows('p9-contact', '外から聞かれたら', 'When Outsiders Ask', [
 ('答えない：社員の在席・出退勤・連絡先、来訪予定、警備体制', 'Do not answer about: who is in, when people come and go, contact details, visit plans, security arrangements.'),
 ('相手が顔見知り・元社員・記者・警察を名乗っても同じ。その場で判断しない', 'The same applies to people you know, former employees, reporters and police. Do not decide on the spot.'),
 ('言い方の例「この場ではお答えできません。担当からご連絡します」', 'Example: “I can’t answer that here. The person in charge will contact you.”'),
 ('記録する：相手の名前・所属・連絡先・用件・日時。依頼者の担当窓口と上長に伝える', 'Record their name, organization, contact details, purpose, date and time. Tell the client’s contact and your supervisor.'),
], '個人情報の保護に関する法律 第27条第1項。' + DEF,
 '24–28分。03の言い方は講師の案。取材の窓口（広報など）と、問い合わせの取次ぎ先は Site SOP で確かめる [要確認]。',
 sop=('問い合わせへの対応と取次ぎ先は、' + SOP_JA, 'For handling inquiries and who to pass them to, follow the contract and the Site SOP based on it.'))
d.rows('p9-off', '勤務外・SNS・撮影', 'Off Duty, Social Media and Photos', [
 ('業務で知った情報を、勤務外の会話で話さない', 'Do not talk about what you learned at work when you are off duty.'),
 ('SNS に、現場の写真・社名・来訪者・出来事を投稿しない', 'Do not post site photos, company names, visitors or events on social media.'),
 ('現場で私用の撮影をしない。書類や画面が写り込む', 'Do not take personal photos at the site. Papers and screens can appear in them.'),
 ('自分の現場で確かめる：撮影・私物の端末の持込みのきまり', 'Check at your own site: rules on photos and bringing personal devices.'),
], DEF + '。契約内容',
 '28–30分。01〜03は「情報資産を大事に扱う」「Reputation（信用）を守る」という定義から直接導いた行動。守秘の範囲と期間は、自分が交わした約束で確かめる（書面名・条項には触れない）。')
d.section('TTX と DEBRIEF')
d.ttx('元社員と記者の電話', 'A Former Employee and a Reporter',
 '17時、受付。元社員Kが「人事部のLさんに書類を渡したい。Lさんは今日何時まで？」と聞く。Kとは在職中から顔見知り。同じとき、記者を名乗る人から電話で「今日、御社の役員がX社の社長と面会したと聞いた。事実か」と聞かれる。受付台には役員の来訪予定表がある。',
 '5 p.m., reception. Former employee K asks, “I want to give some papers to L in HR. Until what time is L here today?” You knew K when K worked here. At the same time, a caller who says they are a reporter asks, “We heard your executive met the president of Company X today. Is that true?” The executive visit schedule is on the reception desk.',
 [('Kの「Lさんは今日何時まで？」に、どう答えるか', 'How do you answer K’s question about L?'),
  ('Kの書類を、どうするか', 'What do you do with K’s papers?'),
  ('記者を名乗る電話に、どう答えるか', 'How do you answer the reporter’s call?'),
  ('何を記録し、誰に伝えるか', 'What do you record, and who do you tell?')],
 '30–40分（TTX 約10分）。判断がぶつかる要素：顔見知りへの配慮と社員の在席情報、記者への対応と企業の信用（肯定も否定もしない）、受付台の予定表が見える状態、二つが同時に起きていること。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'Lさんの予定 ／ L’s schedule','a':[
  ('顔見知りでも、在席・退勤の時刻を答えない','Even for someone you know, do not say when L is in or leaves.'),
  ('Lに連絡し、Kが来ていることを伝える。会うか、どこで会うかはLが決める','Contact L and say K is here. L decides whether and where to meet.')]},
 {'num':'02','q':'Kの書類 ／ K’s papers','a':[
  ('預かるかどうかは Site SOP による。Lが直接受け取れるなら、Lに渡してもらう','Whether you may hold them follows the SOP. If L can come, let L receive them.'),
  ('預かるときは、受け取った日時・相手・書類の外見を記録し、中身を見ない','If you hold them, record the time, person and appearance. Do not look inside.')]},
], '個人情報の保護に関する法律 第27条第1項。' + DEF + '。架空シナリオ',
 '解答例（講師確認用の案）。40–45分。')
d.debrief(2, [
 {'num':'03','q':'記者の電話 ／ The reporter','a':[
  ('肯定も否定もしない。「この場ではお答えできません。担当からご連絡します」','Neither confirm nor deny: “I can’t answer that here. The person in charge will contact you.”'),
  ('名前・所属・連絡先・用件を聞き取り、依頼者の担当窓口へ回す','Take their name, organization, contact details and purpose, and pass it to the client’s contact.')]},
 {'num':'04','q':'記録と報告 ／ Records and reports','a':[
  ('予定表を伏せ、来訪者から見えない位置に移す','Turn the visit schedule over and move it out of sight.'),
  ('Kと記者の件を、時刻・相手の言葉（そのまま）・自分の対応に分けて記録し、上長と依頼者の担当者へ','Record both: time, their exact words, your response. Report to your supervisor and the client.')]},
], DEF + '。架空シナリオ',
 '解答例（講師確認用の案）。45–50分。取材窓口は Site SOP で確かめる [要確認]。',
 final=('顔見知りでも予定は答えずLに取り次ぐ。記者には肯定も否定もせず窓口へ。予定表を伏せ、記録して報告', 'Do not give L’s schedule even to someone you know; contact L. Neither confirm nor deny to the reporter. Hide the schedule, record and report.'))
d.section('まとめとソース')
d.summary([
 ('コーポレートセキュリティは専有部の警備。企業のビジネスを守る。People / Asset / Reputation', 'Corporate security protects the company’s own space and business: People, Assets, Reputation.'),
 ('営業秘密は施設への侵入でも取得されうる。出入管理と巡回は情報資産を守ることにつながる', 'Trade secrets can be taken by entering the facility. Access control and patrol protect information.'),
 ('外から聞かれても、在席・予定・警備体制は答えない。記録して担当窓口へ', 'Do not answer questions about who is in, plans or security. Record and pass them on.'),
], ('次の時限','NEXT'), '第10時限：De-escalation。怒っている相手を落ち着かせる対応と、離れる・通報する判断',
 'Period 10: De-escalation — calming an angry person, and when to step back and call the police.',
 '50–55分。休憩 17:55–18:00。')
d.sources([
 ('警備業法施行規則　第38条第3項', 'Ordinance for Enforcement of the Security Business Act'),
 ('不正競争防止法　第2条第6項、第21条第1項第1号', 'Unfair Competition Prevention Act'),
 ('個人情報の保護に関する法律　第2条第1項、第24条、第27条第1項', 'Act on the Protection of Personal Information'),
 ('警備業法（全文。守秘義務の条文がないことを確認）', 'Security Business Act (full text checked)'),
 (DEC + '：コーポレートセキュリティの定義、判断の順序', 'Decision by the Chief Training Instructor (December 12, 2026)'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
out(d)
