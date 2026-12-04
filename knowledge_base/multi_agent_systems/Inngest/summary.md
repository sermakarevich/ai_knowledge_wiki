# Technical Analysis: inngest/inngest

**Repository:** https://github.com/inngest/inngest
**Version analyzed:** unknown
**Date:** 2026-10-10
**Wiki:** [[index]]

## 1. Overview

Problem space: background jobs, queues, cron, retries, and cross-step state are normally separate infrastructure. Developers must provision brokers, manage idempotency/debounce/throttle/concurrency, persist intermediate outputs, and handle long sleeps (`waitForEvent`, unbounded waits, multi-day debounce) without losing progress on failure or deploy.

How the repo addresses it: `inngest/inngest` is a durable-functions server plus CLIs, protobuf contracts, and dashboard UIs. Developers define functions in language SDKs (`inngest-js`, `inngest-py`, `inngestgo`, `inngest-kt` — `README.md:131`), run `npx inngest-cli@latest dev` with dashboard at `http://localhost:8288` (`README.md:76`, `README.md:80`), deploy apps to own infrastructure, sync via `PUT` (`docs/SDK_SPEC.md`), and the server invokes app handlers over HTTPS on trigger match (`README.md:16-20`). Execution is step-memoized: each `step.run` output/error is persisted so retries resume from the last completed step (`README.md:30`, `pkg/execution/execution.go:53-90`).

Primary user: backend/application developer shipping event-driven workflows (API side effects, image pipelines, batch, cron, human-in-the-loop waits) who wants local Dev Server parity with self-hosted production without operating queue/state/scheduler internals.

## 2. High-Level Architecture

```
 SDK App (JS/Python/Go/Kotlin)
   │  HTTPS: sync PUT /fn/register, events POST, step replies
   ▼
 Event API (chi router) ──► Event stream (buffer)
   │                           │
   │                           ▼
   │                         Runner ──► State store (create initial run state)
   │                           │              │
   │                           ▼              ▼
   │                         Queue (multi-tenant, flow-control, batching)
   │                           │
   │                           ▼
   └────────────────────── Executor ──► State store / Database
                                    │
                                    ▼
                          Core API / GraphQL+REST ──► Dashboard UI / dev-server UI
                                    │
                                    ▼
                          Connect Gateway (WS/gRPC) ◄──► persistent SDK workers
```

Components and jobs are defined in `README.md:148-160`: Event API (auth via Event Keys, publish to stream), Event stream, Runner (schedule by event type, `waitForEvent` resume, `cancelOn`, history write), Queue (concurrency/throttling/prioritization/debouncing/rate-limiting/batching), Executor (step traversal, retries, incremental state writes), State store (triggering events, step outputs/errors), Database (Apps, Functions, Events, run results), API (GraphQL/REST), Dashboard UI.

Data-flow narrative:

1. SDK syncs function configs; Dev Server loads them into an in-memory trigger map (production: DataStore + Core API + `inngest deploy`) (`docs/DEVSERVER_ARCHITECTURE.md` via 05-docs.md:73-80, 05-docs.md:88-94).
2. SDK posts events to `POST /e/{key}` or `POST /invoke/{slug}`; `NewAPI(Options)` validates keys, `ParseStream` handles JSON/multipart/urlencoded within `AbsoluteMaxEventSize`/`MaxEvents`, normalizes and hands to handler via errgroup (`pkg/api/api.go:44-90`, `pkg/api/api.go:170-291`, `pkg/eventstream/eventstream.go:37-50`).
3. Runner matches event triggers to functions, creates run state, enqueues subject to flow-control and constraint checks (`ConstraintAPI.Check/Acquire`) (`README.md:150`, `proto/constraintapi/v1/service.proto:106`).
4. Queue (Redis Lua: `enqueue/dequeue/lease/requeue/partitionLease/backlogRefill`) plus `pkg/constraintapi` Lua (`acquire/check/extend/release`) order and lease work (`pkg/execution/queue/interface.go:15-60`, `pkg/execution/state/redis_state/key_generator.go:1-60`).
5. Executor drives the function DAG over HTTP (serve) or Connect gateway (persistent WS/gRPC), writes each action output/error to State, retries on failure with `BackoffTable` (`pkg/backoff/backoff.go:11-50`), handles sleep/wait/invoke/AI/signal opcodes (`pkg/enums/opcode.go:7-45`).
6. Management surfaces (apiv1/v2, coreapi, debugapi, realtime SSE) expose runs/events/traces/checkpoints; UIs poll/subscribe over GraphQL (`pkg/api/apiv1/apiv1.go:638-753`, `pkg/connect/gateway.go:45-52`).

