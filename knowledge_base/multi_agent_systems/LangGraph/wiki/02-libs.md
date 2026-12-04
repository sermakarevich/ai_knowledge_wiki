[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Libs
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
---
## libs/checkpoint — saver interface, cache, serde, store
Base interface (visible prefix, `libs/checkpoint/langgraph/checkpoint/base/__init__.py:473`):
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
Config convention, verbatim (`libs/checkpoint/README.md:114`):
```python
{"configurable": {"thread_id": "1"}}
{"configurable": {"thread_id": "1", "checkpoint_id": "0c62ca34-ac19-445d-bbb0-5b4984975b2a"}}
```
Checkpoint IDs are time-ordered `uuid6` values (DB-locality-ordered v1-compatible UUIDs, `libs/checkpoint/langgraph/checkpoint/base/id.py:830`):
```python
def uuid6(node: int | None = None, clock_seq: int | None = None) -> UUID: ...
```
Cache (`libs/checkpoint/langgraph/cache/base/__init__.py:193`): `BaseCache` with `get`/`aget`/`set`/`aset`/`clear`/`aclear` over `FullKey = tuple[Namespace, str]`, `set` pairs carry `(value, ttl-minute-int-or-None)`; `InMemoryCache` enforces TTL via stored expiry timestamps (`libs/checkpoint/langgraph/cache/memory/__init__.py:246`); `RedisCache(redis, *, serde=None, prefix="langgraph:cache:")` stores `"encoding:data"` via `mget`/pipelined `setex` and silently returns `{}`/skips on Redis or deserialization errors (`libs/checkpoint/langgraph/cache/redis/__init__.py:324`). Serde safety (`libs/checkpoint/langgraph/checkpoint/serde/_msgpack.py:1260`):
```python
STRICT_MSGPACK_ENABLED = os.getenv("LANGGRAPH_STRICT_MSGPACK", "false").lower() in ("1", "true", "yes")
```
plus `SAFE_MSGPACK_TYPES` (datetime/uuid/decimal/collections/ipaddress/pathlib/zoneinfo/`re.compile`/langchain-core messages/`langgraph.types` etc.) and `SAFE_MSGPACK_METHODS = {(“datetime”, “datetime”, “fromisoformat”)}`. Store (`libs/checkpoint/langgraph/store/base/__init__.py:1960`): `BaseStore` sync/async ops, `Item(value, key, namespace)`, `GetOp`/`PutOp`/`SearchOp`/`ListOp` batch ops (`libs/checkpoint/langgraph/store/base/batch.py`), embedding helpers `ensure_embeddings`, `get_text_at_path`, `tokenize_path` (`libs/checkpoint/langgraph/store/base/embed.py:2796`).

| Checkpointer | Class / entry | Notes |
|---|---|---|
| In-memory | `InMemorySaver(*, serde=None, factory=defaultdict)` (`libs/checkpoint/langgraph/checkpoint/memory/__init__.py:944`) | Testing/debugging only; storage keyed `thread_id → checkpoint_ns → checkpoint_id`; prod = `langgraph-checkpoint-postgres` |
| SQLite | `SqliteSaver.from_conn_string(":memory:")` (`libs/checkpoint-sqlite/README.md:13560`) | Sync + async (`aiosqlite`); local dev/test |
| Postgres | `PostgresSaver(conn)` / `AsyncPostgresSaver` (`libs/checkpoint-postgres/README.md:9289`) | Requires `.setup()` first; manual conns need `autocommit=True, row_factory=dict_row` |

## libs/checkpoint-conformance — saver spec suite
Conformance specs under `libs/checkpoint-conformance/langgraph/checkpoint/conformance/spec/` (`05-libs.md:6100`): `test_put.py:8093`, `test_get_tuple.py:7194`, `test_list.py:7482`, `test_put_writes.py:8426`, `test_delete_thread.py:6718`, `test_delete_for_runs.py:6495`, `test_copy_thread.py:6240`, `test_prune.py:7871`, `test_delta_channel_history.py:6872`, with `capabilities.py:5691`, `initializer.py:5792`, `report.py:5897`, `validate.py:8950` and fixture helper `_delta_fixtures.py:6136`.

## libs/langgraph — Pregel runtime, channels, graphs, streaming
`StateGraph`/`MessageGraph`/`add_messages`/`MessagesState` with `START`/`END` are re-exported from `libs/langgraph/langgraph/graph/__init__.py:35421`; branching lives in `graph/_branch.py:35438`, message reducers in `graph/message.py:35776`, full state-graph compiler in `graph/state.py:36127`. Channels all extend `BaseChannel` (`libs/langgraph/langgraph/channels/base.py:33503`) with `ValueType`/`UpdateType`/`checkpoint()`/`from_checkpoint()`/`update()`/`get()`; concrete types: `AnyValue` (`channels/any_value.py:33426`), `BinOp`, `LastValue` (`channels/last_value.py:34080`), `Topic` (`channels/topic.py:34507`), `EphemeralValue(typ, guard=True)` cleared after one step (`channels/ephemeral_value.py:33996`), `NamedBarrierValue`, `UntrackedValue`, and beta `DeltaChannel` with `snapshot_frequency` plus `DELTA_MAX_SUPERSTEPS_SINCE_SNAPSHOT` (default 5000, env `LANGGRAPH_DELTA_MAX_SUPERSTEPS_SINCE_SNAPSHOT`) recorded in `CheckpointMetadata.counters_since_delta_snapshot` (`libs/checkpoint/langgraph/checkpoint/base/__init__.py:539`). Pregel execution: `_algo.py:36780` (scheduling), `_loop.py:38512` (2105-line run loop), `main.py:41747` (4458-line public `Pregel` with `invoke/stream/batch` + sync/async), `_runner.py:40178`, `_retry.py:39846`, `_write.py:41258` (`ChannelWrite`, `ChannelWriteEntry`, `PASSTHROUGH`), `_checkpoint.py:37462`, `remote.py:42818` (remote-graph client). Streaming in `langgraph/stream/` (`_types.py`, `run_stream.py:43849`, `_mux.py:43263`, `transformers.py:44507`); `Runtime` (`runtime.py:43176`), `constants.py:34786`, `errors.py:34855` (`EmptyChannelError`, `InvalidUpdateError`), `types.py:44826` (`Send`, `Command`, `Interrupt`, `StateSnapshot`, `PregelTask`).

## libs/prebuilt — ReAct agent and ToolNode
Public surface (`libs/prebuilt/langgraph/prebuilt/__init__.py:63304`): `create_react_agent`, `ToolNode`, `ToolCallTransformer`, `tools_condition`, `ValidationNode`, `InjectedState`, `InjectedStore`, `ToolRuntime`. `ToolNode` executes tool calls in parallel with state/store injection and command-based updates (`libs/prebuilt/langgraph/prebuilt/tool_node.py:64093`); `chat_agent_executor.py:63624` (1016 lines) implements `create_react_agent(model, tools)`; single-call streaming handle `ToolCallStream(tool_call_id, tool_name, input)` carries `output_deltas`/`output`/`error`/`completed` (`libs/prebuilt/langgraph/prebuilt/_tool_call_stream.py:63332`).

## libs/cli — langgraph.json deployment tooling
Commands (`libs/cli/README.md:18032`): `langgraph new [PATH] --template TEMPLATE` · `langgraph dev [--host 127.0.0.1] [--port 2024] [--no-reload] [--debug-port N] [--no-browser] [-c langgraph.json]` · `langgraph up` (Docker). Implementation in `libs/cli/langgraph_cli/` (`05-libs.md:20546`): `cli.py:20943` (1044 lines), `config.py:21314` (1865 lines, truncated at `05-libs.md:21677`), `deploy.py:21837` (2806 lines), `docker.py:22228`, `schemas.py:23306`, `uv_lock.py:23909` (1066 lines); config schema pinned in `libs/cli/schemas/schema.json:24608` + `schema.v0.json:24935`. Needs `langgraph-cli[inmem]` extra for hot-reload dev mode.

## libs/sdk-py — deployment-server client (+ sdk-js stub)
`get_client(url="http://localhost:8123")` returns sync/async clients over `AssistantsClient` / `ThreadsClient` / `RunsClient` / `CronClient` / `StoreClient` (`libs/sdk-py/langgraph_sdk/_async/__init__.py:71205`); `schema.py:78340` (978 lines) holds wire types (`Assistant`, `Thread`, `Run`, `Cron`, `GraphSchema`); streaming stack in `stream/` (`controller.py:78933`, `decoders.py`, `transport/http.py`, `transport/ws.py`); `auth/` (`Auth` with `auth: {path}` in `langgraph.json`, `05-libs.md:76321`), `cache.py:77116`, `encryption/`, `errors.py:78097`. `libs/sdk-js/README.md:68503` is a 12-line stub (JS SDK lives in a separate repo).

## Truncation note
The chunk cuts the bodies of most files >~100 lines (marked `... (truncated, N more characters)`), so method bodies, SQL, and long specs beyond the shown prefixes are not claimed here. Cut load-bearing files include: checkpoint `base/__init__.py`, `memory/__init__.py`, `serde/jsonplus.py`, `store/base/__init__.py`, `store/memory/__init__.py`, `store/base/embed.py` (partial); postgres `__init__.py`, `aio.py`, `base.py`, `shallow.py`, `store/postgres/base.py`; sqlite `checkpoint/sqlite/__init__.py`, `aio.py`, `store/sqlite/base.py`; `cli.py`, `config.py`, `deploy.py`, `schemas.py`, `uv_lock.py`, both `schema.json` files, `test_config.py`; langgraph `graph/state.py`, `pregel/_algo.py`, `pregel/_loop.py`, `pregel/main.py`, `pregel/remote.py`, `types.py`, `tests/test_large_cases_async.py`, `tests/test_time_travel*.py`; prebuilt `chat_agent_executor.py`, `tool_node.py`, `tests/test_react_agent.py`, `tests/test_tool_node.py`; sdk-py `_async/runs.py`, `_async/stream.py`, `_sync/stream.py`, `auth/*`, `schema.py`, `tests/streaming/test_thread_stream.py`.

**Covers:** `libs/checkpoint/`, `libs/checkpoint-conformance/`, `libs/checkpoint-postgres/`, `libs/checkpoint-sqlite/`, `libs/cli/`, `libs/langgraph/`, `libs/prebuilt/`, `libs/sdk-py/`, `libs/sdk-js/` (README stub only)
