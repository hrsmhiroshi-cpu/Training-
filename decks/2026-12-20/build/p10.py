import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Deck
from common import SOP_JA, DEC, LOGO, out
KH = '厚生労働省委託事業「カスタマーハラスメント対策研修」（令和7年度）'
SM = '厚生労働省委託事業「スーパーマーケット業界におけるカスタマーハラスメント対策について」（令和6年度）'
KS = '厚労省委託事業 カスハラ対策研修（令和7年度）'
SS = '厚労省委託事業 スーパーマーケット業界資料（令和6年度）'
UNYO = '警察庁「警備業法等の解釈運用基準について」（2024年6月27日）第14 2'
d = Deck(10, '10 第10時限 De-escalation（12/20 現任教育）', '18:00–18:55',
 '第10時限｜業務別教育 ホ その他必要な知識及び技能 / Period 10 | Job-Specific Training: De-escalation',
 '落ち着かせる対応', 'De-escalation', LOGO)
d.section('表紙')
d.cover('第10時限 ｜ 業務別教育 ホ', 'Period 10 | Job-Specific Training, Item Ho', '相手を落ち着かせる対応', 'De-escalation',
 '警備業法の範囲で、離れる・通報する判断まで', 'Within the Security Business Act, Including When to Step Back and Call the Police',
 '18:00–18:55（55分）。施行規則第38条第3項の表の業務別教育 ホ。対応例の出典は厚生労働省委託事業の資料（全業種向け研修資料と、スーパーマーケット業界向け資料）。オフィスの受付に当てはめる部分は、契約内容とそれに基づく Site SOP による。', sm=True)
d.section('範囲と限界')
d.rows('p10-scope', 'この時限の範囲', 'What This Period Covers', [
 ('役割分担：教育事項 ホ を第9〜11時限で扱う。この時限は、怒っている相手への対応', 'Division of topics: Item Ho covers Periods 9–11. This period is about responding to angry people.'),
 ('第5時限の「入館を断ったあと」と、第9時限の「外から聞かれたら」の続き', 'It continues Period 5 (after refusing entry) and Period 9 (when outsiders ask).'),
 ('対応例は、厚生労働省委託事業の資料から引く。小売業などの例を含む', 'Responses come from materials commissioned by the Ministry of Health, Labour and Welfare, including retail examples.'),
 ('3つの問い：何を守るか（自分も People）、どの立場か（私人）、手段は最小限か', 'Three questions: what we protect (you are People too), our position (a private person), and whether the means are the minimum.'),
], KS + '。' + SS + '。警備業法施行規則 第38条第3項',
 '0–4分。小売業向けの対応例をオフィスの受付に当てはめるときは、どこまで対応するかを契約内容とそれに基づく Site SOP で確かめる。')
d.rows('p10-def', 'カスタマーハラスメントとは', 'What Customer Harassment Is', [
 ('改正労働施策総合推進法：次の3つをすべて満たすもの', 'Under the revised Act, it meets all three of these:'),
 ('① 顧客、取引先、施設利用者その他の利害関係者が行う', '(1) It is done by customers, business partners, facility users or others involved.'),
 ('② 社会通念上許容される範囲を超えた言動により', '(2) It is words or actions beyond what society accepts.'),
 ('③ 労働者の就業環境が害されること', '(3) It harms the worker’s working environment.'),
 ('「言動の内容」と「手段や態様」の一方だけが範囲を超える場合も、該当し得る', 'It can apply even if only the content, or only the manner, goes too far.'),
], KS + ' 6頁（出典：厚生労働省「ハラスメント対策・女性活躍推進に関する改正ポイントのご案内」）',
 '4–8分。研修資料は、指針（案）について「公布前のため、指針の内容は変更される可能性があります」と注記している。正当な苦情・要望とは区別する（研修資料 28頁の事例のポイント）。この時限では、相手が来訪者・取引先などの場合を扱う。')
