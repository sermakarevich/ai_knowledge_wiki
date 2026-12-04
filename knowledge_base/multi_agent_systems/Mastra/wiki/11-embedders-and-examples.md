[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Embedders and Examples
**In one sentence:** The `embedders/voyageai` package provides VoyageAI text, multimodal, and contextualized-chunk embeddings plus rerankers for Mastra RAG pipelines, while `examples/` ships runnable, separately-installed demo apps (kitchen-sink agent, agent-builder, durable-agents, evals-with-memory, inngest, oracledb, sandbox-deployer, voice-agent) that exercise those and other integrations.
## Key points
- `@mastra/voyageai` exposes text (`voyage-4`/`voyage-3` series plus code/finance/law), multimodal (`voyage-multimodal-3/3.5`), contextualized-chunk (`voyage-context-3/4`), and reranker (`rerank-2.5`/`rerank-2` families) models from one entry point (embedders/voyageai/src/index.ts:1530, embedders/voyageai/src/index.ts:1630).
- Text embeddings implement AI-SDK `EmbeddingModelV2`/`V3` with token-aware batching via the SDK `tokenize()` method, `maxEmbeddingsPerCall = 1000`, and `supportsParallelCalls = true` (embedders/voyageai/src/text-embedding.ts:2186, embedders/voyageai/src/text-embedding.ts:2143).
- Multimodal inputs are `{ content: [...] }` objects with typed `text` / `image_url` / `image_base64` / `video_url` items, never bare strings, converted by `toSdkContent`/`toSdkInput` before `client.multimodalEmbed` (embedders/voyageai/src/multimodal-embedding.ts:1790, embedders/voyageai/src/multimodal-embedding.ts:1809).
- Contextualized embeddings take nested `string[][]` (chunks grouped per document) via `client.contextualizedEmbed`, returning flattened `embeddings` plus per-document `chunkCounts`, with `maxTotalChunks = 16000` (embedders/voyageai/src/contextualized-embedding.ts:1279, embedders/voyageai/src/contextualized-embedding.ts:1313).
- `VoyageRelevanceScorer` implements a local `RelevanceScoreProvider` (`getRelevanceScore(text1, text2)`) with `getRelevanceScore` (single, `topK: 1`) and `rerankDocuments` (batched, optional `topK`) over `client.rerank` (embedders/voyageai/src/reranker.ts:1972, embedders/voyageai/src/reranker.ts:2026, embedders/voyageai/src/reranker.ts:2055).
- All models read `VOYAGE_API_KEY` (or per-config `apiKey`), accept an optional provider-hosted `baseUrl`, and allow per-call overrides through `providerOptions.voyage` (`inputType`, `outputDimension`, `outputDtype`, `truncation`) (embedders/voyageai/src/text-embedding.ts:2202, embedders/voyageai/src/types.ts:2524).
- `examples/` apps are not part of the Mastra workspace, each has its own `package.json`, and most install with `pnpm install --ignore-workspace` (linked-workspace examples use plain `pnpm install`); the kitchen-sink `examples/agent` registers dozens of agents, workflows, MCP servers, scorers, processors, auth providers, storage, and dynamic workflows in one `Mastra` instance (examples/README.md:1, examples/agent/src/mastra/index.ts:8623).
---
## VoyageAI text embeddings
`embedders/voyageai/src/text-embedding.ts` defines `VoyageTextEmbeddingModelV2` (spec `v2`, AI SDK v5) and `VoyageTextEmbeddingModelV3` (spec `v3`, AI SDK v6, wraps V2 and adds `warnings: []`) (embedders/voyageai/src/text-embedding.ts:2186, embedders/voyageai/src/text-embedding.ts:2267).

Verbatim shape:

```ts
export class VoyageTextEmbeddingModelV2 {
  readonly specificationVersion = 'v2' as const;
  readonly provider = 'voyage' as const;
  readonly modelId: string;
  readonly maxEmbeddingsPerCall = 1000;
  readonly supportsParallelCalls = true;
```

```ts
async doEmbed(args: {
  values: string[];
  abortSignal?: AbortSignal;
  headers?: Record<string, string>;
  providerOptions?: VoyageProviderOptions;
}): Promise<{ embeddings: number[][] }>
```

Batching behavior (`createTokenAwareBatches`):

```ts
async function createTokenAwareBatches(
  client: VoyageAIClient,
  model: string,
  texts: string[],
  maxTokens: number,
  maxInputsPerBatch: number,
): Promise<string[][]>
```

- Token counts come from `client.tokenize(texts, model)` using `tokenResults[i]?.ids.length` (embedders/voyageai/src/text-embedding.ts:2150).
- A new batch starts when `currentTokens + tokenCount > maxTokens || currentBatch.length >= maxInputsPerBatch`; per-model `maxInputTokens` comes from `TEXT_MODEL_INFO[config.model]?.maxInputTokens ?? 32000` (embedders/voyageai/src/text-embedding.ts:2159, embedders/voyageai/src/text-embedding.ts:2200).
- Each batch calls `client.embed({ input: batch, model, inputType, outputDimension, outputDtype, truncation })`; results are index-sorted before concatenation (embedders/voyageai/src/text-embedding.ts:2242).
- Runtime `providerOptions.voyage` overrides config; `truncation` defaults to `true` (embedders/voyageai/src/text-embedding.ts:2226).

Factories accept a bare model name or full config:

```ts
export function createVoyageTextEmbedding(config: VoyageTextEmbeddingConfig | VoyageTextModel): VoyageTextEmbeddingModelV3
export function createVoyageTextEmbeddingV2(config: VoyageTextEmbeddingConfig | VoyageTextModel): VoyageTextEmbeddingModelV2
```

## VoyageAI multimodal embeddings
`embedders/voyageai/src/multimodal-embedding.ts` supports text + images + video (`video_url` is `voyage-multimodal-3.5` only) and explicitly does NOT implement `EmbeddingModelV2<string>` because inputs are `VoyageMultimodalInput`, not `string` (embedders/voyageai/src/multimodal-embedding.ts:1769, embedders/voyageai/src/multimodal-embedding.ts:1824).

```ts
export class VoyageMultimodalEmbeddingModel {
  readonly provider = 'voyage' as const;
  readonly modelId: string;
  readonly maxEmbeddingsPerCall = 1000;
  readonly supportsParallelCalls = true;
```

```ts
async doEmbed(args: {
  values: VoyageMultimodalInput[];
  abortSignal?: AbortSignal;
  headers?: Record<string, string>;
  providerOptions?: VoyageProviderOptions;
}): Promise<{ embeddings: number[][] }>
async embedOne(input: VoyageMultimodalInput): Promise<number[]>
```

Content conversion (verbatim logic):

```ts
function toSdkContent(content: VoyageMultimodalContent): Record<string, unknown> {
  switch (content.type) {
    case 'text': return { type: 'text', text: content.text };
    case 'image_url': return { type: 'image_url', image_url: content.image_url };
    case 'image_base64': return { type: 'image_base64', image_base64: content.image_base64 };
    case 'video_url': return { type: 'video_url', video_url: content.video_url };
    default: throw new Error(`Unknown content type: ${(content as any).type}`);
  }
}
function toSdkInput(input: VoyageMultimodalInput): { content: Record<string, unknown>[] } {
  return { content: input.content.map(toSdkContent) };
}
```

Call detail: `client.multimodalEmbed({ inputs: sdkInputs, model, inputType, truncation })` with `inputType` from `providerOptions.voyage.inputType ?? config.inputType` and `truncation` defaulting to `true`; snake_case wire keys (`image_url`) are kept via `as any` because the SDK request type uses camelCase (embedders/voyageai/src/multimodal-embedding.ts:1884, embedders/voyageai/src/multimodal-embedding.ts:1893). Usage example:

```ts
const result = await model.doEmbed({
  values: [{
    content: [
      { type: 'text', text: 'A photo of a cat' },
      { type: 'image_url', image_url: 'https://example.com/cat.jpg' }
    ]
  }]
});
```

## VoyageAI contextualized chunk embeddings
`embedders/voyageai/src/contextualized-embedding.ts` embeds chunks with document context to address "context loss" from splitting documents; each chunk embedding reflects its own meaning AND its position in the document (embedders/voyageai/src/contextualized-embedding.ts:1216, embedders/voyageai/src/contextualized-embedding.ts:1222). It does NOT implement `EmbeddingModelV2<string>` because inputs are `string[][]` (embedders/voyageai/src/contextualized-embedding.ts:1247).

```ts
export class VoyageContextualizedEmbeddingModel {
  readonly provider = 'voyage' as const;
  readonly modelId: string;
  readonly maxEmbeddingsPerCall = 1000;
  readonly maxTotalChunks = 16000;
  readonly supportsParallelCalls = true;
```

```ts
async doEmbed(args: {
  values: string[][];
  inputType?: VoyageInputType;
  outputDimension?: VoyageOutputDimension;
  outputDtype?: VoyageOutputDtype;
  abortSignal?: AbortSignal;
  headers?: Record<string, string>;
  providerOptions?: VoyageProviderOptions;
}): Promise<{ embeddings: number[][]; chunkCounts: number[] }>
async doEmbedGrouped(args: {...}): Promise<{ embeddingsByDocument: number[][][] }>
async embedQuery(query: string): Promise<number[]>
async embedDocumentChunks(chunks: string[]): Promise<number[][]>
```

Semantics:

- Input is nested lists, one inner list per document, e.g. `[['chunk1_from_doc1','chunk2_from_doc1'],['chunk1_from_doc2',...]]` (embedders/voyageai/src/contextualized-embedding.ts:1250).
- Backed by `client.contextualizedEmbed({ inputs: values, model, inputType, outputDimension, outputDtype })`; response shape is `response.data[docIndex].data[chunkIndex].embedding`, index-sorted, then flattened with per-document `chunkCounts` (embedders/voyageai/src/contextualized-embedding.ts:1331, embedders/voyageai/src/contextualized-embedding.ts:1339).
- `embedQuery` wraps `doEmbed({ values: [[query]], inputType: 'query' })`; `embedDocumentChunks` wraps `doEmbed({ values: [chunks], inputType: 'document' })` (embedders/voyageai/src/contextualized-embedding.ts:1406, embedders/voyageai/src/contextualized-embedding.ts:1420).
- `voyage-context-4` (preview) embeds each chunk with awareness of sibling chunks and supports `outputDimension` 256/512/1024/2048 (embedders/voyageai/CHANGELOG.md:77).

## VoyageAI reranker
`embedders/voyageai/src/reranker.ts` implements `RelevanceScoreProvider` for Mastra's rerank system using dedicated Voyage rerank models (embedders/voyageai/src/reranker.ts:1958, embedders/voyageai/src/reranker.ts:1977).

```ts
export interface RelevanceScoreProvider {
  getRelevanceScore(text1: string, text2: string): Promise<number>;
}
export class VoyageRelevanceScorer implements RelevanceScoreProvider {
  readonly modelId: string;
```

```ts
async getRelevanceScore(query: string, document: string): Promise<number>
async rerankDocuments(query: string, documents: string[], topK?: number)
  : Promise<Array<{ document: string; index: number; score: number }>>
export function createVoyageReranker(config: VoyageRerankerConfig | VoyageRerankerModel): VoyageRelevanceScorer
export const voyageReranker = createVoyageReranker;
```

Call shapes:

- `getRelevanceScore` calls `client.rerank({ query, documents: [document], model, topK: 1, truncation })` and throws `No relevance score found in VoyageAI response` when `response.data?.[0].relevanceScore` is missing (embedders/voyageai/src/reranker.ts:2027, embedders/voyageai/src/reranker.ts:2037).
- `rerankDocuments` calls `client.rerank({ query, documents, model, topK, truncation })` once and maps `{ document: documents[item.index ?? 0], index, score: item.relevanceScore ?? 0 }`, returning `[]` when `response.data` is nullish (embedders/voyageai/src/reranker.ts:2060, embedders/voyageai/src/reranker.ts:2069).
- `truncation` defaults to `true` in both paths (embedders/voyageai/src/reranker.ts:2032).

## VoyageAI types, models, and config tables
`embedders/voyageai/src/types.ts` is the single type/metadata module (embedders/voyageai/src/types.ts:2343).

Model-name unions:

| Union | Members |
|---|---|
| `VoyageTextModel` | `voyage-4-large`, `voyage-4`, `voyage-4-lite`, `voyage-3-large`, `voyage-3.5`, `voyage-3.5-lite`, `voyage-code-3`, `voyage-finance-2`, `voyage-law-2` (embedders/voyageai/src/types.ts:2354) |
| `VoyageMultimodalModel` | `voyage-multimodal-3`, `voyage-multimodal-3.5` (embedders/voyageai/src/types.ts:2368) |
| `VoyageContextModel` | `voyage-context-3`, `voyage-context-4` (embedders/voyageai/src/types.ts:2373) |
| `VoyageRerankerModel` | `rerank-2.5`, `rerank-2.5-lite`, `rerank-2`, `rerank-2-lite`, `rerank-1`, `rerank-lite-1` (embedders/voyageai/src/types.ts:2723) |

Option types:

| Type | Values |
|---|---|
| `VoyageInputType` | `'query'` (query-specific prompt), `'document'` (document-specific prompt), `null`/undefined (no prompt) (embedders/voyageai/src/types.ts:2390) |
| `VoyageOutputDtype` | `'float'`, `'int8'`, `'uint8'`, `'binary'`, `'ubinary'` (embedders/voyageai/src/types.ts:2395) |
| `VoyageOutputDimension` | `256 \| 512 \| 1024 \| 2048` (embedders/voyageai/src/types.ts:2400) |

Config interfaces (exact fields):

| Interface | Fields |
|---|---|
| `VoyageTextEmbeddingConfig` | `model`, `apiKey?`, `baseUrl?`, `inputType?`, `outputDimension?` (default 1024), `outputDtype?` (default `float`), `truncation?` (default true) (embedders/voyageai/src/types.ts:2409) |
| `VoyageMultimodalEmbeddingConfig` | `model`, `apiKey?`, `baseUrl?`, `inputType?`, `truncation?` (default true) (embedders/voyageai/src/types.ts:2481) |
| `VoyageContextualizedEmbeddingConfig` | `model`, `apiKey?`, `baseUrl?`, `inputType?`, `outputDimension?` (default 1024), `outputDtype?` (default `float`) (embedders/voyageai/src/types.ts:2501) |
| `VoyageRerankerConfig` | `model`, `apiKey?`, `baseUrl?`, `truncation?` (default true) (embedders/voyageai/src/types.ts:2734) |
| `VoyageProviderOptions` | `voyage?: { inputType?, outputDimension?, outputDtype?, truncation? }` (embedders/voyageai/src/types.ts:2524) |

Model metadata (`TEXT_MODEL_INFO`, `MULTIMODAL_MODEL_INFO`, `CONTEXTUALIZED_MODEL_INFO`): every text model defaults to dimension 1024; `maxInputTokens` range from 32000 (`voyage-code-3`, `voyage-finance-2`, `voyage-law-2`) to 1000000 (`voyage-4-lite`, `voyage-3.5-lite`); multimodal models are 32000/`isMultimodal: true`; contextualized models support `[256,512,1024,2048]` and `isContextualized: true` (embedders/voyageai/src/types.ts:2556, embedders/voyageai/src/types.ts:2623, embedders/voyageai/src/types.ts:2641).

Multimodal content types: `VoyageTextContent { type:'text'; text }`, `VoyageImageUrlContent { type:'image_url'; image_url }`, `VoyageImageBase64Content { type:'image_base64'; image_base64 }`, `VoyageVideoUrlContent { type:'video_url'; video_url }`, grouped as `VoyageMultimodalContent` and `VoyageMultimodalInput { content: VoyageMultimodalContent[] }` (embedders/voyageai/src/types.ts:2433, embedders/voyageai/src/types.ts:2474).

## VoyageAI package surface, entry point, and build/test
Package identity: `@mastra/voyageai` v0.4.1, ESM+CJS (`dist/index.js`/`dist/index.cjs`), runtime dep `voyageai ^0.3.1`, Node `>=22.13.0` (embedders/voyageai/package.json:212, embedders/voyageai/package.json:249, embedders/voyageai/package.json:269). README usage:

```ts
import { voyage, voyageEmbedding } from '@mastra/voyageai';
const result = await voyage.doEmbed({ values: ['Hello world'] });
const model = voyageEmbedding({ model: 'voyage-3-large', inputType: 'query', outputDimension: 512 });
```

`src/index.ts` re-exports `./types`, `VoyageAIClient`/`TokenizeResult` from `voyageai`, the V2/V3 text classes and factories, multimodal and contextualized classes/factories, and the reranker (`VoyageRelevanceScorer`, `createVoyageReranker`, `voyageReranker`, `RelevanceScoreProvider`), plus aliases `voyageEmbedding`, `voyageEmbeddingV2`, `voyageMultimodalEmbedding`, `voyageContextualizedEmbedding` (embedders/voyageai/src/index.ts:1530, embedders/voyageai/src/index.ts:1571).

The `voyage` convenience object defaults to `voyage-3.5` (`specificationVersion v3`, `provider voyage`, `maxEmbeddingsPerCall 1000`, `supportsParallelCalls true`) and lazily constructs/caches pre-configured text V3 (`v4large/v4/v4lite/large/v35/v35lite/code/finance/law`), V2 back-compat (`*V2`), multimodal (`multimodal/multimodal3/multimodal35`), contextualized (`contextualized/context3/context4`), rerankers (`reranker/reranker25/reranker25lite/reranker2/reranker2lite`), and factories (`embedding/embeddingV2/multimodalEmbedding/contextualizedEmbedding/createReranker`) via a `Map` cache so import time does not crash without `VOYAGE_API_KEY` (embedders/voyageai/src/index.ts:1601, embedders/voyageai/src/index.ts:1680, embedders/voyageai/src/index.ts:1692). Multimodal `baseUrl` fix: text content is serialized as `{ type:'text', text }` objects (never bare strings) inside `{ content: [...] }` inputs, and `baseUrl` (e.g. `https://ai.mongodb.com/v1`) is forwarded to `VoyageAIClient` for embedder, reranker, and contextualized models (embedders/voyageai/CHANGELOG.md:35).

Build/test: `tsdown` entry `src/index.ts`, formats `esm`+`cjs`, `treeshake: true`, `sourcemap: true`, post-build `generateTypes(..., new Set(['@internal/ai-sdk-v5']))`; vitest `environment node`, `include src/**/*.test.ts`, `bail: 1` (embedders/voyageai/tsdown.config.ts:2810, embedders/voyageai/vitest.config.ts:2830). Tests: live integration tests skip without `VOYAGE_API_KEY` and assert default 1024 dims, custom dims, `inputType query/document`, code model, V2, runtime `providerOptions.voyage.outputDimension` override, multimodal/contextualized creation, and reranker ordering; unit tests mock `VoyageAIClient` (`embed`/`tokenize`/`multimodalEmbed`/`rerank`) (embedders/voyageai/src/__tests__/integration.test.ts:288, embedders/voyageai/src/__tests__/text-embedding.test.ts:911, embedders/voyageai/src/__tests__/multimodal-embedding.test.ts:625, embedders/voyageai/src/__tests__/reranker.test.ts:691).

## Examples: layout and how to run
Top-level: `examples/AGENTS.md` mandates `pnpm mastra dev` (not bare `mastra dev`) so the linked workspace build is used (examples/AGENTS.md:2846). `examples/README.md` flow is `cd examples/agent` → `pnpm install --ignore-workspace` → `pnpm mastra:dev`; examples are standalone packages outside the Mastra workspace, most with `npm install`, linked-workspace ones with `pnpm install --ignore-workspace` (examples/README.md:2852).

| Example dir | What it demonstrates |
|---|---|
| `examples/agent` | Kitchen-sink: agents, workflows, MCP servers, tools, scorers, processors, auth matrix, storage, dynamic workflows, computer-use, request-context presets (examples/agent/README.md:2958, examples/agent/src/mastra/index.ts:8623) |
| `examples/agent-builder` | Minimal agent-builder app with agents, auth, tools, workflows, workspace (examples/agent-builder/src/mastra/index.ts:14311, examples/agent-builder/src/mastra/workspace.ts:14572) |
| `examples/durable-agents` | Three durable patterns (`durableResearchAgent` via `createDurableAgent`, `eventedResearchAgent` via `createEventedAgent` + workflow engine, `inngestResearchAgent` via `createInngestAgent` + Inngest) with Redis-backed resumable streams (`stream`/`observe` by `runId`+`offset`) (examples/durable-agents/README.md:14644, examples/durable-agents/README.md:14650) |
| `examples/evals-with-memory` | Three working evals-against-memory shapes: `runEvals` with global `targetOptions.memory`, per-item `runEvals` loop, `dataset.startExperiment` with inline `task`; mock model, temp DBs, observational memory in `thread` scope (examples/evals-with-memory/README.md:15363, examples/evals-with-memory/README.md:15387) |
| `examples/inngest` | Activity-planner agent + workflow with Inngest wiring and observability (examples/inngest/README.md:16349) |
| `examples/oracledb` | Weather-agent boilerplate on `@mastra/oracledb` (threads/messages/traces + vector search); pre-release `link:../../stores/oracledb`, Oracle `gvenzl/oracle-free:23-slim-faststart` via compose, exact-search `OracleVector` by default (examples/oracledb/README.md:16838, examples/oracledb/README.md:16919) |
| `examples/sandbox-deployer` | Dice agent deployed via sandbox deployer with setup/deploy/lifecycle docs (examples/sandbox-deployer/README.md:17560) |
| `examples/voice-agent` | Meridian Trades call-center voice agent on `@mastra/livekit` with four interchangeable workers (agent, workflow, plugin, regulated), three caller-scoped memory layers, and latency tuning (examples/voice-agent/README.md:18341, examples/voice-agent/README.md:18345) |

## Examples: kitchen-sink agent app
`examples/agent/src/mastra/index.ts` builds one `Mastra` with `LibSQLStore (file:./mastra.db)` + `DuckDBStore` observability via `MastraCompositeStore`, `MastraEditor (source: code)` + Composio provider, `SlackProvider` channel, server/studio auth+RBAC+FGA, external MCP stdio proxying, and seeded JSON dynamic workflows (examples/agent/src/mastra/index.ts:8609, examples/agent/src/mastra/index.ts:8623, examples/agent/src/mastra/index.ts:8707).

Registered surface (verbatim keys): agents include `gatewayAgent, askUserAgent, approvalDemoAgent, chefAgent, ..., computerUseAgent, 'standup-note-normalizer', 'standup-digest', 'standup-escalation'`; tools `'build-normalizer-prompts', 'detect-blockers', 'format-standup-digest', 'format-standup-digest-with-escalation'`; scorers `alwaysPassScorer, alternatingScorer`; processors `moderationProcessor, piiDetectionProcessor, toxicityCheckProcessor, responseQualityProcessor, sensitiveTopicBlocker, stepLoggerProcessor`; workflows `myWorkflow, myWorkflowX, lessComplexWorkflow, nestedWorkflow, contentModerationWorkflow, advancedModerationWorkflow, findUserWorkflow, tickWorkflow, multiCadenceWorkflow, refundWorkflow` (examples/agent/src/mastra/index.ts:8624, examples/agent/src/mastra/index.ts:8667, examples/agent/src/mastra/index.ts:8692).

Feature notes from its README: computer-use agent drives a remote Linux desktop via screenshot/mouse/keyboard/shell tools on Daytona by default (`DAYTONA_API_KEY`) or E2B Desktop when `COMPUTER_USE_PROVIDER=e2b-desktop` (`E2B_API_KEY`); request-context presets (`--request-context-presets ./request-context-presets.json`) switch environment/role JSON in Studio and drive `requestContextDemoAgent` instructions/model/tools; `daily-standup-digest` dynamic workflow is seeded from JSON via `mastra.addDynamicWorkflow(...)` into `WorkflowDefinitionsStorage` (LibSQL `workflowDefinitions`) so it survives restarts (examples/agent/README.md:2994, examples/agent/README.md:3033, examples/agent/README.md:3159). Env keys: `OPENAI_API_KEY`, `DAYTONA_API_KEY`/`E2B_API_KEY`, `COMPUTER_USE_PROVIDER` (examples/agent/.env.example:2880). `pnpm mastra dev` is the linked-workspace runner (examples/AGENTS.md:2846).

## Examples: focused demos
Durable agents (`examples/durable-agents`): Redis cache (`RedisServerCache` + `ioredis`) plus `EventEmitterPubSub` inherited from the `Mastra` instance; events cached with sequential indices and replayed on `observe()`; compose ships `redis:8` and `inngest/inngest:v1.34.0`; stream via `POST /api/agents/durable-research-agent/stream`, reconnect via `.../observe { runId, offset }` (examples/durable-agents/README.md:14702, examples/durable-agents/README.md:14731, examples/durable-agents/README.md:14684).

Evals-with-memory (`examples/evals-with-memory`): scripts `src/runeval-global.ts` (`targetOptions: { memory: { thread, resource } }` once), `src/runeval-per-item.ts` (loop `runEvals` per item; per-item `RequestContext.MastraMemory` pre-seeding does NOT resolve threads — only `args.memory.thread` via `resolveThreadIdFromArgs`), `src/dataset.ts` (inline `task` reading `metadata.{threadId,resourceId}` into `agent.generate(input, { memory })`); threads pre-created with `memory.createThread(...)`; scorers registered on `Mastra` to avoid `MASTRA_GET_SCORER_BY_ID_NOT_FOUND`; run via `pnpm ex:all` (examples/evals-with-memory/README.md:15387, examples/evals-with-memory/README.md:15407, examples/evals-with-memory/README.md:15430, examples/evals-with-memory/README.md:15466).

OracleDB (`examples/oracledb`): run is `docker compose up -d --wait` → `cp .env.example .env` → build linked packages (`pnpm turbo build --filter=@mastra/oracledb ...`) → plain `pnpm install` (NOT `--ignore-workspace`, which would drop overrides and break typecheck) → `pnpm dev` → Studio at `http://localhost:4111`; verify agent chat, `MASTRA_THREADS`/`MASTRA_MESSAGES` rows, and Oracle-persisted traces; HNSW needs `VECTOR_MEMORY_SIZE` + container restart per `stores/oracledb/README.md` (examples/oracledb/README.md:16855, examples/oracledb/README.md:16886, examples/oracledb/README.md:16903).

Voice agent (`examples/voice-agent`, Meridian Trades): agent worker (`src/mastra/voice-worker.ts` + `createLiveKitWorker`, per-call memory `thread`=call/`resource`=caller) vs workflow worker (`src/mastra/voice-worker-workflow.ts`, `phoneConversation` workflow run-to-completion per turn with `classifyIntent` triage → `generateResponse` via `pipeAgentReplyToWriter`); plugin worker (`src/mastra/voice-worker-plugin.ts`, customer-owned `voice.AgentSession` + `MastraLLM({ remote: { baseUrl, agentId }, memory })` over HTTP/SSE, `MASTRA_URL`); regulated worker answers with `superRegulated` agent; call paths are new-lead / roof-inspection (`checkServiceArea`) / callback / existing-customer scheduling with `finalizeIntake` reconciliation; memory is working + semantic-recall (`LibSQLVector`, `topK 3`) + observational (fast `gpt-4.1-mini` observer, `onCallEnd` flush, read-only in-loop working memory) (examples/voice-agent/README.md:18373, examples/voice-agent/README.md:18386, examples/voice-agent/README.md:18410).

Sandbox deployer (`examples/sandbox-deployer`) and agent-builder (`examples/agent-builder`) are minimal deploy/build demos with their own setup/deploy/lifecycle and auth/tools/workflows/workspace files respectively (examples/sandbox-deployer/README.md:17560, examples/agent-builder/src/mastra/index.ts:14311).

Truncated in this chunk (contents not fully visible, not guessed): `embedders/voyageai/src/__tests__/integration.test.ts` tail (198 chars), `embedders/voyageai/src/types.ts` `RERANKER_MODEL_INFO` tail (697 chars), `examples/agent/pnpm-lock.yaml`, `examples/agent/src/mastra/agents/index.ts` tail (58 chars), `examples/agent/src/mastra/agents/model-v2-agent.ts` tail, `examples/agent/src/mastra/mcp/server.ts` tail, `examples/agent/src/mastra/tools/index.ts` tail, `examples/agent/src/seed-evaluation.ts` tail, `examples/agent-builder/pnpm-lock.yaml`, `examples/durable-agents/pnpm-lock.yaml`, `examples/evals-with-memory/pnpm-lock.yaml`, `examples/inngest/README.md` activity-planner tail (7031 chars), `examples/sandbox-deployer/pnpm-lock.yaml`, `examples/voice-agent/README.md` memory/latency tail (17778 chars), `examples/voice-agent/pnpm-lock.yaml`, `examples/voice-agent/scripts/summary-smoke.ts` tail.

**Covers:** `embedders/voyageai/**/*`, `examples/**/*` (agent kitchen-sink, agent-builder, durable-agents, evals-with-memory, inngest, oracledb, sandbox-deployer, voice-agent, voice stubs, top-level examples docs)
