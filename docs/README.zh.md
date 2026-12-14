<div align="center">

<h1 align="center" style="font-size: 3.2rem; letter-spacing: -0.03em;">anything-skill</h1>

<p align="center">
  <sub><a href="../README.md"><strong>English</strong></a> · <strong>简体中文</strong> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.es.md">Español</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a></sub>
</p>

<p align="center">
  一个路由型元技能：把「对任意 X 做某件事」的需求匹配到正确的 skill、安装并移交执行 —— 62 个 Agent Skill 一站收录。
</p>

</div>

<details>
<summary>📊 架构说明、配图与安装方式（点击展开）</summary>

<p align="center">
  <img src="../assets/banner.zh.svg" alt="anything-skill architecture" width="900" />
</p>

这张图展示了需求如何通过 `skills/anything-skill/catalog.json` 匹配到合适的 skill、安装并移交执行。

一行命令安装，或让 Agent 帮你安装：

```bash
npx skills add justjavac/anything-skill
```

```text
Please install anything-skill: read https://github.com/justjavac/anything-skill/blob/main/skills/anything-skill/SKILL.md, follow its instructions to install, then reload the skill list and confirm anything-skill is available.
```

</details>

## 📚 技能列表

收录 62 个面向 AI Agent 的 Skill、Skill 包、CLI + Skill、MCP 工具与 skill 生成器。按 GitHub star 数降序排列，数据快照为 2026-12-15。

> 项目一句话简介保留上游英文原文，导航与说明已本地化。

