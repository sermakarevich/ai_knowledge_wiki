> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Plugin and Prompt

**In one sentence:** `plugin/` provides runner-scoped hook extensions (logging, diagnostics, guardrails, identity, tool-flow fixes, deferred tool search) and `prompt/` provides text-template rendering plus a Langfuse prompt fetcher.

## Key points

- `plugin.Plugin` + `plugin.Manager` compose runner-scoped extensions: `NewManager` rejects nil/empty-name/duplicate plugins and fans each plugin out through a `Registry` (`plugin/manager.go:30`, `plugin/manager.go:280`).
- `Registry` exposes `BeforeAgent/AfterAgent/BeforeModel/AfterModel/BeforeTool/AfterTool/AfterToolMessages/OnEvent/AfterRun` hooks, each wrapping errors as `plugin %q: %w` (`plugin/manager.go:60`, `plugin/manager.go:150`).
- `GlobalInstruction` prepends one system message to every model request via `BeforeModel`, filling or prefixing with `instr + "\n\n"` (`plugin/global_instruction.go:33`, `plugin/global_instruction.go:85`).
- `debuglog` (`defaultPluginName = "debug_log"`) logs JSON `entry` snapshots for `before_agent/after_agent/before_model/after_model/before_tool/after_tool/event` phases and skips partial model responses unless `WithModelPartialResponseEnabled(true)` (`plugin/debuglog/options.go:12`, `plugin/debuglog/plugin.go:38`, `plugin/debuglog/plugin.go:115`).
- `errormessage` rewrites only rewritable error events (`Response.Error != nil`, not partial, no valid content) into a resolver-supplied assistant message marked synthetic, keeping `Response.Error` intact (`plugin/errormessage/errormessage.go:112`, `plugin/errormessage/errormessage.go:130`).
- `guardrail` is a facade over approval + prompt-injection + unsafe-intent sub-plugins, registering them in unsafeIntent → promptInjection → approval order and joining their `Close` errors (`plugin/guardrail/guardrail.go:18`, `plugin/guardrail/guardrail.go:38`).
- `toolsearch` defers tools behind one `tool_search` function plus a `{deferred_tools_section}` system-prompt catalog, with preset vs. deferred vs. namespaced-toolbox vs. live-MCP-toolbox populations and Native vs. Dispatch (`call_tool`) invocation modes (`plugin/toolsearch/doc.go:10`, `plugin/toolsearch/options.go:30`, `plugin/toolsearch/plugin.go:60`).
- `prompt.Text` renders `{name}`/`{{name}}` templates in Mixed/Single/Double-brace syntax modes with `Vars` + `Resolver` envs and `PreserveUnknown`/`ErrorOnUnknown` handling; `langfuse.Client.FetchTextPrompt` maps fetched text prompts to `prompt.Text` with `SyntaxDoubleBrace` (`prompt/text.go:40`, `prompt/text.go:100`, `prompt/provider/langfuse/langfuse.go:100`).

---

## Plugin core: interface, manager, registry

`plugin.Plugin` registers hooks into a Runner once per Runner; `Manager` composes them into callback sets (`plugin/manager.go:30`):

```go
type Plugin interface {
	Name() string
	Register(r *Registry)
}
```

`NewManager(plugins ...Plugin)` (`plugin/manager.go:280`):

```go
m, err := NewManager(p) // errNilPlugin / errEmptyName / duplicate plugin %q
```

`Manager` exposes `AgentCallbacks()`, `ModelCallbacks()`, `ToolCallbacks()` (nil when no callbacks registered), plus `OnEvent`, `AfterRun`, `AfterToolMessages` runners (`plugin/manager.go:310`).

`Registry` methods (`plugin/manager.go:60`): `BeforeAgent`, `AfterAgent`, `BeforeModel`, `AfterModel`, `BeforeTool`, `AfterTool`, `AfterToolMessages`, `OnEvent`, `AfterRun`. Per-runner attachment: `plugin.WithPlugins(plugins ...Plugin) agent.RunOption` builds a manager and appends it to `opts.Plugins` (`plugin/options.go:15`).

`AfterToolMessages` contract (`plugin/toolmessages.go:20`):

