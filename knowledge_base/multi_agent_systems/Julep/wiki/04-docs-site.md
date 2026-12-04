> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs Site
**In one sentence:** The `docs-site/` directory is a Fumadocs/Next.js static-export documentation site whose app shell renders `content/docs/` MDX collections, including the CLI guide, control-plane guide, and deployment references.
## Key points
- The site is a static-export Next.js app (`output: 'export'`) wired through `createMDX()`, with `HomeLayout`/`DocsLayout` shells and a statically cached Orama search index (`docs-site/next.config.mjs:14`, `docs-site/app/api/search/route.ts:72`).
- The docs page route resolves slugs via `source.getPage(params.slug)`, renders `DocsTitle`/`DocsDescription`/`DocsBody`, and builds an "Edit on GitHub" link from `NEXT_PUBLIC_GITHUB_REPO` / `NEXT_PUBLIC_GITHUB_BRANCH` (`docs-site/app/docs/[[...slug]]/page.tsx:90`, `docs-site/app/docs/[[...slug]]/page.tsx:95`).
- Content is organized as Fumadocs collections under `content/docs/` with `meta.json` page lists per section (`concepts`, `deploy`, `guides`, `reference`, `start`, `internals`, `development`) (`docs-site/content/docs/deploy/meta.json:2078`, `docs-site/content/docs/guides/meta.json:4324`).
- The CLI guide documents module discovery (AST scan vs subprocess resolve), the `julep ls/show/graph/run/lint/test/trace/doctor/deploy/plan/apply` command table, and the `triage` / `tag:` / `path:` / `state:` / `result:` selection grammar with `+`/`@` graph operators (`docs-site/content/docs/guides/using-the-cli.md:4823`, `docs-site/content/docs/guides/using-the-cli.md:4887`, `docs-site/content/docs/guides/using-the-cli.md:4919`).
- The control-plane guide documents `julep serve api`, the `JULEP_API_KEYS` / `JULEP_EXECUTION_STORE_DSN` / `JULEP_ARTIFACT_STORE_URL` / `TEMPORAL_*` server table, bearer-auth ownership rules, and the operator secret-vault routes (`docs-site/content/docs/deploy/control-plane.md:854`, `docs-site/content/docs/deploy/control-plane.md:873`, `docs-site/content/docs/deploy/control-plane.md:1005`).
- Deployment references cover Temporal workers/activities/workflows, Kubernetes entrypoint/KEDA autoscaling, DBOS-on-Postgres, embedded in-process execution, local modes, operations runbooks, and the WASM pure-execution tier (`docs-site/content/docs/deploy/temporal.md:2493`, `docs-site/content/docs/deploy/kubernetes.md:1508`, `docs-site/content/docs/deploy/dbos.md:1078`).
- Site configuration pins Fumadocs/Next/React versions, Tailwind/PostCSS styling, `loader({ baseUrl: '/docs' })` sourcing, and a `fallbackLanguage: 'text'` Shiki fallback for unbundled fence languages (`docs-site/package.json:9243`, `docs-site/lib/source.ts:9185`, `docs-site/source.config.ts:9297`).
---
## App shell (Next.js + Fumadocs)
Home and docs layouts wrap shared `baseOptions()` (`docs-site/lib/layout.shared.tsx:9167`):
```tsx
export function baseOptions(): BaseLayoutProps {
  return {
    githubUrl: 'https://github.com/julep-ai/julep-v2',
    nav: { title: 'Julep' },
  };
}
```
Root layout sets site metadata and the `RootProvider` (`docs-site/app/layout.tsx:177`):
```tsx
export const metadata: Metadata = {
  metadataBase: new URL(process.env.NEXT_PUBLIC_SITE_URL ?? 'http://localhost:3000'),
  title: { default: 'Julep', template: '%s | Julep' },
  description: 'Julep — durable AI agents. Flows that crash and resume, retry safely, and explain every step.',
};
```
Docs route with static search index (`docs-site/app/docs/[[...slug]]/page.tsx:88`, `docs-site/app/api/search/route.ts:70`):
```tsx
const page = source.getPage(params.slug);
if (!page) notFound();
```
```ts
export const revalidate = false;
export const { staticGET: GET } = createFromSource(source, {
  language: 'english',
});
```
Styling imports (`docs-site/app/global.css:159`):
```css
@import 'tailwindcss';
@import 'fumadocs-ui/css/neutral.css';
@import 'fumadocs-ui/css/preset.css';
```
## Content collections
`source.config.ts` declares the collection root (`docs-site/source.config.ts:9283`):
```ts
export const docs = defineDocs({
  dir: 'content/docs',
  docs: { schema: frontmatterSchema },
  meta: { schema: metaSchema },
});
```
`lib/source.ts` loads it at `/docs` (`docs-site/lib/source.ts:9185`):
```ts
export const source = loader({
  baseUrl: '/docs',
  source: docs.toFumadocsSource(),
  plugins: [lucideIconsPlugin()],
});
```
Section indexes present in the chunk: `concepts` (`index`, `model`, `architecture`, `dispatch-boundary`), `deploy` (`index`, `embedded`, `local`, `temporal`, `control-plane`, `kubernetes`, `dbos`, `operations`, `wasm-tier`), `guides` (`index`, `authoring-flows`, `sessions`, `capabilities-and-safety`, `providers-and-resilience`, `using-the-cli`, `gotchas`, `examples`), `reference` (`index`, `python-api`, `flow-api`, `sessions-api`, `julep-cli`, `cheatsheet`), plus `start`, `internals`, `development` (`docs-site/content/docs/deploy/meta.json:2078`, `docs-site/content/docs/guides/meta.json:4324`, `docs-site/content/docs/reference/meta.json:7745`).
## CLI guide (`guides/using-the-cli.md`, `reference/julep-cli.md`)
Module model (`docs-site/content/docs/guides/using-the-cli.md:4823`):
- An **agent** is a top-level `@flow` function or `Agent(...)` instance.
- **AST scan (no import)** powers `ls`/`show`/`graph`/selection; **subprocess resolve** imports the module only for `run`/`lint`/`deploy`.
Command table (`docs-site/content/docs/guides/using-the-cli.md:4887`):