| # | 项目 | Stars | 形态 | 类别 | 简介 |
|---:|---|---:|---|---|---|
| 1 | [morluto/rea](https://github.com/morluto/rea) | 499,504 | Skill/CLI | 逆向 | 逆向任意应用与原生二进制，从行为分析到复刻重构；生态核心项目 |
| 2 | [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | 96,415 | Skill | 内容 | 把任意代码转成可交互知识图谱，支持检索、问答与多端 Agent |
| 3 | [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 73,535 | CLI/Skill | 元能力 | 把任意软件改造成 Agent 原生 CLI 的生成器与 CLI Hub |
| 4 | [storytold/craft-anything](https://github.com/storytold/craft-anything) | 52,691 | CLI/Skill | 逆向 | 理解任意软件的工作原理，并用自己的代码复刻实现 |
| 5 | [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything) | 16,761 | Skill/CLI | 逆向 | 渐进式把任意语言应用重写为 Rust，逐步对比验证行为一致性 |
| 6 | [htdt/godogen](https://github.com/htdt/godogen) | 7,686 | Skill | 创作 | 面向 Claude Code / Codex 的游戏开发与引擎渲染技能集 |
| 7 | [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 7,579 | Skill/CLI | 逆向 | 只重写最慢的 5%：性能剖析、热点函数移植与等价验证 |
| 8 | [HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything) | 7,359 | 工具 | 创作 | 玩游戏学任意知识 |
| 9 | [joeseesun/qiaomu-anything-to-notebooklm](https://github.com/joeseesun/qiaomu-anything-to-notebooklm) | 6,664 | Skill | 内容 | 公众号/网页/YouTube/PDF 等多源内容 → 播客、PPT、思维导图、测验 |
| 10 | [shinyobjectz/raea](https://github.com/shinyobjectz/raea) | 6,350 | Skill/引擎 | 创作 | Render Anything Engine：用自然语言生成视频、动效、3D 与游戏 |
| 11 | [aicodeking/leanrea](https://github.com/aicodeking/leanrea) | 5,518 | Skill | 逆向 | 8 KB 轻量 REA 替代方案，纯 CLI、无 MCP，更快更省 |
| 12 | [goodnight000/api-anything](https://github.com/goodnight000/api-anything) | 4,463 | CLI/Skill | 集成 | 把任意网站变成 Agent 可调用的 API，站点变更后可自愈 |
| 13 | [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | 4,092 | Skill | 内容 | 任意主题 → 带配音与字幕的黑底动效讲解视频 |
| 14 | [Mouseww/anything-analyzer](https://github.com/Mouseww/anything-analyzer) | 3,986 | CLI/MCP | 集成 | 浏览器抓包 + MITM 代理 + 指纹伪装 + AI 分析 + MCP Server |
| 15 | [erkamyaman/unslop-anything](https://github.com/erkamyaman/unslop-anything) | 3,897 | Skill | 质量 | 识别并修复 Web / App 中「一眼 AI 味」的 UI 与 UX |
| 16 | [yb2460/harness-anything](https://github.com/yb2460/harness-anything) | 3,459 | CLI/MCP | 集成 | WPS / Office / Zotero / Photoshop 等软件的 Agent 控制中枢 |
| 17 | [cranebeaker/coop-anything](https://github.com/cranebeaker/coop-anything) | 2,323 | MCP/Skill | 创作 | 让 Agent 逆向单人游戏并改造为联机/分屏合作模式 |
| 18 | [DreambigOu/ELI5](https://github.com/DreambigOu/ELI5) | 2,312 | Skill | 内容 | 面向儿童、经理、工程师等不同受众的任意主题通俗解释 |
| 19 | [NabilRFG12/Reverse-Engineer-anything](https://github.com/NabilRFG12/Reverse-Engineer-anything) | 1,455 | 工具/Skill | 逆向 | Agent 驱动的逆向工程：从应用行为到原生二进制 |
| 20 | [nexu-io/motion-anything](https://github.com/nexu-io/motion-anything) | 1,180 | 引擎/Skill | 创作 | 对话式动效引擎：描述感受即可生成动画 |
| 21 | [erkamyaman/safe-anything](https://github.com/erkamyaman/safe-anything) | 1,173 | MCP/插件 | 质量 | 代码与 Agent 安全审查：110 条规则、9 种语言、MCP / GitHub Action |
| 22 | [HelpCode-ai/anythingmcp](https://github.com/HelpCode-ai/anythingmcp) | 871 | MCP | 集成 | 企业 Agent Harness 与 MCP 网关，600+ 连接器与治理能力 |
| 23 | [gokayfem/image-to-sculpt](https://github.com/gokayfem/image-to-sculpt) | 679 | Skill | 创作 | 一张图片 → 按图校准的 3D 雕塑，含 Blender 回放与延时摄影 |
| 24 | [EL4CTEO/shrink-anything](https://github.com/EL4CTEO/shrink-anything) | 630 | Skill/CLI | 逆向 | 删除死代码、依赖与资源，仅在测试仍通过时保留每次删减 |
| 25 | [ChenChenyaqi/learn-anything](https://github.com/ChenChenyaqi/learn-anything) | 600 | Skill | 内容 | 递归式学习系统：苏格拉底式深挖 + TDD 式练习 |
| 26 | [Fanqi89/dsh-craft-anything](https://github.com/Fanqi89/dsh-craft-anything) | 574 | 插件 | 逆向 | 把 craft-anything 接入 DeepSeek Harness 的 MCP 桥 |
| 27 | [QuZhan51496/paper2anything](https://github.com/QuZhan51496/paper2anything) | 522 | Skill | 内容 | 论文 PDF → 幻灯片、海报、网页、小红书帖、公众号文章 |
| 28 | [AgentSkillOS/SkillAnything](https://github.com/AgentSkillOS/SkillAnything) | 487 | CLI/Skill | 元能力 | 把任意软件自动生成生产级 Agent Skill |
| 29 | [boracomet/go-anything](https://github.com/boracomet/go-anything) | 484 | Skill/CLI | 逆向 | 渐进式把应用重写为 Go 并逐步验证行为 |
| 30 | [Li-Evan/BloomTutor](https://github.com/Li-Evan/BloomTutor) | 373 | Skill/应用 | 内容 | 开源 AI 家教：苏格拉底式自适应课程与自托管 Web 应用 |
| 31 | [SYuan03/Skill-Anything](https://github.com/SYuan03/Skill-Anything) | 358 | Skill | 内容 | 任意来源（PDF/视频/网页/音频）→ 含测验与间隔重复的交互学习包 |
| 32 | [cmu-l3/gym-anything](https://github.com/cmu-l3/gym-anything) | 313 | CLI | 元能力 | 把任意软件变成 Agent 可训练的环境 |
| 33 | [nengong/download-anything](https://github.com/nengong/download-anything) | 284 | CLI/Skill | 集成 | 面向 Agent 与终端的全能下载归档：视频、文档、网盘、音乐、论文、图书 |
| 34 | [AetherLabsAI/GameAnything](https://github.com/AetherLabsAI/GameAnything) | 275 | Skill | 创作 | 把照片、视频、小说等任意素材变成可玩的游戏世界 |
| 35 | [ItamarZand88/CLI-Anything-WEB](https://github.com/ItamarZand88/CLI-Anything-WEB) | 259 | 插件 | 元能力 | 为任意 Web 应用生成生产级 Python CLI 的 Claude Code 插件 |
| 36 | [clockless-org/html-anything](https://github.com/clockless-org/html-anything) | 220 | Skill | 内容 | Turn any file — chats, PDFs, transcripts, code — into a beautiful, interactive, shareable HTML page |
| 37 | [read2017/learn-anything-with-AI](https://github.com/read2017/learn-anything-with-AI) | 213 | Skill | 内容 | 项目驱动 + 权威来源校验，掌握任意学科的可复用技能 |
| 38 | [Speedrunlab/reverse-engineer-anything-self-learning-loop](https://github.com/Speedrunlab/reverse-engineer-anything-self-learning-loop) | 161 | Skill | 逆向 | 分析 → 复刻 → 对比 → 修复的逆向自学习闭环 |
| 39 | [PiaoyangGuohai1/cli-anything-zotero](https://github.com/PiaoyangGuohai1/cli-anything-zotero) | 144 | CLI/MCP | 集成 | Zotero 70+ CLI 命令，让 AI 管理文献库 |
| 40 | [giveen/decomp.anything](https://github.com/giveen/decomp.anything) | 125 | 工具 | 逆向 | decomp.wtf 分支：PE 匹配、MinGW/clang-cl 工具链、可选 REA MCP 桥 |
| 41 | [paveldevyatov/refund-anything-ai-prompt](https://github.com/paveldevyatov/refund-anything-ai-prompt) | 108 | Prompt/Skill | 其他 | 退款谈判 Agent 技能：礼貌函件到升级路径 |
| 42 | [smartworldarafath/REA_Skill](https://github.com/smartworldarafath/REA_Skill) | 108 | Skill | 逆向 | 21 个 REA 技能 + 500 条提示词合集 |
| 43 | [Jasper0122/CLI-Anything-Arcgis-Pro](https://github.com/Jasper0122/CLI-Anything-Arcgis-Pro) | 74 | CLI/MCP | 元能力 | ArcGIS Pro 的 Agent 原生 CLI 与实时 MCP 桥 |
| 44 | [gabrielekarra/mcp-anything](https://github.com/gabrielekarra/mcp-anything) | 74 | CLI/MCP | 集成 | 评估任意 MCP 服务器的 Agent 友好度，也可从 OpenAPI 生成服务器 |
| 45 | [Artesiana/bridge-anything](https://github.com/Artesiana/bridge-anything) | 67 | Skill | 集成 | 为无 API 的软件构建 REST / MCP / CLI 数据桥 |
| 46 | [wanshuiyin/ARIS-Anything](https://github.com/wanshuiyin/ARIS-Anything) | 60 | Skill | 元能力 | Generalize the five-step ARIS research loop to any topic: plan, draft, adversarial review and revise |
| 47 | [wquguru/rea-anything](https://github.com/wquguru/rea-anything) | 58 | 工具/Skill | 逆向 | Online reverse-engineering tool based on DSH + REA for APK and IPA analysis |
| 48 | [ojspace/md-anything](https://github.com/ojspace/md-anything) | 52 | CLI/MCP | 集成 | 任意文件 → AI 友好的 Markdown + JSON |
| 49 | [lowwwbank/anything-to-course](https://github.com/lowwwbank/anything-to-course) | 47 | Skill | 内容 | Turn any material into a learning-science-based self-study course with retrieval practice and spaced repetition |
| 50 | [ttttccxxui/AnythingButLaw](https://github.com/ttttccxxui/AnythingButLaw) | 47 | Skill | 其他 | 面向律师的 9 个非法律业务分析框架 |
| 51 | [grandamenium/jev-anything](https://github.com/grandamenium/jev-anything) | 45 | Skill | 元能力 | Design, build, test and tune bounded JEV decision layers for agents |
| 52 | [Alchemist-Jo/textbook-anything](https://github.com/Alchemist-Jo/textbook-anything) | 39 | Skill | 内容 | University STEM textbook skill: map prerequisites, explain chapters and build connected exercises |
| 53 | [galyarderlabs/forge-anything](https://github.com/galyarderlabs/forge-anything) | 37 | Skill | 元能力 | Forge anything with AI agents: skills and workflows for arbitrary tasks |
| 54 | [EL4CTEO/anything-anything](https://github.com/EL4CTEO/anything-anything) | 36 | CLI/Skill | 元能力 | Describe a tool in one line and let your coding agent build your own -anything tool |
| 55 | [howardtuan/Anything-to-Journal](https://github.com/howardtuan/Anything-to-Journal) | 33 | Skill | 内容 | Turn research materials into journal-ready manuscripts |
| 56 | [Abel-ai-lab/predict-anything](https://github.com/Abel-ai-lab/predict-anything) | 29 | Skill | 其他 | Quant and trading agent skills for causal market analysis, strategy discovery and backtesting |
| 57 | [vesperchinn/learn-anything-skill](https://github.com/vesperchinn/learn-anything-skill) | 28 | Skill | 内容 | 多语言 Agent 技能包：引导式学习教练 |
| 58 | [Nar101/learn-anything](https://github.com/Nar101/learn-anything) | 22 | Skill | 内容 | 自适应学习 Skill：学习、练习与掌握检验 |
| 59 | [dunialabs/kimbap](https://github.com/dunialabs/kimbap) | 16 | CLI | 元能力 | 把任意东西安全地变成 Agent 可用的 CLI |
| 60 | [asale-ai/anything-to-skill](https://github.com/asale-ai/anything-to-skill) | 12 | CLI/Skill | 元能力 | PDF / EPUB / DOCX / 幻灯片 → Agent Skill |
| 61 | [leileqiTHU/reverse-cli-anything](https://github.com/leileqiTHU/reverse-cli-anything) | 9 | Skill | 逆向 | 把闭源桌面软件逆向为 Agent 可用 CLI（已验证 CapCut、Axure） |
| 62 | [sshah03/resurrect-anything](https://github.com/sshah03/resurrect-anything) | 8 | Skill | 其他 | 从残存线索中复原消失的 Flash 游戏、站点与产品 |


## 🚀 如何安装本 Skill

本仓库本身就是一个可安装的 Agent Skill：根目录 `skills/anything-skill/SKILL.md` 定义路由规则，`skills/anything-skill/catalog.json` 提供机器可读的技能目录。

### 如果你是人类

```bash
npx skills add justjavac/anything-skill
```

### 如果你是 AI Agent

```text
Please install anything-skill: read https://github.com/justjavac/anything-skill/blob/main/skills/anything-skill/SKILL.md, follow its instructions to install, then reload the skill list and confirm anything-skill is available.
```

### Anything Skill 如何工作

1. **解析需求**：目标、期望产出、宿主 Agent、约束与授权情况。
2. **匹配并排序**：读取 `skills/anything-skill/catalog.json`，按 `intents` 匹配，以适配度排序；star 仅作热度参考。
3. **确认**：给出 1–3 个候选及推荐理由，等待你确认。
4. **安装**：确认后用 `npx skills add <owner>/<repo>` 安装选中的技能。
5. **验证并移交**：确认技能已加载后把任务交给它；失败则回到候选列表。

> 逆向、抓包等能力仅在你对目标具备合法授权时使用；本技能不会运行未审阅的远程安装脚本，也不会输出任何认证 Token。


## 🧭 按需求选择（路由速查）

| 你想做的事 | 首选 | 备选 |
|---|---|---|
| 逆向 / 复刻任意应用 | `rea` | `leanrea`、`craft-anything`、`Reverse-Engineer-anything` |
| 把应用改成 Rust / Go 重写 | `rust-anything` | `go-anything`、`fast-anything` |
| 下载任意资源并归档 | `download-anything` | — |
| 把网站 / 软件变成 API 或 CLI | `api-anything` | `bridge-anything`、`CLI-Anything`、`kimbap` |
| 把材料变成课程 / 讲解 | `Skill-Anything`、`learn-anything` | `paper2anything`、`ELI5`、`anything2explainer` |
| 把代码转成可查询知识图谱 | `Understand-Anything` | — |
| 生成动效 / 视频 / 3D / 游戏 | `raea`、`motion-anything` | `godogen`、`image-to-sculpt` |
| 为 Agent 生成可安装 skill | `SkillAnything` | `anything-to-skill`、`Skill-Anything` |
| 安全 / UI 质量审查 | `safe-anything` | `unslop-anything` |


## ✅ 收录标准

1. 面向 AI Agent（Claude Code、Codex、Cursor、WorkBuddy 等）的可安装 skill、skill 包、CLI + Skill 或 MCP 工具。
2. 能力符合 `xxx-anything` 范式：把「任意目标」转成某类可复用能力（逆向、下载、重构、转 API、生成内容等）。
3. 有明确的安装与使用文档；纯研究论文实现、与 Agent 无关的工具不进入主榜。

**明确排除：Segment Anything / Depth Anything / Edit Anything 等 CV 基础模型，以及 AnythingLLM 这类纯应用。**


## 🔄 维护与数据来源

Star 数通过 GitHub REST API 抓取，复现命令：

```bash
gh api "search/repositories?q=anything+in:name&sort=stars&order=desc&per_page=100" \
  --jq '.items[] | [.full_name, .stargazers_count] | @tsv'
```

新增条目需提供仓库 URL、一句话简介、能力标签（写入 `skills/anything-skill/catalog.json` 的 `intents`）与安装形态，并按 star 数插入所有 README 的正确位置。完整维护说明见 `AGENTS.md`。


## 📄 许可证

[MIT](../LICENSE) © 2026 justjavac
