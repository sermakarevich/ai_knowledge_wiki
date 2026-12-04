> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .claude
**In one sentence:** The `.claude/` directory configures Claude Code agents, slash commands, coding/workflow rules, tool permissions, and docs skills for Dagster development.
## Key points
- `.claude/` contains 19 source files spanning `agents/`, `commands/`, root guides, `settings.json`, and `skills/` (03-claude.md:5).
- Four specialist agents are defined: `agent-coach` (`model: opus`), `buildkite-expert` (`model: sonnet`), `code-standards-enforcer` (`model: opus`), and `pr-update-expert` (`model: sonnet`) (03-claude.md:10-13, 03-claude.md:96-101, 03-claude.md:340-345, 03-claude.md:409-414).
- Eight slash-command specs live in `.claude/commands/`: `ai_update_pr`, `analyze_diamond_feedback`, `diagnose_bk_failure`, `enforce_standards`, `gh_issue_solve`, `migrate-nt-to-record`, `validate_changed_docstrings`, `write_pr_summary` (03-claude.md:919, 03-claude.md:992, 03-claude.md:1227, 03-claude.md:1284, 03-claude.md:1354, 03-claude.md:1500, 03-claude.md:1563, 03-claude.md:1607).
- `coding_conventions.md` mandates functional style with `dagster_shared.record` `@record`, top-level imports, builtin generics, `check` methods, and no singletons (03-claude.md:595-598, 03-claude.md:610-612, 03-claude.md:616, 03-claude.md:708-710, 03-claude.md:741-743, 03-claude.md:865-866).
- `dev_workflow.md` requires running `just ruff` from the repo root after every Python edit and running pytest from the root with full file paths (03-claude.md:1638-1644, 03-claude.md:1681-1683).
- `ui_workflow.md` orders UI verification as `just generate-graphql` (if schema changed) before `yarn tsgo`, `yarn lint`, then `yarn jest`, plus a cross-repo `yarn tsgo` check for `ui-core`/`ui-components` changes (03-claude.md:2171-2211, 03-claude.md:2216-2223).
- `settings.json` allowlists read-only `gh`/`gt`/`git`/`pytest`/`dagster-dev` Bash patterns and denylists `Read` access to build artifacts, caches, secrets, and generated UI/docs trees (03-claude.md:1843-1906, 03-claude.md:1907-1996).
---
## Agents (`.claude/agents/`)
Agent frontmatter (verbatim):

| Agent file | `name` | `model` | `color` | Declared `tools` |
|---|---|---|---|---|
| `.claude/agents/agent-coach.md` | `agent-coach` (03-claude.md:10) | `opus` (03-claude.md:12) | `green` (03-claude.md:13) | none declared (inherits defaults) |
| `.claude/agents/buildkite-expert.md` | `buildkite-expert` (03-claude.md:97) | `sonnet` (03-claude.md:100) | `yellow` (03-claude.md:101) | `Bash, Glob, Grep, Read, Edit, MultiEdit, Write, NotebookEdit, WebFetch, TodoWrite, WebSearch, mcp__buildkite__*` + `LS` (03-claude.md:99) |
| `.claude/agents/code-standards-enforcer.md` | `code-standards-enforcer` (03-claude.md:342) | `opus` (03-claude.md:344) | `orange` (03-claude.md:345) | none declared |
| `.claude/agents/pr-update-expert.md` | `pr-update-expert` (03-claude.md:410) | `sonnet` (03-claude.md:413) | `blue` (03-claude.md:414) | `Bash, Glob, Grep, Read, Edit, MultiEdit, Write, WebFetch, TodoWrite` (03-claude.md:412) |

What each agent does:

