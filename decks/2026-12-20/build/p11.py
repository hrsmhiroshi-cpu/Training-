import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Deck
from common import SOP_JA, DEC, LOGO, out
PAMPH = '警視庁パンフレット「テロを未然に防ぐ小さな勇気」'
UNYO = '警察庁「警備業法等の解釈運用基準について」（2024年6月27日）'

class TestDeck(Deck):
    def question(s, n, per, q, note):
        sid = f'p11-q{n:02d}'
        body = (s.head(f'問題 {n} ／ 10', f'Question {n} of 10') +
                f'\n<p class="qk">{per[0]}から ／ <span lang="en">From {per[1]}</span></p>\n'
                f'<div class="bigq"><p class="ja">{q[0]}</p><p class="en" lang="en">{q[1]}</p></div>\n'
                '<div class="think"><p class="think-k">30秒</p><div class="item"><p class="ja">考えてから、指名された人が口頭で答える。日本語でも英語でもよい</p>'
                '<p class="en" lang="en">Think, then answer aloud when called on. Japanese or English is fine.</p></div></div>')
        s.add(sid, s.sec(sid, body, note=note, rail=s.rail(f'Q{n}')))
    def answer(s, n, q, ans, src, note):
        sid = f'p11-a{n:02d}'
        a = '\n'.join(s.je(j, e) for j, e in ans)
        body = (s.head(f'問題 {n} の答え', f'Answer {n}') +
                f'\n<div class="aq"><p class="ja">{q[0]}</p><p class="en" lang="en">{q[1]}</p></div>\n'
                f'<div class="ans">\n{a}\n</div>\n' + s.src(src))
        s.add(sid, s.sec(sid, body, note=note, rail=s.rail(f'A{n}')))

d = TestDeck(11, '11 第11時限 総合TTXと確認テスト（12/20 現任教育）', '19:00–19:55',
 '第11時限｜業務別教育 ホ その他必要な知識及び技能 / Period 11 | Job-Specific Training: Final TTX and Review',
 '総合TTXと<br>確認テスト', 'Final TTX / Review', LOGO)
d.section('表紙と進め方')
d.cover('第11時限 ｜ 業務別教育 ホ', 'Period 11 | Job-Specific Training, Item Ho', '総合TTXと確認テスト', 'Final TTX and Review Test',
 '第1〜10時限を一つの場面で使い、口頭で確かめる', 'Use Periods 1–10 in One Scenario, Then Check the Key Points Aloud',
 '19:00–19:55（55分）。施行規則第38条第3項の表の業務別教育 ホ。用紙は配らない。確認テストはスライドで1問ずつ出し、口頭で答えてもらう。得点は記録しない。', sm=True)
d.rows('p11-how', 'この時限の進め方', 'How This Period Works', [
 ('0–3分：進め方。3–20分：総合TTX（第1〜10時限を使う）', '0–3 min: how it works. 3–20 min: final TTX using Periods 1–10.'),
 ('20–25分：総括。午前の基本教育と、午後の業務別教育の要点', '20–25 min: review of the morning’s basic training and the afternoon’s job-specific training.'),
 ('25–53分：確認テスト10問。考える時間は30秒。講師が指名し、口頭で答える', '25–53 min: 10 review questions. 30 seconds to think. The instructor calls on you; answer aloud.'),
 ('評価するのは、結論よりも根拠（条文や理由）。日本語でも英語でもよい', 'We look at your reasons (the law or the rule), more than your conclusion. Japanese or English is fine.'),
], '警備業法施行規則 第38条第3項。' + DEC + '（印刷物は配らず、スライドで出題して口頭で答える）',
 '0–3分。全員が少なくとも1回は答えるように指名する。答えられなかった受講者には、答えのスライドを一緒に読んでもらう。得点は記録しない。')
