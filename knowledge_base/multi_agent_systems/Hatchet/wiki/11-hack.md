> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Hack
**In one sentence:** The `hack/` component is the repo's dev/CI toolbox — one-off Postgres maintenance binaries, CI guardrail and load-observability scripts, local-dev bootstrapping, DB-model visualization, and OpenAPI/proto codegen plus install/lite launchers.
## Key points
- `hack/` contains 78 source files spanning one-off Go maintenance tools, `hack/ci/`, `hack/db/`, `hack/dev/`, `hack/docs/`, `hack/install/`, `hack/lite/`, `hack/oas/`, and `hack/proto/` (`hack/add-strict-additional-metadata-entitlement/main.go:6`, `hack/ci/retry.sh:2195`, `hack/oas/patch-api-resources.go:7412`, `hack/proto/proto.sh:7672`).
- `hack/add-strict-additional-metadata-entitlement/main.go` ensures `tenant_entitlement.strict_additional_metadata_filters` exists via `ALTER TABLE ... ADD COLUMN IF NOT EXISTS` and optionally enables it per tenant with an upsert on `tenant_id` (`hack/add-strict-additional-metadata-entitlement/main.go:6-80`).
- `hack/create-olap-additional-metadata-gin-indexes.go` builds `USING gin (additional_metadata jsonb_path_ops)` indexes concurrently per leaf partition of `v1_runs_olap`/`v1_tasks_olap` plus parent indexes, with a worker pool sized by `-parallel` (`hack/create-olap-additional-metadata-gin-indexes.go:2375-2596`).
- `hack/ci/` guards CI correctness and diagnoses load failures: `assert-auth-enabled.sh` boots api/dashboard/lite images and asserts `/api/v1/meta` reports `authDisabled=false` plus 401/403 on unauthenticated tenant calls, while `load-online-migrate.sh` runs base-engine load → branch migrate up/down/up under load → branch-engine load (`hack/ci/assert-auth-enabled.sh:82-208`, `hack/ci/load-online-migrate.sh:444-668`).
- `hack/ci/cpu-sampler.sh`, `pgstat-sampler.sh`, and `pprof-sampler.sh` sample runner CPU (`/proc/stat`), Postgres `pg_stat_statements`/`pg_stat_database`, and Go pprof CPU/goroutine profiles with `start|stop|summarize` verbs, and `hack/ci/loadreport` renders the failure PR comment as sanitized Markdown plus Mermaid charts (`hack/ci/cpu-sampler.sh:210-399`, `hack/ci/pgstat-sampler.sh:1828-1965`, `hack/ci/pprof-sampler.sh:1967-2067`, `hack/ci/loadreport/main.go:670-1088`).
- `hack/dev/` bootstraps local runs: `start-api.sh`/`start-engine.sh`/`start-frontend.sh`/`start-lite.sh`/`start-dev-tmux.sh`, `generate-local-encryption-keys.sh`/`generate-x509-certs.sh`/`generate-dev-api-token.sh`, `migrate.sh`, `manage-hosts.sh`, Grafana dashboards plus `prometheus.yml`, `nats-server.conf` with `max_payload: 16777216`, and `compression-test/` Docker/matrix harnesses (`hack/dev/start-api.sh:6754-6771`, `hack/dev/generate-x509-certs.sh:5117-5151`, `hack/dev/nats-server.conf:6695-6703`, `hack/dev/compression-test/README.md:3509-3664`).
- `hack/db/generate-oss-db-model.py` discovers OSS schema snapshots from the `schema:` list in `pkg/repository/sqlcv1/sqlc.yaml`, parses `CREATE TABLE`/`ALTER TABLE ... FOREIGN KEY` into tables/columns/relations, and serializes them into `hack/db/hatchet-oss-template.html` to emit a self-contained `generated/hatchet-oss.html` Orbit explorer; `hack/oas/` and `hack/proto/proto.sh` regenerate REST (`oapi-codegen`, `swagger-typescript-api`, `patch-api-resources.go`) and gRPC/Connect stubs, while `hack/install/install.sh` and `hack/lite/start.sh` package and boot the CLI/lite binaries (`hack/db/README.md:2598-2631`, `hack/db/generate-oss-db-model.py:2641-3016`, `hack/oas/generate-server.sh:7386-7411`, `hack/proto/proto.sh:7672-7747`, `hack/install/install.sh:6929-7307`, `hack/lite/start.sh:7308-7338`).
---
## One-off DB maintenance binaries
Two root-level Go programs take a DSN flag with env fallback and run idempotent DDL (`hack/add-strict-additional-metadata-entitlement/main.go:6-80`, `hack/create-olap-additional-metadata-gin-indexes.go:2375-2596`):

