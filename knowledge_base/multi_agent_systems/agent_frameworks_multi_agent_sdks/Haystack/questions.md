---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: deepset-ai/haystack

### Q1. What is Haystack and how do you install it?

> [!tip]- Answer
> Haystack is an open-source AI orchestration framework for building production-ready LLM applications in Python, with modular pipelines and agent workflows controlling retrieval, routing, memory, and generation. Install it with `pip install haystack-ai`, or `pip install --pre haystack-ai` for nightly pre-releases, and it stays model- and vendor-agnostic across OpenAI, Anthropic, Google, Azure, AWS Bedrock, and local models. See [[wiki/01-overview|Overview]].

### Q2. What does the `.clusterfuzzlite` component build and how are fuzz targets compiled?

> [!tip]- Answer
> It builds Haystack's Atheris fuzz targets inside a pinned OSS-Fuzz base-builder image and declares the ClusterFuzzLite project as `language: python` with the `address` sanitizer. The build script installs the package then compiles every `test/fuzz/fuzz_*.py` harness with `compile_python_fuzzer --collect-submodules numpy`, bundling NumPy submodules to avoid frozen-binary `ModuleNotFoundError`. See [[wiki/02-clusterfuzzlite|.clusterfuzzlite]].

### Q3. How does Haystack gate changes and stage a release through `.github` automation?

> [!tip]- Answer
> Changes pass the `Tests` chain of format, import checks, unit tests, and mypy plus integration, slow, e2e, CodeQL, ClusterFuzzLite PR fuzzing, license, and API-reference checks, with PRs auto-labeled by changed paths. Releases run a staged authorize, version-validate, branch-off, tag, artifact-wait, platform-bump, and Slack-notify pipeline that enforces `vMAJOR.MINOR.PATCH[-rcN]` and waits for PyPI, GitHub, and Docker artifacts. See [[wiki/03-github|.github]].

### Q4. What Docker image does Haystack ship and how is it built?

> [!tip]- Answer
> It ships a single Haystack 2.x base image `haystack:base-<version>` containing Python with Haystack preinstalled, meant to be derived `FROM`. It uses a two-stage build on pinned `python:3.12-slim` that shallow-clones the repo into `/opt/haystack`, installs via `uv` into `/opt/venv`, and is orchestrated by `docker buildx bake base` for `linux/amd64` and `linux/arm64`. See [[wiki/04-docker|Docker]].

### Q5. How is the Haystack docs website built and versioned?

> [!tip]- Answer
> The Docusaurus 3 site publishes to `https://docs.haystack.deepset.ai` from narrative `docs/` plus auto-generated `reference/`, running two docs-plugin instances with strict broken-link enforcement. It caps built versions at six, labels `current` as unstable at path `next`, requires narrative edits in `docs/` while `reference/` comes only from Python docstrings, and rewrites cross-instance links per version. See [[wiki/05-docs-website|Docs-website]].

### Q6. What end-to-end pipelines live in `e2e/` and what gates them?

> [!tip]- Answer
> The suite indexes sample documents and runs a full RAG plus 7-evaluator evaluation pipeline comparing `top_k=2` versus `top_k=4`, and a PDF pipeline chaining `PyPDFToDocument` to splitter, length router, LLM extractor, joiner, and writer. Both E2E tests skip without `OPENAI_API_KEY` and use `OpenAIChatGenerator` with `gpt-4o-mini` plus `InMemoryDocumentStore` fixtures. See [[wiki/06-e2e|e2e]].

### Q7. Where are Haystack usage examples found?

> [!tip]- Answer
> The `examples/` directory holds no runnable scripts or notebooks, only a six-line README headed `Examples have been moved!`. Anyone looking for RAG or agent pipeline examples must follow its sole outbound link to the dedicated `haystack-cookbook` repository. See [[wiki/07-examples|Examples]].

### Q8. How do `Pipeline`, `Agent`, `State`, and hooks work in the Haystack core package?

