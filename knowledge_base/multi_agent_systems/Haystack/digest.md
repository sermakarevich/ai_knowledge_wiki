> [[index|Wiki]] | [[summary|Summary]]

# deepset-ai/haystack — Digest

## 1. [[wiki/01-overview|Overview]]
**In one sentence:** Haystack is an open-source AI orchestration framework for building production-ready LLM applications in Python (README.md:18).
## Key points
- Haystack is an open-source AI orchestration framework for building production-ready LLM applications in Python (README.md:18).
- It supports designing modular pipelines and agent workflows with explicit control over retrieval, routing, memory, and generation (README.md:20).
- It is used to build scalable RAG systems, multimodal applications, semantic search, question answering, and autonomous agents in a transparent architecture (README.md:20).
- Installation is via `pip install haystack-ai`, with nightly pre-releases via `pip install --pre haystack-ai` and additional Docker images documented separately (README.md:28-38).
- Agents built for production extend behavior with lifecycle hooks and track `step_count`, `token_usage`, and tool calls, with ready-made agents and `SkillToolset` for progressive skill discovery (README.md:57).
- One `Pipeline` runs synchronously or asynchronously and streams token by token, while `Agent` can run concurrent tool calls (README.md:62-63).
- It is model- and vendor-agnostic, integrating with OpenAI, Mistral, Anthropic, Cohere, Hugging Face, Google, Azure OpenAI, AWS Bedrock, local models and others without rewriting the system to swap models (README.md:68-69).
- Haystack collects anonymous usage statistics of pipeline components on initialization, with opt-out documented in the telemetry docs (README.md:94-96).

## 2. [[wiki/02-clusterfuzzlite|.clusterfuzzlite]]
**In one sentence:** The `.clusterfuzzlite` component builds Haystack's Atheris fuzz targets inside a pinned OSS-Fuzz base-builder image and declares the ClusterFuzzLite project configuration.
## Key points
- Provides a pinned ClusterFuzzLite / OSS-Fuzz build environment for Haystack's Atheris fuzz targets via `FROM gcr.io/oss-fuzz-base/base-builder-python@sha256:...` (`.clusterfuzzlite/Dockerfile:9`).
- Copies the repository into `$SRC/haystack` and sets it as the build workdir (`.clusterfuzzlite/Dockerfile:11-12`).
- Stages the build script at `$SRC/` via `COPY .clusterfuzzlite/build.sh $SRC/` (`.clusterfuzzlite/Dockerfile:13`).
- Installs the package under test with `python3 -m pip install --upgrade pip` followed by `pip3 install . --uploaded-prior-to=P1D` (`.clusterfuzzlite/build.sh:9-10`).
- Compiles every harness matching `"$SRC"/haystack/test/fuzz/fuzz_*.py` with `compile_python_fuzzer "$harness" --collect-submodules numpy` (`.clusterfuzzlite/build.sh:12-18`).
- Bundles NumPy submodules because PyInstaller's static analysis misses dynamically-loaded submodules such as `numpy._core._exceptions`, which would crash the frozen binary with `ModuleNotFoundError` and fail the bad-build check (`.clusterfuzzlite/build.sh:14-17`).
- Ships an optional libFuzzer seed corpus as `"$OUT/${name}_seed_corpus.zip"` when `"$SRC/haystack/test/fuzz/corpus/$name"` exists (`.clusterfuzzlite/build.sh:22-25`).
- Declares the project as `language: python` with the `address` sanitizer (`.clusterfuzzlite/project.yaml:3-5`).