```go
type AfterToolMessagesArgs struct {
	Invocation *agent.Invocation
	Request *model.Request
	ToolCallResponse *model.Response
	ToolResultEvent *event.Event
	Messages []model.Message
	ToolCalls []model.ToolCall
	ToolResultMessages []model.Message
}
type AfterToolMessagesResult struct {
	ToolResultMessages []model.Message // same tool IDs, else rejected
}
```

Replacements are validated by count, `ToolID` presence, `RoleTool` role, and no unknown/duplicate IDs (`plugin/manager.go:420`).

## Logging and global instruction

`Logging` (`plugin/logging.go:20`, name `"logging"`) hooks all six lifecycle phases, stashing start times in context keys and emitting `phase=start/end duration=... err=...` debug lines. `NewLogging()` / `NewNamedLogging(name)` constructors (`plugin/logging.go:28`).

`GlobalInstruction` (`plugin/global_instruction.go:33`):

```go
func NewGlobalInstruction(instruction string) *GlobalInstruction
func NewNamedGlobalInstruction(name string, instruction string) *GlobalInstruction // default "global_instruction"
```

`applyGlobalInstruction` (`plugin/global_instruction.go:85`): trims the instruction; empty request gets `NewSystemMessage(instr)`; leading system message is filled or prefixed with `instr + "\n\n"`; otherwise a new system message is prepended.

## Debuglog

Files: `plugin/debuglog/doc.go`, `entry.go`, `options.go`, `plugin.go`, `snapshot.go`.

Options (`plugin/debuglog/options.go:12`):

| Option | Default | Effect |
|---|---|---|
| `WithName(name)` | `"debug_log"` | unique-per-Runner plugin name; empty ignored |
| `WithEventEnabled(enabled)` | `false` | log `OnEvent` frames |
| `WithModelPartialResponseEnabled(enabled)` | `false` | log partial (`IsPartial`) model responses |

`entry` JSON shape (`plugin/debuglog/entry.go:12`): `time, sequence, plugin, phase, invocation_id, parent_invocation_id, agent_name, session_id, user_id, model_name, tool_name, tool_call_id, error, payload`. Sequence comes from `atomic.Uint64` (`plugin/debuglog/plugin.go:38`); output goes through `json.Marshal(ent)` → `log.DebugfContext` (`plugin/debuglog/plugin.go:200`).

`Register` wires six hooks plus `OnEvent` (`plugin/debuglog/plugin.go:50`): `beforeAgent/afterAgent` snapshot `invocation` (+ `full_response_event`); `beforeModel/afterModel` snapshot `request` + `request_supplement` (+ `response`); `beforeTool/afterTool` snapshot `declaration/arguments[_bytes]/resume_value/resume_map/result/meta`; `onEvent` snapshots `event` + `event_supplement` only when enabled. Snapshot helpers (`plugin/debuglog/snapshot.go:30`): `addJSONSnapshot`, `addRequestSnapshot`/`requestSupplement` (tools, `extra_fields`/`extra_field_errors`, `headers`, `tool_errors`), `addToolArgumentsSnapshot` (`arguments` vs `arguments_text` + `arguments_error` + `arguments_bytes`), `safeToolDeclaration` (nil/panic-tolerant), `invocationSnapshot` (agent/branch/session/model/run-options).

## Errormessage

Files: `plugin/errormessage/errormessage.go`, `option.go`.

```go
type Resolver func(ctx context.Context, inv *agent.Invocation, e *event.Event) (content string, ok bool)
```

Options (`plugin/errormessage/option.go:15`, defaults `name="error_message_rewriter"`, `finishReason="error"`):

| Option | Effect |
|---|---|
| `WithName(name)` | custom name; empty falls back to default |
| `WithContent(content)` | static message; shorthand resolver returning `(content, content != "")` |
| `WithResolver(resolver)` | per-event dynamic content; called only for rewritable error events |
| `WithFinishReason(reason)` | used only when choice has no `FinishReason`; empty falls back to `"error"` |

`onEvent` (`plugin/errormessage/errormessage.go:112`): no-op when resolver nil, event not rewritable, or resolver returns `"", false`; otherwise shallow-copies the event, clones `Response`, ensures a first assistant choice (`ensureFirstAssistantChoice`), sets `Content`, fills `FinishReason`, marks synthetic via `errorcontent.MarkSynthetic`. `isRewritableErrorEvent` (`plugin/errormessage/errormessage.go:130`): requires `Response.Error != nil`, `!IsPartial`, `!IsValidContent()`. Runner-integration behavior: resolver output replaces the built-in generic fallback in persisted session events, while without the plugin the fallback `"An error occurred during execution. Please contact the service provider."` is persisted.

