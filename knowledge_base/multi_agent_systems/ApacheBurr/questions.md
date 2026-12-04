---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: apache/burr

### Q1. What is Apache Burr's state-machine model, and what does the hello-world `@action` pattern look like?
> [!tip]- Answer
> Burr expresses applications as a state machine (graph/flowchart) for managing state, complex decisions, human feedback, and idempotent self-persisting workflows, shipped as a dependency-free low-abstraction Python library plus a telemetry UI and pluggable persisters. The hello-world pattern declares `@action(reads=[...], writes=[...])` functions such as `human_input` and `ai_response`, wires them with `ApplicationBuilder.with_actions/with_transitions/with_state/with_entrypoint`, and runs with `app.run(halt_after=[...], inputs={...})`. It installs via `pip install "apache-burr[start]"` and starts with the `burr` UI server plus the `hello-world-counter` example. See [[wiki/01-overview|Overview]].

### Q2. How do Burr core actions, `State`, and `Graph` work?
> [!tip]- Answer
> Actions split compute (`Function.run(state, **run_kwargs) -> dict`) from state update (`Reducer.update(result, state) -> State`) with declared `reads`/`writes`/`inputs`, while single-step actions return `State` or `(dict, State)`. `State` is immutable with `subset()`, `update()`, `merge()`, `wipe()`, plus `StateDelta`/`SetFields` ops and per-field serde via `register_field_serde`. `Graph` holds `actions` plus `transitions`, picks the next node in `get_next_node` by evaluating `condition.run(state)[Condition.KEY]`, and visualizes with graphviz `visualize(...)`. See [[wiki/02-burr-core|Burr core]].

### Q3. How do `ApplicationBuilder`/`Application`, persistence, parallelism, and lifecycle hooks fit together in `burr/`?
> [!tip]- Answer
> `ApplicationBuilder` wires graph, entrypoint, state, identifiers (`app_id`, `partition_key`, `sequence_id`), tracker, persisters, and lifecycle adapters, while `Application` runs `step`/`iterate`/`run` variants restricted to `state.subset(*function.reads)`. Persistence is a loader/saver pair (`BaseStateLoader.load` / `BaseStateSaver.save`) bridged by `PersisterHook`, with `SQLitePersister.from_values` and `DevNullPersister` stubs. Parallelism runs subgraphs as `SubGraphTask` child applications via `TaskBasedParallelAction.tasks` plus `reduce`, and lifecycle/tracking/serde/CLI add `PreRunStepHook`/`PostRunStepHook`, `SyncTrackingClient`, `serialize`/`deserializer` dispatch, and `burr` click commands. See [[wiki/02-burr-core|Burr core]].

### Q4. What does the telemetry UI render, and how is it built and wired to the backend?
> [!tip]- Answer
> The telemetry component is a React 18 + Vite single-page app under `telemetry/ui/` mounted with `basename={window.__BURR_BASE_PATH__ || ''}`, exposing project → app-list → app-view routes plus annotations, admin, and live demos. `AppView` polls application logs and annotations every 500 ms and renders graph/data/state-machine/steps/annotations tabs, with execution tracing as a dagre-laid-out reactflow graph, a step table, state views, and a span-keyed annotations editor. All server access goes through the generated `DefaultService` client against `/api/v0/...` endpoints, and cost views aggregate `gen_ai.usage` token attributes against a LiteLLM-derived price table. See [[wiki/03-telemetry|Telemetry]].

### Q5. What is the per-example contract in `examples/`, and how do the hello-world-counter and simple-chatbot-intro starters work?
> [!tip]- Answer
> Each example standardizes on `README.md`, `application.py` with an `application` factory plus demo mainline, `requirements.txt`, `notebook.ipynb`, `statemachine.png`, and `__init__.py`, run via `pip install -r examples/<example>/requirements.txt` then `python examples/<example>/application.py`, with validation enforcing the contract and dash-only names. The counter loops `counter → counter` on `expr("counter < count_up_to")` to `Result("counter")` with SQLite persistence and a `demo_counter` tracker. The intro chatbot wires `human_input → safety_check → ai_response/unsafe_response` with `when(safe=...)` guards and a `demo_getting_started` tracker. See [[wiki/04-examples|Examples]].

