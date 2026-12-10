> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Stores and Templates
**In one sentence:** `stores/*` provides the pluggable storage and vector-database adapters (each a `MastraCompositeStore` composed of per-domain classes) plus a shared contract/test harness in `stores/_test-utils`, while `templates/*` provides standalone starter projects scaffolded with `npx create-mastra@latest --template`.
## Key points
- The shared harness in `stores/_test-utils` pins identical semantics across every backend via `createTestSuite(storage)` (`stores/_test-utils/src/factory.ts:60`), `describeFactoryStorageContract(backendName, makeHarness)` (`stores/_test-utils/src/factory-storage-contract.ts:101`), and the vector factory (`stores/_test-utils/src/vector-factory.ts:6`).
- Store-level acceptance is factored into `createClientAcceptanceTests(config)` (`stores/_test-utils/src/client-acceptance.ts:114`), `createMastraStorageTests(config)` (`stores/_test-utils/src/composite-tests.ts:201`), `createConfigValidationTests(config)` (`stores/_test-utils/src/config-validation.ts:609`), and `createDomainDirectTests(config)` (`stores/_test-utils/src/domain-tests.ts:710`).
- SQL adapters expose one composite class per backend (e.g. `PostgresStore extends MastraCompositeStore` in `stores/pg/src/storage/index.ts:60`, `UpstashStore extends MastraCompositeStore` in `stores/upstash/src/storage/index.ts:100`) whose `stores: StorageDomains` map is filled with per-domain classes such as `MemoryPG`, `WorkflowsPG`, `ScoresPG` (`stores/pg/src/storage/index.ts:22`).
- Every adapter accepts a pre-configured client alongside credential configs: `PostgresStore` takes `connectionString | host/port/database/user/password | Pool` (`stores/pg/src/shared/config.ts:37`), `UpstashStore` takes `{ id, client: Redis } | { id, url, token }` (`stores/upstash/src/storage/index.ts:24`), verified by the client-acceptance suite (`stores/_test-utils/src/client-acceptance.ts:75`).
- Vector-only packages follow the same shape, re-exporting `./vector` plus a prompt constant (e.g. `export * from './vector'; export * from './storage'; export { PGVECTOR_PROMPT }` in `stores/pg/src/index.ts:1`, `export { LIBSQL_PROMPT }` in `stores/libsql/src/index.ts:1`).
- Templates are standalone projects under `templates/<name>/` requiring `package.json` (`@mastra/*: latest`), `.env.example`, `README.md`, and `CONTRIBUTING.md` (`templates/README.md:73`), scaffolded via `npx create-mastra@latest --template TEMPLATE_NAME` (`templates/README.md:61`) and exemplified by `template-starter-agent` wiring `PostgresStore`, channels, editor, and observability into `new Mastra({...})` (`templates/template-starter-agent/src/mastra/index.ts:22`).
- The chunk inventories ~1200 files under `stores/` (32 backends including `pg`, `libsql`, `mysql`, `mongodb`, `redis`, `upstash`, `chroma`, `pinecone`, `qdrant`) and ~1495 files under `templates/` (~30 templates); most large domain/adapter bodies are truncated in the chunk and are listed under Truncation note rather than described.
---
## Shared test harness (`stores/_test-utils`)
The `_test-utils` package (`stores/_test-utils/package.json:2`, private `@internal/storage-test-utils`) exports every factory from a single barrel (`stores/_test-utils/src/index.ts:1`):

```
export * from './factory';
export * from './factory-storage-contract';
export * from './domains/observability-vnext';
export * from './domains/memory/messages-list-include-resource-scope';
export * from './domains/knowledge';
export * from './domains/datasets/fidelity';
export * from './vector-factory';
export * from './config-validation';
export * from './client-acceptance';
export * from './domain-tests';
export * from './index-config';
export * from './composite-tests';
export { createSpanQueryTests } from './domains/observability-vnext/span-query';
```