## 3. [[wiki/03-github|.github]]
**In one sentence:** The `.github` component is Haystack's CI, release, docs, and community automation layer — issue/PR templates, CODEOWNERS, Dependabot, labeler rules, Python/shell utils, and ~30 GitHub Actions workflows.
## Key points
- Sets `@deepset-ai/open-source-engineering` as default code owner for `*` and routes `*.md` to `@deepset-ai/documentation` plus open-source-engineering (`.github/CODEOWNERS:15-18`).
- Runs Dependabot daily with 1-day cooldown for `github-actions`, `pip`, `npm` (`/docs-website`), and `docker` (`/docker`, `/.clusterfuzzlite`), grouping `github/codeql-action/*` updates (`.github/dependabot.yml:102-146`).
- Auto-labels PRs by changed paths (`1.x`, `proposal`, `topic:tests`, `topic:docker`, `topic:CI`, `topic:DX`, `topic:build/distribution`, `topic:security`, `topic:core`) (`.github/labeler.yml:153-190`).
- Ships `utils/` helpers that validate imports (`validate_module_imports`), checksum docstrings, convert `pyproject.toml` to requirements, sync/search docs, and drive version parsing plus release waiting/notification (`.github/utils/check_imports.py:235`, `.github/utils/docstrings_checksum.py:591`, `.github/utils/pyproject_to_requirements.py:1036`, `.github/utils/parse_validate_version.sh:673`).
- Gates changes through the `Tests` workflow chain (`format` → `check-imports` → `unit-tests` → `mypy` + integration jobs) plus slow, e2e, CodeQL, ClusterFuzzLite PR fuzzing, license, and API-reference checks (`.github/workflows/tests.yml:4251-4553`, `.github/workflows/slow.yml:4093-4180`, `.github/workflows/cflite_pr.yml:1389-1417`).
- Implements a staged release pipeline (`authorize` → `parse-validate-version` → `branch-off` → `create-release-tag` → `check-artifacts` → `bump-platform-repos` → `notify`) that validates `vMAJOR.MINOR.PATCH[-rcN]`, waits for PyPI/GitHub/Docker artifacts, opens platform bump PRs, and posts a Slack payload (`.github/workflows/release.yml:3630-3854`, `.github/utils/parse_validate_version.sh:679-806`, `.github/utils/prepare_release_notification.sh:830-916`).
- Manages contributor flow with CLA draft-gating (`cla-pending`, 1-hour grace, 5/10/14-day escalation), first-time single-PR limit, flood/duplicate warnings, `handled internally` footer+guard, linked-issue reviewer sync, and `P0-P3` priority mirroring (`.github/workflows/cla_draft_gate.yml:1528-1556`, `.github/workflows/first_pr_limit.yml:2352-2365`, `.github/workflows/pr_flood_guard.yml:3113-3132`, `.github/workflows/linked_issue_review.yml:2861-2890`, `.github/workflows/priority_label_sync.yml:3241-3261`).

## 4. [[wiki/04-docker|Docker]]
**In one sentence:** The `docker/` component builds and documents the single distributable Haystack 2.x base image (`haystack:base-<version>`) from a pinned Python 3.12-slim multi-stage Dockerfile orchestrated by `docker-bake.hcl`.
## Key points
- Ships one image variant for Haystack 2.x, `haystack:base-<version>`, containing a working Python environment with Haystack preinstalled and meant to be derived `FROM` (docker/README.md:57-60).
- Uses a two-stage build (`build-image` then `final`) on a pinned `python:3.12-slim@sha256:090ba77e…` digest so images resolve by hash even when build args are absent (docker/Dockerfile.base:12-15, docker/Dockerfile.base:39-41).
- Build stage shallow-clones the Haystack repo at `${haystack_version}` into `/opt/haystack` and installs it into an isolated `/opt/venv` virtualenv that is copied into the final stage (docker/Dockerfile.base:26-32, docker/Dockerfile.base:41-43).
- Installs via `uv` (`ghcr.io/astral-sh/uv:0.11.17`) copied from image, explicitly upgrading `setuptools` for CVE-2022-40897 before `uv pip install .` (docker/Dockerfile.base:23-37).
- Orchestrates builds with BuildKit `docker buildx bake base`, allowing any `docker-bake.hcl` variable override such as `HAYSTACK_VERSION=mybranch_or_tag BASE_IMAGE_TAG_SUFFIX=latest … --no-cache` (docker/README.md:64-74).
- `docker-bake.hcl` target `base` tags `${IMAGE_NAME}:base-${IMAGE_TAG_SUFFIX}` and conditionally adds `${IMAGE_NAME}:stable` only when `IS_STABLE=true`, building `linux/amd64` and `linux/arm64` (docker/docker-bake.hcl:138-150).
- Documents an Apple-M1 multi-platform workaround limiting bake to `*.platform=linux/arm64` when the `docker` driver reports multi-platform unsupported (docker/README.md:76-93).