Persistent state lives in two layers: (a) run State store — Redis (Lua scripts under `pkg/execution/state/redis_state/lua/`) or SQLite/Postgres via `pkg/db/{sqlite,postgres}` + `pkg/cqrs`; (b) system Database — `trace_runs/traces/spans/event_batches/function_finishes/function_runs/history/events` with 30-day status-gated manual retention, no auto-truncate (`docs/POSTGRES_RETENTION.md` via 05-docs.md:698-714). Dev Server defaults to SQLite + in-memory; `start` requires external persistence (`cmd/start/start.go:7621`).

## 3. The Durable Function

Representation: a trigger→steps DAG. `Function{Name, Slug, ID, ConfigVersion, Priority, Timeouts, ConcurrencyLimits, …}` in `pkg/inngest/function.go:60-130`; deployed form `DeployedFunction{ID, Slug, Function, AccountID, EnvironmentID, AppID, AppName, PausedAt, ArchivedAt, DrainedAt}` in `pkg/inngest/function.go:60-130`. Config schema requires `id/name/triggers` with optional `steps`, `throttle`, `retries`, docker/http runtimes (`schema.json:1261-1266`). Wire triggers are Events (dot-notation `cart/session.created` with `data/user/ts`), Cron, webhooks; flow control is concurrency/throttle/debounce/rate-limit/priority/singleton/batch (`README.md:28-30`, `docs/SDK_SPEC.md`).

Named kinds/types with file:line:

- `Event{ID, Name, Data, Timestamp, Version, Meta, User}` and `TrackedEvent` — `pkg/event/event.go:60-95`
- `Opcode` taxonomy: `OpcodeStep, OpcodeStepRun, OpcodeStepError, OpcodeStepPlanned, OpcodeSleep, OpcodeWaitForEvent, OpcodeInvokeFunction, OpcodeAIGateway, OpcodeGateway, OpcodeWaitForSignal, OpcodeRunComplete, OpcodeStepFailed, OpcodeSyncRunComplete, OpcodeDiscoveryRequest, OpcodeDeferAdd, OpcodeDeferAbort` — `pkg/enums/opcode.go:7-45`; classifiers `OpcodeIsSync/Async/Lazy/Priority` — `pkg/enums/opcode.go:48-90`
- `Executor{Schedule, Execute}` — `pkg/execution/execution.go:53-90`
- `QueueItem, Backlog, ShadowPartition`, `DequeueCapacityLeased/RequeueCapacityLeased/LeaseBacklog/LeaseShadowPartition/LeaseConstraints` — `pkg/execution/queue/interface.go:15-60`
- `ConnectMessage{kind, payload}` + 16 `GatewayMessageType` values — `proto/connect/v1/connect.proto:12`, `proto/connect/v1/connect.proto:28`
- `RunService` 16 RPCs over `Metadata{ID, Config, RunMetrics, stack}` — `proto/state/v2/state.proto:208`, `proto/state/v2/state.proto:11`
- `ConstraintAPI{Check, Acquire, ExtendLease, Release, Set/Adjust/Get/ReleaseSemaphore}` — `proto/constraintapi/v1/service.proto:206`
- `Sandbox{...}`, `SandboxResourceSpec`, `CreateSandboxRequest` — `proto/api/v2/sandbox.proto:63`, `proto/api/v2/sandbox.proto:91`, `proto/api/v2/sandbox.proto:143`

Key queries: trigger match by event name/CEL expression, run lookup by ID, CEL run filter. Verbatim SDK definition snippet (`README.md:34`):

```typescript
export default inngest.createFunction(
  {
    id: "import-product-images",
    concurrency: {
      key: "event.data.userId",
      limit: 10
    }
  },
  { event: "shop/product.imported" },
  async ({ event, step }) => {
    const s3Urls = await step.run("copy-images-to-s3", async () => {
      return copyAllImagesToS3(event.data.imageURLs);
    });
    await step.run("resize-images", async () => {
      await resizer.bulk({ urls: s3Urls, quality: 0.9, maxWidth: 1024 });
    })
  };
);
```

