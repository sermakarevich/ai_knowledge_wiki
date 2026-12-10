[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Lib
**In one sentence:** `lib` is the Jido core framework — immutable agents with `cmd/2`, reusable actions, typed directives executed by the GenServer `AgentServer` runtime, plus plugins, sensors, schedulers, pods, persistence, observability, and storage.
## Key points
- `Jido.Agent` is an immutable data structure whose fundamental operation is `{agent, directives} = MyAgent.cmd(agent, MyAction)`, where the returned agent is always complete and directives are strictly outbound runtime-owned effects (07-lib.md:4450-4471, 07-lib.md:4488-4494).
- `Jido.Agent.Directive` defines typed bare-struct directives (`Emit`, `Error`, `Spawn`, `SpawnAgent`, `AdoptChild`, `StopChild`, `StartSensor`, `StopSensor`, `Schedule`, `RunInstruction`, `Stop`, `Cron`, `CronCancel`) that agents only emit and never interpret (07-lib.md:1248-1282, 07-lib.md:1333-1347).
- `Jido.AgentServer` is the GenServer "Act" side that executes directives, owns signal routing, keeps a logical (non-OTP-ancestry) parent-child hierarchy via `ParentRef` plus monitors, and processes directives through a queued drain loop via the `DirectiveExec` protocol (07-lib.md:7480-7499, 07-lib.md:7511-7530, 07-lib.md:4917-4926).
- State changes inside strategies use `Jido.Agent.StateOp` structs (`SetState`, `ReplaceState`, `DeleteKeys`, `SetPath`, `DeletePath`) that never leave the strategy layer, applied centrally by `Jido.Agent.StateOps`, while `Jido.Agent.StateBudget` enforces an optional `:erlang.external_size/1` byte budget (07-lib.md:2821-2852, 07-lib.md:3045-3061, 07-lib.md:2702-2708).
- Plugins are composable capabilities with actions, `state_key`-nested schema, routes, and lifecycle hooks (`mount/2`, `child_spec/1`, `handle_signal/2`, `prepare_signal/2`, `prepare_action/3`, `prepare_emit/2`, `transform_result/3`); framework default plugins are `[Jido.Thread.Plugin, Jido.Agent.Identity.Plugin, Jido.Memory.Plugin]` with package/instance/agent-level overrides (07-lib.md:12499-12519, 07-lib.md:833-870, 07-lib.md:872-872).
- Coordination primitives are `Jido.Await` event-driven completion on `status` (`:completed`/`:failed`) rather than process death, `InstanceManager` keyed singletons with idle-timeout hibernate/thaw, per-agent cron scheduling, sensor runtimes, and durable `Pod` topologies with live mutation planning (07-lib.md:7883-7899, 07-lib.md:1971-2029, 07-lib.md:15858-15863, 07-lib.md:16169-16182, 07-lib.md:15104-15109).
- Cross-cutting support is `Jido.Error` six-type Splode taxonomy, `Jido.Persist` hibernate/thaw invariant enforcement (journal flush, checkpoint holds only a thread pointer), `Jido.Storage` checkpoint/journal behaviour with ETS/File/Redis adapters, `Jido.Observe`/telemetry/tracing correlation, `Jido.RuntimeStore` ephemeral per-instance coordination store, and `Jido.Discovery` `:persistent_term` component catalog (07-lib.md:8866-8881, 07-lib.md:11114-11153, 07-lib.md:18345-18350, 07-lib.md:10714-10727, 07-lib.md:15330-15351, 07-lib.md:8542-8557).
- The chunk truncates 21 files, so contents beyond the visible excerpts are not claimed here: `agent/directive.ex`, `agent/instance_manager.ex`, `agent/strategy/fsm.ex`, `agent/strategy.ex`, `agent.ex`, `agent_server/directive_executors.ex`, `agent_server/state.ex`, `agent_server.ex`, `await.ex`, `error.ex`, `observe/config.ex`, `observe.ex`, `persist.ex`, `plugin.ex`, `pod/runtime.ex`, `pod/topology.ex`, `sensor/runtime.ex`, `storage/file.ex`, `telemetry.ex`, `util.ex`, `jido.ex` (07-lib.md:1605, 07-lib.md:2351, 07-lib.md:3610, 07-lib.md:4193, 07-lib.md:4780, 07-lib.md:5446, 07-lib.md:7276, 07-lib.md:7835, 07-lib.md:8285, 07-lib.md:9309, 07-lib.md:10410, 07-lib.md:11108, 07-lib.md:11473, 07-lib.md:12780, 07-lib.md:14290, 07-lib.md:14932, 07-lib.md:16582, 07-lib.md:17995, 07-lib.md:19257, 07-lib.md:20696, 07-lib.md:21081).
---
## Built-in actions
`Jido.Actions.Control` provides base control-flow and signal-handling actions (07-lib.md:9-26). Verbatim usage (07-lib.md:20-25):
```elixir
use Jido.Agent,
  name: "my_agent",
  signal_routes: [
    {"jido.agent.cancel", Jido.Actions.Control.Cancel},
    {"proxy.forward", Jido.Actions.Control.Forward}
  ]
```

| Action | Contract in chunk |
| --- | --- |
| `Cancel` | Sets `status: :failed` with `{:cancelled, reason}`; schema `reason: [type: :any, default: :cancelled]`; `run(%{reason: reason}, _context)` returns `{:ok, %{status: :failed, error: {:cancelled, reason}}}` (07-lib.md:31-56) |
| `Noop` | Empty schema, `run(_params, _context)` returns `{:ok, %{}}` for acknowledge-without-change, testing, and placeholder routes (07-lib.md:59-81) |
| `Forward` | Required `target_pid`, optional `signal_type`/`payload`/`source`; resolves missing type from original signal or `"forwarded"`, missing payload from original `data` or `%{}`, missing source as `original_source <> "/forwarded"` or `"/forwarded"`; emits via `Directive.emit_to_pid/2`; non-PID returns `{:error, {:invalid_target_pid, pid}}` (07-lib.md:83-148) |
| `Broadcast` | Required `topic` and `signal_type`, defaults `payload: %{}`, `source: "/broadcast"`; emits via `Directive.emit(signal, {:pubsub, topic: topic})` returning `{:ok, %{broadcast_to: topic}, [directive]}` (07-lib.md:150-184) |
| `Reply` | Required `signal_type`, default `payload: %{}`; extracts PID only from `context[:signal]` with `data.reply_to` PID, else returns `{:ok, %{replied_to: nil, warning: "No reply_to found in signal"}}` (07-lib.md:186-237) |

`Jido.Actions.Lifecycle` provides parent-child communication, spawning, and termination patterns (07-lib.md:244-262). Verbatim usage (07-lib.md:256-260):
```elixir
signal_routes: [
  {"work.done", Jido.Actions.Lifecycle.NotifyParent},
  {"spawn.worker", Jido.Actions.Lifecycle.SpawnChild},
  {"shutdown", Jido.Actions.Lifecycle.StopSelf}
]
```

| Action | Exact params |
| --- | --- |
| `NotifyParent` | `signal_type` required, `payload` default `%{}`, `source` default `"/child"`; uses `Directive.emit_to_parent(context.agent, signal)` (07-lib.md:267-302) |
| `NotifyPid` | `target_pid` required, `signal_type` required, `payload` default `%{}`, `source` default `"/agent"`, `delivery_mode` `:async`/`:sync` default `:async` (07-lib.md:304-358) |
| `SpawnChild` | `agent_module: [type: :atom, required: true]`, `tag: [type: :atom, required: true]`, `initial_state` default `%{}`, `meta` default `%{}`, `restart` one of `Directive.valid_restart_policies()` default `:transient`; builds `Directive.spawn_agent(mod, tag, opts: opts, meta: meta, restart: restart)` (07-lib.md:360-412) |
| `StopSelf` | `reason: [type: :any, default: :normal]`; returns `Directive.stop(reason)` (07-lib.md:414-440) |
| `StopChild` | `tag: [type: :atom, required: true]`, `reason` default `:normal`; returns `Directive.stop_child(tag, reason)` (07-lib.md:442-470) |

`Jido.Actions.Scheduling` wraps the `Schedule` directive for timing patterns (07-lib.md:476-490):

| Action | Exact params |
| --- | --- |
| `ScheduleSignal` | `delay_ms: [type: :non_neg_integer, required: true]`, `signal_type` required, `payload` default `%{}`, `source` default `"/scheduler"`; returns `Directive.schedule(delay, signal)` (07-lib.md:495-533) |
| `ScheduleTimeout` | `timeout_ms` required, `timeout_id` default `:default`, `signal_type` default `"agent.timeout"`; payload is `%{timeout_id: id}` with source `"/timeout"` (07-lib.md:535-570) |
| `ScheduleCron` | `cron` required, `job_id` default `nil`, `signal_type` required, `payload` default `%{}`, `timezone` default `nil`; builds `Directive.cron(cron_expr, signal, opts)` with optional `job_id`/`timezone` (07-lib.md:572-624) |
| `CancelCron` | `job_id: [type: :any, required: true]`; returns `Directive.cron_cancel(job_id)` (07-lib.md:626-650) |

`Jido.Actions.Status` manages the `status` field that integrates with `Jido.Await` (07-lib.md:656-681). Status convention verbatim (07-lib.md:665-671):
- `:idle` - Agent is waiting for work
- `:working` - Agent is processing
- `:completed` - Agent finished successfully
- `:failed` - Agent encountered an error

| Action | Contract |
| --- | --- |
| `SetStatus` | `status: [type: :atom, required: true]` (07-lib.md:683-705) |
| `MarkCompleted` | `result: [type: :any, default: nil]`; sets `%{status: :completed}` plus `:last_answer` only when result is truthy; unblocks `Await` waiters (07-lib.md:707-738) |
| `MarkFailed` | `reason: [type: :any, default: :unknown_error]`; sets `%{status: :failed, error: reason}` (07-lib.md:740-767) |
| `MarkWorking` | `task_id: [type: :any, default: nil]`; sets `%{status: :working}` plus `:current_task` only when set (07-lib.md:769-795) |
| `MarkIdle` | Empty schema; returns `{:ok, %{status: :idle}}` (07-lib.md:797-815) |

## Directives
`Jido.Agent.Directive` declares directives as pure descriptions the runtime executes; agents and strategies never interpret them (07-lib.md:1248-1255). Core list verbatim (07-lib.md:1269-1282): `%Emit%`, `%Error%`, `%Spawn%`, `%SpawnAgent%`, `%AdoptChild%`, `%StopChild%`, `%StartSensor%`, `%StopSensor%`, `%Schedule%`, `%RunInstruction%`, `%Stop%`, plus `Cron`/`CronCancel` in the alias/type union (07-lib.md:1309-1347). Design points: bare structs with no tuple wrappers, pattern matching on struct type, protocol-based dispatch, external packages may define custom directive structs (07-lib.md:1263-1306).
- `Emit` dispatches via `Jido.Signal.Dispatch.dispatch(signal, dispatch_config)`; fields `signal` plus optional `dispatch` (`{adapter, opts}` or list); adapters named are `:pid`, `:pubsub`, `:bus`, `:http`/`:webhook`, `:logger`/`:console`/`:noop`; without `dispatch` and without agent `default_dispatch`, runtime falls back to `self()` (07-lib.md:1437-1491).
- `Error` carries `error` (`Jido.Error.t()`) and optional `context` atom such as `:normalize` or `:instruction` (07-lib.md:1402-1431).
- `Spawn` is low-level fire-and-forget for non-agent BEAM processes with `child_spec` and optional correlation `tag`, explicitly not tracked in the children map (07-lib.md:1497-1533).
- `SpawnAgent` spawns another Jido agent with parent reference, parent monitoring, children-map tracking by tag, `jido.agent.child.exit` delivery, `emit_to_parent/3` while attached, and `RuntimeStore`-mirrored binding; fields `agent`, `tag`, `opts` (`:id`, `:initial_state`, `:on_parent_death` allowed), `meta`, `restart` default `:transient`; unsupported `opts` keys are `:lifecycle_mod`, `:pool`, `:pool_key`, `:idle_timeout`, `:storage`, `:restored_from_storage` (07-lib.md:1539-1568, 07-lib.md:1352-1396).
- Restart validation accepts only `[:permanent, :temporary, :transient]` via `valid_restart_policies/0` and `validate_restart_policy/2` (07-lib.md:1349-1374).
- `Cron` registers/updates a recurring job owned by agent `id` and keyed by `job_id` (auto-generated when nil), ticking back through `AgentServer.cast/2`; fields `job_id`, `cron` (for example `"* * * * *"`, `"@daily"`, `"*/5 * * * *"`), `message`, `timezone` default UTC; `register/6` validates via `Jido.Scheduler.validate_and_build_cron_spec/3`, starts a runtime job, persists specs, tracks the job, and emits register telemetry, with `:keep`/`:drop` `on_failure` handling (07-lib.md:972-1062).
- `CronCancel` cancels by logical `job_id` (`%CronCancel{job_id: :heartbeat}`), deleting the persisted spec, dropping the runtime job with `cancel?: true, drop_runtime_spec?: true`, and emitting `:cancel`/`:persist_failure` telemetry (07-lib.md:1136-1242).

## Agent core, state, and strategies
`Jido.Agent` action forms verbatim (07-lib.md:4479-4486): `MyAction`, `{MyAction, %{param: value}}`, `%Instruction{}`, and lists processed in sequence. Example invocations verbatim (07-lib.md:4462-4466):
```elixir
{agent, directives} = MyAgent.cmd(agent, MyAction)
{agent, directives} = MyAgent.cmd(agent, {MyAction, %{value: 42}})
{agent, directives} = MyAgent.cmd(agent, [Action1, Action2])
```
Purity rule: if a step needs a result back now, an effectful action is acceptable; if delivery belongs to the runtime or integration layer, return a directive (07-lib.md:4473-4477).
- `Jido.Agent.Schema` merges base plus plugin schemas with each plugin nested under its `state_key`; exposes `merge_with_plugins/2`, `known_keys/1`, and `defaults_from_zoi_schema/1` over Zoi `Object`/`Map`/`Struct` shapes in map or keyword-list field form (07-lib.md:2433-2456, 07-lib.md:2482-2555).
- `Jido.Agent.State` is the internal deep-merge/validation helper: `merge/2` via `DeepMerge.merge/2`, non-strict `validate/3` preserves extra fields while `strict: true` keeps only schema fields, and `defaults_from_schema/1` reads NimbleOptions `:default` or Zoi defaults (07-lib.md:2602-2696).
- `Jido.Agent.StateBudget`: `limit/1` takes `min(agent.max_state_size, module.max_state_size())`; `check/1` measures `:erlang.external_size(agent.state)`; failures are `Error.validation_error(..., kind: :state_size, subject: :state, ...)`; API is `check/1`, `check!/1`, `transition/2`, `replace/2`, `replace!/2`, and `command/2` which converts over-budget commands into `%Directive.Error{context: :state_size}` (07-lib.md:2702-2815).
- `Jido.Agent.StateOp` constructors are `set_state(attrs)`, `replace_state(state)`, `delete_keys(keys)`, `set_path(path, value)`, `delete_path(path)` with `put_in/3` and `pop_in/2` path semantics (07-lib.md:3020-3039, 07-lib.md:2953-3013).
- `Jido.Agent.StateOps.apply_result/2` deep-merges action results under budget; `apply_state_ops/2` returns `{updated_agent, external_directives}` and treats any non-`StateOp` struct as passthrough (07-lib.md:3067-3116); `deep_put_in/3` creates intermediate maps (07-lib.md:3118-3130).
- `Jido.Agent.Strategy.Direct` runs each `%Instruction{}` via `Jido.Exec.run/1`, injects `:state`, `:agent`, and `:agent_server_pid` into instruction context, merges map results, applies effects through `StateOps`, converts failures to `%Directive.Error{context: :instruction}`, and optionally tracks `:instruction_start`/`:instruction_end` in Thread when `strategy_opts[:thread?]` or a thread already exists (07-lib.md:3136-3235).
- `Jido.Agent.Strategy.FSM` keeps `cmd/2` pure by validating execution-state transitions and emitting `%Directive.RunInstruction{}` for runtime execution; FSM state lives at `agent.state.__strategy__`; options are `:initial_state` default `"idle"`, `:transitions`, `:auto_transition` default `true`; custom maps must include runtime `"processing"` and, with auto-transition, a path back to the initial state; default transitions are `"idle" -> ["processing"]`, `"processing" -> ["idle", "completed", "failed"]`, `"completed" -> ["idle"]`, `"failed" -> ["idle"]` (07-lib.md:3241-3300).
- `Jido.Agent.Schedules.expand_schedules/2` expands `use Jido.Agent, schedules: [...]` tuples `{"* * * * *", "signal.type"}`, with optional `job_id:` and `timezone:` (default `"Etc/UTC"`), into `%{cron_expression:, action: nil, job_id: {:agent_schedule, agent_name, job_id_or_signal}, signal_type:, timezone:}`; `schedule_routes/1` returns `[]` because users must add matching `signal_routes/1` entries (07-lib.md:2357-2427).
- `Jido.Agent.WorkerPool` is a poolboy-based checkout/checkin pool for pre-warmed agents (07-lib.md:4201).
- This chunk truncates `agent.ex` after the visible `cmd/2`/directive intro, `strategy.ex` after the behaviour/snapshot intro, and `strategy/fsm.ex` after the configuration/states intro, so remaining callbacks and machine internals are not claimed (07-lib.md:4780, 07-lib.md:4193, 07-lib.md:3610).

## Identity and memory
- `Jido.Agent.Identity` stores lifecycle/profile facts at reserved `:__identity__`, with `rev`, `profile` default `%{age: nil}`, `created_at`, `updated_at`; `new/1` accepts `:now`/`:profile`; `evolve/2` adds `years + div(days, 365)` to `profile.age`; `snapshot/1` keeps only `:age`, `:generation`, `:origin`; updates are immutable with `bump/2`; legacy `%Jido.Identity{}` checkpoints migrate via `migrate_legacy/1`, `migrate_state/1`, `migrate_checkpoint/1` while the state key, plugin metadata name, `:identity` capability, and `"identity_evolve"` action name stay anchored (07-lib.md:1795-1839, 07-lib.md:1854-1938).
- `Jido.Agent.Identity.Agent` manages that key with `key/0`, `get/2`, `put/2` (budget-checked), `update/2`, `ensure/2`, `has_identity?/1`, and `snapshot/1` (07-lib.md:1644-1707).
- `Jido.Agent.Identity.Actions.Evolve` schema is `days: [type: :integer, default: 0]`, `years: [type: :integer, default: 0]` and writes `%{__identity__: evolved}` (07-lib.md:1611-1638).
- `Jido.Agent.Identity.Profile` exposes `age/1`, `get/3`, and `put/3` (which bumps revision) (07-lib.md:1753-1789).
- `Jido.Agent.Identity.Plugin` is a singleton default plugin owning `:__identity__`, with `name: "identity"`, `actions: []`, `capabilities: [:identity]`, and `mount(_agent, _config)` returning `{:ok, nil}`; disable with `default_plugins: %{__identity__: false}` (07-lib.md:1713-1747).
- `Jido.Memory.Agent` stores memory at reserved `:__memory__` with the same reserved-key pattern as `:__thread__`/`:__strategy__`, exposing container/space primitives such as `ensure/1`, `put_in_space/4`, `get_in_space/3`, and `append_to_space/3` (07-lib.md:9587-9612).
- `Jido.Memory.Space` is the named container unit with typed data and revision tracking; `Jido.Memory` is described as the agent's mutable cognitive substrate of current beliefs and wants; `Jido.Memory.Plugin` is the default singleton memory plugin (07-lib.md:9901, 07-lib.md:9990, 07-lib.md:9836).
- `Jido.Thread.Agent` stores Thread at reserved `:__thread__` with `get/2`, `put/2` (budget-checked), `update/2`, and `ensure/2` (for example `ThreadAgent.ensure(agent, metadata: %{user_id: "u1"})` and `ThreadAgent.append(agent, %{kind: :message, payload: %{text: "hi"}})`) (07-lib.md:19263-19314).
- `Jido.Thread` is an append-only interaction log; `Jido.Thread.Entry` is one entry typed by `kind` with kind-specific payload; `EntryNormalizer` is shared by thread and storage append paths; `Thread.Store` is the persistence behaviour with `InMemory` map and `JournalBacked` (`Jido.Signal.Journal`-backed) adapters (07-lib.md:19911, 07-lib.md:19340, 07-lib.md:19416, 07-lib.md:19801, 07-lib.md:19541, 07-lib.md:19596).

## Default plugins and instance management
- `Jido.Agent.DefaultPlugins.package_defaults/0` returns `[Jido.Thread.Plugin, Jido.Agent.Identity.Plugin, Jido.Memory.Plugin]` (07-lib.md:833-838, 07-lib.md:872-876).
- Instance resolution priority is explicit `default_plugins` to `use Jido`, then `Application.compile_env(otp_app, jido_module)` `:default_plugins`, then framework defaults, implemented by the `resolve_instance_defaults/3` macro because `compile_env/3` must run in the caller module body (07-lib.md:878-902).
- Agent overrides: `nil` keeps defaults, `false` disables all, `%{state_key => false}` excludes one, `%{state_key => Module}` or `%{state_key => {Module, config}}` replaces one; unknown keys raise `CompileError` directing users to `plugins:` for new plugins (07-lib.md:904-966). Verbatim disable-all form (07-lib.md:867-869):
```elixir
use Jido.Agent, name: "bare", default_plugins: false
```
- `Jido.Agent.InstanceManager` is a keyed-singleton Registry plus `DynamicSupervisor` (plus `Cleanup` that erases `:persistent_term` config on terminate) with optional storage-backed hibernate/thaw; persistence keys are manager-scoped `{manager_name, pool_key}` (07-lib.md:1971-1990, 07-lib.md:1945-1965, 07-lib.md:2028-2029).
- Child spec verbatim (07-lib.md:1993-2000):
```elixir
Jido.Agent.InstanceManager.child_spec(
  name: :sessions,
  agent: MyApp.SessionAgent,
  idle_timeout: :timer.minutes(15),
  storage: {Jido.Storage.ETS, table: :session_cache}
)
```
- Options table (07-lib.md:2007-2017):

| Option | Meaning |
| --- | --- |
| `:name` | Required manager atom (07-lib.md:2009) |
| `:agent` | Required agent module (07-lib.md:2010) |
| `:idle_timeout` | Ms before idle hibernate/stop, default `:infinity` (07-lib.md:2011) |
| `:storage` | `nil`, module, or `{Module, opts}`; omitted derives from Jido instance, `nil` disables hibernate/thaw (07-lib.md:2012-2014) |
| `:jido` | Jido instance atom for default storage resolution (07-lib.md:2015) |
| `:registry_partitions` | Manager registry partitions, default schedulers-online (07-lib.md:2016) |
| `:agent_opts` | Extra `AgentServer` options (07-lib.md:2017) |

- Lifecycle is `get/3` Registry lookup, thaw when storage-enabled, else fresh start; `attach/1` tracks interest; when attachments drain the idle timer starts; on timeout hibernate-then-stop; `get/3` accepts `:initial_state`, `lookup/3` never starts, `stop/3` uses graceful `GenServer.stop(pid, :shutdown, ...)` and returns `:ok` or `{:error, :not_found}`, `stats/2` returns `%{count:, keys:}` (07-lib.md:2019-2026, 07-lib.md:2159-2279, 07-lib.md:2229-2256).
- This chunk truncates the rest of `instance_manager.ex` after child-spec construction, so thaw/storage internals beyond the visible API are not claimed (07-lib.md:2351).

## AgentServer runtime
- Public API named in chunk: `start/1`, `start_link/1`, `call/3`, `cast/2`, `state/1`, `whereis/1`, `whereis/2` (07-lib.md:7501-7509); signal flow verbatim (07-lib.md:7513-7526): `Signal → AgentServer.call/cast → plugin handle_signal/2 → plugin prepare_signal/2 → route_signal_to_action → plugin prepare_action/3 → Agent.cmd/3 → {agent, directives} → directives queued with prepared signal and runtime context → drain loop executes via DirectiveExec protocol → plugin prepare_emit/2 → dispatch → transform_result/3 on synchronous call return only`.
- Routing is owned by `AgentServer`, not `Agent`; strategies may supply `signal_routes/1`; unmatched signals fall back to `{signal.type, signal.data}` as the action (07-lib.md:7528-7530).
- `Jido.AgentServer.SignalRouter` builds one `Jido.Signal.Router` from strategy, agent, and plugin routes (07-lib.md:6727).
- `Jido.AgentServer.State` is the internal GenServer state; `DirectiveExec` is the execution protocol; `DirectiveExecutors` holds the executor implementations; `ChildInfo` describes logical-hierarchy children; `CronRuntimeSpec` describes runtime cron jobs (07-lib.md:6960, 07-lib.md:4922, 07-lib.md:4788, 07-lib.md:4846).
- Hierarchy signals named: child-ready `child_started`, parent-death survivor `orphaned`, unexpected sensor exit `sensor_exit` (07-lib.md:6574, 07-lib.md:6633, 07-lib.md:6688); other signal modules present are `child_exit`, `cron_tick`, `scheduled` (07-lib.md:6549-6682).
- `ParentRef` is the explicit logical-parent reference; `RuntimeStore` mirrors the active binding so restarts use the current parent instead of stale startup metadata (07-lib.md:6204, 07-lib.md:1552-1557).
- Lifecycle hooks live in `AgentServer.Lifecycle` with `Keyed` (keyed/pooled agents) and `Noop` implementations; pool lifecycle state is in `AgentServer.State.Lifecycle` (07-lib.md:5930, 07-lib.md:5605, 07-lib.md:5906, 07-lib.md:6895).
- `AgentServer.Options` defines `AgentServer` start options; `AgentServer.Status` is runtime process status; `StopChildRuntime` handles child shutdown (07-lib.md:5956, 07-lib.md:7284, 07-lib.md:7405).
- This chunk truncates `agent_server.ex` and `directive_executors.ex`/`state.ex` after their intros, so only the architecture/API/routing claims above are made (07-lib.md:7835, 07-lib.md:5446, 07-lib.md:7276).

## Await, discovery, config, and errors
- `Jido.Await` completion convention verbatim (07-lib.md:7893-7896):
```elixir
agent = put_in(agent.state.status, :completed)
agent = put_in(agent.state.last_answer, result)
```
`completion/3` blocks event-driven via `AgentServer.await_completion/2` with no polling; helpers include `completion/3`, `all/3`, `any/3`, `child/3` (07-lib.md:7898-7915, 07-lib.md:7929-7934); truncated after the `completion/3` intro (07-lib.md:8285).
- `Jido.Discovery` is a `:persistent_term` catalog built asynchronously at startup and refreshable; indexes Actions (`__action_metadata__/0`), Sensors (`__sensor_metadata__/0`), Agents (`__agent_metadata__/0`), Plugins (`__plugin_metadata__/0`), Demos (`__jido_demo__/0`); filters include `:limit`, `:offset`, `:name` plus `list_actions`, `list_sensors`, `get_action_by_slug`, `refresh`, `last_updated` (07-lib.md:8542-8597).
- `Jido.Config.Defaults` centralizes timeouts/observability defaults, verbatim (07-lib.md:8304-8331): `jido_shutdown_timeout_ms 10_000`, `agent_server_shutdown_timeout_ms 5_000`, `agent_server_call_timeout_ms 5_000`, `agent_server_await_timeout_ms 10_000`, `await_timeout_ms 10_000`, `await_child_timeout_ms 30_000`, `worker_pool_checkout_timeout_ms 5_000`, `worker_pool_call_timeout_ms 5_000`, `instance_manager_stop_timeout_ms 5_000`, `telemetry_log_level :info`, `telemetry_log_args :keys_only`, `slow_signal_threshold_ms 10`, `slow_directive_threshold_ms 5`, `interesting_signal_types ["jido.strategy.init", "jido.strategy.complete"]`, `observe_log_level :info`, `observe_debug_events :off`, `redact_sensitive false`, `tracer Jido.Observe.NoopTracer`, `tracer_failure_mode :warn`, `debug_max_events 500`.
- `Jido.Debug` is per-instance debug mode; `Jido.Id` is ID generation; `Jido.Util` covers ID generation, name validation (`~r/^[a-zA-Z][a-zA-Z0-9_]*$/`), error handling, and logging, with `generate_id/0` delegating to `Signal.ID.generate!/0` (07-lib.md:8420, 07-lib.md:9312, 07-lib.md:9184-9197, 07-lib.md:9230-9240, 07-lib.md:9309-9313); `util.ex` is truncated so only these helpers are claimed (07-lib.md:20696).
- `Jido.Error` six-type table verbatim (07-lib.md:8872-8881):

| Error | Use Case |
| --- | --- |
| `ValidationError` | Invalid inputs, actions, sensors, configs |
| `ExecutionError` | Runtime failures during execution or planning |
| `RoutingError` | Signal routing and dispatch failures |
| `TimeoutError` | Operation timeouts |
| `CompensationError` | Saga compensation failures |
| `InternalError` | Unexpected system failures |

Constructors shown are `validation_error/2` (`kind:`, `field:`/`action:`), `execution_error/2` (`phase: :run`/`:planning`), `routing_error/2` (`target:`), `timeout_error/2` (`timeout:`), `internal_error/1`, over Splode classes `:invalid`, `:execution`, `:routing`, `:timeout`, `:internal` (07-lib.md:8883-8910); truncated after the class intro (07-lib.md:9309).

## Observability and tracing
- `Jido.Observe` wraps `:telemetry` plus tracer callbacks, emits start/stop/exception spans, measures nanosecond durations, enriches from `Jido.Tracing.Context`, and supports pluggable `Jido.Observe.Tracer` with `Jido.Observe.Log` threshold logging (07-lib.md:10714-10727).
- Correlation keys verbatim (07-lib.md:10733-10738): `:jido_trace_id`, `:jido_span_id`, `:jido_parent_span_id`, `:jido_causation_id`.
- Config verbatim (07-lib.md:10742-10751):
```elixir
config :jido, :observability,
  log_level: :info,
  tracer: Jido.Observe.NoopTracer,
  tracer_failure_mode: :warn
```
`:tracer_failure_mode` is `:warn` (isolate + warn, default) or `:strict` (raise); sync example is `Jido.Observe.with_span([:jido, :agent, :action, :run], %{agent_id: id, action: "my_action"}, fn -> {:ok, result} end)` with optional `with_span_scope/3` (07-lib.md:10748-10763); truncated after the usage intro (07-lib.md:11108).
- `Jido.Observe.Config` resolves per-instance observability config; `EventContract` validates custom telemetry contracts; `Log` is the threshold shim; `NoopTracer` is the default no-op; `SpanCtx` is span context; `Tracer` is the backend behaviour (07-lib.md:10069, 07-lib.md:10418, 07-lib.md:10521, 07-lib.md:10558, 07-lib.md:10585, 07-lib.md:10643); `observe/config.ex` is truncated (07-lib.md:10410).
- `Jido.Telemetry` is production telemetry for agent operations with `Telemetry.Config` deprecated in favor of `Jido.Observe.Config` (`log_level`, `trace_enabled?`, `debug_enabled?`, `level_enabled?`, `slow_signal_threshold_ms`, `slow_directive_threshold_ms`, `interesting_signal_types`) and `Telemetry.Formatter` structured-log formatting (07-lib.md:18935, 07-lib.md:18503-18551, 07-lib.md:18572); truncated after the compat shims (07-lib.md:19257).
- `Jido.Tracing.Context` stores trace context in the process dictionary under `{ :jido, :trace_context }`, with `ensure_from_signal/1` (attach existing or create root via `Trace.new_root/0`), `set_from_signal/1` (`:ok` or `{:error, :no_trace}`), and propagation helpers (07-lib.md:20038-20083).
- `Jido.Tracing.Trace` holds signal-correlation helpers (07-lib.md:20164).

## Persistence and storage
- `Jido.Persist.hibernate` accepts `{adapter, opts}` or a Jido instance: `hibernate({adapter, opts}, agent)`, `hibernate({adapter, opts}, agent_module, key, agent)`, `thaw({adapter, opts}, agent_module, key)` (07-lib.md:11124-11136).
- Hibernate flow verbatim (07-lib.md:11138-11144): extract thread from `agent.state[:__thread__]`, flush only missing entries via `adapter.append_thread/3`, call `agent_module.checkpoint/2` or default, enforce invariant by removing `:__thread__` and storing only a thread pointer, then `adapter.put_checkpoint/3`.
- Thaw flow verbatim (07-lib.md:11146-11152): `adapter.get_checkpoint/2`, `:not_found` when missing, `agent_module.restore/2` or default, reload/attach thread from pointer, verify `thread.rev` matches pointer rev. Optional agent callbacks are `checkpoint(agent, ctx)` and `restore(checkpoint_data, ctx)` (07-lib.md:11154-11161); truncated after the API/flow intro (07-lib.md:11473).
- `Jido.Storage` is the unified checkpoint plus thread-journal behaviour (07-lib.md:18350).
- `Jido.Storage.ETS` is fast non-restart-safe in-memory dev/test storage with base `:table` default `:jido_storage` creating `{table, :checkpoints}` (set), `{table, :threads}` (ordered_set by `{thread_id, seq}`), `{table, :thread_meta}` (set); `append_thread/3` `expected_rev` gives optimistic concurrency; `get_checkpoint/2` returns `{:ok, data}` or `:not_found` (07-lib.md:17295-17345). Verbatim config (07-lib.md:17304-17307):
```elixir
use Jido,
  otp_app: :my_app,
  storage: {Jido.Storage.ETS, table: :my_jido_storage}
```
- `Jido.Storage.File` is file-based storage; `Jido.Storage.Redis` is Redis-based storage for checkpoints plus thread journals (07-lib.md:17613, 07-lib.md:18003); `storage/file.ex` is truncated (07-lib.md:17995).

## Plugins
- Plugin declaration options shown are `name:`, `state_key:`, `actions:`, `schema:` (Zoi object), `signal_routes:`, plus per-agent `plugins: [MyApp.ChatPlugin, ...]` (07-lib.md:12523-12550).
- `Jido.Plugin.Spec` is the normalized attached-plugin representation; `Plugin.Config` resolves/validates per-agent config; `Plugin.Instance` is the normalized instance; `Plugin.Manifest` is metadata/capabilities; `Plugin.Requirements` validates requirements at agent creation; `Plugin.Routes` expands/validates routes; `Plugin.Schedules` expands/manages schedules (07-lib.md:12463, 07-lib.md:11481, 07-lib.md:11607, 07-lib.md:11770, 07-lib.md:11862, 07-lib.md:12042, 07-lib.md:12298).
- This chunk truncates `plugin.ex` after the example/using-plugins intro, so deeper callbacks beyond the lifecycle list in Key points are not claimed (07-lib.md:12780).

## Pods and runtime coordination
- `Jido.Pod.Definition`, `Jido.Pod.Topology` (canonical topology), `Topology.Node` (canonical node), `Topology.Link` (canonical link), `TopologyState`, `Pod.Runtime`, `Pod.Mutable`, `Mutation`/`Mutation.Planner`, `ApplyMutation` directive, and `Pod.Plugin` (`:__pod__` singleton) make up the pod stack (07-lib.md:12813-15109, 07-lib.md:14298, 07-lib.md:14422, 07-lib.md:14551, 07-lib.md:13822).
- `Pod.Mutation` mutation types include add-node, remove-node-plus-owned-subtree, returned report, and internal runtime plan (07-lib.md:13550-13662); `Mutation.Planner` is the pure live-mutation planner (07-lib.md:13249).
- `Jido.RuntimeStore.put/4`, `fetch/3`, `delete/3` organize values into named hives (example hive `:relationships`); the ETS table is owned by the Jido instance supervisor while the `RuntimeStore` process offers the logical API, surviving process restarts but resetting when the instance stops (07-lib.md:15343-15351).
- `Jido.Scheduler` is per-agent cron scheduling with internal timer processes; `Scheduler.Job` is its GenServer worker with `prepare_schedule(cron_expr, timezone)`, cron parsing via `Crontab.CronExpression.Parser`, timezone database from `Application.get_env(:jido, :time_zone_database, TimeZoneInfo.TimeZoneDatabase)`, and retry constants `:tick`, `:retry_schedule`, `1_000` ms delay, `8` max attempts (07-lib.md:15863, 07-lib.md:15515-15556).
- `Jido.Sensor` defines the sensor behaviour plus metadata macro; `Sensor.Spec` is the normalized sensor spec; `Sensor.Runtime.start_link(sensor:, config:, context: %{agent_ref:}, id:, owner_pid:)` validates config via `schema()` (`Zoi.parse`), schedules via `{:schedule, interval_ms}`, delivers to PID with `send(agent_ref, {:signal, signal})` for tests else `Jido.Signal.Dispatch.dispatch/2`, and mirrors clean owner exits (`:normal`/`:shutdown`) while wrapping others as `{:owner_down, reason}` for `c:terminate/2`; `event/2` injects external events (07-lib.md:16678, 07-lib.md:16590, 07-lib.md:16169-16219).
- Bundled sensors are `BusSensor` and `HeartbeatSensor`, the latter emitting heartbeat signals at configurable intervals (07-lib.md:16911, 07-lib.md:17179).
- `sensor/runtime.ex` beyond this intro, and `pod/runtime.ex`/`pod/topology.ex` beyond their headers, are truncated, so internals are not claimed (07-lib.md:16582, 07-lib.md:14290, 07-lib.md:14932).

## Top-level instance, sensors support, and generators
- `Jido` (`lib/jido.ex`) is the supervisor-based instance framework: `use Jido, otp_app: :my_app` defines `MyApp.Jido`, added to the supervision tree as `children = [MyApp.Jido]`, managing agents via `MyApp.Jido.start_agent(MyAgent, id: "agent-1")`, `whereis("agent-1")`, `list_agents()`, `stop_agent("agent-1")`, with immutable agents, `cmd/2`, actions, and runtime-owned directives as core concepts (07-lib.md:20702-20746).
- `Jido.Application`, `Jido.Igniter.Helpers`, and `Jido.Igniter.Templates` support startup/generation templates (07-lib.md:7838, 07-lib.md:9348, 07-lib.md:9389).
- Generators (Igniter-gated): `mix jido.gen.agent MyApp.Agents.Coordinator` with `--plugins` comma-separated option (`--plugins=MyApp.Plugins.Chat`), plus `mix jido.gen.plugin` and `mix jido.gen.sensor`, and `mix jido.install` (07-lib.md:21087-21110, 07-lib.md:21156, 07-lib.md:21226, 07-lib.md:21294).
- This chunk truncates `jido.ex` after the quick-start/concepts/test intro, so further instance API is not claimed (07-lib.md:21081).

**Covers:** `lib/jido/actions/` (control, lifecycle, scheduling, status); `lib/jido/agent/` (agent, directive + cron/cron_cancel, default_plugins, identity + agent/plugin/profile/evolve, instance_manager + cleanup, schedules, schema, state, state_budget, state_op/state_ops, strategy + direct/fsm/instruction_tracking/state, worker_pool); `lib/jido/agent_server*.ex` (server, state + lifecycle, status, options, parent_ref, child_info, cron_runtime_spec, directive_exec/executors, error_policy, lifecycle + keyed/noop, sensor_lifecycle, signal_router, signals child_exit/child_started/cron_tick/orphaned/scheduled/sensor_exit, stop_child_runtime); `lib/jido.{ex,application,await,debug,discovery,error,id,util}` plus `config/defaults`; `lib/jido/igniter/`; `lib/jido/memory*`; `lib/jido/observe*` + `telemetry*` + `tracing/`; `lib/jido/persist*`, `storage*`, `runtime_store`, `scheduler*`; `lib/jido/plugin*`; `lib/jido/pod*`; `lib/jido/sensor*` + `sensors/`; `lib/jido/thread*`; `lib/jido/util/`; `lib/mix/tasks/jido.*` as given in `chunks/07-lib.md`