## 5. [[wiki/05-docs-website|Docs-website]]
**In one sentence:** docs-website is the Docusaurus 3 site that builds, versions, and deploys the Haystack documentation at `https://docs.haystack.deepset.ai` from narrative `docs/` plus auto-generated `reference/`.
## Key points
- Publishes a Docusaurus 3 site to `https://docs.haystack.deepset.ai` with guides, tutorials, and API references plus multi-version support (docs-website/README.md:3, docs-website/README.md:24).
- Runs two `plugin-content-docs` instances simultaneously: `docs/` at `/docs/` and `reference/` at `/reference/`, each with its own sidebar and versions files (docs-website/README.md:99).
- Caps built versions with `MAX_TOTAL_VERSIONS = 6` (`current` + unstable + most recent stable) and labels `current` as `3.4-unstable` at path `next` with `lastVersion: '3.3'` (docs-website/docusaurus.config.js:13, docs-website/docusaurus.config.js:93).
- Requires narrative edits in `docs/` for `main` and in both `docs/` and `versioned_docs/version-<highest>/` for stable fixes, while `reference/` is auto-generated from Python docstrings and must not be hand-edited (docs-website/CONTRIBUTING.md:77, docs-website/CONTRIBUTING.md:220).
- Exposes server endpoints `api/mcp.ts` (`/api/mcp` proxy with `MCP_WORKSPACE_ID`/`SEARCH_API_TOKEN`), `api/search.ts` (`query`/`filter` over `SEARCH_API_WORKSPACE`/`SEARCH_API_DEPLOYMENT`/`SEARCH_API_TOKEN`), and `api/well-known.ts` JSON 404 for OAuth probes (docs-website/api/mcp.ts:1, docs-website/api/search.ts:11, docs-website/api/well-known.ts:1).
- Rewrites cross-instance links with `src/remark/versionedReferenceLinks.js` (`/reference/slug -> /reference/{version}/slug`, `/docs/slug -> /docs/{version}/slug`) and enforces `onBrokenLinks: 'throw'`, `onBrokenAnchors: 'throw'`, `onDuplicateRoutes: 'throw'` (docs-website/src/remark/versionedReferenceLinks.js:1, docs-website/docusaurus.config.js:33).
- Generates `llms.txt` via `docusaurus-plugin-generate-llms-txt` (`outputFile: 'llms.txt'`) plus `plugins/txtLoaderPlugin.js` Webpack `asset/source` rule for `\.txt$`, and tests Python snippets with `scripts/test_python_snippets.py` markers `<!-- test-ignore -->` / `<!-- test-run -->` / `<!-- test-concept -->` (docs-website/docusaurus.config.js:155, docs-website/scripts/test_python_snippets.py:11).

