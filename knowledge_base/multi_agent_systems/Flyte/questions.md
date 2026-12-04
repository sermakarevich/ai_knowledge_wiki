---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: flyteorg/flyte

### Q1. What is Flyte 2 in one sentence, and how do you install it, define a task, serve a model, and develop locally?

> [!tip]- Answer
> Flyte 2 is a durable open-source AI runtime for reliably orchestrating ML pipelines, models, and agents at scale in pure Python, graduated in the LF AI & Data Foundation. You install it with `uv pip install flyte`, define tasks with `flyte.TaskEnvironment` plus `@env.task` functions driven by `flyte.init()` and `flyte.run(main, ...)`, and serve models with `FastAPIAppEnvironment` plus `flyte.serve(env)`. Local development uses `uv pip install flyte[tui]` for a rich TUI, with Flyte 2 on `main` and Flyte 1 maintained on `master`. See [[wiki/01-overview|Overview]].

### Q2. What PR conventions, environment setup, dependency, labeling, and DCO rules does `.github/` enforce?

> [!tip]- Answer
> The PR template requires Tracking issue, Why/What/How-tested sections, six release-note labels (`added`, `changed`, `deprecated`, `removed`, `fixed`, `security`), and docs/tests/sign-off checkboxes. The `setup-python-env` composite action defaults to Python `3.12` and uv `0.8.4`, Dependabot polls cargo/gomod/npm/uv daily with cooldowns, `labeler.yml` maps `main` to `flyte2` and `master` to `flyte`, and DCO allows per-commit remediation for individual and third-party contributors. See [[wiki/02-github|.github]].

### Q3. How does the `actions` service expose its API, persist actions, and implement Signal, Abort, and Watch fan-out?

> [!tip]- Answer
> The `actions-service` binary exposes Enqueue/Update/Watch/Abort/Signal over ConnectRPC with defaults `0.0.0.0:8091`, namespace `flyte`, and a bloom filter for dedup, persisting each action as a `TaskAction` CR in Kubernetes. `Signal` writes a typed literal into a paused condition CR's status while `AbortAction` deletes the CR so OwnerReferences cascade, and `WatchForUpdates` sends a child snapshot plus sentinel before streaming live updates. Watch fan-out shards events by TaskAction name across workers with coalescing and `(run, parent action)`-scoped subscriptions. See [[wiki/03-actions|actions]].

### Q4. How does the `app` component run long-lived apps on Knative, and how do Deploy, Stop, logs, and config work?

> [!tip]- Answer
> Control-plane `AppService` proxies all RPCs to data-plane `InternalAppService`, which owns KService state directly, caching only `Get` in a TTL LRU keyed `project/domain/name`. `Deploy` is idempotent via the `flyte.org/spec-sha` annotation while `Stop` makes the KService cluster-local and scales to zero without deleting the CRD. Logs stream via `TailLogs` capped at 100 concurrent streams over the non-`queue-proxy` container, with split control/data-plane configs and `/internal` path-prefix mounting. See [[wiki/04-app|app]].

### Q5. What is `boilerplate/`, how is it synced, and what do its docker, end2end, test, precommit, and workflow modules provide?

> [!tip]- Answer
> `boilerplate/` is a vendored copy of `flyteorg/boilerplate` scaffolding synced by `boilerplate/update.sh`, which clones that repo and copies per-directory modules, and must only be edited upstream. It provides `docker_build` Make targets and SHA/semver tagging, `end2end` flytesnacks functional tests, `golang_test_targets` lint/test/cover targets, and precommit hooks that auto-append and enforce `Signed-off-by` trailers. It also ships `master.yml`, `pull_request.yml`, `stale.yml`, and boilerplate-automation CI workflows. See [[wiki/05-boilerplate|boilerplate]].

### Q6. What does `cache-service` store, and how do Put, Delete, and heartbeat reservations coordinate cached reuse?

> [!tip]- Answer
> The standalone `cache-service` binary stores cache-key to output-URI lookup records plus metadata in Postgres, with a `Manager` owning policy and thin transport/repository layers. `Put` persists only output URIs (payload stays in object storage) and rejects existing keys unless overwrite or max-age expiry applies, while `Delete` removes only the metadata row. `GetOrExtendReservation` prefixes keys `reservation:<key>` with heartbeat-based expiry and owner checks, and `ReleaseReservation` is idempotent by key-and-owner. See [[wiki/06-cache-service|Cache Service]].

### Q7. Which Helm charts ship Flyte 2, and how are deployments, generated config, co-pilot credentials, and ingress structured?

> [!tip]- Answer
> `charts/` ships `flyte-binary`, `flyte-core`, `flyte-devbox`, and `flyteconnector`, with binary and core depending on the connector subchart and devbox adding registry, Knative, and rustfs deps. `flyte-binary` runs one `Recreate` Deployment on ports 8090/9443/9444 with a `wait-for-db` init container, rendering ConfigMaps (`000-core` through `003-storage`) and Secrets unless external refs are set. Co-pilot storage credentials flow through a shared helper with validation, and ingress splits into `http`, `api-jwt`, and `wellknown` routes. See [[wiki/07-charts|Charts]].

