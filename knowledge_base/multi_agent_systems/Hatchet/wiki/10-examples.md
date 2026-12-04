> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Examples

**In one sentence:** The `examples/` component is a 588-file, four-SDK (Go/Python/Ruby/TypeScript) demo tree showing how to declare workflows/tasks, trigger them, and operate workers for every major Hatchet feature.

## Key points

- `examples/` holds 588 source files spanning `examples/go/`, `examples/python/`, `examples/ruby/`, and `examples/typescript/` plus guide, migration, and quickstart subtrees (`examples/README.md:5`).
- Snippets for docs are generated from SDK sources, so contributions must be made in `sdks/typescript/src/v1/examples`, `sdks/python/examples`, `sdks/go/examples`, or `sdks/ruby/examples` rather than in `examples/` itself (`examples/README.md:12`).
- The doc-snippet markup is `// > Block Title` … `// !!` for blocks and `HH-name 1 hello` highlight lines, with `//` (TypeScript/Go) or `#` (Python) comment prefixes (`examples/README.md:21-37`).
- Go demos follow one shape — `hatchet.NewClient()`, `client.NewWorkflow()`/`NewStandaloneTask()`/`NewStandaloneBatchTask()`/`NewStandaloneDurableTask()`, `client.NewWorker()`, `worker.StartBlocking()` — repeated from affinity (`examples/go/affinity-workers/main.go:66`) through batch (`examples/go/batch_assign/main.go:172`) to cron (`examples/go/cron/main.go:1214`).
- Scheduling controls are demonstrated end to end: `hatchet.Concurrency` with `Expression`/`MaxRuns`/`LimitStrategy`/`MaxRunsExpression` (`examples/go/concurrency/main.go:796`), worker labels plus `WithDesiredWorkerLabels` with `Value`/`Weight`/`Required`/`Comparator` (`examples/go/affinity-workers/main.go:82`), cron expressions via `WithWorkflowCron` (`examples/go/cron/main.go:1225`), and run priority via `WithWorkflowDefaultPriority`/`WithRunPriority` (`examples/go/priority/main.go:5985`).
- Durable execution is a first-class demo track: `NewStandaloneDurableTask` with `ctx.SleepFor` (`examples/go/durable/sleep/main.go:1845`), `ctx.WaitForEvent` with filter/scope/lookback options (`examples/go/durable/event/main.go:1480`), and `hatchet.EvictionPolicy` with `TTL`/`AllowCapacityEviction`/`Priority` (`examples/go/durable/eviction/main.go:1613`).
- Agent/AI patterns live under `examples/go/guides/` (mirrored in Python/Ruby/TS guides): a durable reasoning loop task (`examples/go/guides/ai-agents/main.go:2420`), specialist-plus-orchestrator multi-agent tasks using `specialist.Run(ctx, ...)` + `result.Into(&result)` (`examples/go/guides/multi-agent/main.go:3201`), and MCP/Zod-typed tool adapters such as `getTemperatureWorkflow.mcpTool('claude')` (`examples/typescript/agent/workflow.ts:24847`).

---

## Conventions: docs snippet markup (`examples/README.md`)

Contributions go to SDK sources (`examples/README.md:12`):

```
- Typescript: ../sdks/typescript/src/v1/examples
- Python: ../sdks/python/examples
- Go: ../sdks/go/examples
- Ruby: ../sdks/ruby/examples
```

Block and highlight markup (`examples/README.md:21-37`):

```
// > Block Title
BLOCK CONTENT
// !!
```

```
HH-name 1 hello
hello world
```

## Go core workflow patterns (`examples/go/`)

DAG declaration and parent wiring (`examples/go/dag/main.go:1366`):

```go
workflow := client.NewWorkflow("dag-workflow")
step1 := workflow.NewTask("step-1", func(ctx hatchet.Context, input Input) (StepOutput, error) {
    return StepOutput{Step: 1, Result: input.Value * 2}, nil
})
step2 := workflow.NewTask("step-2", func(ctx hatchet.Context, input Input) (StepOutput, error) {
    var step1Output StepOutput
    if err := ctx.ParentOutput(step1, &step1Output); err != nil {
        return StepOutput{}, err
    }
    return StepOutput{Step: 2, Result: step1Output.Result + 10}, nil
}, hatchet.WithParents(step1))
```

