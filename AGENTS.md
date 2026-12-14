# AGENTS.md — Repository Guide for AI Agents

This file is the operating manual for AI agents working in this repository. Read it before making changes.

## 1. What this project is

`anything-skill` is both:

1. An **awesome list** of 62 agent skills in the `xxx-anything` ecosystem — installable Agent Skills, skill packs, CLI + Skill tools, MCP tools, and skill generators for coding agents (Claude Code, Codex, Cursor, WorkBuddy, and others).
2. A **router meta-skill** in its own right. Once installed, it does not perform concrete tasks itself; it matches a user's request to the right `xxx-anything` skill, recommends candidates, installs the chosen skill after confirmation, and hands the task over.

The repository root contains:

| File | Purpose |
|---|---|
| `README.md` | Default English awesome list, sorted by GitHub stars |
| `docs/README.<lang>.md` | Translations (`zh`, `ja`, `ko`, `es`, `fr`, `de`) |
| `skills/anything-skill/` | Self-contained installable skill: definition, catalog, and a copy of `LICENSE` |
| `skills/anything-skill/SKILL.md` | The router skill definition (English) |
| `AGENTS.md` | This guide |
| `skills/anything-skill/catalog.json` | Machine-readable catalog: 62 entries with `repo`, `stars`, `form`, `category`, `intents`, `summary` |
| `LICENSE` | MIT License, © 2026 justjavac |
| `assets/banner.svg` | Architecture-style hero diagram (seven languages) |
| `.archify/` | Archify working folders and receipts; ignored by Git |
| `scripts/validate.py` | Local and CI validation for catalog, READMEs, assets, and the skill package |
| `.github/workflows/validate.yml` | Runs validation and `skills` CLI discovery on push and pull requests |

The READMEs keep the hero compact and put the 62-row skill list directly after a collapsed `<details>` block, so visitors see the catalog quickly. That block holds the architecture diagram, a short explanation, and both install methods (`npx skills add` and the agent prompt). A fuller install section with the five-step routing flow stays after the list. There is no workflow diagram.

The list deliberately excludes similarly named computer-vision models (Segment Anything, Depth Anything, Edit Anything) and non-agent applications (AnythingLLM). They are not Agent Skills.

## 2. How the router works

1. Parse the user's request: target, desired output, host agent, constraints, and whether reverse engineering is authorized.
2. Read `skills/anything-skill/catalog.json` and match against `intents`, then `summary` / `category`.
3. Rank candidates: fit first, stars only as a lightweight popularity signal (weight ≤ 0.5).
4. Present one to three candidates with reasons. Do not install without confirmation unless the user explicitly asked you to install.
5. Install via `npx skills add <owner>/<repo>` or the host's skill installer. Never run unreviewed remote install scripts; never print credentials.
6. Verify the skill is loaded, then hand the task over. On failure, report honestly and return to the candidate list.

## 3. Maintaining this repository

### 3.1 Adding a new `xxx-anything` repository

1. **Check eligibility.** Apply the capability test: the repository must turn "any X" into a reusable capability for coding agents, as an installable Agent Skill, skill pack, CLI + Skill, MCP tool, or skill generator. The `xxx-anything` naming pattern is common but not mandatory. Reject CV models, awesome indexes, tutorials, and unrelated apps.
2. **Collect metadata** with the GitHub API:

   ```bash
   gh api repos/<owner>/<repo> --jq '{full_name,description,stargazers_count,language,html_url}'
   ```

3. **Add one entry to `skills/anything-skill/catalog.json`** with these fields:

   ```json
   {
     "repo": "owner/repo",
     "stars": 123,
     "form": "Skill/CLI",
     "category": "Reverse engineering",
     "intents": ["capability phrase", "another phrase"],
     "summary": "One-sentence Chinese description"
   }
   ```

   Existing entries use Chinese category, form, `intents`, and summary values in `skills/anything-skill/catalog.json`; preserve that convention when adding real data. Localized labels in the READMEs are generated from those values. `intents` are the router's primary lookup keys: use concise Chinese capability phrases, and add English or command phrases when they improve matching. Keep the array ordered by importance. Keep `entries` sorted by `stars` descending, with the repo name as the tie-breaker.