| Command | What it does |
|---|---|
| `julep ls [SEL]` | List agents (name · kind · tags). |
| `julep show <agent>` | One agent: kind, source location, tags, cross-agent calls. |
| `julep graph [SEL]` | The cross-agent dependency DAG as Graphviz DOT. |
| `julep run <agent\|path.ctx> [--input JSON] [--env]` | Execute an agent locally/remotely, or freeze and locally evaluate a dotctx package. |
| `julep lint [SEL] [--fail-severity]` | Structural validation; named diagnostics with severity gating. |
| `julep test [SEL] [--dry-run]` | Run `pytest` for the selected agents (matched by name via `-k`). |
| `julep deploy [SEL] --env <name>` | Freeze → publish bundle to the env artifact store → record in the deploy ledger. |
| `julep apply --env <name> [--mcp-snapshot] [--publish-only] [--api-url --api-key] [--activate]` | Publish a signed schema-v2 release, optionally register it with a control plane, and optionally reconcile lane workers. |
| `julep serve api [--host --port --migrate --local --context-factory]` | Run the durable or service-free local FastAPI control plane. |
| `julep chat <agent>` | Open a **local session** REPL. |

Selection grammar (`docs-site/content/docs/guides/using-the-cli.md:4919`, `docs-site/content/docs/reference/julep-cli.md:7481`):

| Form | Selects |
|---|---|
| `triage` | an agent by name |
| `tag:support` | all agents carrying a tag |
| `path:agents/*.py` | agents defined under a path glob |
| `state:modified` | agents whose source changed vs git `HEAD` |
| `result:fail` | agents whose last local run failed |
| `a b` / `a,b` | union (space) / intersection (comma) |
| `--exclude EXPR` | subtract a set |
| `+triage` / `triage+` / `+triage+` | upstream / downstream / both directions |
| `2+triage` / `triage+2` | depth-bounded upstream / downstream |
| `@triage` | `triage`, its downstream closure, and the upstream of that closure |

