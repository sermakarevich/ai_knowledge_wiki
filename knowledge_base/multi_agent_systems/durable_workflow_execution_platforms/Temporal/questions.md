---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: temporalio/temporal

### Q1. What is Temporal's durable execution model, and how do you run the server locally?
> [!tip]- Answer
> Temporal is a durable execution platform whose server executes Workflow units of application logic resiliently, automatically handling intermittent failures and retrying failed operations, and it originated as a fork of Uber's Cadence.
> This repo holds only the server source, while Workflows, Activities, and Workers are written with a language SDK. Local development runs `brew install temporal` then `temporal server start-dev`, with operation via the Temporal CLI and the Web UI at `http://localhost:8233`. See [[wiki/01-overview|Overview]].

### Q2. What do the `.claude` review skill and the `.cursor` review rule have in common, and how do they differ?
> [!tip]- Answer
> Both are single-file review configurations whose bodies delegate all guidance to `@.github/copilot-instructions.md`.
> The `.claude` skill is named `review`, triggers on PR reviews or change suggestions, and is restricted to the read-only tools `Read`, `Grep`, and `Glob`, while the `.cursor` rule carries the description about code-review guidelines, targets Go files via `**/*.go`, and is opt-in with `alwaysApply: false`. See [[wiki/02-claude|.claude]] and [[wiki/03-cursor|.cursor]].

### Q3. How does `.github/` enforce lint, coverage, ownership, testing, and releases?
> [!tip]- Answer
> Linting is pinned by `.golangci.yml` (version 2) with `gci`/`goimports` formatters, 11 enabled linters, and `forbidigo` bans on patterns like `time.Sleep`, `panic`, and `context.Background()`, while `.codecov.yml` ignores generated paths and disables PR comments and status checks.
> `CODEOWNERS` routes reviews to server-wide and path-scoped teams, issue/PR templates structure intake, composite actions factor out build/test plumbing, `run-tests.yml` runs an abridged-vs-full matrix with sharded functional jobs, and build/promote/release workflows ship per-arch binaries and Docker images via GoReleaser and `crane copy`. See [[wiki/04-github|.github]].

### Q4. What does the `api/` layer contain, and how are its RPC surfaces and test doubles organized?
> [!tip]- Answer
> `api/` holds 116 generated files where each message gets a `*.pb.go` struct plus a helpers file adding `Marshal()`, `Unmarshal()`, `Size()`, and `Equal()` wrappers, alongside persistence schemas such as `WorkflowMutableState` and `ChasmNode`.
> `AdminService` exposes roughly 46 ops RPCs, `HistoryService` roughly 76 workflow-task RPCs, and `MatchingService` roughly 43 poll/add dispatch RPCs, each with a full-method-name constant, and every service gets a parallel `mockgen` mock package with `NewMock*` constructors and per-RPC recorders. See [[wiki/05-api|Api]].

### Q5. How does CHASM model durable executions and the work they emit?
> [!tip]- Answer
> CHASM models each execution as a tree of registered components with `Running`/`Paused`/`Completed`/`Failed` lifecycles, where closing the root closes the execution, and all state changes flow through the `Engine` interface with business-ID reuse/conflict policies and request-ID idempotency.
> Components are addressed by `ExecutionKey` plus `ComponentRef` consistency tokens, read via `Context` and mutate plus schedule work via `MutableContext.AddTask`, splitting work into lock-held `PureTaskHandler`s and I/O-capable `SideEffectTaskHandler`s gated by `Validate`, with libraries registered by FQN and type-ID fingerprints. See [[wiki/06-chasm|Chasm]].

### Q6. How does the `client/` layer construct, wrap, and route server-to-server calls?
> [!tip]- Answer
> `Factory`/`FactoryProvider` builds per-service clients and wraps each raw gRPC client first in a timeout client and then in a metric client, while `Bean` caches history, matching, and local/remote admin and frontend clients with lazy remote dialing.
> Every service package follows the generated timeout/metric/retryable triple wrapper, history routing is shard-aware with `ShardOwnershipLost` redirectors over a connection pool, and matching routing is partition-aware with consistent-hash placement, a `LoadBalancer`, and a rotating partition-count cache. See [[wiki/07-client|Client]].