| Binary | Flags / env | Effect |
|---|---|---|
| `add-strict-additional-metadata-entitlement` | `-database-url` (fallback `DATABASE_URL`), `-tenant-id` (optional UUID) | `ALTER TABLE tenant_entitlement ADD COLUMN IF NOT EXISTS strict_additional_metadata_filters BOOLEAN NOT NULL DEFAULT FALSE`; when `-tenant-id` set, `INSERT ... ON CONFLICT (tenant_id) DO UPDATE SET strict_additional_metadata_filters=TRUE, updated_at=NOW()` |
| `create-olap-additional-metadata-gin-indexes` | `-database-url` (fallback `CLOUD_TIMESCALE_V1_DATABASE_URL`), `-parallel` (default `1`, must be `>=1`) | `listLeafPartitions` via `pg_partition_tree` for `v1_runs_olap`, `v1_tasks_olap`; `CREATE INDEX CONCURRENTLY IF NOT EXISTS ix_<partition>_additional_metadata_gin ON <partition> USING gin (additional_metadata jsonb_path_ops)` per partition, then non-concurrent parent `CREATE INDEX IF NOT EXISTS` |

Verbatim core statements:

```
ALTER TABLE tenant_entitlement
ADD COLUMN IF NOT EXISTS strict_additional_metadata_filters BOOLEAN NOT NULL DEFAULT FALSE
```
(`hack/add-strict-additional-metadata-entitlement/main.go:52-55`)

```
INSERT INTO tenant_entitlement (tenant_id, strict_additional_metadata_filters)
VALUES ($1::uuid, TRUE)
ON CONFLICT (tenant_id) DO UPDATE
SET
    strict_additional_metadata_filters = TRUE,
    updated_at = NOW()
```
(`hack/add-strict-additional-metadata-entitlement/main.go:65-71`)

```
CREATE INDEX CONCURRENTLY IF NOT EXISTS %s ON %s USING gin (additional_metadata jsonb_path_ops);
```
(`hack/create-olap-additional-metadata-gin-indexes.go:2529-2532`)

```
func ginIndexName(table string) string {
	return fmt.Sprintf("ix_%s_additional_metadata_gin", strings.ReplaceAll(table, ".", "_"))
}
```
(`hack/create-olap-additional-metadata-gin-indexes.go:2589-2591`)

## CI guardrails: auth, e2e, migrate-under-load, retry/wait
`hack/ci/assert-auth-enabled.sh` (124 lines) boots non-dev images against Postgres and fails if built with `authdisabled` (`hack/ci/assert-auth-enabled.sh:82-208`):

```
wait_for_url() {
  for _ in $(seq 1 60); do curl -fsS "$1" >/dev/null 2>&1 && return 0; sleep 2; done
  return 1
}
```
(`hack/ci/assert-auth-enabled.sh:110-113`)

It checks `authDisabled is not True` in `/api/v1/meta` and expects `401`/`403` from `/api/v1/tenants/00000000-0000-0000-0000-000000000000/workers` (`hack/ci/assert-auth-enabled.sh:129-152`).

