<div align="center">

<h1 align="center" style="font-size: 3.2rem; letter-spacing: -0.03em;">anything-skill</h1>

<p align="center">
  <sub><a href="../README.md"><strong>English</strong></a> · <a href="README.zh.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <strong>한국어</strong> · <a href="README.es.md">Español</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a></sub>
</p>

<p align="center">
  "무엇이든 X하기" 요청을 올바른 스킬로 매칭·설치·인계하는 라우터 메타 스킬 — 62개 Agent Skill 수록.
</p>

</div>

<details>
<summary>📊 아키텍처, 다이어그램 및 설치 방법 (클릭하여 펼치기)</summary>

<p align="center">
  <img src="../assets/banner.ko.svg" alt="anything-skill architecture" width="900" />
</p>

이 다이어그램은 요청이 `skills/anything-skill/catalog.json`을 통해 적합한 스킬로 매칭되어 설치 및 인계되는 흐름을 보여줍니다.

한 줄 명령으로 설치하거나 Agent에게 요청하세요:

```bash
npx skills add justjavac/anything-skill
```

```text
Please install anything-skill: read https://github.com/justjavac/anything-skill/blob/main/skills/anything-skill/SKILL.md, follow its instructions to install, then reload the skill list and confirm anything-skill is available.
```

</details>

## 📚 스킬 목록

Agent Skill, 스킬 팩, CLI + Skill, MCP 도구, 스킬 생성기를 포함한 62개 프로젝트. GitHub star 순, 스냅샷 2026-12-15.

> 프로젝트 요약은 상류 영문을 유지하고, 탐색과 설명만 현지화했습니다.