d.section('総合TTX と DEBRIEF')
d.ttx('開いている資料保管室', 'The Open Records Room',
 '19時半、一人で夜間巡回。9階の、カードで入る資料保管室の扉が少し開いている。入館証を付けていない男が、ノートパソコンを抱えて出てきた。声をかけると「委託業者だ。作業は終わった」と言い、非常階段へ急ぐ。同時に無線で防災センターから「9階で自動火災報知設備が発報。確認して」。',
 '7:30 p.m. You are patrolling alone. On the 9th floor, the card-access records room door is slightly open. A man with no visitor pass comes out carrying a laptop. When you speak to him, he says, “I’m a contractor. I’m done,” and hurries to the emergency stairs. At the same time, the control room radios: “Fire alarm on the 9th floor. Check it.”',
 [('立ち去る男に、何ができるか。何をしないか', 'What can you do about the man leaving? What do you not do?'),
  ('発報の確認と男の件、どちらを先にするか', 'The alarm and the man: which comes first?'),
  ('資料保管室の扉と中を、どうするか', 'What do you do about the records room door and what is inside?'),
  ('誰に、何を、どの順で伝え、何を記録するか', 'Who do you tell, what, in what order, and what do you record?')],
 '3–13分（TTX 約10分）。判断がぶつかる要素：火災の可能性（人命）と不審者の追跡、情報資産（資料保管室）の保全と現場保存、一人勤務で二つが同時に起きていること、相手が業者を名乗っていること。最後に各班「どう動きますか？」を1分で発表。使う時限：第3・4・5・6・7・8・9時限。')
d.debrief(1, [
 {'num':'01','q':'立ち去る男 ／ The man leaving','a':[
  ('止める権限はない（法第15条）。盗んだと確かめられない。無理に追いかけない・捕まえようとしない','You have no power to stop him (Art. 15). Theft is not confirmed. Do not chase or try to catch him.'),
  ('特徴を覚える：年齢（見た目）・性別・服装・所持品（ノートパソコン）・髪型・背格好・立ち去った方向','Remember: apparent age, sex, clothes, belongings (laptop), hair, build, direction.')]},
 {'num':'02','q':'どちらが先か ／ Which first?','a':[
  ('判断の順序は人命が先。発報の確認に向かう','Life comes first in the order of judgment. Go to check the alarm.'),
  ('向かいながら、男の特徴と行き先を無線で防災センターに伝え、110番と上長への連絡を頼む','On the way, radio the man’s details and direction, and ask the control room to call 110 and your supervisor.')]},
], '警備業法 第15条。' + PAMPH + ' 14頁。' + DEC + '（判断の順序）。架空シナリオ',
 '解答例（講師確認用の案）。13–17分。誰が110番するか、防災センターが何人体制かは Site SOP による [要確認]。不審者を見つけたらすぐ110番（第7時限）。現行犯人は「現に罪を行い、又は現に罪を行い終つた者」（刑事訴訟法第212条第1項）で、この場面ではそれを確かめられない（第3時限）。準現行犯（同条第2項第4号「誰何されて逃走しようとするとき」）も、罪を行い終つてから間がないと明らかに認められることが要件。この場面への当てはめは断言しない [要確認]。')
d.debrief(2, [
 {'num':'03','q':'資料保管室 ／ The records room','a':[
  ('中に入らない。扉や物に触らない（現場保存、第4時限）。施設への侵入は営業秘密の管理侵害行為に当たりうる（第9時限）','Do not go in or touch the door or items (Period 4). Entering a facility can be a way of taking trade secrets (Period 9).'),
  ('扉を閉めるか、人を立たせるかは上長が判断する','Your supervisor decides whether to close the door or post someone there.')]},
 {'num':'04','q':'伝えることと記録 ／ Reports and records','a':[
  ('防災センターに二つを同時に伝える。次に上長、依頼者の担当者へ','Tell the control room both at once. Then your supervisor and the client’s contact.'),
  ('時刻、男の特徴と言葉（そのまま）、扉の状態、発報の確認結果。見たことと聞いたことを分ける','Times, the man’s details and exact words, the door, the alarm result. Keep what you saw separate from what you heard.')]},
], '不正競争防止法 第21条第1項第1号。警備業法施行規則 第33条第1号ヌ。架空シナリオ',
 '解答例（講師確認用の案）。17–20分。発報の確認と火災時の対応は第8時限（地区隊・本部隊、119番）。扉を閉めることが現場の変更になる点と、開いたままにすると人が入れる点がぶつかる。どちらにするかは Site SOP と上長の判断による [要確認]。',
 final=('人命（発報）が先。男は止めず追わず、特徴を無線で伝えて110番を頼む。保管室は触らず上長へ。見たことと聞いたことを分けて記録', 'Life (the alarm) comes first. Do not stop or chase the man; radio his details and ask for a 110 call. Do not touch the room; tell your supervisor. Record what you saw and heard separately.'))
