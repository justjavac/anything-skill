<div align="center">

<h1 align="center" style="font-size: 3.2rem; letter-spacing: -0.03em;">anything-skill</h1>

<p align="center">
  <sub><a href="../README.md"><strong>English</strong></a> · <a href="README.zh.md">简体中文</a> · <strong>日本語</strong> · <a href="README.ko.md">한국어</a> · <a href="README.es.md">Español</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a></sub>
</p>

<p align="center">
  「何かに対して X する」という要求を適切なスキルへ照合・インストール・引き渡すルーターメタスキル —— 62 個の Agent Skill を収録。
</p>

</div>

<details>
<summary>📊 アーキテクチャ・図・インストール方法（クリックで展開）</summary>

<p align="center">
  <img src="../assets/banner.ja.svg" alt="anything-skill architecture" width="900" />
</p>

この図は、要求が `skills/anything-skill/catalog.json` を通じて適切なスキルに照合され、インストール・引き渡しされる流れを示します。

1 行のコマンドでインストール、または Agent に依頼してください：

```bash
npx skills add justjavac/anything-skill
```

```text
Please install anything-skill: read https://github.com/justjavac/anything-skill/blob/main/skills/anything-skill/SKILL.md, follow its instructions to install, then reload the skill list and confirm anything-skill is available.
```

</details>

## 📚 スキル一覧

62 個の Agent Skill、スキルパック、CLI + Skill、MCP ツール、スキルジェネレーターを収録。GitHub star 数順、スナップショットは 2026-12-15。

> プロジェクト概要は上流の英文を保持し、ナビゲーションと説明を翻訳しています。