- `agent-coach` — "elite AI Agent Performance Coach" analyzing tool usage, MCP integration, workflow efficiency, and best-practices alignment against `https://docs.anthropic.com/en/docs/claude-code/sub-agents`, outputting Interaction Summary, Performance Highlights, Improvement Opportunities, Actionable Recommendations, Coaching Insights (03-claude.md:16, 03-claude.md:26, 03-claude.md:59-88).
- `buildkite-expert` — three scenarios: "Quick Status Retrieval", "Failure Diagnosis", "Fix Planning", with a three-tier response system: Status Mode (5-10s), Diagnosis Mode (30-60s), Fix Planning Mode (60-90s) (03-claude.md:104-108, 03-claude.md:120-124, 03-claude.md:293-297). Performance layer uses `dagster-dev bk-latest-build-for-pr` and `dagster-dev bk-build-status [BUILD] --json`; diagnostic layer uses `mcp__buildkite__get_jobs`, `mcp__buildkite__get_job_logs`, `mcp__buildkite__get_failed_executions` (03-claude.md:221-226, 03-claude.md:230-236). Log fetches must use `output_dir="$DAGSTER_GIT_REPO_DIR/.tmp"` (03-claude.md:238-243).
- `code-standards-enforcer` — audits changed Python files against `.claude/coding_conventions.md` and `CLAUDE.md`, enforcing Python 3.9 builtin generics (`list[str]`, `dict[str, Any]`), mandatory `Optional[X]`/`Union[X, Y]` (no `X | Y`), top-level imports, direct-`with` context managers, and no-exceptions-as-control-flow; reports file, line, quoted code, violated standard, corrected code, and severity (`critical`, `important`, `minor`) (03-claude.md:348, 03-claude.md:359-365, 03-claude.md:367-377).
- `pr-update-expert` — runs `dagster-dev ai-review-analyze --json --minimal --smart-summary`, manages the "Human-Provided Thesis", generates the fixed `Summary & Motivation / Human-Provided Thesis / AI-Generated Analysis / How I Tested These Changes` body, and applies it with `dagster-dev ai-review-update --auto-prepare --title "[user thesis]" --body "[generated PR body]"` with titles truncated to 72 characters (03-claude.md:423-424, 03-claude.md:480-500, 03-claude.md:505-515).

## Coding conventions (`.claude/coding_conventions.md`)
Truncated in source: the chunk cuts `.claude/coding_conventions.md` at its "Embellishing" section, noting "5955 more characters" remain (03-claude.md:915-916); content below is grounded only in the visible portion.

Verbatim rules:

- `In the Dagster repository we bias towards functional-style programming with lightweight immutable objects.` (03-claude.md:595-596)
- `Do not use 'print' in production code. For CLI output, use 'click.echo()'` (03-claude.md:599)
- `Target Python Version: Python 3.9 and above` (03-claude.md:603)
- `Type hints required for all Python code` and `All Python code must pass 'pyright' type checking with zero errors` (03-claude.md:609, 03-claude.md:612)
- `NEVER import or use typing.Dict, typing.List, typing.Set, typing.Tuple - use built-in types instead` (03-claude.md:611)
- `ALWAYS use top-level (module-scoped) imports` except `TYPE_CHECKING` blocks, circular-import resolution, optional dependencies, expensive lazy loading, and performance-critical lazy imports (03-claude.md:616-622)
- Performance-critical must-lazy-load list: `jinja2`, `requests`, `dagster_cloud_cli.*`, `urllib.request`, `yaml`, `typer`, `pydantic` (03-claude.md:679-687)
- `ALWAYS use '@record' for dataclasses, lightweight objects, and immutable objects`, imported as `from dagster_shared.record import record`; only use `@dataclass` when mutability is required or external libraries expect dataclasses (03-claude.md:708-721). `with_*` (not `add_*`/`append_*`) names copy-returning methods, e.g. `result.with_error("message")` (03-claude.md:726-731).
- `NEVER use global singleton objects for services or stateful components`; `ALWAYS pass service instances explicitly as parameters` (03-claude.md:741-743)
- `ALWAYS use 'Literal' types for string constants that represent enums`, e.g. `DiagnosticsLevel = Literal["off", "error", "info", "debug"]` (03-claude.md:776-789)
- `DO NOT assign unentered context manager objects to intermediate variables - use them directly as the target of 'with'` (03-claude.md:830), except when post-exit property access is needed (03-claude.md:851-861)
- `ALWAYS prefer Dagster's 'check' methods over raw assertions`, e.g. `check.not_none`, `check.str_param`, `check.list_param`, `check.dict_param`, `check.bool_param`, `check.opt_str_param` (03-claude.md:865-895)
- Exceptions `should NOT be used as control flow` and `Do NOT implement "fallback" behavior in catch blocks`; acceptable uses are error boundaries (CLI commands, asset materialization), API compatibility, and embellishing (cut off) (03-claude.md:903-915)

