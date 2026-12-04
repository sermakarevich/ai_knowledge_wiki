> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# memory-and-model
**In one sentence:** `memory/` provides pluggable persistent-memory services (in-memory, ChromaDB, mem0, SQL/vector stores) with LLM-driven extraction, and `model/` provides the unified `Model` interface plus provider adapters and resilience wrappers.
## Key points
- `memory.Service` defines the full CRUD contract (`AddMemory`, `UpdateMemory`, `DeleteMemory`, `ClearMemories`, `ReadMemories`, `SearchMemories`, `Tools`, `EnqueueAutoMemoryJob`, `Close`) over `memory.Entry`/`memory.Memory` with `KindFact`/`KindEpisode` kinds (memory/memory.go:16960).
- `model.Model.GenerateContent(ctx, request)` returns `(<-chan *Response, error)` with dual-layer errors (function-level `error` vs `Response.Error`) and optional `GenerateContentIter` streaming extension (model/model.go:49120).
- ChromaDB service stores memories as embeddings plus versioned metadata (`schemaVersion=1`, `app_name`, `user_id`, `kind`, `event_time_ns`, `created_at_ns`) and enforces cosine-only index, ownership, and per-scope limits (memory/chromadb/record.go:2585, memory/chromadb/service.go:4308).
- ChromaDB `apiClient` retries only transient transport errors and 429/502/503/504 with full-jitter backoff honoring `Retry-After`, redacts `X-Chroma-Token`/`Authorization` secrets, and restricts redirects to same-origin HTTPS (memory/chromadb/client.go:392).
- `extractor.MemoryExtractor` turns conversations into `Operation{add,update,delete,clear}` tool calls gated by `Checker`/`ShouldExtract` and `UpdatePolicy{merge_similar,preserve_history,append_only}` with opt-in assistant-episode extraction (memory/extractor/extractor.go:6787, memory/extractor/policy.go:7842).
- `AutoMemoryWorker` async pipeline (scan delta since `memory:last_extract_at`, extract, reconcile, apply) supports dedup/merge thresholds, append-only conversion, and enabled-tools filtering shared by inmemory and ChromaDB services (memory/internal/memory/auto.go:10005).
- `model/provider` registers `openai|anthropic|gemini|ollama|hunyuan` and builds clients via `Model(providerName, modelName, opt...)`, while `failover` falls back before first non-error chunk and `hedge` races candidates (model/provider/provider.go:53810, model/failover/failover.go:38340).
---
## memory/ core contract
Verbatim tool names and session keys (memory/memory.go:16828):
```go
AddToolName    = "memory_add"
UpdateToolName = "memory_update"
DeleteToolName = "memory_delete"
ClearToolName  = "memory_clear"
SearchToolName = "memory_search"
LoadToolName   = "memory_load"
SessionStateKeyAutoMemoryLastExtractAt = "memory:last_extract_at"
SessionStateKeyMemoryMode = "memory:mode"
MemoryModePolluted = "polluted"
```
Verbatim core types (memory/memory.go:16960):
```go
type Metadata struct {
    Kind         Kind
    EventTime    *time.Time
    Participants []string
    Location     string
}
type Memory struct {
    Memory string `json:"memory"`
    Topics []string `json:"topics,omitempty"`
    LastUpdated *time.Time `json:"last_updated,omitempty"`
    Kind Kind `json:"kind,omitempty"`
    EventTime *time.Time `json:"event_time,omitempty"`
    Participants []string `json:"participants,omitempty"`
    Location string `json:"location,omitempty"`
}
type Entry struct {
    ID string `json:"id"`
    AppName string `json:"app_name"`
    Memory *Memory `json:"memory"`
    UserID string `json:"user_id"`
    CreatedAt time.Time `json:"created_at"`
    UpdatedAt time.Time `json:"updated_at"`
    Score float64 `json:"score,omitempty"`
}
```
Exact option names: `WithMetadata(m *Metadata) AddOption`, `WithUpdateMetadata(m *Metadata) UpdateOption`, `WithUpdateResult(result *UpdateResult) UpdateOption`, `WithSearchOptions(s SearchOptions) SearchOption` (memory/memory.go:16860). `SearchOptions` fields: `Query`, `Kind`, `TimeAfter`, `TimeBefore`, `MaxResults`, `SimilarityThreshold`, `OrderByEventTime`, `KindFallback`, `Deduplicate`, `HybridSearch`, `HybridRRFK` (memory/memory.go:17080).

