> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tooling
**In one sentence:** `tooling/` holds the Kubernetes demo and worker-image scaffolding that proves the code-as-data model — a generic `julep worker` image built once plus `publish.py` / `drive*.py` / `up.sh` scripts that ship flows as signed artifact-store bundles instead of per-flow images.
## Key points
- The canonical generic runtime image is defined once at `tooling/runtime-image/Dockerfile:1`, which holds no flow code and is never rebuilt per flow (`tooling/runtime-image/Dockerfile:6-8`).
- `tooling/eks-cad-demo/publish.py:62-69` publishes the `grade_scores_flow` deployment as a signed S3 artifact-store bundle via `deployment.publish(store, signing_key=DEMO_SEED)` and emits `JULEP_BUNDLES` plus the signer public key (`tooling/eks-cad-demo/publish.py:71-77`).
- `tooling/k3d-cad-demo/publish.py:397-405` does the same publish into a `LocalDirArtifactStore` directory bind-mounted at `/artifacts` in the k3d node (`tooling/k3d-cad-demo/publish.py:398-402`).
- `tooling/k3d-cad-demo/up.sh:427-435` brings the demo up end to end (Temporal dev server, k3d cluster with volume mount, generic image build/import, bundle publish, worker deploy) with zero docker in the per-flow loop (`tooling/k3d-cad-demo/README.md:11-14`).
- Both CAD worker manifests (`tooling/eks-cad-demo/worker.yaml:110`, `tooling/k3d-cad-demo/worker.yaml:565`) run the generic image with `JULEP_ARTIFACT_STORE_URL`, `JULEP_BUNDLES`, and `JULEP_BUNDLE_ALLOWED_SIGNERS`, verifying the bundle fail-closed at startup (`tooling/k3d-cad-demo/README.md:227-231`).
- The older per-flow demos under `tooling/k3d-flow-demo/Dockerfile:1-10` and `tooling/k3d-llm-demo/Dockerfile:1-9` bake example modules into the image with a per-demo `WORKER_CONTEXT_FACTORY`, unlike the generic bundle worker (`tooling/k3d-flow-demo/flow_worker.py:734-744`, `tooling/k3d-llm-demo/llm_weather_agent.py:1033-1049`).
- `tooling/sandbox-k8s/setup.sh:1442-1449` stands up k3s + KEDA + Temporal in a disposable sandbox VM to live-test the autoscaling path, working around locked-down sandbox kernels via the `runc-noadj` wrapper (`tooling/sandbox-k8s/README.md:1312-1318`).
---
## Runtime image (generic worker)
Single source of truth for the code-as-data worker image (`tooling/runtime-image/Dockerfile:1`, `tooling/runtime-image/README.md:1178-1179`):

```dockerfile
FROM python:3.12-slim
COPY julep-v2 /src/julep-v2
RUN pip install --no-cache-dir uv \
    && pip install --no-cache-dir '/src/julep-v2[dotctx,mcp,server,store,temporal,wasm]' \
    && rm -rf /src/julep-v2
RUN python -c \
    "import julep.execution.bundle_worker; from julep.execution.bundle_worker import make_context"
ENV WORKER_CONTEXT_FACTORY=julep.execution.bundle_worker:make_context \
    WORKER_HEALTH_PORT=8080
ENTRYPOINT ["julep", "worker"]
```
(`tooling/runtime-image/Dockerfile:1149-1170`)

- What it is: a flow-agnostic `julep worker` runtime built once at framework cadence, containing the framework with `temporal`, `store`, `wasm` extras plus `uv` for the opt-in native tier (`tooling/runtime-image/README.md:1181-1186`).
- What it is not: not a per-flow image; bakes in no flow code, custom pures, examples, or deployment modules; never rebuilt to publish a new flow (`tooling/runtime-image/README.md:1188-1192`).
- Build context shape: an archived repo copy under `julep-v2/` next to the Dockerfile, installed then deleted so the final image keeps only the framework (`tooling/runtime-image/README.md:1199-1220`).
- Image presets vs operator-provided env:

| Env var | Role |
|---|---|
| `WORKER_CONTEXT_FACTORY` | Preset to `julep.execution.bundle_worker:make_context` (`tooling/runtime-image/Dockerfile:1167`) |
| `WORKER_HEALTH_PORT` | Preset to `8080` (`tooling/runtime-image/Dockerfile:1168`) |
| `TEMPORAL_ADDRESS` / `TEMPORAL_TASK_QUEUE` / `TEMPORAL_NAMESPACE` / `TEMPORAL_TLS` | Operator provides (`tooling/runtime-image/README.md:1229-1234`) |
| `WORKER_GRACEFUL_SHUTDOWN_S` / `WORKER_MAX_CONCURRENT_ACTIVITIES` / `WORKER_MAX_CONCURRENT_WORKFLOW_TASKS` | Operator provides (`tooling/runtime-image/README.md:1235-1237`) |
| `JULEP_ARTIFACT_STORE_URL` / `JULEP_BUNDLES` / `JULEP_BUNDLE_ALLOWED_SIGNERS` | Bundle resolution + trust (`tooling/runtime-image/README.md:1238-1240`) |
| `JULEP_PURE_NATIVE_DEPS` | Comma-separated pure names granted the uv-managed native venv tier; empty/unset = wasm-only (`tooling/runtime-image/README.md:1243-1245`) |

- Execution tiers: bundle-sourced pures default to the wasmtime sandbox via the `wasm` extra; the native tier is opt-in per pure and builds a per-pure uv venv at bundle-resolution time (`tooling/runtime-image/README.md:1250-1255`). The entrypoint exposes `GET /healthz` and `GET /readyz` and drains gracefully on SIGTERM (`tooling/runtime-image/README.md:1247-1248`).
- `tooling/k3d-cad-demo/Dockerfile:1-4` is a pointer only: the canonical Dockerfile lives at `tooling/runtime-image/Dockerfile` and `up.sh` builds from it so the demo cannot drift (`tooling/k3d-cad-demo/Dockerfile:1-4`).

## eks-cad-demo (generic worker on EKS)
`publish.py` writes the signed bundle (manifest + `flowJson` + pure source + detached signature) into S3 and prints/saves the worker env (`tooling/eks-cad-demo/publish.py:9-21`):

```python
DEMO_SEED = _env.get(_env.JULEP_BUNDLE_SIGNING_KEY, "c0de" * 16)
store = artifact_store_from_url(store_url)
deployment = grade_scores_flow.build()
rec = deployment.publish(store, signing_key=DEMO_SEED)
env = {
    "JULEP_ARTIFACT_STORE_URL": store_url,
    _env.JULEP_BUNDLES: f"{rec['bundleHash']}:{rec['signatureDigest']}",
    _env.JULEP_BUNDLE_ALLOWED_SIGNERS: _public_key(DEMO_SEED),
    "publishedArtifactHash": rec["publishedArtifactHash"],
    "pures": sorted(deployment.artifact_components["pureSourceHashes"]),
}
```
(`tooling/eks-cad-demo/publish.py:47-77`)

- Run form: `JULEP_ARTIFACT_STORE_URL=s3://bucket/prefix ENV_OUT=/tmp/eks-cad-env.json uv run --extra dev --extra store python tooling/eks-cad-demo/publish.py`; requires AWS creds plus the `[store]` extra for boto3 and ed25519 signing (`tooling/eks-cad-demo/publish.py:9-15`). `DEMO_SEED` is a fixed reproducible ed25519 seed, not a secret (`tooling/eks-cad-demo/publish.py:45-46`).
- `worker.yaml` is a generic worker Deployment (`replicas: 0`, KEDA-owned) whose image holds no flow code; the grade-scores flow plus three custom pures arrive as the signed S3 bundle read at startup and verified against `JULEP_BUNDLE_ALLOWED_SIGNERS`, then run in the P3 wasm sandbox (`tooling/eks-cad-demo/worker.yaml:92-98`). `up.sh`-style substitution fills `__IMAGE__` / `__STORE_URL__` / `__JULEP_BUNDLES__` / `__SIGNER__` (`tooling/eks-cad-demo/worker.yaml:100`).
- Env block: `TEMPORAL_ADDRESS=temporal-frontend.temporal.svc.cluster.local:7233`, `TEMPORAL_TASK_QUEUE=julep-cad-demo`, `WORKER_GRACEFUL_SHUTDOWN_S=20`, S3 creds from the `aws-artifacts-creds` secret, optional commented-out `JULEP_PURE_NATIVE_DEPS` grant (off by default = wasm-only) (`tooling/eks-cad-demo/worker.yaml:122-147`).
- Probes/resources: `startupProbe` with `failureThreshold: 40` (~200s grace) covers the cold env-component compile that otherwise blocks the asyncio health loop; requests `{cpu: 400m, memory: 768Mi}`, limits `{cpu: "1700m", memory: 2500Mi}` (`tooling/eks-cad-demo/worker.yaml:150-171`).
- Autoscaling: KEDA `ScaledObject` (`minReplicaCount: 0`, `maxReplicaCount: 4`, `pollingInterval: 5`, `cooldownPeriod: 30`) with a `temporal` trigger on `taskQueue: julep-cad-demo`, `queueTypes: "workflow,activity"`, `targetQueueSize: "1"`, `activationTargetQueueSize: "0"` (`tooling/eks-cad-demo/worker.yaml:173-193`).

