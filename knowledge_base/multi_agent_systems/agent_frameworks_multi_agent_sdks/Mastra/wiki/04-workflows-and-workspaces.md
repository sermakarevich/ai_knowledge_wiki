> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Workflows and Workspaces
**In one sentence:** This component provides the durable workflow engines (Inngest and Temporal adapters over the core `Workflow`/`Run` model) plus the workspace provider packages (sandbox and filesystem backends) and the shared cross-engine workflow test-utils suite.

## Key points
- The Inngest adapter exposes workflow/step construction via `init(inngest)` returning `{ createWorkflow, createStep }`, and exposes execution via `serve` from `@mastra/inngest`, which detects all Mastra Inngest workflows and registers them on the Inngest server (`workflows/README.md:9-17` [chunk ll. 8-20]).
- `createStep` in `workflows/inngest/src/index.ts` accepts `StepParams`, an `Agent`, a `Tool`, a `Processor`, or an `InngestWorkflow` (returned as-is to preserve nested-workflow identity), dispatching through the `isInngestWorkflow` / `isAgentCompatible` / `isToolStep` / `isStepParams` / `isProcessor` guards (`workflows/inngest/src/index.ts` [chunk ll. 28190-28377]).
- `InngestWorkflow extends Workflow` sets `engineType = 'inngest'` and splits `concurrency | rateLimit | throttle | debounce | priority | retries` plus `cron/inputData/initialState` out of the workflow params into flow-control and cron configs (`workflows/inngest/src/workflow.ts` [chunk ll. 31241-31360], `workflows/inngest/src/types.ts` [chunk ll. 31083-31131]).
- `InngestExecutionEngine extends DefaultExecutionEngine` is constructed with `(mastra, inngestStep, inngestAttempts, options)` and maps step-code errors to `NonRetriableError` so Inngest does not re-retry them, while function-level `retries` covers SDK-request failures (`workflows/inngest/src/execution-engine.ts:27412` [chunk ll. 27349-27440], `workflows/inngest/src/types.ts` [chunk ll. 31083-31131]).
- `InngestRun extends Run` retrieves output with a hybrid realtime-subscription plus polling fallback (`getRunOutput(_eventId, maxWaitMs = 300000)`), requiring workflow storage, and sends trigger/resume/time-travel events via `durable-event-payload` builders (`workflows/inngest/src/run.ts` [chunk ll. 30203-30300]).
- The Temporal adapter provides `TemporalWorkflow extends Workflow` with `engineType = 'temporal'`, `client`, `taskQueue`, and `startToCloseTimeout` (default `'1 minute'`), plus `init()` returning bound `createWorkflow`/`createStep`; `TemporalRun` supports only `start()`/`startAsync()` and throws for `stream`/`resume`/`restart`/`timeTravel` (`workflows/temporal/src/workflow.ts` [chunk ll. 36075-36196], `workflows/temporal/src/run.ts` [chunk ll. 32890-33052]).
- `workspaces/*` contains provider packages (agentcore, agentfs, apple-container, archil, azure, blaxel, cloudflare-sandbox, daytona, docker, e2b, e2b-desktop, files-sdk, gcs, google-drive, mesa, modal, platform-workspace, railway, s3, vercel) that each export filesystem/sandbox classes plus `*Provider` editor descriptors with `id`, `name`, `description`, `configSchema`, and `createFilesystem`/`createSandbox` factories (`workspaces/docker/src/provider.ts` [chunk ll. 58670-58760], `workspaces/agentfs/src/provider.ts` [chunk ll. 45897-45931]).
- `workflows/_test-utils` is a private `@internal/workflow-test-utils` package exporting domain factories (`createBasicExecutionWorkflows`, `createSuspendResumeWorkflows`, `createAbortWorkflows`, `createWorkspaceTests`, …) driven through `WorkflowCreatorContext`/`WorkflowTestContext` and the `DurableAgentLike` interface (`workflows/_test-utils/src/factory.ts` [chunk ll. 18067-18130], `workflows/_test-utils/src/types.ts` [chunk ll. 19247-19360]).

---
## Inngest engine
`serve`/`createServe`/`connect` all funnel through `collectInngestFunctions({ mastra, functions })`, which gathers every `InngestWorkflow` from `mastra.listWorkflows()` plus the first Inngest agent's durable workflows, de-duplicated by function id (`workflows/inngest/src/functions.ts` [chunk ll. 28024-28063], `workflows/inngest/src/serve.ts` [chunk ll. 30907-31012], `workflows/inngest/src/connect.ts` [chunk ll. 25481-25551]).

Verbatim signatures:

```ts
export function createServe<THandler>(
  adapter: InngestServeAdapter<THandler>,
): (options: MastraServeOptions) => THandler
export const serve: (options: MastraServeOptions) => ReturnType<typeof inngestServeHono> =
  createServe(inngestServeHono);
```

```ts
export interface MastraServeOptions {
  mastra: Mastra;
  inngest: Inngest;
  functions?: InngestFunction.Like[];
  registerOptions?: RegisterOptions;
}
```

```ts
export async function connect(options: MastraConnectOptions)
// MastraConnectOptions extends Omit<InngestConnectOptions, 'apps'> with
// { mastra: Mastra; inngest: Inngest; functions?: InngestFunction.Like[]; registerOptions?: RegisterOptions }
```

Minimal wiring from the README (`workflows/README.md` [chunk ll. 33-133]):

```ts
const { createWorkflow, createStep } = init(inngest);
// ...
export const mastra = new Mastra({
  vnext_workflows: { incrementWorkflow },
  server: {
    host: '0.0.0.0',
    apiRoutes: [
      {
        path: '/inngest/api',
        method: 'ALL',
        createHandler: async ({ mastra }) => inngestServe({ mastra, inngest }),
      },
    ],
  },
});
```

`InngestPubSub extends PubSub` maps `workflow.events.v2.{runId}` to channel `workflow:{workflowId}:{runId}` topic `watch`, and `agent.stream.{runId}` / `agent.control.{runId}` to channel `agent:{runId}` with topics `agent-stream` / `agent-control`; terminal agent events (`finish`/`error`) and control events are rethrown on publish failure, non-terminal ones are logged (`workflows/inngest/src/pubsub.ts` [chunk ll. 29144-29240]). `createInngestAgent({ agent, inngest })` wraps a core `Agent` as a durable agent whose workflow is auto-registered on the Mastra instance (`workflows/inngest/src/durable-agent/create-inngest-agent.ts` [chunk ll. 25552-25600]).

| Config surface | Fields |
|---|---|
| `InngestWorkflowConfig` | `WorkflowConfig` + `concurrency, rateLimit, throttle, debounce, priority, retries` + `cron, inputData, initialState` |
| `TemporalWorkflowParams` | `client: Client; taskQueue: string; startToCloseTimeout?: string; retry?: ActivityOptions['retry']` |

## Temporal engine
`TemporalWorkflow.createRun()` builds a `TemporalRun` carrying `workflowId`, `runId`, `resourceId`, schemas, execution engine/graph, retry config, and serialized step graph; `TemporalRun.start()` calls `client.workflow.start(toWorkflowType(workflowId), { taskQueue, workflowId: runId, args: [{ inputData, initialState, requestContext, runId, resourceId, … }] })` and awaits `handle.result()`, while `startAsync()` returns `{ runId }` without awaiting (`workflows/temporal/src/workflow.ts` [chunk ll. 36075-36196], `workflows/temporal/src/run.ts` [chunk ll. 32890-33052]).

`MastraPlugin implements WorkerPlugin` (`workflows/temporal/src/plugin.ts` [chunk ll. 32623-32798]) bundles the entry file into `node_modules/.mastra`, emits `workflow.mjs`, `activities.mjs`, and `activity-bindings.json` via `buildTemporalWorkflowModule` / `buildTemporalActivitiesModule`, and merges generated activities into worker options in `configureWorker()`. The `transforms/` directory implements the Babel/Rollup rewrites (`workflows.ts`, `activities.ts`, `shared.ts`) that enforce static-string workflow ids (`getWorkflowIdMetadata` throws `Workflow id must be a static string …` otherwise) (`workflows/temporal/src/transforms/workflows.ts` [chunk ll. 35682-35760]).

## Workflow test-utils
`workflows/_test-utils/src/types.ts` defines `DurableAgentLike` (`id`, `name`, `stream`, `prepare`, optional `resume`/`observe`/`recover`/`listActiveRuns`/`recoverActiveRuns`), `CreateAgentConfig` (with `exactId`, `isolatedPubsub`, `recovery`, `fga`, `agents`, `memory` passthroughs), `WorkflowCreatorContext` (`createWorkflow`, `createStep`, plus optional `cloneStep`/`cloneWorkflow`), and `WorkflowTestContext` (`execute` + `skipTests`) (`workflows/_test-utils/src/types.ts` [chunk ll. 19247-19360]). `factory.ts` wires ~40 durable-agent domain creators (`createAdvancedTests`, `createCallbackTests`, `createBackgroundTaskTests`, `createRecoveryTests`, `createFGATests`, `createWorkspaceTests`, …) and ~25 workflow domain pairs (`basic-execution`, `variable-resolution`, `suspend-resume`, `time-travel`, `nested-workflows`, `agent-step`, `abort`, `streaming`, `restart`, `storage`, `clone`, …) (`workflows/_test-utils/src/factory.ts` [chunk ll. 18067-18130]).