Send side (`README.md:57`):

```typescript
await inngest.send({
  name: "shop/product.imported",
  data: {
    userId: "01J8G44701QYGE0DH65PZM8DPM",
    imageURLs: [
      "https://useruploads.acme.com/q2345678/1094.jpg",
      "https://useruploads.acme.com/q2345678/1095.jpg"
    ],
  },
});
```

## 4. LLM / External Service Integration

The OSS server makes no mandatory LLM/API call on the hot path. Event ingest, scheduling, queueing, execution, and state writes operate without external keys. Optional AI surface exists:

- Opcodes `OpcodeAIGateway` and `OpcodeGateway` plus `Gateway/Fetch` and `SendEvent` steps are part of the SDK spec (`docs/SDK_SPEC_GAP_ANALYSIS.md` via 05-docs.md:1504-1529); `OpcodeAIGateway` is enumerated in `pkg/enums/opcode.go:7-45`.
- AI cost estimation reads a slimmed LiteLLM snapshot at `pkg/tracing/metadata/extractors/model_prices.json`, refreshed by `scripts/update-model-prices.sh:21-28` from `https://raw.githubusercontent.com/BerriAI/litellm/refs/heads/litellm_internal_staging/model_prices_and_context_window.json` and slimmed by `go run ./tools/model-prices -in` to only `input_cost_per_token/output_cost_per_token` (`tools/model-prices/main.go:893`, `tools/model-prices/main.go:937`).
- Telemetry records `FeatureObservations{ai_metadata_extraction, extended_traces, send_events}` with OTel provider/failure reasons (`OTEL_PROVIDER_MISSING`, `DISABLED_BY_USER`, `EVENT_KEY_MISSING`) (`proto/sdk_feature_observations/v1/feature_observations.proto:7`).
- External fetches at install/CI time only: CLI artifact CDN `https://cli.inngest.com/artifact/v${version}/...` falling back to `https://github.com/inngest/inngest/releases/download/v${version}/...` (`npm/postinstall.ts:33-46`); Cloud sandbox bridge proxies only `sandboxes:`-permission routes plus `GET /dev/cloud/status` and requires stored login (`cmd/internal/cloudsandboxes/cloudsandboxes.go:5955`).

Required vs optional env: no LLM key is required. `INNGEST_EVENT_KEY` / `INNGEST_SIGNING_KEY` are the auth keys for events and sync; `INNGEST_DEV`, `INNGEST_API_KEY`, `INNGEST_ENV`, `INNGEST_API_HOST` select target; `INNGEST_CONFIG_DIR` overrides `~/.config/inngest` (`cmd/auth/README.md:881`, `cmd/apiv2cli/cmd.go:157`).

## 5. The Event-to-Execution Pipeline

