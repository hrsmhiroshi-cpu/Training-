'use strict';
// 第15時限（Day 2用）から、Day 2 の確認テスト4枚を外して使う。
module.exports = require('./_adapt')(require('../p15'), 3, {
  file: 'D3_03_警備用機器と監視業務.pptx',
  footJa: '警備用機器と監視業務',
  footEn: 'Security Equipment and Monitoring',
  titleJa: '警備用機器と監視業務',
  titleEn: 'Security Equipment and Monitoring',
  drop: (s) => typeof s.titleJa === 'string' && s.titleJa.startsWith('確認テスト'),
  rows: [
    { ja: 'カメラは画角の外を映さない。巡回の代わりにはならない。', en: 'A camera does not see outside its frame. It does not replace a patrol.' },
    { ja: '入退室ログが記録するのはカードであって、人ではない。', en: 'The access log records the card, not the person.' },
    { ja: '無線に個人名・病状・金額は乗せない。', en: 'No names, no medical detail, no sums of money on the radio.' },
    { ja: '機器が止まっても警備は止まらない。人による確認に切り替える。', en: 'Equipment stopping does not stop the guarding. Switch to human checks.' },
  ],
  next: '第4時限 ― 情報資産保護と対外対応。守秘義務、カメラ画像、外部からの接触。',
  nextEn: 'Period 4 — protecting information: confidentiality, footage, and approaches from outside.',
});
