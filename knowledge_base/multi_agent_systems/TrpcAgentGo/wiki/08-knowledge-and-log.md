> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Knowledge and Log
**In one sentence:** The `knowledge/` tree implements the full RAG pipeline (sources → documents → chunking → embeddings → vector/graph stores → retriever → tools) and `log/` provides the shared zap-based logging helpers used across it.
## Key points
- `Knowledge` is the agent-facing RAG entry point exposing only `Search(ctx, req) (*SearchResult, error)`, with `SearchRequest{Query, History, UserID, SessionID, MaxResults, MinScore, SearchFilter, SearchMode}` (knowledge/knowledge.go:25, knowledge/knowledge.go:33).
- `BuiltinKnowledge` (knowledge/default.go:57) wires vector store + embedder + query enhancer + reranker + retriever and manages sources via `AddSource` / `ReloadSource` / `RemoveSource` plus `LoadOption` progress/stats reporting (knowledge/default.go:117, knowledge/load_reporter.go:41).
- Chunking centers on `Strategy{ Chunk(doc) }` (knowledge/chunking/chunking.go:34) with four strategies — `FixedSizeChunking`, `MarkdownChunking`, `RecursiveChunking`, `JSONChunking` — sharing validation errors `ErrInvalidChunkSize` / `ErrInvalidOverlap` / `ErrOverlapTooLarge` / `ErrEmptyDocument` / `ErrNilDocument` (knowledge/chunking/errors.go:11).
- `Document{ID, Name, Content, EmbeddingText, Metadata, CreatedAt, UpdatedAt}` (knowledge/document/document.go:19) supports `IsEmpty()` and `Clone()`; `EmbeddingText` overrides `Content` for embedding when set (knowledge/document/document.go:27, knowledge/document/document.go:48).
- `Source` requires `ReadDocuments(ctx)` + `Name()` + `Type()` + `GetMetadata()`, with types `auto/file/dir/repo/url` and readers `text/markdown/json/csv/pdf/docx/proto/go` (knowledge/source/source.go:100, knowledge/source/source.go:37).
- `Embedder` uses dual-layer errors (returned `error` = system failure, empty slice = API failure) plus optional `BatchEmbedder{GetEmbeddings}` with strict order preservation (knowledge/embedder/embedder.go:38, knowledge/embedder/embedder.go:74).
- `VectorStore` defines `Add/Get/Update/Delete/Search/DeleteByFilter/UpdateByFilter/Count/GetMetadata/Close` with `SearchModeHybrid/Vector/Keyword/Filter` and backends `chroma/clickhouse/elasticsearch/inmemory/milvus/pgvector/qdrant/sqlitevec/tcvector` (knowledge/vectorstore/vectorstore.go:21, knowledge/vectorstore/vectorstore.go:228).
- `log/` wraps zap sugared loggers (`Default`, `ContextDefault`) with levels `debug/info/warn/error/fatal`, `SetLevel(string)`, `PanicPrefix = "[PANIC]"`, and opt-in trace via `SetTraceEnabled` / `Tracef` (log/log.go:37, log/log.go:60, log/log.go:215).
---
## Knowledge facade
`Knowledge` is minimal by design — agents call `Search`, everything else is configuration:

```go
type Knowledge interface {
	Search(ctx context.Context, req *SearchRequest) (*SearchResult, error)
}

type SearchRequest struct {
	Query        string
	History      []ConversationMessage
	UserID       string
	SessionID    string
	MaxResults   int
	MinScore     float64
	SearchFilter *SearchFilter
	SearchMode   int
}

type SearchResult struct {
	Document  *document.Document
	Score     float64
	Text      string
	Documents []*Result
}
```

verbatim from `knowledge/knowledge.go:25, knowledge/knowledge.go:33, knowledge/knowledge.go:53` (`ConversationMessage` is an alias of `query.ConversationMessage`, `MetadataFieldPrefix` is re-exported from `source`, knowledge/knowledge.go:66, knowledge/knowledge.go:97).

`BuiltinKnowledge` (knowledge/default.go:57) is the built-in implementation, constructed with functional options (knowledge/default_options.go:1):

