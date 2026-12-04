# Technical Analysis: agentjido/jido

**Repository:** https://github.com/agentjido/jido
**Version analyzed:** 2.3.3 (mix.exs:139)
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview / What Problem It Solves

Problem space: building multiple cooperating stateful workers in Elixir with raw OTP forces reinvention per GenServer: ad-hoc message shapes, business logic mixed into callbacks, implicit scattered effects, custom child tracking, and process exit used as completion (01-overview.md:89-97).

What the repo does: Jido formalizes an agent pattern on top of GenServer rather than replacing it (01-overview.md:99). Agents are immutable structs with schema-validated state that implement `cmd/2`; Actions are reusable command units that transform state; Signals are the standard event envelope; Directives are typed descriptions of runtime-owned external effects; AgentServer is the GenServer runtime that routes signals and executes directives; Strategies turn pure logic into transitions; Plugins and Sensors compose capabilities and ingress (01-overview.md:33-36, 01-overview.md:103-143, AGENTS.md:102-106).

Primary user: an Elixir backend developer building workflows and multi-agent systems that must inspect context, choose among steps, coordinate agents, and run reliably under supervision (01-overview.md:42-43).

## 2. High-Level Architecture

```
User / Test / Controller
  │ Signal (CloudEvents envelope, jido_signal)
  ▼
Jido Instance (supervisor: Registry ─ TaskSupervisor ─ AgentSupervisor)
  │ start_agent / whereis / list_agents / hibernate / thaw
  ▼
AgentServer (GenServer, per-agent process)
  │ handle_signal ► prepare_signal ► route ► prepare_action ► cmd ►
  │   queue directives ► drain via DirectiveExec ► prepare_emit ► dispatch
  ▼
Agent (immutable struct) + Strategy (Direct / FSM / custom) + Plugins
  │ directives (Emit, SpawnAgent, StopChild, Schedule, Cron, Stop, sensors)
  ▼
Effects: PubSub / PID / bus / sensors / timers / child agents / storage
```

Data-flow narrative:

1. A Signal is created (`Jido.Signal.new!("increment", %{amount: 10}, source: "/user")`) and delivered via `AgentServer.call/cast` (01-overview.md:282-297, 06-guides.md:8385-8448).
2. AgentServer resolves the signal to an Action through ordered routes: strategy routes (priority 50+), agent `signal_routes` (priority 0), plugin routes (priority -10) (06-guides.md:8450-8456).
3. The Strategy executes `Agent.cmd(agent, action)` purely, returning `{agent, directives}`; StateOps (`SetState`, `ReplaceState`, `DeleteKeys`, `SetPath`, `DeletePath`) are applied internally by the strategy layer and never reach the runtime (01-overview.md:328-346, 06-guides.md:8650-8679).
4. AgentServer drains the directive queue via the `DirectiveExec` protocol (Emit, Spawn/SpawnAgent, Schedule/Cron, StartSensor/StopSensor, Stop/StopChild, RunInstruction, Error), then runs plugin `prepare_emit` and dispatch, and returns the updated agent on synchronous calls (07-lib.md:7480-7530, 07-lib.md:7511-7526).
5. Hierarchy, coordination, and durability are layered above: logical parent-child via `ParentRef` plus monitors (not OTP ancestry), event-driven `Jido.Await` on `status: :completed|:failed`, keyed singletons via `InstanceManager`, durable named groups via `Pod`, and shared-instance tenancy via `partition` (06-guides.md:7044-7066, 06-guides.md:7268-7311).
6. Observability and persistence are cross-cutting: `:telemetry` spans plus `Jido.Observe`/tracing correlation keys, and hibernate/thaw through `Jido.Persist`/`Jido.Storage` backends (06-guides.md:2165-2185, 06-guides.md:9040-9071).

Persistent state lives in three places: (a) live agent state in each AgentServer process memory; (b) durable checkpoints plus append-only thread journals in the configured `Jido.Storage` backend (ETS/File/Redis) accessed via `Persist.hibernate/thaw` and `InstanceManager` idle hibernate (06-guides.md:9117-9171, 07-lib.md:11138-11161); (c) ephemeral coordination state (parent bindings, registries, cron specs, pod topology under `state[:__pod__]`) in per-instance Registry/`RuntimeStore` ETS, which survives process restarts but resets when the instance stops (07-lib.md:15343-15351, 06-guides.md:9073-9115).