### Q7. What lives in `cmd/`, from the server entrypoint to the code generators?
> [!tip]- Answer
> The `temporal` server binary builds its CLI with `buildCLI()`, and `start` loads config three ways, builds the Zap logger, resolves authorizer/claim/audience mappers, and boots via `temporal.NewServer()`.
> Most `cmd/tools/*/main.go` shims only delegate to `RunTool` entrypoints, `check-dependencies` enforces API/SDK version policy, shared codegen helpers centralize file emission, and generators for dynamic config, routing keys, RPC interceptors, search attributes, and full proto regeneration emit checked-in code. See [[wiki/08-cmd|cmd]].

### Q8. What shared capabilities does `common/` give every server service?
> [!tip]- Answer
> `common/` supplies field-masked activity-option merges, moving-window averages, per-RPC `MethodMetadata` with scope/access/polling classification, history and visibility archivers with file/GCS/S3 backends, and an authorizer over claims and call targets with worker/reader/writer/admin roles.
> It also provides generic caches, collections, testable clocks, archival config validation, and shared constants such as `FirstEventID`, `BufferedEventID`, and long-poll timeouts. See [[wiki/09-common|Common]].

### Q9. How is the Temporal server configured through static, Docker, dynamic, and auth config?
> [!tip]- Answer
> Static `development-*.yaml` files declare logging, persistence datastores, the four service roles with gRPC/membership ports, cluster metadata, archival, and namespace defaults, distinguishing single-cluster from multi-cluster XDC setups.
> `docker.yaml` is env-templated over `DB` and TLS variables, file-based dynamic config is polled every 10s with only namespace/task-queue/task-type constraints, and local JWT auth is opt-in via key-source URIs plus RSA/JWKS setup and token-generation scripts. See [[wiki/10-config|Config]].

### Q10. What local-development and CI helpers does `develop/` provide?
> [!tip]- Answer
> `buf-breaking.sh` runs two proto breaking-change image comparisons and exits cleanly on dirty trees so a later step reports the failure, while the `docker-compose` stack runs all server dependencies through `make start-dependencies`/`stop-dependencies` with Darwin/Linux overrides and CDC standby-UI overlays.
> CI-only compose files define datastores with readiness probes, `memory_monitor.sh` samples memory, captures heap profiles, kills over-threshold process groups, and writes JUnit, and `monitor_test.sh` runs arbitrary commands under that monitor. See [[wiki/11-develop|Develop]].

### Q11. How are Temporal's Docker images built, configured, and started?
> [!tip]- Answer
> `config_template.yaml` is a Go-template server config selecting Cassandra, MySQL 8, or Postgres 12/pgx persistence plus optional Elasticsearch visibility from `DB`/`ENABLE_ES` at container start.
> `docker-bake.hcl` defines multi-arch `server` and `admin-tools` targets on a pinned Alpine base, the entrypoint resolves bind/broadcast addresses then execs `temporal-server start`, the server image ships only the binary as user `temporal`, and admin-tools idles for exec-in admin work. See [[wiki/12-docker|Docker]].

### Q12. How is the `docs/` tree organized for server developers and operators?
> [!tip]- Answer
> `docs/` is scoped to server developers with architecture diagrams, development instructions, and operational guides, and its `Makefile` regenerates figures from `d2` sources while admin pages cover `tdbg` batch operations and DLQ workflows.
> Architecture pages explain the frontend/history/matching/worker split with event-sourced execution and deep dives, and development pages cover host dependencies, TLS, tracing, test conventions, and adding new RPCs. See [[wiki/13-docs|Docs]].

### Q13. What problem does `nexusworkflowref` solve, and how does it convert completion tokens?
> [!tip]- Answer
> It converts a Nexus operation completion token between HSM and CHASM forms so a completion minted under one framework can be retried after a rebuild recreates the operation under the other.
> Only workflow-backed operations convert, keyed by scheduled event ID, via `HSMRefToCHASMRef` and `CHASMRefToHSMRef` over a shared namespace/workflow/run/scheduled-event/request identity, with the CHASM path `["Operations", "<scheduledEventID>"]` and request-ID-based identity on both sides. See [[wiki/14-nexusworkflowref|nexusworkflowref]].