## k3d-cad-demo (generic worker on k3d)
Proves the headline: author a new flow, publish it, run it on k3d with zero docker in the per-flow loop (`tooling/k3d-cad-demo/README.md:209-214`):

- `examples/grade_scores_flow.py` is a deterministic batch flow of three custom pures (`normalize_record`, `grade_one`, `tally_grades`) plus `each` — no reasoners, tools, or API keys (`tooling/k3d-cad-demo/README.md:219-223`).
- `publish.py` publishes the signed bundle into `$JULEP_ARTIFACT_STORE_DIR`, bind-mounted at `/artifacts`, and emits `JULEP_BUNDLES` (`<bundleHash>:<signatureDigest>`) plus the signer public key (`tooling/k3d-cad-demo/publish.py:349-359`); defaults to `/tmp/julep-cad-artifacts` and uses `LocalDirArtifactStore` (`tooling/k3d-cad-demo/publish.py:397-402`).
- Worker runs stock `julep worker` with `WORKER_CONTEXT_FACTORY=julep.execution.bundle_worker:make_context`, resolves and fail-closed-verifies `JULEP_BUNDLES` against `JULEP_BUNDLE_ALLOWED_SIGNERS` before accepting tasks (`tooling/k3d-cad-demo/README.md:227-231`). Proof invariant: `find / -name grade_scores_flow*` returns nothing and `import grade_scores_flow` fails inside the pod; pures arrive solely via the bundle (`tooling/k3d-cad-demo/README.md:235-237`).
- `drive.py` (driver holds the flow code) submits via `deployment.run(client, session_id=..., input=SCORES, task_queue="julep-cad-demo")` on `TEMPORAL_ADDRESS` (default `localhost:7233`); the pod result is byte-identical to the local dry run (`tooling/k3d-cad-demo/drive.py:296-339`).
- `up.sh` five steps: host Temporal dev server, k3d cluster with `$JULEP_ARTIFACT_STORE_DIR:/artifacts@all` volume, generic image built once from `tooling/runtime-image/Dockerfile` via `git archive` + `docker build` + `k3d image import`, bundle publish, worker deploy with `sed` substitution of `__JULEP_BUNDLES__`/`__SIGNER__` and rollout wait; re-runs are idempotent (`tooling/k3d-cad-demo/up.sh:427-497`).
- `worker.yaml` (`replicas: 1`): `image: julep-worker:cad-demo`, `imagePullPolicy: Never`, `TEMPORAL_ADDRESS=host.k3d.internal:7233`, `JULEP_ARTIFACT_STORE_URL=file:///artifacts` with a read-only `hostPath` mount at `/artifacts`, liveness `/healthz` + readiness `/readyz` (`tooling/k3d-cad-demo/worker.yaml:553-616`).
- Optional `worker-keda.yaml` hands replica control to KEDA's temporal scaler (0 → N on backlog, back to 0 idle; each cold start re-resolves the bundle); on k3d scale-to-zero works but scale-from-zero needs a Temporal frontend ≥ ~1.24 exposing backlog stats, which the local `1.22.x` dev server lacks (`tooling/k3d-cad-demo/README.md:256-264`, `tooling/k3d-cad-demo/worker-keda.yaml:513-527`).
- Security model: content-addressed signed bundles with hash + signature verification (fail closed); bundle pures run in the P3 wasmtime sandbox so resolution is ungated (old P2 `JULEP_BUNDLE_NATIVE_EXEC=1` flag gone); `wasm` extra required in the image; P4 native tier opt-in via `JULEP_PURE_NATIVE_DEPS` (`tooling/k3d-cad-demo/README.md:266-279`).
- Shipping a different flow: point `publish.py` at another deployment, re-publish, patch `JULEP_BUNDLES` + `JULEP_BUNDLE_ALLOWED_SIGNERS`; the image never changes (`tooling/k3d-cad-demo/README.md:250-254`). Cleanup deletes the `julep-cad-demo` cluster and kills the dev server (`tooling/k3d-cad-demo/README.md:284-290`).