`hack/ci/load-online-migrate.sh` (222 lines) drives the 4-phase online-migration scenario — base engine on base schema under load, branch migrations up/down/up while base serves, base on migrated schema, then branch engine on migrated schema — failing on lost/duplicated task runs (`hack/ci/load-online-migrate.sh:444-668`):

| Env | Default |
|---|---|
| `BASE_BIN`, `PR_BIN`, `BASE_MIGRATION_VERSION`, `HATCHET_CLIENT_TOKEN` | required (`: "${VAR:?...}"`) |
| `CONFIG_DIR` | `./generated` |
| `LOG_DIR` | `/tmp` |
| `GRPC_PORT` | `${SERVER_GRPC_PORT:-7077}` |
| `LOAD_EVENTS` / `LOAD_DURATION` / `LOAD_WAIT` | `10` / `240s` / `60s` |
| `WARMUP_SLEEP` | `30` (above the 20s registration timeout) |

`hack/ci/e2e-frontend.sh` runs `task start-db`, `write-e2e-env`, `generate-local-encryption-keys`, `migrate`, `seed-cypress`, then `start-api.sh` + `start-engine.sh` + `pnpm run dev -- --host app.localtest.me --port 5173` and `CYPRESS_BASE_URL=... pnpm run e2e:run` (`hack/ci/e2e-frontend.sh:401-442`). `hack/ci/start-api.sh` is `exec go run ./cmd/hatchet-api` after sourcing `.env`; `start-engine.sh` adds `--no-graceful-shutdown` (`hack/ci/start-api.sh:2242-2259`, `hack/ci/start-engine.sh:2261-2278`). `hack/ci/wait-for-http.sh <url> [timeoutSeconds]` polls `curl -fsS` until ready or timeout (`hack/ci/wait-for-http.sh:2280-2312`). `hack/ci/retry.sh <command> [args...]` retries up to 3 times with 10s then 30s backoff (`hack/ci/retry.sh:2195-2240`). `hack/ci/write-e2e-env.sh` writes `.env` with `DATABASE_URL postgresql://hatchet:hatchet@127.0.0.1:5431/hatchet`, `SERVER_URL http://app.localtest.me:5173`, `SERVER_AUTH_COOKIE_DOMAIN=localtest.me`, `SERVER_MSGQUEUE_KIND=rabbitmq`, and generated cookie secrets (`hack/ci/write-e2e-env.sh:2314-2373`). `hack/ci/release-notes.sh` builds per-SDK notes from `CHANGELOG.md` plus `gh pr view` history; `release-notes-cli.sh` prints the `CHANGELOG.md` section for tag `${1#v}` (`hack/ci/release-notes.sh:2089-2193`, `hack/ci/release-notes-cli.sh:2069-2087`).

## Load observability: samplers + loadreport
`hack/ci/cpu-sampler.sh start|stop|summarize <log>` (Linux-only, `CPU_SAMPLE_INTERVAL=2`, `CPU_SAMPLE_PROCESSES=6`) logs `time load1 load5 busy% user% system% iowait% steal% mem_available_mb process=cpu%...` from `/proc/stat` + `/proc/<pid>/stat` deltas grouped by command name (`hack/ci/cpu-sampler.sh:210-399`). `hack/ci/pgstat-sampler.sh start <dir> [image]|stop|summarize` (defaults `postgres:17-alpine`, `PGSTAT_SAMPLE_INTERVAL=30`, `PGSTAT_USER=user`, `PGSTAT_DB=test`) snapshots `pg_stat_statements` totals plus top-25 statements and `pg_stat_database`/`pg_stat_activity` wait states via `docker exec psql` (`hack/ci/pgstat-sampler.sh:1828-1965`). `hack/ci/pprof-sampler.sh start <dir> <addr>|stop|summarize` (`PPROF_SAMPLE_SECONDS=30`) pulls `debug/pprof/profile?seconds=` and `goroutine?debug=1`, merges with `go tool pprof -proto`, and prints top functions excluding `runtime.findRunnable` plus top `hatchet-dev/hatchet` cumulative frames (`hack/ci/pprof-sampler.sh:1967-2067`).