## 3. The Agent: Immutable Decision Unit with cmd/2

Representation: an Agent is an immutable Elixir struct plus module defined with `use Jido.Agent` (options `name`, `description`, `category`, `tags`, `vsn`, `schema`, `strategy`, `plugins`, `default_plugins`, `schedules`, `signal_routes`) (06-guides.md:336-354). State is schema-validated (NimbleOptions keyword lists or Zoi objects) with helpers `new/1`, `set/2`, `validate/2`, `restore/2` and an optional `max_state_size` budget measured by `:erlang.external_size/1` (06-guides.md:421-466, 06-guides.md:522-563). The fundamental operation returns a complete agent plus outbound effects only:

```elixir
{agent, directives} = MyAgent.cmd(agent, action)
```

per 01-overview.md:306-313. Invariants: no separate apply-directives step; directives never modify agent state; deterministic actions give deterministic `cmd/2` (01-overview.md:310-315, AGENTS.md:109-111).

Named kinds/types with file:line:

- Agent core: `Jido.Agent` with `cmd/2`, `cmd/3` (`:timeout`, `:max_retries`, `:backoff`), `set/2`, `validate/2`, lifecycle hooks `on_before_cmd/2`, `on_after_cmd/3` (06-guides.md:377-418, 06-guides.md:484-520).
- Actions: modules with `use Jido.Action` (`name`, `description`, `schema`) and `run(params, context)` where context carries `:state` and optionally `:agent`; return `{:ok, updates}`, `{:ok, updates, directive|list}`, or `{:error, reason}` (06-guides.md:25-60, 06-guides.md:103-146).
- Built-in actions: `Jido.Actions.Control` (`Cancel`, `Noop`, `Forward`, `Broadcast`, `Reply`) (07-lib.md:9-237); `Jido.Actions.Lifecycle` (`NotifyParent`, `NotifyPid`, `SpawnChild`, `StopSelf`, `StopChild`) (07-lib.md:244-470); `Jido.Actions.Scheduling` (`ScheduleSignal`, `ScheduleTimeout`, `ScheduleCron`, `CancelCron`) (07-lib.md:476-650); `Jido.Actions.Status` (`SetStatus`, `MarkCompleted`, `MarkFailed`, `MarkWorking`, `MarkIdle`) with `status` convention `:idle|:working|:completed|:failed` (07-lib.md:656-815).
- Signals: CloudEvents-style envelope (`type`, `source` required; `subject`, `data` optional) via `jido_signal` (06-guides.md:8391-8403).
- Directives (`Jido.Agent.Directive`, bare structs, protocol dispatch): `Emit`, `Error`, `Spawn`, `SpawnAgent` (default `restart: :transient`), `AdoptChild`, `StopChild`, `StartSensor`, `StopSensor`, `Schedule`, `RunInstruction`, `Stop`, `Cron`, `CronCancel` (01-overview.md:350-362, 06-guides.md:2355-2372, 07-lib.md:1248-1347).
- StateOps (`Jido.Agent.StateOp`, strategy-internal): `SetState`, `ReplaceState`, `DeleteKeys`, `SetPath`, `DeletePath` (01-overview.md:342-346, 06-guides.md:8670-8679).
- Strategies: `Jido.Agent.Strategy.Direct` (sequential default), `{Jido.Agent.Strategy.FSM, initial_state:, transitions:}` with `RunInstruction` purity, plus custom strategies holding state at `agent.state.__strategy__` (06-guides.md:9399-9469, 07-lib.md:3136-3300).
- Composition: `Jido.Plugin` (`name`, `state_key`, `actions`, `schema`, `signal_routes`, lifecycle `mount`, `handle_signal`, `prepare_signal`, `prepare_action`, `prepare_emit`, `transform_result`, `child_spec`) (06-guides.md:6285-6531); `Jido.Sensor` behaviour (`init/2`, `handle_event/2`, optional `terminate/2`) plus `Sensor.Runtime` GenServer (06-guides.md:7957-8079); `Jido.Pod` durable topology (`Topology`, `Mutation`, `reconcile/2`, `ensure_node/3`, `mutate/3`) (06-guides.md:6642-6980).