## 6. [[wiki/06-e2e|e2e]]
**In one sentence:** The `e2e` component holds end-to-end pipeline tests that index sample documents and run full RAG plus evaluation and PDF content-extraction pipelines against live services.
## Key points
- Provides shared pytest fixtures `samples_path` and `del_hf_env_vars` plus suite-wide telemetry and seed setup in `e2e/conftest.py:21-52`.
- Defines an indexing helper that embeds documents with `OpenAIDocumentEmbedder` and writes them to `InMemoryDocumentStore` via `DocumentWriter` with `DuplicatePolicy.SKIP` in `e2e/pipelines/test_evaluation_pipeline.py:89-99`.
- Defines a RAG helper wiring `OpenAITextEmbedder` → `InMemoryEmbeddingRetriever` → `ChatPromptBuilder` → `OpenAIChatGenerator(model="gpt-4o-mini")` → `AnswerBuilder` in `e2e/pipelines/test_evaluation_pipeline.py:102-129`.
- Defines a 7-evaluator evaluation pipeline (`DocumentMRREvaluator`, `FaithfulnessEvaluator`, `SASEvaluator`, `DocumentMAPEvaluator`, two `DocumentRecallEvaluator` modes, `ContextRelevanceEvaluator`) in `e2e/pipelines/test_evaluation_pipeline.py:132-152`.
- Compares two RAG configurations (`top_k=2` vs `top_k=4`) with `EvaluationRunResult` aggregated, detailed, and comparative reports in `e2e/pipelines/test_evaluation_pipeline.py:265-326`.
- Gates both E2E tests on `OPENAI_API_KEY` via `pytest.mark.skipif` in `e2e/pipelines/test_evaluation_pipeline.py:228-231` and `e2e/pipelines/test_pdf_content_extraction_pipeline.py:371-374`.
- Defines a PDF indexing E2E chaining `PyPDFToDocument` → `DocumentSplitter` → `DocumentLengthRouter` → `LLMDocumentContentExtractor`/`DocumentJoiner` → `DocumentWriter` in `e2e/pipelines/test_pdf_content_extraction_pipeline.py:387-410`.
- Ships file fixtures under `e2e/samples/`, including `doc_1.txt:1` and `test_documents/` articles (`Culture.txt`, `Materialism.txt`, `Strasbourg.txt`, `War_on_Terror.txt`).

## 7. [[wiki/07-examples|Examples]]
**In one sentence:** The `examples/` component no longer holds usage examples and consists only of a pointer README redirecting readers to the external haystack-cookbook repository.
## Key points
- The component contains exactly one source file, `examples/README.md`, so there are no example scripts or notebooks left in this directory (examples/README.md:1).
- The README heading declares `# Examples have been moved!`, establishing that the directory is a relocation notice rather than runnable content (examples/README.md:1).
- The body states that anyone searching for Haystack examples will find them moved into a dedicated repository (examples/README.md:3).
- The only outbound link points to the cookbook collection at `https://github.com/deepset-ai/haystack-cookbook/` (examples/README.md:5).
- No RAG or agent pipeline usage patterns, configuration flags, or parameters are defined in this component because the file carries only the move notice and link (examples/README.md:1-6).