| Factory | Signature | What it checks |
|---|---|---|
| `createTestSuite` | `(storage: MastraStorage, capabilities: TestCapabilities = {})` (`stores/_test-utils/src/factory.ts:60`) | Runs all domain suites (memory, workflows, scores, observability, agents, datasets, background-tasks, experiments, favorites, schedules, channels, tool-provider-connections, skills, workflow-definitions) after `storage.init()` (`stores/_test-utils/src/factory.ts:1`) |
| `describeFactoryStorageContract` | `(backendName: string, makeHarness: () => Promise<FactoryStorageContractHarness>)` (`stores/_test-utils/src/factory-storage-contract.ts:101`) | Pins value normalization, `UniqueViolationError` mapping, keyset pagination, `updateAtomic` serialization identically across dialects on `contract_items` / `contract_sessions` collections (`stores/_test-utils/src/factory-storage-contract.ts:20`) |
| `createClientAcceptanceTests` | `(config: ClientAcceptanceTestConfig)` (`stores/_test-utils/src/client-acceptance.ts:114`) | Store accepts pre-configured `client`, `store.name` is set, `saveThread/getThreadById/deleteThread` round-trip, plus optional client-with-options case (`stores/_test-utils/src/client-acceptance.ts:67`) |
| `createMastraStorageTests` | `(config: CompositeTestConfig = {})` (`stores/_test-utils/src/composite-tests.ts:201`) | `new MastraStorage({ id, default, domains, disableInit })` composition: default-for-all-domains, per-domain overrides, no-default explicit-domains, empty/undefined overrides, `disableInit` (`stores/_test-utils/src/composite-tests.ts:172`) |
| `createConfigValidationTests` | `(config: ConfigValidationTestConfig<TStore>)` (`stores/_test-utils/src/config-validation.ts:609`) | Valid configs do not throw; invalid configs throw matching `expectedError`, unwrapping `MastraError.cause` when `usesMastraError` (`stores/_test-utils/src/config-validation.ts:554`) |
| `createDomainDirectTests` | `(config: DomainTestConfig)` (`stores/_test-utils/src/domain-tests.ts:710`) | `Memory/Workflows/Scores` (+ optional `Datasets`/`Experiments`) domain classes work standalone with a pre-configured client, e.g. `new MemoryLibSQL({ client })` (`stores/_test-utils/src/domain-tests.ts:660`) |
| vector factory | `createBasicOperationsTest / createMetadataFilteringTest / createAdvancedOperationsTest` via `stores/_test-utils/src/vector-factory.ts:6` | Basic ops, metadata filtering, advanced ops, edge cases, error handling, filter operators shared by all vector adapters (`stores/_test-utils/src/domains/vector/index.ts:1`) |

`TestCapabilities` flags (`stores/_test-utils/src/factory.ts:37`) condition the suite per adapter:

| Flag | Meaning |
|---|---|
| `listScoresBySpan` (default true) | Adapter supports listing scores by span |
| `deterministicScorePagination` | Scorer pagination guaranteed newest-first |
| `toolMocks` (default true) | Persists item-level tool mocks; `false` (e.g. MySQL) asserts rejection instead |
| `datasetItemIdentity` (default true) | Identity-aware dataset item insertion |
| `datasetItemPurge` (default true) | Permanent dataset item purge |
| `scopedTraceDeletion` (default false) | `batchDeleteTraces` tenant-scoped deletion via `organizationId`/`resourceId` |

Per-domain suites each take `{ storage: MastraStorage }` and skip when the domain is absent (e.g. `storage.stores?.agents ? describe : describe.skip` in `stores/_test-utils/src/domains/agents/index.ts:9`, same pattern for `channels` in `stores/_test-utils/src/domains/channels/index.ts:7` and `backgroundTasks` in `stores/_test-utils/src/domains/background-tasks/index.ts:9`).

## SQL / document / KV storage adapters (`stores/pg`, `stores/libsql`, `stores/*`)
Each backend package re-exports its storage and vector surfaces from one barrel. Verbatim:

```
export * from './vector';
export * from './storage';
export type { PostgresBaseConfig, PostgresStoreConfig, PgVectorConfig, ConnectionStringConfig, HostConfig, PoolInstanceConfig } from './shared/config';
export { PGVECTOR_PROMPT } from './vector/prompt';
```
(`stores/pg/src/index.ts:1`; LibSQL is identical with `LIBSQL_PROMPT` at `stores/libsql/src/index.ts:1`.)

Base config (`stores/pg/src/shared/config.ts:5`):

```
export interface PostgresBaseConfig {
  id: string;
  schemaName?: string;
  storageIsolationKey?: string;
  readPool?: Pool;
  disableInit?: boolean;
  skipDefaultIndexes?: boolean;
  indexes?: CreateIndexOptions[];
  retention?: RetentionConfig;
}
```

| Config variant | Exact parameters |
|---|---|
| `ConnectionStringConfig` (`stores/pg/src/shared/config.ts:37`) | `connectionString: string; ssl?: boolean \| ConnectionOptions; max?: number; idleTimeoutMillis?: number` |
| `HostConfig` (`stores/pg/src/shared/config.ts:47`) | `host, port, database, user, password, ssl?, max?, idleTimeoutMillis?` |
| `PoolInstanceConfig` (`stores/pg/src/shared/config.ts:61`) | Pre-configured writer `pg.Pool` (+ shared base fields) |

