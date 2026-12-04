[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Test
**In one sentence:** The `test/` tree provides the testing contract, shared fixtures, runnable behavior examples, and unit coverage for agents, AgentServer runtime behavior, and multi-agent flows.
## Key points
- `test/AGENTS.md` states the intent as stable reusable testing patterns for pure agents, AgentServer runtime behavior, and multi-agent flows, with `mix test`, single-file, `--cover`, and `--include example` commands (08-test.md:9-23).
- `JidoTest.Case` gives each test an isolated Jido instance exposing `jido` and `jido_pid` context plus `unique_id/1`, `signal/3`, and `start_server/3` helpers (08-test.md:24-28, 08-test.md:38542-38576).
- `JidoTest.Eventually` replaces `Process.sleep/1` polling with `eventually`, `assert_eventually`, and `eventually_state` with default timeout 500ms and interval 5ms (08-test.md:26, 08-test.md:38345-38364).
- Canonical fixtures are `JidoTest.TestAgents` and `JidoTest.TestActions` for behavior-level tests, plus `JidoTest.Support.TestTracer` for lightweight span capture (08-test.md:27-28, 08-test.md:39292-39514, 08-test.md:39730-39757).
- `test/test_helper.exs` starts ExUnit and excludes `:skip`, `:flaky`, and `:example` tags by default, so examples run only with `mix test --include example` (08-test.md:39768-39769).
- High-value coverage named in the guide is `cmd/2` immutability and directive emission, AgentServer signal routing and directive execution, parent-child lifecycle (`SpawnAgent`, `StopChild`), state synchronization, and StateOp behavior (`SetState`, `ReplaceState`, `DeleteKeys`, `SetPath`, `DeletePath`) (08-test.md:36-40).
- Standards prefer behavior assertions over implementation/log assertions, deterministic single-behavior tests, and unique IDs to avoid cross-talk (08-test.md:30-34).
---
## Test guide (`test/AGENTS.md`)
Verbatim intent and baseline (08-test.md:9-16):
> Provide stable, reusable testing patterns for pure agents, AgentServer runtime behavior, and multi-agent flows.
- Elixir `~> 1.18`, OTP `27+` release QA baseline.

Commands, verbatim (08-test.md:19-23):
- `mix test`
- `mix test test/path/to/file_test.exs`
- `mix test --cover`
- `mix test --include example`

| Support module | Role in chunk |
| --- | --- |
| `JidoTest.Case` | Isolated Jido instance per test, `jido`/`jido_pid` context (08-test.md:25) |
| `JidoTest.Eventually` | Polling helpers/macros `eventually`, `assert_eventually`, `eventually_state` (08-test.md:26) |
| `JidoTest.Support.TestTracer` | Lightweight span capture for runtime assertions (08-test.md:27) |
| `JidoTest.TestAgents`, `JidoTest.TestActions` | Canonical fixtures for behavior-level tests (08-test.md:28) |

## Shared support (`test/support/`, `test/test_helper.exs`)
`test/support/jido_case.ex` (08-test.md:38539): `use JidoTest.Case, async: true`, then `%{jido: jido}` context; exact helpers `unique_id(prefix \\ "test")` (08-test.md:38623-38625), `signal(type, data \\ %{}, opts \\ [])` with default `source: "/test"` (08-test.md:38636-38639), and `start_server(context, agent, opts \\ [])` which defaults `:jido` from context and generates `:id` via `unique_id()` with on-exit `GenServer.stop` cleanup (08-test.md:38656-38672). Setup starts `Jido.start_link(name: jido_name)` per test (08-test.md:38674-38681).

`test/support/eventually.ex` (08-test.md:38342): exact parameter names `:timeout` (default `500`) and `:interval` (default `5`) (08-test.md:38363-38372); `eventually_state(pid, fun, opts \\ [])` polls `Jido.AgentServer.state(pid)` until `fun.(state)` is truthy (08-test.md:38410-38422); macros `assert_eventually(expr, opts \\ [])` and `refute_eventually(expr, opts \\ [])` (08-test.md:38432-38447).

Other helpers present in full in the chunk:
- `test/support/fsm_runtime_helper.ex` with `run_cmd(agent_module, agent, action)` and `run_directives(agent_module, agent, directives)`, draining `Directive.RunInstruction` via `DirectiveExec.exec` (08-test.md:38470-38536).
- `test/support/signal_collector.ex`: `start_link`, `get_signals(pid)`, `clear(pid)`, handling `{:signal, signal}` messages (08-test.md:38890-38914).
- `test/support/scheduler_integration_harness.ex`: `TickAction`, `RegisterCronAction`, `CancelCronAction`, `CronAgent`, `ScheduledCronAgent` with `schedules: [{"* * * * * * *", "cron.tick", job_id: :scheduled_heartbeat}]`, plus `start_cron_agent`, `register_cron`, `cancel_cron`, `wait_for_job`, `wait_for_tick_count` (08-test.md:38685-38887).
- `test/support/storage_checkpoint_conformance.ex` (checkpoint-only contract: missing-get `:not_found`, put/get round-trip, overwrite) and `test/support/storage_thread_conformance.ex` (08-test.md:38916, 08-test.md:39037).
- `test/support/test_tracer.ex`: `span_start(event_prefix, metadata)`, `span_stop(ref, measurements)`, `span_exception(ref, kind, reason, stacktrace)` (08-test.md:39730-39757).
- `test/support/failing_time_zone_database.ex` returning `{:error, :time_zone_not_found}` for cron/timezone failure paths (08-test.md:38451-38468).

## Canonical fixtures (`test_actions.ex`, `test_agents.ex`)
`JidoTest.TestActions` includes `BasicAction` (`value: [type: :integer, required: true]`), `Add` (`amount` default `1`), `EmitAction` returning `Directive.emit(signal)`, `MultiEffectAction` returning emit plus `Directive.schedule(1000, :check)`, StateOp actions (`SetStateAction`, `ReplaceStateAction`, `DeleteKeysAction`, `SetPathAction`, `DeletePathAction`), and `IncrementAction`/`DecrementAction`/`RecordAction`/`SlowAction`/`FailingAction` (08-test.md:39315-39514). Verbatim example (08-test.md:39396-39399):
```elixir
def run(_params, _context) do
  {:ok, %{primary: "result"}, %StateOp.SetState{attrs: %{extra: "state"}}}
end
```
`JidoTest.TestAgents` includes `Minimal` (empty routes), `Counter` (routes `increment`/`decrement`/`record`/`slow`/`fail`), `Basic`, `Hook` (with `on_after_cmd`), strategy fixtures (`CountingStrategy`, `InitDirectiveStrategy`, `CustomStrategy`, `StrategyWithOpts`, `ZoiSchema`), and plugin-route agents (08-test.md:39530-39724).

## Runnable examples (`test/examples/`)
Excluded from default runs; executed with `mix test --include example` (08-test.md:39769). Fully visible in the chunk:
- `basics/counter_agent_test.exs`: `CounterAgent.cmd(agent, {IncrementAction, %{amount: 5}})` returns updated immutable agent with `directives == []` and the original agent unchanged (08-test.md:152-161); list-of-actions chaining (08-test.md:181-193).
- `basics/state_ops_test.exs`: `SetState` deep-merges, `ReplaceState` overwrites wholesale, `DeleteKeys` removes top-level keys idempotently, `SetPath`/`DeletePath` handle nested paths, and `ComboAction` returns a result map plus a StateOp list (08-test.md:620-630, 08-test.md:708-721).
- `basics/error_handling_test.exs` (head visible): `{:error, reason}` from `run/2` produces `%Directive.Error{}`; `Jido.Error.validation_error/2` and `execution_error/2`; bounded-retry and recovery patterns (08-test.md:239-259, 08-test.md:265-299).
- `fsm/fsm_agent_test.exs` and `fsm/fsm_strategy_guide_test.exs`: FSM strategy with `strategy: Jido.Agent.Strategy.FSM`, options `:initial_state`, `:transitions`, `:auto_transition`, and `FSM.snapshot/2` returning `status`/`done?`/`details` with `processed_count` and `fsm_state` (08-test.md:900-905, 08-test.md:1026-1044, 08-test.md:1278-1286).
- `observability/`: `domain_event_observability_test.exs` (`Observe.emit_event/3`, `EventContract.validate_event`, terminal states `completed/failed/cancelled/rejected`) (08-test.md:1350-1359); `observability_test.exs` (`with_span/3`, `start_span/2`/`finish_span/2`, exception spans, `debug_events: :off/:all` gating, trace correlation) (08-test.md:1561-1568, 08-test.md:1849-1884); `sensor_demo_test.exs` (sensor signals via `signal_routes/1`, `RandomQuoteSensor` bounded by `max_emits`, webhook injection) (08-test.md:1935-1944, 08-test.md:2059-2066); `tracing_test.exs` (`trace_id`/`span_id`/`parent_span_id`/`causation_id`, `Trace.new_root/child_of/put/get`) (08-test.md:2326-2330, 08-test.md:2588-2609).
- `persistence/`: `checkpoint_restore_test.exs` (`on_checkpoint/2` returning `:keep`/`:drop`/`{:externalize, key, pointer}`, `on_restore/2`, thread externalized as `%{id, rev}`) (08-test.md:2619-2626, 08-test.md:2647-2670); `default_plugins_persistence_test.exs` (Thread/Identity/Memory survive hibernate/thaw) (08-test.md:2786-2796); `persistence_storage_test.exs` (`Persist.hibernate/thaw` round-trip on ETS, `{:error, :not_found}` for missing agents) (08-test.md:2953-2962, 08-test.md:3016-3021).
- `plugins/`: override/replace/disable default plugins via `default_plugins: %{__thread__: CustomThreadPlugin | {CustomThreadPlugin, config} | false}` or `default_plugins: false` (08-test.md:3116-3124, 08-test.md:3172-3206); identity/memory/thread/plugin-basics/phase-hooks examples listed at (08-test.md:3272, 08-test.md:3472, 08-test.md:3683, 08-test.md:3859, 08-test.md:4183).
- `runtime/` and `signals/`: hierarchical/parent-child/spawn/schedule/pod-partition examples plus context-aware routing and emit-directive examples, listed at (08-test.md:4418, 08-test.md:4801, 08-test.md:4939, 08-test.md:5153, 08-test.md:5493, 08-test.md:5851, 08-test.md:6240, 08-test.md:6384, 08-test.md:6682, 08-test.md:7038, 08-test.md:7404, 08-test.md:7765, 08-test.md:8019, 08-test.md:8357).

## Unit coverage (`test/jido/`)
Headers present in the chunk, grouped by area:
- Actions/server primitives: `actions/control_test.exs`, `actions/lifecycle_test.exs`, `actions/scheduling_test.exs`, `actions/status_test.exs` (08-test.md:8577, 08-test.md:8694, 08-test.md:8871, 08-test.md:8977).
- Agent core: `agent/agent_test.exs`, `agent/default_plugins_test.exs`, directive/cron/identity/schema/signal-handling/state/state-op/strategy files (08-test.md:9052, 08-test.md:9421, 08-test.md:9670, 08-test.md:9784, 08-test.md:9941, 08-test.md:10274-10810, 08-test.md:10904, 08-test.md:11329-13216, 08-test.md:13356-14249).
- `agent_plugin_integration_test.exs`, `agent_pool_test.exs` (08-test.md:14249, 08-test.md:14654).
- `agent_server/` (signal routing, directive exec, hierarchy, options, parent refs, plugin hooks, telemetry, trace propagation, stop-child, strategy init, status): files listed at (08-test.md:14982, 08-test.md:15392, 08-test.md:15451, 08-test.md:15836, 08-test.md:15941, 08-test.md:16347, 08-test.md:16487, 08-test.md:16911, 08-test.md:17152, 08-test.md:17563, 08-test.md:17887, 08-test.md:17998, 08-test.md:18234, 08-test.md:18681, 08-test.md:18878, 08-test.md:19265, 08-test.md:19668, 08-test.md:19847, 08-test.md:20000, 08-test.md:20408, 08-test.md:20587, 08-test.md:20725, 08-test.md:21108, 08-test.md:21150, 08-test.md:21340, 08-test.md:21729).
- Cross-cutting: await, config/defaults, debug, discovery, docs-examples, error, id, instance, integration (hibernate/thaw, scheduler), jido entrypoint, memory, observe, persist, plugin, pod, runtime-store, scheduler, sensor, storage (ETS/file/redis/normalization), supervisor, telemetry, thread, tracing, util (08-test.md:21924, 08-test.md:22610, 08-test.md:22646, 08-test.md:22776, 08-test.md:22990, 08-test.md:23300, 08-test.md:23355, 08-test.md:23489, 08-test.md:23853, 08-test.md:24202, 08-test.md:24325, 08-test.md:24357, 08-test.md:24732, 08-test.md:25077, 08-test.md:25483, 08-test.md:25803, 08-test.md:26005, 08-test.md:26432, 08-test.md:26510, 08-test.md:26648, 08-test.md:26744, 08-test.md:27104, 08-test.md:27189, 08-test.md:27568, 08-test.md:27969, 08-test.md:28052, 08-test.md:28527, 08-test.md:28926-31635, 08-test.md:31635-36014, 08-test.md:36072-38149).

## Truncated files (not guessed)
The chunk embeds only excerpts for these files; their bodies beyond the shown head were cut, so contents beyond the headers are not claimed here: `error_handling_test.exs` (08-test.md:615), `hierarchical_agents_test.exs` (08-test.md:4798), `orphan_lifecycle_test.exs` (08-test.md:5848), `parent_child_test.exs` (08-test.md:6237), `spawn_agent_test.exs` (08-test.md:7762), `agent_test.exs` (08-test.md:9418), `instance_manager_test.exs` (08-test.md:11326), `schema_coverage_test.exs` (08-test.md:12016), `strategy_fsm_test.exs` (08-test.md:13777), `agent_plugin_integration_test.exs` (08-test.md:14651), `agent_server_coverage_test.exs` (08-test.md:15389), `agent_server_test.exs` (08-test.md:15833), `cron_integration_test.exs` (08-test.md:16344), `directive_exec_test.exs` (08-test.md:16908), `hierarchy_test.exs` (08-test.md:17560), `plugin_prepare_hooks_test.exs` (08-test.md:18678), `plugin_signal_phase_test.exs` (08-test.md:19262), `plugin_subscriptions_test.exs` (08-test.md:19665), `signal_router_test.exs` (08-test.md:20405), `telemetry_test.exs` (AgentServer) (08-test.md:21726), `await_coverage_test.exs` (08-test.md:22329), `error_coverage_test.exs` (08-test.md:23850), `error_test.exs` (08-test.md:24199), `hibernate_thaw_test.exs` (08-test.md:25074), `scheduler_durability_integration_test.exs` (08-test.md:25480), `memory/agent_test.exs` (08-test.md:26429), `observe_coverage_test.exs` (08-test.md:27565), `observe_test.exs` (08-test.md:27966), `tracer_scope_contract_test.exs` (08-test.md:28524), `persist_test.exs` (08-test.md:28527), `plugin_lifecycle_test.exs` (08-test.md:29923), `plugin_test.exs` (08-test.md:30482), `mutation_runtime_test.exs` (08-test.md:31777), `pod/runtime_test.exs` (08-test.md:32183), `pod/telemetry_test.exs` (08-test.md:32572), `pod_test.exs` (08-test.md:33195), `sensor/runtime_test.exs` (08-test.md:34001), `storage/ets_test.exs` (08-test.md:34846), `storage/file_test.exs` (08-test.md:35190), `storage/redis_test.exs` (08-test.md:35564), and AgentServer-adjacent `telemetry_test.exs` (08-test.md:36072).

**Covers:** `test/AGENTS.md`, `test/test_helper.exs`, `test/support/` (eventually, jido_case, fsm_runtime_helper, scheduler_integration_harness, signal_collector, storage conformance, test_actions, test_agents, test_tracer, failing_time_zone_database), `test/examples/` (basics, fsm, observability, persistence, plugins, runtime, signals), and `test/jido/` unit/integration coverage as given in `chunks/08-test.md`