### Q6. What RAG, multi-agent, streaming/tracing, and serving patterns do the examples demonstrate?
> [!tip]- Answer
> RAG coverage spans state-memory chat, FalkorDB/UFC graph RAG, LanceDB hybrid-search ingestion, and Adaptive-CRAG routing with corrective self-grading over LanceDB tables, web search, and direct answer. Multi-agent coverage provides functionally equivalent Hamilton-action and LangChain-LCEL implementations of the same collaboration task, plus tool-calling and `templates/` agent shapes. Streaming, tracing, and typed-state variants add `@streaming_action` chunked yields, `__tracer` spans for the UI, and Pydantic typing, while serving pairs apps with FastAPI/Streamlit/AWS Lambda/Vercel front ends plus persistence and OpenTelemetry. See [[wiki/04-examples|Examples]].

### Q7. How is the `docs/` Sphinx site configured, organized, and what does it cover?
> [!tip]- Answer
> The site builds with Sphinx via `Makefile`/`make.bat` (`SOURCEDIR = .`, `BUILDDIR = _build`) using `conf.py` with `project = "Apache Burr"`, `html_theme = "furo"`, and `autodoc`/`autosummary`/`myst_nb`/`sitemap`/`collapse` extensions. It follows a diataxis layout with tutorials in `getting_started`, how-tos as repo examples, references in `reference`, and explanations in `concepts`, rooted in `index.rst`/`main.rst` hidden toctrees. It documents install extras such as `apache-burr[start]`, the two-action chatbot example, concepts from actions and human-in-the-loop to hooks and parallelism, autoclass API plus integrations and a SQLite/PostgreSQL/Redis/MongoDB persister matrix, and the Projects > Applications > Steps UI. See [[wiki/05-docs|Docs]].

### Q8. What is the `website/` Next.js site, and how do its landing page and downloads route work?
> [!tip]- Answer
> The site is a static-export Next.js app (`output: "export"`, `basePath` from env, `images.unoptimized`) named `burr-website` with `next ^15.5.24` and `react ^19.0.0`, whose `Home()` composes `Navbar / Hero / CodeTabs / Features / Integrations / Testimonials / Community / Footer`. All landing copy lives in `src/lib/constants.ts` (`NAV_LINKS`, `FEATURES`, `INTEGRATIONS`, `TESTIMONIALS`, `CODE_SNIPPETS` for chatbot/agent/statemachine), with shiki-highlighted `chatbot.py / agents.py / counter.py` tabs. The `/downloads` route builds per-release artifacts from `ARTIFACT_TEMPLATES` via `artifactsFor(version)`, serving tarballs through `MIRROR_BASE` plus signatures/checksums via `DIST_BASE` with `.asc`/`.sha512` suffixes. See [[wiki/06-website|Website]].

### Q9. How is the `tests/` tree organized, and what do the core, persister, serde, and release suites pin?
> [!tip]- Answer
> The tree runs on `asyncio_mode=auto` and pins core semantics in `tests/core/` (`Condition.when` operators, `expr`/`safe_expr`, graph validation, immutable `State` helpers, sync/async stepping) plus graphviz, `Placeholder`, and narrow serde/validation specs. The persister matrix covers SQLite/memory, async SQLite, MongoDB, Redis sync/async, and PostgreSQL, while the serde matrix covers LangChain, pandas parquet, pickle, and pydantic allowlists. Tracking/visibility checks `LocalTrackingClient` runs, S3 buffering, action models, and `ActionSpan` tracers, and top-level tests guard the Apache release, ASF headers, sdist licensing, milestones, and CI smoke polling. See [[wiki/07-tests|Tests]].

