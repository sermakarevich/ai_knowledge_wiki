> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Openclaw and Planner
**In one sentence:** `openclaw/` is a runnable OpenClaw-shaped gateway + channel + skills runtime built on `trpc-agent-go`, and `planner/` supplies the pluggable planning strategies (`react`, `builtin`, `a2ui`) that shape LLM instructions and responses.
## Key points
- `openclaw/` is a small runnable binary implementing an OpenClaw-like shape on top of `trpc-agent-go`: long-running gateway process, optional A2A surface, Telegram channel, DM-vs-group `session_id`, and skills via `llmagent` (openclaw/README.md:1251).
- Extension follows the compiled-Go plugin pattern: framework registry in `openclaw/registry`, plugin registers in `init()`, binary imports it anonymously, config selects it by `type` string (openclaw/EXTENDING.md:39).
- `Channel` is a minimal two-method interface (`ID() string`, `Run(ctx) error`) plus optional outbound capabilities `TextSender`/`MessageSender` with channel-specific `target` encoding (openclaw/channel/channel.go:40644).
- The default binary ships only `stdin` and `telegram` channel plugins; other channel types require a custom binary importing the plugin package (openclaw/README.zh_CN.md:2037).
- Configuration is YAML with `-config`/`OPENCLAW_CONFIG` fallback, `${NAME}` env placeholders that fail fast, CLI flags overriding YAML, and Go-style durations like `60s` (openclaw/README.md:1352).
- The agent runs in two modes: `llm` (default, uses `model` config, supports skills/tools) or `claude-code` (drives local Claude Code CLI; `tools:` unsupported there) (openclaw/INTEGRATIONS.md:876).
- `planner.Planner` is a two-method interface — `BuildPlanningInstruction` (mutates `*model.Request`, returns instruction string) and `ProcessPlanningResponse` (returns processed response or nil) (planner/planner.go:112720).
- Subagent delegation uses `subagents_spawn` (alias `sessions_spawn`) with `mode` `async`/`sync`/`review`, `timeout_seconds`/`wait_timeout_seconds` limits, and optional `isolation: "worktree"` Git-worktree isolation (openclaw/README.md:2084).
---
## OpenClaw runtime (`openclaw/`)
**Covers:** `openclaw/README.md`, `openclaw/EXTENDING.md`, `openclaw/INTEGRATIONS.md`, `openclaw/channel/`, `openclaw/registry/`, `openclaw/subagent/`

Runnable shape (verbatim, openclaw/README.md:1251):
```
- A long-running **gateway** process (HTTP endpoints).
- An optional **A2A** surface for sub-agent and sandbox access.
- A real IM **channel**: Telegram (long polling).
- A stable **session_id** derived from DM (direct message) vs group chat.
- Skills support via the built-in skills tooling in `llmagent`.
```

Minimal channel contract (verbatim, openclaw/channel/channel.go:40644):
```go
type Channel interface {
	// ID returns a stable channel identifier.
	ID() string

	// Run blocks until ctx is done or an unrecoverable error happens.
	Run(ctx context.Context) error
}
```
Optional outbound capabilities (verbatim, openclaw/channel/channel.go:40671):
```go
type TextSender interface {
	Channel
	// SendText delivers text to the provided channel-specific target.
	SendText(ctx context.Context, target string, text string) error
}
type MessageSender interface {
	Channel
	SendMessage(ctx context.Context, target string, msg OutboundMessage) error
}
```
Target encoding is channel-specific, e.g. Telegram `"<chatID>"` or `"<chatID>:topic:<topicID>"` (openclaw/channel/channel.go:40674).

Plugin registration pattern (verbatim, openclaw/EXTENDING.md:39):
1. Framework defines a registry (global map of `type -> factory`).
2. Plugin package registers itself in `init()`.
3. Binary imports the plugin package anonymously so `init()` runs.

Key packages table:

| Package | Role |
|---|---|
| `openclaw/app` | Runnable library wiring model + runner + gateway + channels; `cmd/openclaw` is a tiny wrapper (openclaw/EXTENDING.md:66) |
| `openclaw/registry` | Global registries + strict YAML decoding via `registry.DecodeStrict` (openclaw/EXTENDING.md:66) |
| `openclaw/channel` | Minimal `Channel` interface for new IM channels (openclaw/EXTENDING.md:66) |
| `openclaw/gwclient` | In-process client calling the gateway handler without a network hop (openclaw/EXTENDING.md:66) |
| `openclaw/internal/skills` | Skill repository wrapper with env gating and `{baseDir}` substitution (openclaw/EXTENDING.md:66) |

Binary entrypoint ships exactly two channel plugins (verbatim, openclaw/cmd/openclaw/main.go:40721):
```go
_ "trpc.group/trpc-go/trpc-agent-go/openclaw/plugins/stdin"
_ "trpc.group/trpc-go/trpc-agent-go/openclaw/plugins/telegram"
```

Config surface (representative YAML keys seen in the chunk):

| Key | Meaning |
|---|---|
| `channels[].type` / `channels[].config` | Enables a channel plugin, e.g. `telegram` with `token: "${TELEGRAM_BOT_TOKEN}"`, `streaming: "progress"` (openclaw/README.md:1582) |
| `tools.providers[]` / `tools.toolsets[]` | Enables tool / ToolSet provider plugins, e.g. `browser` with `default_profile`, `evaluate_enabled`, `allowed_domains` (openclaw/README.md:1396) |
| `tools.enable_parallel_tools` | Concurrent execution of multiple tool calls in one model step (openclaw/README.md:1529) |
| `tools.code_executor.type` | `"sandbox"` vs `""` (inherit `enable_local_exec`); controls fenced-code and `exec_command` placement (openclaw/README.md:1617) |
| `session.backend` / `memory.backend` | Storage implementation selection, e.g. `"inmemory"` (openclaw/README.md:1589) |
| `agent.type` | `"llm"` (default) or `"claude-code"` with `claude_bin`, `claude_output_format`, `claude_extra_args`, `claude_env`, `claude_work_dir` (openclaw/INTEGRATIONS.md:876) |
| `a2a.enabled`, `a2a.host` | Exposes OpenClaw as an A2A sub-agent; `host` must carry a non-root path like `/a2a` (openclaw/README.md:2045) |

Subagent run lifecycle (`openclaw/subagent/subagent.go:111643`): statuses `queued`, `running`, `finalizing`, `canceling`, `completed`, `failed`, `canceled`; `IsTerminal()` is true only for `completed`, `failed`, `canceled` (openclaw/subagent/subagent.go:111662).

## Planner (`planner/`)
**Covers:** `planner/planner.go`, `planner/react/`, `planner/builtin/`, `planner/a2ui/`

Interface (verbatim, planner/planner.go:112720):
```go
type Planner interface {
	BuildPlanningInstruction(
		ctx context.Context,
		invocation *agent.Invocation,
		llmRequest *model.Request,
	) string
	ProcessPlanningResponse(
		ctx context.Context,
		invocation *agent.Invocation,
		response *model.Response,
	) *model.Response
}
```

### `react`: explicit tag-structured planner
Tags (verbatim, planner/react/react_planner.go:112784):
```go
PlanningTag    = "/*PLANNING*/"
ReplanningTag  = "/*REPLANNING*/"
ReasoningTag   = "/*REASONING*/"
ActionTag      = "/*ACTION*/"
FinalAnswerTag = "/*FINAL_ANSWER*/"
```
`New() *Planner` takes no options — fixed instruction template (planner/react/react_planner.go:112816). `BuildPlanningInstruction` returns the full workflow prompt (plan → act → reason → final answer, one step per response, function-calling API only) (planner/react/react_planner.go:112835). `ProcessPlanningResponse` filters out tool calls with empty `Function.Name`, and flips `Done` to false when content is an intent description (`"I will "`, `"I'll "`, `"I am going to "`, `"I'm going to "` at content start, or `/*ACTION*/`/`/*PLANNING*/`/`/*REPLANNING*/` present) or a bare `/*FINAL_ANSWER*/` tag without an answer (planner/react/react_planner.go:112851).