## memory/inmemory
`MemoryService` keeps `apps map[string]*appMemories` with `memories map[userID]map[memoryID]*memory.Entry` under `sync.RWMutex`, generates IDs via `imemory.GenerateMemoryID(memoryObj, appName, userID)`, enforces `memoryLimit`, and delegates search to `imemory.SearchEntries` (memory/inmemory/service.go:8992). Options table:

| Option | Default | Effect |
|---|---|---|
| `WithMemoryLimit(limit)` | `imemory.DefaultMemoryLimit` | per-user cap; `AddMemory` errors `memory limit exceeded` (memory/inmemory/options.go:8777) |
| `WithMinSearchScore(score)` | `imemory.DefaultSearchMinScore` (0.3) | keyword-score floor; negative ignored (memory/inmemory/options.go:8785) |
| `WithMaxResults(n)` | `imemory.DefaultMaxSearchResults` (10); `0` disables cap | truncates keyword results (memory/inmemory/options.go:8796) |
| `WithCustomTool(name, creator)` / `WithToolEnabled(name, enabled)` | `imemory.AllToolCreators` / `DefaultEnabledTools` | invalid names or nil creator ignored (memory/inmemory/options.go:8808) |
| `WithExtractor(e)` | nil | enables auto-memory worker + `ApplyAutoModeDefaults` (memory/inmemory/service.go:9002) |
| `WithAsyncMemoryNum` / `WithMemoryQueueSize` / `WithMemoryJobTimeout` | `1` / `10` / `30s` | async worker sizing (memory/internal/memory/auto.go:9877) |

## memory/chromadb
REST-backed `Service` (memory/chromadb/service.go:4135) constructed by `NewService(...ServiceOpt)` (memory/chromadb/service.go:4159), which runs `normalizeAndValidateOptions`, `resolveDatabase`, `preflightChecks`, `loadOrCreateCollection`, `validateCollection`. Defaults (memory/chromadb/options.go:1758):
```go
defaultCollectionName = "memories"
defaultTenant = "default_tenant"
defaultDatabase = "default_database"
defaultMaxResults = 10
defaultSimilarityThreshold = 0.30
defaultHybridCandidateLimit = 1000
defaultRequestTimeout = 10 * time.Second
defaultInitTimeout = 30 * time.Second
defaultReadPageSize = 300
defaultWriteLockStripes = 256
```
Auth/endpoint validation: `baseURL` must be `http|https` without userinfo/query/fragment; remote credentials or custom headers require HTTPS unless loopback; `apiKey` vs `bearer` mutually exclusive; custom `Authorization`/`X-Chroma-Token` require explicit `tenant`+`database` (memory/chromadb/options.go:1930, memory/chromadb/options.go:2010).
CRUD semantics: `ReadMemories` sorts reverse-update-order with `limit` truncation; `AddMemory` embeds content then `storeAddRecord` (create/replace/tombstone-revival) with `ensureCapacity`; `UpdateMemory` may rotate deterministic ID and reports it via `UpdateResult.MemoryID`; rotation commits new ID before retiring old (memory/chromadb/memory.go:901, memory/chromadb/memory.go:1046, memory/chromadb/memory.go:1185).
Record codec: `schemaVersion int64 = 1`, `notDeletedAtNS = 0`, metadata keys `trpc_schema_version|app_name|user_id|kind|topics|has_event_time|event_time_ns|participants|location|created_at_ns|updated_at_ns|deleted_at_ns|trpc_update_token|trpc_replaces_id`; `updateMetadata` writes explicit `null` to clear optional keys while `addMetadata` omits absents (memory/chromadb/record.go:2585, memory/chromadb/record.go:2888).
Search: `SearchMemories` embeds trimmed query, runs dense cosine query (`Score = clampScore(1-distance)`), optional kind-fallback re-query, optional hybrid RRF fusion over `hybridCandidateLimit` records, then dedup/sort/limit (memory/chromadb/search.go:3406, memory/chromadb/search.go:3521).
Wire types: `requestSpec{method, path, body, expectedStatus}`, `getRecordsRequest{IDs, Where, Limit, Offset, Include}`, `queryRecordsRequest{Where, QueryEmbeddings, NResults, Include}`, `addRecordsRequest{IDs, Embeddings, Documents, Metadatas}` (memory/chromadb/types.go:5446).