| Option | Parameter | Effect |
|---|---|---|
| `WithVectorStore` | `vs vectorstore.VectorStore` | backing store |
| `WithEmbedder` | `e embedder.Embedder` | query/doc embeddings |
| `WithEnableSourceSync` | `enable bool` | source sync on/off |
| `WithQueryEnhancer` | `qe query.Enhancer` | LLM/passthrough enhancement |
| `WithReranker` | `r reranker.Reranker` | reorder search hits |
| `WithRetriever` | `r retriever.Retriever` | override whole pipeline |
| `WithSources` | `sources []source.Source` | initial sources |

Load-time reporting is configured separately via `LoadOption` (knowledge/default_options.go:38):

| Option | Parameter |
|---|---|
| `WithShowProgress` | `show bool` |
| `WithProgressStepSize` | `stepSize int` |
| `WithShowStats` | `show bool` |
| `WithSourceConcurrency` | `n int` |
| `WithDocConcurrency` | `n int` |
| `WithEmbeddingBatchSize` | `n int` |
| `WithRecreate` | `recreate bool` |
| `WithLoadProgressCallback` | `cb LoadProgressCallback` |

Progress events flow through `loadReporter` (knowledge/load_reporter.go:41), which logs `Processed %d/%d doc(s) | source %s | elapsed %s | ETA %s` via `log.InfofContext` (knowledge/load_reporter.go:104) and emits a 30s `loadHeartbeatInterval` heartbeat (knowledge/load_reporter.go:24).

## Chunking
Shared contract and defaults (knowledge/chunking/chunking.go:34, knowledge/chunking/chunking.go:39):

```go
type Strategy interface {
	Chunk(doc *document.Document) ([]*document.Document, error)
}

var (
	defaultChunkSize = 1024
	defaultOverlap   = 0
)
```

Config validation rejects `chunkSize <= 0`, `overlap < 0`, and `overlap >= chunkSize` (knowledge/chunking/chunking.go:44). Chunk IDs derive as `<doc.ID>_<n>`, else `<doc.Name>_<n>`, else `chunk_<n>`, with `MetaChunkIndex` and `MetaChunkSize` (rune count) stamped into metadata (knowledge/chunking/chunking.go:247).

| Strategy | Constructor | Key options |
|---|---|---|
| Fixed-size | `NewFixedSizeChunking(opts ...Option)` (knowledge/chunking/fixed.go:1073) | `WithChunkSize(size)`, `WithOverlap(overlap)`, `WithPreserveLines()`, `WithWhitespaceTrimming()` (knowledge/chunking/fixed.go:1043) |
| Markdown | `NewMarkdownChunking(opts ...MarkdownOption)` | `WithMarkdownChunkSize(size)`, `WithMarkdownOverlap(overlap)`, `WithMarkdownWhitespaceTrimming()` |
| Recursive | `NewRecursiveChunking(opts ...RecursiveOption)` | `WithRecursiveChunkSize(size)`, `WithRecursiveOverlap(overlap)`, `WithRecursiveSeparators(separators []string)`, `WithRecursiveWhitespaceTrimming()` |
| JSON | `NewJSONChunking(opts ...JSONOption)` (knowledge/chunking/json.go:1960) | `WithJSONChunkSize(size)` (sets `minChunkSize = max(size-200, 50)`), `WithJSONMinChunkSize(size)` (knowledge/chunking/json.go:1943) |

Notes grounded in the chunk: `FixedSizeChunking.Chunk` returns `ErrNilDocument`/`ErrEmptyDocument` for nil/empty/whitespace-only docs (knowledge/chunking/fixed.go:1086); short content returns a single chunk (knowledge/chunking/fixed.go:1108); overlap budget is `coreSize = chunkSize - overlap` (knowledge/chunking/fixed.go:1113); overlapped chunks record `MetaOverlappedContentSize` (knowledge/chunking/fixed.go:1205). Default fixed chunking without overlap balances the tail (splits `1024+1` runes into `513 + 511+1`-style halves per test, knowledge/chunking/fixed_test.go:1666). `JSONChunking` defaults are `maxChunkSize: 2000, minChunkSize: 1800` (knowledge/chunking/json.go:1961), parses with `json.Unmarshal` and wraps non-maps as `{"content": …}` (knowledge/chunking/json.go:1975).