Config keys documented in the CLI reference (`docs-site/content/docs/reference/julep-cli.md:7584`): `src`, `exclude`, `tags`, `gates.fail_severity`, `application`, `llm_caller`, `mcp.servers.<id>`, `pipeline.<name>`, `env.<name>.temporal_address`, `env.<name>.temporal_namespace`, `env.<name>.task_queue`, `env.<name>.artifacts`, `env.<name>.release_store`, `env.<name>.worker_image`, `env.<name>.kubernetes_namespace`, `env.<name>.worker_context_factory`, `env.<name>.payload_encryption_secret`, `env.<name>.queues`, `env.<name>.worker_environment`, `env.<name>.worker_secret_environment`.
## Control-plane guide (`deploy/control-plane.md`)
Install and run (`docs-site/content/docs/deploy/control-plane.md:854`):
```bash
pip install --pre 'julep[server]'
julep serve api --host 127.0.0.1 --port 8080 --migrate
```
Server settings table, exact variable names (`docs-site/content/docs/deploy/control-plane.md:873`): `JULEP_API_KEYS`, `JULEP_EXECUTION_STORE_DSN`, `JULEP_ARTIFACT_STORE_URL`, `TEMPORAL_ADDRESS`, `TEMPORAL_NAMESPACE`, `TEMPORAL_TASK_QUEUE`, `TEMPORAL_API_KEY`, `TEMPORAL_TLS`, `TEMPORAL_PAYLOAD_KEYS`, `TEMPORAL_PAYLOAD_KEY_ID`, `TEMPORAL_PAYLOAD_ENCRYPTION_REQUIRED`, `JULEP_UNAUTHENTICATED_READY`, `JULEP_VAULT_KEYS`, `JULEP_VAULT_KEY_ID`, `JULEP_WORKER_SECRET_ALLOWLIST`, `JULEP_SERVER_HOST`, `JULEP_SERVER_PORT`, `JULEP_PROJECTION_BATCH_SIZE`, `JULEP_PROJECTION_BATCH_INTERVAL_S`, `JULEP_SERVER_RECONCILE_INTERVAL_S`, `JULEP_SERVER_HELM_CHART`, `JULEP_SERVER_KUBERNETES_NAMESPACE`, `JULEP_SERVER_WORKER_CONTEXT_FACTORY`, `JULEP_SERVER_PAYLOAD_ENCRYPTION_SECRET`, `JULEP_SERVER_WORKER_SERVICE_ACCOUNT`, `JULEP_SERVER_WORKER_PRIORITY_CLASS`. Precedence: environment overrides `[server]` in `julep.toml`, which overrides `[tool.julep.server]` in `pyproject.toml` (`docs-site/content/docs/deploy/control-plane.md:870`).
Auth rules (`docs-site/content/docs/deploy/control-plane.md:974`): every route except `GET /v1/health` requires `Authorization: Bearer <token>`; admin keys required for `PUT /v1/artifacts/{sha256}`, `POST /v1/releases`, `POST /v1/deployments`; worker keys rejected except `GET /v1/secrets/{name}/value`.
Operator vault routes (`docs-site/content/docs/deploy/control-plane.md:1005`):

| Route | Role | Behavior |
|---|---|---|
| `PUT /v1/secrets/{name}` | admin | Body `{"value":"..."}` creates or rotates; generation increases. |
| `GET /v1/secrets` | admin | Names, key ids, generations, timestamps, and audit actor only. |
| `GET /v1/secrets/{name}/value` | worker | Returns value + generation only when the name is allowlisted. |
| `POST /v1/secrets/{name}/archive` | admin | Purges ciphertext but retains metadata; reads return `410`. |
| `DELETE /v1/secrets/{name}` | admin | Hard-deletes the record. |

