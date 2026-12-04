# Technical Analysis: langchain-ai/langgraph

**Repository:** https://github.com/langchain-ai/langgraph
**Version analyzed:** unknown
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview / What Problem It Solves

LangGraph addresses orchestration of long-running, stateful agent workflows: execution that survives failures, carries working memory within a run and persistent memory across sessions, and permits inspection and mutation of state mid-run for human oversight (01-overview.md:18, 01-overview.md:30, 01-overview.md:47-49).

The repo answers this as a low-level framework rather than a prebuilt agent. The README tagline states it is a low-level orchestration framework for building stateful agents (01-overview.md:18), and the capabilities table claims durable execution with resume-from-checkpoint, human-in-the-loop state edits, short-term plus long-term memory, LangSmith tracing, and production deployment infrastructure (01-overview.md:47-51). The primary user is a Python developer building custom agents or multi-actor workflows who needs explicit control over state, branching, persistence, and deployment, as opposed to a user wanting an out-of-box agent (the latter is directed to Deep Agents, a higher-level package built on LangGraph) (01-overview.md:36-37). Installation is `pip install -U langgraph` (01-overview.md:32-34), with a separate JS/TS implementation noted as LangGraph.js (01-overview.md:39).

## 2. High-Level Architecture

```
User code (StateGraph / MessageGraph / create_react_agent)
  │
  ▼
Graph compiler ──► Channels ──► Pregel engine (_algo / _loop / _runner)
  │                   │                  │
  ▼                   ▼                  ▼
ToolNode / nodes ──► Writes ──► Checkpointer (memory / sqlite / postgres)
  │                                          │
  ▼                                          ▼
Streaming (stream / run_stream / mux) ◄── State snapshots / Store (BaseStore)
  │
  ▼
Deploy / operate: CLI (langgraph.json) ─► Server ─► SDK client (sync/async, SSE/WS)
  │
  ▼
Observe: LangSmith traces / evals
```

Data flow:

1. Developer defines nodes, edges, reducers, and state schema via `StateGraph`/`MessageGraph` with `START`/`END`, branching in `graph/_branch.py:35438`, reducers in `graph/message.py:35776`, and compilation in `graph/state.py:36127` (02-libs.md:61). Prebuilt users instead call `create_react_agent(model, tools)` (02-libs.md:64).
2. At invoke time the Pregel engine schedules ready tasks (`pregel/_algo.py:36780`), executes them via the run loop (`pregel/_loop.py:38512`) and runner (`pregel/_runner.py:40178`), applying writes through `ChannelWrite`/`ChannelWriteEntry` (`pregel/_write.py:41258) (02-libs.md:61).
3. Channel updates flow through typed `BaseChannel` subtypes (`channels/base.py:33503`) — `AnyValue`, `BinOp`, `LastValue`, `Topic`, `EphemeralValue`, `NamedBarrierValue`, `UntrackedValue`, beta `DeltaChannel` — and are recorded with version metadata for time-travel and resumption (02-libs.md:61).
4. After each step the engine persists to the configured `BaseCheckpointSaver` (`put`/`put_writes`/`get_tuple`/`list`) keyed by `thread_id` with optional `checkpoint_id` and `checkpoint_ns`, plus cross-thread `BaseStore`/`Item` long-term memory and optional vector search (02-libs.md:6, 02-libs.md:8).
5. Results return via `invoke`/`stream`/`batch` on the public `Pregel` class (`pregel/main.py:41747`), with the streaming stack in `langgraph/stream/` (`run_stream.py:43849`, `_mux.py:43263`) and remote-graph access via `pregel/remote.py:42818` (02-libs.md:61).
6. For production the CLI packages `langgraph.json` apps (`langgraph dev/up`) and serves them; the SDK (`get_client(url=...)`) manages assistants/threads/runs/crons/store over HTTP SSE or WebSocket, and LangSmith provides tracing, evals, and deployment (02-libs.md:10, 02-libs.md:11, 01-overview.md:64-67).

Persistent state lives in two places: per-thread checkpoints (channel values, versions, writes, metadata) in the checkpointer backends — in-memory dict, SQLite, or Postgres — and cross-thread long-term memory in `BaseStore` implementations (in-memory, SQLite, Postgres) with hierarchical namespaces (02-libs.md:8, 02-libs.md:49-55). Cache state (`BaseCache` over `FullKey`) lives separately with TTL or Redis backing (02-libs.md:45).

## 3. The Stateful Graph: Pregel, Channels, and Checkpointed State

Representation: a compiled graph is a Pregel dataflow over named channels. `Checkpoint` is a `TypedDict` with `v`, `id`, `ts`, `channel_values`, `channel_versions`, `versions_seen`, and `updated_channels` (`libs/checkpoint/langgraph/checkpoint/base/__init__.py:473`) (02-libs.md:15-25). Threads are addressed by config convention `{"configurable": {"thread_id": "1"}}`, with an optional `checkpoint_id` for time-travel (`libs/checkpoint/README.md:114`) (02-libs.md:36-40). Checkpoint IDs are time-ordered `uuid6` values (`libs/checkpoint/langgraph/checkpoint/base/id.py:830`) (02-libs.md:41-44).

Named kinds/types:

- Graph definitions: `StateGraph`, `MessageGraph`, `add_messages`, `MessagesState`, `START`, `END` re-exported from `libs/langgraph/langgraph/graph/__init__.py:35421` (02-libs.md:61).
- Channels: `BaseChannel` (`libs/langgraph/langgraph/channels/base.py:33503`); `AnyValue` (`channels/any_value.py:33426`), `BinOp`, `LastValue` (`channels/last_value.py:34080`), `Topic` (`channels/topic.py:34507`), `EphemeralValue(typ, guard=True)` (`channels/ephemeral_value.py:33996`), `NamedBarrierValue`, `UntrackedValue`, beta `DeltaChannel` with `snapshot_frequency` (02-libs.md:61).
- Runtime types: `Runtime` (`runtime.py:43176`), `Send`, `Command`, `Interrupt`, `StateSnapshot`, `PregelTask` (`types.py:44826`), errors `EmptyChannelError`, `InvalidUpdateError` (`errors.py:34855`) (02-libs.md:61).
- Persistence: `BaseCheckpointSaver` with `get_tuple`/`list`/`put`/`put_writes`/`delete_thread`/`get_next_version` plus async variants; `BaseStore`/`Item(value, key, namespace)` with `GetOp`/`PutOp`/`SearchOp`/`ListOp`; `BaseCache` with `get`/`aget`/`set`/`aset`/`clear`/`aclear` over `FullKey = tuple[Namespace, str]` (02-libs.md:6, 02-libs.md:8, 02-libs.md:45).
- Prebuilt: `create_react_agent`, `ToolNode`, `ToolCallTransformer`, `tools_condition`, `ValidationNode`, `InjectedState`/`InjectedStore`/`ToolRuntime` (`libs/prebuilt/langgraph/prebuilt/__init__.py:63304`) (02-libs.md:9).

Key queries: fetch a thread's latest checkpoint, list history with filter/before/limit, batch-operate the store, and subscribe to stream modes. Verbatim config convention:

```python
{"configurable": {"thread_id": "1"}}
{"configurable": {"thread_id": "1", "checkpoint_id": "0c62ca34-ac19-445d-bbb0-5b4984975b2a"}}
```
(`libs/checkpoint/README.md:114`) (02-libs.md:36-40). Verbatim safety gate for deserialization:

```python
STRICT_MSGPACK_ENABLED = os.getenv("LANGGRAPH_STRICT_MSGPACK", "false").lower() in ("1", "true", "yes")
```
(`libs/checkpoint/langgraph/checkpoint/serde/_msgpack.py:1260`) (02-libs.md:45-48).

## 4. LLM / External Service Integration

The core runtime (`libs/langgraph`, `libs/checkpoint`) calls no LLM itself; models are injected by the caller. `create_react_agent(model, tools)` takes any chat model, and `ToolNode` executes tool calls in parallel with state/store injection (`libs/prebuilt/langgraph/prebuilt/tool_node.py:64093`, `libs/prebuilt/langgraph/prebuilt/chat_agent_executor.py:63624`) (02-libs.md:64). The only fully preserved example helper defaults to `ChatOpenAI(model="gpt-3.5-turbo")` and builds embeddings with `OpenAIEmbeddings()` plus `RecursiveCharacterTextSplitter`/`Chroma` retrieval in the visible RAG notebook (03-examples.md:60-68, 03-examples.md:167-189).

Providers observed in wiki evidence: OpenAI (chat + embeddings), Cohere and local-embedding variants by notebook filename, Pinecone by notebook filename, Postgres as checkpoint/store backend, Redis as cache backend, LangSmith for tracing/evals/deployment (01-overview.md:64-67, 02-libs.md:45-55, 03-examples.md:166-199).

Required vs optional: no LLM call is required to compile or run a pure graph; an LLM becomes required only when the graph contains an agent node or when using `create_react_agent`/simulation helpers. Postgres/Redis/LangSmith are optional backends; default local development uses in-memory or SQLite checkpointers (02-libs.md:51-55).

Environment variables and config keys attested in wiki:

| Variable | Default / meaning |
|---|---|
| `LANGGRAPH_STRICT_MSGPACK` | `"false"`; when `"1"/"true"/"yes"` restricts deserialization to `SAFE_MSGPACK_TYPES` (`libs/checkpoint/langgraph/checkpoint/serde/_msgpack.py:1260`) (02-libs.md:45-48) |
| `LANGGRAPH_DELTA_MAX_SUPERSTEPS_SINCE_SNAPSHOT` | Default `5000` (`DELTA_MAX_SUPERSTEPS_SINCE_SNAPSHOT`); recorded in `CheckpointMetadata.counters_since_delta_snapshot` (02-libs.md:61) |
| `DATABASE_URI` | Fallback for `--database-uri` in `examples/delta-channel-dump/dump.py` (03-examples.md:126-147) |
| `LANGSMITH_API_KEY` | Optional input to CLI `_integration_test.yml` and secret for `_sdk_integration_test.yml` (05-github.md:87-89) |
| `allowed_msgpack_modules` / `SAFE_MSGPACK_METHODS` | Code-level allowlist (`{("datetime", "datetime", "fromisoformat")}`) alongside `SAFE_MSGPACK_TYPES` (02-libs.md:45-48) |

## 5. The Durable Execution Pipeline: Compile to Checkpointed Stream

1. `StateGraph.compile()` — full state-graph compiler in `libs/langgraph/langgraph/graph/state.py:36127`; re-exports in `libs/langgraph/langgraph/graph/__init__.py:35421`; branching helpers in `libs/langgraph/langgraph/graph/_branch.py:35438`; message reducers in `libs/langgraph/langgraph/graph/message.py:35776` (02-libs.md:61).
2. `Pregel.invoke/stream/batch` — public entry on the 4458-line `Pregel` class in `libs/langgraph/langgraph/pregel/main.py:41747` (02-libs.md:61). Scheduling computed in `libs/langgraph/langgraph/pregel/_algo.py:36780`; step iteration in the 2105-line run loop `libs/langgraph/langgraph/pregel/_loop.py:38512`; task execution in `libs/langgraph/langgraph/pregel/_runner.py:40178`; retries in `libs/langgraph/langgraph/pregel/_retry.py:39846` (02-libs.md:61).
3. `ChannelWrite.apply()` — writes fanned out via `ChannelWrite`, `ChannelWriteEntry`, `PASSTHROUGH` in `libs/langgraph/langgraph/pregel/_write.py:41258` into typed channels derived from `libs/langgraph/langgraph/channels/base.py:33503` (02-libs.md:61).
4. `BaseCheckpointSaver.put()` / `put_writes()` — per-step persistence in `libs/checkpoint/langgraph/checkpoint/base/__init__.py:473`, checkpoint mechanics in `libs/langgraph/langgraph/pregel/_checkpoint.py:37462`, serialization via `JsonPlusSerializer.dumps_typed`/`loads_typed` (`libs/checkpoint/langgraph/checkpoint/serde/jsonplus.py:1573`) and msgpack gate in `libs/checkpoint/langgraph/checkpoint/serde/_msgpack.py:1260` (02-libs.md:6-7).
5. `ToolNode.execute()` / `tools_condition.route()` — prebuilt agent step: `create_react_agent` in `libs/prebuilt/langgraph/prebuilt/chat_agent_executor.py:63624`, tool fan-out in `libs/prebuilt/langgraph/prebuilt/tool_node.py:64093`, single-call handle `ToolCallStream` in `libs/prebuilt/langgraph/prebuilt/_tool_call_stream.py:63332` (02-libs.md:64).
6. `run_stream/transformers/mux` — delivery via `libs/langgraph/langgraph/stream/run_stream.py:43849`, `libs/langgraph/langgraph/stream/_mux.py:43263`, `libs/langgraph/langgraph/stream/transformers.py:44507`, types in `libs/langgraph/langgraph/stream/_types.py`; remote-graph client in `libs/langgraph/langgraph/pregel/remote.py:42818` (02-libs.md:61).
7. `get_client.threads.runs` — operational path: `get_client(url="http://localhost:8123")` in `libs/sdk-py/langgraph_sdk/_async/__init__.py:71205`, wire types in `libs/sdk-py/langgraph_sdk/schema.py:78340`, SSE/WS transport in `libs/sdk-py/langgraph_sdk/stream/` (`controller.py:78933`), auth via `auth:` path in `langgraph.json` (02-libs.md:70).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `libs/langgraph/langgraph/pregel/main.py` | 4458 (`main.py:41747`) | Public `Pregel` with `invoke/stream/batch` sync/async (02-libs.md:61) |
| `libs/langgraph/langgraph/pregel/_loop.py` | 2105 (`_loop.py:38512`) | Step run loop driving scheduling, checkpoints, interrupts (02-libs.md:61) |
| `libs/langgraph/langgraph/graph/state.py` | large, truncated (`state.py:36127`) | `StateGraph` compiler (02-libs.md:61) |
| `libs/langgraph/langgraph/pregel/_algo.py` | truncated (`_algo.py:36780`) | Task scheduling / superstep computation (02-libs.md:61) |
| `libs/langgraph/langgraph/channels/base.py` | (`base.py:33503`) | `BaseChannel` contract all channel types extend (02-libs.md:61) |
| `libs/checkpoint/langgraph/checkpoint/base/__init__.py` | truncated past `:827` (`:473`) | `Checkpoint` type + `BaseCheckpointSaver` contract (02-libs.md:6) |
| `libs/checkpoint/langgraph/store/base/__init__.py` | truncated (`:1960`) | `BaseStore`/`Item` cross-thread memory + vector search (02-libs.md:8) |
| `libs/prebuilt/langgraph/prebuilt/chat_agent_executor.py` | 1016 (`:63624`) | `create_react_agent(model, tools)` implementation (02-libs.md:64) |
| `libs/prebuilt/langgraph/prebuilt/tool_node.py` | truncated (`:64093`) | `ToolNode` parallel execution with injection (02-libs.md:64) |
| `libs/cli/langgraph_cli/cli.py` | 1044 (`cli.py:20943`) | `langgraph new/dev/up` command implementation (02-libs.md:67) |
| `libs/cli/langgraph_cli/config.py` | 1865 (`config.py:21314`) | `langgraph.json` validation and config model (02-libs.md:67) |
| `libs/cli/langgraph_cli/deploy.py` | 2806 (`deploy.py:21837`) | Docker build/deploy path for `up` (02-libs.md:67) |
| `libs/sdk-py/langgraph_sdk/schema.py` | 978 (`schema.py:78340`) | Assistants/threads/runs/crons/store wire types (02-libs.md:70) |
| `docs/generate_redirects.py` | ~228 (`:163-228`) | Builds `_site/` redirect HTML + `llms.txt` fallback (04-docs.md:19-86) |
| `examples/delta-channel-dump/dump.py` | truncated at `parse_args` | Postgres DeltaChannel recovery tool, EXT 0-7 decoding (03-examples.md:123-164) |
| `examples/chatbot-simulation-evaluation/simulation_utils.py` | 204 | `SimulationState`, `create_simulated_user`, `create_chat_simulator` (03-examples.md:59-121) |
| `AGENTS.md` | 64+ | Monorepo inventory, dependency map, pre-PR checks (06-top-level-files.md:94-149) |

## 7. Dependencies

Wiki evidence captures only runtime extras and pinned test versions; `pyproject.toml`/`uv.lock` bodies are truncated and not claimed (02-libs.md:12, 02-libs.md:73).

| Package | Version constraint | Purpose |
|---|---|---|
| `websockets` | `>=14` | Async-only WebSocket transport for SDK streaming (02-libs.md:11) |
| `psycopg[binary]` | no pinned version stated | Postgres driver for `dump.py` recovery script (03-examples.md:126-137) |
| `ormsgpack` | no pinned version stated | Msgpack decoding of checkpoint blobs in `dump.py` (03-examples.md:126-137) |
| `langgraph` | `>= 1.2` | DeltaChannel-format threads recoverable by `dump.py` (03-examples.md:123-124) |
| `langgraph` | `==1.2.6` | Prerelease integration-test assertion (`_integration_test.yml`) (05-github.md:87) |
| `langchain-openai` | `==1.1.14` | Prerelease integration-test assertion (05-github.md:87) |
| `langchain-anthropic` | `==1.4.6` | Prerelease integration-test assertion (05-github.md:87) |
| `deepagents` | `0.6.x` (new) / `0.5.x` (rollback target) | Server/OSS apps affected by DeltaChannel migration (03-examples.md:123-124) |
| `langchain-core` | unpinned in visible imports | Messages, prompts, runnables used by simulation helper (03-examples.md:60-68) |

Production dependency map stated in `AGENTS.md:46-60`: `checkpoint` feeds `checkpoint-postgres`, `checkpoint-sqlite`, `prebuilt`, `langgraph`; `prebuilt` feeds `langgraph`; `sdk-py` feeds `langgraph` and `cli`; `sdk-js` standalone (06-top-level-files.md:119-136).

## 8. CLI / Usage Surface

Entry points:

| Entry | Command | Purpose |
|---|---|---|
| `pip install -U langgraph` | install | Runtime install (`01-overview.md:32-34`) |
| `langgraph new [PATH] --template TEMPLATE` | scaffold | New app from template (`libs/cli/README.md:18032`) (02-libs.md:67) |
| `langgraph dev [--host 127.0.0.1] [--port 2024] [--no-reload] [--debug-port N] [--no-browser] [-c langgraph.json]` | serve | Hot-reload local server; needs `langgraph-cli[inmem]` extra (02-libs.md:67) |
| `langgraph up` | deploy | Docker deployment (02-libs.md:67) |
| `python docs/generate_redirects.py` | docs build | Reads `redirects.json`, regenerates `_site/` (`docs/generate_redirects.py:15-27`) (04-docs.md:19-34) |
| `python3 dump.py --thread-id UUID --channel NAME --output recovery.json` | recover | Postgres DeltaChannel recovery (03-examples.md:126-147) |
| `make format / make lint / make test`, `TEST=path/to/test.py make test` | contribute | Per-library pre-PR checks (06-top-level-files.md:103-117) |
| `get_client(url="http://localhost:8123")` | SDK | Sync/async assistants/threads/runs/crons/store client (02-libs.md:11) |

Env-var table: see Section 4 (`LANGGRAPH_STRICT_MSGPACK`, `LANGGRAPH_DELTA_MAX_SUPERSTEPS_SINCE_SNAPSHOT`, `DATABASE_URI`, `LANGSMITH_API_KEY`).

Config tables:

| File | Format | Keys / behavior |
|---|---|---|
| `langgraph.json` | JSON app config | Graph entrypoints, `auth: {path}` for SDK `Auth`, build/deploy settings; schema pinned in `libs/cli/schemas/schema.json:24608` + `schema.v0.json:24935`; validated by `langgraph_cli.config.validate_config_file` (02-libs.md:67, 05-github.md:77-78) |
| `docs/redirects.json` | `{old-path: new-URL}` | e.g. `"/how-tos/stream-values"` to `"https://docs.langchain.com/oss/python/langgraph/streaming"`; path rule strips leading `/`, short suffixes written as files, others as `<path>/index.html` (04-docs.md:102-119, 04-docs.md:76-84) |
| `docs/llms.txt` | Markdown index fallback | `# Docs by LangChain: LangGraph (Python)` with ~40 links; live copy fetched from `CANONICAL_LLMS_URL` with host/size/encoding/heading validation (04-docs.md:87-100, 04-docs.md:74) |

## 9. Extensibility Points

- Custom persistence: subclass `BaseCheckpointSaver` (`get_tuple`/`list`/`put`/`put_writes`/`delete_thread`/`get_next_version` + async variants, `libs/checkpoint/langgraph/checkpoint/base/__init__.py:473`) for new backends; follow the conformance suite in `libs/checkpoint-conformance/.../spec/` (`test_put.py`, `test_get_tuple.py`, `test_list.py`, `test_put_writes.py`, `test_delete_thread.py`, `test_copy_thread.py`, `test_prune.py`) (02-libs.md:6, 02-libs.md:57).
- Custom long-term memory: subclass `BaseStore` (`libs/checkpoint/langgraph/store/base/__init__.py:1960`) with `GetOp`/`PutOp`/`SearchOp`/`ListOp` batch ops and embedding helpers `ensure_embeddings`/`get_text_at_path`/`tokenize_path` (`embed.py:2796`) (02-libs.md:49).
- Custom channels: subclass `BaseChannel` (`libs/langgraph/langgraph/channels/base.py:33503`) implementing `checkpoint`/`from_checkpoint`/`update`/`get`; see `LastValue`, `Topic`, `EphemeralValue`, beta `DeltaChannel` for reducer and snapshot patterns (02-libs.md:61).
- Custom caching: subclass `BaseCache` (`libs/checkpoint/langgraph/cache/base/__init__.py:193`); reference `InMemoryCache` TTL handling and `RedisCache(redis, *, serde=None, prefix="langgraph:cache:")` (02-libs.md:45).
- Custom agents/tools: use `create_react_agent`, `ToolNode`, `tools_condition`, `ValidationNode`, `ToolCallTransformer`, `InjectedState`/`InjectedStore`/`ToolRuntime` (`libs/prebuilt/langgraph/prebuilt/__init__.py:63304`); node logic lives in `chat_agent_executor.py:63624` and `tool_node.py:64093` (02-libs.md:64).
- Custom deployment flows: extend `libs/cli/langgraph_cli/config.py:21314` (validation), `deploy.py:21837`/`docker.py:22228` (packaging), `uv_lock.py:23909` (locking) (02-libs.md:67).
- Custom client transports: extend SDK `stream/` (`controller.py:78933`, `transport/http.py`, `transport/ws.py`) and `auth/`/`cache.py:77116`/`encryption/` (02-libs.md:70).

## 10. Limitations and Gotchas

- **In-memory checkpointing is not production storage.** `InMemorySaver` keys `thread_id → checkpoint_ns → checkpoint_id` and is documented for testing/debugging only; production requires `langgraph-checkpoint-postgres` (or SQLite for local dev), with Postgres needing explicit `.setup()` and `autocommit=True, row_factory=dict_row` on manual connections (02-libs.md:51-55).
- **Old readers silently drop DeltaChannel state.** Threads written by `langgraph >= 1.2` cannot be read by `deepagents 0.5.x / langgraph < 1.2` — old `add_messages` returns an empty list on `EXT_DELTA_SNAPSHOT` — so rollback requires running the Postgres-only, non-mutating `dump.py` recovery and manual `update_state` re-application; the tool does no AES/custom-encryption decryption and applies no reducers itself (03-examples.md:123-164).
- **`examples/` is frozen and most notebooks are stubs.** The directory is retained purely for archival purposes (35 files); all but `simulation_utils.py`, the delta-dump tool, and the partially visible agentic-RAG notebook are ~41-line moved-file pointers to `docs.langchain.com`, so cloning examples as current guidance risks stale APIs (03-examples.md:4-11, 03-examples.md:31-58).
- **Serialization lockdown can break custom types.** Enabling `LANGGRAPH_STRICT_MSGPACK=true` restricts deserialization to `SAFE_MSGPACK_TYPES` (datetime/uuid/decimal/collections/ipaddress/pathlib/zoneinfo/`re.compile`/langchain-core messages/`langgraph.types`) plus one safe method; payloads outside that set fail, and CI runs the strict suite only on Python 3.13 `test_pregel.py`/`test_pregel_async.py` (02-libs.md:45-48, 05-github.md:81-89).
- **External contributions are gated, not just reviewed.** Free-form issues are disabled (`blank_issues_enabled: false`) in favor of forum/docs links; PRs need `Fixes #xx`, `TYPE(SCOPE): DESCRIPTION` titles, `make format/lint/test` evidence, no `uv.lock`/`pyproject.toml` changes without permission, and for `external`-labeled authors an assigned linked issue — otherwise `require_issue_link.yml` closes the PR (reopened only on assignment) (05-github.md:4-10, 05-github.md:106-111).
- **`docs/` in-repo is a redirect shim, not documentation.** Four files only: `_site/` output (gitignored), `generate_redirects.py` (meta-refresh + canonical + `noindex` + hash-preserving JS), `redirects.json` (truncated at `/concepts/sdk` in the chunk), and an `llms.txt` fallback that may be stale when the live fetch fails (04-docs.md:4-12, 04-docs.md:86-122).

## 11. How It Compares to Alternatives

- **Deep Agents** (LangChain higher-level package built on LangGraph): adds planning, subagents, and filesystem use for complex tasks (`01-overview.md:64`); choose it for fast agent assembly, LangGraph for explicit graph/state control (01-overview.md:36-37).
- **LangChain** (composable LLM components/integrations) (`01-overview.md:65`): provides runnables, prompts, messages, and model integrations consumed by LangGraph nodes (e.g. `langchain_core.messages/prompts/runnables` in `simulation_utils.py`); LangGraph adds durable multi-step orchestration, checkpoints, and streaming on top.
- **LangSmith (observability + Deployment/Studio)** (`01-overview.md:66-67`): trace paths, capture state transitions, evaluate trajectories, and deploy/scale/share agents with visual prototyping; it is the paired operate-and-observe layer, not a graph-engine replacement.
- **LangGraph.js** (separate JS/TS repo; `libs/sdk-js/README.md:68503` is a 12-line stub) (02-libs.md:70): same orchestration model for JavaScript consumers with separate docs (01-overview.md:39); Python `langgraph` remains the primary implementation analyzed here.

Positioning: LangGraph is the low-level durable-state substrate in the LangChain stack — Deep Agents and LangSmith consume or operate it, LangChain supplies its node primitives, and the JS SDK mirrors it — selected when explicit state, branching, memory, human-in-the-loop, and resumable execution matter more than one-call agent scaffolding.

## Appendix: Selected Code Snippets

1. Checkpoint saver contract (`libs/checkpoint/langgraph/checkpoint/base/__init__.py:473`, visible prefix per 02-libs.md:15-35):

```python
class Checkpoint(TypedDict):
    v: int
    id: str
    ts: str
    channel_values: dict[str, Any]
    channel_versions: ChannelVersions
    versions_seen: dict[str, ChannelVersions]
    updated_channels: list[str] | None
```

```python
class BaseCheckpointSaver(Generic[V]):
    serde: SerializerProtocol = JsonPlusSerializer()
    def get_tuple(self, config: RunnableConfig) -> CheckpointTuple | None: ...
    def list(self, config, *, filter=None, before=None, limit=None): ...
    def put(self, config, checkpoint: Checkpoint, metadata: CheckpointMetadata,
            new_versions: ChannelVersions) -> RunnableConfig: ...
    def put_writes(self, config, writes, task_id: str, task_path: str = "") -> None: ...
    def delete_thread(self, thread_id: str) -> None: ...
```

2. Thread config convention (`libs/checkpoint/README.md:114` per 02-libs.md:36-40):

```python
{"configurable": {"thread_id": "1"}}
{"configurable": {"thread_id": "1", "checkpoint_id": "0c62ca34-ac19-445d-bbb0-5b4984975b2a"}}
```

3. Simulation state and stop rule (`examples/chatbot-simulation-evaluation/simulation_utils.py` per 03-examples.md:70-84, 03-examples.md:108-119):

```python
class SimulationState(TypedDict):
    messages: Annotated[List[AnyMessage], add_messages]
    inputs: Optional[dict[str, Any]]
```

```python
def _should_continue(state: SimulationState, max_turns: int = 6):
    messages = state["messages"]
    # TODO support other stop criteria
    if len(messages) > max_turns:
        return END
    elif messages[-1].content.strip() == "FINISHED":
        return END
    else:
        return "assistant"
```

4. Redirect template and msgpack safety gate (`docs/generate_redirects.py:49-63` per 04-docs.md:46-63; `libs/checkpoint/langgraph/checkpoint/serde/_msgpack.py:1260` per 02-libs.md:45-48):

```html
<link rel="canonical" href="{url}">
<meta name="robots" content="noindex">
<script>var anchor=window.location.hash.substr(1);location.href="{url}"+(anchor?"#"+anchor:"")</script>
<meta http-equiv="refresh" content="0; url={url}">
```

```python
STRICT_MSGPACK_ENABLED = os.getenv("LANGGRAPH_STRICT_MSGPACK", "false").lower() in ("1", "true", "yes")
```
