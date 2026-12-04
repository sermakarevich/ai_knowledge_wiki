[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Guides
**In one sentence:** The `guides/` collection is the usage-walkthrough layer that shows how to define agents, actions, signals, directives, strategies, sensors, plugins, pods, runtime, persistence, and integrations as ordinary Elixir software.
## Key points
- Agents are immutable structs where `MyAgent.cmd(agent, action)` returns `{agent, directives}` with no separate apply step and directives never modify state (06-guides.md:357-371).
- Actions implement `run(params, context)` with `context.state` plus optional `context.agent`, return `{:ok, state_updates}`, `{:ok, state, directive|list}`, or `{:error, reason}`, and deep-merge state updates (06-guides.md:62-89, 06-guides.md:103-146).
- Directives are pure descriptions of runtime-owned effects executed by `AgentServer`, separated from `StateOp` internal transitions applied by the strategy layer during `cmd/2` (06-guides.md:2326-2345, 06-guides.md:8639-8668).
- Signal routing checks strategy routes first, then agent `signal_routes`, then plugin routes, with plugin static routes prefixed by plugin name (06-guides.md:8450-8513).
- `AgentServer` owns the fixed signal lifecycle `handle_signal -> prepare_signal -> route -> prepare_action -> cmd -> prepare_emit -> dispatch -> transform_result` with plugins as the extension model (06-guides.md:7244-7266).
- Durable lifecycle is chosen by `AgentServer`/`SpawnAgent`/`InstanceManager`/`Pod` while `partition` is only a namespace boundary for shared-instance tenancy (06-guides.md:7044-7056).
- Persistence separates append-only thread journals from checkpoints storing only a `{thread_id, thread_rev}` pointer, with hibernate/thaw plus `InstanceManager` idle lifecycle and pod topology snapshots under `:__pod__` (06-guides.md:9117-9171, 06-guides.md:9073-9115).
- Observability resolves per-instance settings as Debug override → instance config → global config → default, with `MyApp.Jido.debug(:on|:verbose|:off)` plus ring-buffer `recent/2` and `[:jido, :agent|:agent_server|:pod, ...]` telemetry events (06-guides.md:2165-2185, 06-guides.md:4899-4966).
---
## Core mental model
Core loop in one sentence from the guide (06-guides.md:1657):

> `Signal → Action → cmd/2 → {agent, directives} → runtime executes directives.`

```elixir
{agent, directives} = MyAgent.cmd(agent, action) # 06-guides.md:1673
```

Key principles (06-guides.md:1676-1682):

1. Agents are immutable structs — `cmd/2` never mutates; it returns a new agent
2. State changes are explicit — the returned agent has updated state
3. Directives are not executed by agents — the runtime (`AgentServer`) interprets them
4. Actions own immediate work — an action may perform I/O when it needs the result to update state
5. Runtime-owned effects are directives — emit, spawn, schedule, and stop decisions leave `cmd/2` as data

Agent vs AgentServer (06-guides.md:1707-1712):

| Concept | What It Is | Responsibility |
|---------|------------|----------------|
| **Agent** | Immutable struct + module | Defines schema, handles `cmd/2`, pure decision logic |
| **AgentServer** | GenServer process | Holds agent state, executes directives, routes signals |

Key terms (06-guides.md:1751-1760): Agent, Action (`jido_action`), Directive (Emit, Spawn, Schedule, etc.), Plugin, Strategy (Direct, FSM, custom), Signal (CloudEvents, `jido_signal`).

Effect rule used in all guides (06-guides.md:90-101, 06-guides.md:1764-1772):

- If the step needs a result back now to continue reasoning or update state, keep the work in the action.
- If the workflow has already decided on an outbound effect and wants the runtime or integration layer to own delivery, return a directive.

## Getting started
Zero-to-working flow (06-guides.md:3649-3656): start supervision tree, define agent with schema, use `cmd/2`, run in `AgentServer`.

```elixir
defmodule MyApp.Jido do
  use Jido, otp_app: :my_app # 06-guides.md:3664-3666
end
```

```elixir
children = [MyApp.Jido] # 06-guides.md:3677-3682
Supervisor.start_link(children, strategy: :one_for_one)
```

```elixir
defmodule CounterAgent do
  use Jido.Agent,
    name: "counter",
    description: "A simple counter agent",
    schema: [
      count: [type: :integer, default: 0],
      status: [type: :atom, default: :idle]
    ] # 06-guides.md:3700-3709
end
```

```elixir
{agent, directives} = MyAgent.cmd(agent, action) # 06-guides.md:3717
```

`AgentServer.call/3` is synchronous and returns updated agent; `cast/2` is async (06-guides.md:7231-7240, 06-guides.md:3829-3838).

## Agents
Agent definition surface (06-guides.md:336-354):

```elixir
defmodule MyAgent do
  use Jido.Agent,
    name: "my_agent",                        # Required - alphanumeric + underscores
    description: "My custom agent",          # Optional
    category: "example",                     # Optional
    tags: ["demo"],                          # Default: []
    vsn: "1.0.0",                            # Optional
    schema: [
      status: [type: :atom, default: :idle],
      counter: [type: :integer, default: 0]
    ],
    strategy: Jido.Agent.Strategy.Direct,    # Default
    plugins: [MyPlugin],                     # Default: []
    default_plugins: true,                   # Load built-in plugins (Default: true)
    schedules: [
      {"*/5 * * * *", "heartbeat.tick", job_id: :heartbeat}
    ]
end
```

`cmd/2` / `cmd/3` formats (06-guides.md:377-412):

```elixir
{agent, directives} = MyAgent.cmd(agent, MyAction)
{agent, directives} = MyAgent.cmd(agent, {MyAction, %{value: 42}})
{agent, directives} = MyAgent.cmd(agent, {MyAction, %{value: 42}, %{user_id: 123}})
{agent, directives} = MyAgent.cmd(agent, {MyAction, %{value: 42}, %{}, [timeout: 5000]})
{agent, directives} = MyAgent.cmd(agent, %Instruction{action: MyAction, params: %{}})
{agent, directives} = MyAgent.cmd(agent, [Action1, {Action2, %{x: 1}}])
{agent, directives} = MyAgent.cmd(agent, MyAction, timeout: 5000)
{agent, directives} = MyAgent.cmd(agent, MyAction, timeout: 1000, max_retries: 0)
```

Supported `cmd/3` options (06-guides.md:414-418): `:timeout` (ms per action), `:max_retries`, `:backoff` (initial ms, doubles per retry).

State helpers (06-guides.md:421-438):

```elixir
{:ok, agent} = MyAgent.set(agent, %{status: :running})
{:ok, agent} = MyAgent.set(agent, counter: 5)
{:ok, agent} = MyAgent.validate(agent)
{:ok, agent} = MyAgent.validate(agent, strict: true)
```

Optional `max_state_size` budget measured with `:erlang.external_size/1`; `set/2`, `validate/2`, `restore/2` return `{:error, %Jido.Error.ValidationError{kind: :state_size}}` and failed `cmd` returns original agent plus one error directive with `context: :state_size` (06-guides.md:440-466).

Lifecycle hooks (06-guides.md:484-520):

```elixir
def on_before_cmd(agent, action) do
  {:ok, agent} = set(agent, %{last_action: inspect(action)})
  {:ok, agent, action}
end
def on_after_cmd(agent, action, directives) do
  {:ok, agent} = validate(agent)
  {:ok, agent, directives}
end
```

Schemas support NimbleOptions keyword lists and Zoi `Zoi.object(%{...})`; creation via `MyAgent.new()`, `MyAgent.new(id: "custom-id")`, `MyAgent.new(state: %{counter: 10})` (06-guides.md:522-563).

## Actions
Full action shape (06-guides.md:25-60):

```elixir
defmodule MyApp.Actions.CreateOrder do
  use Jido.Action,
    name: "create_order",
    description: "Creates an order and emits a domain event",
    schema: [
      order_id: [type: :string, required: true],
      items: [type: {:list, :map}, default: []],
      total: [type: :integer, required: true]
    ]
  def run(params, context) do
    orders = Map.get(context.state, :orders, [])
    order = %{id: params.order_id, items: params.items, total: params.total, status: :pending, created_at: DateTime.utc_now()}
    signal = Signal.new!("order.created", %{order_id: order.id, total: order.total}, source: "/order-agent")
    {:ok, %{orders: [order | orders], last_order_id: order.id}, %Directive.Emit{signal: signal}}
  end
end
```

`context` keys (06-guides.md:83-88):

| Key | Value |
|-----|-------|
| `:state` | Current agent state as a map |
| `:agent` | The agent struct (when running via `emit_to_parent`) |

Return shapes (06-guides.md:103-146): `{:ok, state_updates}`, `{:ok, state, directive|list}`, `{:error, reason}`.

Directive helpers (06-guides.md:196-208):

```elixir
Directive.emit(signal)
Directive.emit_to_pid(signal, pid)
Directive.emit_to_parent(agent, signal)
Directive.spawn_agent(Module, :tag)
Directive.stop_child(:tag, :normal)
Directive.schedule(delay_ms, message)
Directive.stop(:normal)
```

State scope: agent root state from schema, deep-merged updates, plugin state under namespaced key e.g. `%{chat: %{history: ...}}`, plus `StateOp` structs `SetState`, `ReplaceState`, `DeleteKeys`, `SetPath`, `DeletePath` (06-guides.md:210-268).

Schema options (06-guides.md:287-291): `type:`, `required: true`, `default: value`, `doc: "description"`.

## Signals and routing
Create signals (06-guides.md:8385-8416):

```elixir
signal = Jido.Signal.new!("order.placed", %{order_id: 123}, source: "/orders")
signal = Jido.Signal.new!("increment", %{amount: 10}, source: "/user")
```

Required fields `type`, `source`; optional `subject`, `data` (06-guides.md:8391-8403).

Send via `AgentServer.call(pid, signal)` / `call(pid, signal, 10_000)` or `cast(pid, signal)` (06-guides.md:8422-8448).

Router priority (06-guides.md:8452-8456): strategy routes (priority 50+), agent routes (priority 0), plugin routes (priority -10).

```elixir
signal_routes: [
  {"increment", MyApp.Actions.Increment},
  {"decrement", MyApp.Actions.Decrement}
] # 06-guides.md:8466-8472
```

Plugin patterns `"chat.*"` and `"chat.**"`; static `"send"` in plugin `"chat"` expands to `"chat.send"` (06-guides.md:8515-8520).

Emit helpers (06-guides.md:8548-8562): `Directive.emit(signal)`, `Directive.emit(signal, {:pubsub, topic: "events"})`, `Directive.emit_to_pid(signal, pid)`, `Directive.emit_to_parent(agent, signal)`.

## Directives
Core table (06-guides.md:2355-2372): `Emit`, `Error`, `Spawn` (fire-and-forget), `SpawnAgent` (tracked, `restart: :transient` default), `AdoptChild`, `StopChild`, `StartSensor`/`StopSensor`, `Schedule`, `RunInstruction`, `Stop`, `Cron`, `CronCancel`.

Constructor excerpt (06-guides.md:2375-2414):

```elixir
Directive.emit(signal)
Directive.emit(signal, {:pubsub, topic: "events"})
Directive.emit_to_pid(signal, pid)
Directive.emit_to_parent(agent, signal)
Directive.spawn(child_spec)
Directive.spawn_agent(MyWorkerAgent, :worker_1)
Directive.spawn_agent(MyWorkerAgent, :processor, opts: %{initial_state: %{batch_size: 100}})
Directive.spawn_agent(MyWorkerAgent, :durable, restart: :permanent)
Directive.adopt_child("worker-123", :recovered_worker)
Directive.schedule(5000, :timeout)
Directive.cron("*/5 * * * *", :tick, job_id: :heartbeat)
Directive.cron_cancel(:heartbeat)
Directive.run_instruction(instruction, result_action: :fsm_instruction_result)
Directive.error(Jido.Error.validation_error("Invalid input"))
```

`Cron`/`CronCancel` are failure-isolated; invalid cron/timezone rejected without crashing; `CronCancel` safe when runtime pid missing (06-guides.md:2416-2426). `RunInstruction` lets strategies request runtime execution with result routed back through `cmd/2` via `result_action` (06-guides.md:2428-2434).

`Spawn` vs `SpawnAgent` (06-guides.md:2435-2461): generic fire-and-forget vs tracked Jido child with monitoring, `emit_to_parent/3`, `restart: :transient` semantics; `SpawnAgent` rejects lifecycle options `:storage`, `:idle_timeout`, `:lifecycle_mod`, `:pool`, `:pool_key`, `:restored_from_storage`.

Sensor lifecycle defaults `link?: false` with owner monitoring; owner exit stops sensor; unexpected sensor exit emits `jido.agent.sensor.exit`; `link?: true` only for fail-fast inputs (06-guides.md:2469-2484).

`emit_to_parent/3` is strict: works only while `agent.state.__parent__` present, returns `nil` standalone or after orphaning; use `__orphaned_from__` or `jido.agent.orphaned` instead (06-guides.md:2486-2498).

## State operations
Separation (06-guides.md:8650-8668): `StateOp` applied by strategy during `cmd/2`, never reaches runtime; `Directive` passes through to runtime.

| StateOp | Purpose | Use When |
|---------|---------|----------|
| `SetState` | Deep merge attributes into state | Adding/updating fields while preserving others |
| `ReplaceState` | Replace state wholesale | Full reset, blob replacement |
| `DeleteKeys` | Remove top-level keys | Clearing ephemeral/temporary data |
| `SetPath` | Set value at nested path | Targeted nested updates |
| `DeletePath` | Delete value at nested path | Removing specific nested keys | (06-guides.md:8670-8679)

Helpers (06-guides.md:8706-8735, 06-guides.md:8763-8816): `StateOp.set_state(map)`, `StateOp.replace_state(map)`, `StateOp.delete_keys(list)`, `StateOp.set_path(path, value)`, `StateOp.delete_path(path)`. Gotchas: lists replaced not concatenated, `SetPath` overwrites non-map intermediates, `DeletePath` via `pop_in/2` is no-op on missing intermediates, ops applied in order, validation happens after ops (06-guides.md:8902-8962).

## Strategies
Built-ins (06-guides.md:9399-9430): `Jido.Agent.Strategy.Direct` sequential default; `{Jido.Agent.Strategy.FSM, initial_state:, transitions:}` with `RunInstruction` purity.

Snapshot (06-guides.md:9432-9443):

```elixir
snap = MyAgent.strategy_snapshot(agent)
snap.status   # :idle, :running, :waiting, :success, :failure
snap.done?    # true if terminal state
snap.result   # main output if any
snap.details  # additional metadata
```

Custom skeleton requires `cmd(agent, instructions, ctx) -> {agent, directives}`; optional `init/2`, `tick/2`, `snapshot/2`, `action_spec/1`, `signal_routes/1`; state in `agent.state.__strategy__` via `Jido.Agent.Strategy.State` helpers `get/put/update/status/terminal?/active?/set_status/clear` (06-guides.md:1891-2020, 06-guides.md:9445-9469).

FSM contract: strategy always enters `"processing"` while instructions run; custom maps must include `"processing"`; if `:auto_transition` then `"processing"` must return to initial state; domain workflow stays in `agent.state.order_status` (06-guides.md:3305-3315). Default transitions `idle->processing`, `processing->idle|completed|failed`, `completed->idle`, `failed->idle`; options `:initial_state` default `"idle"`, `:transitions`, `:auto_transition` default `true` (06-guides.md:3349-3368).

When not to write custom strategy vs when to (06-guides.md:2059-2076): use `Direct`, FSM, different Action, hooks, or plugin routes instead; write custom only for non-sequential execution, complex control flow, multi-step ticks.

## Runtime and hierarchies
Start (06-guides.md:7208-7225):

```elixir
{:ok, pid} = MyApp.Jido.start_agent(MyAgent)
{:ok, pid} = MyApp.Jido.start_agent(MyAgent, id: "custom-id", initial_state: %{counter: 10})
{:ok, pid} = Jido.AgentServer.start_link(agent: MyAgent)
```

Logical hierarchy not OTP supervision; tracked via `ParentRef`, child-start signals, monitors (06-guides.md:7268-7278). `SpawnAgent` supports `:id`, `:initial_state`, `:on_parent_death` but not storage hibernate/thaw; durable single uses `InstanceManager`, durable team uses `Pod` with `reconcile/2` + `ensure_node/3` (06-guides.md:7280-7311).

`on_parent_death` (06-guides.md:7331-7352): `:stop`, `:continue`, `:emit_orphan`; orphaning clears `state.parent` + `__parent__`, preserves `orphaned_from` + `__orphaned_from__`; reattach via `Directive.adopt_child/3` mirrored in `RuntimeStore`.

Completion via state `status: :completed|:failed` + `last_answer`, not process death (06-guides.md:7363-7383). Debug at instance (`MyApp.Jido.debug(:on|:verbose|:off)`, `debug()`, `debug_status()`, `recent(pid, limit)`) or per-agent (`start_agent(..., debug: true)`, `set_debug(pid, true)`); buffer 500 events newest-first with `:at`, `:type`, `:data` (06-guides.md:7430-7509).

## Choosing runtime pattern
Decision table (06-guides.md:7059-7066):

| Need | Use | Why |
| --- | --- | --- |
| A single live process right now | `start_agent/2` or `AgentServer.start_link/1` | Smallest runtime surface |
| A child tracked by current parent | `Directive.SpawnAgent` | Logical hierarchy, child exit signals, parent-child routing |
| A single named agent that may hibernate/thaw | `InstanceManager` | Durable keyed lifecycle for one agent |
| A named group with durable topology | `Pod` | Durable team with reconcile semantics |
| Many tenants in one instance | `partition` | Isolates registry, persistence, lineage, telemetry |

Defaults ladder (06-guides.md:7170-7181): live agent → tracked child → durable agent → durable team → add `partition`.

## Await and coordination
Replace `Process.sleep` with event-driven wait on terminal `:completed`/`:failed` (06-guides.md:876-899).

```elixir
Jido.await(pid, 10_000)
Jido.await(pid, 10_000, status_path: [:__strategy__, :status], result_path: [:__strategy__, :result])
Jido.await_child(coordinator, :worker_1, 30_000)
Jido.await_all([pid1, pid2, pid3], 30_000)
Jido.await_any([fast, slow], 10_000) # 06-guides.md:903-1025
```

Options `:status_path` default `[:status]`, `:result_path` default `[:last_answer]`, `:error_path` default `[:error]` (06-guides.md:923-938). `await_child` polls for child at 50ms then event-waits; `await_all` returns `%{pid => %{status:, result:}}`; agent `:failed` still counts as coordinator success (06-guides.md:949-1002).

Cancellation advisory via `jido.agent.cancel` (06-guides.md:1027-1057):

```elixir
:ok = Jido.cancel(pid)
:ok = Jido.cancel(pid, reason: :user_requested)
```

Timeouts (06-guides.md:1059-1068): `await/2` 10s, `await_child/4` 30s, `await_all/2` 10s, `await_any/2` 10s. Utilities `alive?/1`, `get_children/1`, `get_child/2` (06-guides.md:1244-1258).

## Orchestration, orphans, adoption
Parent flow: spawn via `SpawnAgent` → `jido.agent.child.started` → `emit_to_pid/2` work → `emit_to_parent/3` reply → aggregate (06-guides.md:5185-5194). `SpawnAgent` children tracked helpers, not storage-managed; for hibernate/restore use `InstanceManager`; for durable topology use `Pod` (06-guides.md:5214-5222).

Orphan states table (06-guides.md:5627-5637) tracks `state.parent`/`__parent__` vs `orphaned_from`/`__orphaned_from__` across standalone/attached/orphaned. Policies (06-guides.md:5639-5648): `:stop` default, `:continue` silent survive, `:emit_orphan` survive plus `jido.agent.orphaned` with `parent_id`, `parent_pid`, `tag`, `meta`, `reason` delivered after detachment (06-guides.md:5649-5668).

```elixir
Directive.spawn_agent(MyWorker, :worker, opts: %{id: "worker-123", on_parent_death: :emit_orphan}, meta: %{role: "crawler"})
Directive.adopt_child("worker-123", :recovered_worker, meta: %{restored: true}) # 06-guides.md:5669-5738
```

Adoption requires alive unattached child, rejects tag collisions, installs fresh `ParentRef`, clears orphan markers, restores `emit_to_parent/3`, visible via `get_children/1` (06-guides.md:5740-5760).

## Pods
Pod is an agent with canonical `%Jido.Pod.Topology{}` snapshot plus reserved singleton `:__pod__` plugin; no separate runtime manager; members via `InstanceManager` registries (06-guides.md:6642-6659).

```elixir
defmodule MyApp.OrderReviewPod do
  use Jido.Pod,
    name: "order_review",
    topology: %{
      planner: %{agent: MyApp.PlannerAgent, manager: :planner_members, activation: :eager},
      reviewer: %{agent: MyApp.ReviewerAgent, manager: :reviewer_members, activation: :lazy}
    } # 06-guides.md:6662-6674
end
```

Happy path: `Pod.get/3` → reconcile eager → `ensure_node/3` lazy → `mutate/3` only to grow/shrink (06-guides.md:6690-6702). Topology pure API `from_nodes/put_node/put_link`, links `:depends_on` and `:owns`, mixed atom/string names (06-guides.md:6797-6841). Core API: `get/3`, `ensure_node/3`, `reconcile/2`, `fetch_topology/1`, `mutate/3` with `Mutation.add_node/remove_node` and `Report{added, removed, started, stopped, failures}` persistence-first (06-guides.md:6882-6980).

Partitioned pods: same key in different partitions are different runtimes; children/nested pods inherit partition; registry, persistence, lineage, telemetry stay per-partition (06-guides.md:6892-6927).

## Multi-tenancy and partitions
Shared-instance model: `partition` for tenant/workspace + root `Pod` for durable shape; same pod key in multiple partitions without collision (06-guides.md:4388-4410).

```elixir
{:ok, workspace_pid} = Jido.Pod.get(:workspace_pods, "workspace-123", partition: :tenant_alpha) # 06-guides.md:4453-4456
```

Runtime invariants (06-guides.md:4502-4522): single-partition tree, children/nested inherit, per-partition parent bindings, registry, persistence, `jido_partition` telemetry; isolated ops `whereis/3`, `InstanceManager.get/3|lookup/3`, `Pod.get/3|reconcile/2|ensure_node/3`, hibernate/thaw.

## Configuration and deployment
Instance module plus supervision tree plus `config :my_app, MyApp.Jido, max_tasks: 1000, agent_pools: []` (06-guides.md:1287-1328).

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `:max_tasks` | integer | 1000 | Maximum concurrent tasks for `Task.Supervisor` |
| `:agent_pools` | list | `[]` | Pre-configured agent pool definitions | (06-guides.md:1330-1335)

Supervision tree `MyApp.Jido -> TaskSupervisor + Registry + AgentSupervisor(DynamicSupervisor)` with `max_restarts: 1000`, `max_seconds: 5`, shutdown 10s (06-guides.md:1383-1504). Instance API `registry_name()`, `agent_supervisor_name()`, `task_supervisor_name()`, `start_agent/2`, `stop_agent/1`, `whereis/1`, `list_agents()`, `agent_count()`, `config()` (06-guides.md:1397-1424).

Observability tuning per-instance `telemetry: [log_level:, log_args: :keys_only|:full|:none, slow_signal_threshold_ms:, slow_directive_threshold_ms:, debug_max_events:]` + `observability: [log_level:, debug_events:, redact_sensitive:, tracer:]`, inheriting from global `config :jido` when absent (06-guides.md:1337-1371).

Pool config `{:fast_search, SearchAgent, size: 8, max_overflow: 4}` with `:size` default 5, `:max_overflow` 0, `:strategy` `:lifo|:fifo`, `:worker_opts` (06-guides.md:1430-1448). Pooled agents long-lived; design for per-request isolation via signals not state (06-guides.md:1468-1470).

## Scheduling
Three mechanisms: declarative `schedules:` in agent, one-time `Schedule`, dynamic `Cron`; timer-based tied to process lifecycle; `crontab` parses, timezone DB resolves (06-guides.md:7523-7529).

```elixir
schedules: [
  {"*/5 * * * *", "heartbeat.tick", job_id: :heartbeat},
  {"@daily", "cleanup.run", job_id: :cleanup, timezone: "America/New_York"}
] # 06-guides.md:7543-7546
```

Job IDs namespaced `{:agent_schedule, agent_name, job_id}` (06-guides.md:7571). `Directive.schedule(delay_ms, message)` via `Process.send_after/3` — lost on crash (06-guides.md:7581-7621). `Directive.cron(expr, signal, job_id:, timezone:)` upserts by validating replacement first; `cron_cancel(job_id)` no-op if absent; default `Etc/UTC`, missing/invalid timezone returns `{:error, {:invalid_timezone, reason}}` without crash (06-guides.md:7623-7723).

Durability: `Schedule` always in-memory; `Cron` process-local plus optional write-through via `Jido.Persist` when `InstanceManager` + storage enabled, stored as manifest under `state[:__cron_specs__]`; declarative and plugin schedules runtime-only; no catch-up on missed runs; terminate cancels jobs (06-guides.md:7725-7773). At-most-once only; use dedupe keys, last-run timestamps, or external Oban/Quantum for exactly-once (06-guides.md:7775-7836).

## Sensors
Flow `External World → Sensor → Signal → Agent`; sensor pure module + `Runtime` GenServer like `AgentServer` wraps agents (06-guides.md:7906-7928).

Required `init(config, context) -> {:ok, state}|{:ok, state, directives}|{:error, reason}` and `handle_event(event, state)`; optional `terminate(reason, state)` (06-guides.md:7957-8010).

| Directive | Description |
|-----------|-------------|
| `{:schedule, ms}` | Schedule a `:tick` event after `ms` milliseconds |
| `{:schedule, ms, payload}` | Schedule a custom event after `ms` milliseconds |
| `{:emit, signal}` | Deliver signal to the agent immediately | (06-guides.md:8011-8020)

Owned sensors prefer `Directive.start_sensor(tag, Module, config:, link?:)` tracked under `{:sensor, tag}`; standalone via `Runtime.start_link(sensor:, config:, context: %{agent_ref:})` with `:id`, `:owner_pid` options; delivery via pid direct, otherwise `Dispatch`, else logged (06-guides.md:8025-8079). Built-in `Jido.Sensors.Heartbeat` emits `jido.sensor.heartbeat` with `message` + `timestamp` (06-guides.md:8081-8097). No built-in backpressure; implement rate-limit, dedupe, batching in sensor logic (06-guides.md:8299-8351).

## Plugins
Required `name`, `state_key`, `actions`; optional `description`, `schema`, `config_schema`, `signal_patterns`, `signal_routes`, `category`, `vsn`, `tags` (06-guides.md:6302-6320).

```elixir
defmodule MyApp.ChatPlugin do
  use Jido.Plugin,
    name: "chat",
    state_key: :chat,
    actions: [MyApp.Actions.SendMessage, MyApp.Actions.ListHistory],
    schema: Zoi.object(%{messages: Zoi.list(Zoi.any()) |> Zoi.default([]), model: Zoi.string() |> Zoi.default("gpt-4")}),
    signal_routes: [{"send", MyApp.Actions.SendMessage}, {"history", MyApp.Actions.ListHistory}]
end # 06-guides.md:6285-6300
```

State nested under `state_key`; `plugin_state(agent, :chat)`; mounted in order during `new/1` (06-guides.md:6338-6353). Lifecycle order `handle_signal -> prepare_signal -> route -> prepare_action -> cmd -> prepare_emit -> dispatch -> transform_result(call only)`; first three gated by `signal_patterns`; `prepare_emit` runs for all (06-guides.md:6359-6388). Callbacks `mount/2`, static `signal_routes` (relative, `"send"` → `"chat.send"`), `handle_signal/2`, `prepare_signal/2` (narrow identity/decrypt, reserved keys `:state`, `:signal`, `:agent`, `:agent_server_pid`, `:input_signal`, `:directive`, `:dispatch` rejected), `prepare_action/3` (authorize, cannot rewrite), `prepare_emit/2`, `transform_result/3` (caller-view only), `child_spec/1` (06-guides.md:6389-6531).

Defaults singletons `:__identity__` (profile/lifecycle, `Jido.Agent.Identity`), `:__thread__` (conversation), `:__memory__` (cognitive container); `Jido.Pod` injects `:__pod__` (06-guides.md:6550-6567).

## Discovery and introspection
Scans loaded apps for `__action_metadata__/0`, `__sensor_metadata__/0`, etc.; cached in `:persistent_term`; indexed via `use Jido.Action|Sensor|Agent|Plugin` (06-guides.md:2577-2582).

```elixir
Jido.Discovery.list_actions(category: :utility)
Jido.Discovery.get_sensor_by_slug("x7y8z9ab")
Jido.Discovery.init_async() # 06-guides.md:2562-2597
```

List fns `list_actions|sensors|agents|plugins|demos` with filters `:name` (partial), `:description` (partial), `:category` (exact), `:tag` (exact), `:limit`, `:offset` AND logic (06-guides.md:2606-2654). Metadata `%{module:, name:, description:, slug: 8-char module hash stable, category:, tags:}` (06-guides.md:2656-2679). Lookup `get_action|sensor|agent|plugin|demo_by_slug/1`, `refresh/0`, `last_updated/0`, `catalog/0`; reads O(1) concurrent, writes expensive (06-guides.md:2680-2856).

## Errors
Six `Jido.Error` types (06-guides.md:2876-2889): `ValidationError`, `ExecutionError`, `RoutingError`, `TimeoutError`, `CompensationError`, `InternalError` via Splode.

```elixir
Error.validation_error("Invalid email", field: :email)
Error.execution_error("Action failed", phase: :execution)
Error.routing_error("No handler found", target: "user.created")
Error.timeout_error("Operation timed out", timeout: 5000) # 06-guides.md:2893-2919
```

`Directive.Error` contexts `:normalize`, `:instruction`, `:fsm_transition`, `:routing`, `:plugin_handle_signal`, `:plugin_prepare_signal`, `:plugin_prepare_action`, `:plugin_prepare_emit` (06-guides.md:2946-2970). Flow Action → strategy wraps in `Error` directive → `AgentServer` → `ErrorPolicy` (06-guides.md:3018-3038). Policies `:log_only`, `:stop_on_error`, `{:max_errors, n}`, `{:emit_signal, dispatch_cfg}`, `fun/2 -> {:ok, state}|{:stop, reason, state}` (06-guides.md:3039-3107). Utilities `to_map/1` (transport-safe, redacts, bounds, retryability) and `extract_message/1` (06-guides.md:3109-3136). Cross-package mapping `InvalidInputError→validation_error`, `ExecutionFailureError→execution_error`, `TimeoutError→timeout`, `RoutingError|DispatchError→routing_error` (06-guides.md:3254-3265).

## Debugging and observability
Quick table (06-guides.md:2094-2102): see what happened → `debug(:on)` + `recent/2`; full detail → `debug(:verbose)`; metrics → telemetry; correlate → trace context + `jido_trace_id`.

Logger must allow `:debug` with metadata `:agent_id, :agent_module, :jido_instance, :jido_trace_id, :jido_span_id`; default telemetry `:info` so compact `[signal]`/`[directive]` debug logs opt-in (06-guides.md:2103-2119).

| Level | Telemetry `log_level` | `log_args` | `debug_events` | Ring buffer |
|-------|----------------------|------------|----------------|-------------|
| `:off` | config value | config value | config value | per-agent opt-in |
| `:on` | `:debug` | `:keys_only` | `:minimal` | all agents in instance |
| `:verbose` | `:trace` | `:full` | `:all` | all agents in instance | (06-guides.md:2133-2139)

Boot config `config :my_app, MyApp.Jido, debug: true|:verbose`; per-agent `start_agent(..., debug: true)`; ring `recent(pid)` / `recent(pid, 100)` newest-first with `:at`, `:type`, `:data`, default 500 via `debug_max_events` (06-guides.md:2156-2209). Events `cmd start|stop|exception`, `signal start|stop`, `directive start|stop` plus strategy and pod reconcile/node events; correlation keys `jido_trace_id`, `jido_span_id`, `jido_parent_span_id`, `jido_causation_id` (06-guides.md:2211-2262, 06-guides.md:4683-4706, 06-guides.md:4903-4975). `Jido.Debug` uses `:persistent_term` — reset in tests via `on_exit(fn -> Jido.Debug.reset(jido) end)` (06-guides.md:2299-2307).

## Persistence and storage
High-level (06-guides.md:9040-9055):

```elixir
defmodule MyApp.Jido do
  use Jido, otp_app: :my_app, storage: {Jido.Storage.File, path: "priv/jido/storage"}
end
:ok = MyApp.Jido.hibernate(agent)
{:ok, agent} = MyApp.Jido.thaw(MyAgent, "user-123")
{:ok, pid} = Jido.Agent.InstanceManager.get(:sessions, "user-123")
```

Model choice (06-guides.md:9062-9071): manual `hibernate/thaw`, automatic `InstanceManager.get/3` with `idle_timeout`, pod topology `Pod.get/3`, none for stateless.

Adapters (06-guides.md:9305-9368): `ETS` ephemeral (`:table` default `:jido_storage` creates 3 tables), `File` disk (`:path` required, `checkpoints/{hash}.term`, `threads/{id}/meta.term|entries.log`), `Redis` durable (`:command_fn` required, `:prefix` default `"jido"`, `:ttl` nil). Conformance via `JidoTest.StorageCheckpointConformance` + `StorageThreadConformance`, run `mix test test/jido/storage` (06-guides.md:8969-9028).

Thread follow-up pattern: stable `entry_id` upfront then `:message_committed`/`:annotation` with `refs: %{entry_id:}` for late provider metadata (06-guides.md:9172-9219).

## Worker pools
```elixir
{:ok, result} = Jido.Agent.WorkerPool.call(MyApp.Jido, :search, signal) # 06-guides.md:9983
agent_pools: [{:fast_search, SearchAgent, size: 8, max_overflow: 4}, {:planner, PlannerAgent, size: 4, strategy: :fifo}] # 06-guides.md:10007-10013
```

| Option | Default | Description |
|--------|---------|-------------|
| `:size` | 5 | Fixed number of pre-warmed agents |
| `:max_overflow` | 0 | Maximum temporary workers when pool exhausted |
| `:strategy` | `:lifo` | Checkout order: `:lifo` or `:fifo` |
| `:worker_opts` | `[]` | Options passed to `Jido.AgentServer.start_link/1` | (06-guides.md:10027-10034)

API `with_agent/4` (safest), `call/4` (`:timeout` 5s checkout, `:call_timeout` 5s processing), `cast/4` (checkin before completion), `status/2 -> %{state: :ready|:full|:overflow, available:, overflow:, checked_out:}`, low-level `checkout/3|checkin/3` (06-guides.md:10041-10122). Sizing `size = concurrent × duration/1000`; overflow 0 strict, `size×0.5` burst, `size×2` elastic (06-guides.md:10161-10180). Checkout timeout yields `{:noproc, _}` from poolboy (06-guides.md:10200-10218).

## Testing
Isolated instance per test (06-guides.md:9519-9545):

```elixir
setup do
  jido = :"jido_test_#{System.unique_integer([:positive])}"
  {:ok, jido_pid} = start_supervised({Jido, name: jido})
  {:ok, jido: jido, jido_pid: jido_pid}
end
```

Pure `cmd/2` tests without runtime plus `validate/strict`, `set/2` deep-merge; integration via `AgentServer.call/cast/state`, registry `whereis`, await `await/await_child/await_all/await_any`, Mimic `expect/stub/reject` (06-guides.md:9617-9963).

## Integrations
Ash via `ash_jido` generating `Jido.Action` from Ash actions at compile time; `ash ~> 3.12`, `jido ~> 1.1`, `ash_jido ~> 0.1`; `mix igniter.install ash_jido`; `domain` required in context plus optional `actor`, `tenant`; Ash changes emit signals or start fulfillment agents (06-guides.md:6589-6738). DSL `action :create`, `all_actions except:|only:`; naming `create_<resource>`, `list_<resources>`, `get_<resource>_by_id`, `update_<resource>`, `delete_<resource>` (06-guides.md:6827-6858).

Phoenix: add `MyApp.Jido` before Endpoint plus PubSub; controllers `whereis/start_agent`, `AgentServer.call/cast/state`; broadcast via `Directive.emit(signal, {:pubsub, pubsub:, topic:})` or controller `PubSub.broadcast`; LiveView subscribe `counter:#{id}`, `handle_event increment|decrement|reset`, `handle_info {:counter_updated, state}` (06-guides.md:5825-6053).

## Migration 1.x → 2.0
Breaking table (06-guides.md:3894-3906): singleton → instance supervisor, `AgentServer.start/1` → `Jido.start_agent/3`, mixed callbacks → directives, `Instruction` → CloudEvents signals, Runners → Strategies+Plans, `Actions.*` → `Tools.*`, NimbleOptions → Zoi, ad-hoc tuples → Splode. Path minimal 1–2h, intermediate 1 day, full 1–2 weeks (06-guides.md:3907-3913).

## Truncated source notes
The chunk build notes inline truncation; contents below the cut were not used (06-guides.md:4377-4378, 06-guides.md:5594-5595, 06-guides.md:6631-6632, 06-guides.md:7020-7029, 06-guides.md:5156-5159, 06-guides.md:9372-9375, 06-guides.md:9962-9964, 06-guides.md:10444-10446, 06-guides.md:8353-8357, 06-guides.md:8894-8896):
- `guides/migration.md` cut mid Pattern 1 (06-guides.md:4377-4378)
- `guides/orchestration.md` cut inside complete ParallelFetcher example (06-guides.md:5594-5595)
- `guides/plugins.md` cut inside custom identity plugin example (06-guides.md:6631-6632)
- `guides/pods.md` cut inside nested-pod topology links (06-guides.md:7020-7029)
- `guides/observability.md` cut inside custom telemetry handler plus remaining production sections (06-guides.md:5156-5159)
- `guides/storage.md` cut inside high-level API reference plus remainder (06-guides.md:9372-9375)
- `guides/testing.md` cut inside Mimic rejecting-calls section plus remainder (06-guides.md:9962-9964)
- `guides/worker-pools.md` cut inside comparison table tail (06-guides.md:10444-10446)
- `guides/sensors.md` cut at See Also tail (06-guides.md:8353-8357)
- `guides/scheduling.md` cut inside daily-report example tail (06-guides.md:8894-8896)

**Covers:** guides/actions.md, guides/agents.md, guides/ash-integration.md, guides/await.md, guides/configuration.md, guides/core-loop.md, guides/custom-strategies.md, guides/debugging.md, guides/directives.md, guides/discovery.md, guides/errors.md, guides/fsm-strategy.livemd, guides/getting-started.livemd, guides/migration.md, guides/multi-tenancy.md, guides/observability-intro.md, guides/observability.md, guides/orchestration.md, guides/orphans.md, guides/phoenix-integration.md, guides/plugins.md, guides/pods.md, guides/runtime-patterns.md, guides/runtime.md, guides/scheduling.md, guides/sensors.md, guides/signals.md, guides/state-ops.md, guides/storage-conformance.md, guides/storage.md, guides/strategies.md, guides/testing.md, guides/worker-pools.md, guides/your-first-plugin.md, guides/your-first-sensor.md