## Deployment references
- **Temporal** (`docs-site/content/docs/deploy/temporal.md:2493`): `build_worker(...)` / `run_worker(...)` with `WorkerContext(tool_urls, mcp_call, llm, capabilities, subflows, agents)`; `FlowWorkflow`/`AgentWorkflow`/child-`FlowWorkflow` subflows; activities `verifyPures`, `callTool`, `invokeReasoner`, `compilePlan`, `resolveSubflow`, `resolveAgentSpec`, `resolveRuntimeCapabilities`; `human_gate` waits on `submitHuman` with `openGates`/`projection` queries; debounced batch dispatch via `submit_debounced` into a `DebounceCollector` workflow.
- **Kubernetes** (`docs-site/content/docs/deploy/kubernetes.md:1508`): `julep worker` entrypoint with `WORKER_CONTEXT_FACTORY` (required), `TEMPORAL_ADDRESS`/`TEMPORAL_NAMESPACE`/`TEMPORAL_TASK_QUEUE`, `WORKER_GRACEFUL_SHUTDOWN_S`, `WORKER_HEALTH_PORT` (`/healthz`, `/readyz`), payload-codec keyring Secret (`keyring`, `active-key-id`), Deployment YAML, and KEDA `temporal` scaler (`targetQueueSize`, `activationTargetQueueSize`, per-lane queue).
- **DBOS** (`docs-site/content/docs/deploy/dbos.md:1078`): `julep.execution.dbos_backend` on `dbos-transact`; `run_flow_dbos(flow_json, manifest_json, session_id, input, queue)` and `run_agent_dbos`; continuation segments `job-123`, `job-123-seg1`, …; race/hedge/quorum rejected at dispatch (`assert_dbos_executable`).
- **Embedded** (`docs-site/content/docs/deploy/embedded.md:1215`): `prepare_local_pipeline(...)` / `load_pipeline(...)` with `LocalPipeline.arun/arun_detailed/run/run_detailed`; rejects session `LOOP`, staged plans, transcript-scoped `APP`, subflows, and `__human_gate__`/`__sleep__`/`__recv__`/`__emit__` with `LocalExecutionUnsupported`.
- **Local** (`docs-site/content/docs/deploy/local.md:1798`): mode table (`julep run`, `prepare_local_pipeline(...).run/arun`, `Deployment.dry_run(...)`, `TestClient(create_local_app(...))`, `julep serve api --local`, `julep dev up`); `--local` cannot combine with `--migrate`.
- **Operations** (`docs-site/content/docs/deploy/operations.md:2100`): worker deploy/scale/drain/rollback runbook and session runbook; Temporal history is the source of truth, projection is derived.
- **WASM tier** (`docs-site/content/docs/deploy/wasm-tier.md:2705`): wasmtime CPython sandbox, fresh instance per call; tunables `JULEP_WASM_ENABLED`, `JULEP_WASM_DEPENDENCIES_ENABLED`, `JULEP_WASM_FUEL` (`2_000_000_000`), `JULEP_WASM_EPOCH_MS`, `JULEP_WASM_CACHE_DIR`; failure tags `WasmSandboxTrap`, `WasmFuelExhausted`, `WasmDeadlineExceeded`, `WasmHostError`.
## Build and tooling
`package.json` scripts and deps (`docs-site/package.json:9232`): `build: next build`, `dev: next dev`, `start: next start`, `types:check: fumadocs-mdx && next typegen && tsc --noEmit`, `postinstall: fumadocs-mdx`; deps `fumadocs-core 16.13.0`, `fumadocs-mdx 15.2.0`, `fumadocs-ui 16.13.0`, `next 16.2.12`, `react ^19.2.4`. Static hosting config (`docs-site/next.config.mjs:9214`): `output: 'export'`, `trailingSlash: true`, `images: { unoptimized: true }`, `basePath`/`assetPrefix` from `NEXT_PUBLIC_BASE_PATH`.
Truncated excerpts in the chunk (contents beyond the visible excerpt not covered here): `concepts/architecture.md`, `concepts/model.md`, `deploy/control-plane.md`, `deploy/embedded.md`, `deploy/kubernetes.md`, `deploy/local.md`, `deploy/operations.md`, `deploy/temporal.md`, `deploy/wasm-tier.md`, `guides/authoring-flows.md`, `guides/gotchas.md`, `guides/sessions.md`, `guides/using-the-cli.md`, `internals/cma-runtime.md`, `internals/dotctx-format.md`, `internals/durable-session-store.md`, `internals/specification.md`, `internals/typed-flow-calculus.md`, `reference/flow-api.md`, `reference/julep-cli.md`, `reference/python-api.md`, `reference/sessions-api.md` — each marked `... (truncated, N more characters)` in the chunk.
**Covers:** `docs-site/app/`, `docs-site/content/docs/` (concepts, deploy, development, guides, internals, reference, start), `docs-site/lib/layout.shared.tsx`, `docs-site/lib/source.ts`, `docs-site/mdx-components.tsx`, `docs-site/next.config.mjs`, `docs-site/package.json`, `docs-site/postcss.config.mjs`, `docs-site/source.config.ts`, `docs-site/tsconfig.json`