d.section('総括')
d.rows('p11-review1', '総括：午前の基本教育（第1〜4時限）', 'Review: Morning — Basic Training (Periods 1–4)', [
 ('第1時限：特別な権限はない（法第15条）。判断の順序は人命 → 法令 → 契約内容と Site SOP → 依頼者の要望', 'P1: No special powers (Art. 15). Order: life, law, contract and SOP, then client requests.'),
 ('第2時限：服装と護身用具は、法令・届出・契約の書面で決まる。警備員の違反は会社への処分につながる', 'P2: Uniforms and equipment follow the law, registrations and contracts. A guard’s violation can lead to action against the company.'),
 ('第3時限：現行犯人の逮捕は義務ではない。直ちに警察官へ。拾った物は施設占有者へ', 'P3: Arresting a person caught in the act is not a duty; hand them to the police. Found items go to the facility occupant.'),
 ('第4時限：人命の救護が先。それ以外は触らない・動かさない・入れない。動いた物は記録する', 'P4: Life first. Otherwise do not touch, move or let people in. Record anything moved.'),
], '各時限のまとめ',
 '20–22分。各時限のまとめのスライドから引いた。受講者に、自分の現場でいちばん関係する行を1つ選んでもらう。', nums=False)
d.rows('p11-review2', '総括：午後の業務別教育（第5〜10時限）', 'Review: Afternoon — Job-Specific Training (Periods 5–10)', [
 ('第5時限 出入管理：名乗っただけで本人として扱わない。手荷物の確認も断るときも、特別な権限はない', 'P5 Access: Do not accept people on their word. No special powers for bag checks or refusals.'),
 ('第6時限 巡回：人・物・情報を見る。防火戸と避難経路の状態を記録し報告する', 'P6 Patrol: Look at people, things and information. Record and report fire doors and escape routes.'),
 ('第7時限 不審者・不審物：すぐ110番。追わない。三原則（さわるな、ふむな、けとばすな）', 'P7 Suspicious persons/objects: Call 110. Do not chase. Do not touch, step on or kick.'),
 ('第8時限 機器：知らない設備には触れない。発報は誤報と決めつけない', 'P8 Equipment: Do not touch equipment you do not know. Do not assume an alarm is false.'),
 ('第9・10時限：在席・予定・警備体制は答えない。暴力からは離れ、人・時間・場所を変える', 'P9–10: Do not reveal who is in, plans or security. Step away from violence; change the person, time or place.'),
], '各時限のまとめ',
 '22–25分。第8時限の「誤報と決めつけない」は TTX の解答例から引いた。', nums=False)