Conditional DAG with sleep/event gates and skip/branch (`examples/go/conditions/main.go:1043`):

```go
workflow := client.NewWorkflow("TaskConditionWorkflow")
start := workflow.NewTask("start", func(ctx hatchet.Context, _ any) (StepOutput, error) {
    return StepOutput{RandomNumber: rand.Intn(100) + 1}, nil
})
waitForSleep := workflow.NewTask("wait-for-sleep", func(ctx hatchet.Context, _ any) (StepOutput, error) {
    return StepOutput{RandomNumber: rand.Intn(100) + 1}, nil
},
    hatchet.WithParents(start),
    hatchet.WithWaitFor(hatchet.SleepCondition(10*time.Second)),
)
_ = workflow.NewTask("skip-with-multiple-parents", func(ctx hatchet.Context, _ any) (StepOutput, error) {
    return StepOutput{RandomNumber: rand.Intn(100) + 1}, nil
},
    hatchet.WithParents(start, waitForSleep),
    hatchet.WithSkipIf(hatchet.ParentCondition(start, "output.random_number > 0")),
)
waitForEvent := workflow.NewTask("wait-for-event", func(ctx hatchet.Context, _ any) (StepOutput, error) {
    return StepOutput{RandomNumber: rand.Intn(100) + 1}, nil
},
    hatchet.WithParents(start),
    hatchet.WithWaitFor(hatchet.OrCondition(
        hatchet.SleepCondition(1*time.Minute),
        hatchet.UserEventCondition("wait_for_event:start", ""),
    )),
)
```

Retries matrix (`examples/go/retries/main.go:6298`):

```go
retries := client.NewStandaloneTask("retries-task", func(ctx hatchet.Context, input RetriesInput) (*RetriesResult, error) {
    return nil, errors.New("intentional failure")
}, hatchet.WithRetries(3))
retryCount := ctx.RetryCount()
withBackoff := client.NewStandaloneTask("with-backoff-task", func(ctx hatchet.Context, input BackoffInput) (*BackoffResult, error) {
    return nil, errors.New("intentional failure")
}, hatchet.WithRetries(3), hatchet.WithRetryBackoff(2, 10))
return nil, hatchet.NewNonRetryableError(errors.New("intentional failure"))
```

Timeouts with abort and refresh (`examples/typescript/with_timeouts/workflow.ts:34794`):

```ts
export const withTimeouts = hatchet.task({
  name: 'with-timeouts',
  scheduleTimeout: '10s',
  executionTimeout: '10s',
  fn: async (input: SimpleInput, ctx) => {
    await sleep(15000);
    const { abortController } = ctx;
    if (abortController.signal.aborted) {
      throw new Error('cancelled');
    }
    return { TransformedMessage: input.Message.toLowerCase() };
  },
});
export const refreshTimeout = hatchet.task({
  name: 'refresh-timeout',
  executionTimeout: '10s',
  scheduleTimeout: '10s',
  fn: async (input: SimpleInput, ctx) => {
    ctx.refreshTimeout('15s');
    await sleep(15000);
    // ...
  },
});
```

Streaming chunks (`examples/go/streaming/main.go:7403`):

```go
ctx.PutStream("Stream initialized, starting chunks...")
ctx.PutStream(fmt.Sprintf("Chunk %d: %s", i+1, strings.TrimSpace(chunk)))
```

Cancellation: `select` on `ctx.Done()` with `WithExecutionTimeout(30*time.Second)` and `client.Runs().Cancel(ctx, rest.V1CancelTaskRequest{...})` (`examples/go/cancellations/main.go:493`); Ruby equivalent checks `ctx.cancelled?` / calls `ctx.cancel` (`examples/ruby/cancellation/worker.rb:19986`).