d.rows('p10-limit', '警備業法から見た限界', 'Limits Under the Security Business Act', [
 ('警備員に特別な権限はない。他人の権利・自由を侵害しない（第15条）', 'Guards have no special powers. Do not violate others’ rights and freedoms (Article 15).'),
 ('第15条違反の例：違法駐車をした者に、長時間の説教をし、又は始末書の提出を求めること', 'Example of violating Article 15: giving a long lecture to an illegal parker, or demanding a written apology.'),
 ('第15条違反の例：大勢で長時間ば声を浴びせ、唾を吐きかけるなどの嫌がらせ', 'Example: many people shouting abuse for a long time, spitting, and other harassment.'),
], '警備業法 第15条。' + UNYO,
 '8–12分。相手が先に怒鳴っていても、警備員が言い返したり、謝罪文を書かせたりしてよいことにはならない。',
 law=('解釈運用基準 第14 2', '相手の行為が違法でも、その行為が限度を超え過剰防衛等に該当するに至った場合には、他人の権利自由の侵害に当たる',
      'Even if the other person acts unlawfully, going beyond the limit, such as excessive self-defense, violates their rights.'))
d.rows('p10-force', '正当防衛と緊急避難の限度', 'The Limits of Self-Defense and Necessity', [
 ('正当防衛：急迫不正の侵害に対し、自己又は他人の権利を防衛するため、やむを得ずにした行為は罰しない（刑法第36条第1項）', 'Self-defense: an unavoidable act to protect your own or another’s rights against imminent, unlawful harm is not punished (Art. 36(1)).'),
 ('防衛の程度を超えた行為は、刑を減軽・免除することができる（同第2項）。罰しないとは限らない', 'An act beyond what defense needs may have its penalty reduced or waived (Art. 36(2)). It is not always unpunished.'),
 ('緊急避難も、生じた害が避けようとした害の程度を超えない場合に限る（第37条）', 'Necessity applies only if the harm caused is not greater than the harm avoided (Art. 37).'),
 ('警備員も私人として同じ条文による。まず離れて、距離をとる', 'Guards fall under the same articles as any private person. First, step away and keep your distance.'),
], '刑法 第36条・第37条。警備業法 第15条。' + KS + ' 11頁',
 '12–16分。04「まず離れる」は研修資料の暴力型の対応（その場から離れ、警察に相談する）による。個別の事案で正当防衛に当たるかどうかは、ここでは判断しない [要確認]。')
d.section('落ち着かせる対応')
d.rows('p10-calm', '言葉で落ち着いてもらう', 'Helping Someone Calm Down with Words', [
 ('まず相手の主張・意見を確認し、事実を確かめる', 'First, listen to what they say, and check the facts.'),
 ('問いかける：「それは、私に対して言っていますか。」', 'Ask: “Are you saying that to me?”'),
 ('気持ちを伝える：「そのように怒鳴られると怖いです。」', 'Say how you feel: “It scares me when you shout like that.”'),
 ('冷静に話せないと伝える：「怖くて、冷静にお話することができません」', 'Say you cannot talk calmly: “I’m scared, and I can’t talk calmly.”'),
 ('人・時間・場所を変える。複数人で対応し、一人で判断しない', 'Change the person, time or place. Respond with more than one person; do not decide alone.'),
], SS + ' 12・14・15頁。' + KS + ' 10・12頁',
 '16–21分。02・03の言葉は資料の例をそのまま引いた。資料は、自分の気持ちを率直に伝えることで、従業員も一人の人間であることを認識してもらい、冷静になってもらう、としている。怒鳴り返さない（第15条）。')
