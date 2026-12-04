---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: julep-ai/julep

### Q1. What is Julep's define-by-construction `@flow` model, and how do `deploy` and `dry_run` differ?
> [!tip]- Answer
> `@flow` runs once at definition time with data handles, where ordinary Python names graph steps and registered tools, pures, reasoners, branches, fan-out, retries, and timeouts compile to a frozen wire-format IR. The `|` operator merges records and `h["key"]` plucks fields out of handles. `deploy(..., tools=..., reasoners=...)` freezes the tool and reasoner surface for production, while `dry_run(...)` executes locally with in-memory tools and deterministic fake reasoners, keyless. See [[wiki/01-overview|Overview]].

### Q2. Which combinators build flows in the `julep/` core, how are shapes inferred, and what gates run before a flow may execute?
> [!tip]- Answer
> Flows compose `seq`, `par`, `each`, `alt`, `iter_up_to`, `stage`, and `app` plus derived `race`/`hedge`/`quorum`/`map_reduce`, with shape inferred bottom-up on the Pipeline < Dataflow < Branching < Feedback < Staged < Agent lattice. `deploy` freezes every tool to a content hash, validates well-formedness, enforces capabilities, and admits races via a blocking gate before a flow can run. The Agent loop then accepts only a closed decision vocabulary (finish, escalate, one granted tool call, or one pre-registered sub-flow) with per-round cost charging and an over-budget stop. See [[wiki/02-julep-core|Julep Core]].

### Q3. What runnable patterns does `examples/` demonstrate, and how is the approval-gated email flow built?
> [!tip]- Answer
> Batch flows snapshot-read state then fan out with bounded `each(..., max_parallel=...)` plus a tally reducer, as in cluster labeling over three stores and episode summarization over frozen MCP listings with `cond` branching. Pure-only code-as-data demos use custom `@pure` functions with `each` reducers and `deploy(batch, tools=[])`, needing no reasoners or keys. The email flow enforces reversibility as `seq(call("draft_email"), human_gate(prompt="Approve outbound email?"), call("send_email"))` with `send_email` declared `effect: dangerous`, `idempotency: none`, `approval: required`. See [[wiki/03-examples|examples]].

### Q4. How is the `docs-site/` documentation site built, and what do its CLI and control-plane guides specify?
> [!tip]- Answer
> The site is a static-export Next.js/Fumadocs app whose shell renders `content/docs/` MDX collections with a statically cached Orama search index and an "Edit on GitHub" link per page. The CLI guide documents module discovery (AST scan vs subprocess resolve) and the `triage` / `tag:` / `path:` / `state:` / `result:` selection grammar with `+`/`@` graph operators across all verbs. The control-plane guide documents `julep serve api`, the server env-var table, bearer-auth ownership rules, and the operator secret-vault routes. See [[wiki/04-docs-site|Docs Site]].

### Q5. What design and operations record lives in `docs/`, and how do observability redaction and the WASM tier work?
> [!tip]- Answer
> `docs/` holds the observability note (projection per-run view vs trajectory cross-run history, fail-closed secret redaction via `JULEP_REDACTION` or `[tool.julep.redaction]` with env winning), the WASM-tier runbook, dated implementation plans, one secret-vault/MCP-surface RFC, superpowers plans and specs, and the CI-enforced rename inventory. The WASM alpha runs signed dependency-free pures in a fresh Wasmtime CPython instance per call with 4 MiB request/response caps, a 256 KiB source cap, and rollback via `JULEP_WASM_ENABLED=0` without natively auto-retrying failed WASM calls. See [[wiki/05-docs|Docs]].

### Q6. How is the `tests/` tree organized, and what pins wire-format and determinism contracts?
> [!tip]- Answer
> The suite holds 312 source files across top-level `test_*.py` plus `cli/`, `invariants/`, `server/`, `replay/`, `golden/`, `execution/`, and `fixtures/` subtrees, with a process-global registry-hygiene fixture making tests order-independent. Docs are executable: fenced Python blocks with `skip`/`expect-output`/`raises=` pragmas run keyless in subprocesses. Wire format is pinned by the `tests/golden/` hash corpus (regenerated only via `--update`), and Temporal determinism by a committed replay corpus where a replay failure counts as evidence of a nondeterministic workflow change. See [[wiki/06-tests|Tests]].

### Q7. What does the `infra/` stack deploy, and how does the worker scale?
> [!tip]- Answer
> The `julep-worker` Helm chart deploys a Temporal worker starting at `replicas: 0` with `/healthz`/`/readyz` probes and KEDA Temporal autoscaling on the lane's `taskQueue` with `workflow,activity` queue types. The container is configured entirely by env, with `WORKER_CONTEXT_FACTORY` required plus Temporal address/namespace/queue, payload-codec keys, and worker environment maps. The Terraform demo stack adds EKS Auto Mode, KMS-encrypted ECR/S3-CAS/RDS, KEDA and Temporal-on-RDS installs, and a Secrets Manager payload keyring, guarded by multi-AZ, deletion-protection, and keyring-rotation checks. See [[wiki/07-infra|Infra]].