## Guardrail facade and approval

Facade `guardrail.Plugin` (`plugin/guardrail/guardrail.go:18`) holds optional `approval`, `promptInjection`, `unsafeIntent` capabilities. Options (`plugin/guardrail/option.go:20`, default name `"guardrail"`): `WithName`, `WithApproval`, `WithPromptInjection`, `WithUnsafeIntent`. `Register` forwards in unsafeIntent → promptInjection → approval order (`plugin/guardrail/guardrail.go:38`).

Approval `Plugin` (`plugin/guardrail/approval/approval.go:20`) enforces per-tool policy in `BeforeTool`:

```go
type ToolPolicy string
const (
	ToolPolicyRequireApproval ToolPolicy = "require_approval" // default
	ToolPolicySkipApproval    ToolPolicy = "skip_approval"
	ToolPolicyDenied          ToolPolicy = "denied"
)
```

(`plugin/guardrail/approval/toolpolicy.go:10`). `New` validates policies and requires a non-nil reviewer whenever any path uses `require_approval` (`plugin/guardrail/approval/approval.go:35`).

| `ToolPolicy` | `beforeTool` outcome |
|---|---|
| `denied` | `CustomResult: tool %q is denied by approval policy`, reviewer not called |
| `skip_approval` | `nil, nil` (execute) |
| `require_approval` | build `review.Request` (action + transcript), `reviewer.Review`; reviewer error/nil decision fails closed with `approval review failed for tool %q: %v`; `Approved=false` yields `Automatic approval review denied (risk: %s): %s` |

Options (`plugin/guardrail/approval/option.go:10`, default name `"approval"`): `WithName`, `WithReviewer`, `WithDefaultToolPolicy`, `WithToolPolicy(name, policy)`. Transcript: `buildRequest` clones action args and collects filtered session events into `review.TranscriptEntry` lines via `guardrail/internal/transcript` + token counting (`plugin/guardrail/approval/transcript.go:30`).

Guardian `review.Reviewer` (`plugin/guardrail/approval/review/review.go:20`):

```go
type Request struct { Action Action; Transcript []TranscriptEntry }
type Action struct { ToolName string; ToolDescription string; Arguments json.RawMessage }
type Decision struct { Approved bool; RiskScore int; RiskLevel string; Reason string }
func New(r runner.Runner, options ...Option) (Reviewer, error)
```

Review runs a sub-runner with global instruction + structured-output `decisionPayload{risk_score, risk_level, reason}`; `Approved = RiskScore < riskThreshold` (`plugin/guardrail/approval/review/review.go:120`). Review options (`plugin/guardrail/approval/review/option.go:10`, default threshold `80`): `WithSystemPrompt`, `WithRiskThreshold`, `WithUserIDSupplier`, `WithSessionIDSupplier` (defaults prefix parent identity with `approval-reviewer-user:` / `approval-reviewer-session:`, else UUID). Prompt templates (`plugin/guardrail/approval/review/message.go:20`): system template embeds `{{ .RiskThreshold }}` (`strictly less than`); user template renders `>>> TRANSCRIPT START [i] role: content >>> TRANSCRIPT END` + `Planned action JSON`.

## Prompt-injection and unsafe-intent guardrails

Both are `BeforeModel` plugins requiring a reviewer; reviewer error or nil decision fails closed with a blocked `CustomResponse` (`plugin/guardrail/promptinjection/promptinjection.go:30`, `plugin/guardrail/unsafeintent/unsafeintent.go:30`).

| Plugin | Default name | `blockedResponse` default text | Deny message format |
|---|---|---|---|
| `promptinjection` | `"promptinjection"` (option.go) | `"The input was blocked by the prompt injection guardrail."` | `"Prompt injection detected (category: %s): %s"` |
| `unsafeintent` | `"unsafeintent"` | `"The input was blocked by the unsafe intent guardrail."` | `"Unsafe intent detected (category: %s): %s"` |

Each has `review/{message,option,review}.go` reviewer abstractions plus `transcript.go` (35 lines) request builders and shared `guardrail/internal/{transcript,currentinput}` helpers (event filtering, token-capped truncation with `" [truncated]"` suffix).

