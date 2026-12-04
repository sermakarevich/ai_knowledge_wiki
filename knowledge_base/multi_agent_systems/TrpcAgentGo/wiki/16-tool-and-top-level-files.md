> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tool and Top-Level Files
**In one sentence:** The `tool/` ecosystem defines the Tool/ToolSet contracts plus function, agent-as-tool, and built-in tool implementations, while the repo-root files fix module identity, lint, and contributor conventions.
## Key points
- `tool/tool.go:17-20` defines `type Tool interface` with a single method `Declaration() *Declaration`, and extends it with `CallableTool` (`Call(ctx, jsonArgs)`) and `StreamableTool` (`StreamableCall(ctx, jsonArgs)`).
- `tool/toolset.go:14-26` defines `type ToolSet interface` with `Tools(context.Context) []Tool`, `Close() error`, and `Name() string`; `tool/filter.go:15-31` adds `FilterFunc`, `FilterTools`, and `FilterToolSet` with include/exclude-by-name constructors.
- `tool/function/function_tool.go:32-46` implements generic `FunctionTool[I, O]` wrapping `fn func(context.Context, I) (O, error)`, configured by `WithName`, `WithDescription`, `WithLongRunning`, `WithSkipSummarization`, `WithConcurrencySafe`, `WithInputSchema`, `WithOutputSchema`, `WithDisableOutputSchemaGen`, `WithResultFormatter`.
- `tool/agent/agent_tool.go:46-71` wraps an `agent.Agent` as `type Tool struct` with `skipSummarization`, `streamInner`, `innerTextMode`, `historyScope`, `persistentHistory`, `responseMode`, `pinModel`, plus a dynamic mode (`dynamic bool`, `dynamicCfg *dynamicOptions`) built per call.
- `tool/agent/capability_search_tool.go:1542-1551` exposes `DefaultCapabilitySearchToolName = "tool_search"` with `CapabilitySearchInput{Query, Limit}` and `CapabilitySearchResult{Tools, Skills, Groups, Missing, Total, Truncated, SearchMode, Note}` over `select:` / catalog / BM25 modes.
- `tool/callbacks.go` centers on `BeforeToolCallbackStructured` (`BeforeToolArgs` → `BeforeToolResult`) and `AfterToolCallbackStructured` (`AfterToolArgs` → `AfterToolResult`), plus `ToolResultMessagesFunc` and `Callbacks{BeforeTool, AfterTool, ToolResultMessages}` with `WithContinueOnError` / `WithContinueOnResponse`.
- `tool/permission.go:14-30` normalizes `PermissionAction` (`allow`/`deny`/`ask`) via `PermissionDecision`, `PermissionPolicy`, `PermissionChecker`, and `PermissionResultFor`; `tool/retry.go:33-58` defines `RetryPolicy{MaxAttempts, InitialInterval, BackoffFactor, MaxInterval, Jitter, RetryOn}` with `DefaultRetryOn` retrying only transient network/EOF errors.
- Root files pin the build: `AGENTS.md` declares root module `trpc.group/trpc-go/trpc-agent-go` (Go 1.21), `.golangci.yml` enables `govet/goimports/gofmt/revive/gocyclo/gosec/ineffassign`, and `.gitignore`/`.dockerignore`/`.gitmodules`/`.coderabbit.yaml` fix ignored paths, submodule `benchmark`, and review policy.
---
## Core contracts (`tool/tool.go`, `tool/toolset.go`, `tool/name_mode.go`)
`tool/tool.go:17-56` (chunk `16-tool-and-top-level-files.md:47860`):
```go
type Tool interface {
	Declaration() *Declaration
}
type CallableTool interface {
	Call(ctx context.Context, jsonArgs []byte) (any, error)
	Tool
}
type StreamableTool interface {
	StreamableCall(ctx context.Context, jsonArgs []byte) (*StreamReader, error)
	Tool
}
type Declaration struct {
	Name string `json:"name"`
	Description string `json:"description"`
	InputSchema *Schema `json:"inputSchema"`
	OutputSchema *Schema `json:"outputSchema,omitempty"`
}
```
`Schema` (`tool/tool.go:57-84`) follows JSON Schema with `Type, Description, Pattern, Required, Properties, Items, AdditionalProperties, Default, Enum, Ref ($ref), Defs ($defs)`.
`tool/toolset.go:14-26`:
```go
type ToolSet interface {
	Tools(context.Context) []Tool
	Close() error
	Name() string
}
```
`tool/name_mode.go:8-25` controls model-visible naming via `ToolSetToolNameModeQualified` (default, prefix with ToolSet name) vs `ToolSetToolNameModeOriginal`.
**Covers:** `tool/tool.go`, `tool/toolset.go`, `tool/name_mode.go`

