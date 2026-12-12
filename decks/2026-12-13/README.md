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
| 確認テスト（10問）と答え、1日目のまとめ（24枚） | `08_確認テスト` | https://claude.ai/artifact/Sw8yvac1rVZK6E3iKBCf8D |

- 用紙は配らない。スライドで1問ずつ出し（30秒）、指名して口頭で答えてもらう。各問題の直後のスライドが答えと根拠
- 問題と答えは `build/p8.py` が正本（CSS は `build/deck8.css`）

## PPTX（`pptx/`）

- 第1〜7時限と確認テストの8本。Slides の公開版を、位置と配色をそのままに PowerPoint の図形・文字に置き換えたもの（文字は編集できる。ノートも入る）
- 書体は日本語 Yu Gothic、英語 Calibri、数字 Arial Narrow（Slides の Zen Kaku Gothic New・Oswald の代わり）
- 作り方：`node build/html2pptx.js <時限のフォルダ> <出力.pptx> assets/logo.png`（pptxgenjs と Playwright を使う）。Slides 側を直したら、控えのフォルダを更新してから作り直す
