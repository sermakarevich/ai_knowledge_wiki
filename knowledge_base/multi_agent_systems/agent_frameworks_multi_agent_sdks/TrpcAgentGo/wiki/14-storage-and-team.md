> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Storage and Team

**In one sentence:** `storage/` supplies per-backend client builders, connection options, and named-instance registries for vector, relational, document, and object stores, while `team/` composes multiple agents into coordinator or swarm teams that themselves implement `agent.Agent`.

## Key points

- `storage/chroma` exposes a collection-scoped `ClientInterface` (`Heartbeat`, `GetOrCreateCollection`/`GetCollection`/`DeleteCollection`, `Add`/`Get`/`Update`/`Upsert`/`Delete`, `Query`, `Search`, `Count`, `CollectionInfo`, `MaxBatchSize`, `Close`) over the Chroma v2 REST API, with `ErrSearchNotImplemented` for self-hosted servers lacking `/search` (`storage/chroma/chroma.go:50-101`).
- `storage/elasticsearch` selects an SDK generation by `Version` (`ESVersionV7`/`V8`/`V9`, default unspecified builds v9) via `defaultClientBuilder`/`newClientV7`/`newClientV8`/`newClientV9`, and `WrapSDKClient` adapts `*esv7.Client`/`*esv8.Client`/`*esv9.Client` into the shared storage `Client` (`storage/elasticsearch/elasticsearch.go:1888-1984`).
- Every storage backend repeats the same builder/registry seam: `ClientBuilderOpts` + `ClientBuilderOpt` functional options, `defaultClientBuilder`, injectable `SetClientBuilder`/`GetClientBuilder`, and `Register*Instance`/`Get*Instance` (plus `Unregister`/`List` where present) (`storage/clickhouse/option.go:1802-1829`, `storage/mongodb/mongodb.go:5900-5930`, `storage/qdrant/registry.go:8795-8840`, `storage/s3/registry.go:10524-10581`, `storage/redis/redis.go:9045-9115`).
- `storage/gorm` wraps a shared `*gorm.DB` in a `Client` (`DB()`, `Close()`) where `Close` only closes dialector-opened pools, defaulting `EffectiveOwnsConnection()` to true and requiring `WithOwnsConnection(false)` for caller-owned pools (`storage/gorm/gorm.go:4397-4480`).
- `storage/s3` implements `PutObject`/`GetObject`/`ListObjects`/`DeleteObjects`/`Close` on AWS SDK v2 with paginated `ListObjectsV2`, 1000-key delete batches, and `wrapError` mapping SDK errors to `ErrNotFound`/`ErrBucketNotFound`/`ErrAccessDenied` (`storage/s3/client.go:9307-9520`); `storage/qdrant` wraps `qdrant.NewClient` with `Host`/`Port`/`APIKey`/`UseTLS` options defaulting to `localhost:6334` (`storage/qdrant/client.go:8398-8448`, `storage/qdrant/options.go:8633-8690`).
- `team.Team` implements `agent.Agent` (`Run`, `Info`, `Tools`, `SubAgents`, `FindSubAgent`) in two modes: `ModeCoordinator` (coordinator agent calls members as tools via `New`) and `ModeSwarm` (entry member plus `transfer_to_agent` handoffs via `NewSwarm`) (`team/team.go:13111-13300`).
- Swarm safety and routing are explicit: `SwarmConfig{MaxHandoffs, NodeTimeout, RepetitiveHandoffWindow, RepetitiveHandoffMinUnique}` with `DefaultSwarmConfig()` of `{20, 0, 8, 3}`, `swarmRuntime.OnTransfer` enforcing max-handoff and loop checks, and options `WithCrossRequestTransfer`, `WithSwarmIndependentAgents`, `WithSwarmHandoffInputBuilder` (`team/swarm.go:12815-12900`, `team/runtime.go:11456-11492`, `team/options.go:11280-11340`).

---