## Function tools (`tool/function/`)
`FunctionTool[I, O]` (`tool/function/function_tool.go:32-46`, chunk `:24471`) wraps `fn func(context.Context, I) (O, error)`; schemas are auto-generated via reflection unless overridden. Exact options:
```go
WithName(name string) // must match ^[a-zA-Z0-9_-]+$
WithDescription(description string)
WithLongRunning(longRunning bool)
WithSkipSummarization(skip bool)
WithConcurrencySafe(safe bool) // default true
WithInputSchema(schema *tool.Schema)
WithOutputSchema(schema *tool.Schema)
WithDisableOutputSchemaGen()
WithResultFormatter(formatter resultformat.Formatter)
```
`NewStreamableFunctionTool[I, O]` wraps `fn func(context.Context, I) (*tool.StreamReader, error)` with the same options; formatting of stream output requires declaring the final result with `tool.FinalResultChunk` (`tool/final_result.go:17-31` also defines `FinalResultStateChunk{Result, StateDelta}`). `tool/function/longrunner.go:1-18` is an 18-line marker file.
**Covers:** `tool/function/function_tool.go`, `tool/function/longrunner.go`, `tool/final_result.go`

## Agent-as-tool and dynamic tools (`tool/agent/`)
`tool/agent/agent_tool.go:46-71` (chunk `:6`): `Tool` wraps one fixed `agent.Agent`; `Option` knobs are `WithSkipSummarization`, `WithStreamInner`, `WithInnerTextMode`, `WithStructuredStreamErrors`, `WithDescription`, `WithName` (dynamic-only), `WithHistoryScope` (`HistoryScopeIsolated` | `HistoryScopeParentBranch`), `WithPersistentHistory` / `WithPersistentHistoryKey` / `WithPersistentHistoryKeyFunc` (NewTool only), `WithPinModel`, `WithResponseMode` (`ResponseModeDefault` | `ResponseModeFinalOnly`). `InnerTextMode` aliases `tool.InnerTextMode` (`Default`/`Include`/`Exclude`).
`tool/agent/agent_tool_graph_runtime.go:389-403` adds `CallWithAgentToolGraphRuntime(ctx, jsonArgs, runtime)` for graph `ToolsNode` execution plus interrupt capture (`graphToolInterruptCapture` with lineage/checkpoint metadata).
`tool/agent/dynamic_tool.go` + `tool/agent/dynamic_model_profile.go:33-57` provide `NewDynamicTool`: per-call capability surface (tools/skills/instruction, optional `WithAgentModelProfile(name, description, model)`) with `DefaultDynamicToolName = "dynamic_agent"`.
**Covers:** `tool/agent/agent_tool.go`, `tool/agent/agent_tool_graph_runtime.go`, `tool/agent/dynamic_tool.go`, `tool/agent/dynamic_model_profile.go`

## Capability search (`tool/agent/capability_search_*.go`)
`tool/agent/capability_search_tool.go:1540-1652` (chunk `:1514`): `NewCapabilitySearchTool` with `WithCapabilitySearchName/Description/Provider/ToolAliases/SkillsProvider/DefaultLimit` (default limit 20, max 50). Query modes (`searchCapabilities`, chunk `:1685`):
| Query | `search_mode` | Behavior |
|---|---|---|
| `select:name1,name2` | `select` | exact fetch via `selectCapabilityItems`, reports `missing` |
| empty | `catalog` | compact name groups (`tools`/`skills`) |
| other text | `bm25` | BM25 ranking (`bm25K1 = 1.2`, `bm25B = 0.75` per `capability_search_index.go:1085-1087`), tokenized case-insensitively with identifier splitting |
`capability_search_index.go:1215-1237` builds search text from declaration name, aliases, description, and full input-schema text (properties, defs, enums).
**Covers:** `tool/agent/capability_search_tool.go`, `tool/agent/capability_search_index.go`

