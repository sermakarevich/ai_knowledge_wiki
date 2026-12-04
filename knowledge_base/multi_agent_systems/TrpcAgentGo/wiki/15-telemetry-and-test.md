> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Telemetry and Test
**In one sentence:** `telemetry/` provides OpenTelemetry tracing, metrics, semantic-convention keys, and Langfuse export while `test/` provides end-to-end server and session harnesses with mock models.
## Key points
- `telemetry/appid` captures the first Runner's app/agent names via `RegisterRunner(appName, agentName)` and falls back to the process basename when unset (`telemetry/appid/appid.go:48`, `telemetry/appid/appid.go:60`, `telemetry/appid/appid.go:89`).
- `telemetry/errs` converts any error to `*model.ResponseError` with `ToResponseError`, preserving the outer message and structured `Type`/`Code` fields (`telemetry/errs/errs.go:183`).
- `telemetry/trace` starts OTel tracing with `Start(ctx, opts...)` supporting gRPC (default) and HTTP protocols, `WithEndpoint`/`WithEndpointURL`/`WithProtocol`/`WithHeaders`/`WithServiceName|Namespace|Version`/`WithResourceAttributes`, and span-attribute-policy install/restore (`telemetry/trace/trace.go:247`, `telemetry/trace/trace.go:325`, `telemetry/trace/span_attribute_policy.go:4005`).
- `telemetry/metric` initializes four meters (`chat`, `execute_tool`, `invoke_agent`, `workflow`) via `InitMeterProvider` with dynamic histograms whose buckets can be replaced at runtime by `SetHistogramBuckets(meterName, metricName, boundaries)` (`telemetry/metric/metric.go:2948`, `telemetry/metric/metric.go:3057`, `telemetry/metric/histogram/histogram.go:2799`).
- `telemetry/langfuse` transforms OTel spans to Langfuse observations (`agent`/`generation`/`tool`/`chain`) in `transformSpan`/`transformInvokeAgent`/`transformCallLLM`, ships them over OTLP HTTP to `/api/public/otel/v1/traces` via `Start`, and truncates observation leaf values via `WithObservationLeafValueMaxBytes` (`telemetry/langfuse/exporter.go:1114`, `telemetry/langfuse/tracer.go:2129`, `telemetry/langfuse/config.go:740`).
- `telemetry/semconv` fixes metric, trace, workflow, embedding, and server key names such as `gen_ai.client.token.usage`, `gen_ai.input.messages.otel`, and `gen_ai.workflow.id` (`telemetry/semconv/metrics/metrics.go:3639`, `telemetry/semconv/trace/trace.go:3810`, `telemetry/semconv/trace/workflow.go:3923`).
- `telemetry/tracetransform` adapts OTel SDK spans/attributes/resources/scopes to OTLP protos with `Spans`, `KeyValues`/`Value`, `Resource`, and `InstrumentationScope`, adapted from OpenTelemetry Go per `NOTICE.txt` (`telemetry/tracetransform/span.go:5510`, `telemetry/tracetransform/attribute.go:4954`, `telemetry/tracetransform/NOTICE.txt:4904`).
- `test/` is a separate module (`module trpc.group/trpc-go/trpc-agent-go/test`) with `QueueModel` FIFO mock plus A2A v0/v1 matrix, AG-UI SSE, and session-externalization E2E suites across inmemory/redis/mongodb backends (`test/go.mod:7394`, `test/mock_model.go:7659`, `test/a2a_server_e2e_test.go:6280`, `test/session_externalization_e2e_test.go:7903`).
---
## App identity (`telemetry/appid`)
`RegisterRunner` records defaults once and tracks every pair (`telemetry/appid/appid.go:48`):
```go
func RegisterRunner(appName, agentName string) {
	once.Do(func() { first = Info{App: appName, Agent: agentName} })
	k := appName + pairSepStr + agentName
	mu.Lock()
	seen[k] = struct{}{}
	mu.Unlock()
}
```
`DefaultApp()` returns `first.App` or `procName()`; `DefaultAgent()` returns `first.Agent` or `procName()` (`telemetry/appid/appid.go:60`, `telemetry/appid/appid.go:68`). `Runners()` snapshots all seen pairs by splitting on `"\x1f"` (`telemetry/appid/appid.go:76`). `procName()` uses `os.Executable()` basename, then `os.Args[0]` basename, then `"unknown"` (`telemetry/appid/appid.go:89`).