Notable domains: `suspend-resume.ts` (4708 lines) builds `suspend-test-workflow` where step2 calls `suspend({ reason: 'waiting for approval' })` with a matching `suspendSchema`; `abort.ts` passes `abortSignal`/`abort()` into step `execute` and propagates abort into nested workflows; `workspace.ts` asserts the registry entry carries `workspace` through `prepare()` and that tools receive it via `options?.workspace` (`workflows/_test-utils/src/domains/suspend-resume.ts` [chunk ll. 13674-13760], `workflows/_test-utils/src/domains/abort.ts` [chunk ll. 262-310], `workflows/_test-utils/src/domains/workspace.ts` [chunk ll. 17786-17961]).

## Workspaces
Each provider package follows the same shape: `src/index.ts` re-exports, `src/provider.ts` exports a `*Provider` descriptor for `MastraEditor`, and `src/filesystem/` / `src/sandbox/` implement the backend. `platform-workspace/src/index.ts` exports `PlatformClient`, `PlatformFilesystem`, `Template`, `PlatformSandbox`, `createRepoTemplate`, `platformFilesystemProvider`, `platformSandboxProvider`, `execViaPrivateNetwork`, and `InProcessSandboxAddressRegistry` (`workspaces/platform-workspace/src/index.ts` [chunk ll. 76645-76697]).

| Package | Backend kind (from chunk) |
|---|---|
| agentfs | Turso/SQLite-backed filesystem (`AgentFSFilesystem`, `agentfsFilesystemProvider`) |
| docker | Local container sandbox (`DockerSandbox`, `dockerSandboxProvider`, `DockerProviderConfig`) |
| s3 | S3-compatible filesystem (`S3Client`-based, `S3MountConfig` with `bucket`, `region`, `endpoint`, `prefix`, `readOnly`) |
| modal / railway / vercel / e2b / azure / daytona / blaxel / cloudflare-sandbox / agentcore / apple-container / archil / mesa | Remote sandbox providers, each with `src/sandbox/` + `src/provider.ts` |
| gcs / google-drive / files-sdk | File/blob-store providers |
| platform-workspace | Platform client + filesystem + sandbox + repo templates + private-net exec |

`DockerProviderConfig` fields (verbatim subset): `image` (default `'node:22-slim'`), `timeout` (default `300_000`), `env`, `volumes`, `network`, `workingDir`, `privileged`, `memory`, `memorySwap`, `cpuShares`, `cpuQuota`, `cpuPeriod`, `pidsLimit`, `readonlyRootfs`, `capDrop`, `capAdd`, `securityOpt`, `ulimits`, `tmpfs`, `mounts` (`workspaces/docker/src/provider.ts` [chunk ll. 58670-58760]). `S3MountConfig extends FilesystemMountConfig` with `type: 's3'`, `bucket`, `region`, `endpoint`, `accessKeyId`, `secretAccessKey`, `sessionToken`, `prefix`, `readOnly`, plus a `MIME_TYPES` table and `isNotFoundError` handling `NotFound`/`NoSuchKey`/`404` (`workspaces/s3/src/filesystem/index.ts` [chunk ll. 82142-82260]).

Truncated in the source chunk (contents beyond the visible prefix were cut, so not documented here): `workflows/_test-utils/CHANGELOG.md`, `domains/agent-step.ts`, `domains/basic-execution.ts`, `domains/branching.ts`, `domains/callbacks.ts`, `domains/foreach.ts`, `domains/loops.ts`, `domains/suspend-resume.ts`, `domains/streaming.ts`, `domains/time-travel.ts`, `domains/variable-resolution.ts`, `domains/restart.ts`, `domains/storage.ts`, `workflows/inngest/src/index.ts` (tail past `createStepFromParams`), `workflows/inngest/src/pubsub.ts` (tail), `workflows/temporal` transform files, and the bulk of `workspaces/*/src/sandbox/*.ts` implementation bodies.

**Covers:** `workflows/README.md`, `workflows/_test-utils`, `workflows/inngest`, `workflows/temporal`, `workspaces/*` (agentcore, agentfs, apple-container, archil, azure, blaxel, cloudflare-sandbox, daytona, docker, e2b, e2b-desktop, files-sdk, gcs, google-drive, mesa, modal, platform-workspace, railway, s3, vercel)
