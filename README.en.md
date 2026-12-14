# survival-strategy — Survival Strategy

[日本語](README.md)  

## 1. Purpose

- Ensure that Kisaburo Yamada (real name: Takamitsu Ishioka) can keep earning a living independently after 2027-04
- Employment is not the goal; it is one of the means
  - Don't think of employment, contract work, advisory roles, self-employment, and product sales as mutually exclusive
  - Set things up so that it works out no matter which one bears fruit first, or even if all of them do
- There is only one deadline: the current contract ends on 2027-03-31

## 2. Basic Strategy: Don't look for a job. Draw out needs.

Don't try to pass head-on through the screening by age, HR departments, and intermediary agents.  

1. Look for people who have problems, not for job postings
2. Draw out needs that the person hasn't yet noticed
3. Talk directly with the person who has the authority to place orders
4. Sell the results of the work, not the abilities of a person
5. Choose work where the purpose and acceptance criteria are presented, over work where the means are prescribed

## 3. Income Sources (pursued in parallel)

List of services and prices (SSoT): [service_menu.tsv](service_menu.tsv). The service menu article on note is a manuscript written from it.  

1. Shikan (taking service: employment, contract work, advisory roles) → [jobs/shikan/](jobs/shikan/)
   - [Work history document](jobs/shikan/shokumu_keirekisho.md)
   - Sample proposal: [Proposal for Refactoring Management Philosophy](jobs/shikan/management_refactoring_proposal.md)
2. Cyber handyman (self-employment) → [jobs/benriya/](jobs/benriya/)
   - Solve the problems of individuals and small businesses (using Excel and CSV, moving operations to the Web, introducing databases, setting up Linux environments, programming education, etc.)
   - Don't confine yourself to a fixed menu. Build services to fit the problem
3. Technology and philosophy consulting
   - Turn more than 40 years of development experience and an original design philosophy into a product
     1. Separation of authority and responsibility
     2. Distributed, Autonomous, Recursive, Parallel (DARP)
     3. Convergence-centrism (DJC: Don't Judge. Converge.)
     4. A development environment centered on SSoT and reproducibility
     5. Improving the way problems are solved itself
     6. Designing organizations and operations on the premise of AI
   - Deliver not just opinions but working tools and PoCs
4. Yamada Ghost and the Ghost adoption service → [yamada_ghost/](yamada_ghost/)
   - Publish "executable philosophy" and observe the market's reaction (no numerical targets or deadlines are set, because it can't be predicted)
   - "We'll build your general staff.": build a group of AI agents that have the customer's context, knowledge, and philosophy
     1. Alter ego: explains and works on the person's behalf
     2. Strategist: understands the purpose, finds problems, and proposes strategy
     3. Nagging secretary: manages pending matters and prompts the person to take the necessary actions
5. Other: technical translation, proofreading, technical advisory, lectures, sales of development tools

Note: Decide when to start receiving money from items 2 to 5 after checking the rules of employment at the current job and other conditions.  

## 4. Sales: Shopkeeping and Errand-Running

Leave sales to AI as much as possible.  