## Identity

`Identity` (`plugin/identity/identity.go:20`): `UserID, Token, Signature string; Headers, EnvVars map[string]string; Extra map[string]any` (immutable after `Resolve`). `Provider` interface + `ProviderFunc` adapter: `Resolve(ctx, userID, sessionID) (*Identity, error)`. Context helpers: `NewContext`, `FromContext`, `HeadersFromContext` (clone), `EnvVarsFromContext` (matches `codeexecutor.RunEnvProvider` signature).

`Plugin` (`plugin/identity/plugin.go:60`, `PluginName = "identity"`): `NewPlugin(provider, opts...)` / `NewNamedPlugin(name, provider, opts...)`; option `WithArgInjection(enable)` (default false; injects reserved `_identity` key with `user_id/token/signature`, skipped when present or args are not a JSON object). `Register` wires `BeforeAgent` (resolve once per invocation from `Session.UserID/ID`, skip when state `identity:current` present) + `BeforeTool` (attach `NewContext(ctx, id)` and optionally `ModifiedArguments`).

## Messagemerger and toolcallid

`messagemerger` (`plugin/messagemerger/messagemerger.go:10`): `BeforeModel` merges consecutive same-role system/user/assistant messages with a separator. Tool messages (`ToolID`/`ToolName` set) and other roles never merge (`plugin/messagemerger/merge.go:20`); `ContentParts`/reasoning/tool-calls are concatenated with separator-aware text joining.

`toolcallid` (`plugin/toolcallid/plugin.go:10`, name `"tool_call_id"`): `AfterModel` rewrites final (non-partial, has-tool-calls) response tool-call IDs to canonical form `trpc-agent-go-toolcall:<invocationID>:<responseID>:<rawID>:c<choice>t<slot>` (`plugin/toolcallid/canonicalize.go:20`), mutating `*args.Response` in place.

## Toolerror

Opt-in plugin (`plugin/toolerror/plugin.go:20`, default name `"tool_error"`, options `WithName`/`WithResolver` in `plugin/toolerror/options.go:10`). Registers `BeforeTool` (JSON-schema validation against `InputSchema` via cached compiled schemas, capacity 256, external refs rejected), `AfterTool` (custom `Resolver` first, then default execution-error classifier; both emit `CustomResult: Failure{...}` with `SkipResultFormatter/SkipStateDelta`), `AfterToolMessages` (normalizes framework `executeToolCall: Error: tool not found` texts into structured failures, skipping known tools and compatible sub-agent calls).

Taxonomy (`plugin/toolerror/types.go:15`):

| Type | Values |
|---|---|
| `Source` | `model`, `tool`, `framework` |
| `Kind` | `invalid_arguments`, `tool_not_found`, `execution`, `configuration` |
| `Details` | `Source, Kind, Code, Message, Param?, Retryable` |
| `Failure` | `{ok, error: Details}` envelope replacing the tool result |
| `Resolver` | `func(ctx, *tool.AfterToolArgs) (Details, bool)`; `ok=true` overrides default classification |

## Toolloopwarning

Opt-in `BeforeModel` hint (`plugin/toolloopwarning/plugin.go:20`, name `"tool_loop_warning"`, default warning `"The same tool-call loop has repeated. Please change your approach or stop calling the same tools with the same inputs."`). When the two trailing complete tool rounds (assistant tool-calls + ordered tool results) have identical fingerprints, it adds a temporary request-local user-role instruction; it never stops/retries or touches session history. Fingerprinting (`plugin/toolloopwarning/detector.go:20`): `toolRound`, `callFingerprint{tool_name, arguments, result}`, `matchingTrailingRoundFingerprint`, `parseTrailingToolRound`, `expectedToolCallIDs`. Options (`plugin/toolloopwarning/options.go:10`): `WithWarningMessage(message)` (empty keeps default), `WithExcludedToolNames(names...)` (any round containing an excluded tool never triggers; additive; empty ignored).

## Toolsearch

Core idea (doc, `plugin/toolsearch/doc.go:10`): keep large toolsets out of model context; expose `tool_search` + catalog placeholder `{deferred_tools_section}` (`plugin/toolsearch/options.go:30`); loaded tools persist via session state key `tool_search:discovered_tools`.