d.rows('p10-types', '言動の類型と、関わる刑法', 'Types of Behavior and the Penal Code', [
 ('居座り・不退去：不退去罪（第130条後段）。移動の自由を奪えば監禁罪（第220条）', 'Refusing to leave: Art. 130. Taking away someone’s freedom to move: confinement (Art. 220).'),
 ('同じ要求の繰り返し・業務の妨げ：偽計業務妨害罪（第233条）、威力業務妨害罪（第234条）', 'Repeated demands that disrupt work: obstruction of business (Arts. 233, 234).'),
 ('暴言・侮辱：名誉毀損罪（第230条）、侮辱罪（第231条）', 'Abusive language and insults: defamation (Art. 230), insult (Art. 231).'),
 ('暴力：暴行罪（第208条）、傷害罪（第204条）。脅し：脅迫罪（第222条）', 'Violence: assault (Art. 208), injury (Art. 204). Threats: intimidation (Art. 222).'),
 ('土下座・謝罪文などの強要：強要罪（第223条）', 'Forcing someone to kneel or write an apology: coercion (Art. 223).'),
], KS + ' 8〜13頁（該当可能性のある刑法犯）。刑法',
 '21–25分。研修資料は「該当可能性のある刑法犯」として挙げている。罪に当たるかを判断するのは警察で、警備員はその場で決めつけない。暴言型には軽犯罪法も挙がっている。')
d.rows('p10-stay', '居座り・不退去への対応', 'When Someone Will Not Leave', [
 ('主張・意見を確認し、十分に説明する（自社に非があれば謝罪する）', 'Hear their claim, and explain fully. Apologize if the company was at fault.'),
 ('なお同じ要求が続くとき、その時点から30分程度を目安に、お引き取りいただく', 'If the same demands continue, ask them to leave, using about 30 minutes from that point as a guide.'),
 ('単に30分が経ったことだけで判断しない。傾聴と十分な説明が前提', 'Do not decide only because 30 minutes have passed. Listening and explaining come first.'),
 ('時間を伝える。対応できない理由をはっきり伝える。改めて話を聞く場を提案する。上位者に代わる', 'Tell them the time. Say clearly why you cannot help. Offer another time to talk. Hand over to a senior person.'),
], SS + ' 14頁。' + KS + ' 8頁',
 '25–29分。30分は資料の目安で、資料自身が「時間については各社で目安時間を決めておく」としている。オフィスの受付での目安と、誰に代わるかは Site SOP による [要確認]。',
 sop=('どこまで対応し、誰に代わるかは、' + SOP_JA, 'How far to go, and who takes over, follow the contract and the Site SOP based on it.'))
d.rows('p10-repeat', '繰り返す要求と、特別扱いの要求', 'Repeated Demands and Demands for Special Treatment', [
 ('不合理な問合せが2回来たら注意し、3回目には対応できない旨を伝える', 'After two unreasonable inquiries, give a warning. On the third, say you cannot respond.'),
 ('会話の内容を記録し、社内で共有する。窓口を一本化し、管理職が引き継ぐ', 'Record what was said and share it. Use one contact point; a manager takes over.'),
 ('特別な対応はできないことを、丁寧にはっきりと伝える', 'Say politely and clearly that special treatment is not possible.'),
 ('土下座の要求には、どのような状況でも拒絶の姿勢を示す', 'Refuse any demand to kneel, in any situation.'),
], SS + ' 12・13頁。' + KS + ' 9・13頁',
 '29–32分。研修資料は、顧客が障害者である場合等には個別の事案に応じて適切に対応する必要があることも考慮に入れる、としている（9頁）。入館を断った人が繰り返し来るときの扱い（共有の方法、出入禁止の扱い）は Site SOP と依頼者の決まりによる [要確認]。')