`hack/ci/loadreport` (`go run ./hack/ci/loadreport -cpu ... -pprof ... -pgstat ... -label ... -repository ... -run-id ... [-max-bytes 60000]`) parses the CPU log and prints the PR comment: CPU summary, Mermaid `xychart-beta` pressure + top-process charts, and `<details>` pprof/pg_stat blocks (`hack/ci/loadreport/main.go:670-803`):

| Flag | Meaning |
|---|---|
| `-cpu` | required CPU sample log from `cpu-sampler.sh` |
| `-pprof` / `-pgstat` | optional sampler summaries (missing file treated as empty) |
| `-label` | matrix label, must match `^[A-Za-z0-9 ,()._-]{1,120}$` |
| `-repository` / `-run-id` | `owner/name` matching `^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$` plus numeric run id; otherwise link omitted |
| `-max-bytes` | comment cap, default `60000`; drops `pg_stat`, then `pprof`, then process chart, then truncates fenced blocks without leaving fences open |

Caps: inputs must be regular files `<=8MiB` (`maxInputBytes = 8 << 20`), `maxSamples=20000`, `maxProcs=64`, `maxBuckets=40` (`hack/ci/loadreport/main.go:708-715`, `hack/ci/loadreport/main.go:822-846`). `sanitize.go` documents the attacker-controlled-input policy: outside fences only program-formatted numbers, `timeRE`-matched times, `safeName`-allowlisted process names, code-spanned label, and self-built run link; inside fences strip ANSI/controls/bidi, backticks to `'`, `~~~` to `---`, PEM collapse, secret redaction, URL/mention neutralization, `lineMax=400` / `blockMaxLines=200` caps (`hack/ci/loadreport/sanitize.go:1425-1674`). `main_test.go`/`sanitize_test.go` pin parsing, link validation, adversarial redaction in every sink, size drop order, and golden Mermaid output (`hack/ci/loadreport/main_test.go:1090-1424`, `hack/ci/loadreport/sanitize_test.go:1676-1826`).

## Local dev bootstrapping (`hack/dev/`)
Startup wrappers source `.env` then exec Go/nodemon/caddy: `start-api.sh` (`caddy start` + `nodemon.api.json` + `./cmd/hatchet-api`), `start-engine.sh` (`nodemon.engine.json` + `./cmd/hatchet-engine --no-graceful-shutdown`), `start-frontend.sh` (`cd ./frontend/app && npm run dev`), `start-lite.sh` (`./cmd/hatchet-lite`), `start-dev-tmux.sh` (docker compose + 3-pane tmux: API/engine/frontend), `run-go-with-env.sh`/`run-npx-with-env.sh` (`.env || true` then `exec`), `migrate.sh` (`go run ./cmd/hatchet-migrate`) (`hack/dev/start-api.sh:6754-6771`, `hack/dev/start-engine.sh:6835-6850`, `hack/dev/start-frontend.sh:6851-6860`, `hack/dev/start-lite.sh:6861-6878`, `hack/dev/start-dev-tmux.sh:6772-6834`, `hack/dev/run-go-with-env.sh:6726-6739`, `hack/dev/migrate.sh:6681-6694`).