## 8. [[wiki/08-haystack|Haystack core package]]
**In one sentence:** The `haystack/` package is the RAG/agent runtime — `@component` + `Pipeline` orchestration with retrievers, builders, converters, generators, tools, agents with `State` and hooks, document stores, and dataclasses.
## Key points
- The top-level package re-exports the runtime surface (`component`, `Pipeline`, `SuperComponent`/`super_component`, `Document`/`Answer`/`GeneratedAnswer`, `default_to_dict`/`default_from_dict`) and configures logging on import (`haystack/__init__.py:22-33`).
- The `Agent` is a tool-using loop with reserved run-metadata state (`step_count`, `token_usage`, `tool_call_counts`, `exit_reason`) and internal control keys (`continue_run`, `stop_run`, `tools`, `hook_context`, `context_tokens`), exiting on `text`/`length`/`content_filter`/`max_agent_steps` (`haystack/components/agents/agent.py:162-193`).
- Agent `State` is a schema-typed dict (`{"type": ..., "handler": ...}`) that auto-adds `messages: list[ChatMessage]` with `merge_lists` default and `replace_values` for scalars (`haystack/components/agents/state/state.py:478-531`).
- Hooks run at `before_run`/`before_llm`/`before_tool`/`after_tool`/`on_exit`/`after_run` and influence runs only by mutating live `State` in place (`haystack/hooks/protocol.py:10-24`).
- Components follow the `@component` contract (`__init__` lightweight, `warm_up()`, mandatory `run()`, `to_dict`/`from_dict`) and pipelines connect typed input/output sockets with sync/async/streaming execution (`haystack/core/component/component.py:9-70`, `haystack/core/pipeline/pipeline.py:50-110`).
- `Document(id, content, blob, meta, score, embedding, sparse_embedding)` auto-generates `id` and drops legacy fields (`content_type`, `id_hash_keys`, `dataframe`); `ChatRole` is `user`/`system`/`assistant`/`tool` (`haystack/dataclasses/document.py:38-80`, `haystack/dataclasses/chat_message.py:40-70`).
- `InMemoryDocumentStore` implements BM25 + embedding retrieval with `BM25_SCALING_FACTOR=8` / `DOT_PRODUCT_SCALING_FACTOR=100` and CJK-aware tokenization; `Tool` declares `name`, `description`, `parameters` (JSON Schema), `function`/`async_function`, `outputs_to_string`, `inputs_from_state`/`outputs_to_state` (`haystack/document_stores/in_memory/document_store.py:40-70`, `haystack/tools/tool.py:20-100`).
- `SuperComponent` wraps a `Pipeline` with `input_mapping: dict[str, list[str]]` and `output_mapping: dict[str, str]` (e.g. `{"query": ["retriever.query", "prompt_builder.query"]}`) so sub-pipelines act as components (`haystack/core/super_component/super_component.py:27-60`).

## 9. [[wiki/09-pydoc|pydoc]]
**In one sentence:** The `pydoc/` directory is a set of `haystack-pydoc-tools` YAML configs that generate Markdown API-reference pages from Python docstrings for publishing to Haystack docs.
## Key points
- Defines API-reference generation with `haystack-pydoc-tools`, which creates Markdown files from docstrings in code (`pydoc/README.md:15`).
- Regeneration is automated by the `docusaurus_sync.yml` GitHub workflow whenever code changes (`pydoc/README.md:15`).
- Adding a new Haystack module page requires creating and committing a `.yml` file in `pydoc/` (`pydoc/README.md:17`).
- Generated reference updates live in the unstable docs version and are promoted to stable on release (`pydoc/README.md:19`).
- Every `*_api.yml` uses the same three-block schema — `loaders` with `search_path` + `modules`, `processors` with `type: filter`, and `renderer` with `title`/`id`/`filename` — e.g. Agents (`pydoc/agents_api.yml:1`), Builders (`pydoc/builders_api.yml:1`), Pipeline (`pydoc/pipeline_api.yml:1`).
- All configs set the filter processor to `documented_only: true` and `skip_empty_modules: true`, e.g. Converters (`pydoc/converters_api.yml:6`), Utils (`pydoc/utils_api.yml:22`), Validators (`pydoc/validators_api.yml:6`).
- Covers 28 API groups spanning components (converters, generators, retrievers, routers, joiners, samplers), core (pipeline, data classes, document stores, tools, hooks, token counters, skill stores, utils, evaluation) — one YAML per page (`pydoc/converters_api.yml:1`, `pydoc/generators_api.yml:1`, `pydoc/retrievers_api.yml:1`, `pydoc/data_classes_api.yml:1`, `pydoc/hooks_api.yml:1`).

