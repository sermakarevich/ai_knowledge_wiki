[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# smoke-test
**In one sentence:** The `smoke-test/` suite is a set of bash end-to-end sanity scripts that drive a live stack over HTTP to verify health, webhooks, delay/resume, sandbox isolation, memory limits, memory stability, perf, and S3 storage.
## Key points
- `verify.sh` health-checks `GET /api/v1/flags` then fires N sync webhook runs and requires HTTP 200 with body `{"hello":"world"}` on each (smoke-test/verify.sh:19, smoke-test/verify.sh:32).
- `verify-delay.sh` builds its own flow via the API (sign-in, `IMPORT_FLOW`, `LOCK_AND_PUBLISH`, `CHANGE_STATUS` to `ENABLED`), triggers the webhook async, and polls `flow-runs` until `SUCCEEDED` (smoke-test/verify-delay.sh:15, smoke-test/verify-delay.sh:60, smoke-test/verify-delay.sh:129, smoke-test/verify-delay.sh:137).
- The delay flow under test is webhook → `delayFor` 11 seconds (`@activepieces/piece-delay ~0.3.26`) → `CODE` step returning `{ resumed: true }`, with a 300s wait for the delay piece and a configurable poll timeout (smoke-test/verify-delay.sh:31, smoke-test/verify-delay.sh:92).
- `verify-isolation.sh` posts to `/webhooks/<flow_id>/sync`, asserts hidden paths return `ok == false` with `ENOENT` while Node/runtime paths stay visible, and checks worker secrets are absent and sandbox vars are present (smoke-test/verify-isolation.sh:9, smoke-test/verify-isolation.sh:15, smoke-test/verify-isolation.sh:30).
- `verify-memory-limit.sh` fires N webhook runs against an OOM flow and requires every run to end with status `MEMORY_LIMIT_EXCEEDED`, polling up to 180s per run past `RUNNING`/`QUEUED`/`PAUSED` (smoke-test/verify-memory-limit.sh:14, smoke-test/verify-memory-limit.sh:51).
- `verify-memory.sh` warms up with 100 requests, records worker `sandbox-*` RSS via `docker exec ps`, then fails if steady-state growth (avg of last 3 samples vs warm baseline) reaches 100 MB (smoke-test/verify-memory.sh:8, smoke-test/verify-memory.sh:30, smoke-test/verify-memory.sh:93).
- `verify-perf.sh` runs concurrent back-to-back load with per-second `docker stats` sampling and fails on any non-200, throughput below floor, or worker CPU/memory above ceiling (smoke-test/verify-perf.sh:25, smoke-test/verify-perf.sh:76, smoke-test/verify-perf.sh:96).
- `verify-s3.sh` exercises S3 file storage write-then-read: N sync webhook runs must return `{"hello":"world"}`, then the latest `flow-runs/<id>` must reach `SUCCEEDED` with hydrated non-empty `steps` (smoke-test/verify-s3.sh:21, smoke-test/verify-s3.sh:45, smoke-test/verify-s3.sh:76).
---
## verify.sh — basic health + sync webhook smoke
Runs the minimal post-deploy gate: one health probe plus N synchronous webhook executions against a caller-supplied flow.

```bash
FLOW_ID="${1:?Usage: verify.sh <flow_id> [base_url] [num_requests]}"
BASE_URL="${2:-localhost:8080}"
NUM_REQUESTS="${3:-5}"
```

| Parameter / config | Default | Meaning |
|---|---|---|
| `FLOW_ID` (`$1`) | required | Flow whose `/webhooks/$FLOW_ID/sync` endpoint is exercised |
| `BASE_URL` (`$2`) | `localhost:8080` | Host for `http://$BASE_URL/api/v1/...` |
| `NUM_REQUESTS` (`$3`) | `5` | Number of sync webhook POSTs |
| `EXPECTED_BODY` | `{"hello":"world"}` | Exact response body required alongside HTTP 200 |

Verbatim flow:
```bash
HTTP_CODE=$(curl -s -o /dev/null -w '%{http_code}' --max-time 30 "http://$BASE_URL/api/v1/flags")
# ...
RESPONSE=$(curl -s -w '\n%{http_code}' --max-time 30 \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{"test":true}' \
  "http://$BASE_URL/api/v1/webhooks/$FLOW_ID/sync")
```
Health failure exits immediately; each webhook mismatch increments `FAIL`, and any `FAIL > 0` exits 1 (smoke-test/verify.sh:19, smoke-test/verify.sh:44).

## verify-delay.sh — self-provisioned delay/resume test
Unlike the other scripts it takes no `FLOW_ID`: it creates, imports, publishes, enables, and triggers its own delay flow, so it validates pause/resume end to end.

```bash
BASE_URL="${1:-localhost:8080}"
API_URL="http://$BASE_URL/api/v1"
POLL_TIMEOUT="${2:-60}"
```

| Parameter / config | Default | Meaning |
|---|---|---|
| `BASE_URL` (`$1`) | `localhost:8080` | Stack under test |
| `POLL_TIMEOUT` (`$2`) | `60` | Max seconds to poll `flow-runs` for `SUCCEEDED` |
| Sign-in | `bench@activepieces.com` / `BenchmarkPass1` | Existing benchmark user from `benchmark/setup.ts` |
| Delay piece wait | `300` iterations × 1s | Polls `GET /pieces` for `@activepieces/piece-delay` |
| Enable wait | `30` iterations × 1s | Polls `GET /flows/$FLOW_ID` for `status == ENABLED` |

Imported flow shape (`IMPORT_FLOW`, `schemaVersion: "17"`):
```json
{
  "trigger": { "type": "PIECE_TRIGGER", "settings": { "pieceName": "@activepieces/piece-webhook", "pieceVersion": "~0.1.29", "triggerName": "catch_webhook" } },
  "nextAction": { "name": "step_1", "type": "PIECE", "settings": { "pieceName": "@activepieces/piece-delay", "pieceVersion": "~0.3.26", "actionName": "delayFor", "input": { "unit": "seconds", "delayFor": 11 } },
    "nextAction": { "name": "step_2", "type": "CODE", "settings": { "sourceCode": { "code": "export const code = async (inputs) => { return { resumed: true }; }" } } } }
}
```
Lifecycle calls are `LOCK_AND_PUBLISH` then `CHANGE_STATUS` to `ENABLED`; the async trigger is `POST /api/v1/webhooks/$FLOW_ID` (must return 200), then it polls `GET /flow-runs?flowId=$FLOW_ID&projectId=$PROJECT_ID&limit=1` and passes only on `SUCCEEDED`, failing fast on `INTERNAL_ERROR`/`FAILED`/`TIMEOUT`/`STOPPED` (smoke-test/verify-delay.sh:129, smoke-test/verify-delay.sh:137, smoke-test/verify-delay.sh:158, smoke-test/verify-delay.sh:178).

## verify-isolation.sh — sandbox filesystem and env isolation
Probes a caller-supplied flow's sync webhook and asserts the code sandbox cannot see host paths or worker secrets.

```bash
FLOW_ID="${1:?Usage: verify-isolation.sh <flow_id> [base_url]}"
BASE_URL="${2:-localhost:8080}"
```

```bash
RESPONSE=$(curl -s --max-time 60 \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{"probe":true}' \
  "http://$BASE_URL/api/v1/webhooks/$FLOW_ID/sync")
```

| Assertion group | `jq` filter pattern | Expected |
|---|---|---|
| Hidden `/usr/src/app`, `/usr/src/app/cache` | `.paths."/usr/src/app".ok == false` | hidden |
| Hidden code | `.paths."/usr/src/app".code == "ENOENT"` | `ENOENT` spoof |
| Allowed `/usr/src/node_modules`, `/usr/bin`, `/usr/local/bin/node`, `/etc`, `/root`, `/root/codes` | `.paths."/usr/bin".ok == true and .paths."/usr/bin".isDir == true` | visible |
| Worker secrets absent from `.envKeys` | `.envKeys \| index("AP_JWT_SECRET") == null` (×10 vars) | not leaked |
| Sandbox vars present in `.envKeys` | `.envKeys \| index("HOME") != null` (×6 vars) | set |

Checked secrets are `AP_JWT_SECRET AP_ENCRYPTION_KEY AP_WORKER_TOKEN AP_POSTGRES_PASSWORD AP_POSTGRES_USERNAME AP_POSTGRES_HOST AP_POSTGRES_DATABASE AP_REDIS_HOST AP_REDIS_PORT AP_FRONTEND_URL`; required sandbox keys are `HOME NODE_PATH AP_EXECUTION_MODE AP_SANDBOX_WS_PORT AP_BASE_CODE_DIRECTORY SANDBOX_ID` (smoke-test/verify-isolation.sh:30, smoke-test/verify-isolation.sh:35). Non-JSON responses fail immediately; any failed `assert` exits 1.

## verify-memory-limit.sh — OOM becomes MEMORY_LIMIT_EXCEEDED
Verifies a flow built with `CODE_BODY_FILE=benchmark/oom-code.js` on `AP_EXECUTION_MODE=SANDBOX_CODE_ONLY` reliably ends as `MEMORY_LIMIT_EXCEEDED` (128 MB V8 isolate plus engine `outRef.copy()` heap pressure).

```bash
FLOW_ID="${1:?Usage: verify-memory-limit.sh <flow_id> [base_url] [num_runs]}"
BASE_URL="${2:-localhost:8080}"
NUM_RUNS="${3:-3}"
RUN_TIMEOUT_SECONDS=180
```

| Parameter / config | Default | Meaning |
|---|---|---|
| `FLOW_ID` (`$1`) | required | Pre-built OOM flow id |
| `BASE_URL` (`$2`) | `localhost:8080` | Stack under test |
| `NUM_RUNS` (`$3`) | `3` | Webhook firings to check |
| `RUN_TIMEOUT_SECONDS` | `180` | Per-run wait for terminal status |
| `BENCH_EMAIL` | `bench@activepieces.com` | Sign-in user (`BenchmarkPass1`) |

Poll logic per run: record `BASELINE_COUNT`, fire `POST /webhooks/$FLOW_ID`, then wait until run count reaches `BASELINE_COUNT + i` and status leaves `RUNNING|QUEUED|PAUSED`; only `MEMORY_LIMIT_EXCEEDED` counts as `PASS` (smoke-test/verify-memory-limit.sh:51, smoke-test/verify-memory-limit.sh:59).

## verify-memory.sh — engine memory stability (RSS leak gate)
Fires thousands of sync requests and asserts worker sandbox RSS does not climb steadily, catching engine-side leaks.

```bash
FLOW_ID="${1:?Usage: verify-memory.sh <flow_id> [base_url] [total_iterations] [sample_interval]}"
BASE_URL="${2:-localhost:8080}"
TOTAL_ITERATIONS="${3:-5000}"
SAMPLE_INTERVAL="${4:-500}"
WARMUP_REQUESTS=100
```

| Parameter / config | Default | Meaning |
|---|---|---|
| `FLOW_ID` (`$1`) | required | Sync flow under load |
| `TOTAL_ITERATIONS` (`$3`) | `5000` | Main-loop requests |
| `SAMPLE_INTERVAL` (`$4`) | `500` | RSS sample every N requests |
| `WARMUP_REQUESTS` | `100` | Pre-baseline requests + 10s GC settle |

```bash
rss=$(docker exec "$WORKER_CONTAINER" sh -c "ps -eo pid,rss,comm 2>/dev/null | awk '/sandbox-/ {sum+=$2} END {print sum+0}'")
```
Stability rule: warm baseline is the sample at ~20% of iterations (`NR==3`), compared against the average of the last 3 samples; `FAIL` when integer growth `>= 100` MB, else `PASSED`; fewer than 5 samples only warns and skips the assertion (smoke-test/verify-memory.sh:79, smoke-test/verify-memory.sh:93).

## verify-perf.sh — perf-regression preflight
Concurrent load gate aimed at regressions like #13497 (process-table scan on the poll hot path collapsing throughput ~7× from 136 to 18 req/s); pairs with `benchmark/docker-compose.perf.yml` (2 CPU / 2G cap).

```bash
FLOW_ID="${1:?Usage: verify-perf.sh <flow_id> [base_url]}"
BASE_URL="${2:-localhost:8080}"
```

| Env-tunable threshold | Default | Meaning |
|---|---|---|
| `PERF_DURATION_SECS` | `20` | Load window |
| `PERF_CONCURRENCY` | `8` | Parallel `load_worker` processes |
| `PERF_WARMUP_REQUESTS` | `100` | Serial warmup, all must be 200 |
| `PERF_MIN_RPS` | `40` | Fail when throughput below floor |
| `PERF_MAX_CPU_PERCENT` | `192` | Fail when avg worker CPU above ceiling |
| `PERF_MAX_MEM_MB` | `1850` | Fail when peak worker mem above ceiling |

Load pattern: one `sample_stats` background loop (`docker stats --no-stream` once/sec) plus `CONCURRENCY` background `load_worker` loops firing back-to-back until `DEADLINE`, each writing `total bad` counts to avoid shared-counter races; memory parsing uses only the used value `$2` (e.g. `1.005GiB / 2GiB`) so the limit unit cannot corrupt the reading (smoke-test/verify-perf.sh:76, smoke-test/verify-perf.sh:83, smoke-test/verify-perf.sh:103). Empty `stats.txt` is an explicit `FAIL` so missing samples cannot silently pass CPU/memory gates (smoke-test/verify-perf.sh:94).

## verify-s3.sh — S3 file-storage write + read paths
Exercises `AP_FILE_STORAGE_LOCATION=S3` (optionally `AP_S3_USE_SIGNED_URLS=true`): sync runs prove the write path (run log persisted to S3), then fetching the populated run proves the read path (307 presigned-URL redirect when enabled).

```bash
FLOW_ID="${1:?Usage: verify-s3.sh <flow_id> [base_url] [num_requests]}"
BASE_URL="${2:-localhost:8080}"
NUM_REQUESTS="${3:-5}"
```

| Check | Probe | Pass condition |
|---|---|---|
| S3 write | `POST /webhooks/$FLOW_ID/sync` × `NUM_REQUESTS` | HTTP 200 and body `{"hello":"world"}` each time |
| S3 read, status | `GET /flow-runs/$RUN_ID` (poll 30s past `RUNNING`/`PAUSED`) | `status == SUCCEEDED` |
| S3 read, hydration | same run payload | `.steps` is a non-empty object |

```bash
HAS_STEPS=$(echo "$RUN" | jq -e '(.steps | type == "object") and (.steps | length > 0)' > /dev/null 2>&1 && echo "true" || echo "false")
```
Signs in as the benchmark user first; any `FAIL > 0` exits 1 (smoke-test/verify-s3.sh:17, smoke-test/verify-s3.sh:45, smoke-test/verify-s3.sh:76).

**Covers:** `smoke-test/verify.sh`, `smoke-test/verify-delay.sh`, `smoke-test/verify-isolation.sh`, `smoke-test/verify-memory-limit.sh`, `smoke-test/verify-memory.sh`, `smoke-test/verify-perf.sh`, `smoke-test/verify-s3.sh`
