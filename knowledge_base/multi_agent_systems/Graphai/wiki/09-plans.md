[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Plans
**In one sentence:** The `plans/` component holds implementation planning notes that specify publish-flow standardization, per-label concurrency, docs 404 fixes, and LLM-agent input-schema fixes before code changes.
## Key points
- Standardizes the publish flow so `npm publish` / `yarn npm publish` rebuilds `lib/` via `"prepack": "yarn build"` and scoped packages publish public via `"publishConfig": {"access": "public"}` without `--access public` (plans/chore-prepack-publishconfig.md:37-46).
- Applies that publish change to all 33 workspace packages under `packages/*`, `agents/*`, `agent_filters/*`, and `llm_agents/*` while keeping the `lib/` output path and leaving `main`, `types`, `files`, and `directories` untouched (plans/chore-prepack-publishconfig.md:28-48).
- Extends `TaskManager` with per-label concurrency limits (`global` plus `labels` map) using head-of-line skip dequeue that runs the first queued task satisfying both global and label capacity, while keeping existing `concurrency: number` and label-less nodes backward compatible (plans/feat-concurrency-per-label.md:85-89).
- Fixes 404s on generated `apiDocMd/README.html` and `agentDocs/README.html` by narrowing `docs/.vitepress/config.mts:46` `srcExclude` from `"**/README.md"` to only `"./README.md"` and `"./examples/tutorial/README.md"` (plans/fix-docs-readme-404.md:199-215).
- Resolves LLM-agent `inputs` schema versus implementation mismatch where `model` and `apiKey` declared in `inputs` were ignored because connection settings were read only from `{ ...params, ...(config || {}) }`, by redefining `config` / `params` / `inputs` precedence as `inputs` > `params` > `config` (plans/fix-llm-agent-inputs-schema.md:247-294).
- Documents explicit non-goals and follow-ups instead of implementing them, e.g. no `dist/` migration (plans/chore-prepack-publishconfig.md:50-54), no nav or `globals.html` rewrite (plans/fix-docs-readme-404.md:232-235), and deferred aging / weight / RPM tickets #1311–#1313 (plans/feat-concurrency-per-label.md:177-181).
- Validates each plan with `yarn format`, `yarn eslint`, `yarn build`, plus targeted checks such as `yarn test` for `packages/graphai`, VitePress dist HTML existence checks, and `tests/test_model_resolution.ts` fetch-mock model-resolution tests (plans/feat-concurrency-per-label.md:170-175).
---
## Chore prepack publishconfig
Standardizes packaging across every publishable workspace package without changing the build output directory.

Verbatim change per `package.json` (plans/chore-prepack-publishconfig.md:37-46):

```json
"prepack": "yarn build"
```

```json
"publishConfig": {
  "access": "public"
}
```

Scope and non-goals:

| Item | Value |
|---|---|
| Packages covered | 33 workspace packages under `packages/*`, `agents/*`, `agent_filters/*`, `llm_agents/*` (plans/chore-prepack-publishconfig.md:28-33) |
| Output path | `lib/` stays; do not migrate to `dist/` (plans/chore-prepack-publishconfig.md:24-24) |
| Untouched fields | `main`, `types`, `files`, `directories`, `tsconfig` (plans/chore-prepack-publishconfig.md:48-48) |
| Untouched scripts | Per-package `build` scripts (`rm -r lib/* && tsc`, `tsc`, `echo nothing`) (plans/chore-prepack-publishconfig.md:52-53) |
| Validation | `yarn format`, `yarn eslint`, `yarn build` (plans/chore-prepack-publishconfig.md:56-60) |

## Feat concurrency per label
Adds label-scoped concurrency limits for per-LLM / per-API rate-limit control alongside the existing global limit (plans/feat-concurrency-per-label.md:70-81).

Requested config example, verbatim (plans/feat-concurrency-per-label.md:75-81):

```yaml
concurrency:
  global: 20
  labels:
    openai: 3
    vertex: 5
```

Schema, verbatim (plans/feat-concurrency-per-label.md:95-113):

```typescript
type ConcurrencyConfig =
  | number                                          // 旧形式（global のみ）
  | { global: number; labels?: Record<string, number> };
```

```typescript
type ComputedNodeData = {
  // ... 既存フィールド
  label?: string; // optional. 未指定なら label 制限の対象外
};
```

Internal state, verbatim (plans/feat-concurrency-per-label.md:117-124):

```typescript
private concurrency: number;                     // global limit (existing field, repurposed)
private labelLimits: Map<string, number>;        // label -> max
private runningByLabel: Map<string, number>;     // label -> current running count
// runningNodes: Set<ComputedNode> は維持（global の running 数把握用）
```

Dequeue and lifecycle rules (plans/feat-concurrency-per-label.md:126-145):

1. Check global capacity (`runningNodes.size < concurrency`).
2. Scan queue from head (highest priority).
3. For each task label: no label or label absent from `labelLimits` → global capacity only; label with limit → also require `runningByLabel.get(label) < labelLimits.get(label)`.
4. `splice` out the first satisfying task and run it; otherwise do nothing until next `onComplete`.
5. `addTask` keeps existing priority-descending splice; increment `runningByLabel` on start, decrement on `onComplete`.

File changes:

| File | Change |
|---|---|
| `packages/graphai/src/type.ts` | Add `ComputedNodeData.label`, widen `GraphData.concurrency` to union type (plans/feat-concurrency-per-label.md:154-156) |
| `packages/graphai/src/task_manager.ts` | Extend as above (plans/feat-concurrency-per-label.md:156-157) |
| `packages/graphai/src/graphai.ts` | Fix TaskManager constructor call for new form (plans/feat-concurrency-per-label.md:158-158) |
| `packages/graphai/src/node.ts` | Read label from `ComputedNode` and pass to TaskManager (plans/feat-concurrency-per-label.md:159-159) |
| `packages/graphai/src/validators/graph_data_validator.ts` | Validate `concurrency` as number or `{ global: number, labels?: Record<string, number> }` with positive-integer values (plans/feat-concurrency-per-label.md:148-150) |
| `packages/graphai/tests/units/test_task_manager.ts` | New HoL-skip / label-limit / backward-compat unit tests (plans/feat-concurrency-per-label.md:160-161) |
| `packages/graphai/tests/validators/test_validator_graph_data.ts` | Add concurrency validation tests (plans/feat-concurrency-per-label.md:162-162) |

Backward compatibility: `concurrency: number` normalizes internally to `{ global: N, labels: {} }`, label-less nodes behave exactly as before, and `prepareForNesting()` behavior is unchanged (plans/feat-concurrency-per-label.md:164-168).

## Fix docs README 404
Fixes 404s when clicking breadcrumb links such as `[**graphai**](README.md)` at the top of typedoc-generated `apiDocMd/` pages on the live site (plans/fix-docs-readme-404.md:197-201).

Root cause: `docs/.vitepress/config.mts:46` `srcExclude` specifies `"**/README.md"`, excluding every `README.md` from the VitePress build (plans/fix-docs-readme-404.md:199-199).

Fix, verbatim diff (plans/fix-docs-readme-404.md:207-215):

```diff
 srcExclude: [
   ...,
-  "**/README.md",
+  "./README.md",
+  "./examples/tutorial/README.md",
   ...
 ],
```

Resulting visibility (plans/fix-docs-readme-404.md:219-224):

| File | Visibility | Built URL |
|---|---|---|
| `docs/README.md` | Private (developer-only) | (excluded) |
| `docs/examples/tutorial/README.md` | Private | (excluded) |
| `docs/apiDocMd/README.md` | **Public** | `/apiDocMd/README.html` |
| `docs/agentDocs/README.md` | **Public** | `/agentDocs/README.html` |

## Fix LLM agent inputs schema
Fixes silently ignored `inputs` keys (`model`, `apiKey`, and related connection settings) caused by a split-destructuring pattern where the second read omits `namedInputs` (plans/fix-llm-agent-inputs-schema.md:247-259).

Verbatim implementation pattern at issue (plans/fix-llm-agent-inputs-schema.md:250-252):

```ts
const { verbose, system, ... } = { ...params, ...namedInputs };
const { apiKey, stream, dataStream, forWeb, model } = { ...params, ...(config || {}) };
```

Observed behavior table (direct `src` execution) (plans/fix-llm-agent-inputs-schema.md:263-269):

| Form | Model on request |
|---|---|
| `inputs: { model: "gpt-4o-mini" }` | `gpt-4o` (fallback) |
| `params: { model: "gpt-4o-mini" }` | `gpt-4o-mini` |
| `inputs: { params: { model: ":m" } }` | `gpt-4o-mini` |

Pre-fix `inputs` schema declaration (plans/fix-llm-agent-inputs-schema.md:273-281):

| Agent | apiKey | baseURL | apiVersion | stream | model |
|---|---|---|---|---|---|
| anthropic | - | - | - | - | yes |
| gemini | - | - | - | - | yes |
| groq | - | - | - | yes | yes |
| openai_fetch | yes | yes | - | yes | yes |
| openai | yes | yes | yes | yes | yes |

Policy adopted — three layers by who decides the value, dynamic side wins, precedence `inputs` > `params` > `config` (plans/fix-llm-agent-inputs-schema.md:285-294):

| Layer | Owner | Example |
|---|---|---|
| `config` | App embedding GraphAI | API key, endpoint |
| `params` | Graph author | Model and options for that node |
| `inputs` | Runtime dataflow | Values computed by other nodes |

Required changes (plans/fix-llm-agent-inputs-schema.md:295-308):

1. Read `model` from all three layers: first destructuring becomes `{ ...(config || {}), ...params, ...namedInputs }` and `model` moves there; add `model` to `Config` types missing it (anthropic / gemini / groq / openai_fetch / openai_image).
2. Read connection/transport settings (`apiKey` / `baseURL` / `apiVersion` / `stream` / `dataStream` / `forWeb`) only from `{ ...(config || {}), ...params }` — a behavior change for agents where `config` previously beat `params`.
3. Remove `apiKey` / `baseURL` / `apiVersion` / `stream` from `inputs` schema; keep them in `params` schema where defined (openai / openai_fetch only).
4. Document the three-layer split in `llm_agents/README.md`.
5. Regenerate `docs/agentDocs/`.

Type and scope notes: remove `& { model: string }` from `GroqParams` so `config` can supply the model (groq has no fallback, so add an `assert` like the API-key check), add `model?: string` to `GroqInputs`, and leave `replicate_agent` / `slashgpt_agent` (no `config`) and the core `inputs: { params: { ... } }` merge path in `packages/graphai/src/node.ts` untouched (plans/fix-llm-agent-inputs-schema.md:310-318).

**Covers:** `plans/chore-prepack-publishconfig.md`, `plans/feat-concurrency-per-label.md`, `plans/fix-docs-readme-404.md`, `plans/fix-llm-agent-inputs-schema.md`