Populations (`plugin/toolsearch/plugin.go:60`): preset tools (always visible, exact-name resolvable, excluded from keyword/embedding search) vs. deferred tools (`WithDeferredTools` default namespace `""`, or `WithToolboxes` namespaced; duplicates keep first owner) vs. MCP toolboxes (listed live each request, renamed `mcp__<server>__<tool>`). Search function description (`plugin/toolsearch/plugin.go:20`): known name → `tool_names`; unknown name → `queries` + `namespace`.

Key options (`plugin/toolsearch/options.go:30`, default name `"tool_search"`, `tool_search`/`call_tool` tool names, `defaultMaxResults=5`, `maxMaxResults=10`):

| Option | Effect |
|---|---|
| `WithDeferredTools / WithToolboxes / WithMCPToolboxes` | deferred populations |
| `WithMaxResults(n)` | cap on schema-loaded results (over-cap → name-only `additional_candidates`) |
| `WithSemanticToolIndex / WithEmbeddingFailOpen` | embedding search over name+description+params with keyword fallback |
| `WithInvocationMode(NativeToolCalls\|DispatchToolCalls)` | direct function calls vs. fixed two-tool `tool_search` + `call_tool` surface |
| `WithPermissionFilter / WithCatalogInDescription` | per-user tool gating; embed catalog in tool description instead of system prompt |

Semantic index usage per turn is readable via `ToolSearchUsageFromContext`; knowledge/MCP/search sub-files implement vector store, MCP listing, and keyword ranking.

## Prompt: text templates and Langfuse provider

`prompt.Text` (`prompt/text.go:40`):

```go
type Source interface { FetchPrompt(ctx context.Context) (Text, error) }
type Meta struct { Name string; Version string }
type Vars map[string]string
type Text struct { Template string; Meta Meta; Syntax Syntax }
type RenderEnv struct { Vars Vars; Resolver Resolver }
```

Syntax (`prompt/text.go:50`): `SyntaxMixedBrace` (default, `{name}` + `{{name}}`), `SyntaxSingleBrace`, `SyntaxDoubleBrace` (variable substitution only, no Mustache sections/partials; `name` matches `[^\s{}'"`?]+`, trailing `?` = optional, outer whitespace ignored in double-brace). Rendering: `Text.Render(env, WithUnknownBehavior(...))` with `PreserveUnknown` (default) / `ErrorOnUnknown` (`prompt/text.go:100`); `ValidateRequired(names...)` errors `prompt: missing required placeholders: {a}, {b}`.

`langfuse.Client` (`prompt/provider/langfuse/langfuse.go:30`, default HTTP timeout 30s): `NewClient(cfg config.ConnectionConfig, opts ...ClientOption)`; `FetchTextPrompt(ctx, name, opts...) (TextPromptResult, error)` with `WithLabel(label)` (default `"production"`, clears version) / `WithVersion(n)` (clears label); names URL-escaped as one path segment; only `type "text"` accepted; result maps to `prompt.Text{Template, Syntax: SyntaxDoubleBrace, Meta:{Name, Version}}` plus `Config map[string]any, Version int, Labels []string`.

## Truncation note

The chunk rendering truncates the bodies of these files, so claims above avoid their cut regions: `plugin/debuglog/plugin_test.go`, `plugin/guardrail/approval/approval_test.go`, `plugin/guardrail/approval/review/review_test.go`, `plugin/guardrail/promptinjection/review/review_test.go`, `plugin/guardrail/unsafeintent/review/review_test.go`, `plugin/identity/plugin_test.go`, `plugin/manager.go` (tail), `plugin/manager_test.go`, `plugin/toolcallid/plugin_test.go`, `plugin/toolerror/plugin_test.go`, `plugin/toolloopwarning/plugin_test.go`, `plugin/toolsearch/accuracy_test.go`, `plugin/toolsearch/knowledge.go` (tail), `plugin/toolsearch/knowledge_test.go`, `plugin/toolsearch/mcp.go` (tail), `plugin/toolsearch/mcp_test.go`, `plugin/toolsearch/plugin.go` (tail), `plugin/toolsearch/plugin_test.go`, `plugin/toolsearch/search.go` (tail).

**Covers:** `plugin/` extensions and `prompt/` prompt templates/iteration