> [!tip]- Answer
> Components follow the `@component` contract with `run()` and typed sockets connected by `Pipeline`, which runs sync, async, and token-by-token streaming, while `SuperComponent` wraps a sub-pipeline via input and output mappings. The `Agent` is a tool-using loop tracking `step_count`, `token_usage`, and `exit_reason`, with schema-typed `State` auto-adding `messages` and hooks at `before_run`, `before_llm`, `before_tool`, `after_tool`, `on_exit`, and `after_run` mutating live `State`. See [[wiki/08-haystack|Haystack core package]].

### Q9. How is Haystack's API reference generated from `pydoc/`?

> [!tip]- Answer
> Each of the 28 `*_api.yml` configs drives `haystack-pydoc-tools` to render Markdown from Python docstrings, using loaders with `search_path` plus modules, a filter processor with `documented_only` and `skip_empty_modules`, and a renderer with title, id, and filename. Adding a module page means committing a new YAML file, and regeneration is automated by `docusaurus_sync.yml` with updates landing in unstable docs first. See [[wiki/09-pydoc|pydoc]].

### Q10. How are Haystack release notes authored under `releasenotes/`?

> [!tip]- Answer
> The tree is a reno changelog source where `config.yaml` sets `default_branch: main` and eight active sections including highlights, upgrade, features, and security. Each PR adds one concise user-facing YAML file named `<slug>-<16-hex-hash>.yaml`, with `upgrade` notes for breaking changes and migration steps and `security` notes for fixes like the `QUOTE_SPANS_RE` ReDoS hardening. See [[wiki/10-releasenotes|releasenotes]].

### Q11. What do the two developer scripts in `scripts/` do?

> [!tip]- Answer
> `generate_platform_components_table.py` scans Haystack repos for `@component` classes via AST, cross-references the platform schema allow-list, and renders the grouped Enterprise Components MDX page with docs links. `release_note_backticks.py` rewrites Markdown single-backtick code to RST double backticks in `releasenotes/notes/*.yaml` and acts as a pre-commit hook with `--check` reporting or default rewrite behavior. See [[wiki/11-scripts|scripts]].

### Q12. What conventions govern Haystack's `test/` suite?

> [!tip]- Answer
> Test files mirror the source layout as `test/components/<group>/test_{component}.py`, name tests after verified behavior, and test serialization via public round trips rather than hardcoded dicts. Sync `run` tests pair with `run_async` tests, OpenAI live tests skip without `OPENAI_API_KEY`, and Atheris fuzz targets feed raw bytes into `Document.from_dict`, filters, and `Pipeline.loads`. See [[wiki/12-test|Test]].

### Q13. What workflow, hygiene, and trust rules do Haystack's top-level files define?

> [!tip]- Answer
> Contributors must use Hatch (`hatch run test:unit`, `test:integration`, `test:types`, `fmt`) and never raw `python` or `pip`, add a reno release note per user-facing PR, and pass pre-commit ruff, codespell, and release-note-backtick checks. `SECURITY.md` treats pipeline YAML loading, snapshot resume, `LinkContentFetcher` SSRF, and prompt injection as trusted-environment or application responsibility unless a bypass is shown. See [[wiki/13-top-level-files|Top-Level Files]].

### Q14. Evaluation: Your team needs a production RAG system with vendor flexibility and auditable upgrades — should you adopt Haystack, and what would you verify first?

> [!tip]- Answer
> Adopt it as a strong candidate because its model-agnostic pipelines, explicit context control, production agent hooks with cost tracking, and per-PR reno upgrade notes fit that need. Before committing, reproduce the `e2e` RAG and evaluation flow on your data with your shortlisted models, and confirm the Docker base image, Hatch test gates, and security trust boundaries match your deployment policy. See [[wiki/01-overview|Overview]] and [[wiki/08-haystack|Haystack core package]].