## Vector stores (`storage/chroma`, `storage/milvus`, `storage/qdrant`, `storage/tcvector`, `storage/elasticsearch`)

Covers `storage/chroma/chroma.go`, `storage/chroma/client.go`, `storage/milvus/milvus.go`, `storage/qdrant/client.go`, `storage/qdrant/options.go`, `storage/qdrant/errors.go`, `storage/qdrant/registry.go`, `storage/tcvector/tcvector.go`, `storage/elasticsearch/elasticsearch.go`, `storage/elasticsearch/options.go`, `storage/elasticsearch/internal/elasticsearch/`.

Chroma payload types mirror the wire format (verbatim, `storage/chroma/chroma.go:103-246`):

```go
type RecordBatch struct {
	IDs []string
	Embeddings [][]float32
	Documents []string
	Metadatas []map[string]any
}
type GetParams struct {
	IDs []string
	Where map[string]any
	WhereDocument map[string]any
	Include []string
	Limit *int
	Offset *int
}
type QueryParams struct {
	QueryEmbeddings [][]float32 // required
	NResults int
	IDs []string
	Where map[string]any
	WhereDocument map[string]any
	Include []string
}
type SearchParams struct {
	IDs []string
	Filter map[string]any
	Rank map[string]any // rank-expression tree, normally $knn nodes
	Limit int
	Select []string
}
type DeleteParams struct {
	IDs []string
	Where map[string]any
	WhereDocument map[string]any
}
```

Chroma builder options (verbatim names, `storage/chroma/chroma.go:248-307`):

```go
type ClientBuilderOpts struct {
	BaseURL string            // e.g. http://localhost:8000, or polaris://chroma-service
	Transport http.RoundTripper
	Tenant string              // empty -> default_tenant, or Cloud identity when APIKey set
	Database string            // empty -> default_database, or Cloud identity when APIKey set
	APIKey string              // sent as X-Chroma-Token
	Headers map[string]string
	ExtraOptions []any
	SparseVectorIndexKey string
	SparseVectorIndexFunction map[string]any
}
func WithBaseURL(url string) ClientBuilderOpt
func WithTransport(...) ClientBuilderOpt
// + WithTenant / WithDatabase / WithAPIKey / WithHeaders / WithExtraOptions / WithSparseVectorIndex (truncated tail)
```

`httpClient` behavior (`storage/chroma/client.go:744-830`): requests are plain JSON forwarded as-is; record ops address a collection by ID snapshot and fail with `ErrCollectionNotBound` until bound; `defaultClientBuilder` normalizes the base URL with `/api/v2`, clones `http.DefaultTransport` when none is given, sends `APIKey` as `X-Chroma-Token`, and resolves tenant/database from `/auth/identity` when a key is set without explicit scope. Redirects strip custom headers off-origin and are capped at `maxRedirects = 10` (`storage/chroma/client.go:831-851`).

Milvus is a thin options-to-`milvusclient` adapter (`storage/milvus/milvus.go:5325-5468`):

```go
type ClientBuilderOpts struct {
	Address string       // "localhost:19530"
	Username string
	Password string
	DBName string         // "default"
	APIKey string
	DialOptions []grpc.DialOption // default []grpc.DialOption{grpc.WithTimeout(5 * time.Second)}
}
func WithAddress(address string) ClientBuilderOpt
func WithUsername(username string) ClientBuilderOpt
func WithPassword(password string) ClientBuilderOpt
func WithDBName(dbName string) ClientBuilderOpt
func WithAPIKey(apiKey string) ClientBuilderOpt
func WithDialOptions(opts ...grpc.DialOption) ClientBuilderOpt
// defaultClientBuilder errors "milvus address is empty" when Address == ""
```