## k3d-flow-demo (per-flow image, episode summary)
Older non-generic demo whose image bakes in flow code (`tooling/k3d-flow-demo/Dockerfile:1-10`):

```dockerfile
FROM python:3.12-slim
COPY julep-v2 /src/julep-v2
RUN pip install --no-cache-dir '/src/julep-v2[temporal,http,providers]' 'any-llm-sdk[anthropic]'
COPY episode_summary_flow.py /app/episode_summary_flow.py
COPY flow_worker.py /app/flow_worker.py
ENV PYTHONPATH=/app \
    WORKER_CONTEXT_FACTORY=flow_worker:make_context \
    WORKER_HEALTH_PORT=8080
ENTRYPOINT ["julep", "worker"]
```
(`tooling/k3d-flow-demo/Dockerfile:621-629`)

- `flow_worker.py` runs in-pod: imports the example as a flat module, serves native tools as an in-pod HTTP microservice on `127.0.0.1:8799` via `POST {"input": v}` (callTool contract), and wires the real any-llm caller — same pattern as `llm_weather_agent.py` (`tooling/k3d-flow-demo/flow_worker.py:681-744`). `make_context()` returns `WorkerContext(tool_urls=..., llm=make_llm_caller(), capabilities=...)` (`tooling/k3d-flow-demo/flow_worker.py:734-744`).
- `drive_flow.py` starts the episode-summary flow with `deployment.run(client, session_id=..., input=EPISODE_BATCH, task_queue="julep-flow-demo")`; `TEMPORAL_ADDRESS` defaults to `localhost:7233` or a port-forward of the EKS temporal-frontend (`tooling/k3d-flow-demo/drive_flow.py:636-671`).
- `worker.yaml` Deployment `julep-flow-worker` (`replicas: 1`, `image: julep-worker:flow-demo`, `imagePullPolicy: Never`) polls `host.k3d.internal:7233` on `julep-flow-demo` with `ANTHROPIC_API_KEY` from the `llm-keys` secret and `/healthz` + `/readyz` probes (`tooling/k3d-flow-demo/worker.yaml:749-786`).

## k3d-llm-demo (per-flow images, weather agent + session demo)
Two per-flow Dockerfiles bake example modules into the image (`tooling/k3d-llm-demo/Dockerfile:1-9`, `tooling/k3d-llm-demo/Dockerfile.session:1-10`):

```dockerfile
FROM python:3.12-slim
COPY julep-v2 /src/julep-v2
RUN pip install --no-cache-dir '/src/julep-v2[temporal,http,providers,store]' 'any-llm-sdk[anthropic,openai]'
COPY llm_weather_agent.py /app/llm_weather_agent.py
ENV PYTHONPATH=/app \
    WORKER_CONTEXT_FACTORY=llm_weather_agent:make_context \
    WORKER_HEALTH_PORT=8080
ENTRYPOINT ["julep", "worker"]
```
(`tooling/k3d-llm-demo/Dockerfile:790-798`)