Key/cert/token helpers: `generate-local-encryption-keys.sh` (`go run ./cmd/hatchet-admin keyset create-local-keys`), `generate-x509-certs.sh` (openssl CA + cluster/internal-admin/worker certs from `hack/dev/certs/*.conf`), `generate-dev-api-token.sh` / `init-dev-token-and-env.sh` (mint `local` token for tenant `707d0855-80ab-4e1f-a156-f1c4546cbf52`), `golangci-lint-changed-packages.sh` (`go list` changed dirs then `golangci-lint run --new-from-rev HEAD --fix`), `manage-hosts.sh add|remove <ip> <host>` (`/etc/hosts`), `atlas-migrate.sh` (`atlas migrate diff` against `sql/schema/v0.sql`) (`hack/dev/generate-local-encryption-keys.sh:5096-5116`, `hack/dev/generate-x509-certs.sh:5117-5151`, `hack/dev/generate-dev-api-token.sh:5081-5095`, `hack/dev/init-dev-token-and-env.sh:6608-6626`, `hack/dev/golangci-lint-changed-packages.sh:5152-5183`, `hack/dev/manage-hosts.sh:6627-6680`, `hack/dev/atlas-migrate.sh:3145-3164`).

Observability configs: three Grafana tenant dashboards (`tenant-performance-metrics.json`, `tenant-task-metrics.json`, `tenant-workflow-metrics.json`) on `hatchet_tenant_*` Prometheus series plus provisioning/datasource YAML, `prometheus.yml` (`scrape_interval: 15s`, `host.docker.internal:9090`, `/metrics`), `prometheus.web-config.yml` (admin basic-auth), and `nats-server.conf` (`max_payload: 16777216` matching `msgqueue.MaxMessageSize`) (`hack/dev/grafana/dashboards/tenant-performance-metrics.json:5184-5688`, `hack/dev/prometheus.yml:6711-6725`, `hack/dev/nats-server.conf:6695-6703`).

`hack/dev/compression-test/` is a payload-compression benchmark matrix (Go/Python/TS Docker clients, `docker-compose.yml`, `Makefile`, `QUICKSTART.md`/`README.md`, `scripts/build_all.sh|build_and_test.sh|collect_results.sh|generate_report.sh|monitor_network.sh|recalculate_summary.sh|run_all_tests.sh|run_test.sh|setup.sh`, `tests/python_test.py|typescript_test.ts`) with default loadtest args `--events 10 --duration 60s --payloadSize 100kb --dagSteps 1 --eventFanout 1 --slots 100` (`hack/dev/compression-test/Dockerfile.client-go:3240-3279`, `hack/dev/compression-test/README.md:3509-3664`, `hack/dev/compression-test/scripts/monitor_network.sh:4052-4324`).

## DB model docs, codegen, and packaging
`hack/db/README.md` + `generate-oss-db-model.py` + `hatchet-oss-template.html`: `task generate-hatchet-oss-model` emits `generated/hatchet-oss.html`, a dependency-free Orbit explorer (focus, depth, pan/zoom, joins, history, search, light/dark themes) from the `schema:` snapshots in `pkg/repository/sqlcv1/sqlc.yaml`; rerun is manual (`hack/db/README.md:2598-2631`, `hack/db/generate-oss-db-model.py:2641-3016`). Core dataclasses:

```python
@dataclass
class Column:
    name: str
    data_type: str
    nullable: bool
    default: str | None = None
    primary_key: bool = False
    foreign_key: bool = False
```
(`hack/db/generate-oss-db-model.py:2665-2672`)

`hack/db/atlas-apply.sh` is just `/hatchet/hatchet-migrate` (`hack/db/atlas-apply.sh:2633-2639`). `hack/docs/sync-changelog.sh <source changelog> <destination mdx>` maps `platform|python|typescript|ruby` basenames to titles and syncs SDK changelogs into docs (`hack/docs/sync-changelog.sh:6879-6928`).