### `builtin`: native-thinking planner
Designed for models with built-in thinking (OpenAI o-series via `reasoning_effort`; DeepSeek v4 via `reasoning_effort` + optional `thinking_enabled`; Claude/Gemini via OpenAI API via `thinking_enabled`/`thinking_tokens`) (planner/builtin/builtin_planner.go:112336). Options struct (exact names, planner/builtin/builtin_planner.go:112407): `Options{ ReasoningEffort *string; ThinkingEnabled *bool; ThinkingTokens *int }`. `New(opts Options) *Planner` copies them onto the request (planner/builtin/builtin_planner.go:112429); `BuildPlanningInstruction` writes `llmRequest.ReasoningEffort` / `ThinkingEnabled` / `ThinkingTokens` and returns `""`; `ProcessPlanningResponse` returns `nil` (planner/builtin/builtin_planner.go:112449).

### `a2ui`: A2UI protocol planner
`New(opts ...Option) planner.Planner` with options `WithInstruction`, `WithServerToClientWithStandardCatalogSchema`, `WithClientToServerSchema`, `WithClientCapabilitiesSchema`, `WithServerToClientSchema`, `WithStandardCatalogDefinition`, `WithCatalogDescriptionSchema` (planner/a2ui/options.go:111986). Default instruction enforces JSONL discipline (verbatim, planner/a2ui/options.go:111952): one complete JSON object per outbound text message, one line, independently valid JSON, only keys `beginRendering, surfaceUpdate, dataModelUpdate, deleteSurface`, no markdown fences. `BuildPlanningInstruction` joins the instruction plus any non-empty schema payloads (`Server-to-client-with-standard-catalog payload schema: ...`, `Client-to-server payload schema: ...`, etc.) with `\n\n` (planner/a2ui/a2ui.go:111813); `ProcessPlanningResponse` returns `nil` (planner/a2ui/a2ui.go:111853).

## Truncation notice
The chunk marks many large files as truncated excerpts, so claims above avoid their cut contents. Cut files include: `openclaw/EXTENDING.md`, `openclaw/INTEGRATIONS.md`, `openclaw/README.md`, `openclaw/README.zh_CN.md`, `openclaw/admin/chats.go`, `openclaw/admin/config_page_test.go`, `openclaw/admin/memory.go`, `openclaw/admin/memory_test.go`, `openclaw/admin/prompts.go`, `openclaw/admin/service_test.go`, `openclaw/app/admin_identity.go`, `openclaw/app/admin_prompts.go`, `openclaw/app/admin_prompts_test.go`, `openclaw/app/admin_runtime_config.go`, `openclaw/app/admin_runtime_config_test.go`, `openclaw/app/admin_server_test.go`, `openclaw/app/admin_skills_config_test.go`, `openclaw/app/app.go` (4504 lines), `openclaw/app/backends_test.go`, `openclaw/app/run_options.go`, `openclaw/app/run_options_test.go`, `openclaw/app/tooling_builtins.go`, `openclaw/internal/browser/tool.go`, `openclaw/internal/channel/telegram/channel.go`, `openclaw/internal/gateway/server.go`, `openclaw/internal/gateway/stream.go`, `openclaw/internal/octool/tools.go`, `openclaw/internal/skills/repository.go`, `openclaw/registry/registry.go`, `openclaw/runtimeprofile/profile.go`, `openclaw/skills/gh-issues/SKILL.md`, `planner/a2ui/schema.go`, `planner/react/react_planner.go`, `planner/react/react_planner_test.go`, plus the full list enumerated at chunk scan time. Admin UI, gateway internals, cron, octool, browser provider, Telegram internals, and runtime-profile details beyond the excerpts above were not summarized.

**Covers:** `openclaw/` runtime integration and `planner/` planning logic