d.section('離れる・通報する')
d.rows('p10-leave', '離れる・通報する', 'Stepping Back and Calling the Police', [
 ('暴力を受けたら、その場から離れ、警察に相談する', 'If there is violence, leave the area and contact the police.'),
 ('暴行などに発展したら、周りの人をその人から引き離し、警備員等と複数名で対応する', 'If it turns to assault, move others away from the person, and respond with several people, including guards.'),
 ('対応と警察への通報は、原則として上長に上げる', 'As a rule, pass the matter and the decision to call the police to your supervisor.'),
 ('一人勤務などで上長にすぐ連絡がつかないときは、自分で110番する判断が必要（ケースバイケース）', 'If you are alone and cannot reach your supervisor, you may need to call 110 yourself. It depends on the case.'),
], KS + ' 11頁。' + SS + ' 15頁。指導教育責任者の方針',
 '32–35分。02は小売業向け資料の文言で、警備員は「複数名で対応する」側として挙がっている。04の扱いは指導教育責任者の方針（ケースバイケース）。110番で伝えることは第4時限。',
 sop=('通報の判断と報告の手順は、' + SOP_JA, 'For deciding to call the police and reporting, follow the contract and the Site SOP based on it.'))
d.rows('p10-check', '自分の現場で確かめる', 'Check at Your Own Site', [
 ('人を変える：受付で対応できないとき、誰に代わってもらうか', 'Change the person: who takes over when reception cannot handle it?'),
 ('場所を変える：来訪者と話せる場所はどこか。そこは専有部か', 'Change the place: where can you talk with a visitor? Is it inside the company’s space?'),
 ('上長と依頼者の担当者に、夜間・休日はどうつなぐか', 'How do you reach your supervisor and the client’s contact at night and on holidays?'),
 ('録音・録画をしてよいか。防犯カメラの映像の保存を誰に頼むか', 'May you record audio or video? Who do you ask to keep camera footage?'),
 ('出入禁止の人がいるとき、その情報はどこにあり、誰が決めたか', 'If someone is banned from entry, where is that information, and who decided?'),
], '契約内容とそれに基づく Site SOP。' + KS + ' 16頁（記録、録音、録画）',
 '35–37分。受講者に、自分の現場で答えられない項目を1つ挙げてもらい、勤務先で確かめる宿題にする。04：研修資料は、記録、録音、録画などにより証拠につながるものを残す、としている（16頁）。警備員が録音・録画してよいかは契約内容と Site SOP による [要確認]。')
d.section('TTX と DEBRIEF')
d.ttx('取引先を名乗る人', 'A Person Who Says They Are a Business Partner',
 '18時すぎ、受付は一人。約束のない男Mが、取引先の部長を名乗り「役員のNに会わせろ」と言う。Nの秘書は「今日は会えない」。Mは怒鳴りながらスマートフォンで警備員を撮影し「SNSに上げる。名前は」と言い、警備員の腕をつかんで、すぐ放した。そこへ営業部の社員Pが来て「大事な取引先だから、上の会議室に通して」と言う。',
 'After 6 p.m., you are alone at reception. Man M, with no appointment, says he is a manager at a business partner and demands to see executive N. N’s secretary says N cannot meet today. M shouts, films you with his phone, says “I’ll post this. What’s your name?”, grabs your arm and lets go. Then sales employee P arrives and says, “He’s an important partner. Take him up to a meeting room.”',
 [('腕をつかまれた直後、何をするか', 'What do you do right after he grabs your arm?'),
  ('撮影と「SNSに上げる。名前は」に、どう対応するか', 'How do you respond to the filming and “I’ll post this. What’s your name?”'),
  ('社員Pの「会議室に通して」に、どう応えるか', 'How do you answer P’s request to take him to a meeting room?'),
  ('通報を誰が判断するか。何を記録するか', 'Who decides on calling the police? What do you record?')],
 '37–46分（TTX 約9分）。判断がぶつかる要素：取引先との関係（Reputation）と、腕をつかむ行為・SNS での脅し、社員Pの依頼とNの秘書の回答（入館手続き）、一人勤務であること。最後に各班「どう動きますか？」を1分で発表。')