## 10. [[wiki/10-releasenotes|releasenotes]]
**In one sentence:** The `releasenotes/` tree is Haystack's reno-based changelog source, where `config.yaml` defines the release-note schema and one YAML file per PR under `notes/` records user-facing changes.
## Key points
- `releasenotes/config.yaml` configures reno with `default_branch: main` and `collapse_pre_releases: true` (releasenotes/config.yaml:9-10).
- The file sets `prelude_section_name: highlights` and a `template:` with eight active sections: `highlights`, `upgrade`, `features`, `enhancements`, `issues`, `deprecations`, `security`, `fixes` (releasenotes/config.yaml:12-45).
- The rendered `sections:` list maps slugs to titles (`upgrade` → "Upgrade Notes", `features` → "New Features", etc.) and retains legacy `prelude`/`preview` entries only to avoid reno lint errors (releasenotes/config.yaml:47-58).
- Contribution rules in `releasenotes/notes/AGENTS.md` require one concise user-facing note per PR, only under sections from `config.yaml`, with `upgrade` notes for breaking/user-visible changes including affected users, old/new behavior, and migration steps (releasenotes/notes/AGENTS.md:68-69).
- `releasenotes/notes/CLAUDE.md` contains only `@AGENTS.md`, delegating to the same guidelines (releasenotes/notes/CLAUDE.md:133).
- Each change note is a small YAML file named `<slug>-<16-hex-hash>.yaml` (e.g. `Merge-AsyncPipeline-into-Pipeline-73c83002fd647297.yaml`), carrying one or more section keys (releasenotes/notes/Merge-AsyncPipeline-into-Pipeline-73c83002fd647297.yaml:153).
- `upgrade` notes document breaking migrations such as removing `AsyncPipeline` in favor of `Pipeline.run_async` and requiring `unsafe=True` to load serialized Jinja `custom_filters` (releasenotes/notes/Merge-AsyncPipeline-into-Pipeline-73c83002fd647297.yaml:155, releasenotes/notes/Require-unsafe-mode-for-serialized-Jinja-custom-filters-d8d1cb6cd3a36f95.yaml:191).
- `security` notes record hardening fixes such as the `QUOTE_SPANS_RE` ReDoS fix and dotted-callable-path deserialization checks (releasenotes/notes/SentenceSplitter-ReDoS-fix-ca91b020cab50bf6.yaml:218, releasenotes/notes/Validate-intermediate-callable-modules-during-deserialization-b8a680e8d292ad4d.yaml:230).

## 11. [[wiki/11-scripts|scripts]]
**In one sentence:** Developer tooling that generates the Haystack Enterprise Platform components MDX page from source scans plus schema, and enforces double-backtick RST code style in reno release notes.
## Key points
- Generates an Enterprise Platform Components MDX table by scanning `deepset-ai/haystack` and `haystack-core-integrations` for `@component` classes and cross-referencing `schema-full-component-list.json` from `haystack-runtime` (scripts/generate_platform_components_table.py:5-12).
- Discovers components with AST parsing via `has_component_decorator`, `compute_module_path`, and `scan_for_components`, with a fast `@component` / `@super_component` string pre-filter and `SyntaxError` warning path (scripts/generate_platform_components_table.py:194-242).
- Filters schema entries in `load_platform_components` by excluded namespaces, `haystack.` / `haystack_integrations.` prefix, and excluded class names `SuperComponent` and `LLM` (scripts/generate_platform_components_table.py:248-261).
- Renders grouped Markdown tables in `build_mdx` with `Core Components` plus one section per partner label, skipping `*Generator` classes except `ChatGenerator`, and counts visible components and integrations in the header (scripts/generate_platform_components_table.py:267-326).
- Maps docs titles to absolute URLs by reading only the first 1 KB of each `*.mdx` frontmatter (`title` + `slug`) under `https://docs.haystack.deepset.ai` plus `/docs` route prefix (scripts/generate_platform_components_table.py:113-114, scripts/generate_platform_components_table.py:169-188).
- Normalizes display names through `TYPE_MAP` (`infer_type(family, fqn)`) and `PARTNER_LABELS` (`partner_label_for(fqn)`), including intentional merges `docling_serve→Docling` and `voyage_embedders→Voyage AI` (scripts/generate_platform_components_table.py:27-47, scripts/generate_platform_components_table.py:51-147).
- Rewrites single-backtick Markdown code to double-backtick RST code in `releasenotes/notes/*.yaml` via `SINGLE_BACKTICK_RE` and `fix_text(text)`, leaving ` ``code`` `, `:func:`x`` roles, and `` `text <url>`_ `` links untouched (scripts/release_note_backticks.py:5-30).
- Acts as a pre-commit hook in `main()` with `--check` and `files` args: rewrites files by default and exits non-zero on change, or only reports with `--check` (scripts/release_note_backticks.py:33-60).

