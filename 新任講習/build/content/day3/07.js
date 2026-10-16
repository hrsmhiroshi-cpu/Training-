'use strict';
// Day 3 第7時限｜地震対応と報告・引継ぎ
// 内容ソース: VRM_NewHire_Day3_B13・B16_Master_v01_確定版.md、気象庁、総務省消防庁、
//             内閣府防災、日本エレベーター協会、東京都帰宅困難者対策条例

const path = require('path');
const { META_JA3, META_EN3, slot3 } = require('../common');

const ASSETS = path.resolve(__dirname, '..', '..', '..', 'assets');

const SRC_EQ = '気象庁、総務省消防庁、内閣府防災';
const SRC_EV = '一般社団法人日本エレベーター協会、気象庁';
const SRC_KT = '東京都帰宅困難者対策条例、東京都防災ホームページ、内閣府防災';
const SRC_RP = '警備業法、警察庁「警備員教育」、全国警備業協会 教育教材';

module.exports = {
  file: 'D3_07_地震対応と報告引継ぎ.pptx',
  footJa: '第7時限｜地震対応と報告・引継ぎ',
  footEn: 'Period 7 | Earthquake Response, Reporting and Handover',
  slides: [
    {
      type: 'title',
      kicker: `第7時限　${slot3(7)}`,
      kickerEn: 'Period 7',
      titleJa: '地震対応と報告・引継ぎ',
      titleEn: 'Earthquake Response, Reporting and Handover',
      metaJa: META_JA3, metaEn: META_EN3,
    },

    {
      type: 'topics', block: 'D3-7',
      titleJa: '揺れている間 ― 身の安全', titleEn: 'While It Is Shaking — Protecting Yourself',
      obj: '緊急地震速報を受けたとき、または揺れを感じたときの3つの行動を述べられる。',
      objEn: 'You can state the three actions to take on an Earthquake Early Warning, or when you feel shaking.',
      sop: '緊急地震速報受信時の館内放送の実施方法はSite SOPに定められている。',
      sopEn: 'How an Earthquake Early Warning is announced in the building is set in the Site SOP.',
      sources: SRC_EQ, cols: 2,
      topics: [
        {
          h: '3つの行動', hEn: 'Three Actions',
          b: [
            { ja: '① 姿勢を低くする　② 頭を守る　③ 揺れが収まるまで動かない', en: '1. Drop  2. Cover your head  3. Hold on until the shaking stops' },
            { ja: '丈夫な机やテーブルがあれば、その下に入り脚をつかむ', en: 'If there is a sturdy desk or table, get under it and hold a leg' },
            { ja: '机がなければ、頭を両手で覆い、落下物から身を守る', en: 'With no desk, cover your head with both hands against falling objects' },
          ],
        },
        {
          h: '施設内での注意', hEn: 'Inside the Building',
          b: [
            { ja: '窓ガラス、照明器具、棚、自動販売機から離れる', en: 'Move away from windows, light fittings, shelving and vending machines' },
            { ja: '揺れている間は、慌てて外に飛び出さない', en: 'Do not rush outside while it is still shaking' },
            { ja: '外壁や看板、割れたガラスが落ちてくる', en: 'Walls, signage and broken glass come down outside' },
          ],
        },
        {
          h: '屋外にいた場合', hEn: 'If You Are Outdoors',
          b: [
            { ja: '建物から離れる。壁、看板、ガラスの落下に注意する', en: 'Move away from buildings. Watch for falling walls, signs and glass' },
            { ja: 'ブロック塀、自動販売機など倒壊の危険があるものから離れる', en: 'Keep clear of block walls and vending machines — they topple' },
            { ja: '頭を守ったまま、開けた場所へ移動する', en: 'Keep your head covered and move to open ground' },
          ],
        },
        {
          h: '速報は「揺れる前」に来る', hEn: 'The Warning Comes Before the Shaking',
          b: [
            { ja: '緊急地震速報は、強い揺れが来る前に出される', en: 'An Earthquake Early Warning is issued before the strong shaking arrives' },
            { ja: '猶予は数秒から数十秒しかない。考えずに姿勢を低くする', en: 'You have seconds to tens of seconds. Do not think — get low' },
            { ja: '速報が出ない地震もある。揺れを感じたら同じ行動をとる', en: 'Some quakes come with no warning. Feel the shaking, take the same action' },
          ],
        },
      ],
    },

    {
      type: 'topics', block: 'D3-7',
      titleJa: 'エレベーター', titleEn: 'Lifts',
      obj: '地震時管制運転装置の働きを述べ、閉じ込めが起きたときの対応を説明できる。',
      objEn: 'You can explain what the seismic control device does, and what to do about an entrapment.',
      sop: '配属先のエレベーターの地震時仕様、閉じ込め時の連絡先と対応手順はSite SOPに記載されている。',
      sopEn: 'The lift’s earthquake specification, the entrapment contacts and the response steps are in the Site SOP.',
      sources: SRC_EV, cols: 2,
      topics: [
        {
          h: '地震時管制運転装置', hEn: 'The Seismic Control Device',
          b: [
            { ja: '揺れを感知すると、自動的に最寄り階に停止し、ドアが開く', en: 'On detecting shaking, it stops at the nearest floor and opens the doors' },
            { ja: 'すべてのエレベーターに付いているとは限らない', en: 'Not every lift has one' },
            { ja: '配属先の仕様は、初日にSite SOPで確認する', en: 'Check your site’s specification in the Site SOP on day one' },
          ],
        },
        {
          h: '乗っているときに揺れたら', hEn: 'If You Are Riding When It Shakes',
          b: [
            { ja: '自動停止しない場合に備え、すべての階のボタンを押す', en: 'In case it does not stop automatically, press the buttons for every floor' },
            { ja: '最初に停止した階で降りる', en: 'Get out at the first floor where it stops' },
            { ja: '閉じ込められたら、非常呼出しボタンかインターホンで外部に連絡する', en: 'If trapped, use the emergency call button or intercom to reach the outside' },
          ],
        },
        {
          h: '閉じ込めが起きたら', hEn: 'When Someone Is Trapped',
          b: [
            { ja: '扉をこじ開けない。警備員が救出を行う作業ではない', en: 'Do not force the doors. Extraction is not a guard’s task' },
            { ja: '何号機か、何階と何階の間か、何人かを確認して報告する', en: 'Establish which car, between which floors, and how many people — then report' },
            { ja: 'インターホン越しに声をかけ続ける。「連絡はついています」と伝える', en: 'Keep talking through the intercom. Tell them help has been called' },
          ],
        },
        {
          h: '地震のあとは使わない', hEn: 'Do Not Use Them Afterwards',
          b: [
            { ja: '地震発生後はエレベーターを使用しない。避難は階段を使う', en: 'Lifts are not used after an earthquake. Evacuate by stairs' },
            { ja: '余震で再び停止する。閉じ込めが二重に起きる', en: 'An aftershock stops them again, and you get a second entrapment' },
            { ja: '復旧の判断は保守業者が行う。警備員は判定しない', en: 'The maintenance contractor decides when they are safe. You do not' },
          ],
        },
      ],
    },

    {
      type: 'topics', block: 'D3-7',
      titleJa: '揺れが収まった後', titleEn: 'After the Shaking Stops',
      obj: '揺れが収まった後の初動を順に述べ、通電火災に備える理由を説明できる。',
      objEn: 'You can give the first actions in order, and explain why restoration fires are a risk.',
      sop: '担当区域、安全確認の範囲、避難の判断基準はSite SOPに定められている。',
      sopEn: 'Your assigned area, the scope of the safety check and the evacuation criteria are set in the Site SOP.',
      sources: SRC_EQ, cols: 2,
      topics: [
        {
          h: '人の安全確認', hEn: 'Checking on People',
          b: [
            { ja: '施設内の人に声をかけ、負傷者の有無を確認する', en: 'Call out to the people in the building and check for injuries' },
            { ja: '負傷者がいれば、応急手当と通報の手順に従う', en: 'If anyone is hurt, follow the first-aid and emergency-call procedure' },
            { ja: '確認した範囲と、確認していない範囲を区別して報告する', en: 'Report what you checked and what you did not — keep them separate' },
          ],
        },
        {
          h: '避難の判断', hEn: 'Deciding on Evacuation',
          b: [
            { ja: '避難が必要かは、建物の損傷と二次災害の危険で決まる', en: 'It turns on the damage to the building and the risk of a second event' },
            { ja: '判断基準と避難先はSite SOPに定められている。自分で決めない', en: 'The criteria and the destination are in the Site SOP. Do not decide alone' },
            { ja: '避難するときはエレベーターを使わず、階段で誘導する', en: 'If you evacuate, no lifts — guide people down the stairs' },
          ],
        },
        {
          h: '余震への備え', hEn: 'Aftershocks',
          b: [
            { ja: '揺れが収まった後も、余震が発生する', en: 'Aftershocks follow the main shaking' },
            { ja: '落下物・転倒物の危険がない場所を確保する', en: 'Secure a spot clear of anything that can fall or topple' },
            { ja: '点検中も、頭上に何があるかを見てから動く', en: 'Even while inspecting, look up before you move' },
          ],
        },
        {
          h: '通電火災', hEn: 'Restoration Fires',
          b: [
            { ja: '停電から電力が復旧したとき、火災が起きることがある', en: 'When power comes back after an outage, fires can start' },
            { ja: '損傷した配線や、倒れた電気製品が原因になる', en: 'Damaged wiring and toppled appliances are the cause' },
            { ja: '避難時にブレーカーを落とすかどうかはSite SOPに従う', en: 'Whether to kill the breakers before evacuating follows the Site SOP' },
          ],
        },
      ],
    },

    {
      type: 'topics', block: 'D3-7',
      titleJa: '施設点検と、警備員の権限の境', titleEn: 'Inspecting the Building, and Where Your Authority Ends',
      obj: '目視点検の対象を挙げ、構造安全性の判断が権限外であることを説明できる。',
      objEn: 'You can list what a visual inspection covers, and explain why structural safety is not yours to judge.',
      sop: '点検の範囲、順序、チェックリスト、報告のタイミングはSite SOPに定められている。',
      sopEn: 'The scope, order, checklist and reporting timing are set in the Site SOP.',
      sources: SRC_EQ, cols: 2,
      topics: [
        {
          h: '目視で見るもの', hEn: 'What You Look At',
          b: [
            { ja: '壁と天井の亀裂、窓ガラスの破損、漏水、ガス臭の有無', en: 'Cracks in walls and ceilings, broken glass, water leaks, gas odour' },
            { ja: '設備・什器の転倒と落下', en: 'Equipment and furniture that has toppled or fallen' },
            { ja: '避難経路が通行できるかどうか', en: 'Whether the escape routes are passable' },
          ],
        },
        {
          h: '権限の境', hEn: 'Where Your Authority Ends',
          b: [
            { ja: '警備員が行うのは目視確認までである', en: 'What you do is look, and report what you saw' },
            { ja: '建物が構造的に安全かの判断は、建築・設備の専門家が行う', en: 'Whether the structure is safe is for building and engineering specialists' },
            { ja: '「大丈夫そうです」と言わない。見たものだけを伝える', en: 'Never say "it looks fine." Report what you saw, nothing more' },
          ],
        },
        {
          h: '上長への報告', hEn: 'Reporting Up',
          b: [
            { ja: '発生時刻、揺れの体感、施設の被害の有無', en: 'When it happened, how strong it felt, whether the building is damaged' },
            { ja: '負傷者の有無、避難を実施したかどうか', en: 'Whether anyone is injured, and whether you evacuated' },
            { ja: 'エレベーターの稼働状況と、閉じ込めの有無', en: 'Whether the lifts are running, and whether anyone is trapped' },
          ],
        },
        {
          h: '外部への連絡', hEn: 'Calling Outside',
          b: [
            { ja: 'ガス臭、漏水、停電は、事業者への連絡が必要になることがある', en: 'A gas odour, a leak or an outage may need the utility called' },
            { ja: '連絡の判断基準と連絡先はSite SOPに定められている', en: 'The criteria and the contacts are in the Site SOP' },
            { ja: 'ガス臭があれば火気を使わない。換気し、スイッチも操作しない', en: 'With a gas odour, no flames — ventilate, and do not touch switches either' },
          ],
        },
      ],
    },

    {
      type: 'topics', block: 'D3-7',
      titleJa: '帰宅困難者 ― すぐには帰さない', titleEn: 'Stranded Commuters — Nobody Goes Home Yet',
      obj: '一斉帰宅抑制の考え方を述べ、長時間化したときの警備員自身の立場を説明できる。',
      objEn: 'You can explain why mass homeward movement is suppressed, and where you stand when it runs long.',
      sop: '施設内待機の運用、備蓄の所在、交代要員の手配はSite SOPと事業継続計画に定められている。',
      sopEn: 'In-building sheltering, where the stocks are, and relief arrangements are in the Site SOP and the continuity plan.',
      sources: SRC_KT, cols: 2,
      topics: [
        {
          h: 'むやみに移動を開始しない', hEn: 'Do Not Simply Start Moving',
          b: [
            { ja: '大地震の直後、一斉に帰宅を始めると道路と駅が人で埋まる', en: 'After a major quake, a simultaneous exodus fills the roads and stations' },
            { ja: '救助と消火の車両が通れなくなる', en: 'Rescue and fire vehicles can no longer get through' },
            { ja: '東京都帰宅困難者対策条例は、事業者に一斉帰宅の抑制を求めている', en: 'Tokyo’s ordinance asks employers to hold their staff on site rather than send them home' },
          ],
        },
        {
          h: '施設内にとどまる', hEn: 'Sheltering in the Building',
          b: [
            { ja: '安全が確認された建物内にとどまるほうが、歩いて帰るより安全である', en: 'Staying in a building checked as safe is safer than walking home' },
            { ja: '同条例は、3日分の水・食料等の備蓄を事業者に求めている', en: 'The same ordinance asks employers to hold three days of water and food' },
            { ja: '備蓄の所在と配付の手順はSite SOPに定められている', en: 'Where the stocks are and how they are handed out is in the Site SOP' },
          ],
        },
        {
          h: '警備員も帰れない', hEn: 'You Cannot Go Home Either',
          b: [
            { ja: '交通が止まれば、交代要員は来られない', en: 'If the trains stop, your relief cannot reach the site' },
            { ja: '勤務が長時間に及ぶ前提で、水と休憩を確保する', en: 'Assume a long shift. Secure water and breaks early' },
            { ja: '自分の家族の安否確認の手段を、事前に決めておく', en: 'Decide in advance how you will check on your own family' },
          ],
        },
        {
          h: '長時間化したとき', hEn: 'When It Runs Long',
          b: [
            { ja: '交代が来ない場合の上限時間と連絡先をSite SOPで確認しておく', en: 'Know from the Site SOP how long you may be held, and whom to call' },
            { ja: '体調が悪くなったら、我慢せずその場で申し出る', en: 'If you become unwell, say so at once. Do not push through' },
            { ja: '一人で抱えない。判断は上げる', en: 'Do not carry it alone. Push the decision up' },
          ],
        },
      ],
    },

    {
      type: 'topics', block: 'D3-7',
      titleJa: '報告書の作成と引継ぎ', titleEn: 'Writing the Report, and Handing Over',
      obj: '事実と評価を分けて記録し、引継ぎに必ず含める事項を挙げられる。',
      objEn: 'You can record fact separately from assessment, and name what a handover must contain.',
      sop: '記録の様式、提出先、保存期間はSite SOPと社内規程に定められている。',
      sopEn: 'The format, who receives it and how long it is kept are set in the Site SOP and company rules.',
      sources: SRC_RP, cols: 2,
      topics: [
        {
          h: '事実と評価を分ける', hEn: 'Separate Fact from Assessment',
          b: [
            { ja: '見たこと・聞いたこと・行ったことが事実である', en: 'What you saw, heard and did is fact' },
            { ja: '「危険だと思った」は評価である。分けて書く', en: '"I thought it was dangerous" is assessment. Write it separately' },
            { ja: '推測は書かない。分からないことは「不明」と書く', en: 'No speculation. If you do not know, write "unknown"' },
          ],
        },
        {
          h: '何を書くか', hEn: 'What Goes In',
          b: [
            { ja: 'いつ・どこで・誰が・何を・なぜ・どのように', en: 'When, where, who, what, why, how' },
            { ja: '時刻は分単位で書く。「しばらくして」とは書かない', en: 'Times to the minute. Never "a while later"' },
            { ja: '誰に報告し、何時に報告したかも記録に含める', en: 'Record whom you told, and at what time' },
          ],
        },
        {
          h: '引継ぎに必ず含める', hEn: 'What a Handover Must Contain',
          b: [
            { ja: '未完了の事項と、例外的に許可した事項', en: 'Anything unresolved, and any exception you allowed' },
            { ja: '鍵・備品の授受、設備の異常、在館者', en: 'Keys and equipment exchanged, faults, who is still in the building' },
            { ja: '上長から受けた指示', en: 'Any instruction you received from a supervisor' },
          ],
        },
        {
          h: '「異常なし」で終えない', hEn: 'Do Not Stop at "Nothing to Report"',
          b: [
            { ja: '何を確認したうえでの異常なしかが、伝わらない', en: 'It does not say what you actually checked' },
            { ja: '確認していないことと、確認して問題がないことは違う', en: '"Not checked" and "checked and clear" are not the same thing' },
            { ja: '口頭と記録の両方で渡す。片方だけにしない', en: 'Hand over verbally and in writing. Never only one' },
          ],
        },
      ],
    },

    {
      type: 'links',
      block: 'D3-7',
      titleJa: '本コマの参照先', titleEn: 'Reference Sites for This Session',
      lead: '動画と図解はスライドに載せていません。下のQRから、それぞれのページで確認してください。',
      leadEn: 'Videos and diagrams are not on the slides. Use the QR codes to view them on each site.',
      items: [
        {
          ja: '地震から身を守るために（気象庁）', en: 'Protecting Yourself from Earthquakes (JMA)',
          url: 'https://www.jma.go.jp/jma/kishou/know/jishin/jishin_bosai/index.html',
          qr: path.join(ASSETS, 'qr_jma_jishin.png'),
        },
        {
          ja: '地震発生時の行動（総務省消防庁）', en: 'Actions During an Earthquake (FDMA)',
          url: 'https://www.fdma.go.jp/publication/database/jishin2jishin/post17.html',
          qr: path.join(ASSETS, 'qr_fdma_jishin.png'),
        },
      ],
      note: '本スライドは上記および内閣府防災、日本エレベーター協会、東京都帰宅困難者対策条例の要約です。配属先の手順はSite SOPで確認してください。',
      noteEn: 'These slides summarise the above, plus Cabinet Office guidance, the lift association and the Tokyo ordinance. Check your site’s own procedures in the Site SOP.',
      sources: SRC_EQ,
    },

    {
      type: 'caseSlide', block: 'CASE D3-7',
      titleJa: 'TTX 7-A　震度5強、17時40分', titleEn: 'TTX 7-A — Shindo 5+, 17:40',
      scenarioJa: '平日17時40分、震度5強の地震。揺れは約40秒続いた。館内には社員が約120名残っている。鉄道は全線停止した。6号機のエレベーターが4階と5階の間で停止し、インターホンから「3人います」と声がある。9階では天井材が一部落下し、ガラスが割れている。上長は在館していない。',
      scenarioEn: 'Weekday, 17:40. A shindo 5+ earthquake; the shaking lasted about 40 seconds. Roughly 120 employees are still in the building. All rail lines have stopped. Lift car 6 has halted between the fourth and fifth floors, and the intercom says "there are three of us." On the ninth floor part of the ceiling has come down and glass is broken. Your supervisor is not on site.',
      questionJa: 'あなたなら次の15分、何をどう動きますか。',
      questionEn: 'What do you do in the next fifteen minutes?',
      points: [
        { ja: '閉じ込めと9階、どちらを先に扱うか。', en: 'The entrapment or the ninth floor — which comes first?' },
        { ja: '120名を避難させるか、館内にとどめるか。', en: 'Do you evacuate the 120, or hold them in the building?' },
        { ja: '上長が不在のとき、誰がどこまで決めるか。', en: 'With no supervisor on site, who decides what?' },
        { ja: '記録に何を残すか。', en: 'What do you put in the record?' },
      ],
      inject: '社員の一人が「電車が止まったので歩いて帰ります」と言い、出口に向かった。',
      injectEn: 'An employee says "the trains are down, I will walk home" and heads for the exit.',
      inject2: '9階から「焦げくさい」と内線が入った。受信機に発報は出ていない。',
      inject2En: 'A call comes from the ninth floor: "it smells of burning." The fire panel shows no activation.',
      sop: '避難の判断者、閉じ込め時の連絡先、一斉帰宅抑制の運用はSite SOPと事業継続計画に定義されている。',
      sopEn: 'Who decides on evacuation, the entrapment contacts and the sheltering policy are defined in the Site SOP and the continuity plan.',
      sources: SRC_EQ + '、架空シナリオ',
    },

    {
      type: 'rows',
      titleJa: '確認テスト　問1〜問6', titleEn: 'Assessment — Questions 1 to 6',
      lead: '15分。回答は日本語・英語どちらでも構いません。記述は一言で結構です。',
      leadEn: '15 minutes. Answer in Japanese or English. Short answers are fine.',
      rows: [
        { ja: '出入管理で確認する3つのことを挙げよ。', en: 'Name the three things access control verifies.' },
        { ja: '共連れを強行突破された。あなたは何をするか。', en: 'Someone tailgates and pushes through. What do you do?' },
        { ja: '「不審」と判断する根拠にしてよいものと、してはいけないものは何か。', en: 'What may and may not be a ground for treating someone as suspicious?' },
        { ja: 'カメラ画像の提供を求められた。あなたはどうするか。', en: 'You are asked to hand over footage. What do you do?' },
        { ja: '消火器による初期消火をやめる目安はどこか。', en: 'At what point do you stop trying to put a fire out with an extinguisher?' },
        { ja: '1号消火栓を、あなた1人で使ってよいか。理由も述べよ。', en: 'May you use a Type 1 hydrant on your own? Give your reason.' },
      ],
    },

    {
      type: 'rows',
      titleJa: '確認テスト　問7〜問12', titleEn: 'Assessment — Questions 7 to 12',
      rows: [
        { ja: '火災時にエレベーターを使わない理由を2つ挙げよ。', en: 'Give two reasons lifts are not used in a fire.' },
        { ja: '日本語が通じない人を避難誘導する。どう伝えるか。', en: 'You must evacuate someone who does not understand Japanese. How?' },
        { ja: '揺れを感じたときの3つの行動を挙げよ。', en: 'Name the three actions to take when you feel shaking.' },
        { ja: '地震後の施設点検で、警備員が判断してはいけないことは何か。', en: 'In a post-earthquake inspection, what is not yours to judge?' },
        { ja: '大地震の直後、なぜ一斉に帰宅させないのか。', en: 'Right after a major quake, why are people not sent home at once?' },
        { ja: '引継ぎに必ず含める項目を4つ挙げよ。', en: 'Name four things a handover must contain.' },
      ],
    },

    {
      type: 'rows',
      titleJa: '確認テスト　解答　問1〜問6', titleEn: 'Assessment — Answers 1 to 6',
      lead: '表現が異なっても、要点が含まれていれば正解とします。',
      leadEn: 'Different wording is fine if the point is there.',
      rows: [
        { ja: '問1　誰か、入ってよいか、どこまでか。', en: 'Q1 Who they are, whether they may enter, and how far that goes.' },
        { ja: '問2　追わない。人相・着衣・時刻を記録し、上長へ報告してカメラ確認を依頼する。', en: 'Q2 Do not chase. Record appearance, clothing and time; report and ask for the footage.' },
        { ja: '問3　してよいのは観察した行動。国籍・人種・年齢・性別・服装は根拠にならない。', en: 'Q3 Observed behaviour may be a ground. Nationality, race, age, sex and dress may not.' },
        { ja: '問4　その場で判断しない。上長に上げる。保全は受けられるが開示は受けられない。', en: 'Q4 Do not decide on the spot; pass it up. You may preserve, you may not disclose.' },
        { ja: '問5　炎が天井に達する前まで。それ以降は避難と通報を優先する。', en: 'Q5 Up to the point flames reach the ceiling. After that, evacuation and calling come first.' },
        { ja: '問6　使えない。1号は2名以上必要。反動が強く、平型ホースの取り回しも難しい。', en: 'Q6 No. Type 1 needs two or more: strong reaction force and a hard-to-handle flat hose.' },
      ],
    },

    {
      type: 'rows',
      titleJa: '確認テスト　解答　問7〜問12', titleEn: 'Assessment — Answers 7 to 12',
      lead: '問9と問10は重点問題です。落とした受講者には個別に確認してください。',
      leadEn: 'Questions 9 and 10 are the key items. Follow up individually with anyone who missed them.',
      rows: [
        { ja: '問7　停電で停止し閉じ込めが起きる／昇降路が煙の通り道になる。', en: 'Q7 A power cut traps people inside; and the shaft carries smoke.' },
        { ja: '問8　短い同じ言葉を繰り返す。手で方向を示し、自分が数歩動く。引かない、押さない。', en: 'Q8 Repeat the same short words, point, and take a few steps yourself. Do not pull or push.' },
        { ja: '問9　姿勢を低くする、頭を守る、揺れが収まるまで動かない。', en: 'Q9 Drop, cover your head, and hold on until the shaking stops.' },
        { ja: '問10　建物が構造的に安全かどうか。目視確認までが警備員の範囲である。', en: 'Q10 Whether the structure is safe. Your part stops at looking and reporting.' },
        { ja: '問11　道路と駅が人で埋まり、救助・消火の車両が通れなくなるため。', en: 'Q11 Roads and stations fill with people, and rescue and fire vehicles cannot get through.' },
        { ja: '問12　未完了事項／例外的に許可した事項／鍵・備品の授受／設備の異常／在館者／指示 から4つ。', en: 'Q12 Any four of: unresolved matters, exceptions allowed, keys and equipment, faults, who is still in, instructions.' },
      ],
    },

    {
      type: 'close',
      titleJa: 'Day 3 総括', titleEn: 'Day 3 — Review',
      rows: [
        { ja: '出入管理は1認証で1人。不審の根拠は行動であって外見ではない。', en: 'One authentication, one person. Behaviour is the ground, not appearance.' },
        { ja: '機器は判断を助けるだけで、判断を代わりに行わない。', en: 'Equipment supports the judgement. It does not make it for you.' },
        { ja: '初期消火は炎が天井に達するまで。煙の中は進まない。', en: 'First response stops at the ceiling. Do not advance into smoke.' },
        { ja: '地震は「低く・頭を守り・動かない」。点検は目視まで。', en: 'Earthquake: drop, cover, hold on. Inspection stops at what you can see.' },
        { ja: '記録は事実と評価を分ける。「異常なし」だけで終えない。', en: 'Separate fact from assessment. Do not stop at "nothing to report".' },
      ],
      next: '本日扱ったのは一般原則です。配属先では、必ずSite SOPと警備指令書を確認してください。',
      nextEn: 'Today covered general principles. On site, always check the Site SOP and post orders.',
    },
  ],
};