### Q8. What do the three GitHub Actions workflows check, and when does each run?
> [!tip]- Answer
> CI runs on every push and pull request with four jobs: `lint` (rename guard, ruff, mypy on Python 3.12), `bare-import` (base install must import with `HAVE_TEMPORAL is False`), `wheel-wasm` (installed wheel must run a WASM pure), and a `temporal: off/minimum/on` test matrix with `fail-fast: false`. The Docs workflow builds the `docs-site/` static export on `main` for docs changes or manual dispatch and deploys to GitHub Pages. The Publish workflow triggers on `v*` tags or manual dispatch, verifying tag-vs-`pyproject.toml` version, wheel contents, installability, and PyPI resolvability around `uv publish`. See [[wiki/08-github-automation|.github]].

### Q9. How does `tooling/` prove the code-as-data model, and how do the older demos differ?
> [!tip]- Answer
> The canonical generic runtime image is built once, holds no flow code, and is never rebuilt per flow; `publish.py` scripts ship flows as signed artifact-store bundles (S3 for EKS, bind-mounted local dir for k3d) via `deployment.publish(store, signing_key=...)`. CAD worker manifests resolve `JULEP_BUNDLES` against `JULEP_BUNDLE_ALLOWED_SIGNERS` fail-closed at startup, so re-shipping a flow only re-publishes a bundle and patches env. The older per-flow demos instead bake example modules into the image with a per-demo `WORKER_CONTEXT_FACTORY`. See [[wiki/09-tooling|Tooling]].

### Q10. What guard and demo-lifecycle helpers live in `scripts/`?
> [!tip]- Answer
> `check_rename_inventory.py` rejects retired hard-cutover names by parsing the TSV inventory block, compiling `token` vs `prefix` regexes longest-first, and exiting 2 on guard errors, 0 when clean, or 1 with one rendered finding per violation. `eks-demo-network.sh` resolves region, VPC, and subnet inputs from env, Terraform outputs, or default-VPC discovery, while `eks-demo-up.sh`/`eks-demo-down.sh` wrap Terraform apply/destroy with fixed demo flags. `eks-demo-run.sh` port-forwards Temporal and runs the durable weather-agent demo, and `temporal-ui.sh` tunnels to the internal ALB via the SSM bastion. See [[wiki/10-scripts|Scripts]].

### Q11. What do the four `spikes/` prototypes each de-risk?
> [!tip]- Answer
> `spikes/` is explicitly throwaway authoring-surface exercise, not product code. `cas_bundle/` proves a content-addressed bundle round trip with a write-once SHA-256 blob store and a fresh-subprocess worker that never imports the authoring flow. `flow_spike/` prototypes the define-by-construction `@flow` frontend with `Handle`, `Graph`, `FlowDef`, closure-converted `each()`, and env-threading glue pures. `wasm_pure/` shows fresh-instance-per-call CPython-on-WASI meets the 10 ms p95 budget with stub-built syscall denial, and `langfuse_otlp/` de-risks OTLP ingestion with stable derived trace/span IDs. See [[wiki/11-spikes|Spikes]].

### Q12. What do the repository-root files define, record, and backlog?
> [!tip]- Answer
> `.gitignore` keeps secrets, build artifacts, agent/run outputs, the `.julep/runs/` and `.julep/artifacts/` outer-loop store, Terraform state, and regenerated WASM bindings untracked, while the deploys ledger and `executor.wasm` stay committed. `FEEDBACK.md` records the 2026-07-22 mem-mcp wave-1 port against `julep 3.0.0rc4`, noting nearly all items landed and only the `temporalio`/`pydantic-ai` pin collision stayed open. `TODOS.md` backlogs deferred hardening such as rate-limit jitter, budget-semantics unification, trajectory determinism gates, and P4/P5 review items. See [[wiki/12-top-level-files|top-level-files]].

### Q13. Evaluation: a team shipping a new production flow must choose between the generic code-as-data bundle worker and a per-flow baked image — what do you recommend?
> [!tip]- Answer
> Recommend the generic bundle worker: the image is built once at framework cadence, new flows ship as signed content-addressed bundles with fail-closed verification, and bundle pures run in the wasmtime sandbox by default with no per-flow rebuild. Reserve per-flow baked images for legacy or special cases such as in-pod tool microservices or process-local session stores that cannot ride the bundle path. This trades a small bundle-resolution step at startup for eliminating image builds from the per-flow loop. See [[wiki/09-tooling|Tooling]].
