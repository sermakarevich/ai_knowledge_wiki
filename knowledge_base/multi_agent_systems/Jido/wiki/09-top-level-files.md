[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-Level Files
**In one sentence:** Root-level project files define Jido's build, quality gates, ignore rules, agent contributor contracts, and usage rules.
## Key points
- `mix.exs` defines the `Jido.MixProject` with `app: :jido`, version `2.3.3`, and `elixir: "~> 1.18"` (mix.exs:136-150).
- `mix.exs` wires the OTP application via `extra_applications: [:crypto, :logger]` and `mod: {Jido.Application, []}` (mix.exs:180-185).
- `mix.exs` scopes compilation per environment with `elixirc_paths(:test)` returning `["lib", "test/support"]` and `["lib"]` otherwise (mix.exs:202-203).
- `.doctor.exs` enforces 100% doc/spec coverage thresholds with `raise: false`, `umbrella: false`, and `reporter: Doctor.Reporters.Full` (`.doctor.exs:9-28`).
- `.doctor.exs` exempts `Jido.Agent`, `Jido.Plugin`, and `Jido.Skill` from checks because their macros generate code inside `quote` blocks (`.doctor.exs:10-16`).
- `AGENTS.md` and `usage-rules.md` both require pure `cmd/2` returning `{agent, directives}`, directives for external effects only, and Zoi-first schemas (AGENTS.md:109-111, usage-rules.md:543-546).
- `AGENTS.md` pins the runtime baseline to Elixir `~> 1.18` and OTP `27+`, and forbids modifying `CHANGELOG.md` in favor of Conventional Commits (AGENTS.md:91-92, AGENTS.md:121-123).
---
## .doctor.exs
Documentation and spec coverage gate (21 lines):

```
%Doctor.Config{
  ignore_modules: [
    # These modules use macros that generate code inside quote blocks.
    # Doctor incorrectly counts def statements inside quote as module functions.
    Jido.Agent,
    Jido.Plugin,
    Jido.Skill
  ],
  ignore_paths: [],
  min_module_doc_coverage: 100,
  min_module_spec_coverage: 100,
  min_overall_doc_coverage: 100,
  min_overall_moduledoc_coverage: 100,
  min_overall_spec_coverage: 100,
  exception_moduledoc_required: true,
  raise: false,
  reporter: Doctor.Reporters.Full,
  struct_type_spec_required: true,
  umbrella: false
}
```

| Field | Value |
|---|---|
| `ignore_modules` | `Jido.Agent`, `Jido.Plugin`, `Jido.Skill` (`.doctor.exs:10-16`) |
| `ignore_paths` | `[]` (`.doctor.exs:17`) |
| `min_module_doc_coverage` | `100` (`.doctor.exs:18`) |
| `min_module_spec_coverage` | `100` (`.doctor.exs:19`) |
| `min_overall_doc_coverage` | `100` (`.doctor.exs:20`) |
| `min_overall_moduledoc_coverage` | `100` (`.doctor.exs:21`) |
| `min_overall_spec_coverage` | `100` (`.doctor.exs:22`) |
| `exception_moduledoc_required` | `true` (`.doctor.exs:23`) |
| `raise` | `false` (`.doctor.exs:24`) |
| `reporter` | `Doctor.Reporters.Full` (`.doctor.exs:25`) |
| `struct_type_spec_required` | `true` (`.doctor.exs:26`) |
| `umbrella` | `false` (`.doctor.exs:27`) |

## .formatter.exs
Formatter input scope (5 lines):

```
# Used by "mix format"
[
  inputs: ["{mix,.formatter}.exs", "{config,lib,test}/**/*.{ex,exs}"]
]
```

Formats `{mix,.formatter}.exs` plus everything under `{config,lib,test}/**/*.{ex,exs}` (`.formatter.exs:34-37`).

## .gitignore
Ignored build, dependency, and local-note paths (37 lines):

```
# The directory Mix will write compiled artifacts to.
/_build/

# If you run "mix test --cover", coverage assets end up here.
/cover/

# The directory Mix downloads your dependencies sources to.
/deps/

# Where third-party dependencies like ExDoc output generated docs.
/doc/

# Ignore .fetch files in case you like to edit your project deps locally.
/.fetch

# If the VM crashes, it generates a dump, let's ignore it too.
erl_crash.dump

# Also ignore archive artifacts (built via "mix archive.build").
*.ez

# Ignore package tarball (built via "mix hex.build").
jido-*.tar

# Temporary files, for example, from tests.
/tmp/

# Elixir Language Server
.elixir_ls/

# expublish
RELEASE.md

# Local Notes
NOTES.md
PLAN.md
plans/
```

| Entry | Reason given in file |
|---|---|
| `/_build/` | Mix compiled artifacts (`.gitignore:43-44`) |
| `/cover/` | `mix test --cover` coverage assets (`.gitignore:46-47`) |
| `/deps/` | Mix downloaded dependency sources (`.gitignore:49-50`) |
| `/doc/` | ExDoc generated docs (`.gitignore:52-53`) |
| `/.fetch` | Local project dep edits (`.gitignore:55-56`) |
| `erl_crash.dump` | VM crash dump (`.gitignore:58-59`) |
| `*.ez` | `mix archive.build` artifacts (`.gitignore:61-62`) |
| `jido-*.tar` | `mix hex.build` package tarball (`.gitignore:64-65`) |
| `/tmp/` | Temporary files, e.g. from tests (`.gitignore:67-68`) |
| `.elixir_ls/` | Elixir Language Server (`.gitignore:70-71`) |
| `RELEASE.md` | expublish (`.gitignore:73-74`) |
| `NOTES.md`, `PLAN.md`, `plans/` | Local Notes (`.gitignore:76-80`) |

## AGENTS.md
Contributor contract for agents (47 lines). Intent: "Build reliable agent systems by separating pure decision logic from runtime side-effect execution." (AGENTS.md:87-88).

| Setting | Value |
|---|---|
| Elixir baseline | `~> 1.18` (AGENTS.md:91) |
| OTP baseline | `27+` (release QA baseline) (AGENTS.md:92) |
| Default test | `mix test` (excludes `:flaky`) (AGENTS.md:95) |
| Full suite | `mix test --include flaky` (AGENTS.md:96) |
| Coverage gate | `mix test --cover` (AGENTS.md:97) |
| Quality gate | `mix q` or `mix quality` (`format --check-formatted`, `compile --warnings-as-errors`, `credo`, `dialyzer`) (AGENTS.md:98) |
| Local docs | `mix docs` (AGENTS.md:99) |

Architecture snapshot (AGENTS.md:102-106):

```
- `Jido.Agent`: pure agent module with immutable state and `cmd/2`
- `Jido.AgentServer`: GenServer runtime for directives, lifecycle, and message flow
- `Jido.Agent.Directive.*`: typed effect descriptors (`Emit`, `SpawnAgent`, `StopChild`, etc.)
- `Jido.Agent.StateOp.*`: internal state transition operations applied by strategy layer
- Plugins/sensors provide capability composition without coupling core agent logic
```

Standards: keep `cmd/2` pure ("same input => same `{agent, directives}` output"), keep directives for external effects only, use Zoi-first schemas, preserve tagged tuple and structured error contracts, keep cross-agent communication on signals/directives not ad-hoc process messages (AGENTS.md:109-113).

Testing and QA: prefer pure agent tests first then AgentServer/runtime integration tests; use `JidoTest.Case` and `JidoTest.Eventually` helpers from `test/AGENTS.md`; avoid `Process.sleep/1`, assert eventual state/event behavior (AGENTS.md:116-118).

Release hygiene: keep semver ranges stable (`~> 2.0` for Jido ecosystem peers), use Conventional Commits, do not modify `CHANGELOG.md` since release notes are generated from Git history (AGENTS.md:121-123).

References: `README.md`, `usage-rules.md`, `guides/`, `test/AGENTS.md`, `https://hexdocs.pm/jido` (AGENTS.md:126-130).

## mix.exs
Project definition (438 lines; chunk content truncated after dependencies header, 1302 further characters not shown):

```
defmodule Jido.MixProject do
  use Mix.Project

  @version "2.3.3"

  def vsn do
    @version
  end

  def project do
    [
      app: :jido,
      version: @version,
      elixir: "~> 1.18",
      elixirc_paths: elixirc_paths(Mix.env()),
      start_permanent: Mix.env() == :prod,
      aliases: aliases(),
      deps: deps(),

      # Docs
      name: "Jido",
      description:
        "An autonomous agent framework for Elixir, built for workflows and multi-agent systems.",
      source_url: "https://github.com/agentjido/jido",
      homepage_url: "https://github.com/agentjido/jido",
      package: package(),
      docs: docs(),
```

Key exact parameters:

| Area | Exact setting |
|---|---|
| `app` | `:jido` (mix.exs:147) |
| `version` | `@version` = `"2.3.3"` (mix.exs:139, mix.exs:148) |
| `elixir` | `"~> 1.18"` (mix.exs:149) |
| `elixirc_paths` | `elixirc_paths(Mix.env())` (mix.exs:150) |
| `start_permanent` | `Mix.env() == :prod` (mix.exs:151) |
| `description` | `"An autonomous agent framework for Elixir, built for workflows and multi-agent systems."` (mix.exs:157-158) |
| `test_coverage.tool` | `ExCoveralls` with `summary: [threshold: 80]`, `export: "cov"`, `ignore_modules: [~r/^JidoTest\./]` (mix.exs:165-170) |
| `dialyzer.plt_add_apps` | `[:mix]` (mix.exs:173-175) |
| `application` | `extra_applications: [:crypto, :logger]`, `mod: {Jido.Application, []}` (mix.exs:181-184) |
| `cli.preferred_envs` | `coveralls`, `coveralls.github`, `coveralls.lcov`, `coveralls.detail`, `coveralls.post`, `coveralls.html`, `coveralls.cobertura` all pinned to `:test` (mix.exs:189-197) |
| `package.files` | `["lib", "mix.exs", "README.md", "LICENSE", "usage-rules.md"]` (mix.exs:510) |
| `package.licenses` | `["Apache-2.0"]` (mix.exs:512) |
| `deps` (visible) | `{:jido_action, "~> 2.3"}`, `{:jido_signal, "~> 2.3"}` (mix.exs:526-527) |

Docs config sets `main: "readme"`, `api_reference: false`, `source_ref: "v#{@version}"`, `authors: ["Mike Hostetler <mike.hostetler@gmail.com>"]`, `extra_section: "Guides"`, `formatters: ["html", "markdown"]`, with extras grouped into Start Here, Fundamentals, Coordination, Operations, Extending, Integrations, Advanced, Migration, and Project, and modules grouped into Core, Strategies, Plugins, Agent Identity, Directives, State Operations, Agent Internals, Built-in Actions, Sensors, Thread, Memory, Storage, Observability, Utilities, and Exceptions (mix.exs:205-504).

Truncated: `mix.exs` dependency list is cut in the chunk after the Jido Ecosystem entries (`... (truncated, 1302 more characters)` at mix.exs:530); remaining deps, aliases, and package link details beyond the visible lines are not claimed here.

## usage-rules.md
Usage rules for building on Jido (37 lines). Intent: "Build reliable multi-agent systems by keeping decision logic pure and runtime effects explicit." (usage-rules.md:538-539).

Core contracts: treat `cmd/2` as the core agent contract `{updated_agent, directives}`; keep agent logic pure with directives for external effects only; Zoi-first schemas for agents, directives, plugins, signals; preserve tagged tuple and structured error contracts; use AgentServer/runtime modules for process concerns (usage-rules.md:543-547).

Library author patterns: author actions for domain behavior while agents orchestrate state plus directive emission; use `Directive.SpawnAgent` / `Directive.StopChild` for hierarchy; use signals for cross-agent communication; keep plugin/sensor concerns isolated and composable (usage-rules.md:550-553).

QA patterns: start with pure `cmd/2` tests then AgentServer integration tests; start an isolated Jido instance per runtime test and prefer await/polling assertions over fixed sleeps; run `mix q` (`mix quality`) and coverage checks before release (usage-rules.md:556-558).

Avoid: embedding runtime side effects in core state transition code; using directives as hidden state-mutation mechanism; tight coupling between unrelated agent modules (usage-rules.md:561-563).

References: `README.md`, `guides/`, `test/AGENTS.md`, `AGENTS.md`, `https://hexdocs.pm/jido`, `https://hexdocs.pm/usage_rules/readme.html#usage-rules` (usage-rules.md:566-571).

**Covers:** `.doctor.exs`, `.formatter.exs`, `.gitignore`, `AGENTS.md`, `mix.exs` (truncated after deps header), `usage-rules.md`
