import sys; sys.path.insert(0, '/tmp/claude-0/s/482643153806/scratchpad/gen')
from gen import Deck, note_html
d = Deck(6, '06 第6時限 De-escalation（12/13 新任教育）', '15:50–16:40',
 '第6時限｜コーポレートセキュリティ De-escalation / Period 6 | Corporate Security: De-escalation',
 '落ち着かせる対応', 'De-escalation', '/_blob/fbaf04c8e2c8395bd0fe0a4233b052a6')
SOP_JA = '契約内容とそれに基づく Site SOP に従う'
MHLW = '厚生労働省委託事業「カスタマーハラスメント対策研修」（令和7年度）10〜12頁'
SM = '同「スーパーマーケット業界におけるカスタマーハラスメント対策について」（令和6年度）14頁'
d.section('表紙と、この時限で身につくこと')
d.cover('第6時限 ｜ コーポレートセキュリティ', 'Period 6 | Corporate Security', '相手を落ち着かせる対応', 'De-escalation',
 '警備業法の範囲で、離れる・通報する判断まで', 'Within the Security Business Act, Including When to Step Back and Call the Police',
 '15:50–16:40（50分）。対応例の出典は小売業向けの公的資料（厚生労働省委託事業）。オフィスの受付に当てはめる部分は、契約内容とそれに基づく Site SOP による。', sm=True)
d.goals([
 ('警備業法第15条から、してはいけない対応を言える', 'Explain, from Article 15, what you must not do.'),
 ('相手を落ち着かせるための対応を挙げられる', 'List ways to help someone calm down.'),
 ('警察に通報する場面と、通報の判断を誰がするかを言える', 'Explain when to call the police, and who decides.'),
], 'この時限で使う資料 ／ Materials used in this period',
 [('法令', '警備業法 第15条、刑法 第130条・第208条・第222条', 'Security Business Act; Penal Code'),
  ('資料', '厚生労働省委託事業のカスタマーハラスメント対策資料（小売業向け）', 'Ministry of Health, Labour and Welfare materials on customer harassment (for retail)')],
 '0–5分。第5時限で「入館を断ったあと、相手が帰らないとき」を持ち越した。その続き。')
d.section('限界と、落ち着かせる対応')
d.rows('p6-limit', '警備業法から見た限界', 'Limits Under the Security Business Act', [
 ('警備員に特別な権限はない（第15条）', 'Guards have no special powers (Article 15).'),
 ('長時間の説教や、始末書の要求は、第15条違反の具体例に挙がっている', 'Long lectures and demanding written apologies are listed as examples of violating Article 15.'),
 ('相手の行為が違法でも、限度を超えて過剰防衛等に当たれば、他人の権利自由の侵害になる', 'Even if the other person acts unlawfully, going too far, such as excessive self-defense, violates their rights.'),
], '警備業法 第15条。警備業法等の解釈運用基準 第14 2',
 '5–13分。解釈運用基準 第14 2：相手の行為が違法なものである場合には干渉行為があっても正当な活動への干渉にはならないが、限度を超え過剰防衛等に該当するに至った場合には、他人の権利自由の侵害に当たる。',
 law=('解釈運用基準 第14 2', '正当な活動への干渉に当たるのは、相手の合法的な活動に、威圧的言動などを行い、それが周囲の状況から相当性を欠く場合',
      'It is interference when a guard uses forceful words or actions against someone’s lawful activity, and this is not reasonable in the situation.'))
d.rows('p6-calm', '落ち着いてもらうための対応', 'Helping Someone Calm Down', [
 ('まず相手の主張・意見を確認し、事実関係を確かめる', 'First, listen to what they say, and check the facts.'),
 ('冷静に応対できないことを伝える。例「怖くて、冷静にお話することができません」', 'Tell them you cannot talk calmly. Example: “I’m scared, and I can’t talk calmly.”'),
 ('落ち着いてもらうために、人・時間・場所を変える', 'Change the person, the time or the place to help them calm down.'),
 ('複数人で対応する', 'Respond with more than one person.'),
 ('十分に説明しても要求が繰り返されるときは、お引き取りいただくよう伝える', 'If they keep making demands after a full explanation, ask them to leave.'),
], '小売業向けの公的資料（厚生労働省委託事業。令和7年度研修資料 10〜12頁、令和6年度資料 14頁）',
 '13–25分。05について：スーパーマーケット業界向けの資料は、主張・意見を確認して十分に説明し、なお繰り返しの要求が続けば、その時点から30分程度の経過を目安にお引き取りいただく、としている（単に30分が経過したことだけで判断しない）。オフィスの受付での目安は Site SOP による。',
 sop=('オフィスの受付で、どこまで対応するかは、' + SOP_JA, 'How far to go at an office reception depends on the contract and the Site SOP based on it.'))