## Error mapping (`telemetry/errs`)
Single helper (`telemetry/errs/errs.go:183`):
```go
var ToResponseError = func(err error) *model.ResponseError {
	respErr := model.ResponseErrorFromError(err, "")
	if respErr == nil {
		return nil
	}
	respErr.Message = err.Error()
	return respErr
}
```
Returns `nil` for `nil`; otherwise outer `err.Error()` overwrites `Message` while `Type`/`Code` (e.g. `model.ErrorTypeAPIError`, `"429"`) are preserved (`telemetry/errs/errs_test.go:215`, `telemetry/errs/errs_test.go:221`).

## Langfuse export (`telemetry/langfuse`)
Attribute vocabulary (`telemetry/langfuse/attribute.go:262`):
```go
traceName      = "langfuse.trace.name"
traceUserID    = "langfuse.user.id"
observationType = "langfuse.observation.type"
observationUsageDetails = "langfuse.observation.usage_details"
```
Observation types include `event`, `span`, `generation`, `agent`, `tool`, `chain`, `retriever`, `evaluator`, `embedding`, `guardrail` (`telemetry/langfuse/attribute.go:290`). `usageDetails` carries `input`, `output`, `input_cached`, `input_cache_read`, `input_cache_creation` with `normalized()` making buckets mutually exclusive and `empty()` detecting all-zero (`telemetry/langfuse/attribute.go:309`, `telemetry/langfuse/attribute.go:328`).

Shared connection config (`telemetry/langfuse/config/config.go:566`):
```go
type ConnectionConfig struct {
	PublicKey string
	SecretKey string
	BaseURL   string
}
```
| Constructor | Env vars | Behavior |
|---|---|---|
| `config.FromEnv()` (`telemetry/langfuse/config/config.go:579`) | `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`, `LANGFUSE_BASE_URL`, `LANGFUSE_HOST` fallback | `HOST` → base URL via `hostToBaseURL`; `localhost`/`127.0.0.1` get `http://`, else `https://` (`telemetry/langfuse/config/config.go:591`) |

Exporter-side options (`telemetry/langfuse/config.go:694`): `WithSecretKey(secretKey)`, `WithPublicKey(publicKey)`, `WithHost(host)`, `WithInsecure()`, `WithObservationLeafValueMaxBytes(maxBytes)`. Env loader `newConfigFromEnv()` reads `LANGFUSE_SECRET_KEY`, `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_HOST`, `LANGFUSE_INSECURE=="true"`, `LANGFUSE_OBSERVATION_LEAF_VALUE_MAX_BYTES` (`telemetry/langfuse/config.go:764`).

`Start(ctx, opts...)` applies env defaults, then options, calls `setObservationMaxBytes` early, errors when secret/public/host are missing, and posts OTLP HTTP with `Basic base64(pk:sk)` auth to `/api/public/otel/v1/traces` (`telemetry/langfuse/tracer.go:2129`):
```go
otlptracehttp.WithURLPath("/api/public/otel/v1/traces")
```
`transformSpan` dispatches on `gen_ai.operation.name` to `transformInvokeAgent` (type `agent`, drops token-usage keys to avoid Langfuse double-count), `transformCallLLM` (type `generation`, builds `observation.input`/`observation.output`, `observation.model_parameters` from `generation_config`, normalized `observation.usage_details`), `transformExecuteTool`, `transformWorkflow` (`telemetry/langfuse/exporter.go:1114`, `telemetry/langfuse/exporter.go:1143`, `telemetry/langfuse/exporter.go:1203`). `ExportSpans` runs `tracetransform.Spans(ss)` then `transform(...)` then `UploadTraces` (`telemetry/langfuse/exporter.go:1073`).

`baggageBatchSpanProcessor` copies baggage members onto spans at `OnStart` only when `defaultLangfuseTraceAttributeFilter` passes: `langfuse.user.id`/`user.id`, `langfuse.session.id`/`session.id`, `langfuse.version`, `langfuse.release`, `langfuse.trace.tags`, `langfuse.trace.metadata.*` (`telemetry/langfuse/spanprocessor.go:1854`, `telemetry/langfuse/spanprocessor.go:1876`).

Truncation (`telemetry/langfuse/truncate.go:2370`): atomic `observationMaxBytes`, default `-1` (disabled); `nil`/negative disables, `0` truncates everything, `>0` caps each JSON leaf/plain string via `truncateStringBytes` with `…[truncated]…` marker and UTF-8-safe head/tail split (`telemetry/langfuse/truncate.go:2383`, `telemetry/langfuse/truncate.go:2404`, `telemetry/langfuse/truncate.go:2415`).

