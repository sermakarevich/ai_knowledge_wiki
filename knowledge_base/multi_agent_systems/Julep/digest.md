> [[index|Wiki]] | [[summary|Summary]]

# julep-ai/julep — Digest

## 1. [[wiki/01-overview|Overview]]

**In one sentence:** Julep builds agents as composable, durable dataflows that crash and resume, retry safely, and explain every step (01-overview.md:9).

- Julep models agents as composable, durable dataflows instead of ad-hoc loops, with crash-and-resume, safe retries, per-step explanation via a derived projection, and denial of unallowed tool calls (01-overview.md:11).
- The primary authoring surface is define-by-construction `@flow`, where Python names graph steps and registered tools, pures, reasoners, branches, fan-out, retries, and timeouts compile to a frozen wire-format IR (01-overview.md:11).
- The pure core stays dependency-free while the Temporal layer is optional (01-overview.md:11).
- `@flow` runs once at definition time with data handles, appending graph steps via registered tools/pures, `think(...)`, `cond(...)`, `switch(...)`, `each(...)`, `reschedule(...)`, with `|` merging records and `h["key"]` plucking fields (01-overview.md:86).
- `deploy(..., tools=..., reasoners=...)` freezes the tool and reasoner surface and `dry_run(...)` executes locally with in-memory tools and deterministic fake reasoners (01-overview.md:86).
- The developer CLI `julep` manages a whole module of agents, discovering every `@flow`/`Agent(...)` as nodes in a cross-agent graph with one selection grammar across verbs (01-overview.md:116).
- Production MCP safety uses a write-only operator vault with encryption at rest, short-lived per-run `secret://name` header references, and worker-side preflight against the frozen transitively reachable tool surface defaulting to exact `pin` comparison (01-overview.md:97-104).

## 2. [[wiki/02-julep-core|Julep Core]]

**In one sentence:** The `julep/` package authors flows with a combinator DSL, freezes them to content-hashed IR, and runs them durably on Temporal/DBOS/local backends behind capability and race-admission gates (07-julep.md:9-26).

- Flows are written with combinators `seq`, `par`, `each`, `alt`, `iter_up_to`, `stage`, `app` plus derived `race`/`hedge`/`quorum`/`map_reduce`, with shape inferred on the Pipeline < Dataflow < Branching < Feedback < Staged < Agent lattice (07-julep.md:9-16).
- `deploy` freezes every tool to a content hash, validates well-formedness, enforces capabilities, and admits races before a flow can run; `freeze` and `validate` are exposed for finer control (07-julep.md:16-18).
- Execution is durable on Temporal with the control plane walking frozen IR in a workflow, Reasoners and Tools as activities, Sub as a child workflow behind a Joined firewall, and Agent as a bounded controller loop with budget guard and continue-as-new (07-julep.md:20-23).
- The authoring/compile path works with no Temporal install and `HAVE_TEMPORAL` reports runtime availability, while `HAVE_DBOS` reports the DBOS backend (07-julep.md:23-25) (07-julep.md:13093-13094).
- Native tools are declared with `@tool(effect, idempotent, name)` and pure maps with `@pure(name)`, both lowering to IR `call(native(name))` / `dsl.arr(name)` rather than inline closures (07-julep.md:992-1007) (07-julep.md:26737-26738).
- The Agent loop accepts only a closed decision vocabulary (`finish`, `escalate`, call one granted tool, invoke one pre-registered sub-flow) mapped by `interpret_reasoner_reply`, with per-round cost charging and `over_budget` stop (07-julep.md:1027-1042) (07-julep.md:1164-1172).
- MCP tool hints are untrusted so annotation-to-contract mapping collapses to `write`/`none` unless explicitly hinted read-only/idempotent, and the manifest is keyed by content hash re-checked at replay (07-julep.md:8452-8459).

## 3. [[wiki/03-examples|examples]]

**In one sentence:** Runnable `@flow` / `Agent` cookbook demonstrating batch, approval-gated, MCP-frozen, and provider-backed usage patterns with keyless dry-runs.