## memory/extractor
Interface (memory/extractor/extractor.go:6787):
```go
Extract(ctx context.Context, messages []model.Message, existing []*memory.Entry) ([]*Operation, error)
ShouldExtract(ctx *ExtractionContext) bool
SetPrompt(prompt string)
SetModel(m model.Model)
Metadata() map[string]any
```
`Operation{Type, Memory, MemoryID, Topics, MemoryKind, EventTime, Participants, Location}` with `OperationAdd|OperationUpdate|OperationDelete|OperationClear` (memory/extractor/extractor.go:6816). `ExtractionContext{UserKey, Messages, LastExtractAt}` with `CheckMessageThreshold(n)` (`len> n`), `CheckTimeInterval(d)` (nil means first-extraction true), `ChecksAll` (empty=true) / `ChecksAny` (empty=false) (memory/extractor/checker.go:6387). `NewExtractor(m, opts...)` options: `WithPrompt`, `WithChecker`, `WithCheckersAny`, `WithModelCallbacks`, `WithUpdatePolicy`, `WithAssistantEpisodeExtraction` (memory/extractor/memory.go:6936, memory/extractor/assistant.go:5669). Background tools map `memory_add|memory_update|memory_delete|memory_clear` to declaration-only tools; `parseToolCallArgs` requires non-empty `memory` (and `memory_id` for update/delete) and defaults kind to `fact` (memory/extractor/tools.go:8109, memory/extractor/tools.go:8282). Assistant-episode mode adds private tool `memory_assistant_episode` with limits `assistantEpisodeMaxBytes=4096`, `assistantEpisodeRequestMaxPairs=32`, `assistantEpisodeRequestMaxSourceBytes=64KiB`, `assistantEpisodeDeadlineReserve=5s` (memory/extractor/assistant.go:5619).

## memory/internal + backends + tools
`AutoMemoryWorker{config AutoMemoryConfig, operator MemoryOperator}` with `MemoryJob{Ctx, UserKey, Session, LatestTs, Messages}`; reconcile tiers `reconcileSkipScore=0.90`, `reconcileUpdateScore=0.60`, `reconcileJaccardHigh=0.70`, `reconcileJaccardMid=0.40`, `reconcileMinProbeScore=0.30`, `reconcileTopK=3` (memory/internal/memory/auto.go:9973, memory/internal/memory/auto.go:9916). `assistantmemory.Prefix = "Assistant-provided conversation episode: "` capability handshake via `Enabled`/`WorkerConfiguration` (memory/internal/assistantmemory/assistantmemory.go:9753). `updatepolicy` internal type carries extractor policy across package boundary (memory/internal/updatepolicy/updatepolicy.go:12400).
Other backends in chunk: `memory/mem0` (REST client + ingest worker + session scan), `memory/mysql|mysqlvec|postgres|pgvector|redis|sqlite|sqlitevec|tencentdb` (SQL/vector services with per-module `options.go`/`service.go`), `memory/tool` (callable `memory_add/update/delete/clear/search/load` tool adapters). Chunk excerpts for these long backend files are truncated (see note); only names, option/service file layout, and shared `memory.Service` conformance are claimed here.

