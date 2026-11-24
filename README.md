# survival-strategy — 生き延びるための戦略

[English](README.en.md)  

## 目的

2027-04 以降も、山田喜三郎（本名: 石岡隆光）が自分の力で食べていけるようにする。  
そのための戦略目的を並べ、それぞれをサブディレクトリで進める。どれが先に実を結んでも、全部が実を結んでも困らないようにする。  

## 戦略目的

| # | 戦略目的 | 手段 | 場所 |
|---|---|---|---|
| 1 | **2027-04 以降の収入源を確保する** | サイバー便利屋（自営）と仕官（就職・業務委託）を並行して進める | [jobs/](jobs/) |
| 2 | **一度作ったものから、何度もお金と名誉を得る** | 「実行できる哲学」＝山田Ghost を公開し、市場の反応を観測する | [yamada_ghost/](yamada_ghost/) |

- 1 は期日がある（現契約が 2027-03-31 に終わる）。2 には数値目標も期日も置かない。予測できないからである  
- 2 は 1 を助ける。名前が知られれば、便利屋への依頼や仕官の話につながりうる（推測）  
- 2 でお金を受け取ると、雇用保険の受給や現職の就業規則に関わるおそれがある。順番は [jobs/timeline.md](jobs/timeline.md) と合わせて決める  

## 構造

```
jobs/                       戦略目的 1。旧 jobs リポジトリ（履歴ごと吸収した）
  profile/career.md         SSoT: 経歴・スキル・自己PR
  benriya/                  サイバー便利屋（自営）
  shikan/                   仕官（就職・業務委託）
  timeline.md               期日と段取り（雇用保険と開業の順番）
  sessions/                 AI（Claude Code）との対話ログ
  tools/session_sanitize.sh 対話ログを公開用に整える
yamada_ghost/               戦略目的 2
  concept.md                構想（確定事項・未決事項）
  sources/                  構想の一次資料（ChatGPT との対話ログ）
tools/
  chatgpt_share_export.sh   ChatGPT の共有リンクから会話を Markdown にして取り出す
```

## 公開範囲

**公開**の予定。このリポジトリそのものを「巨大な自己紹介」にする（[jobs/README.md](jobs/README.md) の方針を引き継ぐ）。  
ただし `jobs/shikan/applications.tsv`（応募管理）と `jobs/tools/_redaction_rules.tsv`（伏せる規則）は git の管理外にしている。  
ホームのリポジトリ（home-ide-developer）とは別のリポジトリとして管理し、そちらからは `.gitignore` で除外している。  