- `examples/` holds 34 source files rooted by `examples/__init__.py:1` (`"""Runnable examples for julep."""`) covering flows, agents, dotctx packages, and harnesses (05-examples.md:6-10).
- `cluster_labeling_flow.py` ports `apps/memory-api/mcp_memory_server/workflows/cluster_labeling.py` as a snapshot-read → bounded `each(..., max_parallel=3)` → compare-and-swap `write_label_snapshot` with `retries=` pipeline over `STORE_BATCH = ["store-clean", "store-stale", "store-missing"]` (examples/cluster_labeling_flow.py:15-22, examples/cluster_labeling_flow.py:74).
- Episode flows (`episode_summarizer/flow.py`, `episode_summary_flow.py`) read episodes via frozen MCP listings (`snapshot_from_listings`, `mcp_listings()`), branch on `episode_found` via `cond`, and fan out with `each(..., max_parallel=2, reducer=tally_statuses)` (examples/episode_summarizer/flow.py:1547-1583, examples/episode_summary_flow.py:2653-2665).
- Pure-only code-as-data demos (`grade_scores_flow.py`, `native_extract_flow.py`, `regex_extract_flow.py`) use no reasoners/tools, only custom `@pure` plus `each` with reducers (`tally_grades`, `merge_summaries`, `merge_extractions`) and `deploy(batch, tools=[])` (examples/grade_scores_flow.py:2825-2832, examples/grade_scores_flow.py:2910-2911, examples/native_extract_flow.py:3155-3156, examples/regex_extract_flow.py:3624-3625).
- `Agent`-facade cookbook (`research_assistant.py`, `support_triage.py`, `cma_managed_agent.py`, `multi_provider_agent.py`, `temporal_durable_agent.py`) contrasts keyless scripted loops (`budget_cost=8.0`), live CMA (`run_on_cma`), any-llm multi-provider (`make_local_reasoner`), and durable Temporal `AgentWorkflow` runs (examples/research_assistant.py:3695-3707, examples/cma_managed_agent.py:436-449, examples/multi_provider_agent.py:2975-2980, examples/temporal_durable_agent.py:4265-4283).
- dotctx packages (`dotctx/ticket_triage/`, `dotctx/issue_dedup/`) describe one model call via `settings.yaml` + `system.md`/`prompt.j2` + schema, loaded by `load_dotctx` / `load_rich_dotctx` and lowered by `reasoner_to_flow` to Pipeline/Feedback/Agent shapes (examples/dotctx_triage.py:777-782, examples/dotctx_triage.py:827-835, examples/dotctx_issue_dedup.py:704-720).
- `email_approval.py` enforces reversibility as `seq(call("draft_email"), human_gate(prompt="Approve outbound email?"), call("send_email"))` with `send_email` declared `effect: dangerous`, `idempotency: none`, `approval: required` behind `HUMAN_GATE_TOOL` (examples/email_approval.py:1282-1285, examples/email_approval.py:1271-1276).

## 4. [[wiki/04-docs-site|Docs Site]]

**In one sentence:** The `docs-site/` directory is a Fumadocs/Next.js static-export documentation site whose app shell renders `content/docs/` MDX collections, including the CLI guide, control-plane guide, and deployment references.

