> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Protocols, mTLS, Cardinality and Traces

**In one sentence:** Claude Code's OTLP export has protocol-specific details (Content-Length on HTTP, different mTLS variables per protocol), cardinality switches that trade metric detail for storage cost, and an opt-in beta tracing mode that links each prompt to its API calls and tool runs as one trace.

## Key points
- For http/protobuf and http/json, Claude Code sends each export with a Content-Length header; versions v2.1.191 up to before v2.1.212 used chunked transfer encoding, which Azure Monitor and similar endpoints rejected with 411 Length Required or 400 errors.
- mTLS setup depends on the protocol: http/protobuf and http/json use CLAUDE_CODE_CLIENT_CERT, CLAUDE_CODE_CLIENT_KEY (and optionally CLAUDE_CODE_CLIENT_KEY_PASSPHRASE) with NODE_EXTRA_CA_CERTS; grpc uses the standard OTEL_EXPORTER_OTLP_CLIENT_KEY / OTEL_EXPORTER_OTLP_CLIENT_CERTIFICATE with OTEL_EXPORTER_OTLP_CERTIFICATE.
- Six OTEL_METRICS_INCLUDE_* variables control metric cardinality: session ID, account UUID and resource attributes default to true; version, entrypoint and repository default to false.
- Lower cardinality generally means better performance and lower storage costs but less granular data.
- Tracing (beta) is off by default and needs both CLAUDE_CODE_ENABLE_TELEMETRY=1 and CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1, plus OTEL_TRACES_EXPORTER; span batches export every 5000 ms by default.
- Spans redact prompt text, tool input details and tool content unless OTEL_LOG_USER_PROMPTS, OTEL_LOG_TOOL_DETAILS and OTEL_LOG_TOOL_CONTENT are set to 1.
- Each user prompt starts a claude_code.interaction root span; LLM requests, hooks and tools are children, and tools have child spans for waiting on permission and for execution.
- llm_request spans carry cost-relevant data: model, speed, effort, input/output tokens, cache_read_tokens, cache_creation_tokens, duration, retries (attempt) and stop_reason.

---

## HTTP export requests
For the http/protobuf and http/json protocols, Claude Code sends each export request with a Content-Length header. Before v2.1.212, Claude Code versions from v2.1.191 onward sent these requests with chunked transfer encoding; Azure Monitor and other endpoints that require a declared length rejected them with 411 Length Required or 400 errors.

## mTLS authentication
The configuration depends on the OTLP protocol in use for that signal, set via OTEL_EXPORTER_OTLP_PROTOCOL or the per-signal override. The same configuration applies to metrics, logs, and traces.

| Protocol | Client certificate variables | Trust the collector's CA with |
|---|---|---|
| http/protobuf, http/json | CLAUDE_CODE_CLIENT_CERT, CLAUDE_CODE_CLIENT_KEY, optionally CLAUDE_CODE_CLIENT_KEY_PASSPHRASE (see Network configuration) | NODE_EXTRA_CA_CERTS |
| grpc | OTEL_EXPORTER_OTLP_CLIENT_KEY and OTEL_EXPORTER_OTLP_CLIENT_CERTIFICATE, or per-signal variants such as OTEL_EXPORTER_OTLP_METRICS_CLIENT_KEY to use a different certificate per signal | OTEL_EXPORTER_OTLP_CERTIFICATE |

For grpc, the OpenTelemetry SDK reads the standard OTLP variables directly, so existing configurations that set the per-signal metrics variables continue to work. On machines with managed settings, Claude Code may remove developer-set per-signal credentials and endpoints at startup.