1. Shopkeeping (having people come to you)
   - note's service menu and profile
   - Publishing technical articles and philosophy
   - Publishing implementations and PoCs on GitHub (this repository is one of them)
   - PLATON, which replays the process of reasoning (a part of the demo site) → [platon/](platon/), [play on the web](https://takamitsu-ishioka.github.io/survival-strategy/platon/)
   - Handling inquiries through the published Yamada Ghost (concept)
2. Errand-running (going out to them)
   - Find people who have problems from SNS and public information
   - Propose solutions to them directly
   - Turn this activity itself into a tool (ActiveCRM concept)

## 5. The Command Post Is a Collective Leadership of a Human and Ghosts

Break the previously unspoken assumption that "the command post is run by me, a human, alone."  
Ideas never run out. What's lacking is execution and management.  
The command post is a collective leadership made up of a human and multiple Ghosts. The human serves as Chief of the General Staff.  

1. Responsibilities of the human (Chief of the General Staff)
   - Wish
   - Choose
   - Permit
   - Move in physical space
2. Responsibilities of the Ghosts
   - Record, organize, and synthesize ideas
   - Propose and update strategy
   - Manage pending matters and progress
   - Make the next steps concrete
   - Do by itself the work it can do
   - Instruct and remind the human about work only a human can do
   - Do the shopkeeping and the errand-running
3. Principles
   - Final decision-making authority rests with the human as Chief of the General Staff. Still, holding that authority is different from monopolizing the work of the command post
   - Make yourself the first customer. That becomes the proof-of-concept for the Ghost adoption service

## 6. Structure

- [jobs/](jobs/): the former jobs repository (absorbed with its full history on 2026-11-24)
  - [profile/career.md](jobs/profile/career.md): SSoT. Career, skills, and self-promotion
  - [benriya/](jobs/benriya/): Cyber handyman
  - [shikan/](jobs/shikan/): Shikan
  - [sessions/](jobs/sessions/): Conversation logs with AI (Claude Code)
  - [tools/session_sanitize.sh](jobs/tools/session_sanitize.sh): Prepare conversation logs for publication
  - [tools/application_pack_generate.sh](jobs/tools/application_pack_generate.sh): Write an application pack (answers to paste into the form) tailored to a job posting
  - [tools/application_pack_feed.sh](jobs/tools/application_pack_feed.sh): Send the items of an application pack to the clipboard one by one (the human only pastes)
  - [tools/application_rirekisho_build.sh](jobs/tools/application_rirekisho_build.sh): Fill the resume (rirekisho) template with values from _fixed.md and an application pack (only the script reads the personal data)
- [yamada_ghost/](yamada_ghost/): Yamada Ghost
  - [concept.md](yamada_ghost/concept.md): Concept (decided and undecided matters)
  - [sources/](yamada_ghost/sources/): Primary sources for the concept (conversation logs with ChatGPT)
- [service_menu.tsv](service_menu.tsv): List of services and prices. Columns: income source (numbered as in §3), service, price, status
- [exploration_log.jsonl](exploration_log.jsonl): SSoT of the exploration log (one event per line, parent-ID style). §8 is rendered from it
- [tools/](tools/)
  - [chatgpt_share_export.sh](tools/chatgpt_share_export.sh): Extract a conversation as Markdown from a ChatGPT share link
  - [exploration_log_render.sh](tools/exploration_log_render.sh): Render the exploration log as a tree (md) or a list (tsv)
  - [markdown_section_replace.sh](tools/markdown_section_replace.sh): Replace only the part of a Markdown file enclosed in markers

## 7. Scope of Publication

- This repository is public. The repository itself is a "giant self-introduction"
- The following are kept outside git's control
  1. Files and directories beginning with `_`
     - Private strategy notes
     - Redaction rules (`jobs/tools/_redaction_rules.tsv`)
     - Generated files
  2. Application tracking (`jobs/shikan/applications.tsv`)
- It is managed separately from the home repository (home-ide-developer)

## 8. Exploration Log

A record of branches, choices, abandonments, and backtracks. Abandoned branches are kept.  
The tree below is rendered from [exploration_log.jsonl](exploration_log.jsonl) with the following command and is not edited by hand. Node titles are in Japanese.  

`tools/exploration_log_render.sh md < exploration_log.jsonl | tools/markdown_section_replace.sh README.en.md exploration_log`

<!-- exploration_log:begin -->
- **生存戦略: 2027-04 以降も自分の力で食べていく**（探索中）
  - **仕官（就職・業務委託・顧問）**（探索中）
    - **普通の求人への応募（幅優先）。§2 の基本戦略が避けている道も試し、反応を観測する**（探索中）
      - A: 登録不要の求人検索から始め、B: スカウト型サイトを併用する。条件は絶対ではなく、スポット・副業・低賃金の組み合わせも可
      - **応募フォームの手間を軽くする: 応募パック（LLM が求人ごとに答えを書く）＋クリップボード送り（ヒトは貼るだけ）**（探索中）
        - Selenium・ブックマークレットは採らない（GUI を AI・スクリプトが操作しない規則、CAPTCHA・利用規約、サイトごとの保守）。同じフォームへの応募が多いと分かれば再検討
      - **A: 登録不要の求人検索で候補 17 件を集めた（正社員・業務委託・副業）**（探索中）
        - 観測: 登録なしで応募できる経路は、企業の採用ページ（HERP など）にほぼ限られる。求人サイトは会員登録が応募の入口で、A と B の境界は実質ない。候補は jobs/shikan/applications.tsv（git 管理外）
        - **応募先 A（LLM 系の会社、機械学習エンジニア、正社員）に応募する。経歴に LLint を足し、職務経歴書の「機械翻訳 25 年」を「機械翻訳 17 年・構文解析 9 年」に直し、応募パックを作り直した**（完了）
          - 経験年数の弱点（Python・機械学習の仮説検証）を、成果（LLint）で示す。応募先 B（業務委託）は稼働条件（週4日・平日日中）と開始時期が合わない見込みで保留
          - 2026-12-04 完了: 応募した（HERP の企業フォーム）。書類選考の結果待ち
          - **観測: 応募先 A のフォームは決まった欄とファイルの添付だけで、自由記述欄が無かった。手間は文章ではなく、欄の粒度（姓名・学歴の分割、プルダウン）と添付にあった**（探索中）
            - 応募パックの文章（志望動機・自己PR）は使わず、職務経歴書の PDF で伝えた。次に応募パックを作る前に、フォームの欄を先に見る。fixed.md.template は欄の粒度に合わせて分ける
        - **応募先 B（AI ソリューションの会社、AI エンジニア、業務委託）に応募する**（完了）
          - 2026-12-04 完了: 応募した。同じ HERP のフォームが前回の入力済みで出てきたので、同意のチェックと送信だけで済んだ
          - **観測: HERP は 2 社目から入力済みのフォームが出る。応募 1 件の手間は 1 社目の記入に集中し、2 社目以降はほぼ 0**（探索中）
            - 同じ受け付けの仕組み（HERP）を使う求人をまとめて応募すると、1 件あたりの手間が下がる。applications.tsv の HERP の候補は残り 2 件
        - **応募先 C（生成AI の会社、バックオフィス AI エンジニア、業務委託）に応募する**（完了）
          - 2026-12-04 完了: 応募した（会社の採用ページのフォーム）。履歴書の添付が必須だったので、履歴書のテンプレートと差し込みスクリプトを作った
          - **観測: 同じ受け付けの仕組みでも、求人サイト側と会社の採用ページ側でフォームが別。会社側は入力済みにならず、履歴書が必須だった**（探索中）
            - 求人サイト側で「ここからは応募を受け付けない」とある求人は、会社の採用ページ（/v1/<会社>/<求人>）から応募する。履歴書は生成できるようになったので、次からの手間は小さい
          - **観測: 求人の条件は要求であって目的ではない。条件の文言に答えるより、背後の目的を推測して答える方が強い（大前提0 を応募に適用）**（探索中）
            - 例: 「非エンジニアと対話し要件を引き出せる」の背後の目的は「現場に使われ続ける仕組み」と推測し、自己PR をその目的に答える形にした。生成器への組み込みは保留（推測が外れる危険）
        - **応募先 D（AI インテグレーター、正社員）は見送る**（棄却）
          - 原則はプロジェクト先へ出社。報酬も下限未満だが、決め手は出社。求人の歓迎条件・人物像（AI 駆動開発、評価と検証）は合っていた
          - 2026-12-04 棄却: 原則出社は、ほかの条件がよほど良くない限り見送る（conditions.md に追記）
        - **応募先 E（機械翻訳の会社、NLP リサーチャ、正社員）に応募する**（完了）
          - 2026-12-04 完了: 応募した（会社の採用ページのフォーム）。志望動機は機械翻訳の経歴を先に、LLint の法務への応用を後に置いた。リンクに LLint と Ghost を載せた
          - **Ghost の公開リポジトリから現職の業務の情報（課題番号・社内リポジトリ名など）を除く（応募先が見る前に）**（完了）
            - 応募書類に Ghost のリンクを載せたため。履歴の書き換えと force push が要る。案はヒトが確かめてから実行する
            - 2026-12-04 完了: 業務の情報（申し送り・業務の画面・実例の節・用例の課題番号）を除き、履歴を 1 commit にまとめ直して force push した。同僚の実名は架空の名前に置き換えた。もう一方の PC の手元も新しい履歴に揃えた
      - **観測: 求人の必須条件は言語・フレームワークの経験年数（例「Python 3 年以上」）。AI を使いこなす人には能力の指標にならない（ヒトの指摘）**（探索中）
        - 経験年数は能力の低次元射影（大前提 3）。求人票は会社の思想の公開でもあり、欲しい人材ほど離れる逆選択の危険がある。ただし必須欄は人事・エージェントの定型文で、現場は分かっていることもある（推測。ある応募先は福利厚生に Claude Code・Devin）。§2「人事・仲介の選別を正面から通らない」の裏づけ。示唆: 年数の勝負に乗らず成果（LLint など）で示し、立場を一行添える。分かっていない入口で落ちるのは、こちらの篩にもなる。note 記事の種
    - **観測: 求職活動に AI は大いに役立つ。手作業だけなら 1 社目の途中で力尽きていた（本人の実感）**（探索中）
      - 役立ったのは分担の形。ヒトは判断（応募するか・事実の提供・書き方の方向・送信）、AI は求人の要約・照合・下書き・食い違いの指摘、スクリプトは検査・転記・差し込み。力を奪うのは判断の合間の転記と確認で、そこを AI とスクリプトが引き受けた。1 日で 3 社に応募し、1 社は条件を照らして見送った。s4（Ghost 導入サービス）の材料: 求職者向けの「判断はヒト、手順は AI」の応募支援
    - **観測: 求人側の制度設計への怒りを、その都度吐き出せるのが大きい（意外な効用）。怒りがその場で文案・方針・記録に変わる**（探索中）
      - 例: 経験年数への怒り → free_text.md の文案、事前定義の境界への怒り → 「境界の近くにいる者として」の一文、求人側も本当のニーズを知らない → 条件の背後の目的に答える書き方、入退社年月 → 履歴書をプロジェクト単位で書く理由。一人なら怒りは疲れとして溜まる。聞き手がいると燃料になる。s4 の材料
  - **サイバー便利屋**（探索中）
  - **技術・哲学コンサルティング**（探索中）
  - **山田Ghost と Ghost 導入サービス**（探索中）
    - **論理 IDE 構想の PoC（LLint）**（採用） → [参照](https://zenn.dev/kisaburo_y/articles/e5834adf138646)
      - 記事 §8 の比較（LLM 単体 vs LLint）を DJC として行う。.wm（署名付き世界モデル）と --check を Ghost の「軍師」の中身にする
      - 2026-12-03 採用: Ghost 導入サービスの差別化と、店番（動く PoC の公開）を兼ねる
      - **構想の全体（命題レベル・アテンション、ビームサーチ、GUI、.wm の diff/merge）**（棄却）
        - 2026-12-03 棄却: 研究規模。今は採らない（最小構成の結果を見て戻れる）
      - **最小構成: --parse（LLM）・--edit（CUI、人間）・--check（従来アルゴリズム）、保存は JSON Lines**（採用）
        - 2026-12-03 採用: 検査と精錬が同じ道具の上で循環する最小単位
      - **対象領域: ソフトウェアの導入手順**（採用）
        - 2026-12-03 採用: 記事 §8 の提案どおり、小さく比較しやすい領域から
      - **最初の .wm: CLAUDE.md から命題を抽出する**（棄却）
        - 2026-12-03 採用: 自分自身を最初の顧客にする
        - 2026-12-03 棄却: 根（定義と倫理）は導けない一次情報なので、CLAUDE.md から抽出するのではなくヒトが与える
      - **優先順位: 収入源の確保と、山田Ghost の軍師・秘書機能より後**（採用）
        - 2026-12-03 採用: 期日のある収入源を先にする
      - **時間の上限を決め、超えたら止める**（棄却）
        - 2026-12-03 棄却: 自律探索モードなら人間の負担は分岐の選択とバックトラックの判断だけなので、期限の意味が薄い
      - **上限なし。自律探索モードで進める**（採用）
        - 2026-12-03 採用: AI が自律的に進め、人間は分岐の選択とバックトラックの判断だけを行う
      - **最初の .wm: 根（定義と倫理）はヒトが署名して与え、その下を CLAUDE.md から抽出する**（採用）
        - 根は ~/.claude/CLAUDE.md の「根（定義と倫理）」。生きる＝観測・考える・行動のループ、考える＝主観的幸福への道（命題遷移網上の経路）の探索
        - 2026-12-03 採用: 探索モードと倫理を、ユーザーが生きることを AI が手伝う枠組みの公理として定義した
      - **探索ログ自体を LLint の最初の実データにする**（探索中）
        - ノード＝命題、採用・棄却＝遷移の選択。探索ログは命題遷移網上を歩いた跡
      - **PoC の置き場所**（完了）
        - 2026-12-03 完了: 独立リポジトリに決めた
        - **survival-strategy の中に置く**（棄却）
          - 2026-12-03 棄却: 戦略と実装を混ぜることになる（責務を混ぜるな）
        - **独立したローカルリポジトリ ~/projects/llint（リモートなし）**（採用）
          - 2026-12-03 採用: 後から GitHub に出すのも、場所を変えるのも安い
      - **第 1 反復: 最小構成を作って通す**（完了）
        - llint_text_parse.sh（claude -p）・llint_proposition_edit.sh（端末の CUI）・llint_document_check.sh（決定的）。FFmpeg の例で飛躍と足りない前提を検出
        - 2026-12-03 完了: 3 部品が通った。一致判定が弱点だと分かった（apt がコンテナに誤一致、条件を文言に埋め込まれると不一致）
      - **一致判定の改良（分岐点）**（探索中）
        - 現状は文字バイグラムの Jaccard。構想 §4.3 の誤一致が再現した
        - **人間による統合（別名を .wm に足す精錬）**（探索中）
        - **LLM による一致判定（上位候補だけを LLM が判定し、結果をキャッシュ）**（探索中）
        - **埋め込みベクトルによる一致判定（API か ローカルモデル）**（探索中）
        - **命題を 5W1H で構造化し、欄ごとに比べる**（棄却）
          - ユーザーの指示で試した。文のまま比べる場合（text）と並べて比較（DJC）
          - 2026-12-03 探索中: 単純な命題では一致が良くなった（「依存関係の問題が起きない」0.41→1.0）。ただし二つの問題が出た（子を参照）
          - 2026-12-03 棄却: ユーザー判断「5W1H だとイマイチ」。ありふれた欄の値で誤一致し、LLM が条件を 1 命題にまとめて飛躍が見えなくなった
          - **発見: 「who=ユーザー」のような共通の値が一致度を押し上げ、別の命題に誤って一致する**（探索中）
            - apt の文書が w1（FFmpeg を使いたい）に一致した。重み付けは例が 1 つだけでは過学習になる
          - **発見: LLM が「A ならば B」を 1 つの命題にまとめ、A を how/when に入れてしまい、飛躍が検出できなくなった**（探索中）
            - 条件（when）と前提（implies の from）の境界が曖昧。番外「バグは段差に湧く」の例
        - **二層方式: 命題の間は節構造で分け（決定的）、命題の中は句構造の S 式で持つ**（採用）
          - ユーザーが依存構造か句構造かで迷い、二層で句構造（LLM の S 式）から始めると決めた。接続表現 → 関係の型は connectives.tsv
          - 2026-12-03 採用: 条件が別の命題に分かれ、飛躍が見えるようになった。tree 一致で誤一致が消え、正しい一致が強くなった（0.44→1.0 など）。LLM 2 回とも同じ結果
          - **残る課題: 言い換え（apt ≒ パッケージマネージャー）**（完了）
            - tree では誤一致しない代わりに「検査できない」になる。別名の精錬か LLM 判定で埋める
            - 2026-12-03 完了: 名詞の言い換えは命題で埋まった。動詞は子の課題に残す
            - **「別名」という特別な種類を .wm に作る**（棄却）
              - 2026-12-03 棄却: ユーザー判断: カテゴリではなく「aptはパッケージマネージャーだ」という命題を作る（カテゴリは段差）
            - **命題「X は Y だ」から、語の置き換えを推論規則として導く**（採用）
              - 形が合えば必ず置き換え、使った命題を指摘に残す（1 語・1 段）
              - 2026-12-03 採用: apt の文書で、本当の飛躍（w5→w4 の経路なし）と足りない前提（管理者権限）を、根拠付きで指摘できた
            - **残る課題: 動詞の言い換え（入れる ≒ インストールする）**（完了）
              - 「X は Y だ」は名詞向き。述語が一致しないので一致度が 0.4 にとどまる
              - 2026-12-03 完了: embed で解決
              - **埋め込みベクトルで語・命題の近さを測る（手元の多言語 MiniLM、ONNX）**（探索中）
                - Anthropic には埋め込みモデルが無い。PC は 7.9GB 中 81% 使用・GPU なしのため、小さいモデルを手元で。ピーク 685MB
                - **測定: 入れる/インストールする 0.61、文脈付き 0.85、apt/パッケージマネージャー 0.75、apt/コンテナ 0.43、起きる/起きない 0.45、ません/ない 0.99**（完了）
                  - 予想に反して否定は離れた（0.45）。ただし誤一致の apt/コンテナ（0.43）と同じ程度で、しきい値で分けるのは危うい
                  - 2026-12-03 完了: 言い換えは拾える。否定は木から厳密に取る方針を保つ
                - **一致判定 embed: 近さは埋め込み、否定・肯定は木の述語から決定的に比べる（食い違えば 0）**（採用）
                  - しきい値 0.6。誤一致だった apt/コンテナ（0.43）は落ちる
                  - 2026-12-03 採用: 命題 w10 が無くても apt の飛躍と足りない前提を指摘できた（0.74）。w10 があると 0.87 に上がる。否定の歯止めは「依存する」と「依存しない」（埋め込み 0.79）の誤一致を防いだ
                  - **残る課題: 様相（「起きる」と「起きることがある」が 0.98）を厳密に分けるか**（探索中）
          - **残る課題: 分裂文（「〜のは〜ことです」）は述語が「です」になり一致しない**（探索中）
          - **LLM の S 式と構文解析器（GiNZA 等）の結果を比べる（DJC）**（探索中）
            - 構文解析器は大きなモデルの導入が要る
      - **PoC のリポジトリを公開（public）**（完了） → [参照](https://github.com/takamitsu-ishioka/llint)
        - コード・例・照合結果の再現手順
        - 2026-12-03 完了: ユーザー判断で public 公開
      - **試験対象を増やす: note 記事 082（診察待ち）。ヒトの 6 前提を .wm、Claude の回答を文書にする**（探索中） → [参照](https://note.com/kisaburo_y/n/n3b5cb4ece2ff)
        - **長い文書で LLM が括弧を誤る → 段落ごとに渡し、木を 2 段に限る**（採用）
          - 一括では失敗。段落ごと＋入れ子ありでも 1 段落が 3 回失敗。2 段に限ると全段落成功。ffmpeg の結果は変わらず
          - 2026-12-03 採用: 56 命題・8 関係に分けられた
          - **LLM は表で答え、Python が括弧を組む（ヒトの提案: 手順は決定論、判断は非決定論）**（採用） → [参照](https://github.com/takamitsu-ishioka/llint/blob/main/bin/llint_text_tree.py)
            - LLM は clause/phrase/conn/skip の表を返す。表の語をつなぐと本文に一致することを Python が検査し、落ちたら誤りを添えて再試行
            - 2026-12-03 採用: ffmpeg は従来と同じ 2 件の指摘。記事 082 は 11 段落すべて通過（71 命題）。S 式版で起きていた本文に無い語の追加を検査で拒否できる
            - **品詞（ラベル）を捨て、構造は入れ子で表す（ヒトの提案: 助詞相当も品詞も要らない、見える構造は表現する）**（採用） → [参照](https://github.com/takamitsu-ishioka/llint/blob/main/bin/llint_sexpr.py)
              - S 式の形式はヒトが決めた: CAR がシンボルなら非終端 (PHRASE ...)、文字列なら終端 ("語")。LLM は 1 行 1 節で本文を括弧でまとめ、括弧の数え間違いはスクリプトが補修する
              - 2026-12-03 採用: ffmpeg の指摘は変換前と同じ。記事 082 は全段落通過（64 命題・9 関係）。補修が要ったのは 1 行だけ。「情報の欠如と自由の欠如」の全体と要素の違いが入れ子で見える
              - **指示語の指示先を LLM に書かせ、本文にあることを Python が検査する（ヒトの指摘: 指示語の解決は Attention で解決済み）**（採用） → [参照](https://github.com/takamitsu-ishioka/llint/blob/main/bin/llint_text_tree.py)
                - S 式は (REF ("これ") (PHRASE ("検査")))。一致判定は指示先で行う
                - 2026-12-03 採用: 記事 082 で 6 件解決し、どれも妥当。ffmpeg の指摘は変わらず。ただし「これを先に片付けてしまえば」の誤検出は残る（本当の原因は規則 1 が条件節を仮定として扱うこと）
        - **結果: 指摘の多くは LLM の構造の誤り（主従の向きの取り違え）と、前提だけの .wm による「検査できない」**（探索中）
          - tree は 4 命題しか一致せず、embed（0.6）は同じ話題の文が 0.6〜0.7 で誤一致。表に無い接続表現 11 種
        - **分岐点: 「結論が前提から導けるか、前提以外に何を使ったか」を見る規則を足すか**（探索中）
          - **「因が無い果」の多くは常識の欠如。AI が提案した常識を署名なしの .wm にし、規則 unstated_assumption で前提・常識・どこにもつながらない、を分ける**（採用） → [参照](https://github.com/takamitsu-ishioka/llint/blob/main/bin/llint_commonsense_propose.sh)
            - 規則: causes の根 X は X を、implies の根 X は「X ならば Y」を照合（条件は主張ではない）。記事 082 で常識 25 件を Sonnet が提案
            - 2026-12-03 採用: 常識の一覧は有用。署名の有無で強い指摘と弱い指摘を分けられる
            - **結果: causes の根は著者の持ち込み 2 件（d39・d47）を拾えた。implies 側は埋め込みの近さが含意でないため判定できない**（探索中）
              - 「X ならば Y」は話題が同じだけで前提に 0.6〜0.7 で一致する。常識の一覧そのものは有用（c14「対面でしかできない行為がある」は p2 の限界を示す）
              - **causes と implies を supports にまとめ、主張の度合いを conf（連続値）で表す（ヒトの指摘: 両者は矢印の時間軸に対する角度の違いにすぎず、90° の例は現実に無い。カテゴリの本質はウソ）**（採用） → [参照](https://github.com/takamitsu-ishioka/llint/blob/main/bin/llint_document_check.py)
                - 規則 unstated_assumption は c × gap(X) + (1 − c) × gap(X ならば Y) の連続にした。度合いは LLM が節ごとに判断
                - 2026-12-03 採用: 記事 082 で上位 2 件は著者の持ち込み（d44・d52）。LLM は「待ち時間が長いからではありません」の根に 0.0 を付けた。ffmpeg の指摘は変わらず。「X ならば Y」が前提から導けるかは、まだ近さで代用している
                - **README を根（対象・定義・倫理）の順に書き、主張の度合いから話者の確信度を外す（ヒトの提案: 形式体系は対象外と明示、と思う・らしい は論理推論に要らない）**（採用） → [参照](https://github.com/takamitsu-ishioka/llint#1-根)
                  - 2026-12-03 採用: 指示を変えた後も、ぼかし表現が値を少し下げる（らしいので → 0.9、と思う → 0.7〜0.75）。仮定の「もし雨が降れば」は 0.1
                - **命題グラフの再帰構造: 関係も命題であり、ほかの命題に支えられる（ヒトの指摘）。SSoT は表（関係に id、関係が関係を指す）、見え方は S 式**（採用） → [参照](https://github.com/takamitsu-ishioka/llint/blob/main/bin/llint_graph_render.py)
                  - 表で入れ子を表すのは id による参照（隣接リスト）。S 式は木なので共有には参照が要る。規則 unstated_assumption は矢印の支えを根として再帰的に検査
                  - 2026-12-03 採用: 記事 082 で LLM が自分で「実施時間自体は短い」を矢印の支えとして書き、前提以外の仮定として 3 位（0.51）に出た。誤検出 2 例目の見落としが解消。やり直しは 10 回に増えた
                  - **命題と命題グラフを見分ける（ヒトの指摘）。命題 = 終端、命題グラフ = 非終端（型 + 子）、文書 = 根の命題グラフ。検査は命題グラフを引数とする再帰関数**（採用） → [参照](https://github.com/takamitsu-ishioka/llint/blob/main/bin/llint_records.py)
                    - 前の枝の表では「まとまり」を指せず、「A かつ B ならば C」と「A ならば C、B ならば C」が同じ行になった。検査も平たいループで、再帰は表示だけだった（報告での「再帰」は言い過ぎ）。型 and を足し、doc を根の命題グラフにした
                    - 2026-12-03 採用: 既存の例の検査結果は変わらない（矢印の id が r→g になるだけ）。Sonnet は「検査が終わっていて、患者が来院していれば」を AND に、「予約があれば」を単独の条件に書き分けた
      - **応用先の候補: 法務担当者が書いた文書（契約書・意見書・社内規程）の論理チェック**（探索中）
        - きっかけ: 法務分野の LLM 研究の求人を読んだ本人の発想。法務の文書は定義・前提・条件・結論が明示され、飛躍・足りない前提・定義の揺れ・条項間の矛盾が現れやすい。指摘を確信度付きの問いとして出し、判断を担当者に残す形は法務の責任分担に合う。「違憲状態」のような二値の間に足された区分（段差）の扱いの一貫性も検査対象になる。今の対象領域（ソフトウェアの導入手順）の次の候補。未着手
  - **その他の収益源**（探索中）
  - **営業: 店番と御用聞き**（探索中）
  - **司令塔のあり方**（探索中）
    - **司令塔を Ghost に任せる**（棄却）
      - 2026-12-02 棄却: 参謀総長をヒトが務める形に修正した
    - **司令塔は、ヒトと Ghost たちの集団指導体制。参謀総長はヒト**（採用）
      - 2026-12-02 採用: 最終決定権を持つことと、司令塔の仕事を独占することは別
    - **探索ログの SSoT の形式**（完了）
      - 2026-12-03 完了: JSON Lines に決めた
      - **入れ子の JSON**（棄却）
        - 2026-12-03 棄却: 追記で途中に差し込む必要があり、git の差分が読みにくい
      - **S 式**（棄却）
        - 2026-12-03 棄却: 木には自然だが、自前のパーサーが要る。手編集より追記とバックトラックが中心なので合わない
      - **JSON Lines（1 行 1 イベント、親 ID 方式）。README はそこから描き出す**（採用）
        - 2026-12-03 採用: 追記が 1 行、差分が 1 行、バックトラックも出来事として残る。LLint の保存形式とも揃う
    - **AWS の「要対応」通知を imc（毎朝の集約と要対応通知）に流し込み、見落としを防ぐ（未着手の候補）**（探索中）
      - きっかけ: starship.jp の API が止まっていた。DB_HOST が旧 Aurora クラスターの名前のままで、名前が消えていた。AWS の要対応通知を見落としたことが原因という仮説（未検証。Health Dashboard のイベントログと CloudTrail で確かめられる）。README §5 の「口煩い秘書」の実例になる
<!-- exploration_log:end -->