Qdrant surface (`storage/qdrant/client.go:8398-8448`): `Client` covers `CollectionExists`, `GetCollectionInfo`, `CreateCollection`, `DeleteCollection`, `CreateFieldIndex`, `Upsert`, `Get`, `Delete`, `SetPayload`, `Query`, `Count`, `Scroll`, `Close`; `NewClient(_ context.Context, opts ...ClientBuilderOpt)` defaults `Host`/`Port` to `localhost:6334` and returns `ErrEmptyHost` (`storage/qdrant/errors.go:8538-8545`) on empty host. `WithHost` ignores `""`, `WithPort` ignores values outside `1-65535` (`storage/qdrant/options.go:8649-8690`).

Tencent vector DB (`storage/tcvector/tcvector.go:10784-10900`): `ClientInterface` embeds `tcvectordb.DatabaseInterface` + `tcvectordb.FlatInterface`; `ClientBuilderOpts{HTTPURL, UserName, Key, ExtraOptions}`; `defaultClientBuilder` errors when any of the three is empty and otherwise calls `tcvectordb.NewClient(opts.HTTPURL, opts.UserName, opts.Key, nil)`.

Elasticsearch version dispatch (`storage/elasticsearch/elasticsearch.go:1887-1984`):

```go
func defaultClientBuilder(builderOpts ...ClientBuilderOpt) (any, error) // switch o.Version
func newClientV7(o *ClientBuilderOpts) (*esv7.Client, error)
func newClientV8(o *ClientBuilderOpts) (*esv8.Client, error)
func newClientV9(o *ClientBuilderOpts) (*esv9.Client, error)
func WrapSDKClient(client any) (ielasticsearch.Client, error) // internal-use only
```

| `ClientBuilderOpts` field | Meaning |
|---|---|
| `Version ESVersion` (`"0"`/`"v7"`/`"v8"`/`"v9"`) | unspecified or `v9` builds v9; unknown returns `elasticsearch: unknown version %s` |
| `Addresses []string` | node addresses |
| `Username` / `Password` / `APIKey` / `CertificateFingerprint` | auth material |
| `CompressRequestBody` / `EnableMetrics` / `EnableDebugLogger` | transport flags |
| `RetryOnStatus []int` / `MaxRetries int` | retry policy |
| `ExtraOptions []any` | custom-builder escape hatch |

The per-version adapters (`elasticsearch_v7.go` / `v8.go` / `v9.go`, each 255 lines) implement the same `Client`: `Ping`, `CreateIndex`, `DeleteIndex`, `IndexExists` (`StatusCode == 200`), `IndexDoc`, `GetDoc`, `UpdateDoc`, `DeleteDoc`, `Search`, `Count` (parses `{"count": N}`), `DeleteByQuery`, `Refresh` (`storage/elasticsearch/internal/elasticsearch/elasticsearch_v7.go:2298-2518`).

## Relational and document stores (`storage/clickhouse`, `storage/gorm`, `storage/mongodb`, `storage/mysql`, `storage/postgres`, `storage/redis`)

Covers `storage/clickhouse/clickhouse.go`, `storage/clickhouse/option.go`, `storage/gorm/gorm.go`, `storage/mongodb/mongodb.go`, `storage/mongodb/option.go`, `storage/mysql/mysql.go`, `storage/postgres/postgres.go`, `storage/redis/redis.go`.

Common pattern table:

| Backend | `Client` surface | Builder input | Registry |
|---|---|---|---|
| `clickhouse` | `Exec`, `Query`, `QueryRow`, `QueryToStruct`, `QueryToStructs`, `BatchInsert(ctx, query, fn BatchFn)`, `AsyncInsert`, `Close`; `BatchFn func(batch driver.Batch) error` aborts on non-nil error, sends otherwise; `BatchInsert` aborts on panic and re-panics (`storage/clickhouse/clickhouse.go:1130-1263`) | `ClientBuilderOpts{DSN, ExtraOptions}`; empty DSN errors; `ParseDSN` → `Open` → `Ping`, close on ping failure (`storage/clickhouse/clickhouse.go:1135-1163`) | `clickhouseRegistry`, `RegisterClickHouseInstance` appends, `GetClickHouseInstance` (`storage/clickhouse/option.go:1799-1829`) |
| `gorm` | `DB() *gorm.DB`, `Close()` (no-op for `WithDB` handles or `WithOwnsConnection(false)`) (`storage/gorm/gorm.go:4418-4441`) | `ClientBuilderOpts{DB, Dialector, Config, InstanceName, ExtraOptions, OwnsConnection, OwnsConnectionSet}`; `WithDB` wins over dialector; missing both errors `gorm: dialector is required when db is not provided`; pings unless `DisableAutomaticPing` (`storage/gorm/gorm.go:4456-4508`) | mutex-guarded `gormRegistry`, `RegisterGormInstance` appends, `GetGormInstance` returns a copy (`storage/gorm/gorm.go:4555-4585`) |
| `mongodb` | `InsertOne`, `UpdateOne`/`UpdateMany`, `DeleteOne`/`DeleteMany`, `FindOne`, `Find`, `Aggregate`, `CountDocuments`, `Transaction(ctx, sf TxFunc, ...)`, `Disconnect`, `Indexes`; plus `IndexViewer` (`CreateMany`/`CreateOne`/`DropOne`/`DropAll`) (`storage/mongodb/mongodb.go:5937-5985`) | `ClientBuilderOpts{URI, ExtraOptions}`; empty URI errors; `mongo.Connect` + `Ping`, disconnect on ping failure (`storage/mongodb/mongodb.go:5896-5925`) | `RegisterMongoDBInstance` appends, `GetMongoDBInstance` (`storage/mongodb/mongodb.go:5927-5935`) |
| `mysql` | `Exec`, callback `Query(ctx, next NextFunc, ...)` (`ErrBreak` stops early), `QueryRow`, `Transaction(ctx, fn TxFunc, ...)`, `Close`; `WrapSQLDB(*sql.DB)` is internal-only (`storage/mysql/mysql.go:6985-7070`) | `ClientBuilderOpts{DSN, MaxOpenConns, MaxIdleConns, ConnMaxLifetime, ConnMaxIdleTime, ExtraOptions}`; empty DSN errors; pool knobs applied only when `> 0`; `Ping` then wrap (`storage/mysql/mysql.go:7100-7135`) | `RegisterMySQLInstance` appends, `GetMySQLInstance` (`storage/mysql/mysql.go:7210-7230`) |
| `postgres` | `ExecContext`, `Query(ctx, fn HandlerFunc, ...)` auto-closes rows, `Transaction(ctx, fn TxFunc)` (commit on nil, rollback on error/panic), `Close` (`storage/postgres/postgres.go:7809-7943`) | `ClientBuilderOpts{ConnString, ExtraOptions}` via `WithClientConnString`; empty string errors; `sql.Open("pgx", ...)` + `PingContext` (`storage/postgres/postgres.go:7767-7807`) | `RegisterPostgresInstance` appends, `GetPostgresInstance` (`storage/postgres/postgres.go:7800-7807`) |
| `redis` | returns `redis.UniversalClient` built from `redis.ParseURL(o.URL)` mapped field-by-field into `redis.UniversalOptions` (`storage/redis/redis.go:9032-9075`) | `ClientBuilderOpts{URL, ExtraOptions}`; empty URL errors (`storage/redis/redis.go:9077-9115`) | `RegisterRedisInstance` appends, `GetRedisInstance` (`storage/redis/redis.go:9102-9115`) |

## Object store (`storage/s3`)

Covers `storage/s3/client.go`, `storage/s3/options.go`, `storage/s3/errors.go`, `storage/s3/registry.go`.

```go
type Client interface {
	PutObject(ctx context.Context, key string, data []byte, contentType string) error
	GetObject(ctx context.Context, key string) ([]byte, string, error)
	ListObjects(ctx context.Context, prefix string) ([]string, error)
	DeleteObjects(ctx context.Context, keys []string) error
	Close() error // no-op
}
```