Key queries (verbatim snippets):

```elixir
agent = MyApp.CounterAgent.new()
{agent, directives} = MyApp.CounterAgent.cmd(agent, {MyApp.Actions.Increment, %{amount: 5}})
agent.state.count
# => 5
```

per 01-overview.md:258-271. Discovery/introspection:

```elixir
Jido.Discovery.list_actions(category: :utility)
Jido.Discovery.get_sensor_by_slug("x7y8z9ab")
Jido.Discovery.init_async()
```

per 06-guides.md:2562-2597.

## 4. LLM / External Service Integration

The core `jido` package calls no LLM or external model API. AI is explicitly optional: the core provides agent architecture and runtime while companion packages such as `jido_ai` add model integration (01-overview.md:45-46). The only HTTP client named in the wiki belongs to the ecosystem, not to this package's dependencies: `req_llm` as HTTP client for LLM APIs (01-overview.md:77). No LLM provider selection, model-call path, API key, or LLM-specific env var is defined in `config/config.exs` (config/config.exs:3-71) or `config/test.exs` (config/test.exs:3-23); test logging is controlled only by `LOG_LEVEL` (config/test.exs:15). External integrations documented for this repo are framework adapters (Ash via `ash_jido`, Phoenix PubSub/LiveView) and infrastructure adapters (PubSub `:pubsub`/`:bus`, `:http`/`:webhook`, `:logger`, storage ETS/File/Redis), not model providers (06-guides.md:5825-6053, 06-guides.md:6589-6738, 07-lib.md:1437-1491, 07-lib.md:9305-9368).

## 5. The Signal-to-Directive Runtime Pipeline

Fixed AgentServer signal lifecycle: `handle_signal -> prepare_signal -> route -> prepare_action -> cmd -> prepare_emit -> dispatch -> transform_result` with plugins as the extension model (06-guides.md:7244-7266). Step by step (every step names its function entry):

1. `Jido.Signal.new!/3` builds the envelope — `lib/jido` signal layer via `jido_signal` (06-guides.md:8385-8416). Requires `type`, `source`.
2. `Jido.AgentServer.call/3` (sync, returns updated agent) or `Jido.AgentServer.cast/2` (async) accepts the signal — `lib/jido/agent_server.ex` (06-guides.md:7231-7240, 06-guides.md:8422-8448, 07-lib.md:7501-7509).
3. `Jido.AgentServer.SignalRouter` builds one `Jido.Signal.Router` from strategy plus agent plus plugin routes — `lib/jido/agent_server/signal_router.ex` (07-lib.md:6727). Priority: strategy (50+), agent (0), plugin (-10) (06-guides.md:8452-8456).
4. Plugin `handle_signal/2` then `prepare_signal/2` run (gated by `signal_patterns`), then `route_signal_to_action`, then plugin `prepare_action/3` — `lib/jido/plugin.ex` hooks executed by `lib/jido/agent_server.ex` (06-guides.md:6359-6388, 07-lib.md:7513-7526).
5. `MyAgent.cmd/3` delegates to the strategy `cmd(agent, instructions, ctx)` — `lib/jido/agent.ex` plus `lib/jido/agent/strategy.ex`, `lib/jido/agent/strategy/direct.ex`, `lib/jido/agent/strategy/fsm.ex` (07-lib.md:4450-4494, 07-lib.md:3136-3300). `Direct` runs each `%Instruction{}` via `Jido.Exec.run/1`, injects `:state`/`:agent`/`:agent_server_pid`, merges results, applies effects through `Jido.Agent.StateOps`; FSM validates transitions and emits `%Directive.RunInstruction{}` for runtime execution (07-lib.md:3136-3300).
6. `Jido.Agent.StateOps.apply_result/2` / `apply_state_ops/2` apply maps and `StateOp` structs under `Jido.Agent.StateBudget.check/1` — `lib/jido/agent/state_ops.ex`, `lib/jido/agent/state_op.ex`, `lib/jido/agent/state_budget.ex` (07-lib.md:2702-3130). Over-budget commands become `%Directive.Error{context: :state_size}` (06-guides.md:440-466).
7. `Jido.AgentServer.DirectiveExec` protocol drains the queued directives with runtime context — `lib/jido/agent_server/directive_exec.ex` plus `lib/jido/agent_server/directive_executors.ex` (07-lib.md:4917-4926). Executors cover Emit (via `Jido.Signal.Dispatch.dispatch/2`), Spawn/SpawnAgent, Schedule/Cron (`Jido.Scheduler`), StartSensor/StopSensor (`Jido.Sensor.Runtime`), Stop/StopChild, AdoptChild, RunInstruction, Error (07-lib.md:1352-1491, 07-lib.md:972-1242).
8. Plugin `prepare_emit/2` runs for all emits, then dispatch, then plugin `transform_result/3` on synchronous call return only — `lib/jido/plugin.ex` via `lib/jido/agent_server.ex` (06-guides.md:6359-6388, 07-lib.md:7513-7526).
9. Completion/coordination reads state, not process death: `Jido.Await.completion/3`, `child/3`, `all/3`, `any/3` block event-driven via `AgentServer.await_completion/2` on `status` (`:completed`/`:failed`) — `lib/jido/await.ex` (07-lib.md:7883-7934, 06-guides.md:903-1025). Durable paths use `Jido.Agent.InstanceManager.get/3` and `Jido.Pod.get/3`/`reconcile/2`/`ensure_node/3` — `lib/jido/agent/instance_manager.ex`, `lib/jido/pod/runtime.ex` (07-lib.md:1971-2029, 06-guides.md:6690-6702).