## Metrics cardinality control
| Environment variable | Description | Default | Example to disable |
|---|---|---|---|
| OTEL_METRICS_INCLUDE_SESSION_ID | Include session.id and, on cloud sessions, ccr.session.id | true | false |
| OTEL_METRICS_INCLUDE_VERSION | Include app.version | false | true |
| OTEL_METRICS_INCLUDE_ACCOUNT_UUID | Include user.account_uuid and user.account_id | true | false |
| OTEL_METRICS_INCLUDE_ENTRYPOINT | Include app.entrypoint | false | true |
| OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES | Include keys from OTEL_RESOURCE_ATTRIBUTES as datapoint attributes | true | false |
| OTEL_METRICS_INCLUDE_REPOSITORY | Include vcs.* repository identity attributes on metrics and events. Requires v2.1.269 or later | false | true |

"Lower cardinality generally means better performance and lower storage costs but less granular data for analysis."

## Traces (beta)
Distributed tracing exports spans that link each user prompt to the API requests and tool executions it triggers, so a full request is one trace in your backend. Tracing is off by default. Set CLAUDE_CODE_ENABLE_TELEMETRY=1 and CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1, then OTEL_TRACES_EXPORTER. Traces reuse the common OTLP configuration for endpoint, protocol, headers, and mTLS.

| Variable | Description | Examples |
|---|---|---|
| CLAUDE_CODE_ENHANCED_TELEMETRY_BETA | Enable span tracing (required). ENABLE_ENHANCED_TELEMETRY_BETA also accepted | 1 |
| OTEL_TRACES_EXPORTER | Exporter types, comma-separated; none disables | console, otlp, none |
| OTEL_EXPORTER_OTLP_TRACES_PROTOCOL | Overrides OTEL_EXPORTER_OTLP_PROTOCOL | grpc, http/json, http/protobuf |
| OTEL_EXPORTER_OTLP_TRACES_ENDPOINT | Overrides OTEL_EXPORTER_OTLP_ENDPOINT | http://localhost:4318/v1/traces |
| OTEL_EXPORTER_OTLP_TRACES_HEADERS | Merged with OTEL_EXPORTER_OTLP_HEADERS | Authorization=Bearer token |
| OTEL_TRACES_EXPORT_INTERVAL | Span batch interval in ms (default 5000) | 1000, 10000 |

Spans redact user prompt text, tool input details, and tool content by default. Set OTEL_LOG_USER_PROMPTS=1, OTEL_LOG_TOOL_DETAILS=1, and OTEL_LOG_TOOL_CONTENT=1 to include them.

### Trace context propagation
- Bash and PowerShell subprocesses inherit a TRACEPARENT env variable (W3C trace context of the active tool span), so scripts can parent their spans under the same trace.
- When connected directly to the Anthropic API, each model request carries a W3C traceparent header set to the claude_code.llm_request span's context; the API's traceresponse header is recorded as a span link. Outbound HTTP MCP requests carry traceparent too. It is not sent to third-party providers.
- By default traceparent is sent only when ANTHROPIC_BASE_URL is unset or points at the Anthropic API (some proxies reject unknown headers); the subprocess TRACEPARENT follows the same switch. For a custom proxy, set CLAUDE_CODE_PROPAGATE_TRACEPARENT=1.
- In Agent SDK and `-p` sessions, Claude Code reads TRACEPARENT and TRACESTATE from its environment when starting each interaction span, so its spans become children of the caller's trace. Interactive sessions ignore inbound TRACEPARENT to avoid inheriting ambient values from CI or containers.
- In those sessions with TRACEPARENT set, each OTLP event log record carries trace_id and span_id, even without a traces exporter. A record emitted during an active interaction carries the interaction span's IDs (even outside its async context, e.g. a permission prompt callback or a buffered startup record); with no active interaction it carries the inbound TRACEPARENT IDs.
- Before v2.1.214, records emitted outside the span's async context carried the inbound TRACEPARENT IDs. Before v2.1.212, event records outside an active span carried no trace_id or span_id.

### Span hierarchy
Each user prompt starts a claude_code.interaction root span. API calls, tool calls, and hook executions are its children. Tool spans have two children: one for time waiting on a permission decision, one for execution. Subagent spans nest under the parent's claude_code.tool span.