`NewClient` defaults `MaxRetries` to 3 (`defaultMaxRetries`), requires `Bucket` (`ErrEmptyBucket`), falls back to `defaultRegion = "us-east-1"` for custom endpoints, maps `Endpoint` to `BaseEndpoint`, `UsePathStyle`, static credentials, session token, and retry attempts (`storage/s3/client.go:9345-9395`, `storage/s3/options.go:10060-10153`). Option guards: `WithEndpoint`/`WithRegion`/`WithBucket` ignore `""`, `WithCredentials` requires both halves, `WithRetries` requires `n > 0` (`storage/s3/options.go:10075-10153`). Sentinel errors: `ErrEmptyBucket`, `ErrNotFound`, `ErrAccessDenied`, `ErrBucketNotFound` (`storage/s3/errors.go:9938-9959`). Registry overwrites on re-register and returns copies, with `UnregisterS3Instance`/`ListS3Instances` (`storage/s3/registry.go:10524-10581`).

## Team core (`team/doc.go`, `team/options.go`, `team/team.go`)

Covers `team/doc.go`, `team/options.go`, `team/team.go`.

`doc.go` states the model verbatim: a `Team` is itself an `agent.Agent` passable to `runner.NewRunner`; coordinator mode calls members as tools; swarm mode hands off via `transfer_to_agent`; the package prefers composition and safe defaults over surface area (`team/doc.go:11092-11114`).

Coordinator construction (`team/team.go:13170-13240`):

```go
func New(coordinator agent.Agent, members []agent.Agent, opts ...Option) (*Team, error)
// errors: errNilCoordinator ("coordinator is nil"), errEmptyTeamName ("team name is empty"),
// "coordinator does not support AddToolSet"; name = coordinator.Info().Name
func NewSwarm(name string, entryName string, members []agent.Agent, opts ...Option) (*Team, error)
// errors on empty name/entry, entry member not found; calls wireSwarmRoster(members)
func (t *Team) Run(ctx context.Context, invocation *agent.Invocation) (<-chan *event.Event, error)
// dispatches runCoordinator vs runSwarm by Mode
```

Member-tool exposure options (coordinator-only, `team/options.go:11156-11300`):

| Option | Effect |
|---|---|
| `WithDescription(desc)` | team `Info()` description |
| `WithMemberToolSetName(name)` | `ToolSet` name; default `defaultMemberToolSetNamePrefix + teamName` = `"team-members-" + name` |
| `WithMemberToolStreamInner(enabled)` | forward member events to parent flow |
| `WithMemberToolInnerTextMode(mode)` | `InnerTextModeDefault`/`Include`/`Exclude` (alias of `tool.InnerTextMode`) |
| `WithMemberToolConfig(cfg MemberToolConfig)` | sets `StreamInner`, `InnerTextMode`, `SkipSummarization`, `HistoryScope`; `HistoryScopeDefault` (zero value) falls back to `defaultMemberToolHistoryScope = HistoryScopeParentBranch` |

`HistoryScope` values: `HistoryScopeDefault` (zero, use team default), `HistoryScopeIsolated` (members see only tool input), `HistoryScopeParentBranch` (members inherit coordinator branch history, write to sub-branch) (`team/options.go:11164-11185`).

## Swarm mode (`team/swarm.go`, `team/swarm_members.go`, `team/runtime.go`)

Covers `team/swarm.go`, `team/swarm_members.go`, `team/runtime.go`.

Limits config (verbatim, `team/swarm.go:12815-12840`):

```go
type SwarmConfig struct {
	MaxHandoffs int                // transfers per run; 0 = no limit
	NodeTimeout time.Duration      // per-member run after transfer; 0 = none
	RepetitiveHandoffWindow int     // sliding window for loop detection; 0 = off
	RepetitiveHandoffMinUnique int  // min unique agents in window; 0 = off
}
func DefaultSwarmConfig() SwarmConfig // {MaxHandoffs: 20, RepetitiveHandoffWindow: 8, RepetitiveHandoffMinUnique: 3}
```