- The site is a static-export Next.js app (`output: 'export'`) wired through `createMDX()`, with `HomeLayout`/`DocsLayout` shells and a statically cached Orama search index (`docs-site/next.config.mjs:14`, `docs-site/app/api/search/route.ts:72`).
- The docs page route resolves slugs via `source.getPage(params.slug)`, renders `DocsTitle`/`DocsDescription`/`DocsBody`, and builds an "Edit on GitHub" link from `NEXT_PUBLIC_GITHUB_REPO` / `NEXT_PUBLIC_GITHUB_BRANCH` (`docs-site/app/docs/[[...slug]]/page.tsx:90`, `docs-site/app/docs/[[...slug]]/page.tsx:95`).
- Content is organized as Fumadocs collections under `content/docs/` with `meta.json` page lists per section (`concepts`, `deploy`, `guides`, `reference`, `start`, `internals`, `development`) (`docs-site/content/docs/deploy/meta.json:2078`, `docs-site/content/docs/guides/meta.json:4324`).
- The CLI guide documents module discovery (AST scan vs subprocess resolve), the `julep ls/show/graph/run/lint/test/trace/doctor/deploy/plan/apply` command table, and the `triage` / `tag:` / `path:` / `state:` / `result:` selection grammar with `+`/`@` graph operators (`docs-site/content/docs/guides/using-the-cli.md:4823`, `docs-site/content/docs/guides/using-the-cli.md:4887`, `docs-site/content/docs/guides/using-the-cli.md:4919`).
- The control-plane guide documents `julep serve api`, the `JULEP_API_KEYS` / `JULEP_EXECUTION_STORE_DSN` / `JULEP_ARTIFACT_STORE_URL` / `TEMPORAL_*` server table, bearer-auth ownership rules, and the operator secret-vault routes (`docs-site/content/docs/deploy/control-plane.md:854`, `docs-site/content/docs/deploy/control-plane.md:873`, `docs-site/content/docs/deploy/control-plane.md:1005`).
- Deployment references cover Temporal workers/activities/workflows, Kubernetes entrypoint/KEDA autoscaling, DBOS-on-Postgres, embedded in-process execution, local modes, operations runbooks, and the WASM pure-execution tier (`docs-site/content/docs/deploy/temporal.md:2493`, `docs-site/content/docs/deploy/kubernetes.md:1508`, `docs-site/content/docs/deploy/dbos.md:1078`).
- Site configuration pins Fumadocs/Next/React versions, Tailwind/PostCSS styling, `loader({ baseUrl: '/docs' })` sourcing, and a `fallbackLanguage: 'text'` Shiki fallback for unbundled fence languages (`docs-site/package.json:9243`, `docs-site/lib/source.ts:9185`, `docs-site/source.config.ts:9297`).

## 5. [[wiki/05-docs|Docs]]

**In one sentence:** The `docs/` tree is the in-repo design and operations record backing the documentation site: observability/redaction rules, the WASM-tier runbook, dated implementation plans, one RFC, superpowers plans/specs, and the hard-cutover rename inventory (03-docs.md:1-5).

- `docs/observability.md` defines two derived observability planes (projection per-run blueprint view in `julep/projection.py`, trajectory cross-run causal history in `julep/trajectory.py`) plus fail-closed secret redaction configured via `JULEP_REDACTION` or `[tool.julep.redaction]` with env winning (03-docs.md:9-29).
- `docs/ops/wasm-tier-runbook.md` runs signed dependency-free Python pures in a fresh Wasmtime CPython component instance per call with JSON-only I/O, 4 MiB request/response caps, 256 KiB bundled-source cap, and rollback via `JULEP_WASM_ENABLED=0` without auto-retrying failed WASM calls natively (03-docs.md:54-96).
- `docs/plans/` holds dated step-by-step implementation plans (agent-loop-as-turn, prompt renderers, DBOS backend + flow runtime, code-as-data distribution, cross-run reasoner batching, the DX workstreams WS1–WS5, three mem-mcp adoption phases plus a review, `ca eval` mem-mcp parity, and the Julep system review), each written as checkbox tasks with exact file/line targets and pytest/mypy/ruff gates (03-docs.md:99-3709).
- `docs/rfcs/2026-07-22-secret-vault-and-mcp-surface.md` proposes a Postgres-backed write-only operator secret vault with whole-string `secret://<name>` references resolved only at the injection boundary, caller-supplied per-run MCP header secrets, and default-`pin` frozen MCP surface checks (03-docs.md:3814-4009).
- `docs/superpowers/plans/` adds five large build plans (Langfuse OTLP export, `ca` CLI v1, `ca` CLI v1.5 deploy outer loop, the Julep v3 rename and cutover, dotctx skills) and `docs/superpowers/specs/` adds five design specs (CLI design, Langfuse design, upgradeable sessions, docs-site consolidation, v3 rename design) (03-docs.md:4013-5951).
- `docs/rename-inventory.md` is the CI-enforced source of truth for the hard cutover, mapping retired `ca`/`composable_*` names to `julep` names with `token` (identifier-boundary) versus `prefix` match kinds (03-docs.md:3711-3811).
- Most plan/RFC/spec bodies in this chunk are truncated by the extractor, so only the visible portions are summarized below rather than the full documents (03-docs.md:413).

