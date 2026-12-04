> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-Level Files
**In one sentence:** The repository-root files define contributor workflow, hygiene, licensing, security, citation, and v2-to-v3 migration rules rather than runtime code.
## Key points
- `AGENTS.md` / `CLAUDE.md` mandate Hatch for environments (`hatch --version`, `hatch -e test run python SCRIPT.py`) and forbid running `python`/`pip` directly (13-top-level-files.md:259-281).
- `AGENTS.md` fixes quality gates as `hatch run test:unit`, `hatch run test:integration`, `hatch run test:types`, and `hatch run fmt`, with mypy targeting Python 3.12 while the package floor stays 3.10 (13-top-level-files.md:285-307).
- Every user-facing PR must add a release note via `hatch run release-note SHORT_DESCRIPTION` edited under `releasenotes/notes/` in reStructuredText (13-top-level-files.md:309-315).
- `.pre-commit-config.yaml` wires `fail_fast: true` with `pre-commit-hooks`, `ruff-pre-commit` (`ruff-check --fix`, `ruff-format`), a local `release-note-backticks` check, `codespell`, and `actionlint-docker` (13-top-level-files.md:202-250).
- `.gitattributes` marks `docs-website/**` as `linguist-documentation` so ~5,700 `.mdx` files do not misclassify the repo as MDX instead of Python (13-top-level-files.md:9-13).
- `licenserc.toml` + `license-header.txt` enforce the Apache-2.0 header (`SPDX-License-Identifier: Apache-2.0`, `2022-present deepset GmbH <info@deepset.ai>`) with a broad excludes list covering docs, examples, and metadata formats (13-top-level-files.md:536-576).
- `SECURITY.md` scopes pipeline YAML/`Pipeline.loads()`/`import_class_by_name()`, snapshot resume, `LinkContentFetcher` SSRF, and prompt injection as trusted-environment / application-responsibility and therefore out of scope unless a bypass is shown (13-top-level-files.md:785-816).
- `MIGRATION.md` in this chunk is truncated after the OpenTelemetry/Datadog tracer moves (13-top-level-files.md:760-761), so only its leading v2.X-to-v3.0 breaking changes are visible here; `VERSION.txt` pins the snapshot at `3.4.0-rc0` (13-top-level-files.md:836-840).
---
## Repo Hygiene: `.gitattributes` and `.gitignore`
`.gitattributes` is 6 lines (13-top-level-files.md:6-13):

```
docs-website/** linguist-documentation
```

with the rationale that the Docusaurus site's ~5,700 `.mdx` files would otherwise dominate GitHub language statistics (13-top-level-files.md:9-13).

`.gitignore` is 179 lines (13-top-level-files.md:16-197). Notable groups (13-top-level-files.md:19-197):

| Group | Entries (verbatim) |
|---|---|
| Local run / Haystack artifacts | `qa.db`, `**/qa.db`, `**/*qa*.db`, `haystack/document_store/qa.db`, `**/mlruns/**`, `src`, `!docs-website/src/`, `models`, `saved_models`, `*_build`, `rest_api/file-upload/*`, `**/feedback_squad_direct.json`, `haystack/json-schemas`, `.haystack_debug` |
| Python / packaging | `__pycache__/`, `*.py[cod]`, `*.so`, `build/`, `dist/`, `*.egg-info/`, `*.egg`, `MANIFEST`, `*.manifest`, `*.spec` |
| Test / coverage | `htmlcov/`, `.tox/`, `.nox/`, `.coverage`, `.coverage.*`, `.cache`, `coverage.xml`, `.hypothesis/`, `.pytest_cache/` |
| Docs website | `docs-website/.docusaurus/`, `docs-website/build/`, `docs-website/node_modules/`, `docs-website/.cache-loader/`, `docs-website/.eslintcache`, `docs-website/.netlify/`, `docs-website/coverage/` |
| Envs / editors / misc | `.env`, `.venv`, `env/`, `venv/`, `.idea`, `.vscode`, `.mypy_cache/`, `.ruff_cache`, `.DS_Store`, `uv.lock`, `**/http_cache.sqlite` |

## Quality Gates: `.pre-commit-config.yaml`
49 lines, `fail_fast: true` (13-top-level-files.md:199-250):