### Q10. What release and maintenance automation lives in `scripts/`?
> [!tip]- Answer
> The scripts define a source-vs-distribution policy (library source and tests in source/sdist, built UI only in wheel, docs and other examples voters-only) and provide `apache_release.py` to build git-archive/sdist/wheel artifacts with GPG signing, SHA512 checksums, `twine check`, SVN upload, promotion, verification, and vote/result/announce emails. `verify_apache_artifacts.py` checks signatures, checksums, archive integrity, LICENSE/NOTICE/DISCLAIMER presence, RAT results, and reproducible rebuilds, while `ci_smoke_server.py` installs the wheel in a fresh venv and verifies UI serving plus project visibility. `generate_wheel_license.py`, `check_asf_headers.py`, `milestone_management_preview.py`, `setup_keys.sh`, and `templates/*.j2` handle wheel licensing, header enforcement, milestone previews, GPG onboarding, and email rendering. See [[wiki/08-scripts|Scripts]].

### Q11. What automation does `.github/` define for issues, CI, publishing, and governance?
> [!tip]- Answer
> Issue intake uses `bug_report.md`/`feature_request.md` scaffolding plus a Discord contact, PRs follow a 7-item checklist, Dependabot watches only `github-actions` monthly, and `labeler.yml` plus `auto-label.yml` apply 11 `area/*` labels with triage and rebase checks. The main Python CI runs `pre-commit` plus a 4-way Python 3.9–3.12 matrix across unit, S3-tracking, Bedrock, persister-DB, and example-validation jobs, with a separate Node 22 UI job. Publishing splits across `build-site.yml`, `docs.yml`, and `sphinx-docs.yml`, release safety runs through `release-validation.yml` artifact/smoke/equivalence jobs, and stale-assignment, stale-PR, and milestone bots enforce warn/unassign/close and semver milestone rules. See [[wiki/09-github-automation|.github]].

### Q12. What is the `burr-redirect` shim, and how does it stay in sync with `apache-burr`?
> [!tip]- Answer
> The `burr-redirect` package contains no source code and exists only so `pip install burr` keeps working, depending on version-pinned `apache-burr`; migration replaces `burr` with `apache-burr` in dependencies while `from burr.core import ...` stays unchanged and extras like `apache-burr[start]` carry over. `build.sh` requires exactly one `<version>` argument and an active virtualenv, then stamps, builds, `twine check`s, and uploads to TestPyPI/PyPI. `generate_pyproject.py` generates `pyproject.toml` from the template plus the root `pyproject.toml` so `[project.optional-dependencies]` never drifts, each extra as `apache-burr[<name>]==<version>`, with `[tool.setuptools] py-modules = []` preventing stray module installs. See [[wiki/10-burr-redirect|burr-redirect]].

### Q13. What do the repository top-level files define?
> [!tip]- Answer
> Root files define ASF identity and hygiene rather than runtime behavior: `.asf.yaml` sets GitHub description, homepage, merge buttons, `main` required checks, and notification routing. `.gitignore`, `.htaccess` 301 docs redirects, `.pre-commit-config.yaml` (black/isort/flake8 plus frontend lint and ASF-header checks), `.rat-excludes`, and `.style.yapf` (Google-based, 100 columns) control build hygiene and formatting. `CONTRIBUTING.rst`, `DISCLAIMER`, `LICENSE-sdist`/`LICENSE-wheel` with MIT attribution, and `NOTICE` carry the contributor workflow, incubator status, license terms, and copyright notice. See [[wiki/11-top-level-files|Top-Level Files]].

### Q14. Evaluation: a team building a decision-making agent with human review, persistence, and UI observability asks whether to adopt Burr — what do you recommend?
> [!tip]- Answer
> Recommend Burr when the app needs explicit state-machine control flow with human-in-the-loop halts, pluggable loader/saver persistence, and real-time telemetry with annotations and cost views, starting from the `simple-chatbot-intro` and persistence/tracker patterns. Prefer lighter or alternative orchestration only when async event-driven orchestration, non-state-machine web-service logic, or a non-Python runtime dominates, per Burr's own comparison table. Pilot with the counter plus one RAG or multi-agent example and the `burr` UI before committing the serving and CI release path. See [[wiki/01-overview|Overview]].