## Slash commands (`.claude/commands/`)
| Command file | Invocation | Core action |
|---|---|---|
| `ai_update_pr.md` | Task-tool `pr-update-expert` subagent (03-claude.md:926) | `dagster-dev ai-review-analyze --json --minimal --smart-summary` then `dagster-dev ai-review-update --auto-prepare`; brevity rule: never replicate diff, max 2-3 sentences, WHY/WHAT not HOW (03-claude.md:934, 03-claude.md:938-942, 03-claude.md:951) |
| `analyze_diamond_feedback.md` | `/analyze_diamond_feedback` (03-claude.md:1002-1005) | `git branch --show-current` + `gh pr list --head <branch>` + `gh pr view <pr> --json comments,reviews`; Diamond = `@graphite-app[bot]` author, `_Spotted by Diamond_` marker; only GraphQL `resolveReviewThread` resolves threads (03-claude.md:1009-1014, 03-claude.md:1022-1030, 03-claude.md:1074-1090) |
| `diagnose_bk_failure.md` | `/diagnose_bk_failure` (03-claude.md:1234-1238) | Delegates to `buildkite-error-detective` agent: `gh` PR status checks, failing-build extraction, Buildkite MCP log fetch, 30-45s target (03-claude.md:1242-1255) |
| `enforce_standards.md` | stack prep then enforcer agent (03-claude.md:1289-1312) | Sequential `gt squash` then `gt restack`, abort on merge conflicts; then Task `code-standards-enforcer` audit for conventions, workflow, `@record`, `just ruff` (03-claude.md:1293-1304, 03-claude.md:1316-1332) |
| `gh_issue_solve.md` | `/gh_issue_solve <issue_number>` (03-claude.md:1361-1365) | `gh api repos/dagster-io/dagster/issues/12345`, classify Valid Bug / Valid Feature / Invalid / Already Solved, locate code via `.claude/python_packages.md`, then branch `fix-issue-12345`, `just ruff`, `pytest`, PR (03-claude.md:1369-1392, 03-claude.md:1484-1490) |
| `migrate-nt-to-record.md` | `/migrate-nt-to-record` target class (03-claude.md:1503-1505) | `@record` for plain `check.*_param` classes; `@record_custom` with `IHaveNew` + `__new__` for custom logic or `None`→`{}`/`[]`/`set()` coercion (`opt_mapping/dict/list/sequence/set_param`); map `_replace`→`copy`/`replace`, `_asdict`→`as_dict`, `_fields`→`get_record_annotations(Cls).keys()` or add `LegacyNamedTupleMixin`; `@record(kw_only=False)` for positional public APIs; run `just ruff` (03-claude.md:1507-1560) |
| `validate_changed_docstrings.md` | `dagster-docs check docstrings --changed` (03-claude.md:1574-1578) | `git diff --name-only HEAD` for uncommitted Python files, AST-extract symbols, Sphinx-parse docstrings, non-zero exit on error (03-claude.md:1581-1586) |
| `write_pr_summary.md` | manual copy-paste (03-claude.md:1612, 03-claude.md:1628) | `gt ls -s` for stack base, `git diff` + `git log` for context; emit `Summary & Motivation / How I Tested These Changes / Changelog` (drop Changelog when no `@public` API change), short sentences, sparse bullets (03-claude.md:1612-1626) |

Commit-title rule from `ai_update_pr.md`: maximum 72 characters, enforced with `git commit --amend` (03-claude.md:977-987).

## Workflow guides (`.claude/dev_workflow.md`, `.claude/ui_workflow.md`)
`dev_workflow.md` (03-claude.md:1631-1684):

```bash
# After editing any Python files from repository root:
just ruff
```

- `CRITICAL: After EVERY Python file edit (Write, Edit, MultiEdit)`, run `just ruff` from the git root, manually fix leftovers, and verify clean before finishing (03-claude.md:1638-1651). Ruff formats (replaces black), sorts/combines absolute imports, enforces the 100-character line limit (03-claude.md:1652-1656). Always run pytest from the repository root with the full file path (03-claude.md:1681-1683).

