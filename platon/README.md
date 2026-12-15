# PLATON — 推論の「動くビュー」

[English](README.en.md)  

PLATON は、対話や作業のログを文字のまま再生し、要所で止めて解説を出す静的ページです。  
LLint のビューのひとつとして、2026-12-15 に ChatGPT との対話の中で生まれました。  
動画も、サーバーも、AI 同士をつなぐ仕組みも要りません。ブラウザで `index.html` を開くだけです。  

一覧のページ: [index.html](index.html)（[Web で再生](https://takamitsu-ishioka.github.io/survival-strategy/platon/)）  

## 収録

| ディレクトリ | 題 | 対話の日付 | 中身 |
|---|---|---|---|
| [genesis/](genesis/) | PLATON誕生からスキル化へ | 2026-12-15 | デモサイトの構想から、PLATON の定義・スキル化・インライン試写まで（78 発言） |
| [purpose_before_plan/](purpose_before_plan/) | 企画を持って行くな。目的を持って行け💢 | 2026-12-15 | 腕時計型バイタルセンサーの質問から、JibunDev で医師がシステムを作る構想、出版社への営業方針まで |
| [ui_revision/](ui_revision/) | 操作ボタンを逃がすな――PLATON自身を改良する | 2026-12-15 | 解説の吹き出しで操作ボタンが動く、という観測から 3 案を比べ、ボタンを画面の上へ移した（16 発言）。直した後の PLATON で再生している |
| [protocol/](protocol/) | PLATONが自分自身を改良する――UIからAI間の交換プロトコルへ | 2026-12-15 | ボタンの位置、過去の発言を暗くする、モードの廃止、スムーズスクロールを経て、GitHub を正本にし、AI どうしの受け渡し手順を AGENTS.md に書くまで（57 発言） |

## 出どころと扱い

- 4 つとも、ChatGPT の PLATON スキルが作った ZIP が元になっている
- 再生部品の正本は [takamitsu-ishioka/platon](https://github.com/takamitsu-ishioka/platon)。4 つとも、2026-12-15 に正本のビルダー（commit 555ca4e）で各 `replay.json` から作り直した。データ（`replay.json`・`replay_data.js`）は ZIP のままで、変わったのは見た目と操作（モードの廃止、過去の発言を暗くする、スムーズスクロール、操作部を上へ）だけ。protocol は作り直した結果が ChatGPT の ZIP とバイト単位で一致した
- 同じ日に、操作ボタンを種類ごとの 3 つの塊に分けてアイコンにした正本（commit 5122600）で、4 つとももう一度作り直した。続けて、設定欄を「解説」と「速度」の 2 つの枠に分けた正本（commit 8e8d94c）でも作り直し、その枠の中の間隔を広げた（commit 55aa2f6）。このとき、purpose_before_plan の日付（元は「日付不明」）を 2026-12-15 にし、genesis の「公開前に内容確認と許可が必要」という但し書きを「公開は山田喜三郎が確認して許可した」に直した。変えたのは `replay.json` のこの 2 か所だけ
- 最初の試作（memo）は、genesis の前半と同じ流れでエンジンも古いので、2026-12-15 に山田喜三郎の判断で掲載をやめ、削除した。git の履歴には残っている
- 山田喜三郎の発言は原文、ChatGPT の発言は編集要約。完全な会話の書き出しではない
- 公開は山田喜三郎が 2026-12-15 に判断した（purpose_before_plan などに残る「公開前」という書き方は、作られた時点のもの）