## model/ core
`Model` + `IterModel` + `Info{Name, ContextWindow}` verbatim (model/model.go:49120):
```go
GenerateContent(ctx context.Context, request *Request) (<-chan *Response, error)
Info() Info
```
`Message{Role, Content, ContentParts, ToolID, ToolName, ToolCalls, ReasoningContent, ReasoningSignature}` with `RoleSystem|RoleUser|RoleAssistant|RoleTool` and helpers `AddFilePath|AddFileData|AddFileURL|AddImageURL|AddImageFilePath|AddAudioURL|AddVideoURL` (model/request.go:54760). `Response` carries `Choice{Index, Message, Delta, FinishReason, Logprobs}`, `Usage`, `TimingInfo{FirstTokenDuration, ReasoningDuration}`, `ResponseError{Type, Message}` with types `stream_error|api_error|flow_error|run_error|cancelled` (model/response.go:55590). Registry helpers: `RegisterModelContextWindow`, `RegisterModelContextWindows`, `LookupModelContextWindow` (model/registry.go:54505). `provider.Model(providerName, modelName, opt...)` with `Register(name, Provider)` / `Get(name)` (model/provider/provider.go:53830).

## model/ providers and resilience
Providers present in chunk: `model/openai` (chat/SSE/batch, variants, token tailoring), `model/anthropic` (incl. adaptive thinking), `model/gemini` (accumulator, thought-signature bypass), `model/ollama`, `model/hunyuan` (+`internal/hunyuan` client), `model/bedrock`, `model/huggingface` (converter+types) — each with `options.go` (`WithAPIKey`, `WithBaseURL/WithHost`, `WithHeaders`, `WithChannelBufferSize`, `WithMaxInputTokens`, `WithContextWindow`, `WithTokenTailoringConfig`, callbacks) and per-provider `*_test.go`. Resilience: `failover.New(opts...)` requires ≥1 non-nil candidate, `Info()` returns primary, `InputTokenBudget` returns smallest candidate budget (model/failover/failover.go:38340); `hedge` races candidates; shared `model/http_client.go`, `model/callbacks.go`, `model/token_tailor.go`, `model/tiktoken`, `model/internal/model/{model_info,token_tailor,max_tokens,callback_recovery}` support context-window lookup and input budgeting. Long provider implementations are truncated in the chunk; only constructor/callback/option surface above is claimed.
Note on truncation: the source chunk truncates code bodies for most files over a few hundred lines (e.g. `memory/chromadb/client.go`, `memory.go`, `options.go`, `record.go`, `search.go`, `service.go`, all `*_test.go`, `memory/internal/memory/auto.go`, `memory.go`, `memory/mysqlvec/service.go`, `memory/postgres/service_test.go`, `model/anthropic/anthropic.go`, `model/openai/openai.go`, `model/huggingface/huggingface_test.go`); this page cites only the visible excerpt lines and does not reconstruct cut bodies.

**Covers:** `memory/memory.go`, `memory/inmemory/options.go`, `memory/inmemory/service.go`, `memory/chromadb/{client,memory,options,record,search,service,types}.go`, `memory/extractor/{extractor,memory,checker,tools,policy,assistant}.go`, `memory/internal/{memory/auto,memory/auto_policy,assistantmemory,updatepolicy}`, `memory/{mem0,mysql,mysqlvec,postgres,pgvector,redis,sqlite,sqlitevec,tencentdb,tool}`, `model/{model,request,response,registry,callbacks,provider,token_tailor}.go`, `model/{openai,anthropic,gemini,ollama,hunyuan,bedrock,huggingface,failover,hedge,tiktoken}`