## Cross-cutting behavior
| File | Contract |
|---|---|
| `tool/callbacks.go` | `BeforeToolArgs{ToolCallID, ToolName, Declaration, Arguments, ResumeValue, ResumeMap}` → `BeforeToolResult{Context, CustomResult, SkipStateDelta, ModifiedArguments}`; `AfterToolArgs{..., Result, Error, Meta}` → `AfterToolResult{Context, CustomResult, SkipResultFormatter, SkipStateDelta, SkipSummarization}`; `CallbacksOption`: `WithContinueOnError`, `WithContinueOnResponse` |
| `tool/filter.go:15-89` | `FilterTools(ctx, tools, filter)`, `FilterToolSet(toolset, filter)`, `NewIncludeToolNamesFilter(names...)`, `NewExcludeToolNamesFilter(names...)`; nil declarations never match |
| `tool/permission.go:14-30` | `PermissionActionAllow/Deny/Ask`; `AllowPermission()`, `DenyPermission(reason)`, `AskPermission(reason)`; `PermissionResult{Status, Tool, Reason}` with `denied` / `approval_required` |
| `tool/retry.go:33-58` | `RetryPolicy{MaxAttempts, InitialInterval, BackoffFactor, MaxInterval, Jitter, RetryOn}`; `RetryInfo{ToolName, ToolCallID, Arguments, Attempt, MaxAttempts, Result, Error, ResultError}` |
| `tool/metadata.go:16-58` | `ToolMetadata{ReadOnly, Destructive, ConcurrencySafe, SearchOrRead, OpenWorld, MaxResultSize}`; `MetadataOf(t)`, `ShouldDefer(ctx, t)`; `ConcurrencyAware`, `DeferredTool`, `MetadataProvider` interfaces |
| `tool/concurrency.go:15-48` | `ConcurrencyConfig{MaxConcurrency, Groups}` + `ConcurrencyGroup{ToolNames, Limit}`; zero value = unrestricted; per-invocation limiter |
| `tool/context.go:29-80` | `ToolCallIDFromContext`, `WithStructuredStreamErrors`, `WithFinalResultChunks`, `WithToolResultAttachmentBudget` / `Ensure...` / `Without...` / `ReserveToolResultAttachments` |
| `tool/stream.go:14-177` | `NewStream(bufferSize)`, `Stream{Reader, Writer}`, `StreamChunk{Content, Metadata}`, `Metadata{CreatedAt}`; `Recv() (StreamChunk, error)` returns `io.EOF` at close |
| `tool/stream_preferences.go:10-42` | `InnerTextMode` (`""`/`include`/`exclude`); `NormalizeInnerTextMode` maps default/unknown → `include` |
| `tool/merge.go:20-60` | Generic `Merge[T](ts []T) T`: strings concatenate, numbers sum, slices concatenate, maps merge, structs merge field-by-field, `Mergeable` overrides; arrays return first |
| `tool/resultformat/formatter.go:19-29` | `Formatter` (`Format(ctx, result) (string, error)`) + generic `FormatterFunc[T]` adapter; read-only, concurrency-safe contract |
**Covers:** `tool/callbacks.go`, `tool/filter.go`, `tool/permission.go`, `tool/retry.go`, `tool/metadata.go`, `tool/concurrency.go`, `tool/context.go`, `tool/stream.go`, `tool/stream_preferences.go`, `tool/merge.go`, `tool/resultformat/formatter.go`, `tool/final_result.go`

## Built-in tool families
| Directory | What the chunk shows it provides |
|---|---|
| `tool/file/` | `file.go`, `readfile.go`, `savefile.go`, `listfile.go`, `searchfile.go`, `searchcontent.go`, `replacecontent.go`, `readmultiplefiles.go`, `workspace_cache.go` file operations |
| `tool/codeexec/`, `tool/hostexec/`, `tool/workspaceexec/` | sandboxed/host/workspace command execution (`codeexec.go`, `hostexec.go` + `manager.go`/`session.go`/`procgroup_*`/`pty_*`, `workspace_exec.go` + `save_artifact.go`) |
| `tool/webfetch/` | `httpfetch/fetch.go` (1145 lines), `geminifetch`, `claudefetch`, `internal/urlfilter` |
| `tool/duckduckgo/`, `tool/google/search/`, `tool/youcom/`, `tool/openviking/`, `tool/wikipedia/`, `tool/arxivsearch/` | search providers with `internal/client` subpackages and separate `go.mod` modules |
| `tool/mcp/`, `tool/mcpbroker/` | MCP client/toolset (`tool.go`, `toolset.go`, `config.go`, `utils.go`) and broker (`broker.go`, `client.go`, `config.go`, `tools.go`) |
| `tool/openapi/` | OpenAPI spec/operation/tool mapping (`openapi.go`, `openapi_spec.go`, `operation.go`, `tool.go`) |
| `tool/skill/` | skill runtime (`run.go` 2665 lines, `exec.go`, `load.go`, `select_docs.go`, `list_docs.go`, `stager.go`, `state_order.go`, `schema.go`) |
| `tool/todo/` | `todo.go` (513 lines) + `helpers.go`, `options.go`, `prompt.go` |
| `tool/taskrun/`, `tool/transfer/`, `tool/dynamicworkflow/`, `tool/toolcode/`, `tool/vision/`, `tool/email/`, `tool/awaitreply/`, `tool/okf/`, `tool/claudecode/` | task delegation, agent transfer, stdio dynamic workflow, tool-code wrapper, vision input, SMTP email (own `go.mod`), await-reply, OKF bundle tools, Claude-Code file/bash/grep/edit/notebook/pdf/web tools |
**Covers:** `tool/file/`, `tool/codeexec/`, `tool/hostexec/`, `tool/workspaceexec/`, `tool/webfetch/`, `tool/duckduckgo/`, `tool/google/`, `tool/youcom/`, `tool/openviking/`, `tool/wikipedia/`, `tool/arxivsearch/`, `tool/mcp/`, `tool/mcpbroker/`, `tool/openapi/`, `tool/skill/`, `tool/todo/`, `tool/taskrun/`, `tool/transfer/`, `tool/dynamicworkflow/`, `tool/toolcode/`, `tool/vision/`, `tool/email/`, `tool/awaitreply/`, `tool/okf/`, `tool/claudecode/`