1. Bootstrap binary — `main()` in `cmd/main.go:7258` forces `TZ=UTC` and calls `execute()`; `cmd/root.go:7324` builds the `inngest` CLI with global flags `--json/--verbose/--log-level` (`cmd/root.go:7307`) and `Before/After` telemetry hooks (`cmd/root.go:7334`).
2. Serve locally or with persistence — `dev` action in `cmd/devserver/devserver.go:3939` loads `config.Dev`, maps ports, builds `devserver.StartOpts`, attaches OTLP tracers, calls `devserver.New` (`cmd/devserver/devserver.go:4005`); `start` action in `cmd/start/start.go:7621` requires even-length hex `--signing-key` and ≥1 `--event-key` (`cmd/start/start.go:7673`), sets `ServerKindCloud`, `Persist: true, RequireKeys: true` (`cmd/start/start.go:7726`).
3. Receive event — `NewAPI(o Options)` in `pkg/api/api.go:44-90` mounts `GET /health`, `POST /e/{key}`, `POST /invoke/{slug}`; `ReceiveEvent` in `pkg/api/api.go:170-291` validates key (401/503), then errgroup runs `ParseStream` in `pkg/eventstream/eventstream.go:37-50`, ID collection, and `NormalizeInbound` + handler per event.
4. Build invocation — `Invoke` in `pkg/api/api.go:319-363` unescapes slug, decodes body, calls `NewInvocationEvent` in `pkg/event/event.go:25-35`, then `ResolveSessions()` before `Validate()`.
5. Schedule run — `Schedule(ctx, r ScheduleRequest)` in `pkg/execution/execution.go:53-90` creates initial state (filtering for rate-limit/debounce/batch must precede it per docstring at `pkg/execution/execution.go:70-78`); Runner handles `waitForEvent` resume and `cancelOn` (`README.md:150`).
6. Constrain and enqueue — `acquire.go/check.go/extend.go/release.go/semaphore.go/scavenge.go` in `pkg/constraintapi/acquire.go:1-40` plus Lua `acquire/check/extend/release/gcra` gate capacity; queue options `DequeueCapacityLeased/RequeueCapacityLeased/LeaseBacklog/LeaseShadowPartition/LeaseConstraints` in `pkg/execution/queue/interface.go:15-60` lease work; connect routing forwards via `routing/router.go` (`pkg/connect/routing/router.go:1-60`).
7. Execute and persist — `Execute(ctx, …)` in `pkg/execution/execution.go:53-90` traverses the DAG, dispatches via serve HTTP or gateway `Forward/Reply` (`proto/connect/v1/service.proto:10`), processes lazy `OpcodeDeferAdd/OpcodeDeferAbort` inline and emits `inngest/deferred.schedule` at finalize (`docs/defer.md` via 05-docs.md:4490-4558), writes outputs via `SaveStep/SavePending/SaveDefer` (`proto/state/v2/state.proto:208`), retries with `TableBackoff/ExponentialJitterBackoff` (`pkg/backoff/backoff.go:11-50`).
8. Observe and manage — `AddRoutes` in `pkg/api/apiv1/apiv1.go:638-753` serves signals/events/runs/cancellations/traces/checkpoints; run-output JWTs via `CreateRunJWT/VerifyRunJWT` in `pkg/api/apiv1/apiv1auth/apiv1auth.go:808-898`; `debug` gRPC (`cmd/debug/cmd.go:2179`) inspects partitions/items/pauses/batches/singletons/debounces/backlogs; `doctor healthcheck` in `cmd/doctor/healthcheck/cmd.go:4313` probes `HealthPath` and connect `ReadyPath`.

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `pkg/api/api.go` | 37-90, 117-168, 170-291, 319-363 | Event ingest router, start/shutdown, receive/invoke handlers |
| `pkg/execution/execution.go` | 53-90 | `Executor` interface (`Schedule`, `Execute`) and atomicity contract |
| `pkg/inngest/function.go` | 60-130 | Function/DeployedFunction domain model (trigger→steps DAG) |
| `pkg/enums/opcode.go` | 7-90 | Opcode taxonomy and sync/async/lazy/priority classifiers |
| `pkg/execution/queue/interface.go` | 15-80 | Queue producer/consumer contracts and lease options |
| `pkg/execution/state/redis_state/redis_state.go` | — | Redis state impl (`SaveDefer`, `LoadDefers`, queue ops) + Lua |
| `pkg/constraintapi/acquire.go` | 1-40 | Capacity acquire entry; Lua enforces rate/concurrency/throttle |
| `pkg/connect/gateway.go` | 45-140 | Gateway constants, control/data channel split, draining |
| `proto/connect/v1/connect.proto` | 12-176 | SDK↔gateway wire envelope and 16 message types |
| `proto/api/v2/service.proto` | 15-220 | Public v2 REST+gRPC surface, authz, OpenAPI tags |
| `proto/state/v2/state.proto` | 11-208 | Durable run-state schema and 16 `RunService` RPCs |
| `cmd/devserver/devserver.go` | 3939-4005 | Dev Server startup, config mapping, tracer attach |
| `cmd/start/start.go` | 7621-7726 | Production start, key validation, persistence forcing |
| `pkg/config/config.go` | 35-95 | `Config` struct, `Load/Default/Dev` loaders, CUE defaults |
| `pkg/cqrs/cqrs.go` | 29-60 | CQRS `Manager` composing app/run/event/history/trace stores |
| `pkg/api/apiv1/apiv1.go` | 543-753 | Management API opts and route table |
| `tools/convert-openapi/main.go` | 27-352 | OpenAPI v2→v3 conversion, cleanup, server/enum fixups |
| `tools/release-notes/main.go` | 2458 + subcommands | Changelog/PR-body/prerelease assembly from PR metadata |
| `ui/apps/dev-server-ui/src/store/devApi.ts` | 109 | Dev UI data layer over Core API GraphQL |
| `tests/golang/golang_sdk_util.go` | 31-185 | E2E SDK harness (`NewSDKHandler`, run capture) |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `go` toolchain | `1.24+` (`.github/copilot-instructions.md:67`) | Build/test backend; devcontainer defaults `1.18-bullseye`/`1-bullseye` |
| `pnpm` | `10.18.2` (`ui/package.json`, `.tool-versions`) | UI monorepo installs/builds |
| `nodejs` | `22.x` (`ui/package.json`, `docs/api-docs/package.json`); volta `24.13.0` (`npm/package.json:35-37`) | UI builds, api-docs site |
| `adm-zip` | `^0.5.10` (`npm/package.json:38-43`) | Unpack Windows `.zip` CLI artifact in postinstall |
| `debug` | `^4.3.4` (`npm/package.json:38-43`) | Postinstall logging |
| `node-fetch` | `^2.6.7` (`npm/package.json:38-43`) | Download CLI binary (CDN→GitHub fallback) |
| `tar` | `^7.5.3` (`npm/package.json:38-43`) | Extract Linux/macOS `.tar.gz` CLI artifact |
| `cel.dev/expr` | `v0.25.1` (`vendor/modules.txt:1546338`) | CEL expression protos for trigger/batch/event filters |
| `connectrpc.com/connect` | `v1.16.1` (`vendor/modules.txt`) | Connect-Go gateway/client RPC |
| `cuelang.org/go` | `v0.4.2` (`vendor/modules.txt`) | CUE config parsing/validation |
| `github.com/99designs/gqlgen` | `v0.17.27` (`vendor/modules.txt`, `tools.go:1981-1994`) | GraphQL server codegen |
| `google.golang.org/grpc` + `protobuf` | vendored (`vendor/google.golang.org`) | gRPC services, generated stubs |
| `go.opentelemetry.io/otel` | vendored (`vendor/go.opentelemetry.io`) | Tracing/metrics, span propagation |
| `modernc.org/sqlite` | vendored (`vendor/modernc.org`) | Pure-Go embedded SQLite for dev/test |
| `github.com/aws/aws-sdk-go-v2/service/sqs` | `v1.34.3` (`vendor/modules.txt`) | SQS queue driver |
| `github.com/aws/aws-sdk-go-v2/service/sns` | `v1.31.3` (`vendor/modules.txt`) | SNS event path |
| `cloud.google.com/go/pubsub` | `v1.41.0` (`vendor/modules.txt`) | PubSub decoupling driver |
| `golangci-lint` | `v2.1.2` (devcontainer `Dockerfile:23`); CI `v2.13.2` (`.github/workflows/go.yaml:1040`) | Lint |
| `buf` + `protoc-gen-go/go-grpc/grpc-gateway/connect-go` | pinned via `buf.gen.yaml`, `flake.nix:671-790` (`grpc-gateway v2.28.0-strict-query-parameters-0bd4dcb0`) | Protobuf codegen + OpenAPI |
| `sqlc` | via `sqlc.yaml:1538-1858` | Postgres/SQLite typed queries |
| `tygo` + `cmd/tygo-collect` | via `tygo.yaml:1999-2034` | Go→TypeScript span-metadata types |