## 6. Key Files

| File | Lines | What It Does |
| --- | --- | --- |
| mix.exs | 438 | Project definition: `Jido.MixProject`, `app: :jido`, `@version "2.3.3"`, `elixir: "~> 1.18"`, OTP app wiring, deps, docs groups (mix.exs:136-150, mix.exs:180-185, mix.exs:205-504) |
| config/config.exs | ~71 | App defaults (`default: Jido.DefaultInstance`, time-zone DB), Logger telemetry metadata (15 keys), dev-only git hooks/git_ops, test import (config/config.exs:3-71) |
| config/test.exs | ~23 | Test logging silence (`:default_handler` false, OTP/SASL off) with `LOG_LEVEL` override (config/test.exs:3-23) |
| lib/jido.ex | truncated in chunk | Supervisor-based instance framework (`use Jido`), `start_agent`, `whereis`, `list_agents`, `stop_agent`, storage/hibernate surface (07-lib.md:20702-20746) |
| lib/jido/agent.ex | truncated in chunk | Immutable agent macro, `cmd/2`/`cmd/3` forms, `set/validate/restore`, state budget, hooks (07-lib.md:4450-4494) |
| lib/jido/agent/directive.ex | truncated in chunk | Typed directive structs plus `Cron`/`CronCancel`, `valid_restart_policies`, constructors (07-lib.md:972-1533) |
| lib/jido/agent_server.ex | truncated in chunk | GenServer runtime: `call/cast/state/whereis`, fixed signal lifecycle, directive queue drain, hierarchy (07-lib.md:7480-7530) |
| lib/jido/agent/strategy.ex + strategy/direct.ex + strategy/fsm.ex | truncated in chunk | Strategy behaviour, sequential Direct executor, pure FSM with `RunInstruction` (07-lib.md:3136-3300) |
| lib/jido/agent/state*.ex (state, state_op, state_ops, state_budget, schema) | truncated in chunk | Deep-merge/validation, StateOp constructors and application, byte budget, plugin schema merge (07-lib.md:2433-3130) |
| lib/jido/plugin.ex + plugin/* | truncated in chunk | Capability composition: spec/manifest/routes/schedules, lifecycle hooks, default-plugin resolution (07-lib.md:11481-12550) |
| lib/jido/sensor.ex + sensor/runtime.ex + sensors/ | truncated in chunk | Ingress behaviour plus runtime GenServer, `{:schedule}/{:emit}` directives, Heartbeat/Bus sensors (07-lib.md:16169-17179) |
| lib/jido/pod/* | truncated in chunk | Durable team topology, `Topology`/`Mutation.Planner`, runtime reconcile/lazy activation, `:__pod__` plugin (07-lib.md:12813-15109) |
| lib/jido/agent/instance_manager.ex | truncated in chunk | Keyed singletons with Registry/DynamicSupervisor, idle hibernate/thaw, `get/lookup/stop/stats` (07-lib.md:1945-2279) |
| lib/jido/{persist.ex, storage*.ex} | truncated in chunk | Hibernate/thaw invariant (journal flush, checkpoint holds thread pointer), ETS/File/Redis adapters (07-lib.md:11114-11161, 07-lib.md:17295-18003) |
| lib/jido/{observe.ex, telemetry.ex, tracing/*} | truncated in chunk | Telemetry spans, tracer behaviour, process-dictionary trace context, correlation keys (07-lib.md:10069-10763, 07-lib.md:20038-20164) |
| lib/jido/{await.ex, scheduler*.ex, runtime_store.ex, discovery.ex} | truncated in chunk | Event-driven await, per-agent cron timers, per-instance ETS coordination store, `:persistent_term` catalog (07-lib.md:7883-8597, 07-lib.md:15330-15863) |
| guides/ (34 files, e.g. agents, actions, signals, directives, strategies, runtime, pods, storage, testing) | large, some truncated | Usage walkthroughs and contracts; truncation noted per guide, contents below cuts not claimed (06-guides.md:515-526) |
| test/ (AGENTS.md, support/, examples/, jido/) | large | Testing contract, isolated-instance helpers, fixtures, runnable examples, unit coverage (08-test.md:9-75) |
| .spec/ (specs/*.spec.md, decisions/, state.json) | large, state.json truncated at chunk line 1663 | Spec-led current-truth subjects, ADRs, generated verification index (04-spec.md:50-89) |
| AGENTS.md / usage-rules.md | 47 / 37 | Contributor and usage contracts: pure `cmd/2`, directives-only effects, Zoi-first, test/QA gates (AGENTS.md:87-130, usage-rules.md:538-571) |

## 7. Dependencies

| Package | Version constraint | Purpose |
| --- | --- | --- |
| elixir (toolchain) | `"~> 1.18"` | Language baseline (mix.exs:149); OTP `27+` release QA baseline (AGENTS.md:91-92) |
| {:jido_action, ...} | `"~> 2.3"` | Composable validated actions with AI tool integration (mix.exs:526-527, 01-overview.md:78) |
| {:jido_signal, ...} | `"~> 2.3"` | CloudEvents-based message envelope and routing/pubsub utilities (mix.exs:526-527, 01-overview.md:79) |
| Additional mix.exs deps | unknown (list cut in chunk after ecosystem entries) | Not claimed; chunk truncates with 1302 further characters at mix.exs:530 (09-top-level-files.md:204-208) |
| {:git_ops, ...} (dev-only) | exact constraint not visible in chunk | Version bump plus CHANGELOG from conventional commits; dev-only (`MIX_ENV=dev`, `config_env() == :dev` guard) (config/config.exs:30-56, 02-agents.md:31-42) |
| {:git_hooks, ...} (dev-only) | exact constraint not visible in chunk | `commit_msg` hook running `mix git_ops.check_message` (config/config.exs:39-48) |
| Doctor / ExCoveralls / Credo / Dialyzer (tooling, via aliases) | exact constraints not visible in chunk | 100% doc/spec coverage gate (`.doctor.exs:18-28`), coverage threshold 80 (mix.exs:165-170), quality gate `format/compile/credo/dialyzer` (AGENTS.md:98) |

## 8. CLI / Usage Surface

No standalone binary; the surface is Mix tasks plus Elixir API under a Jido instance module (`use Jido, otp_app: :my_app`, added to supervision tree as `children = [MyApp.Jido]`) (01-overview.md:187-209, 06-guides.md:3664-3682).

Entry points:

- `mix igniter.install jido` — adds dep, creates `MyApp.Jido`, writes `config/config.exs`, adds to supervision tree; with `--example` generates an example agent (01-overview.md:147-165).
- `mix jido.gen.agent MyApp.Agents.Coordinator [--plugins=...]`, `mix jido.gen.plugin`, `mix jido.gen.sensor`, `mix jido.install` (Igniter-gated generators) (07-lib.md:21087-21294).
- `mix test`, `mix test test/path/to/file_test.exs`, `mix test --cover`, `mix test --include example` (test/AGENTS.md via 08-test.md:19-23); full suite `mix test --include flaky`, quality `mix q` / `mix quality`, docs `mix docs` (AGENTS.md:95-99).
- `mix spec.prime --base HEAD`, `mix spec.next [--bugfix]`, `mix spec.check --base ...`, `mix spec.status`, `mix spec.validate [--debug]`, `mix spec.index` (spec-led workflow) (04-spec.md:32-38).
- `mix git_ops.release --dry-run | --yes [--new-version X.Y.Z]`, `mix hex.publish --dry-run | --yes`, `mix git_ops.check_message`, `mix quality` (release pre-flight) (02-agents.md:31-42, 02-agents.md:77-91).
- `gh workflow run release.yml [-f dry_run=true|hex_dry_run=true|skip_tests=true]`, `gh run list/watch/view` (automated release) (02-agents.md:58-66).
- Runtime API: `MyApp.Jido.start_agent/2`, `stop_agent/1`, `whereis/1`, `list_agents/0`, `agent_count/0`, `config/0`, `hibernate/1`, `thaw/2`, `debug(:on|:verbose|:off)`, `recent/2`; `Jido.AgentServer.call/cast/state`; `Jido.await/await_child/await_all/await_any/cancel`; `Jido.Pod.get/reconcile/ensure_node/mutate`; `Jido.Discovery.*`; `Jido.Agent.WorkerPool.call/cast/with_agent/checkout/checkin/status` (06-guides.md:1397-1424, 06-guides.md:903-1025, 06-guides.md:6882-6980, 06-guides.md:10041-10122).

Env vars:

| Var | Default | Effect |
| --- | --- | --- |
| `LOG_LEVEL` | `"debug"` | Test logger level (`System.get_env("LOG_LEVEL", "debug")`) (config/test.exs:15) |
| `GITHUB_TOKEN` | none | Auth for automated release workflow (02-agents.md:106) |
| `HEX_API_KEY` | none (secret `HEX_API_KEY`) | Hex publish auth passed to shared release workflow (`.github/workflows/release.yml:50-62`, 02-agents.md:106) |

Config (`config/config.exs`, `config :my_app, MyApp.Jido`):

| Key | Example | Purpose |
| --- | --- | --- |
| `:jido, default` | `Jido.DefaultInstance` | Default instance when none specified (config/config.exs:3) |
| `:jido, :time_zone_database` | `TimeZoneInfo.TimeZoneDatabase` | Scheduler time-zone DB (config/config.exs:6) |
| `:logger, :default_formatter` | format `"[$level] $message $metadata\n"` plus 15 `:agent_id`/`:trace_id`/etc. keys | Structured telemetry logging (config/config.exs:10-28) |
| `MyApp.Jido, :max_tasks` | `1000` | `Task.Supervisor` concurrency cap (01-overview.md:196-198, 06-guides.md:1330-1335) |
| `MyApp.Jido, :agent_pools` | `[]` e.g. `{:fast_search, SearchAgent, size: 8, max_overflow: 4}` | Pre-configured worker pools; `:size` default 5, `:max_overflow` 0, `:strategy` `:lifo\|:fifo` (06-guides.md:1430-1448, 06-guides.md:10027-10034) |
| `MyApp.Jido, :telemetry/:observability/:debug` | `log_level`, `log_args :keys_only\|:full\|:none`, `slow_signal_threshold_ms`, `debug_max_events: 500` | Per-instance observability tuning, inherited from global `config :jido` when absent (06-guides.md:1337-1371, 07-lib.md:8304-8331) |
| `MyApp.Jido, :storage` | `{Jido.Storage.File, path: "priv/jido/storage"}` / `{Jido.Storage.ETS, table: ...}` | Durable checkpoint/journal backend (06-guides.md:9040-9055, 07-lib.md:17304-17307) |

## 9. Extensibility Points

- New domain behavior: author a `Jido.Action` module (`use Jido.Action`, `schema`, `run(params, context)`) and wire it in agent `signal_routes`; agents orchestrate state plus directive emission (06-guides.md:25-60, usage-rules.md:550-553).
- New effect type: define a custom directive struct and implement the `Jido.AgentServer.DirectiveExec` protocol executor; agents only emit, AgentServer interprets (07-lib.md:1248-1306, 07-lib.md:4917-4926).
- Non-sequential control flow: implement a custom `Jido.Agent.Strategy` (`cmd(agent, instructions, ctx)`, optional `init/tick/snapshot/action_spec/signal_routes`) with state in `agent.state.__strategy__` via `Strategy.State` helpers; prefer Direct/FSM/hooks/plugins first (06-guides.md:1891-2020, 06-guides.md:2059-2076).
- Reusable capability: author a `Jido.Plugin` (`name`, `state_key`, `actions`, `schema`, `signal_routes`, hooks `mount/handle_signal/prepare_signal/prepare_action/prepare_emit/transform_result/child_spec`); override defaults per agent via `default_plugins: false|%{key => false|Module|{Module, config}}` (06-guides.md:6285-6531, 07-lib.md:904-966).
- External ingress: author a `Jido.Sensor` (`init/handle_event/terminate`) and start it owned via `Directive.start_sensor(tag, Module)` or standalone via `Sensor.Runtime.start_link` (06-guides.md:7957-8079).
- Durable group shape: define a `Jido.Pod` (`use Jido.Pod`, `topology` with `:eager`/`:lazy` nodes, `:depends_on`/`:owns` links) and mutate live membership via `Mutation.add_node/remove_node` (06-guides.md:6642-6980).
- Error handling: configure `AgentServer` `ErrorPolicy` (`:log_only`, `:stop_on_error`, `{:max_errors, n}`, `{:emit_signal, cfg}`, `fun/2`) and map domain failures into the six-type `Jido.Error` taxonomy (06-guides.md:3039-3136).
- Component catalog: expose `__action_metadata__/0`, `__sensor_metadata__/0`, `__agent_metadata__/0`, `__plugin_metadata__/0` via the `use` macros for `Jido.Discovery` indexing (06-guides.md:2577-2582).
- Project scaffolding: extend `Jido.Igniter.Helpers`/`Templates` and `mix jido.gen.*` generators (07-lib.md:7838-9389).

## 10. Limitations and Gotchas

- **At-most-once timers with no catch-up:** declarative, `Schedule` (via `Process.send_after`), and `Cron` jobs are process-lifetime timers; `Schedule` is always in-memory and lost on crash, `Cron` is process-local unless write-through `Persist` via `InstanceManager` plus storage is enabled, and missed runs never catch up — use dedupe keys, last-run timestamps, or external Oban/Quantum for exactly-once needs (06-guides.md:7581-7836).
- **`emit_to_parent` is strict and orphan-sensitive:** it works only while `agent.state.__parent__` is present and returns `nil` standalone or after orphaning; after `:stop`/`:continue`/`:emit_orphan` transitions use `__orphaned_from__` or the `jido.agent.orphaned` signal instead of assuming delivery (06-guides.md:2486-2498, 06-guides.md:5627-5668).
- **StateOp path semantics surprise:** result-list updates deep-merge but lists are replaced not concatenated, `SetPath` overwrites non-map intermediates, `DeletePath` via `pop_in/2` is a no-op on missing intermediates, ops apply in order, and validation runs after ops — order and shape must be deliberate (06-guides.md:8902-8962, 06-guides.md:8706-8816).
- **Sensors have no built-in backpressure:** rate-limiting, dedupe, and batching must be implemented in sensor logic; owned sensors default to `link?: false` with owner monitoring, and `link?: true` is reserved for fail-fast inputs (06-guides.md:2469-2484, 06-guides.md:8299-8351).
- **Pooled agents are long-lived:** `WorkerPool` checkouts reuse processes, so per-request isolation must be designed via signals rather than residual state; checkout exhaustion surfaces as poolboy `{:noproc, _}` timeouts governed by `:size`/`:max_overflow`/`:timeout` sizing (06-guides.md:1468-1470, 06-guides.md:10161-10218).
- **Docs and specs are load-bearing:** `.doctor.exs` demands 100% doc/spec coverage (`.doctor.exs:18-28`), `CHANGELOG.md` must not be hand-edited (auto-generated by `git_ops` from conventional commits) (`.github/PULL_REQUEST_TEMPLATE.md:30-36, AGENTS.md:121-123), and several chunk sources are truncated so behavior below the cuts (lib internals, `mix.exs` deps tail, `state.json` past `state_ops_internal_mutation`) is not claimed (07-lib.md:1605-21081, 09-top-level-files.md:208, 04-spec.md:88).

## 11. How It Compares to Alternatives

- **Raw OTP GenServer/Supervisors:** raw primitives leave message shapes, effect placement, child tracking, and completion semantics ad-hoc; Jido standardizes them as Signals, Directives, logical parent-child hierarchy, and state-based (`status`/`last_answer`) completion on top of GenServer (01-overview.md:89-99, 06-guides.md:7363-7383).
- **Ash (`ash_jido` integration):** Ash is a declarative resource framework whose actions can generate `Jido.Action` modules at compile time (`ash ~> 3.12`, `ash_jido ~> 0.1`); Jido consumes those actions as its execution/coordination layer rather than competing with resource modeling (06-guides.md:6589-6858).
- **Phoenix PubSub/LiveView:** Phoenix provides transport and presence (controllers call `whereis/start_agent` plus `AgentServer.call/cast/state`, broadcasts via `Directive.emit(signal, {:pubsub, ...})`); Jido provides the stateful agent lifecycle behind that transport (06-guides.md:5825-6053).
- **Oban/Quantum (scheduling):** Oban/Quantum provide durable exactly-once job execution; Jido's built-in `Schedule`/`Cron`/declarative schedules are lightweight process-lifetime timers recommended to defer to Oban/Quantum when durability guarantees matter (06-guides.md:7725-7836).

Positioning: Jido is the OTP-native stateful coordination layer — pure `cmd/2` decisions plus runtime-executed directives with supervision, hierarchy, pods, partitions, and storage — delegating model calls to `jido_ai`/`req_llm`, resource modeling to Ash, delivery to Phoenix PubSub, and durable jobs to Oban/Quantum where those guarantees are required.

## Appendix: Selected Code Snippets

1. Minimal agent plus `cmd/2` (01-overview.md:51-61):

```elixir
defmodule MyAgent do
  use Jido.Agent,
    name: "my_agent",
    description: "My custom agent",
    schema: [
      count: [type: :integer, default: 0]
    ]
end

{agent, directives} = MyAgent.cmd(agent, action)
```

2. Action returning state plus a runtime-owned emit (06-guides.md:25-60):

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

3. AgentServer round-trip plus registry (01-overview.md:282-297):

```elixir
{:ok, pid} = MyApp.Jido.start_agent(MyApp.CounterAgent, id: "counter-1")

{:ok, agent} = Jido.AgentServer.call(pid, Jido.Signal.new!("increment", %{amount: 10}, source: "/user"))

pid = MyApp.Jido.whereis("counter-1")

agents = MyApp.Jido.list_agents()
```

4. App defaults plus test logging silence (config/config.exs:3-6, config/test.exs:15-23):

```elixir
config :jido, default: Jido.DefaultInstance
config :jido, :time_zone_database, TimeZoneInfo.TimeZoneDatabase
```

```elixir
log_level = System.get_env("LOG_LEVEL", "debug") |> String.to_existing_atom()

config :logger,
  level: log_level,
  handle_otp_reports: false,
  handle_sasl_reports: false

config :logger, :default_handler, false
```