## Top-level (root) files
| File | Claim grounded in the chunk |
|---|---|
| `AGENTS.md` (212 lines, chunk `:56325`) | Root module `trpc.group/trpc-go/trpc-agent-go`, Go 1.21; capability-oriented abstractions, compatibility-first, `gofmt`/`goimports`, Godoc-as-contract conventions |
| `.golangci.yml` (37 lines, chunk `:56237`) | Enables `govet, goimports, gofmt, revive, gocyclo, gosec, ineffassign`; `gocyclo min-complexity: 20` |
| `.coderabbit.yaml` (330 lines, chunk `:55878`) | `profile: "chill"`, chill reviews, bilingual (EN + collapsed Chinese) Go review rules, path filters excluding binaries/media |
| `.gitignore` (52 lines) / `.dockerignore` (10 lines) | Ignores extensionless files, IDE dirs, logs, coverage, `.env`, keys; docker excludes `.git`, `.env*`, `*.key/pem` |
| `.gitmodules` (5 lines) / `.typos.toml` (43 lines) | `benchmark` submodule → `trpc-group/trpc-agent-go-benchmark`; typos excludes `*.sum`, `*.pb.go`, `examples/` |
| `go.sum` (206 lines) / `NOTICE` (6 lines) / `LICENSE.original` (65 lines) / `CODE-OF-CONDUCT.md` / `CONTRIBUTORS.md` / `README.zh_CN.md` (794 lines) | Dependency hashes, license/notice records, conduct, maintainer roles, Chinese README |
**Covers:** `AGENTS.md`, `.golangci.yml`, `.coderabbit.yaml`, `.gitignore`, `.dockerignore`, `.gitmodules`, `.typos.toml`, `go.sum`, `NOTICE`, `LICENSE.original`, `CODE-OF-CONDUCT.md`, `CONTRIBUTORS.md`, `README.zh_CN.md`

> Truncation note: the chunk embeds full text only for short files; large sources are cut in-chunk (marker `... (truncated, N more characters)`) and are NOT summarized beyond their headers here — including `tool/agent/agent_tool.go`, `tool/agent/agent_tool_test.go`, `tool/agent/dynamic_tool.go`, `tool/agent/dynamic_tool_test.go`, `tool/agent/persistent_history_test.go`, `tool/arxivsearch/*`, `tool/callbacks.go`, `tool/claudecode/*`, `tool/codeexec/codeexec_test.go`, `tool/duckduckgo/*`, `tool/dynamicworkflow/*`, `tool/file/*` (most), `tool/function/function_tool.go` (tail), `tool/google/*`, `tool/hostexec/*`, `tool/mcp/*`, `tool/mcpbroker/*`, `tool/merge_test.go`, `tool/openapi/*`, `tool/openviking/*`, `tool/skill/*`, `tool/taskrun/*`, `tool/webfetch/httpfetch/*`, `tool/wikipedia/*`, `tool/workspaceexec/*`, `tool/youcom/*`, `.coderabbit.yaml` (tail), and `AGENTS.md` (tail).
**Covers:** `tool/` (function/MCP tool ecosystem) and repository root config/build files