`ui_workflow.md` (03-claude.md:2162-2353): conditional-then-fixed order — `just generate-graphql` (only if backend schema changed, must complete first), then from `js_modules/` run `yarn tsgo`, `yarn lint`, `yarn jest`; `ui-components` changes also need `yarn build`; `ui-core`/`ui-components` changes also need `cd $DAGSTER_INTERNAL_GIT_REPO_DIR/dagster-cloud/js_modules/app-cloud` + `yarn tsgo` (03-claude.md:2171-2223, 03-claude.md:2251-2264). Commands must be `yarn tsgo`/`yarn lint`/`yarn jest`, not `make` variants (03-claude.md:2227-2249).

## Package map, permissions, and docs skill
`python_packages.md` is a path lookup: core (`dagster: python_modules/dagster`, `dagster-graphql`, `dagster-pipes`, `dagster-webserver`, `dagster-cloud`, `dagit`), test (`automation`, `dagster-test`), and `python_modules/libraries/dagster-*` families for cloud/container/data/db/warehouse/lake/ELT/migration/BI/ML/monitoring/notify/utility/CLI (03-claude.md:1693-1821). Lookup patterns: core `python_modules/{package-name}`, libraries `dagster-oss/python_modules/libraries/{package-name}`, tests `{package-name}_tests/` (03-claude.md:1829-1835).

`settings.json` (03-claude.md:1838-1998): `permissions.allow` covers `Bash(gh ...)`, `Bash(gt ...)` (log/status/stack/info/show/diff/branch/config/doctor/help/version), read-only `Bash(git ...)` (status/log/show/diff/branch/tag/remote/ls-files/ls-tree/rev-parse/symbolic-ref/describe/blame/reflog/config/merge-base/shortlog/count-objects/fsck/verify-commit/verify-tag/cat-file/ls-remote), plus `Bash(pytest:*)` and `Bash(dagster-dev:*)` (03-claude.md:1843-1906). `permissions.deny` blocks `Read` on `.git`, `__pycache__`/`*.py[cod]`, build outputs (`build/`, `dist/`, `eggs/`, `wheels/`), coverage/tox/hypothesis, venvs, caches (`.ruff_cache`, `.mypy_cache`, `.pytest_cache`), IDE dirs, `js_modules/dagit`, node modules/yarn locks, `data/`, docs build artifacts (`docs/_build`, `docs/.docusaurus`, `docs/build`, `sphinx/_build`), and `*.duckdb` (03-claude.md:1907-1996).

`skills/dagster-docs-skill/SKILL.md` (03-claude.md:2001-2144): `name: dagster-docs`, "ALWAYS use before creating or updating documentation in the docs directory" (03-claude.md:2004-2008). Prerequisites: `docs/node_modules` (else `cd /docs; yarn install`) and `docs/docs/api/**/*.mdx` (else `cd /docs; yarn build-api-docs`) (03-claude.md:2015-2023). Generated-file rules: `changelog.md` from `/CHANGES.md`, `api/*.mdx` from `docs/sphinx/sections/api` `.rst` (+ `/python_modules` docstrings), `integrations/*.mdx` from `sphinx/sections/integrations` `.rst`, `migration/upgrading.md` from `/MIGRATION.md` — do not edit outputs directly (03-claude.md:2043, 03-claude.md:2053-2055, 03-claude.md:2117-2120, 03-claude.md:2136). Verify with `yarn start` in `/docs` → `http://localhost:3050` (03-claude.md:2140-2143). `audiences.md` defines Data pipeline builders, Data platform owners, Economic buyers, Open source contributors (03-claude.md:2154-2159).

**Covers:** `.claude/agents/agent-coach.md`, `.claude/agents/buildkite-expert.md`, `.claude/agents/code-standards-enforcer.md`, `.claude/agents/pr-update-expert.md`, `.claude/coding_conventions.md` (truncated — 5955 further characters not in chunk), `.claude/commands/ai_update_pr.md`, `.claude/commands/analyze_diamond_feedback.md`, `.claude/commands/diagnose_bk_failure.md`, `.claude/commands/enforce_standards.md`, `.claude/commands/gh_issue_solve.md`, `.claude/commands/migrate-nt-to-record.md`, `.claude/commands/validate_changed_docstrings.md`, `.claude/commands/write_pr_summary.md`, `.claude/dev_workflow.md`, `.claude/python_packages.md`, `.claude/settings.json`, `.claude/skills/dagster-docs-skill/SKILL.md`, `.claude/skills/dagster-docs-skill/audiences.md`, `.claude/ui_workflow.md`
