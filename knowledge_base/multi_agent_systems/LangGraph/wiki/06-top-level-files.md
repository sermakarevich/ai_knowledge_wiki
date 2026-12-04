> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# top-level-files
**In one sentence:** The repository-root support files define ignored build/tooling artifacts, markdown lint rules, and monorepo contributor instructions including the library list and dependency map.
## Key points
- The component covers three root files — `.gitignore`, `.markdownlint.json`, and `AGENTS.md` — with no other root config, license, or build files present in this chunk (06-top-level-files.md:5).
- `.gitignore` excludes Python, packaging, test, environment, and editor artifacts so they are never committed, including `__pycache__/`, `*.py[cod]`, `build/`, `dist/`, `.venv`, and `.vscode/` (.gitignore:1-13).
- `.gitignore` separately excludes Node/JS and repo tooling outputs such as `node_modules/`, `.turbo`, `.vercel`, and `.worktrees/` (.gitignore:104-110).
- `.markdownlint.json` disables seven lint rules and narrows one, configuring `MD024` to `siblings_only` and `MD046` to `fenced` code style (.markdownlint.json:2-14).
- `AGENTS.md` declares the repository a monorepo where each library lives in a subdirectory under `libs/` (AGENTS.md:3).
- `AGENTS.md` requires running `make format`, `make lint`, and `make test` in the changed library directory before creating a pull request, with targeted runs via the `TEST` variable (AGENTS.md:13-21).
- `AGENTS.md` enumerates eight libraries and their roles plus a production dependency map showing `checkpoint` feeding `checkpoint-postgres`, `checkpoint-sqlite`, `prebuilt`, and `langgraph`, and `sdk-py` feeding `langgraph` and `cli` (AGENTS.md:29-60).
- `AGENTS.md` forbids Sphinx-style double-backtick formatting and requires single backticks for inline code in docstrings and comments (AGENTS.md:64).
---
## .gitignore
Excludes local-only artifacts from version control across Python, packaging, test, environment, and editor categories.

Verbatim excerpt (header and Python ignores):
```gitignore
.vs/
.vscode/
.idea/
# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class
```

Verbatim excerpt (packaging and test/coverage ignores):
```gitignore
# Distribution / packaging
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
pip-wheel-metadata/
share/python-wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST
```

| Category in file | Examples |
|---|---|
| IDE / editor | `.vs/` (.gitignore:1), `.vscode/` (.gitignore:2), `.idea/` (.gitignore:3) |
| Byte-compiled | `__pycache__/` (.gitignore:5), `*.py[cod]` (.gitignore:6), `*$py.class` (.gitignore:7) |
| Distribution / packaging | `build/` (.gitignore:10), `dist/` (.gitignore:12), `*.egg-info/` (.gitignore:25), `*.egg` (.gitignore:27) |
| Installer / test / coverage | `pip-log.txt` (.gitignore:37), `.tox/` (.gitignore:43), `.coverage` (.gitignore:44), `.pytest_cache/` (.gitignore:52) |
| Environments / secrets | `.env` (.gitignore:78), `.env.*` (.gitignore:79), `*.pem` (.gitignore:83), `.venv` (.gitignore:85), `venv/` (.gitignore:88) |
| Type checkers | `.mypy_cache/` (.gitignore:94), `.dmypy.json` (.gitignore:96), `.pyre/` (.gitignore:99) |
| JS / tooling | `.vercel` (.gitignore:104), `.turbo` (.gitignore:105), `node_modules/` (.gitignore:106), `.worktrees/` (.gitignore:109) |

## .markdownlint.json
Configures markdown linting by turning off selected rules and constraining two rules.

Verbatim excerpt (full file):
```json
{
  "MD013": false,
  "MD024": {
    "siblings_only": true
  },
  "MD025": false,
  "MD033": false,
  "MD034": false,
  "MD036": false,
  "MD041": false,
  "MD046": {
    "style": "fenced"
  }
}
```

| Flag | Value | Effect stated in file |
|---|---|---|
| `MD013` (.markdownlint.json:2) | `false` | Rule disabled |
| `MD024` (.markdownlint.json:3-5) | `{"siblings_only": true}` | Only sibling duplicate headings checked |
| `MD025` (.markdownlint.json:6) | `false` | Rule disabled |
| `MD033` (.markdownlint.json:7) | `false` | Rule disabled |
| `MD034` (.markdownlint.json:8) | `false` | Rule disabled |
| `MD036` (.markdownlint.json:9) | `false` | Rule disabled |
| `MD041` (.markdownlint.json:10) | `false` | Rule disabled |
| `MD046` (.markdownlint.json:11-13) | `{"style": "fenced"}` | Code blocks must use fenced style |

## AGENTS.md
Contributor entry point for the monorepo: security hook, pre-PR checks, library inventory, dependency map, and docstring style rule.

Verbatim excerpt (monorepo declaration):
```md
This repository is a monorepo. Each library lives in a subdirectory under `libs/`.
```
(AGENTS.md:3)

Verbatim excerpt (pre-PR checks):
```md
When you modify code in any library, run the following commands in that library's directory before creating a pull request:

- `make format` – run code formatters
- `make lint` – run the linter
- `make test` – execute the test suite
```
(AGENTS.md:13-17)

Verbatim excerpt (targeted test variable):
```txt
TEST=path/to/test.py make test
```
(AGENTS.md:21)

Verbatim excerpt (dependency map):
```text
checkpoint
├── checkpoint-postgres
├── checkpoint-sqlite
├── prebuilt
└── langgraph

prebuilt
└── langgraph

sdk-py
├── langgraph
└── cli

sdk-js (standalone)
```
(AGENTS.md:46-60)

| Library (AGENTS.md:29-38) | Role stated in file |
|---|---|
| `checkpoint` | base interfaces for LangGraph checkpointers |
| `checkpoint-postgres` | Postgres implementation of the checkpoint saver |
| `checkpoint-sqlite` | SQLite implementation of the checkpoint saver |
| `cli` | official command-line interface for LangGraph |
| `langgraph` | core framework for building stateful, multi-actor agents |
| `prebuilt` | high-level APIs for creating and running agents and tools |
| `sdk-js` | JS/TS SDK for interacting with the LangGraph REST API |
| `sdk-py` | Python SDK for the LangGraph Server API |

Additional rules stated in `AGENTS.md`: use Corridor's `analyzePlan` tool when available before generating or modifying code and apply its security guidance (AGENTS.md:7-10); other pytest arguments can be supplied inside the `TEST` variable (AGENTS.md:24); changes to a library may impact all dependents shown in the map (AGENTS.md:62); do not use Sphinx-style double backticks, use single backticks for inline code in docstrings and comments (AGENTS.md:64).

**Covers:** `.gitignore`, `.markdownlint.json`, `AGENTS.md`