## 8. CLI / Usage Surface

Entry points: Go binary built from `./cmd/` as `inngest` (`CGO_ENABLED=0`, `main: ./cmd/`) (`.goreleaser.yml:178-192`); UTC forced in `cmd/main.go:7258`; root in `cmd/root.go:7324`; npm wrapper `inngest-cli` with `bin/inngest` launcher delegating to `inngest.exe` on Windows (`npm/package.json:21-24`, `npm/bin/inngest:10-34`); installer `install.sh:931-1241` (SHA-256 verify, OS/arch map).

Commands:

| Command | Source | Effect |
|---|---|---|
| `inngest dev` | `cmd/devserver/cmd.go:3717` | Local Dev Server; flags `--sdk-url/-u`, `--no-discovery/--no-poll`, `--port/-p`, `--persist`, `--poll-interval`, `--retry-interval`, `--queue-workers`, `--tick`, connect ports/IPs, hidden sqlite/postgres/debug flags |
| `inngest start` | `cmd/start/cmd.go:7410` | Server with external persistence; requires `--signing-key` (even hex) + `--event-key`, validates postgres pools |
| `inngest api <endpoint>` | `cmd/apiv2cli/cmd.go:90` | Auto-generated per-endpoint v2 REST client; default `http://localhost:8288/api/v2` (`cmd/apiv2cli/cmd.go:68`); `--prod/--api-host/--api-port/--api-key/--signing-key/--env/--timeout/--raw/--body/--body-file` |
| `inngest login/logout/auth status` | `cmd/auth/cmd.go:915` | OAuth device flow; `--no-browser/--force/--insecure-storage/--json` |
| `inngest alpha api/conformance/debug/doctor` | `cmd/alpha.go:19` | Hidden experimental group; `api` stub redirects to top-level `api` |
| `inngest debug queue/pause/batch/singleton/debounce/constraintapi` | `cmd/debug/cmd.go:2179` | gRPC introspection at `--addr localhost:7777` |
| `inngest conformance run/list/doctor/report` | `cmd/conformance/cmd.go:1507` | SDK conformance over `serve\|connect`; `--sdk-url/--transport/--suite/--case/--report-format` |
| `inngest doctor` / `doctor healthcheck` | `cmd/doctor/cmd.go:4148` | Probes `HealthPath` + connect `ReadyPath`; `--host/--port/--connect-gateway-port/--scheme/--timeout` |
| `inngest version` | `cmd/version/version.go:8464` | Prints version + update notice |

