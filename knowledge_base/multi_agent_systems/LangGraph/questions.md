---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: langchain-ai/langgraph

### Q1. What is LangGraph in one sentence, how is it installed, and what five capabilities does the README claim?
> [!tip]- Answer
> LangGraph is a low-level orchestration framework for building, managing, and deploying long-running, stateful agents, installed with `pip install -U langgraph`. The README claims durable execution that resumes after failures, human-in-the-loop inspection and modification of state, short-term plus long-term memory, LangSmith debugging with state-transition tracing, and production-ready deployment. See [[wiki/01-overview|Overview]].

### Q2. Which LangChain products pair with LangGraph, and what role does each play?
> [!tip]- Answer
> Deep Agents handles planning, subagents, and file-system use for complex tasks, while LangChain supplies integrations and composable components for LLM development. LangSmith provides evals, observability, and trajectory debugging, and LangSmith Deployment scales agents with discovery, reuse, configuration, sharing, and Studio prototyping. See [[wiki/01-overview|Overview]].

### Q3. What persistence contract does `libs/checkpoint` define, and how are checkpoint blobs and long-term memory handled?
> [!tip]- Answer
> `BaseCheckpointSaver` exposes `put`, `put_writes`, `get_tuple`, `list`, `delete_thread`, and `get_next_version` plus async variants, keyed by `thread_id` with optional `checkpoint_id` and `checkpoint_ns`. Blobs are serialized by `JsonPlusSerializer`, with strict msgpack mode via `LANGGRAPH_STRICT_MSGPACK` or an allowlist restricting decoding to safe types. Cross-thread memory uses `BaseStore` and `Item` with hierarchical namespaces, key-value storage, and optional vector search. See [[wiki/02-libs|Libs]].

### Q4. What do the prebuilt, CLI, and SDK packages provide, and how are they installed and reached?
> [!tip]- Answer
> `libs/prebuilt` ships `create_react_agent`, `ToolNode`, `tools_condition`, `ValidationNode`, and state/store injection helpers, and it is bundled so most users install `langgraph` directly. `libs/cli` scaffolds, hot-reload serves, and Docker-deploys apps from `langgraph.json` via `langgraph new/dev/up`. `libs/sdk-py` reaches the deployment server at `http://localhost:8123` with sync and async clients over assistants, threads, runs, crons, and store resources. See [[wiki/02-libs|Libs]].

### Q5. What is the status of `examples/`, and what does the preserved chat-simulator helper do?
> [!tip]- Answer
> `examples/` holds 35 files retained purely for archival purposes, with most notebooks reduced to moved-file stubs pointing at the consolidated LangChain docs. The preserved `simulation_utils.py` defines `SimulationState`, `create_simulated_user`, and `create_chat_simulator`, wiring user and assistant nodes with a `max_turns` stop rule and role-swapping so the persona sees the transcript from the user side. See [[wiki/03-examples|examples]].

### Q6. What is the delta-channel-dump tool, and how does it recover state without mutating the database?
> [!tip]- Answer
> It is a Postgres-only `dump.py` plus README that recovers channel state from threads written by `langgraph >= 1.2` before rollback, since old `add_messages` returns empty on the new snapshot format. It decodes msgpack EXT codes 0-7 including `EXT_DELTA_SNAPSHOT = 7`, walks `checkpoints`, `checkpoint_blobs`, and `checkpoint_writes`, and emits oldest-to-newest `seed` plus `writes` JSON. The operator reviews the JSON and re-applies it manually, since the tool performs no reducer application or automatic state update. See [[wiki/03-examples|examples]].

### Q7. How does `docs/generate_redirects.py` build the redirect site, and what is special about `llms.txt`?
> [!tip]- Answer
> It loads `redirects.json`, wipes and recreates `_site/`, then writes one HTML file per entry using zero-delay meta refresh plus canonical link, `noindex`, and hash-preserving JavaScript. Unmapped paths and the root index fall back to the LangGraph overview URL on `docs.langchain.com`. `llms.txt` cannot use HTML redirects, so the script fetches the live index with host, size, encoding, and heading validation and only then falls back to the committed copy. See [[wiki/04-docs|docs]].

### Q8. How does CI orchestrate lint, tests, and releases for the monorepo?
> [!tip]- Answer
> `ci.yml` uses path filtering over eight `libs/*` working directories and fans out to reusable lint, test, langgraph-test, CLI integration, and SDK integration workflows plus SDK-method and schema checks behind a `ci_success` gate. Releases are manual by working directory, split build and trusted-publish jobs, rehearse on TestPyPI, and tag as a bare version or `<short-pkg>==<version>`. Benchmarks compare pull-request runs against a cached main-branch baseline with `pyperf`. See [[wiki/05-github|.github]].

### Q9. How does the repo gate external contributions from issue filing through PR merge?
> [!tip]- Answer
> Free-form issues are disabled and routed to the forum and docs, bug reports require a structured form with reproduction and system info, and maintainer-only issues need an explicit checkbox. External PRs get an `external` label, earn `trusted-contributor` at five merged PRs, and must reference an assigned approved issue or face closing with a `missing-issue-link` label and later reopening on assignment. PRs also need a `Fixes #xx` line, a typed title, `make format/lint/test` evidence, and no dependency-file edits without permission. See [[wiki/05-github|.github]].

### Q10. Evaluation: a new contributor edits `libs/prebuilt`, adds a notebook demo under `examples/`, and asks what checks and conventions to follow — what would you recommend?
> [!tip]- Answer
> Recommend running `make format`, `make lint`, and `make test` in the changed library directory, using `TEST=path/to/test.py` for targeted runs, and using single backticks rather than Sphinx double backticks in docstrings. Advise that `examples/` is archival and new guidance belongs in the consolidated docs, and that the dependency map means a `prebuilt` change can affect `langgraph` downstream. Also remind them to follow the PR template, link an assigned approved issue, and leave dependency files untouched without permission. See [[wiki/06-top-level-files|top-level-files]].