`hack/oas/`: `bundle-openapi.mjs` (`bundle({ref:'./openapi/openapi.yaml'})` → `./bin/oas/openapi.yaml` via `@redocly/openapi-core`), `generate-server.sh` (redocly bundle + `oapi-codegen@v2.0.0` with `api/v1/server/oas/gen/codegen.yaml`), `generate-clients.sh` (`oapi-codegen` with `pkg/client/rest/codegen.yaml` + `swagger-typescript-api@13.2.7` → `frontend/app/src/lib/api/generated` + `go run ./hack/oas/patch-api-resources.go`), and `patch-api-resources.go` (attach `x-resources` as `Object.assign(..., {resources: new Set<string>(...)})` + `xResources` axios field, parsed from `@request METHOD:path` JSDoc) (`hack/oas/bundle-openapi.mjs:7339-7371`, `hack/oas/generate-server.sh:7386-7411`, `hack/oas/generate-clients.sh:7372-7385`, `hack/oas/patch-api-resources.go:7412-7671`). `hack/proto/proto.sh` installs `protoc-gen-go@v1.28`, `protoc-gen-go-grpc@v1.2`, `protoc-gen-connect-go@v1.21.0` and compiles `condition|trigger|dispatcher|workflows|streams|operator|events` protos into `internal/services/*/contracts|proto/v1` (`hack/proto/proto.sh:7672-7747`, `hack/proto/vendor/google/rpc/status.proto:7748-7801`). `hack/install/install.sh` (382 lines) detects Darwin/Linux × x86_64/arm64, prefers `$INSTALL_DIR` then `$HOME/.local/bin` then `/usr/local/bin`, validates `vX.Y.Z` tags, downloads GitHub release tarballs with checksum verification (`hack/install/install.sh:6929-7307`). `hack/lite/start.sh` runs `./hatchet-migrate`, `./hatchet-admin quickstart --skip certs --generated-config-dir ./config --overwrite=false`, mints `authdisabled-default` token in authdisabled builds, then `exec ./hatchet-lite --config ./config` (`hack/lite/start.sh:7308-7338`). `hack/update-go-quickstart-deps.sh [version]` copies `cmd/hatchet-cli/cli/templates/go`, strips `.embed` suffixes, `go get`/`go mod tidy`, and copies `go.mod/go.sum` back to `.embed` files (`hack/update-go-quickstart-deps.sh:7802-7864`).

## Truncated files in this chunk (contents not fully visible)
- `hack/ci/loadreport/main.go` — cut after `// assembl` (`hack/ci/loadreport/main.go:1086-1088`, `... (truncated, 2039 more characters)`); assemble/layout/size-drop tail not visible.
- `hack/ci/loadreport/main_test.go` — cut inside `TestLabelRendersInsideCodeSpan` (`hack/ci/loadreport/main_test.go:1421-1423`, `... (truncated, 2704 more characters)`).
- `hack/db/generate-oss-db-model.py` — cut inside `serialize()` at `for` (`hack/db/generate-oss-db-model.py:3014-3016`, `... (truncated, 21541 more characters)`); serialization tail, CLI entry, and tests not visible.
- `hack/db/hatchet-oss-template.html` — cut in CSS toolbar rules (`hack/db/hatchet-oss-template.html:3142`, `... (truncated, 20739 more characters)`); JS explorer body not visible.
- `hack/dev/grafana/dashboards/tenant-performance-metrics.json` — cut mid-targets (`hack/dev/grafana/dashboards/tenant-performance-metrics.json:5686`, `... (truncated, 213 more characters)`).
- `hack/dev/grafana/dashboards/tenant-task-metrics.json` — cut with large remainder (`hack/dev/grafana/dashboards/tenant-task-metrics.json:6189`, `... (truncated, 5021 more characters)`).
- `hack/install/install.sh` — cut inside `verify_checksum` (`hack/install/install.sh:7305`, `... (truncated, 164 more characters)`).

**Covers:** `hack/add-strict-additional-metadata-entitlement/main.go`, `hack/create-olap-additional-metadata-gin-indexes.go`, `hack/ci/`, `hack/db/`, `hack/dev/` (incl. `certs/`, `compression-test/`, `grafana/`, start/key/cert/token/hosts/migrate/nats/prometheus/tmux helpers), `hack/docs/sync-changelog.sh`, `hack/install/install.sh`, `hack/lite/start.sh`, `hack/oas/`, `hack/proto/`, `hack/update-go-quickstart-deps.sh`
