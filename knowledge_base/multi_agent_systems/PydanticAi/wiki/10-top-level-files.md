[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-Level-Files
**In one sentence:** This component is the repository's top-level governance layer — git attributes/ignore rules, pre-commit hooks, contributor doctrine (`AGENTS.md`/`CLAUDE.md`), and citation metadata — not runtime code.
## Key points
- `.gitattributes` marks generated workflow lockfiles as linguistically generated via `.github/workflows/*.lock.yml linguist-generated=true` (.gitattributes:1).
- `.gitignore` excludes build, env, cache, and local-state paths including `site`, `.venv`, `dist`, `__pycache__`, and `.env` (.gitignore:1-5).
- `.gitignore` carves out distributable agent-skill files with paired ignore/un-ignore rules, e.g. `.agents/skills/*` re-ignored then `!.agents/skills/add-new-model/SKILL.md` un-ignored (.gitignore:29-53).
- `.pre-commit-config.yaml` pins `pre-commit-hooks@v4.3.0`, `texthooks@0.6.8`, `codespell@v2.3.0`, and `zizmor-pre-commit@v1.23.1` with `no-commit-to-branch`, `check-yaml`, `check-toml`, `fix-smartquotes`/`fix-spaces`/`fix-ligatures`, `codespell`, and `zizmor` hooks (.pre-commit-config.yaml:1-49).
- `.pre-commit-config.yaml` defines local `pygrep`/`system` hooks for `no-rst-syntax`, `clai-help`, `format`, `lint`, and `check-cassettes` backed by `make format`, `make lint`, and `scripts/check_cassettes.py` (.pre-commit-config.yaml:51-92).
- `AGENTS.md` and `CLAUDE.md` define the same contributor contract: Pydantic AI as a provider-agnostic GenAI agent framework, quality bars (idiomatic Python, type-safety, tests, API design, docs), narrow scope, backward compatibility, and PR-title conventions (AGENTS.md:1-73, CLAUDE.md:1-73).
- `CITATION.cff` provides `cff-version: 1.2.0` software citation metadata for `Pydantic AI` under `MIT` with 7 listed authors and links to `https://github.com/pydantic/pydantic-ai` (CITATION.cff:1-36).
- `AGENTS.md` and `CLAUDE.md` were truncated in the source chunk after the "Do not leave work uncommitted" section, so content beyond that point is not covered here (AGENTS.md:90, CLAUDE.md:90).
---
## .gitattributes
Marks compiled/generated agentic-workflow lockfiles so GitHub Linguist does not count them as source:

```gitattributes
.github/workflows/*.lock.yml linguist-generated=true
```

**Covers:** `.gitattributes`

## .gitignore
Excludes build outputs, environments, caches, IDE/editor state, and local agent configuration while explicitly preserving distributable skill files.

| Pattern group | Examples |
|---|---|
| Build / runtime outputs | `site` (.gitignore:1), `dist` (.gitignore:3), `__pycache__` (.gitignore:4) |
| Environments / secrets | `.venv` (.gitignore:2), `.env` (.gitignore:5), `env*/` (.gitignore:9) |
| Local / scratch state | `/scratch/` (.gitignore:7), `/.coverage` (.gitignore:8), `/TODO.md` (.gitignore:10), `/postgres-data/` (.gitignore:11), `.chat_app_messages.sqlite` (.gitignore:13) |
| Editor / OS / cache | `.DS_Store` (.gitignore:12), `.cache/` (.gitignore:14), `.vscode/` (.gitignore:15), `node_modules/` (.gitignore:18), `**.idea/` (.gitignore:19) |
| Preserved skill files | `!.agents/skills/` (.gitignore:28) then `.agents/skills/*` (.gitignore:29) with per-skill un-ignores such as `!.agents/skills/complete-partial-pr/SKILL.md` (.gitignore:34), `!.agents/skills/add-new-model/SKILL.md` (.gitignore:39) |
| Preserved Claude skills | `!.claude/skills/` (.gitignore:55) then `.claude/skills/*` (.gitignore:56) with un-ignores such as `!.claude/skills/address-feedback/SKILL.md` (.gitignore:64) and `!.claude/skills/testing-skill/parse_cassette.py` (.gitignore:73) |
| Fully ignored local dirs | `.github/.review-context/` (.gitignore:74), `/.cursor/` (.gitignore:75), `/.devcontainer/` (.gitignore:76), `.claude/plans/` (.gitignore:77), `local-notes/` (.gitignore:78) |

Verbatim excerpt (.gitignore:28-39):

```gitignore
!.agents/skills/
.agents/skills/*
!.agents/skills/complete-partial-pr/
.agents/skills/complete-partial-pr/*
!.agents/skills/complete-partial-pr/SKILL.md
!.agents/skills/adding-a-provider-api-feature/
.agents/skills/adding-a-provider-api-feature/*
!.agents/skills/adding-a-provider-api-feature/SKILL.md
!.agents/skills/add-new-model/
.agents/skills/add-new-model/*
!.agents/skills/add-new-model/SKILL.md
```

**Covers:** `.gitignore`

## .pre-commit-config.yaml
Pinned external hook repos plus five local hooks; generated workflow artifacts are deliberately excluded from whitespace/text hooks.

Verbatim excerpt (.pre-commit-config.yaml:1-17):

```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.3.0
    hooks:
      - id: no-commit-to-branch # prevent direct commits to the `main` branch
      - id: check-yaml
        args: ["--unsafe"]
      - id: check-toml
```

| Hook `id` | Source / entry | Notable config |
|---|---|---|
| `end-of-file-fixer` | `pre-commit-hooks` | `exclude: ^\.github/workflows/(agentics-maintenance\.yml\|[^/]*\.lock\.yml)$` (.pre-commit-config.yaml:14-15) |
| `trailing-whitespace` | `pre-commit-hooks` | Same workflow-lockfile exclusion (.pre-commit-config.yaml:16-17) |
| `check-added-large-files` | `pre-commit-hooks` | `args: ["--maxkb=1024", "--enforce-all"]`, excludes `tests/(.*/)?cassettes/.*` and `uv.lock` (.pre-commit-config.yaml:18-26) |
| `fix-smartquotes` / `fix-spaces` / `fix-ligatures` | `sirosen/texthooks@0.6.8` | `exclude: (?x)(cassettes/\|^\.github/workflows/(agentics-maintenance\.yml\|[^/]*\.lock\.yml)$)` (.pre-commit-config.yaml:31-35) |
| `codespell` | `codespell-project/codespell@v2.3.0` | `args: ["--skip", "tests/*/cassettes/*"]`, `additional_dependencies: [tomli]` (.pre-commit-config.yaml:42-45) |
| `zizmor` | `zizmorcore/zizmor-pre-commit@v1.23.1` | GitHub Actions security lint (.pre-commit-config.yaml:46-49) |
| `no-rst-syntax` | `local`, `language: pygrep`, `entry: '(?<!`)``(?!`)\|::\s*$\|:[a-z][a-z_:]*:`'` | `types_or: [python, markdown]`; bans ` ``foo`` `, trailing `::`, and `:mod:`/`:class:` roles in favor of Markdown (`.pre-commit-config.yaml:52-61`) |
| `clai-help` | `local`, `entry: uv`, `args: [run, pytest, "clai/update_readme.py"]` | `language: system`, `pass_filenames: false`, `exclude: ^(src/pydantic_clai2\|tests/clai2)/` (.pre-commit-config.yaml:62-68) |
| `format` | `local`, `entry: make`, `args: [format]` | `language: system`, `types: [python]`, `pass_filenames: false` (.pre-commit-config.yaml:70-76) |
| `lint` | `local`, `entry: make`, `args: [lint]` | `language: system`, `types: [python]`, `pass_filenames: false` (.pre-commit-config.yaml:77-83) |
| `check-cassettes` | `local`, `entry: uv`, `args: [run, python, scripts/check_cassettes.py]` | `language: system`, `files: ^tests/`, `pass_filenames: false` (.pre-commit-config.yaml:84-92) |

**Covers:** `.pre-commit-config.yaml`

## AGENTS.md and CLAUDE.md
Identical contributor doctrine in the chunk: repository identity, responsibility to the project over the immediate driver, context-gathering, readiness gating, philosophy, contribution requirements, and push discipline.

Verbatim identity line (AGENTS.md:1, CLAUDE.md:1):

```markdown
Welcome to the repository for [Pydantic AI](https://pydantic.dev/docs/ai/), an open source provider-agnostic GenAI agent framework (and LLM library) for Python, maintained by the team behind [Pydantic Validation](https://docs.pydantic.dev/) and [Pydantic Logfire](https://docs.pydantic.dev/logfire/).
```

| Rule area | Exact requirement |
|---|---|
| Quality bar | `modern, idiomatic, concise Python`, `end-to-end type-safety and test coverage`, `thoughtful, tasteful, consistent API design`, `delightful developer experience`, `comprehensive well-written documentation` (AGENTS.md:13-17, CLAUDE.md:13-17) |
| Context gathering | Read the GitHub issue/PR via `gh` CLI or web fetch/search; ask scoping questions even without planning mode (AGENTS.md:26-28, CLAUDE.md:26-28) |
| Readiness gate | Non-trivial code without maintainer-aligned scope/proposal/`PLAN.md` is likely wasted effort; overly lengthy AI-generated issues are likely to be ignored (AGENTS.md:37-49, CLAUDE.md:37-49) |
| Philosophy | Prefer strong primitives and extension points over narrow, opinionated, or batteries-included bloat; not a license to widen bug fixes (AGENTS.md:51-55, CLAUDE.md:51-55) |
| Scope | Narrowest fix plus one regression test; sibling fixes only after reproduce-and-confirm; no speculative widening or unrelated refactors (AGENTS.md:62, CLAUDE.md:62) |
| Compatibility | Backward compatible per `docs/version-policy.md`; default must preserve existing behavior, new behavior is opt-in (AGENTS.md:64, CLAUDE.md:64) |
| Tests/docs/skills | Fully type-safe, 100% code-path tests favoring recorded integration tests; update docs and agent skills under `pydantic_ai_slim/pydantic_ai/.agents/skills/building-pydantic-ai-agents/`, `src/pydantic_ai_harness/...`, and `.claude/skills/` (AGENTS.md:65-68, CLAUDE.md:65-68) |
| PR form | Include `.github/pull_request_template.md`, imperative title with backticked identifiers, no `fix:`/`docs:`/`chore:` prefix; commits authored as user only, no Claude co-author trailer (AGENTS.md:70-74, CLAUDE.md:70-74) |
| Push discipline | Restrictions must be earned from real failures, not metadata; work ends when CI is green with no unresolved comments per `pushing-commits-to-the-repo` skill; do not leave uncommitted changes (AGENTS.md:78-88, CLAUDE.md:78-88) |

Truncation note: both files are cut in the chunk at `unless the user's own instructions sa ... (truncated, 5276 more characters)` (AGENTS.md:89-90, CLAUDE.md:89-90); no claims are made about the cut remainder.

**Covers:** `AGENTS.md`, `CLAUDE.md`

## CITATION.cff
Citation File Format metadata for citing the software.

```yaml
cff-version: 1.2.0
title: Pydantic AI
message: 'If you use this software, please cite it as below.'
type: software
repository-code: 'https://github.com/pydantic/pydantic-ai'
url: 'https://pydantic.dev/docs/ai/'
license: MIT
```

| Field | Value |
|---|---|
| `authors` | `Douwe Maan`, `David Sanchez`, `Aditya Vardhan`, `David Montague`, `Marcelo Trylesinski`, `Alex Hall`, `Samuel Colvin` (CITATION.cff:5-20) |
| `abstract` | `Pydantic AI is a Python agent framework designed to make it less painful to build production grade applications and workflows with Generative AI. Provider-agnostic, type-safe, and built by the team behind Pydantic.` (CITATION.cff:23-27) |
| `keywords` | `python`, `ai`, `agents`, `llm`, `agent-framework`, `genai`, `pydantic` (CITATION.cff:28-35) |

**Covers:** `CITATION.cff`
