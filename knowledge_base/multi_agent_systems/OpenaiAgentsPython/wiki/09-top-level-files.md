> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-level-files
**In one sentence:** Root-level files configure line endings, ignored paths, formatting, docs site, type checking, release automation, and contributor/security rules for the repo.
## Key points
- `.gitattributes` forces LF checkouts via `* text=auto eol=lf` so scripts and exact-content checks stay stable on Windows (`.gitattributes:2`).
- `.gitignore` (166 lines) excludes Python build output (`__pycache__/`, `*.py[cod]`, `dist/`, `*.egg-info/`), virtualenvs (`.venv`, `venv/`), caches (`.mypy_cache/`, `.ruff_cache/`, `.pytest_cache/`), and example runtime state such as Daytona audit/session files (`.gitignore:20-22`, `.gitignore:30-44`, `.gitignore:119-130`, `.gitignore:166-167`).
- `.prettierrc` sets `tabWidth: 4` with a `*.yml` override to `tabWidth: 2` (`.prettierrc:2-8`).
- `.release-please-manifest.json` pins the current release to `".": "0.23.1"` (`.release-please-manifest.json:2`).
- `AGENTS.md` / `CLAUDE.md` (215 lines each, both truncated in chunk) define the contributor guide with security checklist, mandatory skill usage, worktree/branch safety, and documentation tiers (`AGENTS.md:1`, `AGENTS.md:10`, `CLAUDE.md:1`).
- `mkdocs.yml` (377 lines, truncated) defines the `OpenAI Agents SDK` Material site, `mkdocstrings` Python handler sourced at `src/agents`, and `en`/`ja`/`ko` nav trees (`mkdocs.yml:1`, `mkdocs.yml:372-378`, `mkdocs.yml:393-400`).
- `pyrightconfig.json`, `release-please-config.json`, `PLANS.md`, and `SECURITY.md` set basic type checking on `src`+`tests` for Python 3.10, Python release automation, ExecPlan authoring rules, and private vulnerability reporting (`pyrightconfig.json:2-6`, `release-please-config.json:6-8`, `PLANS.md:1`, `SECURITY.md:5-9`).
---
## Line endings
`.gitattributes` (3 lines):
```
* text=auto eol=lf
```
Keeps checkouts as LF so scripts and exact-content checks stay stable on Windows (`.gitattributes:1-2`).
## Ignored paths
`.gitignore` (166 lines) groups (`.gitignore:1-181` in chunk):
| Group | Entries |
|---|---|
| macOS / bytecode | `.DS_Store`, `__pycache__/`, `**/__pycache__/`, `*.py[cod]`, `*$py.class` |
| Packaging | `.Python`, `build/`, `dist/`, `*.egg-info/`, `*.egg`, `MANIFEST` |
| Tests/coverage | `htmlcov/`, `.tox/`, `.coverage*`, `.pytest_cache/`, `coverage.xml` |
| Envs/tools | `.env*`, `.venv*`, `venv/`, `.mypy_cache/`, `.ruff_cache/`, `.idea/` |
| Runtime/state | `/components/`, `statestore-postgres.yaml*`, `examples/sandbox/extensions/daytona/usaspending_text2sql/.audit_log.jsonl`, `tmp/`, `plans/`, `.vercel` |
## Formatting
`.prettierrc` (11 lines):
```json
{
    "tabWidth": 4,
    "overrides": [
        {
            "files": "*.yml",
            "options": {
                "tabWidth": 2
            }
        }
    ]
}
```
(`.prettierrc:1-11`).
## Release version pin
`.release-please-manifest.json` (4 lines):
```json
{
  ".": "0.23.1"
}
```
(`.release-please-manifest.json:1-4`).
## Contributor guides
`AGENTS.md` (215 lines) and `CLAUDE.md` (215 lines) contain the same `# Contributor Guide` with Table of Contents Policies, Code Review, Project Structure, Operation Guide (`AGENTS.md:1-7`, `CLAUDE.md:1-7`). Quoted routes include `$implementation-strategy`, `$implementation-final-review`, `$code-change-verification`, `$openai-knowledge`, `$pr-draft-summary`, `$release-candidate-prep` (`AGENTS.md:34-43`); work-status tokens `RUNNING` / `COMPLETE` / `NEEDS_DECISION`; worktree/branch safety defaulting to current checkout; docs-release timing and Editorial/Content/Structural verification tiers. Both files were truncated in the chunk after the Structural-tier paragraph (`... (truncated, 26241 more characters)`), so review rules, structure guide, and operation guide bodies beyond that point are not covered here.
## Docs site
`mkdocs.yml` (377 lines, truncated after `ko` nav):
```yaml
site_name: OpenAI Agents SDK
theme:
  name: material
repo_name: openai-agents-python
repo_url: https://github.com/openai/openai-agents-python
plugins:
  - search
  - mkdocstrings:
      handlers:
        python:
          paths: ["src/agents"]
```
(`mkdocs.yml:1-10`, `mkdocs.yml:369-378`). The `i18n` plugin builds `en` (default), `ja`, and `ko` nav trees covering Intro/Quickstart/Config plus Agents, Sandbox, Realtime, Voice, Models, Tools, Guardrails, Sessions, MCP, Tracing, Testing, and full API Reference (`mkdocs.yml:393-550`). File was cut with `... (truncated, 3159 more characters)`, so remaining `ko` nav and trailing config are not covered here.
## ExecPlan rules
`PLANS.md` (101 lines) defines an ExecPlan as a self-contained living spec for multi-step work (`PLANS.md:1-8`), requires Progress / Surprises & Discoveries / Decision Log / Outcomes & Retrospective sections (`PLANS.md:57-61`), and prescribes the skeleton from Purpose through Interfaces and Dependencies (`PLANS.md:67-71`).
## Type checking
`pyrightconfig.json` (17 lines):
```json
{
  "include": ["src", "tests"],
  "exclude": [],
  "extraPaths": ["."],
  "pythonVersion": "3.10",
  "typeCheckingMode": "basic",
  "reportAttributeAccessIssue": "none"
}
```
Full file also silences `reportArgumentType`, `reportGeneralTypeIssues`, `reportMissingImports`, and related checks (`pyrightconfig.json:1-17`).
## Release automation
`release-please-config.json` (33 lines):
```json
{
  "release-type": "python",
  "always-update": true,
  "include-v-in-tag": true,
  "pull-request-title-pattern": "release: ${version}"
}
```
Also sets `bump-minor-pre-major: true`, `draft-pull-request: false`, an `extra-files` toml mapping for `uv.lock` `openai-agents` version, and `feat`/`fix` changelog sections (`release-please-config.json:5-33`).
## Security policy
`SECURITY.md` (43 lines) requires private reports via OpenAI's Coordinated Vulnerability Disclosure Policy with PGP contact, never public issues for undisclosed details (`SECURITY.md:5-10`); reports must list affected version/commit, component, impact/trust boundary, and synthetic-only reproduction with secrets redacted (`SECURITY.md:12-18`); scope covers agent execution, tools/MCP, sessions, tracing, Realtime/Voice, sandbox adapters, and build/CI/publishing (`SECURITY.md:20-24`); retry-delay availability reports trust OpenAI-controlled endpoints while SDK bypasses remain in scope (`SECURITY.md:26-32`).
**Covers:** `.gitattributes`, `.gitignore`, `.prettierrc`, `.release-please-manifest.json`, `AGENTS.md`, `CLAUDE.md`, `mkdocs.yml`, `PLANS.md`, `pyrightconfig.json`, `release-please-config.json`, `SECURITY.md`