d.debrief(1, [
 {'num':'01','q':'腕をつかまれた直後 ／ Right after the grab','a':[
  ('距離をとり、自分の安全を確保する。つかみ返さない。押し返さない（法第15条）','Step back and keep yourself safe. Do not grab or push back (Art. 15).'),
  ('腕をつかむ行為は暴行罪（刑法第208条）に当たりうる。すぐ上長に連絡する','Grabbing an arm can be assault (Art. 208). Contact your supervisor at once.')]},
 {'num':'02','q':'撮影と「名前は」 ／ Filming and “Your name?”','a':[
  ('スマートフォンを取り上げない。撮影をやめるよう頼むことはできる','Do not take the phone. You may ask him to stop filming.'),
  ('「怖くて、冷静にお話することができません」と伝える。言い返さない。名乗り方は Site SOP による','Say, “I’m scared, and I can’t talk calmly.” Do not argue. How to give your name follows the Site SOP.')]},
], '警備業法 第15条。刑法 第208条。' + KS + ' 12頁。架空シナリオ',
 '解答例（講師確認用の案）。46–50分。研修資料は威嚇・脅迫型の例に「SNSにあげる、動画をまきちらすぞ」を挙げている（12頁）。名札・氏名を名乗るかどうかの決まりは Site SOP による [要確認]。')
d.debrief(2, [
 {'num':'03','q':'社員Pの依頼 ／ P’s request','a':[
  ('Nの秘書は「会えない」と答えている。受付で決めず、Pに秘書の回答を伝える','N’s secretary said no. Do not decide at reception. Tell P what the secretary said.'),
  ('入れるかは依頼者側が入館手続きに沿って決める。Pが対応を代わるなら「人を変える」になる','The client decides entry by its procedures. If P takes over, that changes the person.')]},
 {'num':'04','q':'通報と記録 ／ Calling the police and records','a':[
  ('通報は原則として上長が判断する。つながらず危険が続くときは、自分で110番する','Your supervisor usually decides. If you cannot reach them and danger continues, call 110 yourself.'),
  ('時刻、Mの言葉（そのまま）、腕をつかんだ時刻、撮影、Pの依頼、秘書の回答を記録する','Record the times, M’s exact words, when he grabbed you, the filming, P’s request and the secretary’s answer.')]},
], '契約内容とそれに基づく Site SOP。' + SS + ' 15頁。架空シナリオ',
 '解答例（講師確認用の案）。50–53分。取引先かどうかは、受付では確かめられない。名乗りだけで手順を外さない（第5時限）。',
 final=('離れて安全を確保し、つかみ返さない。落ち着けない旨を伝える。通すかは依頼者が決める。上長へ、危険が続けば110番', 'Step back and stay safe; do not grab back. Say you cannot talk calmly. The client decides entry. Call your supervisor, or 110 if danger continues.'))
d.section('まとめとソース')
d.summary([
 ('特別な権限はない。言い返さない。長時間の説教、謝罪文の要求をしない', 'You have no special powers. Do not argue back, lecture for a long time, or demand written apologies.'),
 ('主張を確かめ、落ち着けない旨を伝え、人・時間・場所を変える。複数人で対応する', 'Listen and check the facts, say you cannot talk calmly, change the person, time or place, and work in a team.'),
 ('暴力からは離れる。通報は原則上長。上長につながらず危険が続けば110番', 'Step away from violence. Your supervisor usually decides; call 110 if you cannot reach them and danger continues.'),
], ('次の時限','NEXT'), '第11時限：総合TTX、総括、確認テスト',
 'Period 11: Final TTX, Review and Review Test.',
 '53–55分。休憩 18:55–19:00。')
d.sources([
 ('警備業法　第15条。' + UNYO, 'Security Business Act; Interpretation and Application Standards'),
 ('刑法　第36条、第37条、第130条、第204条、第208条、第220条、第222条、第223条、第230条、第231条、第233条、第234条', 'Penal Code'),
 (KH + ' 6、8〜13、16頁', 'MHLW-commissioned training on customer harassment (FY2025)'),
 (SM + ' 12〜15頁', 'MHLW-commissioned material for supermarkets (FY2024)'),
 ('TTX：架空シナリオ（実在の事案ではない）', 'TTX: fictional scenario'),
])
out(d)