d.rows('p6-leave', '離れる・通報する', 'Stepping Back and Calling the Police', [
 ('暴力を受けたら、その場を離れ、安全を確保する', 'If you face violence, leave the area and get to safety.'),
 ('要求を受けても退去しない（第130条）、暴行（第208条）、脅迫（第222条）は、刑法の罪になりうる', 'Not leaving when asked (Art. 130), assault (Art. 208) and threats (Art. 222) can be crimes.'),
 ('対応と警察への通報は、原則として上長に上げる', 'As a rule, pass the matter and the decision to call the police to your supervisor.'),
 ('一人勤務・夜勤などで上長にすぐ連絡がつかないときは、自分で110番するなど、その場の判断が必要（ケースバイケース）', 'On solo or night shifts, if you cannot reach your supervisor, you may need to decide yourself, such as calling 110. It depends on the case.'),
], '刑法 第130条・第208条・第222条。厚生労働省委託事業 研修資料（令和7年度）。警備業法 第15条',
 '25–33分。資料は「暴力行為の場合はその場から離れ、警察に相談する」としている。04の一人勤務・夜勤の扱いは、指導教育責任者の方針（ケースバイケース）。',
 sop=('通報の判断と報告の手順は、' + SOP_JA, 'For deciding to call the police and reporting, follow the contract and the Site SOP based on it.'))
d.section('TTX と DEBRIEF')
d.ttx('帰らない人', 'Someone Who Will Not Leave',
 '18時すぎ、受付は一人勤務。約束が確認できず入館を断った人が、「責任者を出せ」と大声で怒鳴り続け、受付台を叩く。帰るよう求めても動かない。ロビーには退館する社員が通っている。上長の携帯電話はつながらない。',
 'After 6 p.m., you are alone at reception. A person you refused because their appointment could not be confirmed keeps shouting, “Get me the person in charge!” and hits the desk. They will not move when you ask them to leave. Employees are walking through the lobby on their way out. Your supervisor’s mobile phone does not answer.',
 [('最初に何をするか', 'What do you do first?'),
  ('どんな言葉をかけるか。何をしないか', 'What do you say? What do you not do?'),
  ('どの時点で警察に通報するか。誰が判断するか', 'When do you call the police? Who decides?'),
  ('何を記録し、誰に報告するか', 'What do you record, and who do you report to?')],
 '33–39分（TTX 約6分）。判断が分かれる要素：一人勤務で上長に連絡がつかない、受付台を叩いている、社員が近くを通っている。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'最初に ／ First','a':[
  ('自分と、通る社員の安全を確かめる。身の危険を感じたら、その場を離れる','Check that you and the employees passing by are safe. If you feel in danger, leave the area.')]},
 {'num':'02','q':'言葉と、しないこと ／ Words, and what not to do','a':[
  ('「怖くて、冷静にお話することができません」と伝える','Say, “I’m scared, and I can’t talk calmly.”'),
  ('怒鳴り返さない。威圧的な言動、長時間の説教をしない（法第15条）','Do not shout back. Do not be forceful or lecture for a long time (Article 15).')]},
], MHLW + '。警備業法 第15条。架空シナリオ',
 '解答例（講師確認用の案）。39–45分。')
d.debrief(2, [
 {'num':'03','q':'通報 ／ Calling the police','a':[
  ('帰るよう求めても退去しないことは、刑法第130条の罪になりうる','Not leaving when asked can be a crime under Article 130.'),
  ('上長に連絡がつかない一人勤務。自分で110番する判断が必要になりうる（ケースバイケース）','You are alone and cannot reach your supervisor. You may need to call 110 yourself. It depends on the case.')]},
 {'num':'04','q':'記録と報告 ／ Records and reports','a':[
  ('時刻、相手の特徴と言動、退去を求めた時刻、通報した時刻を記録し、上長と依頼者の担当者に報告する','Record the times, what the person looked like and did, when you asked them to leave and when you called. Report to your supervisor and the client.')]},
], '刑法 第130条。契約内容とそれに基づく Site SOP。架空シナリオ',
 '解答例（講師確認用の案）。暴力があれば、すぐにその場を離れ、110番する。',
 final=('安全を確保し、落ち着けない旨を伝える。帰らなければ、上長がつかまらないときは自分で110番を判断する。記録して報告する', 'Stay safe and say you cannot talk calmly. If they will not leave and your supervisor cannot be reached, decide yourself whether to call 110. Record and report.'))
d.section('まとめとソース')
d.summary([
 ('特別な権限はない。威圧、長時間の説教、始末書の要求はしない', 'You have no special powers. Do not be forceful, lecture for a long time, or demand written apologies.'),
 ('主張を確かめ、落ち着けない旨を伝え、人・時間・場所を変える。複数人で対応する', 'Listen and check the facts, say you cannot talk calmly, change the person, time or place, and work in a team.'),
 ('暴力からは離れる。通報は原則上長。一人勤務・夜勤はケースバイケース', 'Step away from violence. Your supervisor usually decides on calling the police; on solo or night shifts, it depends.'),
], ('次の時限','NEXT'), '第7時限：放置物・私物・不審物。遺失物の流れと、不審物の初動',
 'Period 7: Left items, personal items and suspicious objects — how to handle found items, and first steps for suspicious objects.',
 '45–50分。休憩 16:40–16:50。')
d.sources([
 ('警備業法　第15条。警察庁「警備業法等の解釈運用基準について」（2024年6月27日）第14 2', 'Security Business Act; Interpretation and Application Standards'),
 ('刑法　第130条、第208条、第222条', 'Penal Code'),
 (MHLW, 'MHLW-commissioned training on customer harassment (FY2025)'),
 (SM.replace('同「', '厚生労働省委託事業「'), 'MHLW-commissioned material for supermarkets (FY2024)'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
print(d.write('/tmp/claude-0/s/482643153806/scratchpad/p6', '/tmp/claude-0/s/482643153806/scratchpad/p1/project/deck.css', '2026-12-12T13:32:24Z'))
