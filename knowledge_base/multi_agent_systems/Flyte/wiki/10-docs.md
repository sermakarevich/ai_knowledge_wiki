[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docs
**In one sentence:** The `docs/` component documents how to build, generate, deploy, and extend the Kubernetes-native Flyte 2 backend (gRPC Queue/Run/State services on PostgreSQL) plus its proto-codegen, Docker CI, and Settings-service design.
## Key points
- `docs/` defines the Flyte 2 backend as Kubernetes-native, orchestrating workflows as pods with gRPC services (`QueueService`, `RunService`, `StateService`) backed by PostgreSQL using async processing and `LISTEN/NOTIFY` streaming (`docs/BACKEND_README.md:3`, `docs/IMPLEMENTATION_SPEC.md:5`).
- Proto changes drive all clients: edit `.proto` files in `flyteidl2/`, then run `make gen` to regenerate Go, TypeScript, Python, and Rust plus Go mocks and `go mod tidy` (`docs/BACKEND_README.md:47-56`).
- Docker is the canonical dev environment (`ghcr.io/flyteorg/flyte/ci:v2`) with `make docker-pull`, `make docker-shell`, `make gen`, and `make build-crate` guaranteeing parity with CI (`docs/DOCKER_QUICK_START.md:13-61`).
- `IMPLEMENTATION_SPEC.md` specifies `QueueService` (`EnqueueAction`, `AbortQueuedRun`, `AbortQueuedAction`) on a `queued_actions` table with `status` (`queued`, `processing`, `completed`, `aborted`, `failed`) and `UNIQUE(org, project, domain, run_name, action_name)` (`docs/IMPLEMENTATION_SPEC.md:83-156`).
- `IMPLEMENTATION_SPEC.md` specifies `RunService` with 13 RPCs (`CreateRun` through `AbortAction`, including streaming `Watch*` RPCs via PostgreSQL `LISTEN/NOTIFY`) over `runs`, `actions`, and `action_attempts` tables with `phase`, `action_type`, and `error_kind` enums (`docs/IMPLEMENTATION_SPEC.md:184-235`).
- The CI image workflow tags `v2` for regular PRs, `pr-{N}` for Dockerfile PRs, `v2`/`latest`/`{branch}-sha-{commit}` on pushes, with `build-ci-image.yml`, `check-generate.yml`, and `regenerate-on-comment.yml` auto-detecting `gen.Dockerfile` changes (`docs/docker-image-workflow.md:99-130`).
- The Settings RFC proposes a hierarchical `SettingsService` (`instance → domain → project`, tri-state `INHERIT`/`VALUE`/`UNSET`, scope-annotated reads) with four RPCs (`GetSettings`, `GetSettingsForEdit`, `CreateSettings`, `UpdateSettings`) backed by one Postgres row per scope level and optimistic locking (`docs/rfcs/20260804_settings_service.md:1-228`).
- Truncated in this chunk: `docs/IMPLEMENTATION_SPEC.md` cuts off mid-`action_attempts` schema at `UNIQUE(action_id, attemp`, and `docs/rfcs/20260804_settings_service.md` cuts off mid-Phase-1 task `1.5` (proto `pod_template_name`); contents beyond those points are not covered here.
---
## Backend readme (`BACKEND_README.md`)
Repository layout (verbatim, `docs/BACKEND_README.md:12-31`):
```
flyte/
├── flyteidl2/           # Protocol buffer definitions
│   ├── common/          # Common types and utilities
│   ├── core/            # Core Flyte types (tasks, workflows, literals)
│   ├── imagebuilder/    # Image builder service definitions
│   ├── logs/            # Logging types
│   ├── secret/          # Secret management types
│   ├── task/            # Task execution types
│   ├── trigger/         # Trigger service definitions
│   ├── workflow/        # Workflow types
│   └── gen_utils/       # Language-specific generation utilities
├── gen/                 # Generated code (not checked into version control)
│   ├── go/              # Generated Go code
│   ├── ts/              # Generated TypeScript code
│   ├── python/          # Generated Python code
│   └── rust/            # Generated Rust code
├── buf.yaml             # Buf configuration
├── buf.gen.*.yaml       # Language-specific generation configs
└── Makefile             # Build automation
```

Prerequisites (`docs/BACKEND_README.md:33-39`):

| Tool | Requirement |
|---|---|
| Buf CLI | Protocol buffer tooling |
| Go | 1.26.5 or later |
| Node.js/npm | For TypeScript generation |
| Python | 3.9+ with `uv` |
| Rust toolchain | For Rust generation |

Generation commands (verbatim, `docs/BACKEND_README.md:47-56`):
```bash
make gen
```
does: `1. Update buf dependencies`, `2. Format and lint proto files`, `3. Generate code for Go, TypeScript, Python, and Rust`, `4. Generate mocks for Go`, `5. Run go mod tidy`. Per-language: `make buf-go`, `make buf-ts`, `make buf-python`, `make buf-rust`.

Workflow: `make buf-format` → `make buf-lint` → `make buf` or `make gen` → verify builds → commit protos and generated code (`docs/BACKEND_README.md:113-119`); `gen/` must never be hand-edited — change `.proto` files in `flyteidl2/` (and `flyteidl2/gen_utils/` if needed) then regenerate (`docs/BACKEND_README.md:139-145`).

## Docker quick start (`DOCKER_QUICK_START.md`)
Pull and run (verbatim, `docs/DOCKER_QUICK_START.md:13-46`):
```bash
make docker-pull
# or
docker pull ghcr.io/flyteorg/flyte/ci:v2
make gen            # Generate Protocol Buffers
make docker-shell   # Interactive Shell
```
Manual equivalent mounts the repo at `/workspace` and runs `make gen` or `bash` in `ghcr.io/flyteorg/flyte/ci:v2` (`docs/DOCKER_QUICK_START.md:35-46`).

Docker-specific Make targets (`docs/DOCKER_QUICK_START.md:57-61`):

| Target | Effect |
|---|---|
| `make docker-pull` | Pull the latest CI image |
| `make docker-shell` | Start interactive shell |
| `make gen` | Run code generation |
| `make build-crate` | Build Rust crate |

Local Dockerfile iteration is `make docker-dev` (build + generate), or `make docker-build` then `make docker-shell` / `make gen`; PR images are tested as `docker pull ghcr.io/flyteorg/flyte/ci:pr-123` (`docs/DOCKER_QUICK_START.md:85-112`).

## Implementation spec — framework and QueueService (`IMPLEMENTATION_SPEC.md`)
Stack: `buf connect` handlers on `net/http` with graceful shutdown and health checks; `pgx/v5` for queries, `gorm` for migrations, `flytestdlib/config`, `flytestdlib/database`, `flytestdlib/logger`, `spf13/cobra` (`docs/IMPLEMENTATION_SPEC.md:63-79`). Layout is `queue/`, `runs/`, `state/` each with `config/`, `repository/` (`interfaces.go`, `postgres.go`, `models.go`), `service/`, `cmd/main.go`, `migrations/*.sql`, plus unified `cmd/flyte-services/main.go` (`docs/IMPLEMENTATION_SPEC.md:15-60`).

`QueueService` (`queue/`, proto `flyteidl2/workflow/queue_service.proto`, interface `workflowconnect.QueueServiceHandler`) implements `EnqueueAction`, `AbortQueuedRun`, `AbortQueuedAction` (`docs/IMPLEMENTATION_SPEC.md:83-103`).

Queue table (excerpt, `docs/IMPLEMENTATION_SPEC.md:107-156`):
```sql
CREATE TABLE IF NOT EXISTS queued_actions (
    id BIGSERIAL PRIMARY KEY,
    org VARCHAR(255) NOT NULL,
    project VARCHAR(255) NOT NULL,
    domain VARCHAR(255) NOT NULL,
    run_name VARCHAR(255) NOT NULL,
    action_name VARCHAR(255) NOT NULL,
    parent_action_name VARCHAR(255),
    action_group VARCHAR(255),
    subject VARCHAR(255),
    action_spec JSONB NOT NULL,
    input_uri TEXT NOT NULL,
    run_output_base TEXT NOT NULL,
    enqueued_at TIMESTAMP NOT NULL DEFAULT NOW(),
    processed_at TIMESTAMP,
    status VARCHAR(50) NOT NULL DEFAULT 'queued', -- queued, processing, completed, aborted, failed
    abort_reason TEXT,
    error_message TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    UNIQUE(org, project, domain, run_name, action_name)
);
```

Queue config (verbatim field names, `docs/IMPLEMENTATION_SPEC.md:160-180`):
```go
type Config struct {
    Server ServerConfig `json:"server"`
    Database database.DbConfig `json:"database"`
    MaxQueueSize int `json:"maxQueueSize" pflag:",Maximum number of queued actions"`
    WorkerCount  int `json:"workerCount" pflag:",Number of worker goroutines for processing queue"`
}
type ServerConfig struct {
    Port int    `json:"port" pflag:",Port to bind the HTTP server"`
    Host string `json:"host" pflag:",Host to bind the HTTP server"`
}
```

## Implementation spec — RunService (`IMPLEMENTATION_SPEC.md`)
`RunService` (`runs/`, proto `flyteidl2/workflow/run_service.proto`, interface `workflowconnect.RunServiceHandler`) implements 13 RPCs: `CreateRun`, `AbortRun`, `GetRunDetails`, `WatchRunDetails` (stream, `LISTEN/NOTIFY`), `GetActionDetails`, `WatchActionDetails` (stream), `GetActionData` (URIs only, not data), `ListRuns` (paginated, filter by org/project/trigger), `WatchRuns` (stream), `ListActions` (paginated), `WatchActions` (stream), `WatchClusterEvents` (stream), `AbortAction` (`docs/IMPLEMENTATION_SPEC.md:184-241`).

Schema enums (verbatim, `docs/IMPLEMENTATION_SPEC.md:247-270`):
```sql
CREATE TYPE phase AS ENUM (
    'PHASE_UNSPECIFIED', 'PHASE_QUEUED', 'PHASE_WAITING_FOR_RESOURCES',
    'PHASE_INITIALIZING', 'PHASE_RUNNING', 'PHASE_SUCCEEDED',
    'PHASE_FAILED', 'PHASE_ABORTED', 'PHASE_TIMED_OUT'
);
CREATE TYPE action_type AS ENUM (
    'ACTION_TYPE_UNSPECIFIED', 'ACTION_TYPE_TASK',
    'ACTION_TYPE_TRACE', 'ACTION_TYPE_CONDITION'
);
CREATE TYPE error_kind AS ENUM ('KIND_UNSPECIFIED', 'KIND_USER', 'KIND_SYSTEM');
```
Tables are `runs` (`UNIQUE(org, project, domain, name)`), `actions` (`run_id BIGINT NOT NULL REFERENCES runs(id) ON DELETE CASCADE`, `UNIQUE(org, project, domain, run_name, name)`, `phase phase NOT NULL DEFAULT 'PHASE_QUEUED'`), and `action_attempts` (`action_id ... REFERENCES actions(id) ON DELETE CASCADE`, `UNIQUE(action_id, attempt_number)`) — **truncated in chunk**: the excerpt ends mid-line at `UNIQUE(action_id, attemp`; StateService, executor wiring, migrations, and all content after that point were cut and are not covered here (`docs/IMPLEMENTATION_SPEC.md:272-421+`).

## Docker image workflow (`docker-image-workflow.md`)
Image tag strategy (verbatim, `docs/docker-image-workflow.md:99-104`):

| Context | Image Tag | When Created |
|---|---|---|
| Regular PR | `v2` or `latest` | Uses existing branch image |
| PR with Dockerfile | `pr-123` | Built when PR is created/updated |
| v2 branch push | `v2` | Built on every push to v2 |
| main branch push | `latest` | Built on every push to master |
| Any branch push | `{branch}-sha-{commit}` | Built on push (with commit SHA) |

Primary workflows (`docs/docker-image-workflow.md:108-124`): `.github/workflows/build-ci-image.yml` (builds/publishes to GHCR, comments PR with tag), `.github/workflows/check-generate.yml` (validates generated files; uses PR image if Dockerfile modified else `v2`), `.github/workflows/regenerate-on-comment.yml` (regenerates on `/regen` comment). Detection logic (verbatim, `docs/docker-image-workflow.md:197-202`):
```bash
git diff --name-only origin/$BASE_BRANCH...HEAD | \
  grep -E '^(Dockerfile\.ci|\.github/workflows/build-ci-image\.yml)$'
```
modified → `ghcr.io/flyteorg/flyte/ci:pr-{NUMBER}` (poll every 20s up to 20 min for the matching `build-ci-image.yml` run by commit SHA); unmodified → `ghcr.io/flyteorg/flyte/ci:v2` immediately (`docs/docker-image-workflow.md:204-228`).

Build performance (`docs/docker-image-workflow.md:277-289`):

| Optimization | Time Saved |
|---|---|
| Multi-stage parallel builds | ~5-8 min |
| Official image copying vs downloads | ~2-3 min |
| Registry cache (vs no cache) | ~10-12 min |
| Cache mounts for packages | ~1-2 min |
| **Total potential savings** | **15-20 min** |

Cold build ~15 min, warm (full cache) ~2-3 min, incremental ~5-8 min; cache hierarchy is buildcache tag → current PR tag → `v2` tag → GHA cache → scratch, with BuildKit mounts for `/var/cache/apt`, `/root/go/pkg/mod`, `/root/.cargo/registry` (`docs/docker-image-workflow.md:259-305`).

## RFC: Settings Service (`rfcs/20260804_settings_service.md`)
Status: the settings IDL (`flyteidl2/settings/settings_service.proto`, `settings_definition.proto`, added in #7127 with Go/TS/Python/Rust clients) ships but no server implements it; the RFC proposes the server (`docs/rfcs/20260804_settings_service.md:1-13`).

Resolution semantics: scope chain `instance → domain → project`; most specific level wins for scalars, maps merge additively (child wins on key conflict); every leaf carries `SettingState` `INHERIT` (default, defer to parent) / `VALUE` (set here) / `UNSET` (explicitly blank, blocks inheritance) (`docs/rfcs/20260804_settings_service.md:57-61`, `108-113`).

Settings schema already in IDL (verbatim, `docs/rfcs/20260804_settings_service.md:117-130`):

| Setting | Type | Controls |
|---|---|---|
| `run.default_queue` | string | Default queue for runs |
| `run.max_action_concurrency` | int64 | Max concurrently-executing actions per run (0 = unlimited) |
| `run.run_base_dir` | string | Base dir for code bundles / offloaded run metadata |
| `security.service_account` | string | Kubernetes service account for task pods |
| `storage.raw_data_path` | string | Base path for raw data, e.g. `s3://bucket/prefix` |
| `task_resource.min.{cpu,gpu,memory,storage}` | quantity | Minimum resource requests injected into tasks |
| `task_resource.max.{cpu,gpu,memory,storage}` | quantity | Maximum limits; existing values are capped |
| `task_resource.mirror_limits_request` | bool | Copy requests into missing limits |
| `labels`, `annotations` | string map | Applied to task pods, additive across scopes |
| `environment_variables` | string map | Injected into task pods, additive across scopes |
| `pod_template_name` | string | *(proposed addition)* Name of a `PodTemplate` resource used as the base for task pods |

Service surface — four RPCs (verbatim, `docs/rfcs/20260804_settings_service.md:158-165`):
```protobuf
service SettingsService {
  rpc GetSettings(GetSettingsRequest) returns (GetSettingsResponse);            // merged, effective values
  rpc GetSettingsForEdit(GetSettingsForEditRequest) returns (GetSettingsForEditResponse); // unmerged, one record per scope level
  rpc CreateSettings(CreateSettingsRequest) returns (CreateSettingsResponse);
  rpc UpdateSettings(UpdateSettingsRequest) returns (UpdateSettingsResponse);   // optimistic locking via version
}
```
`SettingsKey{org, domain, project}` selects scope: `{}` = instance, `{domain}` = domain, `{domain, project}` = project; empty `org` normalizes to `DefaultOrganization = "flyte"` (`docs/rfcs/20260804_settings_service.md:167-176`).

Storage (verbatim DDL, `docs/rfcs/20260804_settings_service.md:183-192`):
```sql
CREATE TABLE IF NOT EXISTS settings (
    id         BIGSERIAL   PRIMARY KEY,
    key        TEXT        NOT NULL UNIQUE,   -- "v1:{org}:{domain}:{project}"
    data       JSONB       NOT NULL DEFAULT '{}',
    version    BIGINT      NOT NULL DEFAULT 1,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```
`data` is protojson of `Settings`, sparse (`INHERIT` leaves pruned on write, rehydrated on read); `version` gives optimistic locking (`UPDATE ... SET version = version + 1 WHERE key = $1 AND version = $2`); resolution costs one query (`WHERE key = ANY($1)` over ≤3 ancestor keys) (`docs/rfcs/20260804_settings_service.md:194-202`). Handler implements `settingsconnect.SettingsServiceHandler` on the shared `http.ServeMux` in `runs/` (shares DB, migrations, `SetupContext`, embedded-Postgres harness; OTel interceptor; mirrors `runs/service/project_service.go`), registered in `runs/setup.go`; validation checks key shape, `resource.ParseQuantity` quantities, and `max_action_concurrency` ∈ {0} ∪ [2, MaxUint32] (`docs/rfcs/20260804_settings_service.md:215-228`). **Truncated in chunk**: the Phase-1 plan table cuts off at task `1.5` (`Proto: add pod_template_name StringSetting t...`); remaining phases and tasks were cut and are not covered here.

**Covers:** `docs/BACKEND_README.md`, `docs/DOCKER_QUICK_START.md`, `docs/IMPLEMENTATION_SPEC.md` (truncated mid-`action_attempts` schema), `docs/docker-image-workflow.md`, `docs/rfcs/20260804_settings_service.md` (truncated mid-Phase-1 plan)
