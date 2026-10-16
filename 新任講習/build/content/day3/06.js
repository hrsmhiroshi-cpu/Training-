'use strict';
// Day 3 第6時限｜防火管理と避難誘導
// 内容ソース: VRM_NewHire_Day3_B12_Master_v01_確定版.md、消防法、総務省消防庁、東京消防庁

const path = require('path');
const { META_JA3, META_EN3, slot3 } = require('../common');

const ASSETS = path.resolve(__dirname, '..', '..', '..', 'assets');

const SUBJ = 'その他当該警備業務を適正に実施するため必要な知識及び技能';
const SRC_F = '消防法第8条、同法施行令第3条の2、総務省消防庁、東京消防庁';
const SRC_E = '消防法、東京消防庁「自衛消防活動要領」、全国警備業協会 教育教材';

module.exports = {
  file: 'D3_06_防火管理と避難誘導.pptx',
  footJa: `第6時限｜防火管理と避難誘導`,
  footEn: 'Period 6 | Fire Safety Management and Evacuation Guidance',
  slides: [
    {
      type: 'title',
      kicker: `第6時限　${slot3(6)}`,
      kickerEn: 'Period 6',
      titleJa: '防火管理と避難誘導',
      titleEn: 'Fire Safety Management and Evacuation Guidance',
      metaJa: META_JA3, metaEn: META_EN3,
    },

    {
      type: 'topics', block: 'D3-6',
      titleJa: '防火管理の仕組みと、警備員の立場', titleEn: 'How Fire Safety Management Works, and Where You Stand in It',
      obj: '防火管理者と消防計画の位置づけを述べ、警備員が担う範囲と担わない範囲を区別できる。',
      objEn: 'You can state what the fire prevention manager and the fire prevention plan are, and separate what is yours to do from what is not.',
      sop: '自衛消防組織での担当、消防計画上の役割は現場ごとに定められている。',
      sopEn: 'Your role in the in-house fire brigade and under the fire prevention plan is set per site.',
      sources: SRC_F, cols: 2,
      topics: [
        {
          h: '防火管理者と消防計画', hEn: 'The Fire Prevention Manager and the Plan',
          b: [
            { ja: '消防法第8条により、一定規模以上の建物には防火管理者が選任される', en: 'Under Article 8 of the Fire Service Act, buildings above a set size appoint a fire prevention manager' },
            { ja: 'その者が消防計画を作成する。通報・初期消火・避難誘導の手順が書かれている', en: 'That person writes the fire prevention plan: notification, first-response firefighting, evacuation' },
            { ja: '自衛消防組織の編成と、消防用設備の管理も計画に含まれる', en: 'It also covers the in-house fire brigade and the upkeep of firefighting equipment' },
          ],
        },
        {
          h: '警備員は防火管理者ではない', hEn: 'You Are Not the Fire Prevention Manager',
          b: [
            { ja: '計画の作成・届出・変更は防火管理者の業務である', en: 'Writing, filing and amending the plan are the manager’s duties' },
            { ja: '警備員は、計画とSite SOPが定めた範囲の業務を実施する', en: 'You carry out the duties the plan and the Site SOP assign to you' },
            { ja: '通報、初期消火、避難誘導、消防隊への情報提供が、その中身である', en: 'That means notification, first-response firefighting, evacuation guidance, and briefing the fire crew' },
          ],
        },
        {
          h: '配属初日に確認すること', hEn: 'What to Confirm on Your First Day',
          b: [
            { ja: '消火器と屋内消火栓の位置。何階のどこにいくつあるか', en: 'Where the extinguishers and hydrants are — which floor, where, how many' },
            { ja: '非常口、避難経路、誘導灯、階段の位置', en: 'Emergency exits, escape routes, exit signs, stairwells' },
            { ja: '自動火災報知設備の受信機がどこにあるか', en: 'Where the fire alarm control panel is' },
          ],
        },
        {
          h: '覚えるより先に、歩く', hEn: 'Walk It Before You Memorise It',
          b: [
            { ja: '図面で覚えた経路と、実際に歩ける経路は違うことがある', en: 'The route on the plan and the route you can actually walk are not always the same' },
            { ja: '煙が出れば視界は失われる。明るいうちに body で覚える', en: 'Smoke takes your sight. Learn the way with your feet while you can still see' },
            { ja: '図面と現物が違えば、現物を報告する', en: 'Where the plan and the building differ, report what is actually there' },
          ],
        },
      ],
    },

    {
      type: 'topics', block: 'D3-6',
      titleJa: '消火器', titleEn: 'Fire Extinguishers',
      obj: '火災の3区分を述べ、消火器の適応火災を表示から判断できる。',
      objEn: 'You can state the three classes of fire and read from the label what an extinguisher works on.',
      sop: '配属先にどの種類の消火器が置かれているかはSite SOPに記載されている。',
      sopEn: 'Which types are installed at your site is documented in the Site SOP.',
      sources: SRC_F, cols: 2,
      topics: [
        {
          h: '火災の3区分', hEn: 'The Three Classes of Fire',
          b: [
            { ja: 'A火災 ― 紙、木材、布などの普通火災', en: 'Class A — ordinary fires: paper, wood, cloth' },
            { ja: 'B火災 ― 油、ガソリンなどの油火災', en: 'Class B — oil fires: oil, petrol' },
            { ja: 'C火災 ― 電気設備の火災', en: 'Class C — electrical fires' },
          ],
        },
        {
          h: '粉末（ABC）消火器', hEn: 'ABC Dry Powder',
          b: [
            { ja: 'リン酸アンモニウム等の粉末。もっとも広く置かれている', en: 'Ammonium phosphate powder. The most commonly installed type' },
            { ja: 'A・B・Cのすべてに使える', en: 'Works on all three classes' },
            { ja: '粉が広く飛ぶ。精密機器のある部屋では後始末が大きい', en: 'The powder spreads widely. In a room of precision equipment, the clean-up is large' },
          ],
        },
        {
          h: '強化液・二酸化炭素', hEn: 'Loaded Stream and Carbon Dioxide',
          b: [
            { ja: '強化液 ― 炭酸カリウム水溶液。A火災、霧状ならB・Cにも', en: 'Loaded stream — potassium carbonate solution. Class A, and B and C with a mist nozzle' },
            { ja: '二酸化炭素 ― B・C火災。消火後に汚損が残らない', en: 'Carbon dioxide — Classes B and C. Leaves no residue' },
            { ja: '二酸化炭素は狭い部屋では酸欠の危険がある', en: 'In a confined room, CO₂ carries a risk of oxygen depletion' },
          ],
        },
        {
          h: '使い方', hEn: 'How to Use One',
          b: [
            { ja: '① 安全ピンを抜く　② ホースを火元に向ける　③ レバーを握る', en: '1. Pull the pin  2. Aim the hose at the base of the fire  3. Squeeze the lever' },
            { ja: '放射時間は約15秒しかない。炎ではなく火元を狙う', en: 'You have about 15 seconds. Aim at the base, not at the flames' },
            { ja: '背中側に退路を確保してから使う', en: 'Keep an escape route behind you before you start' },
          ],
        },
      ],
    },

    {
      type: 'topics', block: 'D3-6',
      titleJa: '屋内消火栓と、初期消火の限界', titleEn: 'Indoor Hydrants, and the Limit of First Response',
      obj: '屋内消火栓の種類と必要人数を述べ、初期消火をやめる判断基準を言える。',
      objEn: 'You can state the hydrant types and how many people each needs, and when to stop firefighting.',
      sop: '配属先の消火栓の種類と操作手順はSite SOPに記載され、扉の内側にも表示されている。',
      sopEn: 'The hydrant type and its operating steps are in the Site SOP, and posted inside the cabinet door.',
      sources: SRC_F, cols: 2,
      topics: [
        {
          h: '1号消火栓', hEn: 'Type 1',
          b: [
            { ja: '2人以上で操作する。1人では扱わない', en: 'Two or more people. Never operate it alone' },
            { ja: '放水量が大きい（毎分130L以上）。反動が強い', en: 'High discharge — 130 L/min or more. The reaction force is strong' },
            { ja: '平たい折りたたみ式ホース。すべて引き出してから放水する', en: 'Flat folded hose. It must be fully extended before you discharge' },
          ],
        },
        {
          h: '易操作性1号・2号', hEn: 'Easy-Operation Type 1, and Type 2',
          b: [
            { ja: '易操作性1号 ― 1号と同等の放水能力を、1人で扱える構造', en: 'Easy-operation Type 1 — the capacity of a Type 1, built for one person' },
            { ja: '2号 ― 放水量は少なめ（毎分60L以上）。1人で操作できる', en: 'Type 2 — lower discharge (60 L/min or more). One-person operation' },
            { ja: 'どちらも保形ホース。引き出しながら放水できる', en: 'Both use a shape-retaining hose: you can discharge while extending it' },
          ],
        },
        {
          h: '初期消火をやめる基準', hEn: 'When to Stop',
          b: [
            { ja: '炎が天井に達したら、初期消火の段階を超えている', en: 'Once flames reach the ceiling, it is past first response' },
            { ja: 'そこでやめて、避難と通報に切り替える', en: 'Stop there. Switch to evacuation and calling' },
            { ja: '判断に迷ったら、消すことより逃がすことを選ぶ', en: 'If you are unsure, choose getting people out over putting it out' },
          ],
        },
        {
          h: '煙の扱い', hEn: 'Smoke',
          b: [
            { ja: '火よりも煙で亡くなる。煙は上方に広がり、階段を上る', en: 'Smoke kills more often than flame. It rises, and it climbs stairwells' },
            { ja: '煙の中を進まない。引き返す', en: 'Do not advance into smoke. Turn back' },
            { ja: '扉を閉めることは、煙の拡散を遅らせる行為である', en: 'Closing a door slows the spread of smoke' },
          ],
        },
      ],
    },

    {
      type: 'topics', block: 'D3-6',
      titleJa: '火災を発見したとき', titleEn: 'When You Find a Fire',
      obj: '発見時の3つの行動を順に述べ、119番と上長報告で伝える事項を挙げられる。',
      objEn: 'You can give the three actions in order, and name what goes into the 119 call and the report.',
      sop: '通報の判断基準、報告先、自衛消防組織での担当はSite SOPに定められている。',
      sopEn: 'Who decides on the call, whom you report to, and your brigade role are set in the Site SOP.',
      sources: SRC_F, cols: 2,
      topics: [
        {
          h: '3つの行動', hEn: 'Three Actions',
          b: [
            { ja: '① 通報　② 初期消火　③ 避難誘導', en: '1. Notify  2. First response  3. Evacuate' },
            { ja: '順序と範囲はSite SOPに従う。1人のときは通報が先である', en: 'Order and scope follow the Site SOP. Alone, you call first' },
            { ja: '大声で「火事だ」と周囲に知らせることも通報の一部である', en: 'Shouting "Fire" to the people around you is part of notifying' },
          ],
        },
        {
          h: '119番で伝えること', hEn: 'What You Say on 119',
          b: [
            { ja: '最初に「火事です」。救急と区別するために必要', en: 'Start with "Kaji desu" — it is a fire. It separates you from an ambulance call' },
            { ja: '住所、建物名、何階のどこか', en: 'Address, building name, which floor and where' },
            { ja: '何が燃えているか、煙の有無、逃げ遅れの有無', en: 'What is burning, whether there is smoke, whether anyone is trapped' },
          ],
        },
        {
          h: '上長への報告', hEn: 'Reporting to Your Supervisor',
          b: [
            { ja: 'いつ、どこで、何が燃えているか', en: 'When, where, and what is burning' },
            { ja: '煙の状況と、初期消火を実施したかどうか', en: 'The smoke conditions, and whether you attempted first response' },
            { ja: '避難が必要かどうか', en: 'Whether evacuation is needed' },
          ],
        },
        {
          h: '消防隊が着いたら', hEn: 'When the Fire Crew Arrives',
          b: [
            { ja: '火災の発生場所と、現在の状況を伝える', en: 'Tell them where the fire is and what it is doing now' },
            { ja: '館内に残っている人の有無と人数', en: 'Whether anyone is still inside, and how many' },
            { ja: '初期消火で何をしたか、建物の構造はどうなっているか', en: 'What you did, and how the building is laid out' },
          ],
        },
      ],
    },

    {
      type: 'topics', block: 'D3-6',
      titleJa: '避難誘導', titleEn: 'Evacuation Guidance',
      obj: '避難誘導の基本動作を述べ、エレベーターを使わせない理由を説明できる。',
      objEn: 'You can describe how you guide an evacuation, and say why lifts are not used.',
      sop: '避難経路、避難口、集合場所、担当区域は消防計画とSite SOPに定められている。',
      sopEn: 'Routes, exits, assembly points and your assigned area are set in the fire prevention plan and the Site SOP.',
      sources: SRC_E, cols: 2,
      topics: [
        {
          h: '声のかけ方', hEn: 'How You Speak',
          b: [
            { ja: '落ち着いた声で、避難の方向を指し示す', en: 'A calm voice, and a hand pointing the way out' },
            { ja: '「走らないでください」。転倒が出ると流れが止まる', en: '"Do not run." One fall stops the whole flow' },
            { ja: '叫ばない。叫ぶと、人は指示ではなく恐怖を受け取る', en: 'Do not shout. Shouting transmits fear, not instructions' },
          ],
        },
        {
          h: 'エレベーターを使わせない', hEn: 'No Lifts',
          b: [
            { ja: '火災時はエレベーターを使わない。階段を使う', en: 'Lifts are not used in a fire. Stairs only' },
            { ja: '停電で停止し、閉じ込めが起きる', en: 'A power failure stops them, and people are trapped inside' },
            { ja: '昇降路が煙の通り道になる', en: 'The shaft becomes a path for smoke' },
          ],
        },
        {
          h: '煙の中での姿勢', hEn: 'Moving Through Smoke',
          b: [
            { ja: '低い姿勢をとる。煙は上から溜まる', en: 'Stay low. Smoke fills from the top down' },
            { ja: 'ハンカチなどで口と鼻を覆う', en: 'Cover your mouth and nose with a handkerchief' },
            { ja: '火災階より上の階の誘導順位はSite SOPに従う', en: 'The priority for floors above the fire follows the Site SOP' },
          ],
        },
        {
          h: '避難が終わったら', hEn: 'After the Evacuation',
          b: [
            { ja: '逃げ遅れた人がいないかを確認する', en: 'Check that no one has been left behind' },
            { ja: '避難人数、逃げ遅れの有無、負傷者の有無を報告する', en: 'Report the headcount, anyone left behind, and any injuries' },
            { ja: '安全が確認されるまで、建物に戻らせない', en: 'No one re-enters until the building is declared safe' },
          ],
        },
      ],
    },

    {
      type: 'topics', block: 'D3-6',
      titleJa: '言葉が通じない人、動けない人の誘導', titleEn: 'Guiding People Who Do Not Speak the Language, or Cannot Move',
      obj: '日本語が通じない相手と、移動に配慮が要る相手への誘導方法を述べられる。',
      objEn: 'You can describe how to guide someone who does not understand Japanese, and someone who cannot move unaided.',
      sop: '要配慮者の所在把握、担当、一時避難場所での引き渡し手順はSite SOPに定められている。',
      sopEn: 'How you locate people needing assistance, who is assigned, and the handover at the assembly point are set in the Site SOP.',
      sources: SRC_E, cols: 2,
      topics: [
        {
          h: '短く、同じ言葉で', hEn: 'Short Words, the Same Words',
          b: [
            { ja: '長い説明は通じない。3語だけ使う', en: 'Long sentences do not land. Use three words' },
            { ja: '「Fire.」「This way.」「Use the stairs.」', en: '"Fire." "This way." "Use the stairs."' },
            { ja: '毎回同じ言い方を使う。言い換えると混乱する', en: 'Say it the same way every time. Rephrasing creates confusion' },
          ],
        },
        {
          h: '言葉より手と体', hEn: 'Hands and Body Beat Words',
          b: [
            { ja: '指で方向を示し、自分が数歩その方向へ動く', en: 'Point, then take a few steps that way yourself' },
            { ja: '相手の目を見て、うなずくまで待つ', en: 'Meet their eyes and wait for a nod' },
            { ja: '腕をつかんで引かない。押さない', en: 'Do not grab an arm and pull. Do not push' },
          ],
        },
        {
          h: '移動に配慮が要る人', hEn: 'People Who Need Help Moving',
          b: [
            { ja: '車いす、松葉杖、高齢者、妊娠中の人、乳幼児連れ', en: 'Wheelchairs, crutches, older people, pregnant people, those with small children' },
            { ja: '階段は1人では運べない。応援を呼ぶ', en: 'You cannot carry someone down stairs alone. Call for help' },
            { ja: '一時待避場所がある建物では、その場所と人数を必ず報告する', en: 'Where there is a refuge area, report its location and the number of people there' },
          ],
        },
        {
          h: '引き渡しまでが誘導', hEn: 'Guidance Ends at the Handover',
          b: [
            { ja: '集合場所まで連れて行き、担当者に引き渡す', en: 'Take them to the assembly point and hand them to the person in charge' },
            { ja: '引き渡した相手の氏名または所属を記録する', en: 'Record who you handed them to — name or department' },
            { ja: '「連れてきた」で終わらせない。渡したことまでを残す', en: 'Do not stop at "I brought them." Record that you handed them over' },
          ],
        },
      ],
    },

    {
      type: 'links',
      block: 'D3-6',
      titleJa: '本コマの参照先', titleEn: 'Reference Sites for This Session',
      lead: '写真と動画はスライドに載せていません。下のQRから、それぞれのページで確認してください。',
      leadEn: 'Photographs and videos are not on the slides. Use the QR codes to view them on each site.',
      items: [
        {
          ja: '消火器の使い方（東京消防庁）', en: 'Using a Fire Extinguisher (Tokyo Fire Dept.)',
          url: 'https://www.tfd.metro.tokyo.lg.jp/learning/contents/gensai/contents02_1.html',
          qr: path.join(ASSETS, 'qr_tfd_shokaki.png'),
        },
        {
          ja: '避難誘導（東京消防庁 自衛消防活動）', en: 'Evacuation Guidance (Tokyo Fire Dept.)',
          url: 'https://www.tfd.metro.tokyo.lg.jp/learning/contents/jiei/chapter/step-31.html',
          qr: path.join(ASSETS, 'qr_tfd_hinan.png'),
        },
      ],
      note: '本スライドは上記および消防法の要約です。実際の設備と手順は現場ごとに異なるため、配属先で必ず実機と消防計画を確認してください。',
      noteEn: 'These slides summarise the above and the Fire Service Act. Equipment and procedures differ by site — always check the real thing and the fire prevention plan where you are posted.',
      sources: SRC_F,
    },

    {
      type: 'grid',
      titleJa: 'ミニTTX ― ○か×か、根拠を一言で', titleEn: 'Mini TTX — Yes or No, with one line of reasoning',
      lead: '手元に○×と根拠を書いてください。指名します。',
      leadEn: 'Write your answer and your reason. I will call on you.',
      cols: 2,
      items: [
        { ja: '炎が天井に届いたが、消火器がまだ残っていたので消火を続けた。', en: 'Flames reach the ceiling, but you still have extinguisher left, so you keep going.' },
        { ja: '1号消火栓を、近くに誰もいなかったので1人で使った。', en: 'No one else is nearby, so you use a Type 1 hydrant alone.' },
        { ja: '高齢の来訪者がいたので、エレベーターで避難させた。', en: 'An elderly visitor is present, so you evacuate them by lift.' },
        { ja: '煙が充満した廊下を、低い姿勢で通り抜けて先へ進んだ。', en: 'A corridor is full of smoke, so you crouch and push through.' },
        { ja: '英語が通じない相手に、同じ言葉を繰り返して方向を指した。', en: 'With someone who does not follow English, you repeat the same words and point.' },
        { ja: '避難が終わったので、忘れ物を取りに戻る社員を通した。', en: 'Evacuation is done, so you let an employee go back in for their belongings.' },
        { ja: '通報より先に、まず上長に電話して指示を待った。', en: 'Before calling 119, you phone your supervisor and wait for instructions.' },
        { ja: '車いすの利用者を一時待避場所へ誘導し、人数と場所を報告した。', en: 'You guide a wheelchair user to the refuge area and report the location and count.' },
      ],
    },

    {
      type: 'rows',
      titleJa: 'ミニTTX ― 解答と根拠の示し方', titleEn: 'Mini TTX — Answers and Reasoning',
      lead: '解答　1 ×　2 ×　3 ×　4 ×　5 ○　6 ×　7 ×　8 ○',
      leadEn: 'Answers:  1 No · 2 No · 3 No · 4 No · 5 Yes · 6 No · 7 No · 8 Yes',
      rows: [
        { ja: '設問1 ― 天井に達したら初期消火の段階を超えています。避難と通報に切り替えます。', en: 'Item 1: once flames reach the ceiling it is past first response. Switch to evacuation and calling.' },
        { ja: '設問2 ― 1号は2人以上です。反動が強く、1人では制御できません。', en: 'Item 2: Type 1 needs two or more. The reaction force is too strong for one person.' },
        { ja: '設問3 ― 火災時にエレベーターは使いません。階段と応援で対応します。', en: 'Item 3: no lifts in a fire. Use the stairs, and call for help.' },
        { ja: '設問4 ― 煙の中は進みません。引き返します。火より煙で人は亡くなります。', en: 'Item 4: do not advance into smoke. Turn back. Smoke kills more often than flame.' },
        { ja: '設問6 ― 安全が確認されるまで戻らせません。「少しだけ」を認めない。', en: 'Item 6: no one goes back until it is declared safe. "Just a second" is still no.' },
        { ja: '設問7 ― 1人のときは通報が先です。指示を待つ時間が延焼の時間になります。', en: 'Item 7: alone, you call first. Time spent waiting is time the fire grows.' },
      ],
    },

    {
      type: 'caseSlide', block: 'CASE D3-6',
      titleJa: 'TTX 6-A　9階の給湯室で発報', titleEn: 'TTX 6-A — Activation in the Ninth-Floor Pantry',
      scenarioJa: '平日15時。受信機が9階の給湯室の感知器を表示した。現場に着くと、電子レンジから煙が出ており、炎は見えない。周囲に社員が5名、うち1名は日本語が分からない様子である。上長は外出中で、連絡は取れていない。',
      scenarioEn: 'Weekday, 15:00. The panel shows a detector in the ninth-floor pantry. You arrive to find smoke coming from a microwave, no visible flame. Five employees are nearby; one appears not to understand Japanese. Your supervisor is out and you have not reached them.',
      questionJa: 'あなたなら次の5分、何をどう動きますか。',
      questionEn: 'What do you do in the next five minutes?',
      points: [
        { ja: '通報するか、しないか。誰が決めるか。', en: 'Do you call 119 or not, and who decides?' },
        { ja: '初期消火を試みるか。何を使うか。', en: 'Do you attempt first response, and with what?' },
        { ja: '5名をどう動かすか。', en: 'What do you do with the five people?' },
        { ja: '日本語が分からない1名にどう伝えるか。', en: 'How do you reach the one who does not understand Japanese?' },
      ],
      inject: '煙が廊下に流れ出し、9階フロア全体の感知器が次々に作動し始めた。',
      injectEn: 'The smoke spreads into the corridor and detectors across the ninth floor begin activating one after another.',
      inject2: '社員の1人が「消したから大丈夫、ベルを止めて」と言ってきた。',
      inject2En: 'One of the employees says: "It is out, we are fine — turn the bell off."',
      sop: '通報の判断者、自衛消防組織での担当、放送の権限はSite SOPに定義されている。',
      sopEn: 'Who decides on the call, your brigade role, and who may use the PA are defined in the Site SOP.',
      sources: SRC_F + '、架空シナリオ',
    },

    {
      type: 'close',
      titleJa: '第6時限 まとめ', titleEn: 'Period 6 — Summary',
      rows: [
        { ja: '警備員は防火管理者ではない。計画とSOPが定めた範囲を実施する。', en: 'You are not the fire prevention manager. You do what the plan and the SOP assign you.' },
        { ja: '初期消火は炎が天井に達するまで。以降は避難と通報。', en: 'First response stops when flames reach the ceiling. Then evacuate and call.' },
        { ja: '火災時にエレベーターは使わない。煙の中は進まない。', en: 'No lifts in a fire. Do not advance into smoke.' },
        { ja: '言葉が通じないときは、3語を同じ言い方で繰り返し、手で示す。', en: 'Without a shared language, repeat three words the same way, and point.' },
      ],
      next: '第7時限 ― 地震対応と報告・引継ぎ。揺れている間と、収まった後。',
      nextEn: 'Period 7 — earthquake response, reporting and handover: during the shaking, and after it stops.',
    },
  ],
};