```
claude_code.interaction
├── claude_code.llm_request
├── claude_code.hook                    (requires detailed beta tracing)
└── claude_code.tool
    ├── claude_code.tool.blocked_on_user
    ├── claude_code.tool.execution
    └── (Agent tool) subagent claude_code.llm_request / claude_code.tool spans
```

In Agent SDK and `claude -p` sessions, claude_code.interaction becomes a child of the caller's span when TRACEPARENT is set. When a PreToolUse hook defers a tool call, the trace context of that turn is saved; on resume, the tool's spans join that earlier turn's trace under its claude_code.interaction span.

### Span attributes
Every span carries the standard attributes plus span.type matching its name. llm_request, tool.execution and hook spans set status ERROR on failure; other spans end UNSET.

**claude_code.interaction**

| Attribute | Description | Gated by |
|---|---|---|
| user_prompt | Prompt text; `<REDACTED>` unless gate set | OTEL_LOG_USER_PROMPTS |
| user_prompt_length | Prompt length in characters | |
| interaction.sequence | 1-based counter per Claude Code process, not per session | |
| parent.source | `env` if parented under inbound TRACEPARENT, `none` if own trace. v2.1.268+ | |
| interaction.duration_ms | Wall-clock duration of the turn | |

**claude_code.llm_request**

| Attribute | Description | Gated by |
|---|---|---|
| model | Model identifier | |
| gen_ai.system | Always anthropic | |
| gen_ai.request.model | Same as model | |
| query_source | Subsystem that issued the request, e.g. repl_main_thread or a subagent name | ENABLE_BETA_TRACING_DETAILED |
| query_source_safe | Bounded form of query_source (e.g. agent.builtin.general-purpose; `:` becomes `.`; user-named agents appear as agent.custom). v2.1.268+ | |
| agent_id | Subagent/teammate identifier; absent on main session | |
| parent_agent_id | Spawning agent; absent for main session and agents spawned directly from it | |
| workflow.run_id | Workflow tool run ID, prefixed wf_ | |
| workflow.name | Workflow name; user-authored names replaced with custom | OTEL_LOG_TOOL_DETAILS |
| speed | fast or normal | |
| effort | low, medium, high, xhigh, or max; absent if no effort level sent. v2.1.274+ | |
| llm_request.context | interaction, tool, or standalone | |
| duration_ms | Wall-clock including retries | |
| ttft_ms | Time to first token (ms) | |
| first_content_ms | Request start to first content block of the successful attempt; absent on non-streaming fallback. v2.1.268+ | |
| input_tokens | Excludes cache reads/writes, which are in cache_read_tokens and cache_creation_tokens | |
| output_tokens | Output token count | |
| cache_read_tokens | Tokens read from prompt cache | |
| cache_creation_tokens | Tokens written to prompt cache | |
| request_id | API request ID (same as request_id event attribute) | |
| gen_ai.response.id | Same as request_id | |
| client_request_id | Client-generated x-client-request-id of final attempt | |
| attempt | Total attempts for this request | |
| success | true or false | |
| status_code | HTTP status code on failure | |
| error | Error message on failure | |
| error_class | Short class such as api_timeout or server_overload. v2.1.268+ | |
| response.has_tool_call | true if response had tool-use blocks | |
| stop_reason | end_turn, tool_use, max_tokens, stop_sequence, pause_turn, or refusal | |
| gen_ai.response.finish_reasons | Same as stop_reason, as string array | |

Each retry attempt is also recorded as a gen_ai.request.attempt span event with attempt and client_request_id attributes.

**claude_code.tool** (continues in the next chunk)

| Attribute | Description |
|---|---|
| tool_name | Tool name |
| tool_name_safe | No user-chosen names: built-in names verbatim; MCP tools appear as mcp_other, except fixed shapes such as playwright browser_* tools. v2.1.268+ |

**Covers:** from "For the http/protobuf and http/json protocols" through the start of the claude_code.tool span attributes (tool_name, tool_name_safe)
