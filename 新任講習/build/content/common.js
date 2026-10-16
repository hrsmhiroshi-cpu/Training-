'use strict';
// 全時限で共通に使う値
const META_JA = '2026年◯月◯日　施設警備 新任教育　コーポレートセキュリティ';
const META_EN = 'New-Hire Training, Facility Security / Corporate Security';

// 時程（8:00開始）。Day1 は7時限で16:20終了。Day2 は第15時限を加えて17:25終了。
const SLOTS = ['08:00 – 09:00', '09:05 – 10:05', '10:15 – 11:15', '11:20 – 12:20',
               '13:05 – 14:05', '14:15 – 15:15', '15:20 – 16:20', '16:25 – 17:25'];
// 第1〜7時限 = Day1、第8〜14時限 = Day2 の同じ枠、第15時限 = Day2 の8限目。
const slot = (n) => (n === 15 ? SLOTS[7] : SLOTS[(n - 1) % 7]);

// Day 3（別講習）。10:00開始・7時限・各55分・18:00終了。
const SLOTS3 = ['10:00 – 10:55', '11:05 – 12:00', '12:45 – 13:40', '13:50 – 14:45',
                '14:55 – 15:50', '16:00 – 16:55', '17:05 – 18:00'];
const slot3 = (n) => SLOTS3[n - 1];
const META_JA3 = '2026年10月17日　施設警備 新任教育 Day 3　コーポレートセキュリティ';
const META_EN3 = 'New-Hire Training Day 3, Facility Security / Corporate Security';

const SRC = {
  basic: '警備業法、警察庁「警備員教育」',
  law:   '警備業法、刑法、刑事訴訟法、警察官職務執行法',
  info:  '個人情報保護法、不正競争防止法、経済産業省「営業秘密管理指針」',
  hist:  '警備業法（昭和47年法律第117号）、全国警備業協会 業界沿革資料',
  emg:   '消防法、総務省消防庁、警察庁「警備員教育」',
  fac:   '警備業法、警察庁「警備員教育」、全国警備業協会 教育教材',
};

module.exports = { META_JA, META_EN, META_JA3, META_EN3, SRC, slot, slot3 };