- `llm_weather_agent.py` is the shared Phase 4 agent definition imported by both worker pods (main `julep` queue + `phase4-lane-b`) and host drivers so registries line up by name (`tooling/k3d-llm-demo/llm_weather_agent.py:856-873`). It exercises prompt caching (`Reasoner(..., model="anthropic:claude-sonnet-5", system=MANUAL, prompt_cache="1h", max_tokens=1024)`) and lane routing (`SUBFLOWS["phase4_report"]` pure child flow routed via `SubContract.queue` to `LANE_B = "phase4-lane-b"`) (`tooling/k3d-llm-demo/llm_weather_agent.py:897-900`, `tooling/k3d-llm-demo/llm_weather_agent.py:939-945`, `tooling/k3d-llm-demo/llm_weather_agent.py:985-1000`).
- Tools `get_weather(city, units="celsius")` and `to_fahrenheit(celsius, ndigits=1)` use multi-param signatures to derive a real object `input_schema` for native tool-calling providers; the `Agent` uses `budget_cost=30.0`, `max_rounds=8`, `native_tools=True` (`tooling/k3d-llm-demo/llm_weather_agent.py:948-977`).
- `make_context()` starts the in-pod tool server on port `8799` and returns `WorkerContext` with `tool_urls`, real any-llm caller, `capabilities`, provider `toolDefs` for `resolveAgentSpec`, and `subflows=SUBFLOWS` (`tooling/k3d-llm-demo/llm_weather_agent.py:1033-1049`).
- `drive_llm.py` runs `AGENT.deploy(client, session_id=..., input=QUESTION)` with `QUESTION = "What is the weather in Tokyo right now, in Fahrenheit?"` and prints status, cost, output, and trace (`tooling/k3d-llm-demo/llm_weather_agent.py:898`, `tooling/k3d-llm-demo/drive_llm.py:836-846`).
- `session_demo_worker.py` imports `examples/session_demo.py` so the worker registers byte-identical reasoner + pure source (content-addressed identity; drift rejected by `verifyPures`) and returns `WorkerContext(session_store=InMemorySessionStore(empty_value=[]), llm=make_llm_caller())`; single-replica `InMemorySessionStore` is process-local so the Deployment is pinned to `replicas=1` (`tooling/k3d-llm-demo/session_demo_worker.py:1055-1089`).
- `worker.yaml` Deployment `julep-llm-worker` (`replicas: 1`, `image: julep-worker:llm-demo`) polls `host.k3d.internal:7233` on queue `julep` with `ANTHROPIC_API_KEY` from `llm-keys` (`tooling/k3d-llm-demo/worker.yaml:1095-1131`).

## sandbox-k8s (k3s + KEDA sandbox harness)
Runs the `deploy/kubernetes` stack (k3s, KEDA `temporal` scaler, Temporal dev server, `julep worker` container) inside a Claude Code sandbox VM for live autoscaling tests; verified 2026-06 with a 12-workflow burst scaling 0 → 4 and back to 0 (`tooling/sandbox-k8s/README.md:1288-1295`):

```bash
sudo bash tooling/sandbox-k8s/setup.sh
export KUBECONFIG=/etc/rancher/k3s/k3s.yaml
python3 tooling/sandbox-k8s/drive.py 12   # burst; watch `kubectl get deploy julep-worker -w`
```
(`tooling/sandbox-k8s/README.md:1297-1301`)

- Sandbox-only: edits `/etc/docker/daemon.json`, assumes a disposable root VM; elsewhere the docs guide applies without these workarounds (`tooling/sandbox-k8s/README.md:1303-1305`).
- Workaround table (`tooling/sandbox-k8s/README.md:1312-1318`):

| Symptom | Cause | Workaround |
|---|---|---|
| Pod sandbox `runc create failed` on `oom_score_adj` | Kernel forbids lowering `oom_score_adj`; kubelet hardcodes `-998` | `runc-noadj` wrapper clamping negative `oomScoreAdj` to 0 as docker `default-runtime` |
| k3d/kind nodes never run pods | `/sys/fs/cgroup` is bare tmpfs with no controllers | Run `k3s server --docker` on host, no docker-in-docker |
| `pip install` fails `CERTIFICATE_VERIFY_FAILED` | TLS-intercepting proxy CA untrusted | `Dockerfile` copies host CA bundle, sets `PIP_CERT`/`SSL_CERT_FILE` |
| Registry pulls fail `x509: unknown authority` | Same proxy CA inside node containerd | Moot on `k3s --docker` (host dockerd already trusts it) |