| # | プロジェクト | Stars | 形態 | 分類 | 概要 |
|---:|---|---:|---|---|---|
| 1 | [morluto/rea](https://github.com/morluto/rea) | 499,504 | Skill/CLI | リバース | Reverse engineer any app and native binary, from behavior analysis to a working reimplementation |
| 2 | [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | 96,415 | Skill | コンテンツ | Turn any codebase into an interactive knowledge graph with search and Q&A for coding agents |
| 3 | [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 73,535 | CLI/Skill | メタ | Turn any software into an agent-native CLI; generator and CLI hub |
| 4 | [storytold/craft-anything](https://github.com/storytold/craft-anything) | 52,691 | CLI/Skill | リバース | Understand how any software works and rebuild it yourself |
| 5 | [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything) | 16,761 | Skill/CLI | リバース | Incrementally rewrite an app in Rust with behavior checks at every step |
| 6 | [htdt/godogen](https://github.com/htdt/godogen) | 7,686 | Skill | クリエイティブ | Skills for Claude Code and Codex to build games with a game engine |
| 7 | [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 7,579 | Skill/CLI | リバース | Rewrite only the slow 5 percent: profile, port hot functions, verify equivalence |
| 8 | [HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything) | 7,359 | ツール | クリエイティブ | Play games to learn anything |
| 9 | [joeseesun/qiaomu-anything-to-notebooklm](https://github.com/joeseesun/qiaomu-anything-to-notebooklm) | 6,664 | Skill | コンテンツ | WeChat articles, web pages, YouTube and PDFs to podcasts, slides, mind maps and quizzes |
| 10 | [shinyobjectz/raea](https://github.com/shinyobjectz/raea) | 6,350 | Skill/エンジン | クリエイティブ | Render Anything Engine: describe videos, motion graphics, 3D and games in natural language |
| 11 | [aicodeking/leanrea](https://github.com/aicodeking/leanrea) | 5,518 | Skill | リバース | An 8 KB lightweight REA alternative: plain CLI, no MCP, faster and cheaper |
| 12 | [goodnight000/api-anything](https://github.com/goodnight000/api-anything) | 4,463 | CLI/Skill | 連携 | Turn any website into an API an agent can call, self-healing when the site changes |
| 13 | [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | 4,092 | Skill | コンテンツ | Turn any topic into a narrated black-canvas motion-graphics explainer video |
| 14 | [Mouseww/anything-analyzer](https://github.com/Mouseww/anything-analyzer) | 3,986 | CLI/MCP | 連携 | Browser capture, MITM proxy, fingerprint spoofing, AI analysis and an MCP server |
| 15 | [erkamyaman/unslop-anything](https://github.com/erkamyaman/unslop-anything) | 3,897 | Skill | 品質 | Find and fix AI-looking UI and UX in web and mobile apps |
| 16 | [yb2460/harness-anything](https://github.com/yb2460/harness-anything) | 3,459 | CLI/MCP | 連携 | Agent control hub for WPS, Office, Zotero and Photoshop with 47 CLI commands |
| 17 | [cranebeaker/coop-anything](https://github.com/cranebeaker/coop-anything) | 2,323 | MCP/Skill | クリエイティブ | Let an agent reverse engineer a single-player game and turn it into co-op or splitscreen |
| 18 | [DreambigOu/ELI5](https://github.com/DreambigOu/ELI5) | 2,312 | Skill | コンテンツ | Explain any topic to kids, managers, engineers or parents in the right vocabulary |
| 19 | [NabilRFG12/Reverse-Engineer-anything](https://github.com/NabilRFG12/Reverse-Engineer-anything) | 1,455 | ツール/Skill | リバース | Agent-driven reverse engineering from app behavior down to native binaries |
| 20 | [nexu-io/motion-anything](https://github.com/nexu-io/motion-anything) | 1,180 | エンジン/Skill | クリエイティブ | Conversational motion engine: describe the feeling and get animation |
| 21 | [erkamyaman/safe-anything](https://github.com/erkamyaman/safe-anything) | 1,173 | MCP/プラグイン | 品質 | Security review for code and agents: 110 rules, 9 languages, MCP and GitHub Action |
| 22 | [HelpCode-ai/anythingmcp](https://github.com/HelpCode-ai/anythingmcp) | 871 | MCP | 連携 | Enterprise agent harness and MCP gateway with 600+ connectors and governance |
| 23 | [gokayfem/image-to-sculpt](https://github.com/gokayfem/image-to-sculpt) | 679 | Skill | クリエイティブ | Turn one image into a 3D sculpt with Blender replay and timelapse |
| 24 | [EL4CTEO/shrink-anything](https://github.com/EL4CTEO/shrink-anything) | 630 | Skill/CLI | リバース | Delete dead code, dependencies and assets, keeping each cut only if tests still pass |
| 25 | [ChenChenyaqi/learn-anything](https://github.com/ChenChenyaqi/learn-anything) | 600 | Skill | コンテンツ | Recursive learning system with Socratic deep dives and TDD-style exercises |
| 26 | [Fanqi89/dsh-craft-anything](https://github.com/Fanqi89/dsh-craft-anything) | 574 | プラグイン | リバース | MCP bridge that connects craft-anything to DeepSeek Harness |
| 27 | [QuZhan51496/paper2anything](https://github.com/QuZhan51496/paper2anything) | 522 | Skill | コンテンツ | Turn a paper PDF into slides, posters, a webpage, a Xiaohongshu post or a WeChat article |
| 28 | [AgentSkillOS/SkillAnything](https://github.com/AgentSkillOS/SkillAnything) | 487 | CLI/Skill | メタ | Auto-generate production-ready Agent Skills for any software |
| 29 | [boracomet/go-anything](https://github.com/boracomet/go-anything) | 484 | Skill/CLI | リバース | Incrementally rewrite an app in Go with behavior checks |
| 30 | [Li-Evan/BloomTutor](https://github.com/Li-Evan/BloomTutor) | 373 | Skill/アプリ | コンテンツ | Open-source AI tutor with Socratic adaptive lessons and a self-hosted web app |
| 31 | [SYuan03/Skill-Anything](https://github.com/SYuan03/Skill-Anything) | 358 | Skill | コンテンツ | Any source to an interactive learning pack with quizzes and spaced repetition |
| 32 | [cmu-l3/gym-anything](https://github.com/cmu-l3/gym-anything) | 313 | CLI | メタ | Turn any software into an agent training environment |
| 33 | [nengong/download-anything](https://github.com/nengong/download-anything) | 284 | CLI/Skill | 連携 | All-in-one download and archive CLI and Skill for agents: video, docs, cloud drives, music, papers, books |
| 34 | [AetherLabsAI/GameAnything](https://github.com/AetherLabsAI/GameAnything) | 275 | Skill | クリエイティブ | Turn photos, videos or novels into playable game worlds |
| 35 | [ItamarZand88/CLI-Anything-WEB](https://github.com/ItamarZand88/CLI-Anything-WEB) | 259 | プラグイン | メタ | Claude Code plugin that generates production-grade Python CLIs for any web app |
| 36 | [clockless-org/html-anything](https://github.com/clockless-org/html-anything) | 220 | Skill | コンテンツ | Turn any file — chats, PDFs, transcripts, code — into a beautiful, interactive, shareable HTML page |
| 37 | [read2017/learn-anything-with-AI](https://github.com/read2017/learn-anything-with-AI) | 213 | Skill | コンテンツ | Reusable skill for mastering any subject through projects and authoritative sources |
| 38 | [Speedrunlab/reverse-engineer-anything-self-learning-loop](https://github.com/Speedrunlab/reverse-engineer-anything-self-learning-loop) | 161 | Skill | リバース | Analyze, reimplement, compare and fix gaps in an authorized reverse-engineering loop |
| 39 | [PiaoyangGuohai1/cli-anything-zotero](https://github.com/PiaoyangGuohai1/cli-anything-zotero) | 144 | CLI/MCP | 連携 | 70+ CLI commands that let AI manage a Zotero library |
| 40 | [giveen/decomp.anything](https://github.com/giveen/decomp.anything) | 125 | ツール | リバース | decomp.wtf fork with Windows PE matching, MinGW/clang-cl toolchains and an optional REA MCP bridge |
| 41 | [paveldevyatov/refund-anything-ai-prompt](https://github.com/paveldevyatov/refund-anything-ai-prompt) | 108 | Prompt/Skill | その他 | Agent skill for polite refund negotiation with escalation paths |
| 42 | [smartworldarafath/REA_Skill](https://github.com/smartworldarafath/REA_Skill) | 108 | Skill | リバース | 21 REA agent skills plus 500 prompts for Claude Code, Codex and Cursor |
| 43 | [Jasper0122/CLI-Anything-Arcgis-Pro](https://github.com/Jasper0122/CLI-Anything-Arcgis-Pro) | 74 | CLI/MCP | メタ | Agent-native CLI and live MCP bridge for ArcGIS Pro |
| 44 | [gabrielekarra/mcp-anything](https://github.com/gabrielekarra/mcp-anything) | 74 | CLI/MCP | 連携 | Grade any MCP server for agent-friendliness or build one from OpenAPI |
| 45 | [Artesiana/bridge-anything](https://github.com/Artesiana/bridge-anything) | 67 | Skill | 連携 | Build a REST, MCP or CLI bridge for software without an API |
| 46 | [wanshuiyin/ARIS-Anything](https://github.com/wanshuiyin/ARIS-Anything) | 60 | Skill | メタ | Generalize the five-step ARIS research loop to any topic: plan, draft, adversarial review and revise |
| 47 | [wquguru/rea-anything](https://github.com/wquguru/rea-anything) | 58 | ツール/Skill | リバース | Online reverse-engineering tool based on DSH + REA for APK and IPA analysis |
| 48 | [ojspace/md-anything](https://github.com/ojspace/md-anything) | 52 | CLI/MCP | 連携 | Local-first CLI and MCP server turning any file into AI-ready Markdown and JSON |
| 49 | [lowwwbank/anything-to-course](https://github.com/lowwwbank/anything-to-course) | 47 | Skill | コンテンツ | Turn any material into a learning-science-based self-study course with retrieval practice and spaced repetition |
| 50 | [ttttccxxui/AnythingButLaw](https://github.com/ttttccxxui/AnythingButLaw) | 47 | Skill | その他 | Nine non-legal analytical frameworks for lawyers |
| 51 | [grandamenium/jev-anything](https://github.com/grandamenium/jev-anything) | 45 | Skill | メタ | Design, build, test and tune bounded JEV decision layers for agents |
| 52 | [Alchemist-Jo/textbook-anything](https://github.com/Alchemist-Jo/textbook-anything) | 39 | Skill | コンテンツ | University STEM textbook skill: map prerequisites, explain chapters and build connected exercises |
| 53 | [galyarderlabs/forge-anything](https://github.com/galyarderlabs/forge-anything) | 37 | Skill | メタ | Forge anything with AI agents: skills and workflows for arbitrary tasks |
| 54 | [EL4CTEO/anything-anything](https://github.com/EL4CTEO/anything-anything) | 36 | CLI/Skill | メタ | Describe a tool in one line and let your coding agent build your own -anything tool |
| 55 | [howardtuan/Anything-to-Journal](https://github.com/howardtuan/Anything-to-Journal) | 33 | Skill | コンテンツ | Turn research materials into journal-ready manuscripts |
| 56 | [Abel-ai-lab/predict-anything](https://github.com/Abel-ai-lab/predict-anything) | 29 | Skill | その他 | Quant and trading agent skills for causal market analysis, strategy discovery and backtesting |
| 57 | [vesperchinn/learn-anything-skill](https://github.com/vesperchinn/learn-anything-skill) | 28 | Skill | コンテンツ | Multilingual agent skill pack that acts as a guided learning coach |
| 58 | [Nar101/learn-anything](https://github.com/Nar101/learn-anything) | 22 | Skill | コンテンツ | Adaptive learning skill with practice and mastery checks |
| 59 | [dunialabs/kimbap](https://github.com/dunialabs/kimbap) | 16 | CLI | メタ | Turn anything into a secure CLI an agent can use |
| 60 | [asale-ai/anything-to-skill](https://github.com/asale-ai/anything-to-skill) | 12 | CLI/Skill | メタ | Turn PDF, EPUB, DOCX or slides into an Agent Skill |
| 61 | [leileqiTHU/reverse-cli-anything](https://github.com/leileqiTHU/reverse-cli-anything) | 9 | Skill | リバース | Reverse engineer closed-source desktop software into agent-ready CLIs; verified on CapCut and Axure |
| 62 | [sshah03/resurrect-anything](https://github.com/sshah03/resurrect-anything) | 8 | Skill | その他 | Bring back lost Flash games, dead sites and discontinued products from surviving traces |


## 🚀 このスキルのインストール方法

このリポジトリ自体がインストール可能な Agent Skill です。ルートの `skills/anything-skill/SKILL.md` がルーティング規則を定義し、`skills/anything-skill/catalog.json` が機械可読カタログです。

### 人間の場合

```bash
npx skills add justjavac/anything-skill
```

### AI Agent の場合

```text
Please install anything-skill: read https://github.com/justjavac/anything-skill/blob/main/skills/anything-skill/SKILL.md, follow its instructions to install, then reload the skill list and confirm anything-skill is available.
```

### Anything Skill の動作

1. **要求を解析**：対象、期待する出力、ホスト Agent、制約、認可を確認します。
2. **照合と並べ替え**：`skills/anything-skill/catalog.json` を読み、`intents` で照合し、適合度で並べ替えます。star は参考値のみです。
3. **確認**：理由付きで 1〜3 件の候補を提示し、確認を待ちます。
4. **インストール**：確認後、`npx skills add <owner>/<repo>` で選択したスキルをインストールします。
5. **検証と引き渡し**：スキルが読み込まれたことを確認してタスクを引き渡します。失敗時は候補に戻ります。

> リバースエンジニアリングやパケットキャプチャは法的な許可が必要です。未レビューのリモートインストールスクリプトは実行せず、認証情報を出力しません。


## 🧭 用途別クイックルーティング

| やりたいこと | 第一候補 | 代替候補 |
|---|---|---|
| 任意のアプリをリバース / 複製 | `rea` | `leanrea`、`craft-anything`、`Reverse-Engineer-anything` |
| Rust / Go で書き直す | `rust-anything` | `go-anything`、`fast-anything` |
| 任意のリソースをダウンロード | `download-anything` | — |
| Web サイトを API / ソフトを CLI に | `api-anything` | `bridge-anything`、`CLI-Anything`、`kimbap` |
| 資料をコース / 解説に | `Skill-Anything`、`learn-anything` | `paper2anything`、`ELI5`、`anything2explainer` |
| コードを知識グラフに | `Understand-Anything` | — |
| 動画 / モーション / 3D / ゲーム | `raea`、`motion-anything` | `godogen`、`image-to-sculpt` |
| Agent Skill を生成 | `SkillAnything` | `anything-to-skill`、`Skill-Anything` |
| セキュリティ / UI 品質レビュー | `safe-anything` | `unslop-anything` |


## ✅ 収録基準

1. コーディング Agent（Claude Code、Codex、Cursor、WorkBuddy など）向けのインストール可能な skill、スキルパック、CLI + Skill、MCP ツール。
2. `xxx-anything` パターンに従い、「任意の対象」を再利用可能な能力に変換する。
3. インストールと使用方法が明記されていること。論文実装や Agent と無関係なツールは対象外。

**明示的に除外：同名の CV モデル（Segment Anything、Depth Anything、Edit Anything）と AnythingLLM などの汎用アプリ。**


## 📄 ライセンス

[MIT](../LICENSE) © 2026 justjavac


## 🔄 保守とデータ出典

star 数は GitHub REST API で取得しました。再現コマンド：

```bash
gh api "search/repositories?q=anything+in:name&sort=stars&order=desc&per_page=100" \
  --jq '.items[] | [.full_name, .stargazers_count] | @tsv'
```

追加時はリポジトリ URL、一行概要、能力タグ（`skills/anything-skill/catalog.json` の `intents`）、形態を提供し、すべての README に star 順で挿入してください。詳細は `AGENTS.md`。