## Documents, readers, and transforms
`Document` plus `IsEmpty()`/`Clone()` as quoted above (knowledge/document/document.go:19). Readers live under `knowledge/document/reader/` with a `Reader` interface, a registry, and per-format readers: `text`, `markdown`, `json`, `csv`, `pdf`, `docx`, `proto` (with `internal/codeast/proto` parser/extractor), `golang` (with `internal/codeast/golang` analyzer/parser/extractor), and `python` (with `internal/codeast/python` parser plus `python_parser.py` helper). Each reader package exposes `Reader` + `New(opts ...reader.Option)`.

`Transformer` wraps chunking on both sides (knowledge/transform/transform.go:30):

```go
type Transformer interface {
	Preprocess(docs []*document.Document) ([]*document.Document, error)
	Postprocess(docs []*document.Document) ([]*document.Document, error)
	Name() string
}
```

Concrete transformers are `CharFilter` and `CharDedup` (`transform.NewCharFilter`, `transform.NewCharDedup`), used as `file.New(paths, file.WithTransformers(filter, dedup))` (knowledge/transform/transform.go:8). Flow is `docs → Preprocess → Chunking → Postprocess` (knowledge/transform/transform.go:12).

## Sources
```go
const (
	TypeAuto = "auto"
	TypeFile = "file"
	TypeDir  = "dir"
	TypeRepo = "repo"
	TypeURL  = "url"
)

type Source interface {
	ReadDocuments(ctx context.Context) ([]*document.Document, error)
	Name() string
	Type() string
	GetMetadata() map[string]any
}
```

from `knowledge/source/source.go:37, knowledge/source/source.go:100`. `GraphSource` adds `ReadGraph(ctx, opts ...ReadGraphOption)` returning `*graph.Data`, with `WithReadGraphParseConcurrency(n)` (knowledge/source/source.go:116, knowledge/source/source.go:140). Metadata helpers `GetAllMetadata` / `GetAllMetadataWithoutValues` / `GetAllMetadataKeys` prefix keys with `metadata.` (`MetadataFieldPrefix`, knowledge/source/source.go:160). Chunk/source metadata keys share the `trpc_agent_go_` prefix (`MetaPrefix`), e.g. `MetaChunkIndex`, `MetaChunkSize`, `MetaOverlappedContentSize`, `MetaURI`, `MetaSourceName` (knowledge/source/source.go:62, knowledge/source/source.go:75).

Source packages: `source/auto` (auto-detect), `source/file`, `source/dir`, `source/repo` (incl. `graph_source.go`), `source/url`, plus `source/internal/source` helpers.

## Embedders, vector stores, and search filters
`Embedder` contract quoted in Key points (knowledge/embedder/embedder.go:38); providers are `embedder/gemini`, `embedder/huggingface`, `embedder/ollama`, `embedder/openai` (each with `*_test.go` and example tests; several carry their own `go.mod`).

`VectorStore` method set and `SearchQuery{Query, Vector, Limit, MinScore, Filter, SearchMode}` / `SearchResult{Results []*ScoredDocument}` shapes per `knowledge/vectorstore/vectorstore.go:21, knowledge/vectorstore/vectorstore.go:197`. `UpdateByFilter` accepts `name/content/embedding/metadata.*` but not `id/created_at` (knowledge/vectorstore/vectorstore.go:109). Filter plumbing uses `searchfilter.UniversalFilterCondition` built with `Equal/NotEqual/GreaterThan/LessThan/In/NotIn/Like/Between/And/Or` (knowledge/searchfilter/builder.go:7), and every backend ships a `condition_converter.go` (chroma, clickhouse, elasticsearch, inmemory, milvus, pgvector, qdrant, tcvector, sqlitevec `filter.go`).

## Retriever, query enhancement, and rerankers
`DefaultRetriever` runs a fixed 6-step pipeline (knowledge/retriever/default.go:77): (1) optional `queryEnhancer.EnhanceQuery`, (2) `embedder.GetEmbedding`, (3) `vectorStore.Search`, (4) convert to reranker results, (5) optional `reranker.Rerank`, (6) convert back. Options are `WithEmbedder/WithVectorStore/WithQueryEnhancer/WithReranker` (knowledge/retriever/default.go:37). Query enhancement is skipped for empty-text filter-only searches (knowledge/retriever/default.go:150).