Defaults in `stores/pg/src/storage/index.ts:52`: `DEFAULT_MAX_CONNECTIONS = 20`, `DEFAULT_IDLE_TIMEOUT_MS = 30000`. `PostgresStore` composes `ALL_DOMAINS = [MemoryPG, KnowledgePG, NotificationsPG, ObservabilityPG, ScoresPG, ...]` (`stores/pg/src/storage/index.ts:66`), including `AgentsPG`, `BackgroundTasksPG`, `BlobsPG`, `ChannelsPG`, `DatasetsPG`, `ExperimentsPG`, `FavoritesPG`, `MCPClientsPG`, `MCPServersPG`, `MemoryPG`, `NotificationsPG`, `ObservabilityPG`, `ObservabilityStoragePostgresVNext`, `PromptBlocksPG`, `SchedulesPG`, `ScorerDefinitionsPG`, `ScoresPG`, `SkillsPG`, `ThreadStatePG`, `ToolProviderConnectionsPG`, `WorkflowDefinitionsPG`, `WorkflowsPG`, `WorkspacesPG` (`stores/pg/src/storage/index.ts:22`).

KV-style adapters expose fewer domains. `UpstashStore` (`stores/upstash/src/storage/index.ts:100`):

```
export class UpstashStore extends MastraCompositeStore {
  private redis: Redis;
  stores: StorageDomains;
  constructor(config: UpstashConfig) {
    super({ id: config.id, name: 'Upstash', disableInit: config.disableInit });
    ...
    const scores = new ScoresUpstash({ client: this.redis });
    const workflows = new WorkflowsUpstash({ client: this.redis });
    const memory = new StoreMemoryUpstash({ client: this.redis });
    const backgroundTasks = new BackgroundTasksUpstash({ client: this.redis });
    this.stores = { scores, workflows, memory, backgroundTasks };
  }
  async close(): Promise<void> { }
}
```

`UpstashConfig` (`stores/upstash/src/storage/index.ts:24`) is `{ id: string; disableInit?: boolean } & ({ client: Redis } | { url: string; token: string })`, with empty `url`/`token` rejected by `UpstashStore: url/token is required and cannot be empty` errors. Domain classes are also exported for `MastraStorage` composition: `export { BackgroundTasksUpstash, StoreMemoryUpstash, ScoresUpstash, WorkflowsUpstash }` (`stores/upstash/src/storage/index.ts:1`).

Other backends inventoried in the chunk (per-package `src/storage/*` + `src/vector/*` where applicable): `astra`, `azure-ai-search`, `chroma`, `clickhouse`, `cloudflare`, `cloudflare-d1`, `convex`, `couchbase`, `dsql`, `duckdb`, `dynamodb`, `elasticsearch`, `lance`, `mongodb`, `mssql`, `mysql`, `opensearch`, `oracledb`, `pinecone`, `qdrant`, `redis`, `spanner`, `s3vectors`, `turbopuffer`, `turso`, `upstash`, `valkey`, `vectorize`, `weaviate`. Redis mirrors the Upstash domain set (`StoreMemory`/memory, `Scores`, `Workflows` at `stores/redis/src/storage/domains/memory/index.ts:1`, `stores/redis/src/storage/domains/scores/index.ts:1`, `stores/redis/src/storage/domains/workflows/index.ts:1`) plus `stores/redis/src/cache.ts:1` and `stores/redis/src/storage/store.ts:1`.

## Vector adapters
Vector packages share the `_test-utils` vector factory and each ship `src/vector/filter.ts`, `src/vector/index.ts`, and `src/vector/prompt.ts` (e.g. `stores/astra/src/vector/filter.ts:1`, `stores/astra/src/vector/index.ts:1`, `stores/astra/src/vector/prompt.ts:1`; same trio under `stores/chroma/src/vector/*:1`, `stores/azure-ai-search/src/vector/*:1`, `stores/upstash/src/vector/index.ts:1`). The chunk shows only file headers and test bodies for these; implementation bodies are truncated (see note).

## Project templates (`templates/*`)
`templates/README.md:1` defines the directory as "standalone Mastra project templates". Gateway-first set (`templates/README.md:7`): `template-docs-expert`, `template-browser-agent`, `template-meeting-notes`, `template-company-knowledge`, `template-claw-assistant`, `template-connect-agent`, `template-starter-agent`. Full inventory in the chunk also includes `template-agent-builder`, `template-agent-harness`, `template-browsing-agent`, `template-chat-with-pdf`, `template-chat-with-youtube`, `template-competitor-monitor-jev`, `template-customer-refund-agent`, `template-kyc-customer-onboarding`, `template-organization-intelligence`, `template-genui-data-explorer`, `template-github-review-agent`, `template-deep-search`, `template-csv-to-questions`, `template-text-to-sql`, `template-meeting-notes`, `template-docs-chatbot`, `template-customer-feedback-summarization`, `template-flash-cards-from-pdf`, `template-google-sheets`, `template-docs-expert`, `template-security-incident-triage`, `template-starter-agent`, `weather-agent`, and others.