4. **Add a row to the table in every README** (`README.md` plus all `docs/README.<lang>.md`), inserted at the correct star position, with the translated one-line summary for that language. The row count must stay identical across all seven files.
5. **Update the quick-routing table** in `skills/anything-skill/SKILL.md` and in each README if the new skill changes the recommended first choice for a capability.
6. **Refresh the diagrams only when categories or the routing flow change**, not for a single new entry. See 3.3.
7. **Verify** before committing:

   ```bash
   python scripts/validate.py
   ```

   This checks JSON validity, star ordering, README/catalog agreement, CRLF line endings, local links, SVG XML, frontmatter parsing, and the exact contents of `skills/anything-skill/`. The same command runs on every pull request via `.github/workflows/validate.yml`.

### 3.2 Updating star counts

Star counts are a snapshot. Refresh them with:

```bash
gh api "search/repositories?q=anything+in:name&sort=stars&order=desc&per_page=100" \
  --jq '.items[] | [.full_name, .stargazers_count] | @tsv'
```

Update the snapshot date in all seven READMEs, `skills/anything-skill/catalog.json`, and `skills/anything-skill/SKILL.md` whenever you refresh. Keep the table order consistent with the new numbers.

### 3.3 Regenerating the hero SVG

The hero diagram is authored with the Archify skill (`tt-a1i/archify`). For each language, copy the corresponding architecture `candidate.json` under `.archify/`, translate every visible string (`label`, `sublabel`, `tag`, `meta.title`, phase/group/lane names, card text, and edge labels), set `meta.locale`, and add `meta.translations` for `diagram.description.architecture` so the SVG footer caption is localized too. Then run:

```bash
node <archify>/bin/archify.mjs finalize architecture <candidate.json> <hero.html> --quality showcase --json
node <archify>/bin/export-svg.mjs <hero.html> <staging>/banner.svg auto
```

`export-svg.mjs` refuses to overwrite an existing file and publishes via a hard link. Export to a fresh path under `.archify/`, then move the result onto `assets/<name>.svg`; do not delete the old file first, because bulk deletion can be blocked by the host safety layer.

Use language-specific output names (for example `assets/banner.ja.svg`) and update the `<img src>` line in the matching README. From `docs/README.<lang>.md`, image and license links must use `../assets/` and `../LICENSE`. Do not edit exported SVG text by hand — regenerate from the candidate instead.

### 3.4 Adding or updating a language README

- Translation files live in `docs/`; the English default stays at the repository root.
- Keep the same section order as `README.md`: hero, collapsed details block, skill table, install, quick routing, inclusion criteria, data source, License. The skill table must come right after the details block so visitors see the catalog first.
- The collapsed details block must contain that language's banner SVG, a one-line explanation, and both install methods (`npx skills add justjavac/anything-skill` and the agent prompt).
- Keep the seven language links at the hero consistent across all files.
- The table row count, repository names, and star numbers must match `skills/anything-skill/catalog.json` exactly.
- The hero `<img src>` must point to that language's banner SVG version.

### 3.5 Keeping `skills/anything-skill/SKILL.md` installable

`skills` and other installers parse the YAML frontmatter before registering a skill. An unquoted scalar containing `: ` (colon followed by a space) is read as a nested mapping and causes `SKILLS_SKILL_SKIPPED`. Quote every frontmatter value that contains a colon, and prefer a semicolon over `:` inside prose.

Verify after every frontmatter edit:

```bash
npx --yes skills add https://github.com/justjavac/anything-skill.git -l
```

Expected output includes `Found 1 skill` and the complete `anything-skill` description. Run it from a scratch directory so nothing is installed into this repository.

### 3.6 Continuous validation

`scripts/validate.py` is the single source of truth for repository invariants. Run it locally before committing. `.github/workflows/validate.yml` runs the same script plus `npx --yes skills add "$GITHUB_WORKSPACE" -l` on pushes to `main` and on every pull request. Do not merge a pull request while any check is failing.

When adding a new convention, add a check to `scripts/validate.py` first, then document it here. Keep the validator dependency-light: standard library plus PyYAML for exact frontmatter parsing.

## 4. Repository conventions

- Language of code/comments: English. Language of `skills/anything-skill/catalog.json` summaries: Chinese (source of truth for translation).
- Commit identity is governed by the existing Git `includeIf` configuration and global hooks; do not rewrite it.
- For GitHub-authenticated operations, this repository uses the `justjavac` account. Run `gh auth switch --hostname github.com --user justjavac` and verify with `gh api user --jq .login` before any remote operation.
- Never commit credentials, tokens, or `.archify/*` receipts. The `.gitignore` already excludes `.archify/*`.
- Keep the MIT license notice intact.