- Files: `setup.sh` (full sequence), `runc-noadj` (OCI wrapper, the only file with life outside the demo), `Dockerfile`/`demo_worker.py`, `worker.yaml`, `drive.py` (`tooling/sandbox-k8s/README.md:1325-1338`).
- `Dockerfile` trusts the proxy CA (`COPY ca-bundle.crt`, `PIP_CERT`/`SSL_CERT_FILE`), installs `'/src/julep-v2[temporal]'`, copies `demo_worker.py`, sets `WORKER_CONTEXT_FACTORY=demo_worker:make_context` (`tooling/sandbox-k8s/Dockerfile:1271-1283`). This Dockerfile is a separate non-generic P3 demo, out of scope for the generic runtime image (`tooling/runtime-image/README.md:1263-1265`).
- `demo_worker.py` builds `WorkerContext(mcp_call=_mcp)` where `_mcp` sleeps 1s so bursts produce a visible backlog; `inc` returns `value + 1` (`tooling/sandbox-k8s/demo_worker.py:1344-1363`).
- `drive.py` freezes `call(mcp("srv", "inc"))`, starts N workflows (default 12) on queue `julep` via `start_flow`, awaits results, and asserts `results == [i+1 for i in range(N)]` (`tooling/sandbox-k8s/README.md:1337-1338`, `tooling/sandbox-k8s/drive.py:1389-1406`).
- `runc-noadj` parses `--bundle`/`-b`, clamps negative `process.oomScoreAdj` to 0 in `config.json`, then `exec /usr/bin/runc "$@"` (`tooling/sandbox-k8s/runc-noadj:1412-1438`).
- `setup.sh` requires root, installs the runc wrapper into dockerd, downloads kubectl/k3s/helm/temporal binaries, starts the dev server (pods reach it at `10.42.0.1`), starts `k3s server --docker`, installs KEDA ≥ 2.17, builds `julep-worker:demo` from a `git archive` checkout, and applies `worker.yaml` (`tooling/sandbox-k8s/setup.sh:1456-1530`).
- `worker.yaml` Deployment `julep-worker` (`replicas: 0`, KEDA-owned) uses `TEMPORAL_ADDRESS=10.42.0.1:7233`, `WORKER_MAX_CONCURRENT_ACTIVITIES=4`, with commented-out `JULEP_ARTIFACT_STORE_URL`/`JULEP_BUNDLES`/`JULEP_BUNDLE_ALLOWED_SIGNERS`/`JULEP_PURE_NATIVE_DEPS` bundle block, plus a `ScaledObject` (`maxReplicaCount: 4`, `targetQueueSize: "2"`) (`tooling/sandbox-k8s/worker.yaml:1536-1606`).

**Covers:** `tooling/eks-cad-demo/publish.py`, `tooling/eks-cad-demo/worker.yaml`, `tooling/k3d-cad-demo/Dockerfile`, `tooling/k3d-cad-demo/README.md`, `tooling/k3d-cad-demo/drive.py`, `tooling/k3d-cad-demo/publish.py`, `tooling/k3d-cad-demo/up.sh`, `tooling/k3d-cad-demo/worker-keda.yaml`, `tooling/k3d-cad-demo/worker.yaml`, `tooling/k3d-flow-demo/Dockerfile`, `tooling/k3d-flow-demo/drive_flow.py`, `tooling/k3d-flow-demo/flow_worker.py`, `tooling/k3d-flow-demo/worker.yaml`, `tooling/k3d-llm-demo/Dockerfile`, `tooling/k3d-llm-demo/Dockerfile.session`, `tooling/k3d-llm-demo/drive_llm.py`, `tooling/k3d-llm-demo/llm_weather_agent.py`, `tooling/k3d-llm-demo/session_demo_worker.py`, `tooling/k3d-llm-demo/worker.yaml`, `tooling/runtime-image/Dockerfile`, `tooling/runtime-image/README.md`, `tooling/sandbox-k8s/Dockerfile`, `tooling/sandbox-k8s/README.md`, `tooling/sandbox-k8s/demo_worker.py`, `tooling/sandbox-k8s/drive.py`, `tooling/sandbox-k8s/runc-noadj`, `tooling/sandbox-k8s/setup.sh`, `tooling/sandbox-k8s/worker.yaml`