d.section('確認テスト')
ITEMS = [
 (('第1時限','Period 1'),
  ('来訪者に「あの人の鞄を調べて」と頼まれた。相手に鞄を開けさせることができるか。根拠の条文は', 'A visitor asks you to check another person’s bag. Can you make that person open it? Which article?'),
  [('できない。警備員に特別な権限はない（警備業法第15条）','No. Guards have no special powers (Art. 15).'),
   ('疑うべき具体的な理由なく携帯品の提出を求めることは、第15条違反の例に挙がっている','Demanding someone’s belongings without a specific reason is listed as a violation of Art. 15.')],
  '警備業法 第15条。' + UNYO + ' 第14 2', '協力をお願いすることはできる。見せるかどうかは相手が決める。'),
 (('第2時限','Period 2'),
  ('依頼者から「警察官に似た帽子をかぶって」と頼まれた。どう考えるか', 'The client asks you to wear a cap that looks like a police cap. How do you think about it?'),
  [('服装は、警察官と明確に識別できるものでなければならない（第16条第1項）','Your uniform must be clearly different from a police uniform (Art. 16(1)).'),
   ('服装は会社が公安委員会に届け出る（同第2項）。自分の判断で変えず、上長に上げる','The company registers uniforms (Art. 16(2)). Do not change it yourself; tell your supervisor.')],
  '警備業法 第16条第1項・第2項', '第2時限の TTX と同じ論点。'),
 (('第3時限','Period 3'),
  ('現行犯人の逮捕。①誰ができるか　②義務か　③逮捕したら何をするか', 'Arrest of a person caught in the act: (1) Who may do it? (2) Is it a duty? (3) What must you do after?'),
  [('①誰でもできる（刑事訴訟法第213条）　②義務ではない','(1) Anyone may (Art. 213). (2) It is not a duty.'),
   ('③直ちに地方検察庁若しくは区検察庁の検察官又は司法警察職員に引き渡す（第214条）','(3) Hand the person over at once to a public prosecutor or a judicial police official (Art. 214).')],
  '刑事訴訟法 第213条・第214条',
  '逮捕したあと、長時間にわたり所持品や身元を調べることは、警備業法第15条違反の例に挙がっている（解釈運用基準 第14 2）。'),
 (('第4時限','Period 4'),
  ('廊下で人が倒れ、近くに割れた物がある。清掃員が片付けを始めた。何をするか', 'Someone has collapsed in a hallway, with broken items nearby. A cleaner starts tidying up. What do you do?'),
  [('人命の救護が先。119番する','Life first. Call 119.'),
   ('片付けを止める。すでに動いた物は、何を・どこから・どこへ・誰が・何時に動かしたかを記録する','Stop the cleanup. Record what was moved, from where, to where, by whom and when.')],
  '警察庁 講習運用通達（2024年6月27日）別添。警備業法施行規則 第33条第1号リ', '第4時限の TTX と同じ論点。'),
 (('第5時限','Period 5'),
  ('私服の人が「警察です。社員Fさんがいるか教えて」と言う。どうするか', 'A person in plain clothes says, “Police. Tell me if employee F is here.” What do you do?'),
  [('名乗りだけで本人として扱わない。所属・氏名を聞き、身分証を確認させてもらう','Do not accept who they say they are. Ask their unit and name, and ask to see ID.'),
   ('Fの在席は答えず、依頼者の担当者と上長に取り次ぐ','Do not say whether F is here. Pass it to the client’s contact and your supervisor.')],
  '個人情報の保護に関する法律 第2条第1項。' + DEC, '警察官の身分の確かめ方と、捜査への協力の窓口は Site SOP と依頼者の決まりによる [要確認]。'),
 (('第6時限','Period 6'),
  ('巡回中、防火戸がドアストッパーで開いたまま固定されていた。誰の義務に関わるか。何をするか', 'On patrol, a fire door is held open with a door stop. Whose legal duty is this? What do you do?'),
  [('防火戸の閉鎖の支障になる物を置かないよう管理するのは、管理権原者の義務（消防法第8条の2の4）','Keeping fire doors clear is the building manager’s duty (Fire Service Act, Art. 8-2-4).'),
   ('理由を伝えて外してもらう。応じなければ力で外させず、上長に連絡し、記録する','Explain and ask to remove it. If refused, do not force it; contact your supervisor and record it.')],
  '消防法 第8条の2の4', '第6時限の TTX と同じ論点。'),
 (('第7時限','Period 7'),
  ('持ち主の分からない、テープで巻かれた紙袋を見つけた。三原則と、110番で伝える事項は', 'You find a taped paper bag with no known owner. What are the three rules, and what do you tell 110?'),
  [('三原則：さわるな、ふむな、けとばすな','Three rules: do not touch, step on or kick it.'),
   ('種類・色・模様・形・大きさ・置いてある場所・見つけた時間','Type, color, pattern, shape, size, where it is, and when you found it.')],
  PAMPH + ' 14頁', '化学剤等の場合は「さわるな、かぐな、うごかすな」（同頁）。'),
 (('第8時限','Period 8'),
  ('火災報知設備が発報し、社員から「どうせ誤報だからベルを止めて」と言われた。どうするか', 'The fire alarm goes off, and an employee says, “It’s a false alarm. Stop the bell.” What do you do?'),
  [('誤報と決めつけない。判断の順序は人命が先','Do not assume it is false. Life comes first.'),
   ('ベルを止めるかは消防計画と Site SOP で決まる人が判断する。発報場所の確認を頼み、上長に連絡する','Who stops the bell is set by the fire plan and SOP. Ask for the area to be checked and contact your supervisor.')],
  DEC + '（判断の順序）。東京消防庁「自衛消防活動要領」', '第8時限の TTX と同じ論点。'),
 (('第9時限','Period 9'),
  ('不正競争防止法で、営業秘密を取得する「管理侵害行為」の例として、条文に何が挙がっているか', 'Under the Unfair Competition Prevention Act, what examples of “breaking controls” to take trade secrets are listed?'),
  [('財物の窃取、施設への侵入、不正アクセス行為など（第21条第1項第1号）','Stealing things, entering the facility, unauthorized computer access, and so on (Art. 21(1)(i)).'),
   ('出入管理と巡回は、営業秘密の管理にもつながる','Access control and patrol also protect trade secrets.')],
  '不正競争防止法 第21条第1項第1号', '罰則は10年以下の拘禁刑若しくは2,000万円以下の罰金、又はその併科。'),
 (('第10時限','Period 10'),
  ('来訪者が受付に居座り、同じ要求を繰り返している。お引き取りを求める前に、何をしておくか', 'A visitor will not leave reception and keeps making the same demand. What must you do before asking them to leave?'),
  [('主張・意見を確認し、十分に説明する。単に時間が経ったことだけで判断しない','Hear their claim and explain fully. Do not decide only because time has passed.'),
   ('人・時間・場所を変える。複数人で対応する。暴力があれば離れて、上長へ。危険が続けば110番','Change the person, time or place. Work in a team. If there is violence, step away; call your supervisor, or 110 if danger continues.')],
  '厚労省委託事業 スーパーマーケット業界資料（令和6年度）14・15頁。警備業法 第15条', '資料の目安は「その時点から30分程度」。オフィスの受付での目安は Site SOP による [要確認]。'),
]
for i, (per, q, ans, src, note) in enumerate(ITEMS, 1):
    t0 = 25 + (i - 1) * 2.8
    d.question(i, per, q, f'{t0:.0f}–{t0+1.4:.0f}分。30秒考えてもらい、指名して答えてもらう。')
    d.answer(i, q, ans, src, f'{t0+1.4:.0f}–{t0+2.8:.0f}分。' + note)