### Q14. What contracts does the `proto/` tree define for internal server APIs?
> [!tip]- Answer
> `proto/` holds 59 sources under `proto/internal` as a buf v1 workspace with a googleapis dependency and wire-compatibility breaking checks, covering admin debug/ops payloads, shard-routed history RPCs with routing options, and matching poll/add dispatch including the raw-history wire-compatible pair.
> Persistence protos define stored `WorkflowMutableState`, task, HSM, and CHASM schemas, replication protos define cross-cluster tasks and tokens, and shared enums plus an API-category option classify every RPC for health handling. See [[wiki/15-proto|Proto]].

### Q15. How does `schema/` version and expose database definitions for every backend?
> [!tip]- Answer
> Each backend directory carries `temporal` and `visibility` snapshots plus a `versioned/vX.Y/` migration chain described by `manifest.json` files with current, minimum-compatible, description, and file lists.
> Cassandra snapshots define executions, history, tasks, namespaces, queues, membership, and Nexus tables, SQL backends normalize the same domain into per-shard tables with binary IDs and data blobs, visibility is a separate store with SQL tables and additive Elasticsearch templates, and `embed.go` plus SQLite setup expose everything to tooling. See [[wiki/16-schema|Schema]].

### Q16. What are the four runtime roles in `service/`, and how are they wired?
> [!tip]- Answer
> The frontend is the public gateway exposing workflow, operator, and admin gRPC APIs with start/stop handlers, proxied admin operations, table-driven admission quotas, membership-based health fan-out, and cluster-removal validation.
> Matching dispatches workflow, activity, and Nexus tasks through an engine interface with membership-ring drain, history owns workflow state through per-operation packages and durable transfer/timer/visibility queues, and the worker service runs background replicator, archiver, scanner, scheduler, batcher, and DLQ workflows. See [[wiki/17-service|Service]].

### Q17. How does the `temporal` package bootstrap and stop the whole server?
> [!tip]- Answer
> `NewServer()` builds the process through `NewServerFx(TopLevelModule)`, and the `Server` interface itself is only `Start()`/`Stop()`, with the Fx module supplying service providers, dynamic config, profiling, tracing, CHASM, and serialization.
> Startup initializes system namespaces then starts services in matching/history/frontend/worker order with a 15s start timeout, shutdown reverses that order, and a cluster-metadata loader merges persisted DB records while keeping the current cluster's configured RPC address. See [[wiki/18-temporal|Temporal]].

### Q18. How do `temporaltest` and `tests/` each support end-to-end verification?
> [!tip]- Answer
> `temporaltest` offers a `TestServer` on a loopback port created by `NewServer()`, pre-registering a random namespace over an ephemeral SQLite `LiteServer` with single-shard, four-service, no-archival config, auto-cleanup via `WithT`, and workers forced to fail workflows on panic.
> `tests/` is the large functional bed of around 200 suites driving the live API through the `testcore.TestEnv` harness with lazily dialed per-service clients, explicit page-size and fault-injection tuning, and dedicated XDC/NDC packages for multi-cluster replication with global namespaces. See [[wiki/19-temporaltest|Temporaltest]] and [[wiki/20-tests|Tests]].

### Q19. What operator and CI tooling does `tools/` package on its shared schema framework?
> [!tip]- Answer
> All schema CLIs share one framework where `Setup`/`Update` build configs and run versioned tasks, with the Cassandra client and the storage-agnostic SQL connection both implementing the `schema.DB` interface and the Elasticsearch tool handling only visibility templates and indexes.
> `tdbg` debugs live clusters across workflows, batches, DLQs, task queues, CHASM, and schedules, while `testrunner`, `ci-notify`, and `flakereport` form a retry, JUnit, Slack-alert, and flake-bisect pipeline rounded out by dispatch simulation and sharding utilities. See [[wiki/21-tools|Tools]].

### Q20. Should a new contributor trust the repository root files for reproducible builds and onboarding?
> [!tip]- Answer
> Yes: adopt the root workflow because GoReleaser v2 builds all five binaries statically across OS/arch targets with bundled config and checksums, `go.sum` pins the transitive dependency set, and `AGENTS.md` prescribes the layout, lint, proto, and test commands.
> Caveats are that ignore files and LFS/submodule plumbing only stay correct if contributors respect them, and the captured `go.sum` excerpt was truncated, so verify the full pin set before auditing supply chain. See [[wiki/22-top-level-files|Top-Level Files]].
