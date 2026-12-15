# PLATON — 推論の「動くビュー」

[English](README.en.md)  

PLATON は、対話や作業のログを文字のまま再生し、要所で止めて解説を出す静的ページです。  
LLint のビューのひとつとして、2026-12-15 に ChatGPT との対話の中で生まれました。  
動画も、サーバーも、AI 同士をつなぐ仕組みも要りません。ブラウザで `index.html` を開くだけです。  

一覧のページ: [index.html](index.html)（[Web で再生](https://takamitsu-ishioka.github.io/survival-strategy/platon/)）  

## 収録

| ディレクトリ | 題 | 対話の日付 | 中身 |
|---|---|---|---|
| [genesis/](genesis/) | PLATON誕生からスキル化へ | 2026-12-15 | デモサイトの構想から、PLATON の定義・スキル化・インライン試写まで（78 発言）。memo の続き |
| [memo/](memo/) | PLATON — 推論の動くビュー（最初の試作） | 2026-12-15 | genesis の先頭 56 発言と同じ流れ。生成スクリプト `build_memo.py` を含む |
| [purpose_before_plan/](purpose_before_plan/) | 企画を持って行くな。目的を持って行け💢 | 不明 | 腕時計型バイタルセンサーの質問から、JibunDev で医師がシステムを作る構想、出版社への営業方針まで |
| [ui_revision/](ui_revision/) | 操作ボタンを逃がすな――PLATON自身を改良する | 2026-12-15 | 解説の吹き出しで操作ボタンが動く、という観測から 3 案を比べ、ボタンを画面の上へ移した（16 発言）。直した後の PLATON で再生している |
| [protocol/](protocol/) | PLATONが自分自身を改良する――UIからAI間の交換プロトコルへ | 2026-12-15 | ボタンの位置、過去の発言を暗くする、モードの廃止、スムーズスクロールを経て、GitHub を正本にし、AI どうしの受け渡し手順を AGENTS.md に書くまで（57 発言） |

## 出どころと扱い

- 5 つとも、ChatGPT の PLATON スキルが作った ZIP が元になっている
- 再生部品の正本は [takamitsu-ishioka/platon](https://github.com/takamitsu-ishioka/platon)。memo 以外の 4 つは、2026-12-15 に正本のビルダー（commit 555ca4e）で各 `replay.json` から作り直した。データ（`replay.json`・`replay_data.js`）は ZIP のままで、変わったのは見た目と操作（モードの廃止、過去の発言を暗くする、スムーズスクロール、操作部を上へ）だけ。protocol は作り直した結果が ChatGPT の ZIP とバイト単位で一致した
- memo は builder ができる前の最初の試作で、`replay.json` が無い。ページから入力を復元すると推測が混ざるので、作り直していない。再生ボタンとシークバーを画面の上へ移す並べ替えだけを当ててある。memo/README.md と build_memo.py は ChatGPT の出力の記録として、翻訳も改変もしていない（build_memo.py は並べ替える前のまま）
- 山田喜三郎の発言は原文、ChatGPT の発言は編集要約。完全な会話の書き出しではない
- 公開は山田喜三郎が 2026-12-15 に判断した（各ページの「公開前に確認が必要」という注記は、作られた時点のもの）