## 12. [[wiki/12-test|Test]]
**In one sentence:** The `test/` tree is Haystack's unit and integration suite, mirroring the source layout with behavior-named tests, shared fixtures, serialization round-trips, and live-path gating (test/AGENTS.md:13).
## Key points
- Test files mirror the source layout as `test/components/<group>/test_{component}.py` and tests are named after the behavior they verify, with files split only when hard to navigate (test/AGENTS.md:13).
- Serialization is tested via public round trips — `component_to_dict`/`component_from_dict`, `to_dict()`/`from_dict()`, or constructors — avoiding hardcoded deep dicts (test/AGENTS.md:15).
- Splitter tests use real multi-chunk fixtures asserting exact ordered content, metadata, per-source `split_id`s, joined content equality, and `split_idx_start`/`_split_overlap` character ranges per `split_unit` (test/AGENTS.md:16).
- `haystack/core/pipeline/` changes are covered in the matching pipeline test module with end-to-end edge cases plus `Variadic`/`GreedyVariadic` socket-metadata regressions and fan-in order assertions (test/AGENTS.md:18).
- Sync `run` integration tests are paired with `run_async` tests, and OpenAI integration tests are skipped without `OPENAI_API_KEY` while non-live tests use dummy keys (test/AGENTS.md:19-20).
- The root `test/conftest.py` disables tracing by default, seeds all randomness via `set_all_seeds(0)`, extends the deserialization allowlist for test modules, and provides `in_memory_doc_store`, `waiting_component`, and `mock_tokenizer` fixtures (test/conftest.py:29-62).
- Fuzz targets under `test/fuzz/` feed raw bytes through `json.loads` into `Document.from_dict`, `document_matches_filter`, and `Pipeline.loads` via Atheris, treating only unexpected exception types as findings (test/fuzz/fuzz_document_from_dict.py:18-37).

## 13. [[wiki/13-top-level-files|Top-Level Files]]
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

## The system in five moves
1. Define the product as a production-ready, model-agnostic orchestration framework where modular Pipelines and tool-using Agents control retrieval, routing, memory, and generation (Overview), then implement that runtime in the `haystack/` package with `@component`, typed sockets, `State`, hooks, tools, document stores, and dataclasses.
2. Distribute one pinned, reproducible base image for Haystack 2.x via the `docker/` multi-stage Dockerfile and `docker-bake.hcl`, and continuously fuzz the parsing/serialization attack surface via the pinned `.clusterfuzzlite` Atheris harness.
3. Gate every change through the `.github` automation layer — path-labeled CI, format/import/unit/mypy/integration jobs, slow/e2e/CodeQL/fuzz/license/API-reference checks, contributor triage, and the staged authorize-validate-branch-tag-artifact-bump-notify release pipeline.
4. Verify behavior with mirrored unit/integration tests, live-key gating, sync/async pairing, serialization round-trips, and fuzz-corpus contracts in `test/`, plus live-service end-to-end RAG, evaluation, and PDF extraction pipelines in `e2e/`.
5. Publish and maintain the system through versioned Docusaurus docs built from narrative `docs/` plus auto-generated `reference/` (`docs-website`, driven by `pydoc/` YAML configs), user-facing reno changelog entries in `releasenotes/`, repo hygiene/workflow/migration rules in top-level files, small `scripts/` generators and RST lint hooks, and the cookbook pointer left in `examples/`.