Env-var table:

| Variable | Used by | Meaning |
|---|---|---|
| `INNGEST_EVENT_KEY` | SDK spec, `cmd/internal/config` | Event ingest auth; comma-split to slice |
| `INNGEST_SIGNING_KEY` | `cmd/start`, tests, `cmd/internal/config` | Sync/step auth; hex-decoded |
| `INNGEST_API_KEY` | `cmd/apiv2cli` (`INNGEST_API_KEY`) | Bearer for v2 API; precedence over signing key |
| `INNGEST_ENV` | `cmd/apiv2cli` | Env slug header |
| `INNGEST_API_HOST` | `cmd/internal/auth/client.go:4751` | Issuer override; strips `/api/v2\|/v2\|/api` |
| `INNGEST_DEV` | SDK harness, sandbox bridge | Dev-server URL override |
| `INNGEST_CONFIG_DIR` | `cmd/auth/README.md:877` | Overrides `~/.config/inngest` |
| `INNGEST_SDK_URL/EVENT_KEY` | `cmd/internal/config/config.go:6692` | Comma-split app URLs/keys |
| `LOG_LEVEL/LOG_HANDLER` | `cmd/root.go:7334` | Set from `--log-level/--verbose/--json`/TTY |
| `TEST_MODE`, `SDK_URL`, `API_URL`, `EVENT_URL`, `PROXY_URL` | `tests/main.go`, e2e | Harness wiring |
| `EXPERIMENTAL_KEY_QUEUES_ENABLE`, `TEST_DATABASE`, `EXPERIMENTAL_SPLIT_BATCH_PARTITION_BY_FUNCTION` | `e2e.yml` | E2E matrix toggles |

Config: `inngest.json|yaml|yml` searched upward + `~/.config/inngest`; priority file < `INNGEST_*` env < CLI flag (`cmd/internal/config/config.go:6634`, `cmd/internal/config/config.go:6730`); `Config{Log, EventAPI, CoreAPI, Execution, EventStream, Queue, State, ServerKind}` (`pkg/config/config.go:51-95`); dev defaults embed `signingKey: dev-signing-key` via CUE.

## 9. Extensibility Points