```
fail_fast: true
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v6.0.0
    hooks:
      - id: check-ast
      - id: check-json
      - id: check-merge-conflict
      - id: check-shebang-scripts-are-executable
      - id: check-toml
      - id: check-yaml
      - id: end-of-file-fixer
      - id: mixed-line-ending
      - id: no-commit-to-branch
      - id: trailing-whitespace
        args: [--markdown-linebreak-ext=md, --markdown-linebreak-ext=mdx]
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.16.0
    hooks:
    - id: ruff-check
      args: [ --fix ]
    - id: ruff-format
      types_or: [python, pyi, jupyter, mdx]
  - repo: local
    hooks:
      - id: release-note-backticks
        name: release-note-backticks
        language: python
        entry: python scripts/release_note_backticks.py
        files: ^releasenotes/notes/.*\.yaml$
        types: [text]
  - repo: https://github.com/codespell-project/codespell
    rev: v2.4.1
    hooks:
      - id: codespell
        args: ["--toml", "pyproject.toml"]
        additional_dependencies:
          - tomli
  - repo: https://github.com/rhysd/actionlint
    rev: v1.7.10
    hooks:
      - id: actionlint-docker
        args: ["-ignore", "SC2102"]
```

## Agent and Contributor Workflow: `AGENTS.md` and `CLAUDE.md`
`AGENTS.md` is 134 lines titled "Haystack Guidelines for AI Agents" (13-top-level-files.md:252-388). `CLAUDE.md` is 2 lines containing only `@AGENTS.md` (13-top-level-files.md:425-429).

| Directive | Exact commands / parameters (13-top-level-files.md:259-315) |
|---|---|
| Environment | Hatch required: `hatch --version`; do not run `python` or `pip` directly |
| Run script | `hatch -e test run python SCRIPT.py` |
| Shell | `hatch -e test shell` |
| Temp deps | `uv pip install PACKAGE` (experiments only) |
| Prune env | `hatch env prune` |
| Unit tests | `hatch run test:unit` (prefer module or `-k`; full suite is large) |
| Integration tests | `hatch run test:integration` |
| Types | `hatch run test:types` (targets 3.12; floor in `requires-python` is 3.10; avoid `type: ignore`, casts, assertions without a why) |
| Format/lint | `hatch run fmt` |
| Release note | `hatch run release-note SHORT_DESCRIPTION`, then edit `releasenotes/notes/` |

PR rules (13-top-level-files.md:319-331): community contributors may have only one open PR at a time — check with `gh pr list --author @me` before opening one; also follow directory-specific `AGENTS.md` files under `docs-website/AGENTS.md`, `docs-website/docs/AGENTS.md`, `haystack/hooks/compaction/AGENTS.md`, `releasenotes/notes/AGENTS.md`, `test/AGENTS.md`.

API-design rules recorded verbatim (13-top-level-files.md:333-344): target the 3.0 API (`ToolInvoker`, `AsyncPipeline`, non-chat generators removed); serialize with `component_to_dict` / `default_from_dict` passing only present fields to `__init__()` with shallow copy and tools under `data`; keep optional params keyword-only after `*`; create clients/load models in idempotent `warm_up()`, not `__init__`; implement `run_async` only for a real async path (`asyncio.to_thread(component.run, ...)` fallback noted); pass explicit `required_variables`; subclass `Toolset` only when collection APIs match; read `State` via `state.data.get(...)` / `state.data[...]`; reuse splitter chunk metadata (`page_number`, `source_id`, `header`, `parent_headers`, split positions).

Docs, style, types, imports, config, and testing rules recorded verbatim (13-top-level-files.md:346-386): keep comments/docstrings current (`:param`, `:returns:`, `:raises ValueError:`); minimal runnable doc examples with `# >> ...` output; use keyword args for multi-parameter calls; `{placeholder}` logger templates with kwargs; prefix internals with `_`; fix types at source with coded `# type: ignore[...]`; use `T | None` not `Optional[T]`; top-level absolute `haystack...` imports in `haystack/components/` and `haystack/core/component/*.py`; `LazyImport` only for optional third-party deps; pass `allowed_modules=` / `HAYSTACK_DESERIALIZATION_ALLOWLIST` for YAML loads and never widen `haystack/core/serialization_security.py` in library code; centralize `DocumentStore` tests in `haystack/testing/document_store.py` mixins; define package exports via `__all__` in `__init__.py`; declare new deps in `pyproject.toml`.

## Citation, Conduct, and License: `CITATION.cff`, `code_of_conduct.txt`, `license-header.txt`, `licenserc.toml`
`CITATION.cff` (`cff-version: 1.2.0`, title "Haystack: the end-to-end NLP framework for pragmatic builders", `date-released: 2019-11-14`, `url: "https://github.com/deepset-ai/haystack"`) lists authors Pietsch, Möller, Kostic, Risch, Pippi, Jobanputra, Zanzottera, Cerza, Blagojevic, Stadelmann, Soni, and Lee (13-top-level-files.md:390-423).