| # | 프로젝트 | Stars | 형태 | 분류 | 요약 |
|---:|---|---:|---|---|---|
| 1 | [morluto/rea](https://github.com/morluto/rea) | 499,504 | Skill/CLI | 리버스 | Reverse engineer any app and native binary, from behavior analysis to a working reimplementation |
| 2 | [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | 96,415 | Skill | 콘텐츠 | Turn any codebase into an interactive knowledge graph with search and Q&A for coding agents |
| 3 | [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 73,535 | CLI/Skill | 메타 | Turn any software into an agent-native CLI; generator and CLI hub |
| 4 | [storytold/craft-anything](https://github.com/storytold/craft-anything) | 52,691 | CLI/Skill | 리버스 | Understand how any software works and rebuild it yourself |
| 5 | [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything) | 16,761 | Skill/CLI | 리버스 | Incrementally rewrite an app in Rust with behavior checks at every step |
| 6 | [htdt/godogen](https://github.com/htdt/godogen) | 7,686 | Skill | 창작 | Skills for Claude Code and Codex to build games with a game engine |
| 7 | [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 7,579 | Skill/CLI | 리버스 | Rewrite only the slow 5 percent: profile, port hot functions, verify equivalence |
| 8 | [HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything) | 7,359 | 도구 | 창작 | Play games to learn anything |
| 9 | [joeseesun/qiaomu-anything-to-notebooklm](https://github.com/joeseesun/qiaomu-anything-to-notebooklm) | 6,664 | Skill | 콘텐츠 | WeChat articles, web pages, YouTube and PDFs to podcasts, slides, mind maps and quizzes |
| 10 | [shinyobjectz/raea](https://github.com/shinyobjectz/raea) | 6,350 | Skill/엔진 | 창작 | Render Anything Engine: describe videos, motion graphics, 3D and games in natural language |
| 11 | [aicodeking/leanrea](https://github.com/aicodeking/leanrea) | 5,518 | Skill | 리버스 | An 8 KB lightweight REA alternative: plain CLI, no MCP, faster and cheaper |
| 12 | [goodnight000/api-anything](https://github.com/goodnight000/api-anything) | 4,463 | CLI/Skill | 통합 | Turn any website into an API an agent can call, self-healing when the site changes |
| 13 | [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | 4,092 | Skill | 콘텐츠 | Turn any topic into a narrated black-canvas motion-graphics explainer video |
| 14 | [Mouseww/anything-analyzer](https://github.com/Mouseww/anything-analyzer) | 3,986 | CLI/MCP | 통합 | Browser capture, MITM proxy, fingerprint spoofing, AI analysis and an MCP server |
| 15 | [erkamyaman/unslop-anything](https://github.com/erkamyaman/unslop-anything) | 3,897 | Skill | 품질 | Find and fix AI-looking UI and UX in web and mobile apps |
| 16 | [yb2460/harness-anything](https://github.com/yb2460/harness-anything) | 3,459 | CLI/MCP | 통합 | Agent control hub for WPS, Office, Zotero and Photoshop with 47 CLI commands |
| 17 | [cranebeaker/coop-anything](https://github.com/cranebeaker/coop-anything) | 2,323 | MCP/Skill | 창작 | Let an agent reverse engineer a single-player game and turn it into co-op or splitscreen |
| 18 | [DreambigOu/ELI5](https://github.com/DreambigOu/ELI5) | 2,312 | Skill | 콘텐츠 | Explain any topic to kids, managers, engineers or parents in the right vocabulary |
| 19 | [NabilRFG12/Reverse-Engineer-anything](https://github.com/NabilRFG12/Reverse-Engineer-anything) | 1,455 | 도구/Skill | 리버스 | Agent-driven reverse engineering from app behavior down to native binaries |
| 20 | [nexu-io/motion-anything](https://github.com/nexu-io/motion-anything) | 1,180 | 엔진/Skill | 창작 | Conversational motion engine: describe the feeling and get animation |
| 21 | [erkamyaman/safe-anything](https://github.com/erkamyaman/safe-anything) | 1,173 | MCP/플러그인 | 품질 | Security review for code and agents: 110 rules, 9 languages, MCP and GitHub Action |
| 22 | [HelpCode-ai/anythingmcp](https://github.com/HelpCode-ai/anythingmcp) | 871 | MCP | 통합 | Enterprise agent harness and MCP gateway with 600+ connectors and governance |
| 23 | [gokayfem/image-to-sculpt](https://github.com/gokayfem/image-to-sculpt) | 679 | Skill | 창작 | Turn one image into a 3D sculpt with Blender replay and timelapse |
| 24 | [EL4CTEO/shrink-anything](https://github.com/EL4CTEO/shrink-anything) | 630 | Skill/CLI | 리버스 | Delete dead code, dependencies and assets, keeping each cut only if tests still pass |
| 25 | [ChenChenyaqi/learn-anything](https://github.com/ChenChenyaqi/learn-anything) | 600 | Skill | 콘텐츠 | Recursive learning system with Socratic deep dives and TDD-style exercises |
| 26 | [Fanqi89/dsh-craft-anything](https://github.com/Fanqi89/dsh-craft-anything) | 574 | 플러그인 | 리버스 | MCP bridge that connects craft-anything to DeepSeek Harness |
| 27 | [QuZhan51496/paper2anything](https://github.com/QuZhan51496/paper2anything) | 522 | Skill | 콘텐츠 | Turn a paper PDF into slides, posters, a webpage, a Xiaohongshu post or a WeChat article |
| 28 | [AgentSkillOS/SkillAnything](https://github.com/AgentSkillOS/SkillAnything) | 487 | CLI/Skill | 메타 | Auto-generate production-ready Agent Skills for any software |
| 29 | [boracomet/go-anything](https://github.com/boracomet/go-anything) | 484 | Skill/CLI | 리버스 | Incrementally rewrite an app in Go with behavior checks |
| 30 | [Li-Evan/BloomTutor](https://github.com/Li-Evan/BloomTutor) | 373 | Skill/앱 | 콘텐츠 | Open-source AI tutor with Socratic adaptive lessons and a self-hosted web app |
| 31 | [SYuan03/Skill-Anything](https://github.com/SYuan03/Skill-Anything) | 358 | Skill | 콘텐츠 | Any source to an interactive learning pack with quizzes and spaced repetition |
| 32 | [cmu-l3/gym-anything](https://github.com/cmu-l3/gym-anything) | 313 | CLI | 메타 | Turn any software into an agent training environment |
| 33 | [nengong/download-anything](https://github.com/nengong/download-anything) | 284 | CLI/Skill | 통합 | All-in-one download and archive CLI and Skill for agents: video, docs, cloud drives, music, papers, books |
| 34 | [AetherLabsAI/GameAnything](https://github.com/AetherLabsAI/GameAnything) | 275 | Skill | 창작 | Turn photos, videos or novels into playable game worlds |
| 35 | [ItamarZand88/CLI-Anything-WEB](https://github.com/ItamarZand88/CLI-Anything-WEB) | 259 | 플러그인 | 메타 | Claude Code plugin that generates production-grade Python CLIs for any web app |
| 36 | [clockless-org/html-anything](https://github.com/clockless-org/html-anything) | 220 | Skill | 콘텐츠 | Turn any file — chats, PDFs, transcripts, code — into a beautiful, interactive, shareable HTML page |
| 37 | [read2017/learn-anything-with-AI](https://github.com/read2017/learn-anything-with-AI) | 213 | Skill | 콘텐츠 | Reusable skill for mastering any subject through projects and authoritative sources |
| 38 | [Speedrunlab/reverse-engineer-anything-self-learning-loop](https://github.com/Speedrunlab/reverse-engineer-anything-self-learning-loop) | 161 | Skill | 리버스 | Analyze, reimplement, compare and fix gaps in an authorized reverse-engineering loop |
| 39 | [PiaoyangGuohai1/cli-anything-zotero](https://github.com/PiaoyangGuohai1/cli-anything-zotero) | 144 | CLI/MCP | 통합 | 70+ CLI commands that let AI manage a Zotero library |
| 40 | [giveen/decomp.anything](https://github.com/giveen/decomp.anything) | 125 | 도구 | 리버스 | decomp.wtf fork with Windows PE matching, MinGW/clang-cl toolchains and an optional REA MCP bridge |
| 41 | [paveldevyatov/refund-anything-ai-prompt](https://github.com/paveldevyatov/refund-anything-ai-prompt) | 108 | Prompt/Skill | 기타 | Agent skill for polite refund negotiation with escalation paths |
| 42 | [smartworldarafath/REA_Skill](https://github.com/smartworldarafath/REA_Skill) | 108 | Skill | 리버스 | 21 REA agent skills plus 500 prompts for Claude Code, Codex and Cursor |
| 43 | [Jasper0122/CLI-Anything-Arcgis-Pro](https://github.com/Jasper0122/CLI-Anything-Arcgis-Pro) | 74 | CLI/MCP | 메타 | Agent-native CLI and live MCP bridge for ArcGIS Pro |
| 44 | [gabrielekarra/mcp-anything](https://github.com/gabrielekarra/mcp-anything) | 74 | CLI/MCP | 통합 | Grade any MCP server for agent-friendliness or build one from OpenAPI |
| 45 | [Artesiana/bridge-anything](https://github.com/Artesiana/bridge-anything) | 67 | Skill | 통합 | Build a REST, MCP or CLI bridge for software without an API |
| 46 | [wanshuiyin/ARIS-Anything](https://github.com/wanshuiyin/ARIS-Anything) | 60 | Skill | 메타 | Generalize the five-step ARIS research loop to any topic: plan, draft, adversarial review and revise |
| 47 | [wquguru/rea-anything](https://github.com/wquguru/rea-anything) | 58 | 도구/Skill | 리버스 | Online reverse-engineering tool based on DSH + REA for APK and IPA analysis |
| 48 | [ojspace/md-anything](https://github.com/ojspace/md-anything) | 52 | CLI/MCP | 통합 | Local-first CLI and MCP server turning any file into AI-ready Markdown and JSON |
| 49 | [lowwwbank/anything-to-course](https://github.com/lowwwbank/anything-to-course) | 47 | Skill | 콘텐츠 | Turn any material into a learning-science-based self-study course with retrieval practice and spaced repetition |
| 50 | [ttttccxxui/AnythingButLaw](https://github.com/ttttccxxui/AnythingButLaw) | 47 | Skill | 기타 | Nine non-legal analytical frameworks for lawyers |
| 51 | [grandamenium/jev-anything](https://github.com/grandamenium/jev-anything) | 45 | Skill | 메타 | Design, build, test and tune bounded JEV decision layers for agents |
| 52 | [Alchemist-Jo/textbook-anything](https://github.com/Alchemist-Jo/textbook-anything) | 39 | Skill | 콘텐츠 | University STEM textbook skill: map prerequisites, explain chapters and build connected exercises |
| 53 | [galyarderlabs/forge-anything](https://github.com/galyarderlabs/forge-anything) | 37 | Skill | 메타 | Forge anything with AI agents: skills and workflows for arbitrary tasks |
| 54 | [EL4CTEO/anything-anything](https://github.com/EL4CTEO/anything-anything) | 36 | CLI/Skill | 메타 | Describe a tool in one line and let your coding agent build your own -anything tool |
| 55 | [howardtuan/Anything-to-Journal](https://github.com/howardtuan/Anything-to-Journal) | 33 | Skill | 콘텐츠 | Turn research materials into journal-ready manuscripts |
| 56 | [Abel-ai-lab/predict-anything](https://github.com/Abel-ai-lab/predict-anything) | 29 | Skill | 기타 | Quant and trading agent skills for causal market analysis, strategy discovery and backtesting |
| 57 | [vesperchinn/learn-anything-skill](https://github.com/vesperchinn/learn-anything-skill) | 28 | Skill | 콘텐츠 | Multilingual agent skill pack that acts as a guided learning coach |
| 58 | [Nar101/learn-anything](https://github.com/Nar101/learn-anything) | 22 | Skill | 콘텐츠 | Adaptive learning skill with practice and mastery checks |
| 59 | [dunialabs/kimbap](https://github.com/dunialabs/kimbap) | 16 | CLI | 메타 | Turn anything into a secure CLI an agent can use |
| 60 | [asale-ai/anything-to-skill](https://github.com/asale-ai/anything-to-skill) | 12 | CLI/Skill | 메타 | Turn PDF, EPUB, DOCX or slides into an Agent Skill |
| 61 | [leileqiTHU/reverse-cli-anything](https://github.com/leileqiTHU/reverse-cli-anything) | 9 | Skill | 리버스 | Reverse engineer closed-source desktop software into agent-ready CLIs; verified on CapCut and Axure |
| 62 | [sshah03/resurrect-anything](https://github.com/sshah03/resurrect-anything) | 8 | Skill | 기타 | Bring back lost Flash games, dead sites and discontinued products from surviving traces |


## 🚀 이 스킬 설치 방법

이 저장소 자체가 설치 가능한 Agent Skill입니다. 루트의 `skills/anything-skill/SKILL.md`가 라우팅 규칙을 정의하고 `skills/anything-skill/catalog.json`이 기계 판독 카탈로그입니다.

### 사용자가-human 경우

```bash
npx skills add justjavac/anything-skill
```

### AI Agent인 경우

```text
Please install anything-skill: read https://github.com/justjavac/anything-skill/blob/main/skills/anything-skill/SKILL.md, follow its instructions to install, then reload the skill list and confirm anything-skill is available.
```

### Anything Skill 동작 방식

1. **요청 분석**: 대상, 원하는 결과, 호스트 Agent, 제약, 권한을 확인합니다.
2. **매칭 및 정렬**: `skills/anything-skill/catalog.json`을 읽고 `intents`로 매칭한 뒤 적합도순으로 정렬합니다. star는 참고 신호일 뿐입니다.
3. **확인**: 이유와 함께 후보 1~3개를 제시하고 확인을 기다립니다.
4. **설치**: 확인 후 `npx skills add <owner>/<repo>`로 선택한 스킬을 설치합니다.
5. **검증 및 인계**: 스킬이 로드되었는지 확인한 뒤 작업을 인계합니다. 실패하면 후보로 돌아갑니다.

> 리버스 엔지니어링과 패킷 캡처는 법적 권한이 필요합니다. 검토되지 않은 원격 설치 스크립트를 실행하지 않고 자격 증명을 출력하지 않습니다.


## 🧭 용도별 빠른 라우팅

| 하고 싶은 일 | 첫 선택 | 대안 |
|---|---|---|
| 임의의 앱 리버스 / 복제 | `rea` | `leanrea`, `craft-anything`, `Reverse-Engineer-anything` |
| Rust / Go로 재작성 | `rust-anything` | `go-anything`, `fast-anything` |
| 임의의 리소스 다운로드 | `download-anything` | — |
| 웹사이트를 API로 / 소프트웨어를 CLI로 | `api-anything` | `bridge-anything`, `CLI-Anything`, `kimbap` |
| 자료를 강좌 / 설명으로 | `Skill-Anything`, `learn-anything` | `paper2anything`, `ELI5`, `anything2explainer` |
| 코드를 지식 그래프로 | `Understand-Anything` | — |
| 영상 / 모션 / 3D / 게임 | `raea`, `motion-anything` | `godogen`, `image-to-sculpt` |
| Agent Skill 생성 | `SkillAnything` | `anything-to-skill`, `Skill-Anything` |
| 보안 / UI 품질 검토 | `safe-anything` | `unslop-anything` |


## ✅ 수록 기준

1. 코딩 Agent(Claude Code, Codex, Cursor, WorkBuddy 등)용 설치 가능한 skill, 스킬 팩, CLI + Skill, MCP 도구.
2. `xxx-anything` 패턴을 따르며 "임의의 대상"을 재사용 가능한 능력으로 변환.
3. 설치 및 사용 문서가 명확할 것. 논문 구현이나 Agent와 무관한 도구는 제외.

**명시적 제외: 동명의 CV 모델(Segment Anything, Depth Anything, Edit Anything)과 AnythingLLM 같은 일반 앱.**


## 🔄 유지보수 및 데이터 출처

star 수는 GitHub REST API로 수집했습니다. 재현 명령:

```bash
gh api "search/repositories?q=anything+in:name&sort=stars&order=desc&per_page=100" \
  --jq '.items[] | [.full_name, .stargazers_count] | @tsv'
```

항목 추가 시 저장소 URL, 한 줄 요약, 능력 태그(`skills/anything-skill/catalog.json`의 `intents`), 형태를 제공하고 모든 README에 star 순으로 삽입하세요. 자세한 내용은 `AGENTS.md`.


## 📄 라이선스

[MIT](../LICENSE) © 2026 justjavac
