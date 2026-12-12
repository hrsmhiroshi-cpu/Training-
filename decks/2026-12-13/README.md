# 2026-12-13 新任教育（1日目）スライド — Claude の Slides で作成

- デザイン：案C（左レール・時限番号）。HRSM が 2026-12-12 に選択
- 各フォルダは Slides 成果物の `project/`（deck.json・deck.css・slides/*.html）の控え。公開版が正本
- ロゴは成果物ごとにアップロードした `/_blob/...` を参照する（元ファイルは `assets/logo.png`）

| 時限 | フォルダ | 成果物 |
|---|---|---|
| 1 | `01_第1時限_警備員の基礎` | https://claude.ai/artifact/AqtGgt6afHiiStNkhP9y6V |
| 2 | `02_第2時限_権限と限界` | https://claude.ai/artifact/WECcNmLVby1jwqnWPiWfF2 |
| 3 | `03_第3時限_コーポレートセキュリティの位置づけ` | https://claude.ai/artifact/C8JygbG2dKYnWwfksG2q6d |
| 4 | `04_第4時限_情報資産と外部からの接触` | https://claude.ai/artifact/YZnSK51AX6zEwTTzAiMetX |
| 5 | `05_第5時限_出入管理` | https://claude.ai/artifact/LZUjyn1Cmi391TSEEMWobG |
| 6 | `06_第6時限_De-escalation` | https://claude.ai/artifact/TRNrJfjjKtKG8BFbtW5N1Q |
| 7 | `07_第7時限_放置物・私物・不審物` | https://claude.ai/artifact/LthP4qgKg8yPbo3bJdFb8V |

- `build/`：第2〜7時限の原稿スクリプト（`gen.py` が共通の型、`pN.py` が各時限の原稿）。文言を直すときは `pN.py` を編集して再生成する。各 `pN.py` の末尾の出力先と CSS のパスは作業時の一時フォルダなので、使うときは書き換える（CSS は `01_第1時限_警備員の基礎/deck.css` と同じ型＋`.dc .scope-k` の1行）

## 確認テスト（17:40–18:00）

| 内容 | フォルダ | 成果物 |
|---|---|---|
| 確認テスト（10問）と解答・解説、1日目のまとめ | `08_確認テスト` | https://claude.ai/artifact/Sw8yvac1rVZK6E3iKBCf8D |

- `08_確認テスト/確認テスト_問題用紙.pdf`：受講者に配る問題用紙（A4・2枚、和英併記、解答欄つき）
- `08_確認テスト/確認テスト_解答と解説_講師用.pdf`：講師用の解答（A4・2枚）
- 問題と解答は `build/p8.py` が正本。PDF は `build/mkpdf.py` で同じ文面から作る（CSS は `build/deck8.css`）
