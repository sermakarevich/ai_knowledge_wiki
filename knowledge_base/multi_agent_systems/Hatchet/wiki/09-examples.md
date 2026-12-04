[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** The `examples/` tree is a 582-file, four-SDK (Go/Python/Ruby/TypeScript) runnable cookbook that demonstrates every Hatchet task, workflow, trigger, and operational pattern by pairing a worker definition with a trigger/runner.
## Key points
- `examples/` holds 582 source files spanning Go, Python, Ruby, and TypeScript SDKs, each example pairing a worker/task definition with a trigger or run script (chunk 09-examples.md:5).
- Examples are generated from SDK sources and docs snippets are extracted with `// > Block Title ... // !!` block markup and `HH-name` highlight markup, so contributions must be made in the SDK sources (`sdks/typescript/src/v1/examples`, `sdks/python/examples`, `sdks/go/examples`, `sdks/ruby/examples`) (chunk 09-examples.md:8-38).
- The canonical lifecycle in every language is `NewClient` → declare task/workflow → `NewWorker`/`hatchet.worker` → `StartBlocking`/`worker.start`, with runs via `Run`/`RunNoWait`/`RunMany` or event push `client.Events().Push` (chunk 09-examples.md:54-59, 17563-17594, 23652-23679, 33293-33312).
- DAGs are built with `NewTask` + `WithParents` and parent outputs are read with `ctx.ParentOutput(step, &out)` / `WasSkipped`, while branching/skip uses `WithSkipIf`, `WithWaitFor`, `SleepCondition`, `ParentCondition`, `UserEventCondition`, and `OrCondition` (chunk 09-examples.md:1366-1421, 1042-1099).
- Concurrency, rate, and placement controls are demonstrated as first-class options: `WithWorkflowConcurrency(Concurrency{Expression, MaxRuns, LimitStrategy, MaxRunsExpression})`, `BatchConfig{MaxSize, MaxInterval, GroupKey, BroadcastOutput}`, worker `WithSlots`/`WithDurableSlots`, `slotCost`/`slot_cost`, `StickyStrategy.SOFT`/`:soft`, and affinity labels via `WithDesiredWorkerLabels`/`WithLabels` (chunk 09-examples.md:172-227, 782-801, 920-974, 17607-17636, 17648-17667).
- Triggers cover events (`WithWorkflowEvents("user:created", ...)`), cron (`WithWorkflowCron("0 2 * * *")` plus programmatic `Crons().Create/List/Delete`), schedules, webhooks, and durable primitives `SleepFor`, `WaitForEvent` (with filter/scope/lookback), `PutStream`, and `EvictionPolicy{TTL, AllowCapacityEviction, Priority}` (chunk 09-examples.md:1214-1333, 1476-1519, 1612-1675, 2286-2331).
- Agent/AI guides compose the same primitives into reasoning loops, orchestrator→specialist fan-out, evaluator-optimizer loops, sectioning/voting parallelization, RAG ingest→chunk→embed→query, and human-in-the-loop approval gated on `WaitForEvent("approval:decision", ...)` (chunk 09-examples.md:2384-2458, 3150-3253, 3296-3439, 3478-3596, 2878-2980).
- One file in the chunk is truncated rather than fully shown: `examples/go/embedded/go.sum` is cut with `... (truncated, 29808 more characters)` so its remaining checksums are not visible (chunk 09-examples.md:2176-2178).
---
## README and doc generation
Contribution and snippet-markup contract (verbatim, chunk 09-examples.md:8-38):
```
## Hatchet Examples
### Contributing
These examples are generated from SDK source where they include, to contribute updates to these docs please make these changes in the sdk source:
- Typescript: ../sdks/typescript/src/v1/examples
- Python: ../sdks/python/examples
- Go: ../sdks/go/examples
- Ruby: ../sdks/ruby/examples
#### Comment Markup
We use a special comment markup to generate code snips for our docs. Markups support single line comments in typescript/go `//` or python `#`.
##### Blocks
// > Block Title
BLOCK CONTENT
// !!
##### Highlights
HH-name 1 hello
```
**Covers:** `examples/README.md`
## Go examples
Standard client/worker skeleton appears in every Go file (verbatim, chunk 09-examples.md:54-59):
```go
client, err := hatchet.NewClient()
```
```go
worker, err := client.NewWorker("dag-worker", hatchet.WithWorkflows(workflow))
interruptCtx, cancel := cmdutils.NewInterruptContext()
err = worker.StartBlocking(interruptCtx)
```
DAG declaration and parent wiring (verbatim, chunk 09-examples.md:1365-1390):
```go
workflow := client.NewWorkflow("dag-workflow")
step1 := workflow.NewTask("step-1", func(ctx hatchet.Context, input Input) (StepOutput, error) {
    return StepOutput{Step: 1, Result: input.Value * 2}, nil
})
step2 := workflow.NewTask("step-2", func(ctx hatchet.Context, input Input) (StepOutput, error) {
    var step1Output StepOutput
    if err := ctx.ParentOutput(step1, &step1Output); err != nil { return StepOutput{}, err }
    return StepOutput{Step: 2, Result: step1Output.Result + 10}, nil
}, hatchet.WithParents(step1))
```
Conditional tasks (verbatim option names, chunk 09-examples.md:1050-1099): `WithParents(start)`, `WithWaitFor(hatchet.SleepCondition(10*time.Second))`, `WithSkipIf(hatchet.ParentCondition(start, "output.random_number > 0"))`, `WithSkipIf(hatchet.UserEventCondition("skip_on_event:skip", ""))`, `WithWaitFor(hatchet.OrCondition(hatchet.SleepCondition(1*time.Minute), hatchet.UserEventCondition("wait_for_event:start", "")))`, reads via `ctx.ParentOutput(...)` and `ctx.WasSkipped(...)`.
Child workflows (verbatim, chunk 09-examples.md:688-697): `childResult, err := childWorkflow.Run(hCtx, ChildInput{Value: 1})`; parallel fan-out uses goroutines + `sync.WaitGroup` + `sync.Mutex` (chunk 09-examples.md:701-727); bulk fan-out uses `workflow.RunMany(ctx, inputs)` with `[]hatchet.RunManyOpt{{Input: ...}}` (chunk 09-examples.md:416-427).
Batch tasks (verbatim config, chunk 09-examples.md:172-227):
| Variant | Constructor | `BatchConfig` fields |
|---|---|---|
| simple | `client.NewStandaloneBatchTask("batch-simple", ...)` | `MaxSize: 3, MaxInterval: 200ms` |
| keyed | `client.NewStandaloneBatchTask("batch-keyed", ...)` | `MaxSize: 2, MaxInterval: 200ms, GroupKey: "input.group"` |
| broadcast | `client.NewStandaloneBatchTask("batch-broadcast", ...)` | `MaxSize: 10, MaxInterval: 2s, BroadcastOutput: true` |
Concurrency strategies (verbatim, chunk 09-examples.md:782-974): `GroupRoundRobin`, `CancelInProgress`, `CancelNewest`, `CancelQueuedExceptNewest`, `CancelQueuedExceptOldest` via `hatchet.WithWorkflowConcurrency(hatchet.Concurrency{Expression: "input.GroupKey", MaxRuns: &maxRuns, LimitStrategy: &strategy})`; multi-key passes two `Concurrency` values (`"input.Tier"`, `"input.Account"`); shared tenant-scoped limit uses `Name: "example-shared-limit", IsTenantScoped: true`; dynamic limit adds `MaxRunsExpression: "input.Tier == 'premium' ? 10 : 1"`.
Cron (verbatim, chunk 09-examples.md:1214-1325): `hatchet.WithWorkflowCron("0 2 * * *")`, `hatchet.WithWorkflowCronInput(CronInput{...})`, multi-expression `hatchet.WithWorkflowCron("0 9-17 * * 1-5", "0 12 * * 6")`, plus programmatic `client.Crons().Create(ctx, "cleanup-temp-files", features.CreateCronTrigger{Name, Expression, Input, AdditionalMetadata})`, `client.Crons().Delete(ctx, id)`, `client.Crons().List(ctx, rest.CronWorkflowListParams{...})`.
Events (verbatim, chunk 09-examples.md:2319-2349): `hatchet.WithWorkflowEvents("user:created", "user:updated")` and `client.Events().Push(context.Background(), "user:created", EventInput{...})`.
Durable tasks (verbatim, chunk 09-examples.md:1476-1519, 1844-1858): `client.NewStandaloneDurableTask("durable-event-task", func(ctx hatchet.DurableContext, ...) ...)` with `ctx.WaitForEvent("user:update", "")`, filtered `ctx.WaitForEvent("user:update", "input.user_id == '1234'")`, scoped+lookback `hatchet.WithEventScope("user_id:1234"), hatchet.WithConsiderEventsSince(now.Add(-time.Minute))`, sleep `ctx.SleepFor(time.Duration(input.Delay) * time.Second)`, stream `ctx.PutStream(t)`, workers use `hatchet.WithDurableSlots(10)`.
Eviction (verbatim, chunk 09-examples.md:1612-1675): `evictionPolicy := &hatchet.EvictionPolicy{TTL: evictionTTLSeconds * time.Second, AllowCapacityEviction: true, Priority: 0}` applied via `hatchet.WithEvictionPolicy(evictionPolicy)`; non-evictable variant sets `AllowCapacityEviction: false`.
Affinity (verbatim, chunk 09-examples.md:81-111): run with `hatchet.WithDesiredWorkerLabels(map[string]*hatchet.DesiredWorkerLabel{"model": {Value: "fancy-ai-model-v2", Weight: 10}, "memory": {Value: 256, Required: true, Comparator: hatchet.ComparatorPtr(hatchet.WorkerLabelComparatorLessThan)}})`; worker declares `hatchet.WithLabels(map[string]any{"model": "fancy-ai-model-v2", "memory": 512})`, `hatchet.WithSlots(10)`; task re-labels via `ctx.Worker().UpsertLabels(...)` and reads `ctx.Worker().GetLabels()["model"]`, `ctx.Worker().ID()`.
Bulk cancel/replay (verbatim, chunk 09-examples.md:294-333): `client.Runs().List(ctx, rest.V1WorkflowRunListParams{Since, WorkflowIds})`, `client.Runs().Cancel(ctx, rest.V1CancelTaskRequest{ExternalIds: &runIds})` or `Filter: &rest.V1TaskFilter{Since, Until, Statuses: &[]rest.V1TaskStatus{rest.V1TaskStatusRUNNING}, WorkflowIds, AdditionalMetadata: &[]string{"key:value"}}`.
Embedded engine (verbatim, chunk 09-examples.md:2207-2282): `hatchet.NewClient(hatchet.WithEmbedded(...))` with `WithEmbeddedDatabaseURL`, `WithEmbeddedRabbitMQ`, `WithEmbeddedAPIPort(28243)`, `WithEmbeddedGRPCPort(7070)`, `WithoutEmbeddedAPI()`, `WithoutEmbeddedMigrations()`, `WithEmbeddedLogLevel("info")`; shutdown via `client.Close(ctx)`. Note: `examples/go/embedded/go.sum` body is truncated in the chunk (chunk 09-examples.md:2176-2178).
**Covers:** `examples/go/affinity-workers/main.go`, `examples/go/batch_assign/main.go`, `examples/go/bulk-operations/main.go`, `examples/go/bulk-operations/cancel/main.go`, `examples/go/cancellations/main.go`, `examples/go/child-workflows/main.go`, `examples/go/concurrency/main.go`, `examples/go/conditions/main.go`, `examples/go/cron/main.go`, `examples/go/dag/main.go`, `examples/go/durable/main.go`, `examples/go/durable/sleep/main.go`, `examples/go/durable/event/main.go`, `examples/go/durable/eviction/main.go`, `examples/go/durable/eviction/emit/main.go`, `examples/go/durable/eviction/trigger/main.go`, `examples/go/embedded/main.go`, `examples/go/embedded/go.mod`, `examples/go/embedded/go.sum` (truncated), `examples/go/events/main.go`, plus remaining `examples/go/**` files listed in the chunk inventory (simple, retries, timeouts, streaming, webhooks, priority, rate-limiting, sticky-workers, runtime-affinity, slot-cost, scheduled, idempotency, logs_test, manual-slot-release, migration-guides, on-event, on-failure, opentelemetry_instrumentation, panic-handler, retries-concurrency, run-with-metadata, sdk-migration, setup, with-workflows, workflow-pause).
## Python examples
Minimal task/worker (verbatim, chunk 09-examples.md:17563-17605):
```python
@hatchet.task()
def simple(input: EmptyModel, ctx: Context) -> dict[str, str]:
    return {"result": "Hello, world!"}
@hatchet.durable_task()
async def simple_durable(input: EmptyModel, ctx: DurableContext) -> dict[str, str]:
    return {"result": "Hello, world!"}
worker = hatchet.worker("test-worker", workflows=[simple, simple_durable])
worker.start()
simple = hatchet.workflow(name="example-workflow")
```
Exact parameter names seen across Python files: `additional_metadata={"source": "api"}` (chunk 09-examples.md:17552-17561), `@hatchet.task(slot_cost=5)` / `slot_cost=1` (chunk 09-examples.md:17607-17636), `sticky=StickyStrategy.SOFT` on `hatchet.workflow(name="StickyWorkflow", sticky=...)` (chunk 09-examples.md:17648-17667).
**Covers:** `examples/python/simple/worker.py`, `examples/python/simple/workflow.py`, `examples/python/simple/trigger_with_metadata.py`, `examples/python/slot_cost/worker.py`, `examples/python/sticky_workers/worker.py`, plus remaining `examples/python/**` files in the chunk inventory (affinity_workers, agent, api, aws/s3, batch_assign, batch_task, blocked_async, bug_tests, bulk_fanout, bulk_operations, cancellation, child, concurrency_*, conditions, cron, dag, dataclasses, dedupe, delayed, dependency_injection, durable*, events, fanout*, fastapi_blog, idempotency, lifespans, logger, manual_slot_release, migration_guides, non_retryable, on_failure, on_success, opentelemetry_instrumentation, pdf_pipeline, priority, quickstart, rate_limit, retries, run_details, runtime_affinity, scheduled, serde, streaming, stubs, support_agent*, timeout, trigger_methods, unit_testing, webhook_with_scope, webhooks, welcome_email, workflow_pause, top-level `worker.py`/`hatchet_client.py`).
## Ruby examples
Minimal task/worker (verbatim, chunk 09-examples.md:23652-23692):
```ruby
SIMPLE = HATCHET.task(name: "simple") do |input, ctx|
  { "result" => "Hello, world!" }
end
SIMPLE_DURABLE = HATCHET.durable_task(name: "simple_durable") do |input, ctx|
  result = SIMPLE.run(input)
  { "result" => result["result"] }
end
worker = HATCHET.worker("test-worker", workflows: [SIMPLE, SIMPLE_DURABLE])
worker.start
EXAMPLE_WORKFLOW = HATCHET.workflow(name: "example-workflow")
```
Sticky workflow exact params (verbatim, chunk 09-examples.md:23694-23708): `HATCHET.workflow(name: "StickyWorkflow", sticky: :soft)`, tasks via `STICKY_WORKFLOW.task(:step1a)`.
**Covers:** `examples/ruby/simple/worker.rb`, `examples/ruby/simple/workflow.rb`, `examples/ruby/sticky_workers/worker.rb`, plus remaining `examples/ruby/**` files in the chunk inventory (affinity_workers, api, batch_assign, bulk_fanout, bulk_operations, cancellation, child, concurrency_*, conditions, cron, dag, dataclasses, dedupe, delayed, dependency_injection, durable*, events, fanout*, guides, idempotency, lifespans, logger, manual_slot_release, migration_guides/temporal.rb, non_retryable, on_failure, on_success, priority, quickstart, rate_limit, retries, run_details, runtime_affinity, scheduled, serde, simple/schedule.rb, streaming, timeout, trigger_methods, unit_testing, webhook_with_scope, webhooks, workflow_pause, `hatchet_client.rb`/`worker.rb`/`worker_fixture.rb`).
## TypeScript examples
Task declaration (verbatim, chunk 09-examples.md:33293-33345):
```ts
export const simple = hatchet.task({
  name: 'simple',
  retries: 3,
  fn: async (input: SimpleInput) => {
    return { TransformedMessage: input.Message.toLowerCase() };
  },
});
```
Exact option names: `retries: 3`, `inputValidator: SimpleInputSchema` (zod variant), `slotCost: 5` / `slotCost: 1` on `omega`/`weenie` (chunk 09-examples.md:33347-33368), workflow pause `pausableWorkflow.pause({ queueTTL: '24h', pausedWorkflowCronRunQueueBehavior, pausedWorkflowScheduledRunQueueBehavior })` / `pausableWorkflow.unpause()` (chunk 09-examples.md:34581-34601).
**Covers:** `examples/typescript/simple/workflow.ts`, `examples/typescript/simple/zod.ts`, `examples/typescript/slot_cost/workflow.ts`, `examples/typescript/workflow_pause/pause.ts`, plus remaining `examples/typescript/**` files in the chunk inventory (affinity, agent, aws/s3, batch_assign, bulk_fanout, bulk_operations, cancellation(s), child_workflows, child_index, concurrency-rr, concurrency_*, conditions, dag*, deep, durable*, e2e-worker, embedded, events, high-memory, idempotency, inferred-typing, landing_page, legacy, logger/logging, middleware, migration-guides, multiple_wf_concurrency, non_retryable, on_cron, on_event, on_failure, on_success, opentelemetry_instrumentation, pdf_pipeline, priority, quickstart, rate_limit, retries, return_exceptions, run_details, runtime_affinity, simple/*, sticky, streaming, subscribe_to_stream, support_agent*, timeout(s), webhooks, welcome_email, with_timeouts).
## Guides (agent and pipeline patterns)
AI agent reasoning loop (verbatim shape, chunk 09-examples.md:2402-2456): `client.NewStandaloneDurableTask("reasoning-loop-agent", ...)` looping `CallLLM(messages)` → `RunTool(tc.Name, args)` up to 10 iterations; streaming variant calls `ctx.PutStream(t)`; worker uses `hatchet.WithWorkflows(agentTask, streamingTask), hatchet.WithSlots(5), hatchet.WithDurableSlots(5)`.
Multi-agent orchestrator (verbatim shape, chunk 09-examples.md:3175-3241): specialist tasks `research-specialist`/`writing-specialist`/`code-specialist` in `map[string]*hatchet.StandaloneTask`, orchestrator `multi-agent-orchestrator` dispatches `specialist.Run(ctx, SpecialistInput{Task, Context})` then `taskResult.Into(&result)`.
Evaluator-optimizer (verbatim, chunk 09-examples.md:2690-2757): `generate-draft` + `evaluate-draft` + durable `evaluator-optimizer` with `maxIterations := 3; threshold := 0.8`, early return `{"draft", "iterations", "score"}`.
Parallelization (verbatim, chunk 09-examples.md:3323-3427): `generate-content`/`safety-check`/`evaluate-content` plus durable `parallel-sectioning` (2-way `sync.WaitGroup`) and `parallel-voting` (`numVoters := 3`, `approvals >= 2`, `averageScore`).
RAG/indexing (verbatim, chunk 09-examples.md:3518-3596): workflow `RAGPipeline`, `ingest` → durable `chunk-and-embed` (100-char chunks, `embedChunkTask.RunMany(ctx, inputs)`, `result.TaskOutput("embed-chunk").Into(&parsed)`) → durable `rag-query`.
Human-in-the-loop (verbatim, chunk 09-examples.md:2908-2979): `ctx.WorkflowRunId()`, `expression := fmt.Sprintf("input.runId == '%s'", runID)`, `ctx.WaitForEvent("approval:decision", expression)`, `hatchet.EventInto(event, &eventData)`; approval pushed with `{runId, approved, reason}` keys.
Third-party integration shims (verbatim names, chunk 09-examples.md:2982-3071): `Embed(ctx, text)` (OpenAI `AdaEmbeddingV2`), `Complete(ctx, messages)` (OpenAI `GPT4oMini`), `ParseDocument(content)` (gosseract, `//go:build ignore`).
**Covers:** `examples/go/guides/ai-agents/main.go`, `examples/go/guides/ai-agents/mock_agent.go`, `examples/go/guides/batch-processing/main.go`, `examples/go/guides/document-processing/main.go`, `examples/go/guides/document-processing/mock_ocr.go`, `examples/go/guides/evaluator-optimizer/main.go`, `examples/go/guides/evaluator-optimizer/mock_llm.go`, `examples/go/guides/event-driven/main.go`, `examples/go/guides/event-driven/trigger.go`, `examples/go/guides/human-in-the-loop/main.go`, `examples/go/guides/human-in-the-loop/trigger.go`, `examples/go/guides/integrations/embedding_openai.go`, `examples/go/guides/integrations/llm_openai.go`, `examples/go/guides/integrations/ocr_tesseract.go`, `examples/go/guides/llm-pipelines/main.go`, `examples/go/guides/multi-agent/main.go`, `examples/go/guides/multi-agent/mock_llm.go`, `examples/go/guides/parallelization/main.go`, `examples/go/guides/parallelization/mock_llm.go`, `examples/go/guides/rag-and-indexing/main.go`, plus corresponding `examples/ruby/guides/**` and `examples/typescript/**` guide-adjacent files and `examples/python/support_agent*/**` in the chunk inventory.
**Covers:** `examples/README.md`, `examples/go/**`, `examples/python/**`, `examples/ruby/**`, `examples/typescript/**` (582 source files per chunk header at 09-examples.md:5; per-file inventory cited above; `examples/go/embedded/go.sum` body truncated at 09-examples.md:2177).