Bulk fan-out via `workflow.RunMany(ctx, inputs)` with `[]hatchet.RunManyOpt{Input: input}` (`examples/go/bulk-operations/main.go:417`); bulk cancel/replay by run ids (`rest.V1CancelTaskRequest{ExternalIds: &runIds}`) or by `V1TaskFilter{Since, Until, Statuses, WorkflowIds, AdditionalMetadata}` (`examples/go/bulk-operations/cancel/main.go:302`).

## Go scheduling controls: concurrency, affinity, cron, priority

Concurrency strategies (`examples/go/concurrency/main.go:784`):

```go
return client.NewStandaloneTask("simple-concurrency",
    func(ctx hatchet.Context, input ConcurrencyInput) (*TransformedOutput, error) { /* ... */ },
    hatchet.WithWorkflowConcurrency(hatchet.Concurrency{
        Expression:    "input.GroupKey",
        MaxRuns:       &maxRuns,
        LimitStrategy: &strategy,
    }),
)
```

| Demo function | `LimitStrategy` | Notes (`examples/go/concurrency/main.go:784-974`) |
|---|---|---|
| `ConcurrencyRoundRobin` | `hatchet.GroupRoundRobin`, `MaxRuns=1` | keyed on `input.GroupKey` |
| `MultipleConcurrencyKeys` | two `Concurrency` entries | keys `input.Tier` + `input.Account`, `MaxRuns=20` |
| `ConcurrencyCancelInProgress` / `CancelNewest` / `CancelQueuedExceptNewest` / `CancelQueuedExceptOldest` | matching `Cancel*` strategy | `MaxRuns=1`, keyed on `input.GroupKey` |
| `SharedConcurrencyStrategy` | shared `Name: "example-shared-limit"`, `IsTenantScoped: true` | two tasks (`sync-crm`, `generate-report`) consume one limit |
| `DynamicMaxRuns` | `MaxRunsExpression: "input.Tier == 'premium' ? 10 : 1"` | limit computed from task input on `input.Account` |

Affinity routing (`examples/go/affinity-workers/main.go:66`):

```go
affinityWorkflow := client.NewWorkflow("affinity-workflow")
result, runErr := affinityWorkflow.RunNoWait(context.Background(), nil,
    hatchet.WithDesiredWorkerLabels(map[string]*hatchet.DesiredWorkerLabel{
        "model":  {Value: "fancy-ai-model-v2", Weight: 10},
        "memory": {Value: 256, Required: true, Comparator: hatchet.ComparatorPtr(hatchet.WorkerLabelComparatorLessThan)},
    }),
)
worker, err := client.NewWorker("affinity-worker",
    hatchet.WithWorkflows(affinityWorkflow),
    hatchet.WithSlots(10),
    hatchet.WithLabels(map[string]any{"model": "fancy-ai-model-v2", "memory": 512}),
)
if ctx.Worker().GetLabels()["model"] != "fancy-ai-model-v2" {
    _ = ctx.Worker().UpsertLabels(map[string]interface{}{"model": "unset"})
    // DO WORK TO EVICT OLD MODEL / LOAD NEW MODEL
    _ = ctx.Worker().UpsertLabels(map[string]interface{}{"model": "fancy-ai-model-v2"})
}
```

Cron: declaration plus programmatic management (`examples/go/cron/main.go:1214`):

```go
dailyCleanup := client.NewStandaloneTask("cleanup-temp-files", func(ctx hatchet.Context, input CronInput) (CronOutput, error) { /* ... */ },
    hatchet.WithWorkflowCron("0 2 * * *"),
    hatchet.WithWorkflowCronInput(CronInput{Timestamp: time.Now().Format(time.RFC3339)}),
    hatchet.WithWorkflowDescription("Daily cleanup and maintenance tasks"),
)
createdCron, err := client.Crons().Create(context.Background(), "cleanup-temp-files", features.CreateCronTrigger{
    Name: "daily-cleanup", Expression: "0 0 * * *",
    Input: map[string]interface{}{"timestamp": time.Now().Format(time.RFC3339)},
    AdditionalMetadata: map[string]interface{}{"description": "Daily cleanup and maintenance tasks"},
})
err = client.Crons().Delete(context.Background(), createdCron.Metadata.Id)
cronList, err := client.Crons().List(context.Background(), rest.CronWorkflowListParams{
    AdditionalMetadata: &[]string{"description:Daily cleanup and maintenance tasks"},
})
```