## Metrics (`telemetry/metric`)
`InitMeterProvider(mp)` creates `ChatMeter`, `ExecuteToolMeter`, plus `initInvokeAgentMetrics`/`initWorkflowMetrics` (`telemetry/metric/metric.go:2948`). Chat meter registers request counter plus dynamic histograms for token usage, operation duration, server time-to-first-token, legacy client time-to-first-token, time-per-output-token, output-token-per-time (`telemetry/metric/metric.go:2956`). `SetHistogramBuckets(meterName, metricName, boundaries)` routes to per-meter setters; unknown meter/metric returns an error (`telemetry/metric/metric.go:3057`). `DynamicFloat64Histogram`/`DynamicInt64Histogram` wrap OTel histograms, `Record` under `RLock`, `SetBuckets` recreates the instrument (old data not migrated) (`telemetry/metric/histogram/histogram.go:2746`, `telemetry/metric/histogram/histogram.go:2799`, `telemetry/metric/histogram/histogram.go:2827`).

`genai_workflow_zh.md` drafts `trpc_agent_go.internal.workflow` with histograms `gen_ai.client.operation.duration` and `gen_ai.workflow.elapsed_time` (seconds), dimensions `gen_ai.operation.name=workflow`, `gen_ai.system`, `gen_ai.app.name`, `gen_ai.user.id`, `gen_ai.agent.id`, `gen_ai.workflow.id/name/type`, `gen_ai.workflow.elapsed.from/to`, `error.type`, and workflow types `function|llm|tool|agent|join|router|graph` (`telemetry/metric/genai_workflow_zh.md:2619`, `telemetry/metric/genai_workflow_zh.md:2633`, `telemetry/metric/genai_workflow_zh.md:2650`).

## Semantic conventions (`telemetry/semconv`)
Metrics keys (`telemetry/semconv/metrics/metrics.go:3618`): `gen_ai.token.type`, `gen_ai.client.token.usage`, `gen_ai.client.operation.duration`, `gen_ai.workflow.elapsed_time`, `gen_ai.server.time_to_first_token`, meters `trpc_agent_go.internal.chat|execute_tool|workflow|invoke_agent` (`telemetry/semconv/metrics/metrics.go:3680`). Trace keys (`telemetry/semconv/trace/trace.go:3757`): `trpc.go.agent.event_id|invocation_id|llm_request|llm_response`, `gen_ai.operation.name`, `gen_ai.input.messages` (legacy) vs `gen_ai.input.messages.otel`, `gen_ai.output.messages` vs `gen_ai.output.messages.otel`, usage keys `gen_ai.usage.input_tokens[.cached|.cache_read|.cache_creation]`, tool keys `gen_ai.tool.name|call.id|call.arguments|call.result`, `error.type|error.message`. Workflow keys (`telemetry/semconv/trace/workflow.go:3921`): `gen_ai.workflow.name|id|type|request|response`. Embedding keys (`telemetry/semconv/trace/embedding.go:3704`): `gen_ai.request.encoding_formats`, `gen_ai.embeddings.dimension.count|request|response`. Server keys (`telemetry/semconv/trace/server.go:3732`): `server.address`, `server.port`.

## Tracing entrypoint (`telemetry/trace`)
Globals `TracerProvider = noop.NewTracerProvider()` and `Tracer = instrumentationTracer(TracerProvider)` (`telemetry/trace/trace.go:4232`). `Start` defaults `protocol` to gRPC, resolves endpoint via `tracesEndpoint(protocol)` (`localhost:4317` gRPC, `localhost:4318` HTTP) honoring `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` over `OTEL_EXPORTER_OTLP_ENDPOINT`, builds resource merging `resource.Default()` with `WithFromEnv|WithHost|WithTelemetrySDK` plus options, then inits gRPC or HTTP provider (`telemetry/trace/trace.go:4247`, `telemetry/trace/trace.go:4442`, `telemetry/trace/trace.go:4407`).

