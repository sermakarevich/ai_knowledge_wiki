[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benchmark
**In one sentence:** `benchmark/` is the load-test harness for the worker-is-the-sandbox execution model — GKE/compose rigs, measurement scripts, and experiment logs that quantify throughput, cold-boot latency, and scaling behavior.
## Key points
- `benchmark/EXPERIMENTS.md` logs load-test methodology and findings for the worker-is-the-sandbox model (ADR 0003/0004), recording question, rig, reproduction, and measured output per experiment (`benchmark/EXPERIMENTS.md:11-14`).
- Experiment 1 tests app:worker ratios 1:20 vs 1:10 at fixed `1 vCPU / 1 GB` app size with `hey -c` = worker count, using a 4-step sync webhook flow (webhook trigger, `addition_math` 2+3, isolated-vm code step, `sendFlowResponse`) (`benchmark/EXPERIMENTS.md:18-22`, `benchmark/EXPERIMENTS.md:26-33`, `benchmark/EXPERIMENTS.md:45-54`).
- Experiment 2 measures autoscaling arrival time (~5 s warm-node vs ~87 s new-node) and lossless scale-down drain (+0.49 s `drainInFlightJobs()`, 747/747 HTTP 200) (`benchmark/EXPERIMENTS.md:139-146`, `benchmark/EXPERIMENTS.md:160-176`, `benchmark/EXPERIMENTS.md:192-205`).
- `benchmark/run-gke.sh`, `run-local.sh`, and `run-workerpool.sh` drive the three rigs (GKE manifest deploy + in-cluster `hey`, local compose matrix cells, workerpool cold/warm passes) with cold-first-request, warmup, and measured-pass phases (`benchmark/run-gke.sh:1587-1592`, `benchmark/run-local.sh:1795-1808`, `benchmark/run-workerpool.sh:1893-1900`).
- `benchmark/setup.ts` (and `setup-math.sh`) bootstraps the measured flow idempotently: wait on `/flags`, sign-up→sign-in, resolve piece versions from `/pieces`, `IMPORT_FLOW` (schemaVersion `17`), `LOCK_AND_PUBLISH`, `CHANGE_STATUS ENABLED`, printing only the `FLOW_ID` on stdout (`benchmark/setup.ts:2073-2079`, `benchmark/setup.ts:2131-2148`, `benchmark/setup-math.sh:2054-2067`).
- `benchmark/combine-results.mjs`, `aggregate-stats.mjs`, and `detect-regression.mjs` turn raw CLI/docker output into `schemaVersion: 2` results and fire Betterstack alerts on consecutive threshold breaches (default 5% × 2 runs) across 11 dimensions (`benchmark/combine-results.mjs:386-441`, `benchmark/aggregate-stats.mjs:246-253`, `benchmark/detect-regression.mjs:842-888`).
- Compose overlays and `k8s-sandbox.yaml` pin the measured topology: base app/worker + postgres/redis/nginx, `ci` (cpuset, EE, `SANDBOX_PROCESS`), `minio` (S3 path), `perf` (fixed CPU/RAM), `workerpool` (N×0.5 CPU/1 GB, concurrency 1), and GKE (same-region GCS, tuned PG/Redis singletons) (`benchmark/docker-compose.ci.yml:997-1024`, `benchmark/docker-compose.workerpool.yml:1148-1153`, `benchmark/k8s-sandbox.yaml:1308-1312`).
- Four chunk files are truncated so their tails are not covered here: `benchmark/EXPERIMENTS.md`, `benchmark/data/autoscaling-2026-07-02/drain-victim-tail.log`, `benchmark/run-gke.sh`, `benchmark/setup.ts` (see Truncation note).
---
## Experiments log (`benchmark/EXPERIMENTS.md`)
Each experiment records question, rig, reproduction, and measured output (`benchmark/EXPERIMENTS.md:14`).

Experiment 1 — app:worker ratio 1:10 vs 1:20 (`benchmark/EXPERIMENTS.md:18-22`):

| Component | Configuration (`benchmark/EXPERIMENTS.md:26-33`) |
|---|---|
| Cluster | GKE, `e2-standard-4` × 14, `europe-west1-b` |
| Worker | one sandbox per worker, concurrency 1, in-process engine fork (`SANDBOX_CODE_ONLY`: Node child + isolated-vm), cap `0.5 vCPU / 1 GB` |
| App | `1 vCPU / 1 GB` per pod |
| Object store | same-region GCS (`europe-west1`) over S3-interop (`storage.googleapis.com`, path-style + SigV4) |
| Load tool | `hey`, `-c` = worker count (40 or 80) |

Pairs tested (`benchmark/EXPERIMENTS.md:35-38`): `1:20` → `2 app / 40 worker`, `4 app / 80 worker`; `1:10` → `4 app / 40 worker`, `8 app / 80 worker`. Warm = `AP_REUSE_SANDBOX=true`, cold = `false` (`benchmark/EXPERIMENTS.md:42-43`).

Flow under test (`benchmark/EXPERIMENTS.md:45-54`): `catch_webhook` (`/sync`) → `addition_math` (`2 + 3`) → isolated-vm `return { result: Number(inputs.sum) + 1 }` → `sendFlowResponse`; compute is sub-millisecond, the rest is orchestration overhead.

Reproduce verbatim (`benchmark/EXPERIMENTS.md:58-62`):

```bash
WORKER_REPLICAS=80 APP_REPLICAS=8 REUSE_SANDBOX=true benchmark/run-gke.sh 1000 80
```

Headline results (`benchmark/EXPERIMENTS.md:69-77`):

| Config | Warm req/s | Cold req/s | App CPU/pod (cold) | Worker CPU/pod (cold) |
|---|---|---|---|---|
| 2 app · 40 w | 59.1 | 19.8 | 415m (42%) | 346m (69%) |
| 4 app · 40 w | 93.5 | 19.6 | 257m (26%) | 339m (68%) |
| 4 app · 80 w | 110.5 | 33.3 | 0m (0%)¹ | 0m (0%)¹ |
| 8 app · 80 w | 148.9 | 33.5 | 235m (24%) | 336m (67%) |

Latency anatomy, warm 8a/80w vs cold 2a/40w (`benchmark/EXPERIMENTS.md:81-89`): ingress+Redis+poll ~91/~39 ms, provision 24/16 ms, sandbox boot 18/1167 ms, flow run 372/762 ms, end-to-end avg 505/1984 ms. Cold boot tax is fresh fork + Node start (incl. `--no-node-snapshot` penalty) + 694 KB bundle parse + socket.io connect, CPU-bound under parallel forks (`benchmark/EXPERIMENTS.md:91-95`); flow-run time is app-callback-bound orchestration, not compute (`benchmark/EXPERIMENTS.md:96-101`).

Ratio finding (`benchmark/EXPERIMENTS.md:105-117`): warm +58% (40 w) / +35% (80 w) for 1:10; cold −1%/+1% (worker-bound). Verdict: 1:10 helps only warm/burst traffic; **1:20 is the efficient default** (`benchmark/EXPERIMENTS.md:119-122`). Piece caching is lazy per-worker local disk after first use; "cache warmth comes from running long-lived worker replicas, not a warm-up flag" (`benchmark/EXPERIMENTS.md:126-131`).

Experiment 2 — autoscaling (`benchmark/EXPERIMENTS.md:139-146`): warm-node scale-up `kubectl scale` → polling `4.57 / 4.69 / 4.76 / 4.77 / 4.80 / 4.90 / 4.96 s` (median ~4.8 s) (`benchmark/EXPERIMENTS.md:160-164`); new-node path `+87.0 s` = unschedulable → node Ready +60 s → uncached cross-region pull +83.8 s → polling (`benchmark/EXPERIMENTS.md:166-180`). First `job.execute` on a fresh worker is 3.30 s (provision 1223 ms + boot 1103 ms + run 786 ms), second job 247 ms (`benchmark/EXPERIMENTS.md:184-186`). Scale-down drain: in-flight run completes +0.42 s, `Worker stopped` after `drainInFlightJobs()` +0.49 s, pod gone +1.7 s; `hey` run 747/747 HTTP 200 with 0 failed runs (`benchmark/EXPERIMENTS.md:192-205`). Takeaways: worker boot is ~3–5 s either way, keep the 126 MiB worker image same-region, scale-down is safe, and the ~85–90 s new-node path cannot meet the 30 s sync-webhook budget so min replicas must cover the sync peak (`benchmark/EXPERIMENTS.md:209-215`).

Experiment 3 — fleet scaling 40 → 160 workers at 1:10 (`benchmark/EXPERIMENTS.md:221-222`): rig is GKE `n2-standard-16` × 10, worker concurrency 1 / `SANDBOX_CODE_ONLY` / 0.5 CPU/1 GB with idle RSS ~145 Mi, app 1 vCPU/1 GB, same-region GCS with SigV4 URLs, PG `3 vCPU / 3 GB, max_connections=2000`, fsync off, tmpfs data dir, Redis `2 vCPU / 2 GB, io-threads 4`, images `origin/main @ 805cc53cf7 (v0.86.3)`, in-cluster `hey` with `-c` = worker count and 400 requests/worker (`benchmark/EXPERIMENTS.md:226-234`). The remainder of this experiment's body is truncated in the chunk (see Truncation note).

## Measurement scripts (`aggregate-stats`, `combine-results`, `detect-regression`)
`aggregate-stats.mjs <stats.jsonl>` aggregates docker-stats JSONL (`benchmark/aggregate-stats.mjs:246-253`):

```js
const INPUT = process.argv[2]
if (!INPUT) {
    console.error('usage: aggregate-stats.mjs <stats.jsonl>')
    process.exit(2)
}
```

Exact helpers (`benchmark/aggregate-stats.mjs:266-302`): `parseMemUsageMB` handles `GiB|MiB|KiB|B`; `parseCpuPct` strips `%`; `classify` maps `-worker-`/`-worker` → `worker`, `-app-`/`-app` → `app`, else `other`; `quantile` indexes `floor(q*(n-1))`; per-role `summarize` emits `{ samples, max, p95, p50 }` for `cpuPct` and `memMb`.

`combine-results.mjs` requires `--report --stats --sha --label --runId --out` (`benchmark/combine-results.mjs:386-392`), reads `report.runs[0]`, and writes `schemaVersion: 2` with `meta { ts, sha, label, runId, loader: 'activepieces-cli', cliTarget, flowId, connections, requests }`, `latency { p50Ms, p90Ms, p99Ms, meanMs, minMs, maxMs }`, `throughput { reqSec }`, `counts { ok2xx, failed, errors, timeouts }`, `timeline { sampleCount, queueWaitP50Ms/P90Ms, serviceP50Ms/P90Ms, queueMaxMs, provisionP50Ms, bootP50Ms, rateLimitedRuns }`, `resources: stats` (`benchmark/combine-results.mjs:394-444`).

`detect-regression.mjs` requires `--current --label --runUrl`, validates `--label` against `/^[a-z0-9-]+$/i`, defaults `THRESHOLD_PCT=5`, `CONSECUTIVE=2`, and requires `CH_HOST/CH_USER/CH_PASS` (`benchmark/detect-regression.mjs:829-852`). The 11 checked dimensions (`benchmark/detect-regression.mjs:854-866`):

| Dimension | Unit | Source |
|---|---|---|
| client p90 / p99 | ms | `latency.p90Ms / p99Ms` |
| throughput (inverted) | req/s | `throughput.reqSec` |
| queue wait p90, service p90 | ms | `timeline.queueWaitP90Ms / serviceP90Ms` |
| provision p50, boot p50 | ms | `timeline.provisionP50Ms / bootP50Ms` |
| worker cpu p95, worker mem max | %, MB | `resources.worker.cpuPct.p95 / memMb.max` |
| app cpu p95, app mem max | %, MB | `resources.app.cpuPct.p95 / memMb.max` |

History is the trailing-14 median from ClickHouse `bench.results` (`FORMAT JSONEachRow`), breach = above threshold for `CONSECUTIVE` runs, alerted to Betterstack (`alertId bench-regression-<label>`) with `ok`/`alert` state; below `MIN_HISTORY = max(3, CONSECUTIVE)` it only reports (`benchmark/detect-regression.mjs:868-906`, `benchmark/detect-regression.mjs:949-991`).

## Compose stacks and K8s manifest
Base stack `benchmark/docker-compose.yml` (`benchmark/docker-compose.yml:1183-1303`): `nginx:1.25` (`8080:80`, static `172.30.0.10` so `SANDBOX_PROCESS` engines can reach the server by IP), `app` (`activepieces-benchmark:local`, `AP_CONTAINER_TYPE: APP`, `AP_FRONTEND_URL: http://172.30.0.10:80`, default `SANDBOX_CODE_ONLY`, `AP_DEFAULT_CONCURRENT_JOBS_LIMIT: 1000`, replicas `${APP_REPLICAS:-1}`, limits `2` CPU/`4G`), `worker` (`AP_CONTAINER_TYPE: WORKER`, `privileged: true`, replicas `${WORKER_REPLICAS:-2}`, limits `0.5` CPU/`1G`), `postgres:14.4`, `redis:7.0.7`, subnet `172.30.0.0/16`.

| Overlay | What it adds (`benchmark/docker-compose.*`) |
|---|---|
| `ci.yml` | cpuset pinning (app `16-17`, worker `0-15`), `AP_EDITION: ee`, `UNRESTRICTED`/`AP_PROJECT_WORKER: false`, `SANDBOX_PROCESS` default, mandatory `AP_REUSE_SANDBOX:?`, `NODE_OPTIONS --max-old-space-size=${WORKER_HEAP_MB:-768}`, per-cell `WORKER_CPUS/MEMORY/REPLICAS` (`benchmark/docker-compose.ci.yml:1026-1050`) |
| `minio.yml` | chainguard `minio` + `minio-ready` + `minio-init` (`mb --ignore-existing local/activepieces`); app/worker gate on `minio-init` for the S3 storage path (`benchmark/docker-compose.minio.yml:1064-1112`) |
| `perf.yml` | deterministic pins: app `2` CPU/`2G` + `AP_LOG_LEVEL: info`, worker `2` CPU/`2G` + concurrency `8` (`benchmark/docker-compose.perf.yml:1125-1143`) |
| `workerpool.yml` | ADR 0003 shape: image `${WORKER_IMAGE:-ap-worker:local}`, `SANDBOX_CODE_ONLY`, `AP_REUSE_SANDBOX: false`, concurrency `1`, replicas `${WORKER_REPLICAS:-5}`, limits `0.5` CPU/`1G` (`benchmark/docker-compose.workerpool.yml:1156-1178`) |

Cloud Build (`benchmark/cloudbuild.app.yaml:326-347`, `benchmark/cloudbuild.worker.yaml:353-371`): app image from root Dockerfile with `_TAG` substitution (`E2_HIGHCPU_32`, 100 GB, 3600 s); worker image with `-f Dockerfile.worker` (`E2_HIGHCPU_8`, 1800 s).

`benchmark/k8s-sandbox.yaml` (`benchmark/k8s-sandbox.yaml:1308-1350`): ConfigMap `ap-config` with `AP_EXECUTION_MODE: SANDBOX_CODE_ONLY`, `AP_FILE_STORAGE_LOCATION: S3`, bucket `ap-bench-eu-b3803` at `https://storage.googleapis.com` (`europe-west1`, signed URLs on), HMAC keys in out-of-band `ap-s3-secret`, `AWS_REQUEST_CHECKSUM_CALCULATION/RESPONSE_CHECKSUM_VALIDATION: WHEN_REQUIRED`, `AP_USE_CDN_FOR_BUNDLES: true`. Postgres runs `max_connections=2000 shared_buffers=1GB fsync=off synchronous_commit=off full_page_writes=off` on a tmpfs `emptyDir` with `requests 3 CPU/3Gi` and no CPU limit (`benchmark/k8s-sandbox.yaml:1378-1399`); redis runs `redis-server --io-threads 4 --io-threads-do-reads yes --save "" --appendonly no` with `requests 2 CPU/2Gi` (`benchmark/k8s-sandbox.yaml:1425-1427`). App replicas `__APP_REPLICAS__` (image `__APP_IMAGE__`, readiness `/api/v1/flags`, requests `__APP_CPU__/1Gi`); worker replicas `__WORKER_REPLICAS__` with `maxSurge: 0, maxUnavailable: 75%`, `AP_LOG_LEVEL: info`, `AP_LOG_PRETTY: false`, `AP_WORKER_CONCURRENCY: 1`, `AP_REUSE_SANDBOX: __REUSE_SANDBOX__`, `AP_CACHE_BASE_PATH: /tmp/cache`, token `__AP_WORKER_TOKEN__`, `requests == limits: __WORKER_CPU__/1Gi` (`benchmark/k8s-sandbox.yaml:1440-1505`).

`benchmark/nginx.conf` proxies to `app:80` with `proxy_read_timeout/send_timeout 900s`, `proxy_buffering/cache off` (`benchmark/nginx.conf:1511-1536`).

## Runner scripts (`run-gke`, `run-local`, `run-workerpool`)
`run-gke.sh` defaults (`benchmark/run-gke.sh:1595-1604`): `TOTAL_REQUESTS=1000`, `CONCURRENCY=32`, `WORKER_CPU=500m`, `WORKER_REPLICAS=16`, `REUSE_SANDBOX=false`, `APP_REPLICAS=2`, `APP_CPU=1000m`, `CLUSTER=ap-sandbox-bench`, `ZONE=europe-west1-b`. It mints a 1-day `WORKER` JWT and `sed`-substitutes `__AP_WORKER_TOKEN__/__WORKER_CPU__/__WORKER_REPLICAS__/__AP_JWT_SECRET__/__REUSE_SANDBOX__/__APP_REPLICAS__/__APP_CPU__/__APP_IMAGE__` into the manifest (`benchmark/run-gke.sh:1615-1623`), then `rollout restart` on **both** app and worker (restarting only the worker leaves JWT secrets out of sync and the fleet silently dead) (`benchmark/run-gke.sh:1629-1644`). It waits for the LB IP and `/flags`, snapshots idle worker RSS via `kubectl top` after 30 s, then creates the flow with `FLOW_ENABLE_TIMEOUT=60 bun run benchmark/setup.ts` (`benchmark/run-gke.sh:1646-1680`). Load is generated in-cluster (`http://app:80/api/v1/webhooks/$FLOW_ID/sync`, image `${HEY_IMAGE:-williamyeh/hey}`, generator requests `2` CPU/`1Gi`) because driving 120+ concurrent webhooks from a workstation exhausts ephemeral ports (`benchmark/run-gke.sh:1682-1700`). `run_load` polls `.status.phase` for `Succeeded|Failed` (not the `get pod` STATUS column) and refuses partial output on failure (`benchmark/run-gke.sh:1701-1718`). Phases: cold single request → unmeasured warmup (`${WARMUP_REQUESTS:-500}`) → measured pass with a 40×3 s `kubectl top` sampler → per-run `timings` averages (`flowBundleDownloadMs`, `installPiecesMs`, `installEngineMs`, `provisionMs`, `sandboxStartMs`, `sandboxRunMs`, `executionMs`) parsed format-agnostically from worker logs (`benchmark/run-gke.sh:1720-1781`). The script tail (summary/teardown) is truncated in the chunk.

`run-local.sh` reproduces one nightly matrix cell (`shared|dedicated`, default `dedicated`, default 500 requests) on base + `ci.yml` compose (`benchmark/run-local.sh:1795-1841`): defaults `APP_REPLICAS=1`, `WORKER_REPLICAS=28`, `WORKER_CPUS=0.5`, `WORKER_MEMORY=1G`, `WORKER_HEAP_MB=768`, `AP_WORKER_CONCURRENCY=1`; `shared → AP_REUSE_SANDBOX=false`, `dedicated → true`; needs ≥18 CPUs for the cpuset pins. It builds `activepieces-benchmark:local`, runs `bun run benchmark/setup.ts` (writing `/tmp/bench-api-key`, `/tmp/bench-project-id`), then `bun run packages/cli/src/benchmark-only.ts --url http://localhost:8080 --requests --concurrency (= workers × slots) --project-id --flow-id --json > /tmp/report.json` (`benchmark/run-local.sh:1849-1884`).

`run-workerpool.sh` (ADR 0003, `REUSE_SANDBOX=false`) defaults `TOTAL_REQUESTS=500`, `WORKER_REPLICAS=5`, `WORKER_IMAGE=ap-worker:local` (`benchmark/run-workerpool.sh:1902-1904`), reuses `activepieces-benchmark:local` unless `REBUILD_APP=1`, mints a 1-day `AP_WORKER_TOKEN` for the entrypoint-less minimal image, brings up base + `workerpool.yml` with `--compatibility`, then measures cold boot via single `curl -w %{time_total}` and warm throughput via `hey -n -c`, averaging `flowBundleDownloadMs/installPiecesMs/installEngineMs/executionMs/provisionMs` from `job.execute` log lines with `jq` (`benchmark/run-workerpool.sh:1919-1974`).

## Setup and probe payloads (`setup`, `oom-code`, `probe-fs`)
`setup.ts` contract: stdout → one-line `FLOW_ID`, stderr → progress, non-zero exit on fatal; env `BASE_URL` (default `http://localhost:8080/api/v1`), `BENCH_EMAIL` (default `bench@activepieces.com`), `WEBHOOK_VERSION`/`MATH_VERSION` (else resolved from `/pieces`), opt-in `BENCH_API_KEY_FILE` (mode 600; smoke leaves unset since `/v1/api-keys` is EE-only), `BENCH_PROJECT_ID_FILE`, `CODE_BODY_FILE`, `CODE_INPUT_SUM` (default `{{step_3}}`), `RESPONSE_BODY` (default `{"hello":"world"}`), `FLOW_ENABLE_TIMEOUT` (default 120 s) (`benchmark/setup.ts:2073-2093`). Steps: `waitForApp` (60×5 s on `/flags`), `authenticate` (sign-up with `BenchmarkPass1`/`Bench`/`Mark`, fall back to sign-in; create `Benchmark` platform when `projectId=null`), `resolvePieceVersions` (poll `/pieces` up to 600 s), `verifyPieceAvailable`, `maybeCreateApiKey`, `createEmptyFlow` (`POST /flows`), `importFlow` (`IMPORT_FLOW`), `publish` (`LOCK_AND_PUBLISH`), `enable` (`CHANGE_STATUS ENABLED`), `waitForEnabled` (`benchmark/setup.ts:2107-2246`). The imported flow is `schemaVersion: 17` with `PIECE_TRIGGER catch_webhook` → math → code → return-response; default code step is verbatim (`benchmark/setup.ts:2294-2298`):

```js
return 'export const code = async (inputs) => {\n  return { result: Number(inputs.sum) + 1 };\n};\n'
```

The remainder of `setup.ts` (`buildMathStep` onward) is truncated in the chunk. `setup-math.sh` is the shell equivalent for a webhook → `addition_math` (`first_number: 21, second_number: 21`, `@activepieces/piece-math-helper ~0.0.24`) → `return_response` flow on `bench@activepieces.com` / `BenchmarkPass1`, published and enabled with a `FLOW_ENABLE_TIMEOUT=120` poll loop (`benchmark/setup-math.sh:1988-2067`).

Probe payloads: `oom-code.js` allocates a 50 MiB chunk × 64 (`benchmark/oom-code.js:1541-1549`); `probe-fs.js` checks readability/directory-ness of `/usr/src/app`, `/usr/src/app/cache`, `/usr/src/node_modules`, `/usr/bin`, `/usr/local/bin/node`, `/etc`, `/root`, `/root/codes` and returns sorted `envKeys` (`benchmark/probe-fs.js:1554-1579`).

## Raw autoscaling evidence (`benchmark/data/autoscaling-2026-07-02`)
Timestamped `kubectl scale` + pod-event (`Scheduled`/`Pulling`/`Pulled`/`Started`) + `Worker started, polling for jobs...` logs (`benchmark/EXPERIMENTS.md:148-158`). Warm-node samples reach polling at ~4.6–5.0 s on cached images (`benchmark/data/autoscaling-2026-07-02/boot-warm2.log:643-670`, `benchmark/data/autoscaling-2026-07-02/boot-warm3.log:676-703`); an uncached pull on an existing node costs ~10–15 s to `Started` (`benchmark/data/autoscaling-2026-07-02/boot-cold1.log:450-476`, `benchmark/data/autoscaling-2026-07-02/boot-runA-uncached.log:592-606`); the new-node case waits ~60 s for `PodScheduled` then pulls to polling at +87.03 s (`benchmark/data/autoscaling-2026-07-02/boot-cold2.log:575-586`). Warm `job.execute` lines show `provisionMs: 1`, `sandboxStartMs: 0`, `sandboxRunMs` ~177–211 ms with `cacheHit: true` on `@activepieces/piece-webhook@0.1.36` + `@activepieces/piece-math-helper@0.0.24` (`benchmark/data/autoscaling-2026-07-02/drain-victim-tail.log:708-717`). `hey-drain.txt` reports 747× `[200]` at ~12.35 req/s (`benchmark/data/autoscaling-2026-07-02/hey-drain.txt:724-765`); `hey-load.txt` reports 2136× `[200]` + 8× `[408]` sync-reply timeouts during rescale churn (`benchmark/data/autoscaling-2026-07-02/hey-load.txt:771-813`).

## Truncation note
The chunk marks four files as truncated (`... (truncated, N more characters)`): `benchmark/EXPERIMENTS.md` (Experiment 3 body cut at the `WORKER_REP` reproduce block, 3724 chars), `benchmark/data/autoscaling-2026-07-02/drain-victim-tail.log` (33352 chars), `benchmark/run-gke.sh` (summary/teardown tail, 485 chars), `benchmark/setup.ts` (`buildMathStep` onward, 2798 chars). Do not infer beyond the visible excerpts for those tails.

**Covers:** `benchmark/EXPERIMENTS.md`, `benchmark/aggregate-stats.mjs`, `benchmark/cloudbuild.app.yaml`, `benchmark/cloudbuild.worker.yaml`, `benchmark/combine-results.mjs`, `benchmark/data/autoscaling-2026-07-02/boot-cold1.log`, `benchmark/data/autoscaling-2026-07-02/boot-cold2.log`, `benchmark/data/autoscaling-2026-07-02/boot-runA-uncached.log`, `benchmark/data/autoscaling-2026-07-02/boot-warm1.log`, `benchmark/data/autoscaling-2026-07-02/boot-warm2.log`, `benchmark/data/autoscaling-2026-07-02/boot-warm3.log`, `benchmark/data/autoscaling-2026-07-02/drain-victim-tail.log`, `benchmark/data/autoscaling-2026-07-02/hey-drain.txt`, `benchmark/data/autoscaling-2026-07-02/hey-load.txt`, `benchmark/detect-regression.mjs`, `benchmark/docker-compose.ci.yml`, `benchmark/docker-compose.minio.yml`, `benchmark/docker-compose.perf.yml`, `benchmark/docker-compose.workerpool.yml`, `benchmark/docker-compose.yml`, `benchmark/k8s-sandbox.yaml`, `benchmark/nginx.conf`, `benchmark/oom-code.js`, `benchmark/probe-fs.js`, `benchmark/run-gke.sh`, `benchmark/run-local.sh`, `benchmark/run-workerpool.sh`, `benchmark/setup-math.sh`, `benchmark/setup.ts`