### Q8. How does dataproxy bridge clients to object storage for uploads, offloaded inputs, logs, and literal translation?

> [!tip]- Answer
> Dataproxy runs as `dataproxy-service` on `0.0.0.0:8088` and issues signed PUT/GET URLs, validating `filename_root`/`content_md5`, `expires_in`, and `content_length` before building `storage_prefix/project/domain/...` paths. `UploadInputs` hashes filtered run inputs into `offloaded-inputs/<hash>/inputs.pb`, while `K8sLogStreamer.TailLogs` follows only `Running` pods with 1000 tail lines. Its `TranslatorService` converts Flyte literals to/from launch-form JSON and authorizes offloaded reads via action-data and trigger-revision lookups. See [[wiki/08-dataproxy|dataproxy]].

### Q9. How is the self-contained devbox k3s image built, preloaded, bootstrapped, and run with embedded Postgres?

> [!tip]- Answer
> The devbox image builds FROM `rancher/k3s:v1.34.6-k3s1` with pre-copied images, manifests, bootstrap binaries, and a PostgreSQL bundle, plus a GPU variant layering the NVIDIA toolkit and device plugin. The Makefile builds per-arch `flyte-binary.tar`, renders `complete.yaml`/`dev.yaml` via pinned kustomize, and runs the privileged container with published dev ports. At startup the entrypoint execs k3s while the bootstrap binary selects the manifest and substitutes host IPs, and embedded-postgres runs PG16 with `flyte` and `runs` databases. See [[wiki/09-docker|Docker]].

### Q10. What backend, codegen, Docker, CI-image, and Settings-service design does `docs/` specify?

> [!tip]- Answer
> `docs/` defines the Flyte 2 backend as Kubernetes-native with gRPC `QueueService`, `RunService`, and `StateService` on Postgres using async processing and `LISTEN/NOTIFY` streaming. Proto edits in `flyteidl2/` regenerate all languages via `make gen`, developed inside the pinned `ci:v2` Docker image for CI parity. The implementation spec details queued-action and run/action/attempt tables with streaming watch RPCs, and the Settings RFC proposes hierarchical instance/domain/project settings with tri-state inheritance and optimistic locking. See [[wiki/10-docs|docs]].

### Q11. How do the thin `events-service` proxy and the `secret-service` microservice handle their requests?

> [!tip]- Answer
> `events-service` (default `0.0.0.0:8092`) is a thin proxy whose `Record` validates requests, short-circuits empty event lists, and forwards the rest to the internal run service with precondition/argument/internal error mapping. `secret-service` (default port 8093) stores Flyte secrets as Kubernetes Secrets in one namespace with domain/project scope encoding, and every write path best-effort POSTs webhook cache invalidation so stale values expire at TTL. Both mount Connect handlers with OpenTelemetry interceptors behind flytestdlib `App` bootstrap. See [[wiki/11-events|Events]]. See [[wiki/22-secret|Secret]].

### Q12. How does the executor operator reconcile `TaskAction` CRs, batch events, use cache, handle conditions, and garbage-collect?

> [!tip]- Answer
> The executor is a `controller-runtime` operator watching `TaskAction` CRs with `Progressing`/`Succeeded`/`Failed` conditions, resolving one plugin per `spec.taskType` for `Handle`/`Abort`/`Finalize` with gob-encoded state. Action events are coalesced by an `eventBatcher` bounded by size 400, 25ms delay, 32 flush workers, and queue depth 8192. Cache-aware execution checks the catalog before launch and releases reservations after success, HITL conditions pause without pods until signal/timeout, and a garbage collector deletes terminated actions past TTL. See [[wiki/12-executor|Executor]].

### Q13. How does Flyte CoPilot download inputs, wait on containers, upload outputs, and report errors?

> [!tip]- Answer
> CoPilot runs as a `downloader` init container pre-fetching data to a shared volume and as a `sidecar` uploading results after the main container exits. The `download` subcommand requires remote/local/output-prefix flags with enum-validated layout defaulting to `DIRECT`, fetching MULTIPART blobs concurrently, while container waiting is pluggable via `signal` or `noop` watchers. `RecursiveUpload` maps `<fromPath>/_ERROR` content to container versus user errors, defaulting error output to `error.pb` for plugin-side classification. See [[wiki/13-flytecopilot|flytecopilot]].

### Q14. What API contracts and Go helpers does `flyteidl2` define across actions, apps, artifacts, cache, core, and runs?

> [!tip]- Answer
> `flyteidl2` is the versioned Protobuf IDL tree defining every Flyte v2 contract, including `ActionsService` streaming/abort/signal RPCs, `AppService` plus log tailing, typed artifact CRUD with lineage, and cache Get/Put/Delete with heartbeat reservations. It also defines shared identifiers, list/sort/filter, core `Primitive`/`Literal`/`Blob` types with `MakeLiteral`/`ExtractFromLiteral` Go helpers, and the full run/action lifecycle (`RunService`, `QueueService`, `StateService`, task/trigger/domain/project/secret/settings/dataproxy services). See [[wiki/14-flyteidl2|flyteidl2]].