`code_of_conduct.txt` (99 lines) is the Contributor Covenant Code of Conduct v2.0 with the four-step enforcement ladder — Correction, Warning, Temporary Ban, Permanent Ban — plus scope, reporting to `engage@deepset.ai`, and attribution to contributor-covenant.org and Mozilla's ladder (13-top-level-files.md:431-532).

`license-header.txt` (4 lines) is the template (13-top-level-files.md:534-540):

```
SPDX-FileCopyrightText: {{ props["inceptionYear"] }}-present {{ props["copyrightOwner"] }}
SPDX-License-Identifier: Apache-2.0
```

`licenserc.toml` (32 lines) binds it with `headerPath = "license-header.txt"`, `[properties] inceptionYear = 2022`, `copyrightOwner = "deepset GmbH <info@deepset.ai>"`, and an `excludes` list for `*.csv|feature|html|ini|jinja2|md|mp3|msg|toml|txt|typed|wav|yaml|yml`, `.github`, `CITATION.cff`, `docker`, `docs`, `docs-website`, `examples`, `proposals`, `releasenotes` (13-top-level-files.md:542-576).

## Migration Guide: `MIGRATION.md` (TRUNCATED)
`MIGRATION.md` is 1136 lines but the chunk truncates it at "... (truncated, 45335 more characters)" mid-sentence at `haystack.tracing.auto_enable_t` (13-top-level-files.md:578-762). Only the leading v2.X-to-v3.0 section is visible; the remaining ~45KB were cut, so no claims about later sections are made here.

Visible breaking changes (13-top-level-files.md:583-760):

- `GeneratedAnswer.to_dict()` / `ExtractedAnswer.to_dict()` now return a flat field dict instead of `{"type": ..., "init_parameters": {...}}`; `from_dict()` accepts both formats, so only readers of serialized output must change `serialized["init_parameters"]["data"]` to `serialized["data"]` (13-top-level-files.md:589-613).
- Named components moved to external integration packages (e.g. `huggingface-api-haystack`, `transformers-haystack`, `serperdev-haystack`, `sentence-transformers-haystack`, `datadog-haystack`, `opentelemetry-haystack`, `tika-haystack`, `openapi-haystack`); migrate with `pip install <new-package>` and the old-import → new-import table (13-top-level-files.md:615-663).
- `DatadogTracer` moved to `datadog-haystack` with no more auto-enable on `ddtrace`; enable explicitly via `DatadogConnector` (`pipe.add_component("tracer", DatadogConnector())`) or manual `tracing.enable_tracing(DatadogTracer(ddtrace.tracer))` from `haystack_integrations.tracing.datadog` (13-top-level-files.md:664-709).
- `OpenTelemetryTracer` moved to `opentelemetry-haystack` with `opentelemetry-sdk` no longer bundled and no auto-enable; enable via `OpenTelemetryConnector` or manual `tracing.enable_tracing(OpenTelemetryTracer(trace.get_tracer("my_application")))` from `haystack_integrations.tracing.opentelemetry` (13-top-level-files.md:711-760).

## Security and Version: `SECURITY.md` and `VERSION.txt`
`SECURITY.md` (68 lines) directs reports to `opensource-security@deepset.ai` with reproducible steps, rationale, exploitation info, and out-of-scope justification; it discourages unreviewed automated/AI reports and targets review within 5 business days (13-top-level-files.md:764-833).

Out-of-scope trust boundaries stated verbatim (13-top-level-files.md:785-816):

| Area | Policy |
|---|---|
| Input sanitization | Framework runs in a trusted environment; validating URLs, paths, filters, queries is the application's job |
| Pipeline serialization | `Pipeline.loads()`, `deserialize_callable()`, `import_class_by_name()` intentionally import user code; loading untrusted YAML is unsafe by design; `PipelineSnapshot` resume likewise has no integrity verification by design |
| SSRF (`LinkContentFetcher`) | No host/IP-range gating by default (like `requests`); app must resolve hostnames, reject private/reserved CIDRs, enforce egress firewalls, isolate network |
| Prompt injection | Documents/metadata reach prompts unfiltered; detection is the app's job via classifiers/patterns; only bypasses of wired-in defences or exfiltration via Haystack APIs are in scope |

`VERSION.txt` (2 lines) contains `3.4.0-rc0` (13-top-level-files.md:836-840).

**Covers:** `.gitattributes`, `.gitignore`, `.pre-commit-config.yaml`, `AGENTS.md`, `CITATION.cff`, `CLAUDE.md`, `code_of_conduct.txt`, `license-header.txt`, `licenserc.toml`, `MIGRATION.md` (leading visible portion only; remainder truncated in chunk), `SECURITY.md`, `VERSION.txt`