| Option (`telemetry/trace/trace.go:4325`) | Sets |
|---|---|
| `WithEndpoint(endpoint)` | `tracesEndpoint` (`host:port`, no scheme) |
| `WithEndpointURL(endpointURL)` | full URL split by `parseEndpointURL` into host:port + path |
| `WithProtocol(protocol)` | `"grpc"` (default) or `"http"` |
| `WithServiceName/WithServiceNamespace/WithServiceVersion` | resource attrs; env `OTEL_SERVICE_NAME` / `OTEL_RESOURCE_ATTRIBUTES` take precedence |
| `WithResourceAttributes(attrs...)` | appended custom attrs, override same-key env attrs |
| `WithHeaders(headers)` | exporter headers |
| `WithSpanAttributePolicy(...)` | installs policy; restored on `clean()` |

Span-attribute policy (`telemetry/trace/span_attribute_policy.go:3985`): `WithAttributeRule(op, key, opts...)` with `Drop()` (skip marshal), `Omit()` (envelope without content), `MaxBytes(n)`, `Truncate(n)`; `SetSpanAttributePolicy` installs globally (`telemetry/trace/span_attribute_policy.go:4030`, `telemetry/trace/span_attribute_policy.go:4062`). Operations `OperationChat|InvokeAgent|Workflow|ExecuteTool`; keys `AttrLLMRequest|AttrLLMResponse|AttrInputMessages|AttrInputMessagesOTel|AttrOutputMessages|AttrOutputMessagesOTel` (`telemetry/trace/span_attribute_policy.go:3956`, `telemetry/trace/span_attribute_policy.go:3970`).

## Trace transform (`telemetry/tracetransform`)
`Spans(sdl)` groups SDK spans by resource + instrumentation scope into `ResourceSpans`; `span(sd)` maps IDs, state, status, times, links, kind, attributes, events, dropped counts, parent, flags (`telemetry/tracetransform/span.go:5510`, `telemetry/tracetransform/span.go:5578`). `KeyValues`/`KeyValue`/`Value` map all OTel scalar and slice types, emitting `"INVALID"` for unknown (`telemetry/tracetransform/attribute.go:4954`, `telemetry/tracetransform/attribute.go:4991`). `Resource(r)` and `InstrumentationScope(il)` wrap resource/scope (`telemetry/tracetransform/resource.go:5415`, `telemetry/tracetransform/instrumentation.go:5379`). Adapted from `opentelemetry-go` per `NOTICE.txt` (`telemetry/tracetransform/NOTICE.txt:4904`).

## Test harnesses (`test/`)
Separate module with local replaces to `../`, `../server/agui`, `../session/redis|mongodb`, `../storage/redis|mongodb` (`test/go.mod:7479`). `QueueModel` FIFO mock: `Push(call)`, `GenerateContent` rejects nil request without consuming and errors on empty queue, streams queued `Responses` until `ctx.Done()` (`test/mock_model.go:7666`, `test/mock_model.go:7674`).
- `a2a_server_e2e_test.go`: v0/v1 protocol matrix over streaming/unary, incl. `v1_client_to_v0_server → "Method not found"` and `v0 → v1-only → "Version not supported"/"0.3"` (`test/a2a_server_e2e_test.go:6280`).
- `a2a_task_e2e_test.go`: task-manager E2E (chunk truncated; contents not verified).
- `agui_server_e2e_test.go`: `/agui` SSE run + `/history` snapshot + `/cancel` flows with `QueueModel`/`waitModel` (`test/agui_server_e2e_test.go:7044`).
- `session_externalization_e2e_test.go`: externalized image/file payloads become `ContentRef`s in stored sessions and hydrate on read, across inmemory/redis/mongodb (`miniredis`, `MONGO_TEST_URI`-gated) (`test/session_externalization_e2e_test.go:7903`, `test/session_externalization_e2e_test.go:8111`).

Truncated in source chunk (do not infer beyond visible excerpts): `telemetry/langfuse/exporter.go` tail after `truncateObservationInputMessages`, full `telemetry/langfuse/exporter_test.go`, tail of `telemetry/metric/metric.go` after invoke-agent duration, large part of `telemetry/metric/metric_test.go`, tail of `telemetry/trace/trace.go` (`setupTracerProvide...`), and tails of `test/a2a_server_e2e_test.go`, `test/a2a_task_e2e_test.go`, `test/agui_server_e2e_test.go`, `test/go.sum`, `test/session_externalization_e2e_test.go`.
**Covers:** `telemetry/appid/`, `telemetry/errs/`, `telemetry/langfuse/` (attribute, config, exporter, spanprocessor, tracer, truncate), `telemetry/metric/` (metric, histogram, genai_workflow_zh), `telemetry/semconv/metrics/`, `telemetry/semconv/trace/`, `telemetry/trace/`, `telemetry/tracetransform/`, `test/`