Priority on workflow default, run, and schedule (`examples/go/priority/main.go:5985`):

```go
workflow := client.NewWorkflow("priority", hatchet.WithWorkflowDefaultPriority(features.RunPriorityLow))
ref, err := client.RunNoWait(context.Background(), workflow.GetName(), PriorityInput{}, hatchet.WithRunPriority(features.RunPriorityLow))
priority := features.RunPriorityHigh
schedule, err := client.Schedules().Create(context.Background(), workflow.GetName(), features.CreateScheduledRunTrigger{Priority: &priority})
```

Runtime affinity pins a run to a labeled worker id (`examples/go/runtime-affinity/main.go:6634`); sticky workers, rate limiting, slot cost (`WithSlots`), and manual slot release each have dedicated `examples/go/sticky-workers`, `examples/go/rate-limiting`, `examples/go/slot-cost`, and `examples/go/manual-slot-release` demos.

## Go durability and composition: durable tasks, batch, children

Durable sleep/event (`examples/go/durable/sleep/main.go:1844`, `examples/go/durable/event/main.go:1476`):

```go
task := client.NewStandaloneDurableTask("long-running-task", func(ctx hatchet.DurableContext, input DurableInput) (DurableOutput, error) {
    if _, err := ctx.SleepFor(time.Duration(input.Delay) * time.Second); err != nil {
        return DurableOutput{}, err
    }
    return DurableOutput{ProcessedAt: time.Now().Format(time.RFC3339), Message: "Processed: " + input.Message}, nil
})
worker, err := client.NewWorker("durable-worker", hatchet.WithWorkflows(task), hatchet.WithDurableSlots(10))
```

```go
if _, err := ctx.WaitForEvent("user:update", ""); err != nil {
    return DurableOutput{}, err
}
if _, err := ctx.WaitForEvent("user:update", "input.user_id == '1234'"); err != nil {
    return DurableOutput{}, err
}
_, err = ctx.WaitForEvent("user:update", "",
    hatchet.WithEventScope("user_id:1234"),
    hatchet.WithConsiderEventsSince(now.Add(-time.Minute)),
)
```

Eviction policies (`examples/go/durable/eviction/main.go:1612`):

```go
evictionPolicy := &hatchet.EvictionPolicy{TTL: evictionTTLSeconds * time.Second, AllowCapacityEviction: true, Priority: 0}
evictableSleep := client.NewStandaloneDurableTask("evictable-sleep",
    func(ctx hatchet.DurableContext, input EmptyInput) (EvictionOutput, error) {
        if _, err := ctx.SleepFor(longSleepSeconds * time.Second); err != nil {
            return EvictionOutput{}, err
        }
        return EvictionOutput{Status: "completed"}, nil
    },
    hatchet.WithExecutionTimeout(5*time.Minute),
    hatchet.WithEvictionPolicy(evictionPolicy),
)
```

Batch variants (`examples/go/batch_assign/main.go:172`):

```go
batchSimple := client.NewStandaloneBatchTask("batch-simple",
    func(ctx hatchet.Context, tasks map[string]SimpleInput) (map[string]SimpleOutput, error) { /* ... */ },
    hatchet.BatchConfig{MaxSize: 3, MaxInterval: durationPtr(200 * time.Millisecond)},
)
batchKeyed := client.NewStandaloneBatchTask("batch-keyed",
    func(ctx hatchet.Context, tasks map[string]KeyedInput) (map[string]KeyedOutput, error) { /* ... */ },
    hatchet.BatchConfig{MaxSize: 2, MaxInterval: durationPtr(200 * time.Millisecond), GroupKey: stringPtr("input.group")},
)
batchBroadcast := client.NewStandaloneBatchTask("batch-broadcast",
    func(ctx hatchet.Context, tasks map[string]SimpleInput) (BroadcastSumOutput, error) { /* ... */ },
    hatchet.BatchConfig{MaxSize: 10, MaxInterval: durationPtr(2 * time.Second), BroadcastOutput: true},
)
```

