> [[index|Wiki]] | [[summary|Summary]]
# langchain-ai/langgraph — Digest
## 1. [[wiki/01-overview|Overview]]
**In one sentence:** LangGraph is a low-level orchestration framework for building, managing, and deploying long-running, stateful agents (01-overview.md:18, 01-overview.md:30).
## Key points
- LangGraph is a low-level orchestration framework for building stateful agents, with the tagline stated verbatim in the README header (01-overview.md:18).
- LangGraph is described as infrastructure for building, managing, and deploying long-running, stateful agents, trusted by companies including Klarna, Replit, and Elastic (01-overview.md:30).
- LangGraph is installed with `pip install -U langgraph` (01-overview.md:32-34).
- LangGraph provides durable execution that persists through failures and resumes from where it left off (01-overview.md:47).
- LangGraph supports human-in-the-loop oversight by inspecting and modifying agent state at any point during execution (01-overview.md:48).
- LangGraph provides comprehensive memory with short-term working memory and long-term persistent memory across sessions (01-overview.md:49).
- LangGraph pairs debugging via LangSmith visualization with production-ready deployment for stateful, long-running workflows (01-overview.md:50, 01-overview.md:51).
## 2. [[wiki/02-libs|Libs]]
**In one sentence:** `libs/` holds all runtime Python packages — the Pregel graph engine (`libs/langgraph`), persistence (`libs/checkpoint` + postgres/sqlite backends + conformance suite), prebuilt agents (`libs/prebuilt`), deployment CLI (`libs/cli`), and the deployment-server SDK (`libs/sdk-py`).
## Key points
- `libs/langgraph` is the low-level orchestration framework for long-running stateful agents with durable execution, streaming, human-in-the-loop, persistence and memory (`libs/langgraph/README.md:29206`).
- `libs/checkpoint` defines the persistence contract `BaseCheckpointSaver` with `put` / `put_writes` / `get_tuple` / `list` / `delete_thread` / `get_next_version` plus async variants, keyed by `thread_id` with optional `checkpoint_id` and `checkpoint_ns` (`libs/checkpoint/README.md:74`, `libs/checkpoint/langgraph/checkpoint/base/__init__.py:473`).
- Checkpoint blobs are serialized by `JsonPlusSerializer` (`dumps_typed`/`loads_typed`), with `LANGGRAPH_STRICT_MSGPACK=true` or `allowed_msgpack_modules` restricting deserialization to `SAFE_MSGPACK_TYPES` (`libs/checkpoint/langgraph/checkpoint/serde/_msgpack.py:1260`, `libs/checkpoint/langgraph/checkpoint/serde/jsonplus.py:1573`).
- `BaseStore`/`Item` provide cross-thread long-term memory with hierarchical namespaces, key-value storage and optional vector search, implemented in-memory, in SQLite and in Postgres (`libs/checkpoint/langgraph/store/base/__init__.py:1960`).
- `libs/prebuilt` ships the high-level agent API — `create_react_agent`, `ToolNode`, `tools_condition`, `ValidationNode`, `InjectedState`/`InjectedStore`/`ToolRuntime` — and is bundled with `langgraph` so most users install `langgraph`, not `langgraph-prebuilt`, directly (`libs/prebuilt/README.md:63139`, `libs/prebuilt/langgraph/prebuilt/__init__.py:63304`).
- `libs/cli` (`langgraph new/dev/up`) scaffolds, serves with hot reload, and Docker-deploys LangGraph apps from `langgraph.json` config (`libs/cli/README.md:18032`).
- `libs/sdk-py` (`get_client(url=...)`, default `http://localhost:8123`) manages assistants/threads/runs/crons/store over sync and async clients with SSE or WebSocket (`websockets>=14`, async-only) transports and at most 5 reconnect attempts (`libs/sdk-py/README.md:68763`).
- Evidence is cut: the chunk truncates most files longer than a screen, so claims below use only the visible prefixes; notably cut are `libs/checkpoint/langgraph/checkpoint/base/__init__.py:827`, `libs/checkpoint/langgraph/checkpoint/memory/__init__.py:1257`, `libs/checkpoint/langgraph/checkpoint/serde/jsonplus.py:1884`, `libs/checkpoint/langgraph/store/base/__init__.py:2417`, `libs/langgraph/langgraph/pregel/main.py:42162`, `libs/cli/langgraph_cli/config.py:21677`, `libs/cli/langgraph_cli/deploy.py:22225` (full truncated-file list in Truncation note).
## 3. [[wiki/03-examples|examples]]
**In one sentence:** The `examples/` component is an archival collection of agent-workflow demos plus two runnable Python helpers, with most notebooks reduced to moved-file stubs and one self-contained Postgres recovery script.
## Key points
- `examples/` holds 35 source files and is retained purely for archival purposes and no longer updated, with new examples published in the consolidated LangChain docs (`04-examples.md:5-11`, `examples/README.md:1-12`).
- All but a few files are ~41-42-line notebook stubs whose only cells are a `[This file has been moved](...)` link and the archival notice (`04-examples.md:22-66`, `04-examples.md:322-366`, `04-examples.md:1600-1643`).
- `examples/chatbot-simulation-evaluation/simulation_utils.py` (204 lines) is the one fully preserved chatbot-evaluation helper, defining `SimulationState`, `create_simulated_user`, and `create_chat_simulator` (`04-examples.md:114-128`, `04-examples.md:183-240`).
- `examples/delta-channel-dump/` is the only maintained operational tool: a Postgres-only `dump.py` plus `README.md` that recovers DeltaChannel state for `langgraph >= 1.2` threads before rollback (`04-examples.md:460-478`, `04-examples.md:597-622`).
- `dump.py` decodes LangGraph msgpack EXT codes 0-7 including `EXT_DELTA_SNAPSHOT = 7`, walks `checkpoints` / `checkpoint_blobs` / `checkpoint_writes`, and emits oldest-to-newest `seed` + `writes` JSON without mutating the database (`04-examples.md:637-645`, `04-examples.md:879-929`, `04-examples.md:580-581`).
- `examples/rag/langgraph_agentic_rag.ipynb` preserves a visible agentic-RAG pattern (index 3 blog URLs, `create_retriever_tool`, `AgentState` with `add_messages`) before its truncation point (`04-examples.md:1448-1494`, `04-examples.md:1527-1530`).
- The chunk truncates `examples/delta-channel-dump/dump.py` at `parse_args` (`04-examples.md:985-987`) and truncates six RAG notebooks (`langgraph_adaptive_rag_cohere.ipynb`, `langgraph_adaptive_rag_local.ipynb`, `langgraph_agentic_rag.ipynb`, `langgraph_crag.ipynb`, `langgraph_self_rag.ipynb`, `langgraph_self_rag_pinecone_movies.ipynb`) (`04-examples.md:1329`, `04-examples.md:1349`, `04-examples.md:1537`, `04-examples.md:1557`, `04-examples.md:1577`, `04-examples.md:1597`); contents past those cut points are not claimed here.
## 4. [[wiki/04-docs|docs]]
**In one sentence:** The `docs/` component is a static redirect shim that maps legacy LangGraph URLs to `docs.langchain.com` and publishes an `llms.txt` index.
## Key points
- `docs/` contains 4 source files and publishes no library code, only a redirect site plus an LLM index (`03-docs.md:5`) — `docs/.gitignore:1` ignores the generated `_site/` output directory (`03-docs.md:8-9`).
- `docs/generate_redirects.py:163-176` implements `generate_redirects()`, which loads `redirects.json`, wipes and recreates `_site/`, then writes one HTML file per redirect entry (`03-docs.md:163-175`).
- Redirect pages use zero-delay meta refresh plus canonical link, `noindex`, and hash-preserving JavaScript defined in `HTML_TEMPLATE` (`docs/generate_redirects.py:49-63`), with separate `ROOT_HTML_TEMPLATE` (`docs/generate_redirects.py:65-81`) and `CATCHALL_404_TEMPLATE` (`docs/generate_redirects.py:83-102`) for the root index and 404 fallback.
- Any path not in the redirect map falls back to `DEFAULT_REDIRECT = "https://docs.langchain.com/oss/python/langgraph/overview"` (`docs/generate_redirects.py:38`), used for both the root `index.html` (`docs/generate_redirects.py:203-207`) and `404.html` catchall (`docs/generate_redirects.py:209-212`).
- `llms.txt` cannot use HTML redirects, so the script publishes the live docs-site index fetched from `CANONICAL_LLMS_URL` and only falls back to the committed `docs/llms.txt` copy (`docs/generate_redirects.py:214-226`); `fetch_canonical_llms_txt()` validates host, size, encoding, and heading before accepting it (`docs/generate_redirects.py:111-160`).
- `docs/llms.txt:1-3` is the committed fallback Markdown index titled `# Docs by LangChain: LangGraph (Python)` listing ~40 doc links under `## LangGraph (Python)` (`03-docs.md:235-287`).
- `docs/redirects.json:1` is a flat old-path to new-URL map (e.g. `"/how-tos/stream-values"` to `"https://docs.langchain.com/oss/python/langgraph/streaming"`) covering streaming, graph-api, memory, cloud/LangSmith, and tutorial relocations (`03-docs.md:291-414`); the chunk truncates this file at `/concepts/sdk` (`03-docs.md:415-416`), so entries after that point were cut and are not described here.
## 5. [[wiki/05-github|.github]]
**In one sentence:** `.github/` is LangGraph's repo-automation layer — issue/PR templates, CI lint/test/integration orchestration, release publishing, benchmark tracking, and external-contributor gating — with no runtime library code.
## Key points
- Bug reports are forced through a structured form (`bug-report.yml`) requiring checkboxes (bug-not-question, descriptive title, GitHub search, latest-version check, minimal reproducible example) plus required `reproduction`, `description`, and `system-info` fields (02-github.md:30-129).
- Free-form issues are disabled (`blank_issues_enabled: false`) and routed to the LangChain Forum, LangGraph docs, API reference, or docs repo via `config.yml` contact links (02-github.md:131-149).
- Maintainer-only issues use `privileged.yml`, which demands the `I am a LangGraph maintainer` checkbox and warns not to start PR work unless explicitly assigned (02-github.md:151-182).
- The PR template requires a `Fixes #xx` line, `TYPE(SCOPE): DESCRIPTION` title per `pr_lint.yml`, `make format/lint/test` evidence, and prior maintainer approval/assignment, and forbids touching `uv.lock` or `pyproject.toml` deps without permission (02-github.md:184-227).
- `ci.yml` is a path-filtered orchestrator (`dorny/paths-filter`) over 8 `libs/*` working-directories that fans out to reusable `_lint.yml`, `_test.yml`, `_test_langgraph.yml`, CLI `_integration_test.yml`, SDK `_sdk_integration_test.yml`, plus `check-sdk-methods`, `check-schema`, and a `ci_success` aggregator gate (02-github.md:1589-1763).
- Releases are manual (`workflow_dispatch` with `working-directory` input, default `libs/langgraph`), keep build and publish in separate jobs for trusted PyPI publishing (`id-token: write`), rehearse on TestPyPI via `_test_release.yml`, and tag releases as `<version>` or `<short-pkg>==<version>` with `ncipollo/release-action` (02-github.md:1875-2196).
- External-contributor governance chains `tag-external-prs.yml` / `tag-external-issues.yml` (`external`/`internal` + `trusted-contributor` at `TRUSTED_THRESHOLD = 5` merged PRs) into `require_issue_link.yml` (closes PRs lacking `closes|fixes|resolves #N` plus author assignment) with recovery via `reopen_on_assignment.yml` and maintainer `bypass-issue-check` override (02-github.md:2198-2656, 2682-3158).
- Dependency maintenance is monthly Dependabot (`github-actions`, `uv` per `libs/*`, `npm` for CLI JS examples, grouped `minor-and-patch` vs `major`) plus a weekly Sunday `uv lock --upgrade` job that opens a `deps/uv-lock-upgrade` PR via `peter-evans/create-pull-request` (02-github.md:405-596, 3160-3206).
## 6. [[wiki/06-top-level-files|top-level-files]]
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
## The system in five moves
1. Start from the promise: LangGraph presents itself as low-level infrastructure for long-running, stateful agents with durable execution, human-in-the-loop, memory, and deployment.
2. Build the runtime in `libs/`: the Pregel graph engine executes stateful graphs while checkpoint savers, stores, and serializers provide persistence and memory.
3. Offer the fast path on top: prebuilt ReAct agents and ToolNode bundle the engine, reached by most users through `langgraph`, and deployed via the CLI and server SDK.
4. Preserve usage history in `examples/` and redirects in `docs/`: old demos become archival stubs with only helpers and recovery tooling left runnable, while legacy doc URLs map to the consolidated docs site.
5. Hold it together with repo machinery: root files define the monorepo layout and contributor checks, and `.github/` enforces triage, path-filtered CI, releases, and external-contributor gating.