`swarmRuntime.OnTransfer` increments `handoffs`, rejects with `max handoffs exceeded: %d` past the cap, and rejects repetitive loops with `errRepetitiveHandoff` when the last `window` targets contain fewer than `minUnique` agents (`team/runtime.go:11456-11492`). Session/turn policy (`team/swarm.go:12875-12900`): `swarmSessionScope` (`Default`→`Shared`, `PerAgent` via `WithSwarmIndependentAgents`), `swarmTurnRouting` (`Default`→`Entry`, `TargetTakesOver` via `WithCrossRequestTransfer(true)`); active-agent tracking keys are `SwarmActiveAgentKeyPrefix = "swarm_active_agent:"` and `SwarmTeamNameKey = "swarm_team_name"` (`team/team.go:13330-13345`).

Handoff input rewrite (`team/swarm.go:12842-12855`, `team/options.go:11325-11345`):

```go
type SwarmHandoffInputArgs struct {
	FromAgentName string
	ToAgentName string
	RootInput model.Message
	ParentInput model.Message
	TransferMessage string
}
type SwarmHandoffInputBuilder func(ctx context.Context, args SwarmHandoffInputArgs) (model.Message, error)
// default: target receives the transfer_to_agent message as a user message;
// content without role is normalized to user.
```

Runtime roster mutation (swarm-only, entry member protected, `team/swarm_members.go:12960-13075`):

```go
func (t *Team) UpdateSwarmMembers(members []agent.Agent) error // errNilTeam / errNotSwarmTeam; entry must survive
func (t *Team) AddSwarmMember(member agent.Agent) error
func (t *Team) RemoveSwarmMember(name string) bool // false for nil team, empty name, non-swarm, entry name, unknown
```

## Structure export (`team/structure_export.go`)

Covers `team/structure_export.go`.

`Export(ctx, exportChild)` snapshots the static team graph: root node ID is the escaped team name, kind `NodeKindAgent`; coordinator snapshots are rebased under `teamtrace.NewCoordinatorLayout` with an edge root→coordinator and edges coordinator→each member; swarm snapshots fan out from the root to the entry-routed members (`team/structure_export.go:12290-12453`).

## Truncation note (chunk limits, not repo limits)

Several file bodies were cut by the chunk distiller (`... (truncated, N more characters)`), so only the visible excerpts above are claimed here. Cut in the chunk: `storage/chroma/chroma.go` tail (builder opts past `WithTransport`), `storage/chroma/chroma_test.go`, `storage/chroma/client.go` tail (collection/record ops), `storage/elasticsearch/internal/elasticsearch/elasticsearch_v7_test.go` tail, `elasticsearch_v8_test.go` tail, `elasticsearch_v9_test.go` tail, `storage/milvus/go.sum` (bulk of hashes), `storage/mongodb/mongodb_test.go` tail, `storage/mysql/mysql_test.go` tail, `storage/postgres/postgres_test.go` tail, `storage/s3/client_test.go` tail, `team/runtime.go` tail, `team/runtime_test.go`, `team/structure_export_test.go` tail, `team/team.go` tail, `team/team_test.go`. Line citations above refer to the inner source-file lines visible in the chunk, not chunk-global line numbers.

**Covers:** `storage/chroma/`, `storage/clickhouse/`, `storage/elasticsearch/`, `storage/elasticsearch/internal/elasticsearch/`, `storage/gorm/`, `storage/milvus/`, `storage/mongodb/`, `storage/mysql/`, `storage/postgres/`, `storage/qdrant/`, `storage/redis/`, `storage/s3/`, `storage/tcvector/`, `team/doc.go`, `team/options.go`, `team/team.go`, `team/swarm.go`, `team/swarm_members.go`, `team/runtime.go`, `team/structure_export.go`