| `BatchConfig` field | Example value |
|---|---|
| `MaxSize` | `3` / `2` / `10` |
| `MaxInterval` | `200 * time.Millisecond` / `2 * time.Second` |
| `GroupKey` | `"input.group"` (keyed batch only) |
| `BroadcastOutput` | `true` (broadcast batch only) |

Child workflows: blocking `Child(client).Run(ctx, ChildInput{Value: i + 1})` + `childResult.Into(&childOutput)`, parallel fan-out with `sync.WaitGroup`/`sync.Mutex`, and error-branch handling (`examples/go/child-workflows/main.go:591`).

## Python examples (`examples/python/`)

DAG with parents, failure handler, and worker (`examples/python/dag/worker.py:12198`):

```python
hatchet = Hatchet()
dag_workflow = hatchet.workflow(name="DAGWorkflow", input_validator=DAGWorkflowInput)

@dag_workflow.task(execution_timeout=timedelta(seconds=5))
def step1(input: DAGWorkflowInput, ctx: Context) -> StepOutput:
    if input.should_fail:
        raise Exception("intentional error")
    return StepOutput(random_number=random.randint(1, 100))

@dag_workflow.task(parents=[step1, step2])
async def step3(input: DAGWorkflowInput, ctx: Context) -> RandomSum:
    one = ctx.task_output(step1).random_number
    two = ctx.task_output(step2).random_number
    return RandomSum(sum=one + two)

@dag_workflow.on_failure_task()
def on_failure(input: DAGWorkflowInput, ctx: Context) -> dict[str, bool]:
    return {"ran": True}

def main() -> None:
    worker = hatchet.worker("dag-worker", workflows=[dag_workflow])
    worker.start()
```

First-task quickstart shape (`examples/python/quickstart/workflows/first_task.py:16990`):

```python
@hatchet.task(name="first-task", input_validator=SimpleInput)
def first_task(input: SimpleInput, ctx: Context) -> SimpleOutput:
    print("first-task task called")
    return SimpleOutput(transformed_message=input.message.lower())
```

Durable track (`examples/python/durable/worker.py:12851`) covers `hatchet.durable_task`, `ctx.aio_sleep_for`, `dag_child_workflow.aio_run()`, plus `SleepCondition`/`UserEventCondition`/`or_` and `EvictionPolicy` imports; sibling dirs add `durable_event/`, `durable_sleep/`, and `durable_eviction/` workers. Other Python areas mirror Go: `affinity_workers/`, `batch_assign/`, `batch_task/`, `bulk_fanout/`, `bulk_operations/`, `cancellation/`, `child/`, `concurrency_*` (cancel-in-progress/newest/queued-except-newest/oldest, dynamic, limit, multiple-keys, shared, workflow-level), `conditions/`, `cron/`, `delayed/`, `dedupe/`, `events/`, `fanout`/`fanout_sync/`, `idempotency/`, `lifespans/`, `logger/`, `priority/`, `rate_limit/`, `retries`/`retry_after`, `scheduled/`, `sticky_workers/`, `streaming/`, `webhooks`/`webhook_with_scope/`, `support_agent`/`support_agent_tools/`, and `pdf_pipeline/`.

## Ruby examples (`examples/ruby/`)

DAG with symbol parents (`examples/ruby/dag/worker.rb:20689`):

```ruby
HATCHET = Hatchet::Client.new(debug: true) unless defined?(HATCHET)
DAG_WORKFLOW = HATCHET.workflow(name: "DAGWorkflow")
STEP1 = DAG_WORKFLOW.task(:step1, execution_timeout: 5) do |input, ctx|
  { "random_number" => rand(1..100) }
end
DAG_WORKFLOW.task(:step3, parents: [STEP1, STEP2]) do |input, ctx|
  one = ctx.task_output(STEP1)["random_number"]
  two = ctx.task_output(STEP2)["random_number"]
  { "sum" => one + two }
end
def main
  worker = HATCHET.worker("dag-worker", workflows: [DAG_WORKFLOW])
  worker.start
end
```