| Extension | Where to extend |
|---|---|
| New REST v2 endpoint | Define `rpc` in `proto/api/v2/service.proto`, implement `func (s *Service) YourNewEndpoint` in `pkg/api/v2/service.go`, run `make protobuf` then `make docs`, optionally add `docs/api_v2_examples.json` (`docs/IMPLEMENTING_NEW_REST_API_V2_ENDPOINTS.md`) |
| New execution opcode / step kind | Add to `pkg/enums/opcode.go:7-45` + classifier, handle in `pkg/execution/executor/executor.go` and `pkg/execution/driver/driver.go`, extend `proto/state/v2` if persisted |
| New queue/state backend | Implement `queue.Producer/Consumer` (`pkg/execution/queue/interface.go`), `state.RunService`/`PauseStore` (`pkg/execution/state/state.go`), wire via `pkg/config/config.go` `Queue.Service`/`State.Service`; see SQS (`pkg/execution/queue/sqsqueue`), Redis Lua (`pkg/execution/state/redis_state/lua/`), Postgres/SQLite (`pkg/db/`) |
| New constraint (concurrency/throttle/rate/semaphore) | Add Lua in `pkg/constraintapi/*.lua` + Go entry in `acquire.go/check.go/extend.go/release.go/semaphore.go`, extend `proto/constraintapi/v1/service.proto` |
| New Connect message / gateway behavior | Extend `GatewayMessageType` + payloads in `proto/connect/v1/connect.proto:28`, add `gateway_msg_*.go` handler in `pkg/connect/`, state Lua in `pkg/connect/state/` |
| New CLI command / debug probe | Add `cli.Command` under `cmd/<name>/` and register in `cmd/root.go:7370` (or `cmd/alpha.go:24` for experimental); debug RPCs go in `proto/debug/v1/service.proto:14` + `cmd/debug/` |
| New UI surface | Dashboard: `ui/apps/dashboard/src/components/` + GraphQL docs consumed via `graphql.config.ts:1028-1051` codegen to `./src/gql/`; dev-server UI: `ui/apps/dev-server-ui/src/store/` + `codegen.ts`; shared: `ui/packages/components/src/` with token-only colors (`bg-canvasBase`) |
| New docs/API example | Edit `docs/api_v2_examples.json` (read-only to `make docs`; fails on unknown path/method/status) and run `make docs`/`make openapi` (`tools/convert-openapi/main.go`) |
| New release-note category | Edit `cliff.toml:569-612` parsers + `.github/workflows/commits.yml` task types + `tools/release-notes/exclude.go:2220` |

## 10. Limitations and Gotchas

- **No automatic Postgres retention — manual status-gated deletes only.** Self-hosted never truncates; age-alone deletion destroys in-flight debounce (up to 7d), `waitForEvent` (unbounded), retries (up to 24h). Must run Pipeline A/B/C in children-before-anchor order with `status` gate and `NOT EXISTS` guard for events (`docs/POSTGRES_RETENTION.md` via 05-docs.md:693-726). There is no retention flag and no background GC.
- **`inngest start` refuses to boot without keys.** Requires even-length hex `--signing-key` and ≥1 `--event-key`, plus `postgres-max-open-conns > 1` and `idle ≤ open`; `RequireKeys` and `Persist` are forced (`cmd/start/start.go:7673`, `cmd/start/start.go:7699`). Dev Server without keys leaves protected routes (`/fn/register`, `/v1/*`, `/v0/*`) open, which auth tests pin as 401-only-when-key-configured (`tests/auth/auth_middleware_test.go:15`).
- **Cloud sandbox bridge is loopback-only and non-retrying.** Only `sandboxes:` routes + `GET /dev/cloud/status` proxy; enforces loopback `RemoteAddr`/`Host`, same-origin `Origin`, rejects `..`; needs paid plan + default VPC; resources are billable and survive dev-server stop; IDs persist under `~/.config/inngest/dev-sandboxes`; ambiguous failures must be inspected before repeat (`cmd/internal/cloudsandboxes/cloudsandboxes.go:5955`, `README.md:98-122`).
- **npm install silently yields a stub unless postinstall runs.** `npm/postinstall.js:1-11` is an 11-line dev stub overwritten by `tsc`; `SKIP_POSTINSTALL` or `--ignore-scripts` leaves `bin/` empty and `bin/inngest` exits 1 with rebuild instructions (`npm/bin/inngest:10-34`). Only `linux/darwin→.tar.gz` and `win32→.zip`, only `arm64/x64→arm64/amd64`; others throw `Unsupported platform/architecture` (`npm/postinstall.ts:15-44`).
- **Strict payload/state ceilings.** `DefaultMaxEventSize 512KB` / `AbsoluteMaxEventSize 3MB`, step input/output `4MB` each, state `32MB`, function timeout `2h`, retry window `24h`, debounce `1s–7d` (`pkg/consts/consts.go:8-80`); defer caps `MaxDefersPerRun 20`, `MaxDeferInputSize/Aggregate 4MB` with per-count overflow lacking a sentinel (SDK retransmit absorbed) (`docs/defer.md` via 05-docs.md:4484-4504).
- **Generated artifacts must not be hand-edited.** `proto/gen/` stubs, `docs/openapi/v2|v3/api/v2/`, `docs/api-docs/public/api-specs/` + `content/docs/v2/`, `ui/**/src/gql/`, `pkg/api/v2/include_selectors.gen.go` are outputs of `make protobuf/docs/openapi/gen`; dirty `make gen protobuf` fails CI (`go.yaml:1040`).