## 6. [[wiki/06-tests|Tests]]

**In one sentence:** The `tests/` tree is the conformance and regression harness for the `@flow` DSL, CLI, server control plane, and durable runtimes, split into no-dependency unit/invariant suites plus gated Temporal/DBOS/provider-backed e2e matrices.

- The suite holds 312 source files rooted at `tests/`, with top-level `test_*.py`, plus `tests/cli/`, `tests/invariants/`, `tests/server/`, `tests/replay/`, `tests/golden/`, `tests/execution/`, and `tests/fixtures/` subtrees (tests/conftest.py:1, tests/cli/conftest.py:96-101).
- A process-global `DEFAULT_REGISTRY` hygiene fixture makes the suite order-independent by snapshotting and restoring `reasoners`, `pures`, `renderers`, `renderer_declarations`, `skills`, `tool_expectations`, `scoped_tool_fallbacks`, `agent_specs` around every test (tests/conftest.py:6272-6294).
- CLI tests build hermetic repos from a `sample_module` fixture holding `triage`/`escalate` `@flow`s plus an `Agent("reply", tools=[lookup], name="support_bot")` and a `[tool.julep]` pyproject with `src = ["pkg"]` (tests/cli/conftest.py:101-133).
- Docs are executable: `tests/_docs_runner.py` extracts ````python` fenced blocks with `<!-- julep:doctest skip|expect-output|raises=Exc -->` pragmas, and `test_docs_executable.py` runs each block in a keyless subprocess against `docs-site/content/docs/start` and `cheatsheet.md` (tests/_docs_runner.py:15-18, tests/test_docs_executable.py:28017-28047).
- Wire-format compatibility is pinned by the `tests/golden/` corpus (`flowJson`, `manifestJson`, `validateDiagnostics`, `shapes`, `snapshot` hashes in `golden_hashes.json`) regenerated only via `python -m tests.golden.regenerate --update` (tests/golden/README.md:8021-8036, tests/golden/test_golden.py:9057-9063).
- Temporal determinism is pinned by a committed replay corpus (`flow_par_each_sub`, `session_multi_turn`, `session_store`, `agent_loop`, `debounce`, `batch_collector`, `batch_poll`) regenerated only with `uv run python tests/replay/record_histories.py`, where a replay failure is treated as evidence of a nondeterministic workflow change (tests/replay/record_histories.py:15640-15716).
- Runtime coverage is a matrix: most suites run with `asyncio.run` and fakes (`FakeTemporalGateway`, `FakeCMASession`, `InMemoryExecutionStore`, `LocalDirArtifactStore`), while `test_e2e_temporal.py` needs `temporalio`, `test_e2e_dbos.py` needs `HAVE_DBOS` plus `DBOS_TEST_DATABASE_URL`, `test_dev_up.py` skips without `HAVE_TEMPORAL`, and `test_local_no_temporal.py` proves local preflight works with `temporalio` blocked (tests/server/conftest.py:16077-16116, tests/test_e2e_temporal.py:30458-30460, tests/test_e2e_dbos.py:29892-29897, tests/cli/test_dev_up.py:1571-1574, tests/server/test_local_no_temporal.py:17458-17490).

## 7. [[wiki/07-infra|Infra]]

**In one sentence:** Infra packages the Temporal worker Helm chart with KEDA autoscaling plus the Terraform EKS/RDS/KMS/S3 platform and ingress that runs it.

- Helm chart `julep-worker` deploys a Temporal worker with KEDA Temporal autoscaling as `type: application` `version: 0.1.0` (`infra/helm/julep-worker/Chart.yaml:9-14`).
- The worker `Deployment` starts at `replicas: 0` with a 30s grace period and `/healthz`/`/readyz` probes, expecting KEDA to scale it (`infra/helm/julep-worker/templates/deployment.yaml:36,59,132-141`).
- The worker container is configured entirely by env (`WORKER_CONTEXT_FACTORY` required, `TEMPORAL_ADDRESS/NAMESPACE/TASK_QUEUE`, payload-codec keys, `ANTHROPIC_API_KEY`) plus `worker.environment`/`secretEnvironment` maps (`infra/helm/julep-worker/templates/deployment.yaml:68-128`).
- The `ScaledObject` scales the release on the lane's Temporal `taskQueue` with `queueTypes: workflow,activity` and `targetQueueSize`/`activationTargetQueueSize` (`infra/helm/julep-worker/templates/scaledobject.yaml:164-178`).
- A Helm-test `Job` runs `julep worker --smoke-test-seconds 3` against a derived `<taskQueue>-smoke` queue with 90s deadline and no retries (`infra/helm/julep-worker/templates/smoke-test.yaml:216-217,234-235,250`).
- The Terraform demo stack creates EKS Auto Mode, KMS-encrypted ECR/S3-CAS/RDS, KEDA and Temporal-on-RDS installs, and a Secrets Manager payload keyring, while `julep apply` reconciles one chart release per lane/immutable release (`infra/terraform/envs/demo/README.md:544-565`).
- Production network, RDS teardown, and payload rotation are guarded by checks: ≥2 AZ private subnets with no public IPs/IGW route, deletion-protection vs final-snapshot independence, and additive keyring rotation (`infra/terraform/envs/demo/main.tf:827-863`, `infra/terraform/envs/demo/README.md:633-652,730-738`).
- `infra/terraform/envs/demo/main.tf` was truncated in the source chunk at the `aws_db_instance.temporal` block, so resources after that point are not covered here (`chunks/06-infra.md:1168-1169`).

## 8. [[wiki/08-github-automation|.github]]

**In one sentence:** The `.github` component automates lint, typecheck, multi-matrix testing, docs deployment, and PyPI publishing for the `julep` distribution via three GitHub Actions workflows.

- The `CI` workflow runs on every `push` and `pull_request` with four jobs (`lint`, `bare-import`, `wheel-wasm`, `test`) (`.github/workflows/ci.yml:1-7`).
- The `lint` job pins Python `3.12`, runs `scripts/check_rename_inventory.py`, installs `.[dev]`, then runs `ruff check julep` and `mypy --no-incremental --cache-dir=/dev/null julep` (`.github/workflows/ci.yml:8-22`).
- The `bare-import` job installs only the base package (`pip install -e .`) and asserts `c.HAVE_TEMPORAL is False` to catch unconditional optional imports (`.github/workflows/ci.yml:36-38`).
- The `wheel-wasm` job builds a wheel with `uv build --wheel`, installs it with `wasmtime>=45,<46`, and asserts `WasmExecutor().run("double", source, 21, {}) == 42` from the installed wheel (`.github/workflows/ci.yml:48-62`).
- The `test` job uses a `temporal: ["off", "minimum", "on"]` matrix with `fail-fast: false`, installing `.[test-no-temporal]`, `.[dev]`, or `.[dev]` plus `temporalio==1.20.0`, then runs `pytest -q` (`.github/workflows/ci.yml:66-92`).
- The `Docs (GitHub Pages)` workflow builds only on `main` for `docs-site/**` changes or manual dispatch, using Node 20, `NEXT_PUBLIC_BASE_PATH`/`NEXT_PUBLIC_SITE_URL`, and a `build` → `deploy` job chain (`.github/workflows/docs-pages.yml:4-52`).
- The `Publish` workflow triggers on `v*` tags or `workflow_dispatch` with a `publish` boolean input, serializes releases with `concurrency: publish-pypi`, verifies tag-vs-`pyproject.toml` version, wheel contents, installability, and PyPI resolvability before/after `uv publish` (`.github/workflows/publish.yml:13-30`).

## 9. [[wiki/09-tooling|Tooling]]

**In one sentence:** `tooling/` holds the Kubernetes demo and worker-image scaffolding that proves the code-as-data model — a generic `julep worker` image built once plus `publish.py` / `drive*.py` / `up.sh` scripts that ship flows as signed artifact-store bundles instead of per-flow images.

- The canonical generic runtime image is defined once at `tooling/runtime-image/Dockerfile:1`, which holds no flow code and is never rebuilt per flow (`tooling/runtime-image/Dockerfile:6-8`).
- `tooling/eks-cad-demo/publish.py:62-69` publishes the `grade_scores_flow` deployment as a signed S3 artifact-store bundle via `deployment.publish(store, signing_key=DEMO_SEED)` and emits `JULEP_BUNDLES` plus the signer public key (`tooling/eks-cad-demo/publish.py:71-77`).
- `tooling/k3d-cad-demo/publish.py:397-405` does the same publish into a `LocalDirArtifactStore` directory bind-mounted at `/artifacts` in the k3d node (`tooling/k3d-cad-demo/publish.py:398-402`).
- `tooling/k3d-cad-demo/up.sh:427-435` brings the demo up end to end (Temporal dev server, k3d cluster with volume mount, generic image build/import, bundle publish, worker deploy) with zero docker in the per-flow loop (`tooling/k3d-cad-demo/README.md:11-14`).
- Both CAD worker manifests (`tooling/eks-cad-demo/worker.yaml:110`, `tooling/k3d-cad-demo/worker.yaml:565`) run the generic image with `JULEP_ARTIFACT_STORE_URL`, `JULEP_BUNDLES`, and `JULEP_BUNDLE_ALLOWED_SIGNERS`, verifying the bundle fail-closed at startup (`tooling/k3d-cad-demo/README.md:227-231`).
- The older per-flow demos under `tooling/k3d-flow-demo/Dockerfile:1-10` and `tooling/k3d-llm-demo/Dockerfile:1-9` bake example modules into the image with a per-demo `WORKER_CONTEXT_FACTORY`, unlike the generic bundle worker (`tooling/k3d-flow-demo/flow_worker.py:734-744`, `tooling/k3d-llm-demo/llm_weather_agent.py:1033-1049`).
- `tooling/sandbox-k8s/setup.sh:1442-1449` stands up k3s + KEDA + Temporal in a disposable sandbox VM to live-test the autoscaling path, working around locked-down sandbox kernels via the `runc-noadj` wrapper (`tooling/sandbox-k8s/README.md:1312-1318`).

## 10. [[wiki/10-scripts|Scripts]]

**In one sentence:** The `scripts/` directory holds repository maintenance and demo-lifecycle helpers — a Python rename-inventory guard plus bash wrappers that provision, run, and tear down the disposable EKS demo stack.

- `scripts/check_rename_inventory.py` rejects retired names from the Julep hard cutover by parsing a TSV inventory block delimited by `<!-- rename-inventory:start -->` / `<!-- rename-inventory:end -->` markers (`scripts/check_rename_inventory.py:21-22`).
- The guard compiles each `old` name into a regex with `prefix` or `token` match modes via `_compile_pattern` and sorts renames longest-first so longer names win overlap (`scripts/check_rename_inventory.py:112-118`).
- The guard scans a fixed target list (`julep`, `tests`, `scripts`, `docs`, `docs-site`, `.github`, `examples`, `infra`, `tooling`, plus root files) while excluding caches, `node_modules`, binary suffixes, and changelog paths (`scripts/check_rename_inventory.py:29-44`, `scripts/check_rename_inventory.py:168-184`).
- `scripts/eks-demo-network.sh` provides the shared `resolve_eks_demo_network()` helper that resolves `DEMO_AWS_REGION`, `DEMO_VPC_ID`, and `DEMO_SUBNET_IDS_JSON` from env, Terraform outputs, or default-VPC discovery (`scripts/eks-demo-network.sh:8-12`).
- `scripts/eks-demo-up.sh` and `scripts/eks-demo-down.sh` wrap `terraform init` plus `apply` / `destroy` in `infra/terraform/envs/demo` with a fixed set of `-var=` demo flags (`scripts/eks-demo-up.sh:13-25`, `scripts/eks-demo-down.sh:10-12`).
- `scripts/eks-demo-run.sh` connects to the demo cluster, port-forwards Temporal, and executes the `llm_weather_agent` durable run against real Anthropic reasoning and RDS-backed Temporal (`scripts/eks-demo-run.sh:23-60`).
- `scripts/temporal-ui.sh` and `scripts/eks-demo-clean-legacy.sh` handle out-of-band operations: SSM-tunneled access to the Temporal web UI, and deletion of legacy cluster/ECR/IAM demo resources (`scripts/temporal-ui.sh:1-7`, `scripts/eks-demo-clean-legacy.sh:4-9`).

## 11. [[wiki/11-spikes|Spikes]]

**In one sentence:** Throwaway spikes that exercise proposed authoring, distribution, and execution surfaces without becoming product code.

- `spikes/` is explicitly a throwaway authoring-surface exerciser, not product code (`spikes/__init__.py:1`).
- `spikes/cas_bundle/` proves a content-addressed bundle round trip: canonical-JSON manifest in CAS, `artifactHash` verification, and a fresh-subprocess worker that never imports the authoring flow (`spikes/cas_bundle/LEARNINGS.md:30`, `spikes/cas_bundle/worker_main.py:61`).
- `spikes/cas_bundle/bundle.py` defines the manifest join contract: `make_bundle_manifest(artifact_hash, artifact_components_digest, flow_digest, pures)` and `join_pure_runtime_refs(components, refs)` which is identity when refs are absent/empty (`spikes/cas_bundle/bundle.py:30`, `spikes/cas_bundle/bundle.py:63`).
- `spikes/cas_bundle/cas.py` implements a write-once local-directory SHA-256 blob store `LocalDirCas.put/get` with `CasIntegrityError` on mismatch and `digest[:2]/digest[2:4]/digest` layout (`spikes/cas_bundle/cas.py:15`, `spikes/cas_bundle/cas.py:22`).
- `spikes/flow_spike/` prototypes a define-by-construction `@flow` frontend with `Handle`, `Graph`, `FlowDef`, `BoundFlow`, and `each()` closure conversion plus env-threading `assign/pluck/merge` glue pures (`spikes/flow_spike/core.py:1634`, `spikes/flow_spike/core.py:1674`, `spikes/flow_spike/core.py:1732`).
- `spikes/wasm_pure/` proves a fresh-instance-per-call CPython-on-WASI pure executor meets the `<=10ms` p95 budget and that `--stub-wasi` trapping stubs deny clock/filesystem/network syscalls without host policy (`spikes/wasm_pure/LEARNINGS.md:199`, `spikes/wasm_pure/LEARNINGS.md:209`).
- `spikes/langfuse_otlp/spike.py` de-risks Langfuse OTLP ingestion with stable derived IDs `trace=hash(run_id)` / `span=hash(cid)` and a 45s verify loop over `GET /api/public/traces/{trace_hex}` (`spikes/langfuse_otlp/spike.py:1`, `spikes/langfuse_otlp/spike.py:1820`).

## 12. [[wiki/12-top-level-files|top-level-files]]

**In one sentence:** The repository root scaffolding captured here defines what stays untracked (`.gitignore`), records field feedback from the first real control-plane consumer, and backlogs deferred hardening work (`TODOS.md`).

- `.gitignore` keeps secrets and local environment files untracked via `.env`, `.env.*` with `!.env.example` / `!.env.*.example` exceptions (`.gitignore:3-6`).
- `.gitignore` excludes Python (`__pycache__/`, `*.py[cod]`, `*.egg-info/`, `.venv/`, `pytest/mypy/ruff` caches) and Node/TypeScript (`node_modules/`, `*.tsbuildinfo`, `dist/`) build artifacts (`.gitignore:9-26`).
- `.gitignore` excludes agent/run artifacts (`.codex-runs/`, `*.codex-out.txt`) and the outer-loop store (`.julep/runs/`, `.julep/artifacts/`) while noting the deploys ledger stays tracked (`.gitignore:29-34`).
- `.gitignore` excludes Terraform state/plans (`**/.terraform/`, `*.tfstate`, `tfplan`), editor/OS files (`.DS_Store`, `*.swp`), `uv.lock`, and regenerated P3 wasm bindings while keeping `executor.wasm`, `executor_component.py`, `build.py`, and `wit/executor.wit` committed (`.gitignore:37-61`).
- `FEEDBACK.md` is adoption feedback from the mem-mcp wave-1 port on 2026-07-22 consuming `julep 3.0.0rc4` as the first real control-plane consumer, with a 2026-07-23 status note that items 1–5, 7, 9, 13, 16–20 landed, only item 6 remains open, and item 12 was wrong because the server default is already 8080 (`FEEDBACK.md:1-14`).
- `FEEDBACK.md` enumerates bugs/blockers 1–6 (`apply --publish-only` validation, eval-runner `dotctx` shim, release registration, publish-only queue output, zero-code policy surface, `temporalio`/`pydantic-ai` pin collision), API footguns 7–9 (idempotent-run pipeline check, `Reasoner.replace`, sync-only `JulepClient`), DX wishlist 10–15 (lint, local dev-loop guide, port default, `serve api --local`, trace cost, missing-`Output` warning), and tool-bearing-run fixes 21–26 (`TOOL_SCHEMA_DRIFT`, transcript rendering, action classifier, `LlmCaller` protocol, `AgentTerminalError`, `LocalDirBlobStore`) (`FEEDBACK.md:18-163`).
- `TODOS.md` backlogs deferred work: mem-mcp adoption follow-ups (rate-limit jitter, budget-semantics unification, native-downgrade latch), Phase 4 minor findings (`subflowQueues` merge, CMA `reasoning_effort` handling), a standing trajectory-determinism gate, a `bundle_runner` fail-closed follow-up, and P4/P5 `FIXME(P4-n)`/`FIXME(P5-n)` review items (`TODOS.md:4-137`).
- Truncation: `FEEDBACK.md` is cut inside the consumer-plumbing section after `Wave-1 left ~1.2–1.8k LOC of projected consumer-side glue` (`FEEDBACK.md:180-184`), and `TODOS.md` is cut inside the P5 worker-compile note after `no-dep bundles compile nothing extra` (`TODOS.md:163-168`); contents beyond those points are not claimed here.

## The system in five moves

1. Julep defines agents as composable, durable dataflows authored with define-by-construction `@flow`, compiling Python names for tools, pures, reasoners, branches and fan-out into frozen wire-format IR.
2. The `julep/` core freezes every tool to content hashes, validates shapes on the Pipeline-to-Agent lattice, and runs durably on Temporal/DBOS/local backends behind capability, race-admission and budget gates with secret-vault MCP safety.
3. Runnable `@flow`/`Agent` examples and dotctx packages prove the patterns — batch `each` fan-out, MCP-frozen snapshots, approval-gated sends, and multi-provider/CMA/Temporal loops — all checkable with keyless dry-runs.
4. The Fumadocs docs site, in-repo design record, and 312-file test harness pin the contract: CLI/control-plane guides, golden wire-format hashes, replay corpora, and executable docs with fail-closed redaction.
5. Production delivery runs through the Helm/KEDA worker chart, Terraform EKS/RDS/KMS/S3 platform, CI lint/typecheck/matrix-test/docs-publish gates, and generic code-as-data bundle workers that ship signed flows without per-flow images.
6. Throwaway spikes, demo scripts, and root feedback/TODOs de-risk what comes next — CAS bundles, WASM pures, Langfuse OTLP, rename cutover — and backlog the remaining hardening.