Trigger (`examples/ruby/dag/trigger.rb:20677`):

```ruby
result = DAG_WORKFLOW.run
puts result
```

Idempotency collision handling (`examples/ruby/idempotency/trigger.rb:22747`):

```ruby
first_ref = IDEMPOTENT_TASK.run_no_wait({ 'id' => '123' })
second_run_id = begin
  second_ref = IDEMPOTENT_TASK.run_no_wait({ 'id' => '123' })
  second_ref.workflow_run_id
rescue Hatchet::IdempotencyCollisionError => e
  puts "Run #{e.existing_run_external_id} already exists for this idempotency key"
  e.existing_run_external_id
end
```

Ruby mirrors the same feature matrix as Python/Go: `affinity_workers/`, `batch_assign/`, `bulk_fanout/`, `bulk_operations/`, `cancellation/`, `child/`, `concurrency_*`, `conditions/`, `cron/`, `delayed/`, `dedupe/`, `durable*`, `events/`, `fanout*`, `guides/*` (ai_agents, batch_processing, document_processing, evaluator_optimizer, event_driven, human_in_the_loop, integrations, llm_pipelines, multi_agent, parallelization, rag_indexing, routing, scheduled_jobs, streaming, web_scraping, webhook_processing), `lifespans/`, `logger/`, `priority/`, `rate_limit/`, `retries`/`retry_after`, `scheduled/`, `sticky_workers/`, `streaming/`, `webhooks`, and `quickstart/`.

## TypeScript examples (`examples/typescript/`)

Tool-first agent workflow with Zod v4 validators (`examples/typescript/agent/workflow.ts:24794`):

```ts
const TemperatureInput = z.object({
  locationName: z.string(),
  coords: TemperatureCoordinates,
});
export const getTemperatureWorkflow = hatchet.workflow<TemperatureInputWithZod>({
  name: 'getTemperatureWorkflow',
  inputValidator: TemperatureInput,
  description: 'Get the current temperature at a location',
});
getTemperatureWorkflow.task({ name: 'getTemperature', fn: temperatureRequest });
export function createTemperatureWorkflowToolClaude() {
  return getTemperatureWorkflow.mcpTool('claude');
}
```

First-task quickstart (`examples/typescript/quickstart/workflows/first-task.ts:32680`):

```ts
export const firstTask = hatchet.task({
  name: 'first-task',
  fn: (input: SimpleInput, ctx): SimpleOutput => {
    return { TransformedMessage: input.Message.toLowerCase() };
  },
});
```

Other TypeScript areas: `affinity/`, `batch_assign/`, `durable*/`, `durable-streams/`, `events`/`on_event/`, `on_cron/`, `on_failure`/`on_success/`, `simple/` (bulk, client-run, cron, delay, enqueue, replay-cancel, run, schedule, stub-workflow, typed-run-methods, zod), `retries`/`retry_after`/`non_retryable`, `rate_limit/`, `priority/`, `sticky/`, `slot_cost/`, `streaming/`, `subscribe_to_stream/`, `timeouts`/`timeout`/`with_timeouts`, `webhooks/`, `welcome_email/`, `support_agent`/`support_agent_tools/`, `pdf_pipeline/`, `middleware/`, `logger`/`logging/`, `landing_page/`, `multiple_wf_concurrency/`, `inferred-typing/`, `legacy/`, `quickstart/`, and `e2e-worker.ts` plus `__e2e__/harness.ts`.

## Guides: agent and pipeline patterns (`examples/go/guides/`, all SDKs)

Reasoning-loop agent as a durable task (`examples/go/guides/ai-agents/main.go:2384`):