## 11. How It Compares to Alternatives

- **Temporal (temporal.io):** workflow-as-code with history replay and multi-language SDKs; self-hosted cluster is heavier (Cassandra/Postgres + Elasticsearch + workers). Inngest positions as HTTPS-invoked step functions with SDK-embedded handlers and a local Dev Server, avoiding worker fleet and queue operation for typical web workloads.
- **Trigger.dev (trigger.dev):** TypeScript-first background jobs with queueing, scheduling, and dashboard on top of user infrastructure. Inngest covers the same trigger/flow-control/steps surface but is polyglot (TS/Python/Go/Kotlin) with a Go self-hostable server, protobuf-defined v2 API, and Connect gateway for persistent workers.
- **Hatchet (hatchet.run):** open-source durable task queue with workers, concurrency/rate-limit, and Postgres-backed engine. Inngest shares queue + constraint + state layering (Redis Lua, CQRS over Postgres/SQLite) but centers on event-driven functions synced over HTTPS rather than long-lived worker processes, plus dev-server parity and CEL-based event filtering/batching.
- **BullMQ / Celery + beat + custom state:** library-level queues with retries/delays but no built-in step memoization, `waitForEvent` pauses, or run history. Inngest replaces that assembly with persisted step outputs, sleep/wait/invoke opcodes, batch/debounce/singleton primitives, and dashboard/GraphQL observability in one binary.

Positioning: Inngest trades general workflow-orchestrator expressiveness for a narrower contract — events in over HTTP, deterministic step functions out — with self-hosting in a single Go binary plus Postgres/Redis/SQLite, at the cost of payload/time ceilings and manual retention.

## Appendix: Selected Code Snippets

1. Binary bootstrap forces UTC (`cmd/main.go:7258`, lines 1-8):

```go
func main() {
	if err := os.Setenv("TZ", "UTC"); err != nil {
		panic(err)
	}
	time.Local = time.UTC
	execute()
}
```

2. Event ingest routes (`pkg/api/api.go:44-90`, excerpt):

```go
type Options struct {
	Config config.Config
	EventHandler EventHandler
	Logger logger.Logger
	LocalEventKeys []string
	RequireKeys bool
}
func NewAPI(o Options) (chi.Router, error)
api.Get("/health", api.HealthCheck)
api.Post("/e/{key}", api.ReceiveEvent)
api.Post("/invoke/{slug}", api.Invoke)
```

3. Connect registration payload (`proto/connect/v1/connect.proto:45`, lines 45-53):

```proto
message WorkerConnectRequestData { string connection_id = 1; string instance_id = 2;
  AuthData auth_data = 3; bytes capabilities = 4; repeated AppConfiguration apps = 5;
  bool worker_manual_readiness_ack = 6; SystemAttributes system_attributes = 7;
  optional string environment = 8; string framework = 9; optional string platform = 10;
  string sdk_version = 11; string sdk_language = 12; google.protobuf.Timestamp started_at = 13;
  optional int64 max_worker_concurrency = 14; }
```

4. Fixed v2 servers in OpenAPI fixup (`tools/convert-openapi/main.go:287`, lines 42-48):

```go
servers := []*openapi3.Server{
    {URL: "https://api.inngest.com/v2", Description: "Production server"},
    {URL: "http://localhost:8288/api/v2", Description: "Development server"},
}
```
