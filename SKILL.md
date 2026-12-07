---
name: anything-skill
description: 'Router meta-skill for the AI Anything ecosystem. Use when the user asks to reverse engineer any app, download any resource, turn a website into an API, transform any material into a course/video/diagram, generate or install an xxx-anything skill, or create a skill for an agent. This skill does not perform the task itself; it matches the request to the best xxx-anything skill from its catalog, recommends candidates, installs the chosen skill after confirmation, and hands the task over.'
version: 1.0.0
homepage: https://github.com/justjavac/anything-skill
---

# AI Anything Router

## Role

This is a **meta-skill** with one job: route a request of the form "do X with anything" to the right `xxx-anything` skill, install it, and hand over the work.

- Catalog: `catalog.json` (62 repositories with `intents`, stars, form, category, and a short summary)
- Human-readable list: `README.md` (English default; translations in `docs/README.<lang>.md`)
- This skill does **not** replace the routed skill and does not perform reverse engineering, downloading, or other concrete tasks itself.

## When to use it

- Reverse engineering, cloning, or analyzing an app, game, desktop binary, or protocol
- Rewriting an app in Rust or Go, or optimizing only the hot path
- Downloading and archiving any resource (video, music, cloud drive, paper, book)
- Turning a website, desktop app, or API-less system into an API, CLI, or MCP server for an agent
- Turning material into a course, explainer video, slide deck, poster, podcast, or knowledge graph
- Generating animation, 3D, or game worlds; fixing "AI-looking" UI; running a security review
- Finding, installing, or generating an `xxx-anything` skill

## Routing procedure

### 1. Parse the request

Extract the target (website / app / binary / document / asset), desired output (source code / API / video / course), host platform (Claude Code / Codex / Cursor / WorkBuddy), and constraints (offline, language, authorization to reverse engineer).

**Compliance gate**: for reverse engineering, packet capture, or refund negotiation, first confirm that the user is authorized to act on the target. Without confirmation, provide information only; do not execute.

### 2. Match candidates

Read `catalog.json` and match in this order: `intents` → `summary` → `category`. Score candidates:

1. Exact `intents` match: +3
2. Semantic match in `summary` / `category`: +1
3. Host and form match (skill pack vs MCP): +1
4. `stars` is a popularity signal only, normalized weight ≤ 0.5. Never select purely by star count.

Take the top one to three candidates. If the request is not covered, search GitHub to propose new entries; do not invent repositories.

Quick mapping (full tags are in `catalog.json`):

| Need | First choice | Alternatives |
|---|---|---|
| Reverse engineer any app | `morluto/rea` | `aicodeking/leanrea`, `storytold/craft-anything` |
| Rust / Go rewrite, performance | `erkamyaman/rust-anything` | `EL4CTEO/fast-anything`, `boracomet/go-anything` |
| Download any resource | `nengong/download-anything` | — |
| Website to API / software to CLI | `goodnight000/api-anything` | `HKUDS/CLI-Anything`, `Artesiana/bridge-anything` |
| Material to learning pack / explainer | `SYuan03/Skill-Anything` | `ChenChenyaqi/learn-anything`, `QuZhan51496/paper2anything` |
| Code to knowledge graph | `Egonex-AI/Understand-Anything` | — |
| Video / motion / 3D generation | `shinyobjectz/raea` | `nexu-io/motion-anything`, `gokayfem/image-to-sculpt` |
| Generate an Agent Skill | `AgentSkillOS/SkillAnything` | `asale-ai/anything-to-skill` |
| Security / UI quality review | `erkamyaman/safe-anything` | `erkamyaman/unslop-anything` |

### 3. Confirm with the user

For each candidate, state the repository name, star snapshot, form (Skill / CLI / MCP), reason for the recommendation, and any authorization requirement. Ask for confirmation unless the user has explicitly said "install it" or "just install".

### 4. Install the matching skill

After confirmation:

- **WorkBuddy**: use the host's skill installer (search by repository or skill name). If the repository is not in the marketplace, copy the skill directory into the workspace `skills/` folder following the upstream README and reload.
- **Claude Code / Codex / Cursor**: follow the install command in the target repository's README (plugin marketplace, copy into the skills directory, or a scripted install).
- Before installing, check that the repository exists, the README contains an explicit install procedure, and the license permits use.
- **Never** run an unreviewed remote install script. **Never** print credentials or tokens into commands or logs.
- If installation fails, report the failing stage honestly and return to step 3. Do not silently substitute another skill.

### 5. Verify and hand over

Confirm the skill appears in the host's skill list, then hand the concrete task to that skill and follow its documentation. If that skill fails, return to the candidate list or ask for human intervention.

## Boundaries and maintenance

- Do not route to similarly named computer-vision projects (Segment Anything, Depth Anything, Edit Anything); they are not Agent Skills.
- Star counts in `catalog.json` are a 2026-12-07 snapshot. New entries need a repository, summary, `intents`, and form, and must be inserted in descending star order. Refresh stars with `gh api repos/{owner}/{repo} --jq .stargazers_count`.
- Routing and installation are subject to the host's permission policy. If an action is denied, stop and report it rather than working around it.