```go
agentTask := client.NewStandaloneDurableTask("reasoning-loop-agent", func(ctx hatchet.DurableContext, input map[string]interface{}) (map[string]interface{}, error) {
    query := "Hello"
    if q, ok := input["query"].(string); ok && q != "" {
        query = q
    }
    return agentReasoningLoop(query)
})
streamingTask := client.NewStandaloneDurableTask("streaming-agent-task", func(ctx hatchet.DurableContext, input map[string]interface{}) (map[string]interface{}, error) {
    tokens := []string{"Hello", " ", "world", "!"}
    for _, t := range tokens {
        ctx.PutStream(t)
    }
    return map[string]interface{}{"done": true}, nil
})
```

Multi-agent orchestrator delegating to specialists (`examples/go/guides/multi-agent/main.go:3150`):

```go
taskResult, err := specialist.Run(ctx, SpecialistInput{
    Task:    response.ToolCall.Args["task"],
    Context: strings.Join(contextParts, "\n"),
})
var result map[string]interface{}
if err := taskResult.Into(&result); err != nil {
    return nil, err
}
```

Guide coverage (each with `mock_*` fakes so no live LLM/scraper/OCR key is needed): `ai-agents`, `multi-agent`, `llm-pipelines`, `evaluator-optimizer` (`mock_llm.go`), `routing` (`mock_classifier.go`), `parallelization` (`mock_llm.go`), `rag-and-indexing`, `web-scraping` (`mock_scraper.go`), `document-processing` (`mock_ocr.go`), `batch-processing`, `event-driven` (+ `trigger.go`), `human-in-the-loop` (+ `trigger.go`), `streaming` (`client.go` + `main.go`), `webhook-processing`, `scheduled-jobs` (+ `trigger.go`), and `integrations/` (`llm_openai.go`, `embedding_openai.go`, `ocr_tesseract.go`).

## Migration guides, quickstarts, and setup

- `examples/go/migration-guides/mergent.go` (229 lines) and `temporal.go` show call-site translations such as `NewChargeOrderWithRetries` carrying what a Temporal `RetryPolicy`/activity options used to carry (`examples/go/migration-guides/temporal.go:4764`).
- TypeScript mirrors with `migration-guides/mergent.ts` and `temporal.ts`; Python with `migration_guides/celery.py`, `mergent.py`, `temporal.py`, `hatchet_client.py`; Ruby with `migration_guides/temporal.rb`.
- Quickstarts are minimal task + worker + runner triples: Go `simple/main.go` and `setup/client.go`, Python `quickstart/worker.py` + `run.py` + `workflows/first_task.py` + `hatchet_client.py`, Ruby `quickstart/run.rb` + `workflows/first_task.rb`, TypeScript `quickstart/worker.ts` + `run.ts` + `workflows/first-task.ts` + `hatchet-client.ts`.
- `examples/go/embedded/` is a standalone module (`module github.com/hatchet-dev/hatchet/examples/go/embedded`, `go 1.26.4`) pinning `hatchet v0.106.1` and `hatchet-embedded v0.105.0` (`examples/go/embedded/go.mod:1893`).

## Truncated files in this chunk (contents not fully visible)

- `examples/go/embedded/go.sum` — hash list cut after the first entries (`examples/go/embedded/go.sum:2177`, `... (truncated, 29808 more characters)`).
- `examples/go/migration-guides/temporal.go` — body cut mid-declaration at `func NewCharg` (`examples/go/migration-guides/temporal.go:5157`, `... (truncated, 11155 more characters)`).
- `examples/python/durable/worker.py` — cut inside `ChildKeyDedupResult` (`examples/python/durable/worker.py:13307`, `... (truncated, 3246 more characters)`).
- `examples/python/worker.py` — cut inside a durable-parent import list (`examples/python/worker.py:19565`, `... (truncated, 730 more characters)`).
- `examples/typescript/quickstart/tsconfig.json` — cut inside compiler-option comments (`examples/typescript/quickstart/tsconfig.json:32657`, `... (truncated, 813 more characters)`).

**Covers:** `examples/README.md`, `examples/go/`, `examples/python/`, `examples/ruby/`, `examples/typescript/`
