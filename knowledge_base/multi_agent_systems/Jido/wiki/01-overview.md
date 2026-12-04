[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Jido is an autonomous agent framework for Elixir, built for workflows and multi-agent systems, where agents hold state and implement `cmd/2` with supervision and fault tolerance built in.
## Key points
- Jido is defined as an autonomous agent framework for Elixir for workflows and multi-agent systems, where agents are defined and connected to actions, signals, and directives and run with supervision and fault tolerance (01-overview.md:17, 01-overview.md:20-21).
- The core pattern is Agents hold state and implement `cmd/2`, Actions do work and transform state, Signals route events, and Directives describe effects for the runtime to execute (01-overview.md:33-36).
- The purity boundary keeps agent decision logic and state transitions explicit: actions may be pure or effectful, and directives are for effects the runtime should own (01-overview.md:38-40).
- AI is optional: the core package provides agent architecture and runtime while companion packages such as `jido_ai` add model integration (01-overview.md:45-46).
- The fundamental operation `{agent, directives} = MyAgent.cmd(agent, action)` returns a complete agent with no separate apply-directives step, and directives never modify agent state (01-overview.md:60, 01-overview.md:310-313).
- Jido is a formalized agent pattern built on GenServer, not a better GenServer: it standardizes signals, actions, directives, parent/child hierarchy, and state-based completion versus ad-hoc OTP (01-overview.md:89-99).
- Production deployment uses GenServer-based AgentServer with parent-child hierarchies, signal routing with configurable strategies, and instance-scoped supervision plus logical partitions for multi-tenancy (01-overview.md:118-122).
---
## Core definition
Jido positions itself as ordinary Elixir and OTP software (01-overview.md:31):
> **Jido is an autonomous agent framework for Elixir, built for workflows and multi-agent systems.** (01-overview.md:17)

> Define agents, connect them to actions, signals, and directives, and run them with supervision and fault tolerance built in. (01-overview.md:20-21)

Use Jido when software needs to inspect context, choose among multiple steps, coordinate with other agents, and keep running reliably over time (01-overview.md:42-43).

Minimal core shape, verbatim (01-overview.md:51-61):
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

Side-effect rule of thumb (01-overview.md:63-66, 01-overview.md:319-322):
- If an action needs a result back immediately to continue reasoning or update state, it may perform that work itself.
- If the workflow has already decided on an outbound effect and wants the runtime or integration layer to own delivery, return a directive.

## Ecosystem
Jido is the core package of the Jido ecosystem, built around the core Jido Agent behavior with opt-in packages (01-overview.md:73):

| Package | Description |
| --- | --- |
| [req_llm](https://github.com/agentjido/req_llm) | HTTP client for LLM APIs (01-overview.md:77) |
| [jido_action](https://github.com/agentjido/jido_action) | Composable, validated actions with AI tool integration (01-overview.md:78) |
| [jido_signal](https://github.com/agentjido/jido_signal) | CloudEvents-based message envelope and supporting utilities for routing and pub/sub messaging (01-overview.md:79) |
| [jido](https://github.com/agentjido/jido) | Core agent framework with state management, directives, and runtime (01-overview.md:80) |
| [jido_ai](https://github.com/agentjido/jido_ai) | AI/LLM integration for agents (01-overview.md:81) |

## Why Jido vs raw OTP
OTP primitives are excellent but building multiple cooperating agents with raw GenServer forces reinvention (01-overview.md:89):

| Raw OTP | Jido Formalizes |
| --- | --- |
| Ad-hoc message shapes per GenServer | Signals as standard envelope (01-overview.md:93) |
| Business logic mixed in callbacks | Actions as reusable command pattern (01-overview.md:94) |
| Implicit effects scattered in code | Directives as typed effect descriptions (01-overview.md:95) |
| Custom child tracking per server | Built-in parent/child hierarchy (01-overview.md:96) |
| Process exit = completion | State-based completion semantics (01-overview.md:97) |

> Jido isn't "better GenServer" - it's a formalized agent pattern built *on* GenServer. (01-overview.md:99)

Architecture pillars stated in the chunk (01-overview.md:103-144):
- Immutable Agent Architecture: functional state model inspired by Elm/Redux; `cmd/2` takes actions in and returns updated agent plus directives; schema-validated state with NimbleOptions or Zoi (01-overview.md:103-106).
- Directive-Based Effects: actions transform state and may perform required work; directives describe runtime-owned external effects; built-ins are Emit, Spawn, SpawnAgent, StopChild, StartSensor, StopSensor, Schedule, Stop; protocol-based extensibility for custom directives (01-overview.md:110-114).
- OTP Runtime Integration: GenServer-based AgentServer; parent-child hierarchies with lifecycle management; signal routing with configurable strategies; instance-scoped supervision plus logical partitions for multi-tenant deployments (01-overview.md:118-122).
- Composable Plugins: reusable capability modules; state isolation per plugin with automatic schema merging; lifecycle hooks for initialization and signal handling (01-overview.md:126-129).
- Execution Strategies: direct execution for simple workflows; FSM strategy for state-driven workflows; extensible strategy protocol (01-overview.md:133-136).
- Multi-Agent Orchestration: configurable strategies; plan-based orchestration; durable groups with named topology, hierarchical runtime ownership, nested pod nodes, and partition-safe tenancy boundaries (01-overview.md:140-143).

## Installation
Using Igniter, recommended (01-overview.md:147-153):
```bash
mix igniter.install jido
```
This automatically adds the dependency, creates a `MyApp.Jido` instance module via `use Jido, otp_app: :my_app`, creates configuration in `config/config.exs`, and adds `MyApp.Jido` to the supervision tree (01-overview.md:155-159). Example agent generator (01-overview.md:161-165):
```bash
mix igniter.install jido --example
```

Manual installation (01-overview.md:169-179):
```elixir
def deps do
  [
    {:jido, "~> 2.0"}
  ]
end
```
Instance module, verbatim (01-overview.md:187-190):
```elixir
defmodule MyApp.Jido do
  use Jido, otp_app: :my_app
end
```
Config, verbatim (01-overview.md:196-198):
```elixir
config :my_app, MyApp.Jido,
  max_tasks: 1000,
  agent_pools: []
```
| Config key | Value in chunk |
| --- | --- |
| `max_tasks` | `1000` (01-overview.md:197) |
| `agent_pools` | `[]` (01-overview.md:198) |

Supervision tree, verbatim (01-overview.md:205-209):
```elixir
children = [
  MyApp.Jido
]

Supervisor.start_link(children, strategy: :one_for_one)
```

## Quickstart: agent, action, cmd, server
1. Define an Agent, verbatim (01-overview.md:217-227):
```elixir
defmodule MyApp.CounterAgent do
  use Jido.Agent,
    name: "counter",
    description: "A simple counter agent",
    schema: [
      count: [type: :integer, default: 0]
    ],
    signal_routes: [
      {"increment", MyApp.Actions.Increment}
    ]
end
```
Exact parameter names: `name`, `description`, `schema`, `signal_routes` (01-overview.md:218-226).

2. Define an Action, verbatim (01-overview.md:235-247):
```elixir
defmodule MyApp.Actions.Increment do
  use Jido.Action,
    name: "increment",
    description: "Increments the counter by a given amount",
    schema: [
      amount: [type: :integer, default: 1]
    ]

  def run(params, context) do
    current = context.state[:count] || 0
    {:ok, %{count: current + params.amount}}
  end
end
```
Exact parameter names: `name`, `description`, `schema`, `run(params, context)`, `params.amount`, `context.state` (01-overview.md:236-246).

3. Execute Commands, verbatim (01-overview.md:258-271):
```elixir
agent = MyApp.CounterAgent.new()

{agent, directives} = MyApp.CounterAgent.cmd(agent, {MyApp.Actions.Increment, %{amount: 5}})

agent.state.count

# => 5
```

4. Run with AgentServer, verbatim (01-overview.md:282-297):
```elixir
{:ok, pid} = MyApp.Jido.start_agent(MyApp.CounterAgent, id: "counter-1")

{:ok, agent} = Jido.AgentServer.call(pid, Jido.Signal.new!("increment", %{amount: 10}, source: "/user"))

pid = MyApp.Jido.whereis("counter-1")

agents = MyApp.Jido.list_agents()
```
Signal types must be declared in `signal_routes` (01-overview.md:286).

## The `cmd/2` contract
Fundamental operation, verbatim (01-overview.md:306-308):
```elixir
{agent, directives} = MyAgent.cmd(agent, action)
```
Key invariants (01-overview.md:310-315):
- The returned `agent` is always complete — no apply-directives step needed.
- `directives` describe runtime-owned external effects only — they never modify agent state.
- Agent decision logic stays explicit and testable; deterministic actions produce deterministic `cmd/2` results.

## Actions vs Directives vs State Operations
Verbatim comparison (01-overview.md:328-332):

| Actions | Directives | State Operations |
| --- | --- | --- |
| Transform state, may perform side effects | Describe runtime-owned effects | Describe internal state changes |
| Executed by `cmd/2`, update `agent.state` | Bare structs emitted by agents | Applied by strategy layer |
| Can call APIs, read files, query databases | Runtime (AgentServer) interprets them | Never leave the strategy |

State operations are internal transitions handled by the strategy layer during `cmd/2` and never reach the runtime (01-overview.md:338):

| StateOp (`Jido.Agent.StateOp`) | Purpose |
| --- | --- |
| `SetState` | Deep merge attributes into state (01-overview.md:342) |
| `ReplaceState` | Replace state wholesale (01-overview.md:343) |
| `DeleteKeys` | Remove top-level keys (01-overview.md:344) |
| `SetPath` | Set value at nested path (01-overview.md:345) |
| `DeletePath` | Delete value at nested path (01-overview.md:346) |

Directive types (01-overview.md:350-362):

| Directive | Purpose |
| --- | --- |
| `Emit` | Dispatch a signal via configured adapters (01-overview.md:354) |
| `Error` | Signal an error from cmd/2 (01-overview.md:355) |
| `Spawn` | Spawn a generic BEAM child process (01-overview.md:356) |
| `SpawnAgent` | Spawn a tracked child Jido agent (`restart: :transient` by default) (01-overview.md:357) |
| `StopChild` | Gracefully stop and remove a tracked child agent (01-overview.md:358) |
| `StartSensor` | Start or replace a tagged sensor runtime (01-overview.md:359) |
| `StopSensor` | Stop a tagged sensor runtime (01-overview.md:360) |
| `Schedule` | Schedule a delayed message (01-overview.md:361) |
| `Stop` | Stop the agent process (01-overview.md:362) |

Sensor semantics: runtimes started by `StartSensor` are tracked under `{:sensor, tag}` and are owner-monitored by default; unexpected sensor exits emit `jido.agent.sensor.exit` back to the owning agent while controlled `StopSensor` shutdowns do not; use `link?: true` only when a sensor should fail fast with its owning `AgentServer` (01-overview.md:364-368).

**Covers:** repo README positioning, core `cmd/2` pattern, ecosystem package table, and installation/quickstart excerpts as given in `chunks/01-overview.md`
