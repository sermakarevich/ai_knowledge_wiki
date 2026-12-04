---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Monitoring - Claude Code Docs

### Q1. What three kinds of telemetry can Claude Code export through OpenTelemetry, and which one is optional?
> [!tip]- Answer
> Claude Code exports metrics (time series), events (logs) and distributed traces. Traces are the optional one. All are set up with environment variables, starting from the quick start. See [[wiki/01-overview-and-doc-index|Overview]].

### Q2. Which variable switches telemetry on, and why must you also set a protocol?
> [!tip]- Answer
> `CLAUDE_CODE_ENABLE_TELEMETRY=1` turns it on. Claude Code has no default OTLP protocol, so you must set `OTEL_EXPORTER_OTLP_PROTOCOL` (grpc, http/json or http/protobuf) or a per-signal variable for each otlp exporter. See [[wiki/02-quick-start-and-exporters|Quick Start]].

### Q3. A developer sets their own OTLP endpoint in a repo's `.claude/settings.json`. What happens, and how can a repo still affect telemetry?
> [!tip]- Answer
> Claude Code ignores OTel exporter variables in repo settings, so a repo cannot turn telemetry on or choose a destination. It can only switch a signal off by setting its exporter selector to `none`, unless managed settings or the launch environment set that variable. See [[wiki/02-quick-start-and-exporters|Quick Start]].

### Q4. Nothing arrives at your collector. How do you debug it?
> [!tip]- Answer
> Run `claude --debug-file <path>` and look for `[3P telemetry]` errors. `[Anthropic telemetry]` lines belong to Anthropic's separate telemetry and are not a problem with your setup. Also check that `claude_code.session.count` or the `user_prompt` event shows up. See [[wiki/02-quick-start-and-exporters|Quick Start]].

### Q5. Why did some Azure Monitor endpoints reject exports, and what do mTLS setups differ in?
> [!tip]- Answer
> Versions v2.1.191 up to before v2.1.212 used chunked transfer encoding, which gave 411 or 400 errors. Later versions send Content-Length. For mTLS, http protocols use `CLAUDE_CODE_CLIENT_CERT`/`KEY`, while grpc uses the standard `OTEL_EXPORTER_OTLP_CLIENT_*` variables. See [[wiki/03-protocols-and-configuration|Protocols]].

### Q6. What must be set to enable tracing, and what is the shape of a trace?
> [!tip]- Answer
> Tracing (beta) needs `CLAUDE_CODE_ENABLE_TELEMETRY=1`, `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1` and `OTEL_TRACES_EXPORTER`. Each prompt starts a `claude_code.interaction` root span with LLM requests, hooks and tools as children. See [[wiki/03-protocols-and-configuration|Protocols]].

### Q7. How can you tell how long a tool waited for permission versus how long it actually ran?
> [!tip]- Answer
> The tool span's `duration_ms` is the whole wall-clock time. The child spans `claude_code.tool.blocked_on_user` and `claude_code.tool.execution` split it into permission wait and execution time. See [[wiki/04-metrics-and-attributes|Tool Spans]].

### Q8. How does the headers helper differ between http and grpc exporters?
> [!tip]- Answer
> `otelHeadersHelper` runs a script that prints JSON headers at startup and every 29 minutes by default. It works only for http/protobuf and http/json. grpc uses only static `OTEL_EXPORTER_OTLP_HEADERS` variables. See [[wiki/04-metrics-and-attributes|Tool Spans]].

### Q9. How do you attribute Claude Code cost to a team or cost center, and what rules apply to the values?
> [!tip]- Answer
> Set `OTEL_RESOURCE_ATTRIBUTES` such as `department=engineering,team.id=platform,cost_center=eng-123`. Values need comma-separated `key=value` pairs with no spaces, US-ASCII only, and percent-encoding for anything else. Built-in attributes like `user.id` win on collision. See [[wiki/05-custom-attributes-and-team-cost-attribution|Custom Attributes]].

### Q10. Which metrics carry cost and tokens, and what does the token `type` `input` mean?
> [!tip]- Answer
> `claude_code.cost.usage` (USD) and `claude_code.token.usage` are incremented after each API request. Token `type` is input, output, cacheRead or cacheCreation, and `input` excludes cache tokens. They can be split by model, `query_source`, speed and effort. See [[wiki/06-workflow-attributes-and-events|Metrics]].

### Q11. How do you see everything one user prompt triggered, and how do you order events reliably?
> [!tip]- Answer
> Filter events by that `prompt.id`. You get the `user_prompt`, all `api_request` and all `tool_result` events. Sort by `event.timestamp`, and use `event.sequence` only to break ties, because it can repeat or go backwards after a resume. See [[wiki/07-tracing-prompts-and-activity|Tracing Prompts]].

### Q12. When are the raw API body events logged, and how do inline and file modes differ?
> [!tip]- Answer
> They are logged only when `OTEL_LOG_RAW_API_BODIES` is set. Inline (`=1`) truncates bodies at 60 KB. File mode (`=file:<dir>`) writes untruncated bodies to files and emits a `body_ref`. See [[wiki/08-api-request-events|API Events]].

### Q13. How can you count distinct third-party plugins without learning their names?
> [!tip]- Answer
> Third-party plugin names show as `third-party` unless `OTEL_LOG_TOOL_DETAILS=1`. The `plugin_id_hash`, a deterministic hash of plugin name plus marketplace, lets you count distinct plugins. `plugin_loaded` fires once per enabled plugin at session start. See [[wiki/09-plugin-and-skill-events|Plugin Events]].

### Q14. Why shouldn't you use `subagent_completed` for subagent cost rollups?
> [!tip]- Answer
> Its `total_tokens` covers only the final request, not the whole run. Use the cost and token counters filtered to `query_source` `subagent` instead. The event is for rolling up tool use and run time. See [[wiki/10-hook-and-plugin-events|Hook Events]].

### Q15. Cost numbers in OTel look different from the invoice. Why, and how do you match the GenAI standard for input tokens?
> [!tip]- Answer
> Cost metrics are approximations, and official billing comes from the API provider. Exported `input_tokens` exclude cache tokens, so add `input_tokens`, `cache_read_tokens` and `cache_creation_tokens` to match `gen_ai.usage.input_tokens`. See [[wiki/11-managed-settings-events|Managed Settings]].

### Q16. EVALUATION: Your security team wants full audit visibility, while privacy wants minimal content leaving machines. Which settings would you recommend?
> [!tip]- Answer
> Enable telemetry through managed settings, so developers cannot redirect it, and keep the content flags off by default. Turn on `OTEL_LOG_TOOL_DETAILS` only if audits need tool and MCP detail, since it is a separate opt-in. Avoid `OTEL_LOG_RAW_API_BODIES`, which implies consent to full conversations. Add identity via `OTEL_RESOURCE_ATTRIBUTES` for API key or cloud auth, and let the SIEM do alerting. See [[wiki/12-tool-decision-events-and-usage-notes|Privacy]].