Enhancers implement `query.Enhancer{ EnhanceQuery(ctx, *Request) (*Enhanced, error) }` with `Request{Query, History, UserID, SessionID}`; implementations are `LLMEnhancer` (`NewLLMEnhancer(m model.Model, opts ...LLMEnhancerOption)`, `WithSystemPrompt`) and `PassthroughEnhancer` (returns the query unchanged). Rerankers implement `Rerank(ctx, *Query, []*Result)`; implementations are `reranker/topk` (`WithK(k)`, `k <= 0` means all, knowledge/reranker/topk/topk.go:24), `reranker/cohere`, and `reranker/infinity` (plus `reranker/internal/httpclient`).

## Graph knowledge, tools, extractors, and internals
`graph.{Node, Edge, Data}` models nodes/edges (edge identity is the `(FromID, ToID, Type)` tuple, knowledge/graph/graph.go:21); `graph.TraverseQuery{StartIDs, Direction(out/in/both), EdgeTypes, MaxDepth, MaxNodes}` drives traversal (knowledge/graph/query.go:17). `graphstore/age` plus `graph_knowledge*.go` back graph persistence/query.

Agent-facing tools are `tool/searchtool.go`, `tool/codesearchtool.go` (with `tool/code_dedup.go`), and `tool/graphtool.go`. Supporting pieces: `knowledge/query/`, `knowledge/ocr/` (`ocr.go` + `tesseract/` backend), `knowledge/extractor/` (`extractor.go` + `docling/`), `knowledge/internal/{codeast, embedder, encoding, loader, transform}` — including `encoding.SmartProcessText` / `SafeSplitBySize` / `RuneCount` used by chunking (knowledge/chunking/chunking.go:62, knowledge/chunking/chunking.go:192) and `loader.Stats` used by `loadReporter` (knowledge/load_reporter.go:50).

## Log
Zap-backed package (log/log.go:13) with two sugared loggers (`Default`, `ContextDefault`, log/log.go:60) sharing one `zap.AtomicLevel` defaulting to info (log/log.go:52). Level constants and setter (log/log.go:37, log/log.go:79):

| Constant | Value |
|---|---|
| `LevelDebug` | `"debug"` |
| `LevelInfo` | `"info"` |
| `LevelWarn` | `"warn"` |
| `LevelError` | `"error"` |
| `LevelFatal` | `"fatal"` |

`SetLevel(unknown)` falls back to info (verified in log/level_test.go:27). The `Logger` interface (log/log.go:102) mirrors `trpc-a2a-go/log.Logger` so `log.Default = Default` compiles (log/log.go:76). Per-level package functions plus `*Context` variants exist for `Debug/Info/Warn/Error/Fatal` (e.g. `DebugfContext`, `InfofContext` used by chunking and the loader, knowledge/chunking/chunking.go:66, knowledge/load_reporter.go:104). Trace is gated: `Tracef`/`TracefContext` no-op unless `SetTraceEnabled(true)` (log/log.go:215, log/log.go:231); `PanicPrefix = "[PANIC]"` tags recovered-panic logs (log/log.go:45).

## Truncation note
The chunk embeds 302 source files but several long excerpts are display-truncated (marked `... (truncated, N more characters)`), so only the visible portions were used: `knowledge/chunking/chunking.go`, `markdown.go`, `default.go`, `graph_knowledge_default.go`, `graphstore/age/age.go`, `document/reader/golang` analyzer/extractor/parser, `document/reader/pdf/pdf_reader.go`, `document/reader/proto` readers, `embedder/openai/openai.go`, `vectorstore/*` backends, and the large `*_test.go` files. No claims are made about the hidden tails.

**Covers:** `knowledge/` (chunking, document + readers, embedder, extractor, graph/graphstore, query, reranker, retriever, searchfilter, source, tool, transform, vectorstore, ocr, internal, knowledge.go, default.go, default_options.go, load_reporter.go) and `log/` (log.go, level_test.go, log_test.go)
