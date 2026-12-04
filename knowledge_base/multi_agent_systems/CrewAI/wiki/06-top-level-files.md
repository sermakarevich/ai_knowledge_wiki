[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# top-level-files
**In one sentence:** The top-level files define workspace-wide editor, test-environment, ignore, lint/typecheck, interpreter, contributor, pytest-bootstrap, and docs-translation conventions for the crewAI monorepo.
## Key points
- `.editorconfig` enforces UTF-8, LF line endings, final newline, and trailing-whitespace trimming for all files, with 2-space indents for Python (`.editorconfig:10-22`).
- `.env.test` supplies fake local/CI credentials for LLM providers, search/scrape tools, databases, and CrewAI platform endpoints so tests mimic GitHub Actions (`.env.test:39-43`, `.env.test:76-84`, `.env.test:116-142`, `.env.test:156-157`).
- `.env.test` documents that `CREWAI_PLATFORM_INTEGRATION_TOKEN` must stay unset because setting it breaks three `test_context.py` platform-token assertions (`.env.test:147-155`).
- `.env.test` pins test-mode flags `CREWAI_DISABLE_TELEMETRY=true`, `OTEL_SDK_DISABLED=true`, `CREWAI_TESTING=true`, `CREWAI_TRACING_ENABLED=false`, plus `PYTEST_VCR_RECORD_MODE=none` and `PYTHONUNBUFFERED=1` (`.env.test:170-173`, `.env.test:179`, `.env.test:187`).
- `.gitignore` excludes local, build, cache, secret, and snapshot artifacts including `.env`, `dist/`, `.venv`, `.crewai/*`, `secrets/*`, and frozen `docs_crew/` output (`.gitignore:197-198`, `.gitignore:214`, `.gitignore:225`, `.gitignore:228`).
- `.pre-commit-config.yaml` runs local `ruff`, `ruff-format`, and `mypy` hooks via `uv run` with OS-aware venv activation, plus `uv-lock`, `pip-audit` (pre-push), and `commitizen` hooks (`.pre-commit-config.yaml:237-255`, `.pre-commit-config.yaml:256-259`, `.pre-commit-config.yaml:262-302`, `.pre-commit-config.yaml:303-308`).
- `conftest.py` bootstraps pytest with `.env.test` loading, vcrpy aiohttp/httpx compat patches, Bedrock host normalization, header/body filtering, and autouse fixtures that isolate event-bus, tracing, and storage state (conftest.py truncated — see note below).
- `AGENTS.md` and `DOCS_TRANSLATIONS.md` set contributor rules: Python idioms/minimal diffs, `message_content_text()` for multimodal `LLMMessage.content`, MDX edits under `docs/edge/en/`, and `ar`/`ko`/`pt-BR` translation sync (`AGENTS.md:338-347`, `AGENTS.md:355-364`, `DOCS_TRANSLATIONS.md:678-681`, `DOCS_TRANSLATIONS.md:700-709`).
---
## .editorconfig
Workspace formatting defaults (`.editorconfig:10-22`):

```ini
root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
trim_trailing_whitespace = true

[*.py]
indent_style = space
indent_size = 2
```

**Covers:** `.editorconfig`

## .env.test
Test environment that mimics GitHub Actions CI (`.env.test:28-33`). Fake values only; no real secrets.

| Group | Variables (exact names) |
|---|---|
| LLM providers (`.env.test:39-43`) | `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, `AZURE_API_KEY`, `OPENROUTER_API_KEY` |
| AWS (`.env.test:48-50`) | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION=us-east-1` |
| Azure OpenAI (`.env.test:55-59`) | `AZURE_ENDPOINT`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, `AZURE_API_VERSION=2024-02-15-preview`, `OPENAI_API_VERSION=2024-02-15-preview` |
| OpenAI base URLs (`.env.test:70-71`) | `OPENAI_BASE_URL=https://api.openai.com/v1`, `OPENAI_API_BASE=https://api.openai.com/v1` |
| Search/scrape (`.env.test:76-84`) | `SERPER_API_KEY`, `EXA_API_KEY`, `BRAVE_API_KEY`, `FIRECRAWL_API_KEY`, `TAVILY_API_KEY`, `SERPAPI_API_KEY`, `SERPLY_API_KEY`, `LINKUP_API_KEY`, `PARALLEL_API_KEY` |
| Exa (`.env.test:89`) | `EXA_BASE_URL=https://api.exa.ai` |
| Scraping/automation (`.env.test:94-111`) | `BRIGHT_DATA_API_KEY`, `BRIGHT_DATA_ZONE`, `BRIGHTDATA_API_URL`, `BRIGHTDATA_DEFAULT_TIMEOUT=600`, `BRIGHTDATA_DEFAULT_POLLING_INTERVAL=1`, `OXYLABS_USERNAME`, `OXYLABS_PASSWORD`, `SCRAPFLY_API_KEY`, `SCRAPEGRAPH_API_KEY`, `BROWSERBASE_API_KEY`, `BROWSERBASE_PROJECT_ID`, `HYPERBROWSER_API_KEY`, `MULTION_API_KEY`, `APIFY_API_TOKEN` |
| Databases/vector stores (`.env.test:116-142`) | `SINGLESTOREDB_URL`, `SINGLESTOREDB_HOST`, `SINGLESTOREDB_PORT`, `SINGLESTOREDB_USER`, `SINGLESTOREDB_PASSWORD`, `SINGLESTOREDB_DATABASE`, `SINGLESTOREDB_CONNECT_TIMEOUT=30`, `SNOWFLAKE_USER`, `SNOWFLAKE_PASSWORD`, `SNOWFLAKE_ACCOUNT`, `SNOWFLAKE_WAREHOUSE`, `SNOWFLAKE_DATABASE`, `SNOWFLAKE_SCHEMA`, `WEAVIATE_URL`, `WEAVIATE_API_KEY`, `EMBEDCHAIN_DB_URI=sqlite:///test.db`, `DATABRICKS_HOST`, `DATABRICKS_TOKEN`, `DATABRICKS_CONFIG_PROFILE`, `MONGODB_URI` |
| CrewAI platform (`.env.test:156-157`) | `CREWAI_PERSONAL_ACCESS_TOKEN=fake-personal-token`, `CREWAI_PLUS_URL=https://fake.crewai.com` (`CREWAI_PLATFORM_INTEGRATION_TOKEN` intentionally commented out, `.env.test:147-155`) |
| Other services (`.env.test:163-165`) | `ZAPIER_API_KEY`, `PATRONUS_API_KEY`, `MINDS_API_KEY`, `HF_TOKEN` |
| Flags/modes (`.env.test:170-179`, `.env.test:187`) | `CREWAI_DISABLE_TELEMETRY=true`, `OTEL_SDK_DISABLED=true`, `CREWAI_TESTING=true`, `CREWAI_TRACING_ENABLED=false`, `PYTEST_VCR_RECORD_MODE=none`, `PYTHONUNBUFFERED=1` |

Notable verbatim comment (`.env.test:147-155`):

```text
# setting CREWAI_PLATFORM_INTEGRATION_TOKEN causes these test to fail:
#FAILED tests/test_context.py::TestPlatformIntegrationToken::test_platform_context_manager_basic_usage - AssertionError: assert 'fake-platform-token' is None
#FAILED tests/test_context.py::TestPlatformIntegrationToken::test_context_var_isolation_between_tests - AssertionError: assert 'fake-platform-token' is None
#FAILED tests/test_context.py::TestPlatformIntegrationToken::test_multiple_sequential_context_managers - AssertionError: assert 'fake-platform-token' is None
#CREWAI_PLATFORM_INTEGRATION_TOKEN=fake-platform-token
```

**Covers:** `.env.test`

## .gitignore
Excludes generated, local-only, and secret paths (`.gitignore:193-228`):

```text
.DS_Store
.pytest_cache
__pycache__
dist/
.env
.idea
docs_crew/
chroma.sqlite3
.venv
crew_tasks_output.json
.mypy_cache
.ruff_cache
.claude
.codex
.crewai/memory
blogs/*
secrets/*
UNKNOWN.egg-info/
demos/*
.crewai/*
```

Full list also includes `assets/*`, `test/`, `old_en.json`, `db/`, `test.py`, `rc-tests/*`, `*.pkl`, `temp/*`, `.vscode/*`, `.codesight`, `test_flow.html`, `crewairules.mdc`, `plan.md`, `conceptual_plan.md`, `build_image`, and `chromadb-*.lock` (`.gitignore:193-228`).

**Covers:** `.gitignore`

## .pre-commit-config.yaml
Local lint/format/typecheck hooks run per Python file via OS-aware venv activation (`.pre-commit-config.yaml:237-255`):

```yaml
- id: ruff
  entry: bash -c 'case "$OSTYPE" in msys*|cygwin*|win32*) source .venv/Scripts/activate ;; *) source .venv/bin/activate ;; esac && uv run ruff check --config pyproject.toml "$@"' --
  types: [python]
- id: ruff-format
  entry: bash -c 'case "$OSTYPE" in msys*|cygwin*|win32*) source .venv/Scripts/activate ;; *) source .venv/bin/activate ;; esac && uv run ruff format --config pyproject.toml "$@"' --
  types: [python]
- id: mypy
  entry: bash -c 'case "$OSTYPE" in msys*|cygwin*|win32*) source .venv/Scripts/activate ;; *) source .venv/bin/activate ;; esac && uv run mypy --config-file pyproject.toml "$@"' --
  types: [python]
  exclude: ^(lib/crewai/src/crewai/cli/templates/|lib/cli/src/crewai_cli/templates/|lib/cli/tests/|lib/crewai/tests/|lib/crewai-tools/tests/|lib/crewai-files/tests/|lib/devtools/tests/)
```

| Hook | Source / schedule |
|---|---|
| `uv-lock` (`.pre-commit-config.yaml:256-259`) | `https://github.com/astral-sh/uv-pre-commit`, `rev: 0.11.3` |
| `pip-audit` (`.pre-commit-config.yaml:262-302`) | local, `stages: [pre-push, manual]`, `pass_filenames: false`, `uv run pip-audit --skip-editable` with a long `--ignore-vuln` list kept in sync with `.github/workflows/vulnerability-scan.yml` |
| `commitizen` + `commitizen-branch` (`.pre-commit-config.yaml:303-308`) | `https://github.com/commitizen-tools/commitizen`, `rev: v4.10.1`; branch check runs at `pre-push` |

**Covers:** `.pre-commit-config.yaml`

## .python-version
Pins the interpreter (`.python-version:314`):

```text
3.13
```

**Covers:** `.python-version`

## AGENTS.md
Contributor instructions for CrewAI OSS (Python framework for AI agents/agentic systems) (`AGENTS.md:322-323`): follow Python idioms, keep existing structure, unit-test behavior not implementation, document public APIs, suggest `docs/` changes, apply DRY/YAGNI, keep diffs minimal (`AGENTS.md:327-333`).

Multimodal message rule — `LLMMessage.content` is `str | list[dict[str, Any]] | None`; never `str()` it; collapse with helper (`AGENTS.md:338-347`):

```python
from crewai.utilities.agent_utils import message_content_text

text = message_content_text(msg)  # "" for None; joined text for a parts list
```

Docs rules (`AGENTS.md:355-364`): edit MDX under `docs/edge/en/*` (reference from `docs/docs.json` if needed); never modify `docs/v*/` frozen snapshots; never delete/rename `docs/images/`; preview with `cd docs && mintlify dev`, link-check with `cd docs && mintlify broken-links`; sync to `ar`, `ko`, `pt-BR` per `DOCS_TRANSLATIONS.md`.

**Covers:** `AGENTS.md`

## conftest.py
Workspace pytest bootstrap (`conftest.py:370` — file truncated in chunk, see note). Visible behavior:

- `_patch_vcrpy_aiohttp_compat()` restores `aiohttp.streams.AsyncStreamReaderMixin` and rebuilds `MockClientResponse.__init__` from the live `ClientResponse` signature (defaulting keyword-only args to `None`, stub `stream_writer`, cached loop) to survive aiohttp 3.14.0 changes (`conftest.py:385-473`).
- Loads `.env.test` then `.env` via `load_dotenv` (`conftest.py:484-487`).
- Normalizes Bedrock hosts to `bedrock-runtime.vcr.amazonaws.com` for cross-region cassette matching via `bedrock_host_matcher` (`conftest.py:489-503`).
- Patches VCR httpx request/response serialization to handle binary bodies (base64 fallback) and set `response._content` to avoid `ResponseNotRead` (`conftest.py:506-556`).
- Autouse fixtures: `cleanup_event_handlers` clears sync/async event-bus handlers; `reset_tracing_state` drops the tracing singleton/context; `reset_event_state` resets emission counter/context; `setup_test_environment` provisions a temp `CREWAI_STORAGE_DIR` and sets `CREWAI_TESTING=true`, popping test env vars afterward (`conftest.py:559-654`).
- Truncated portion (not verified): the chunk cuts off at `HEADERS_TO_FILTER` (around line 656+) with `7166 more characters` withheld, so header-filter map contents, cassette/vcr config, and any remaining fixtures below that point are not covered here.

**Covers:** `conftest.py` (partially; tail truncated in source chunk)

## DOCS_TRANSLATIONS.md
After English docs changes, sync the same updates to Arabic (`ar`), Korean (`ko`), and Brazilian Portuguese (`pt-BR`) (`DOCS_TRANSLATIONS.md:678-681`).

| Step | Rule |
|---|---|
| 1. Find changed files (`DOCS_TRANSLATIONS.md:683-698`) | `git diff --name-only HEAD -- docs/edge/en/`, `git diff --name-only main...HEAD -- docs/edge/en/`, `git status --porcelain docs/edge/en/`; only `*.mdx` under `docs/edge/en/`; never edit `docs/v*/` |
| 2. Map targets (`DOCS_TRANSLATIONS.md:700-709`) | For `docs/edge/en/<path>.mdx`, update/create `docs/edge/ar/<path>.mdx`, `docs/edge/ko/<path>.mdx`, `docs/edge/pt-BR/<path>.mdx`; add `docs/docs.json` nav entries for new pages |
| 3. Translate (`DOCS_TRANSLATIONS.md:711-723`) | Same semantic change from English source; translate prose/frontmatter (`title`, `description`, `sidebarTitle`); keep MDX/JSX, code, URLs, identifiers; keep Agent/Crew/Task/Flow/LLM/API/CLI/MCP in English where appropriate; rewrite `/en/` links to `/{lang}/`; no translator notes |
| 4. Verify (`DOCS_TRANSLATIONS.md:725-731`) | Optional `cd docs && mintlify broken-links`; commit English + locale files together |

**Covers:** `DOCS_TRANSLATIONS.md`
