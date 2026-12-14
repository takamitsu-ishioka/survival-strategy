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

## 出どころと扱い

- 3 つとも ChatGPT の PLATON スキルが作った ZIP を、そのまま展開したもの。手を入れていない
- 山田喜三郎の発言は原文、ChatGPT の発言は編集要約。完全な会話の書き出しではない
- 再生エンジン `replay.js` と `style.css` は 3 つでバイト単位で同一（2026-12-15 に確認）
- 公開は山田喜三郎が 2026-12-15 に判断した（各ページの「公開前に確認が必要」という注記は、作られた時点のもの）
- memo/README.md と build_memo.py は ChatGPT の出力の記録なので、翻訳も改変もしていない