Required files per template (`templates/README.md:73`):

| File | Rule |
|---|---|
| `package.json` | OpenAI as LLM provider; all `@mastra/*` deps `latest`; `mastra` devDep `latest`; clear `description` |
| `.env.example` | All required env vars/API keys |
| `README.md` | Title, intro, `Why we built this`, `Demo` (Studio + Client SDK/AI SDK UI/CopilotKit/Assistant UI links), `Prerequisites` (OpenAI key), `Quickstart` (`npx create-mastra@latest --template TEMPLATE_NAME`, copy `.env.example` to `.env`, `npm run dev` at `localhost:4111`), `Making it yours`, `About Mastra templates` |
| `CONTRIBUTING.md` | Auto-generated notice; contribute via `templates/TEMPLATE_NAME` in the monorepo |

Reference implementation `template-starter-agent` (`templates/template-starter-agent/src/mastra/index.ts:22`):

```
export const mastra = new Mastra({
  agents: { agent },
  tools: { startScheduleTool, stopScheduleTool },
  workflows: { activityDigestWorkflow },
  channels: hasConnectEnv ? await channels() : undefined,
  storage: new PostgresStore({ id: 'mastra-storage', connectionString: databaseUrl }),
  editor: new MastraEditor({ source: 'code', workflowBuilder: { enabled: true }, ... }),
  logger: new PinoLogger({ name: 'Mastra', level: 'info' }),
  observability: new Observability({ configs: { default: { serviceName: 'starter-agent', ... } } }),
});
```

It requires `DATABASE_URL` (`templates/template-starter-agent/src/mastra/index.ts:14`), derives Studio host/port from `MASTRA_SERVER_URL` (`templates/template-starter-agent/src/mastra/index.ts:22`), seeds a welcome thread via `seedWelcomeThread(mastra)` (`templates/template-starter-agent/src/mastra/index.ts:70`), and ships `agents/agent.ts`, `tools/schedule-tools.ts`, `tools/web-search.ts`, `workflows/activity-digest.ts`, `welcome.ts` (`templates/template-starter-agent/src/mastra/agents/agent.ts:1`, `templates/template-starter-agent/src/mastra/workflows/activity-digest.ts:1`). `template-agent-builder` is the minimal Agent Builder variant with no starter agents/tools/workflows, optional WorkOS/Composio/Slack/Browserbase integrations gated on env vars (`templates/template-agent-builder/README.md:1`, `templates/template-agent-builder/.env.example:1`, `templates/template-agent-builder/src/mastra/index.ts:1`).

## Truncation note
The chunk explicitly marks the following bodies as truncated, so their internals are not described above: `stores/_test-utils/src/composite-tests.ts` (cut at `disableInit` suite), `stores/_test-utils/src/domains/agents/index.ts`, `background-tasks/index.ts`, `datasets/index.ts`, `experiments/index.ts`, `favorites/index.ts`, `knowledge/index.ts`, `memory/messages-list.ts`, `memory/messages-paginated.ts`, `memory/observational-memory.ts`, `memory/threads.ts`, `observability/index.ts`, all of `observability-vnext/` (`index.ts`, `trace-aggregate.ts`, `trace-query.ts`), `schedules/index.ts`, `scores/index.ts`, all of `domains/vector/*`, `workflows/index.ts`, `factory-storage-contract.ts`, `factory.ts` tail, `vector-factory.ts` tail, `stores/astra/*`, `stores/azure-ai-search/*`, `stores/chroma/*`, `stores/clickhouse/*` (memory, observability, v-next modules), `stores/pg/*` (storage domains, vector index), `stores/libsql/*`, `stores/upstash/*` tails, and the bulk of per-template `src/mastra/**` bodies. Only headers, signatures, and fully-visible excerpts cited above are claimed.

**Covers:** `stores/_test-utils`, `stores/pg`, `stores/libsql`, `stores/mongodb`, `stores/redis`, `stores/upstash`, `stores/astra`, `stores/azure-ai-search`, `stores/chroma`, `stores/clickhouse`, `stores/cloudflare`, `stores/cloudflare-d1`, `stores/convex`, `stores/couchbase`, `stores/dsql`, `stores/duckdb`, `stores/dynamodb`, `stores/elasticsearch`, `stores/lance`, `stores/mssql`, `stores/mysql`, `stores/opensearch`, `stores/oracledb`, `stores/pinecone`, `stores/qdrant`, `stores/spanner`, `stores/s3vectors`, `stores/turbopuffer`, `stores/turso`, `stores/valkey`, `stores/vectorize`, `stores/weaviate`, `templates/` (README + all `template-*` projects)