### Q15. How do `flyteplugins` execute tasks and what shared primitives does `flytestdlib` provide to services?

> [!tip]- Answer
> `flyteplugins` maps task types to Kubernetes resources and remote APIs through a `core.Plugin` (`Handle`/`Abort`/`Finalize`) discovered via a singleton registry, with `Phase`/`Transition` progress, catalog caching with reservations, pod builders, and assembled log links. `flytestdlib` is the shared Go standard library underneath: viper-backed typed config with pflag generation, `App` bootstrap, `DataStore` blob abstraction, gocache/Redis caching, logrus logging with prof/OTEL observability, plus atomic, sets, futures, hashing, DB, and OAuth service clients. See [[wiki/15-flyteplugins|flyteplugins]]. See [[wiki/16-flytestdlib|flytestdlib]].

### Q16. What does `gen/` contain and how do its Go, Python, Rust, and TypeScript projections mirror the same protos?

> [!tip]- Answer
> `gen/` holds only checked-in generated output (739 files, `DO NOT EDIT`) that every service compiles against instead of hand-written types. Go provides `.pb.go` messages, `_grpc.pb.go` stubs, Connect bindings with procedure constants, testify mocks, `protoc-gen-validate` companions, and empty-path gateway Swagger stubs. Python (`_pb2`/`pyi`/gRPC/Connect), Rust (prost/tonic re-exported via `lib.rs`), and TypeScript (`@flyteorg/flyteidl2`) are parallel projections of the same `flyteidl2` protos. See [[wiki/17-gen|gen]].

### Q17. How does the unified `flyte-manager` binary run all services and how is it observed with monitoring dashboards?

> [!tip]- Answer
> `flyte-manager` runs Runs, Executor, Actions, DataProxy, Events, Cache, App, and Secret services in one process on port 8090 (plus `/healthz`/`/readyz` and executor health on 8081), selecting subsets via `--component all|runs|actions|...` wired through a `componentSetups` map and one unified `config.yaml`. A `testclient` demo creates runs and streams watches against localhost. Observability comes from Grafana dashboards charting OTLP-emitted `rpc_*` latency/throughput/error metrics via a Prometheus datasource, provisioned in devbox at `:30300` and in-cluster via a `grafana_dashboard` ConfigMap with stable `oss` uid. See [[wiki/18-manager|Manager]]. See [[wiki/19-monitoring|Monitoring]].

### Q18. How does the `runs` service persist runs as root actions, abort, stream updates, schedule triggers, and resolve identity and settings?

> [!tip]- Answer
> Runs are root actions (`parent_action_name IS NULL`, alias `Run = Action`, root name `a0`) created via `CreateRun` with generated `r<suffix>` names and computed input/output prefixes. Aborts only mark the row `ABORTED` while K8s OwnerReference cascades delete descendants, and live updates flow over Postgres `LISTEN/NOTIFY` with bounded subscriber queues. Scheduled triggers resync cron jobs firing idempotent deterministic `CreateRun` calls, identity is attribution-only from proxy headers without re-verification, and settings merge org/domain/project rows with optimistic locking. See [[wiki/20-runs|runs]].

### Q19. Which shell helpers live in `scripts/` and which repo-root files govern ignores, codegen, mocks, lint, and ownership?

> [!tip]- Answer
> `scripts/docker-dev.sh` runs commands inside the `ci:v2` image, `start-rustfs.sh` boots a local S3-compatible store with `flyte-data` bucket health checks, and `tag-helm.sh` stamps `$VERSION` into chart versions and image tags. Repo-root files exclude build outputs via `.dockerignore`/`.gitignore`, mark `gen/**` and mocks linguist-generated, pin mockery/testify generation, declare the `buf.build/flyteorg/flyte` module with per-language `buf.gen.*` routes, set `CODEOWNERS` to flyte2/flyteidl2 contributors, and pin Go/Python/Node/Rust/buf/mockery toolchains in `gen.Dockerfile` with shared `go.Makefile` targets. See [[wiki/21-scripts|Scripts]]. See [[wiki/23-top-level-files|top-level-files]].

### Q20. Evaluation: A platform team asks whether to adopt Flyte 2 for orchestrating ML pipelines, model serving, and agents — what should you recommend and what must they verify first?

> [!tip]- Answer
> Recommend a scoped pilot on Kubernetes rather than a blind rollout: Flyte 2 fits pure-Python pipelines, Knative-backed long-lived model apps, and durable agent runs with caching, plugins, and Postgres-backed execution records. First verify their install path (single-binary versus per-service charts, devbox versus production backend on Union.ai while the OSS backend matures), SDK version compatibility, storage/secret/Knative prerequisites, and observability via OTLP/Prometheus dashboards before committing. See [[wiki/01-overview|Overview]].
