# jobs — 2027-04 以降の収入源の確保

上位: [survival-strategy](../README.md) の戦略目的 1。もとは独立したリポジトリだったが、2026-11-24 に履歴ごと吸収した。  

## 目的

現契約（雇用）が 2027-03-31 に終わる。それまでに次の 2 本を並行して進め、どちらが先に決まっても、両方決まっても困らないようにする。  

1. **サイバー便利屋**（自営）→ [benriya/](benriya/)  
2. **仕官**（就職・業務委託）→ [shikan/](shikan/)  

## 自己紹介

石岡隆光（筆名: 山田喜三郎）。40 年あまり、ソフトウェアの設計と実装を続けてきたプログラマーです。  
私がどんな人間かを知っていただくには、私の note 記事をご覧になるのがいちばん早いと思います。  

- note（記事一覧）: https://note.com/kisaburo_y  
- X (Twitter): https://twitter.com/kisaburo_y  
- 職務経歴書: [shikan/shokumu_keirekisho.md](shikan/shokumu_keirekisho.md)  
- 履歴書ページ: https://starship.jp/  

## このリポジトリは AI との対話で作った

構想は ChatGPT と、リポジトリの構築は Claude Code（AI コーディングエージェント）と、対話しながら作りました。  
**決めるのは人間、手を動かすのは AI、AI の出力を直すのは人間**、という分担です。  

| 誰が | 何をしたか（2026-11-22） |
|---|---|
| 人間 | 目的を決めた（自営と仕官の並行）。見せ方を「憑き物落とし」から「何でも相談できるところ」に変えた。屋号・公開範囲・リポジトリ名を決めた |
| AI | 構想の対話ログ（2,895 行）を読んで要点を整理し、経歴を構造化し、職務経歴書の下書きを作った。求職の資料をホームの公開リポジトリに入れる前に止め、公開範囲の確認を求めた |
| 人間 | AI が書いた職務経歴書を直した。伝わりにくい例を削り、現職の業務内容と出社の目的を書き足した |

対話の全文:  

- 構想: [benriya/sources/2026-11-22_chatgpt_session_log.md](benriya/sources/2026-11-22_chatgpt_session_log.md)  
- 構築: [sessions/2026-11-22_claude_code.md](sessions/2026-11-22_claude_code.md)（電話番号・番地・面接相手を伏せている）  

## 構造

```
profile/career.md        SSoT: 経歴・スキル・自己PR（両方の道で共有）
benriya/concept.md       自営の構想（確定事項・未決事項）
benriya/sources/         構想の一次資料（対話ログなど）
benriya/samples/         納品物の見本（食品サンプル）。lan_diagnosis.md = LAN の診断書
shikan/conditions.md     仕官の条件と応募経路
shikan/shokumu_keirekisho.md  職務経歴書（汎用版。profile/career.md から作る）
shikan/applications.tsv  応募管理
shikan/fixed.md.template  応募フォームの固定の項目（氏名・住所など）の雛形。_fixed.md にコピーしてヒトが書く（git 管理外）
shikan/_packs/           求人ごとの応募パック（git 管理外）
shikan/free_text.md      自由記述欄の文案（経験年数について・この応募の作り方）。応募パックと同じ形で、クリップボード送りに渡せる
sessions/                AI（Claude Code）との対話ログ
tools/session_sanitize.sh  対話ログを公開用に整える（伏せる規則は tools/_redaction_rules.tsv、git 管理外）
tools/application_pack_generate.sh  求人票から、その求人に合わせた応募パック（フォームに貼る答え）を作る（LLM）
tools/application_pack_feed.sh      応募パックの項目を 1 つずつクリップボードに送る（ヒトは貼るだけ）
tools/application_rirekisho_build.sh 履歴書のテンプレートに _fixed.md と応募パックの値を差し込む（個人情報はスクリプトだけが読む）
```

## 公開範囲

**公開**。このリポジトリそのものを「巨大な自己紹介」にする。  
上位の survival-strategy リポジトリの一部として管理する（公開範囲は上位と同じ）。  