d.section('まとめとソース')
d.summary([
 ('特別な権限はない。判断の順序は人命 → 法令 → 契約内容と Site SOP → 依頼者の要望', 'No special powers. Order of judgment: life, law, contract and Site SOP, then client requests.'),
 ('一人で決めない。上長と依頼者の担当者に上げる。危険が迫れば110番・119番', 'Do not decide alone. Report to your supervisor and the client’s contact. Call 110 or 119 if danger is near.'),
 ('見たことと聞いたことを分けて記録する。自分の現場の Site SOP で、答えられなかった点を確かめる', 'Record what you saw and heard separately. Check anything you could not answer in your own Site SOP.'),
], ('本日の終わり','END OF TODAY'), '本日の現任教育は以上です。お疲れさまでした',
 'This is the end of today’s in-service training. Thank you for your work.',
 '53–55分。教育実施記録への記入（受講者の確認）は会社の手順による [要確認]。')
d.sources([
 ('警備業法　第15条、第16条。' + UNYO + ' 第14 2', 'Security Business Act; Interpretation and Application Standards'),
 ('警備業法施行規則　第33条第1号、第38条第3項', 'Ordinance for Enforcement of the Security Business Act'),
 ('刑事訴訟法　第212条〜第214条。消防法　第8条の2の4。不正競争防止法　第21条', 'Code of Criminal Procedure; Fire Service Act; Unfair Competition Prevention Act'),
 (PAMPH + ' 14頁', 'Tokyo Metropolitan Police Department pamphlet'),
 ('厚生労働省委託事業「スーパーマーケット業界におけるカスタマーハラスメント対策について」（令和6年度）', 'MHLW-commissioned material for supermarkets (FY2024)'),
 (DEC + '：判断の順序。TTX：架空シナリオ（実在の事案ではない）', 'Decision by the Chief Training Instructor; TTX: fictional scenario'),
])
out(d)
