[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Config
**In one sentence:** The `config/` component sets application-wide defaults for Jido, structured Logger metadata, dev-only git hooks/release tooling, and silent test logging.
## Key points
- Sets the default Jido instance to `Jido.DefaultInstance` via `config :jido, default:` (config/config.exs:3).
- Sets the default scheduler time-zone database to `TimeZoneInfo.TimeZoneDatabase` (config/config.exs:6).
- Configures `:logger, :default_formatter` with `"[$level] $message $metadata\n"` format and 15 telemetry metadata keys used by `Jido.Telemetry` (config/config.exs:10-28).
- Enables `git_hooks` and `git_ops` conventional-commit tooling only when `config_env() == :dev`, with worktree-aware `auto_install` detection (config/config.exs:32-36).
- Installs a `commit_msg` hook running `mix git_ops.check_message` with `include_hook_args: true` (config/config.exs:42-48).
- Configures `git_ops` release management against `Jido.MixProject`, `CHANGELOG.md`, `README.md`, `v` tag prefix, and 8 categorized commit types (config/config.exs:50-66).
- Imports `test.exs` only when `config_env() == :test` and silences test logging by disabling `:default_handler` plus OTP/SASL reports while keeping `ExUnit.CaptureLog` usable (config/config.exs:70-71, config/test.exs:17-23).
---
## Application defaults (`config/config.exs`)
Sets the two `:jido` application keys (config/config.exs:3-6):

```elixir
config :jido, default: Jido.DefaultInstance
config :jido, :time_zone_database, TimeZoneInfo.TimeZoneDatabase
```

| App key | Value | Purpose |
|---|---|---|
| `:jido, default` | `Jido.DefaultInstance` | Default instance used when no instance is specified (config/config.exs:3) |
| `:jido, :time_zone_database` | `TimeZoneInfo.TimeZoneDatabase` | Default scheduler time-zone database (config/config.exs:5-6) |

## Logger telemetry metadata (`config/config.exs`)
Defines the default Logger formatter and the metadata keys consumed by `Jido.Telemetry` for structured logging (config/config.exs:8-10):

```elixir
config :logger, :default_formatter,
  format: "[$level] $message $metadata\n",
  metadata: [
    :agent_id,
    :agent_module,
    :action,
    :directive_count,
    :directive_type,
    :duration_μs,
    :error,
    :instruction_count,
    :queue_size,
    :result,
    :signal_type,
    :span_id,
    :stacktrace,
    :trace_id,
    :strategy
  ]
```

| Setting | Value |
|---|---|
| `format` | `"[$level] $message $metadata\n"` (config/config.exs:11) |
| `metadata` | 15 keys: `:agent_id`, `:agent_module`, `:action`, `:directive_count`, `:directive_type`, `:duration_μs`, `:error`, `:instruction_count`, `:queue_size`, `:result`, `:signal_type`, `:span_id`, `:stacktrace`, `:trace_id`, `:strategy` (config/config.exs:12-28) |

## Dev-only git hooks and release tooling (`config/config.exs`)
Whole block is guarded by `if config_env() == :dev` because `git_ops` is a dev-only dependency (config/config.exs:30-32):

```elixir
if config_env() == :dev do
  project_path = Path.expand("..", __DIR__)
  auto_install_git_hooks? = File.dir?(Path.join(project_path, ".git"))
```

Worktree checkouts use a `.git` file instead of a directory, so hooks auto-install only from a normal checkout with an explicit `project_path` (config/config.exs:33-36).

```elixir
config :git_hooks,
  auto_install: auto_install_git_hooks?,
  project_path: project_path,
  verbose: true,
  hooks: [
    commit_msg: [
      tasks: [
        {:cmd, "mix git_ops.check_message", include_hook_args: true}
      ]
    ]
  ]
```

| `:git_hooks` flag | Value |
|---|---|
| `auto_install` | `auto_install_git_hooks?` (true only when `project_path/.git` is a directory) (config/config.exs:39) |
| `project_path` | `Path.expand("..", __DIR__)` (config/config.exs:35, config/config.exs:40) |
| `verbose` | `true` (config/config.exs:41) |
| `hooks → commit_msg → tasks` | `{:cmd, "mix git_ops.check_message", include_hook_args: true}` (config/config.exs:42-48) |

`git_ops` release configuration (config/config.exs:50-56):

```elixir
config :git_ops,
  mix_project: Jido.MixProject,
  changelog_file: "CHANGELOG.md",
  repository_url: "https://github.com/agentjido/jido",
  manage_mix_version?: true,
  manage_readme_version: "README.md",
  version_tag_prefix: "v",
```

| `:git_ops` flag | Value |
|---|---|
| `mix_project` | `Jido.MixProject` (config/config.exs:51) |
| `changelog_file` | `"CHANGELOG.md"` (config/config.exs:52) |
| `repository_url` | `"https://github.com/agentjido/jido"` (config/config.exs:53) |
| `manage_mix_version?` | `true` (config/config.exs:54) |
| `manage_readme_version` | `"README.md"` (config/config.exs:55) |
| `version_tag_prefix` | `"v"` (config/config.exs:56) |

Commit-type mapping (config/config.exs:57-66):

```elixir
types: [
  feat: [header: "Features"],
  fix: [header: "Bug Fixes"],
  perf: [header: "Performance"],
  refactor: [header: "Refactoring"],
  docs: [hidden?: true],
  test: [hidden?: true],
  chore: [hidden?: true],
  ci: [hidden?: true]
]
```

| Type | Changelog treatment |
|---|---|
| `feat` | Header `"Features"` (config/config.exs:58) |
| `fix` | Header `"Bug Fixes"` (config/config.exs:59) |
| `perf` | Header `"Performance"` (config/config.exs:60) |
| `refactor` | Header `"Refactoring"` (config/config.exs:61) |
| `docs`, `test`, `chore`, `ci` | `hidden?: true` (config/config.exs:62-65) |

Environment import at the end of the file loads only the test overrides (config/config.exs:69-71):

```elixir
if config_env() == :test do
  import_config "test.exs"
end
```

## Test environment (`config/test.exs`)
Disables git-hook installation in tests (config/test.exs:3):

```elixir
config :git_hooks, auto_install: false
```

Keeps Logger enabled but silent so `ExUnit.CaptureLog` works while test output stays clean (config/test.exs:5-6). Verbose logging is re-enabled via `LOG_LEVEL=debug mix test test/my_test.exs` (config/test.exs:12-13):

```elixir
log_level = System.get_env("LOG_LEVEL", "debug") |> String.to_existing_atom()

config :logger,
  level: log_level,
  handle_otp_reports: false,
  handle_sasl_reports: false

config :logger, :default_handler, false
```

| `:logger` test flag | Value / effect |
|---|---|
| `level` | From `LOG_LEVEL` env var, default `"debug"` (config/test.exs:15, config/test.exs:18) |
| `handle_otp_reports` | `false`, suppresses GenServer crash reports (config/test.exs:9, config/test.exs:19) |
| `handle_sasl_reports` | `false`, suppresses supervisor reports (config/test.exs:10, config/test.exs:20) |
| `:default_handler` | `false`, disables default console handler on OTP 21+ / Elixir 1.15+ (config/test.exs:8, config/test.exs:22-23) |

**Covers:** `config/config.exs`, `config/test.exs`
