> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Session and Skill

**In one sentence:** `session/` persists conversational state, events, summaries, tracks, and event windows across pluggable backends, while `skill/` loads SKILL.md skill folders from filesystem or URL roots with scope- and context-aware repositories.

## Key points

- Core `session.Session` carries `ID`, `AppName`, `UserID`, `State StateMap`, `Events []event.Event`, `Tracks`, `Summaries map[string]*Summary`, `CreatedAt`/`UpdatedAt`, plus immutable `Hash` from `"appName:userID:sessionID"` and memory-only `ServiceMeta` (`session/session.go:60-100`).
- State is namespaced by `StateAppPrefix = "app:"`, `StateUserPrefix = "user:"`, `StateTempPrefix = "temp:"`, with `State{Value, Delta}` holding committed vs pending-commit maps (`session/state.go:20-32`).
- Cross-cutting hooks use `AppendEventContext{Context, Session, Event, Key}`, `GetSessionContext{Context, Key, Options}`, `AppendEventHook` and `GetSessionHook` with `next()` chain pattern (`session/hook.go:26-38`).
- Ingestion is forward-compatible via `IngestOptions{Metadata map[string]any, AgentID string, RunID string}`, `WithIngestMetadata`/`WithIngestAgentID`/`WithIngestRunID`, and `Ingestor.IngestSession(ctx, sess, opts ...IngestOption)` (`session/ingestor.go:21-37`, `session/ingestor.go:90-92`).
- Tracks are stored via `Track`, `TrackEvent{Track, Payload, Timestamp}`, `TrackEvents{Track, Events}`, `TracksFromState`, and `TrackService.AppendTrackEvent` (`session/track.go:22-48`).
- Every backend implements the same `session.Service` surface (`CreateSession`, `GetSession`, `ListSessions`, `DeleteSession`, `UpdateAppState`/`ListAppStates`, `UpdateUserState`/`ListUserStates`, `AppendEvent`, summaries, windows); `noop.Service` validates keys/options and persists nothing (`session/noop/service.go:30-110`).
- `skill/` defines a skill as a folder with `SKILL.md` (optional YAML front matter + Markdown body) plus doc files, served through `Repository{Summaries, Get, Path}`, `FSRepository` with `NewFSRepository(roots ...string)` and `Refresh()`, scoped by `SkillScope{AppName, UserID}` / `SkillScopeMode` and filtered per-context by `ContextRepository`/`VisibilityFilter` (`skill/repository.go:40-110`, `skill/scope.go:24-60`, `skill/context_repository.go:14-40`).

---

## Session core (`session/*.go`)

Covers `session/session.go`, `session/hook.go`, `session/ingestor.go`, `session/state.go`, `session/track.go`.

Verbatim core types:

```go
type StateMap map[string][]byte  // session/session.go
const SummaryFilterKeyAllContents = ""  // full-session summary key
```

```go
const (
	StateAppPrefix  = "app:"
	StateUserPrefix = "user:"
	StateTempPrefix = "temp:"
)  // session/state.go

type State struct {
	Value StateMap `json:"value"`
	Delta StateMap `json:"delta"`
}
```

```go
type AppendEventContext struct {
	Context context.Context
	Session *Session
	Event   *event.Event
	Key     Key
}
type GetSessionContext struct {
	Context context.Context
	Key     Key
	Options *Options
}
type AppendEventHook func(ctx *AppendEventContext, next func() error) error
type GetSessionHook func(ctx *GetSessionContext, next func() (*Session, error)) (*Session, error)
```

```go
type IngestOptions struct {
	Metadata map[string]any
	AgentID  string
	RunID    string
}
type IngestOption func(*IngestOptions)
type Ingestor interface {
	IngestSession(ctx context.Context, sess *Session, opts ...IngestOption) error
}
func WithIngestMetadata(metadata map[string]any) IngestOption
func WithIngestAgentID(agentID string) IngestOption
func WithIngestRunID(runID string) IngestOption
```

```go
type Track string
type TrackEvent struct {
	Track     Track           `json:"track"`
	Payload   json.RawMessage `json:"payload"`
	Timestamp time.Time       `json:"timestamp"`
}
type TrackEvents struct {
	Track  Track        `json:"track"`
	Events []TrackEvent `json:"events"`
}
type TrackService interface {
	AppendTrackEvent(ctx context.Context, sess *Session, event *TrackEvent, opts ...Option) error
}
```

```go
func NewSession(appName, userID, sessionID string, options ...SessionOptions) *Session
func HashString(s string) int  // fnv-32a, masked non-negative
func (sess *Session) Clone() *Session
```

## Session backends

Covers `session/inmemory/`, `session/noop/`, `session/sqlite/`, `session/clickhouse/`, `session/mongodb/`, `session/mysql/`, `session/postgres/`, `session/pgvector/`, `session/redis/`, `session/externalization/`.

Common backend surface (all implement `session.Service`; inmemory/redis also implement `TrackService`, `WindowService`, `StateInitializationService`):

| Backend | Entry point | Notes |
|---|---|---|
| `inmemory` | `NewSessionService(options ...ServiceOpt)` (`session/inmemory/service.go`) | `serviceOpts{sessionEventLimit, sessionTTL, appStateTTL, userStateTTL, cleanupInterval, summarizer, asyncSummaryNum, summaryQueueSize, summaryJobTimeout, summaryFilterAllowlist, cascadeFullSessionSummary, appendEventHooks, getSessionHooks}`; `defaultCleanupIntervalSecond = 5 * time.Minute`, `defaultSessionEventLimit = 1000` (`session/inmemory/options.go:68-76`) |
| `noop` | `NewService() *Service` | validates keys, returns transient session / nil / empty; `AppendEvent` only calls `sess.UpdateUserSession(evt, opts...)` (`session/noop/service.go:38-60`, `session/noop/service.go:150-168`) |
| `sqlite` | `service.go` + `init.go`, `options.go`, `session_state.go`, `events.go`, `event_query.go`, `user_state.go`, `summary.go`, `summary_query.go`, `window.go`, `cleanup.go` | file-split SQLite backend |
| `clickhouse` | `NewService(options ...ServiceOpt) (*Service, error)` | `ServiceOpts{sessionEventLimit, dsn, instanceName, extraOptions, enableAsyncPersist, asyncPersisterNum, batchSize, batchTimeout, sessionTTL, appStateTTL, userStateTTL, cleanupInterval, deletedRetention, summarizer, asyncSummaryNum, summaryQueueSize, summaryJobTimeout, summaryFilterAllowlist, cascadeFullSessionSummary, skipDBInit, tablePrefix, appendEventHooks, getSessionHooks}` (`session/clickhouse/options.go:705-752`) |
| `mongodb` / `mysql` / `postgres` / `pgvector` / `redis` | `NewService(...)` per backend `options.go` | each has own `ServiceOpts`/`ServiceOpt` plus `init.go`/`schema.sql`, `service_helper.go`, `summary.go`, `window.go` |

ClickHouse connection options (verbatim, `session/clickhouse/options.go`):

```go
func WithClickHouseDSN(dsn string) ServiceOpt            // "clickhouse://user:password@localhost:9000/sessions?dial_timeout=10s"
func WithClickHouseInstance(instanceName string) ServiceOpt  // DSN has higher priority
func WithExtraOptions(extraOptions ...any) ServiceOpt
func WithEnableAsyncPersist(enable bool) ServiceOpt      // default false
func WithAsyncPersisterNum(num int) ServiceOpt
func WithBatchSize(size int) ServiceOpt
func WithBatchTimeout(timeout time.Duration) ServiceOpt
func WithSessionTTL(ttl time.Duration) ServiceOpt        // 0 = no expiry
func WithAppStateTTL(ttl time.Duration) ServiceOpt
func WithUserStateTTL(ttl time.Duration) ServiceOpt
func WithCleanupInterval(interval time.Duration) ServiceOpt  // Deprecated: native TTL recommended
func WithDeletedRetention(retention time.Duration) ServiceOpt // default 0 = disabled, relies on native TTL
func WithSkipDBInit(skip bool) ServiceOpt
func WithTablePrefix(prefix string) ServiceOpt           // validated by sqldb.MustValidateTablePrefix
func WithAppendEventHook(hooks ...session.AppendEventHook) ServiceOpt
func WithGetSessionHook(hooks ...session.GetSessionHook) ServiceOpt
```

ClickHouse defaults (`session/clickhouse/options.go:691-702,757-766`):

| Constant | Value |
|---|---|
| `defaultSessionEventLimit` | `1000` |
| `defaultCleanupInterval` | `1 * time.Hour` |
| `defaultAsyncPersisterNum` | `10` |
| `defaultChanBufferSize` | `100` |
| `defaultBatchSize` | `100` |
| `defaultBatchTimeout` | `100 * time.Millisecond` |
| `defaultAsyncSummaryNum` | `3` |
| `defaultSummaryQueueSize` | `100` |
| `defaultSummaryJobTimeout` | `60 * time.Second` |
| `defaultAsyncPersistTimeout` | `10 * time.Second` |
| `defaultOptions.deletedRetention` | `0` (disabled, native TTL) |

ClickHouse schema — five `ReplacingMergeTree` tables created from `init.go` templates and mirrored in `schema.sql` (`session/clickhouse/init.go:388-464`, `session/clickhouse/schema.sql:1283-1378`):

| Table | ORDER BY | Version column |
|---|---|---|
| `session_states` (`app_name, user_id, session_id, state JSON, extra_data JSON, created_at, updated_at, expires_at, deleted_at`) | `(app_name, user_id, session_id)` | `updated_at` |
| `session_events` (+ `event_id`, `event JSON`) | `(app_name, user_id, session_id, event_id)` | `updated_at` |
| `session_summaries` (+ `filter_key`, `summary JSON`, `version_at DateTime64(9)`) | `(app_name, user_id, session_id, filter_key)` | `version_at` |
| `app_states` (`app_name, key, value, updated_at, expires_at, deleted_at`) | `(app_name, key)` | `updated_at` |
| `user_states` (+ `user_id`) | `(app_name, user_id, key)` | `updated_at` |

Partitioning: user tables by `(app_name, cityHash64(user_id) % 64)`, app table by `app_name`; `deleted_at` is deliberately NOT in `ORDER BY` so merges collapse soft-deleted rows (`session/clickhouse/init.go:385-386`).

`NewService` startup order (`session/clickhouse/service.go:1451-1530`): apply `defaultOptions` + opts → build storage client from DSN or registered instance (`storage.GetClickHouseInstance`) → prefix table names via `sqldb.BuildTableName` → `initDB` unless `skipDBInit` (30s timeout) → `startAsyncPersistWorker` if `enableAsyncPersist` → `isummary.NewAsyncSummaryWorker` if summarizer present → `startCleanupRoutine` if any TTL set. `Close` stops cleanup, closes event channels, waits on `persistWg`, stops async worker, closes client (`session/clickhouse/service.go:1533-1558`).

Soft-delete + TTL model: deletes are `INSERT ... deleted_at = now` (events/summaries via `INSERT INTO ... SELECT ... FINAL ... AND deleted_at IS NULL`); expiry uses `expires_at` computed by `calculateExpiresAt(ttl)` (nil when TTL ≤ 0); cleanup tests assert 3 soft-delete query+batch round-trips for sessions/events/summaries and 5 `Exec` calls for physical delete across all five tables (`session/clickhouse/cleanup_test.go:78-88`, `session/clickhouse/cleanup_test.go:155-157`).

Externalization wrapper (`session/externalization/externalization.go:5607-5629`):

```go
type Config struct { Enabled bool }
func Wrap(inner session.Service, artifactService artifact.Service, cfg Config) session.Service
// Enabled=false returns inner unchanged; enabled externalizes inline
// image/audio/file payloads to artifact storage on AppendEvent and hydrates on reads.
```

## Session summaries and event windows

Covers `session/summary/*`, `session/internal/summary/*`, `session/internal/summarycontext/*`, `session/internal/summaryscope/*`, `session/internal/window/*`, plus per-backend `summary.go`/`window.go`.

Summarizer options (`session/summary/options.go`):

```go
func WithName(name string) Option
func WithPrompt(prompt string) Option              // must contain {conversation_text}, may contain {previous_summary}
func WithSystemPrompt(prompt string) Option        // must NOT contain {conversation_text}/{previous_summary}
func WithCacheSafeForking(enable bool) Option      // default disabled
func WithCacheSafeForkPrompt(prompt string) Option
func WithMaxSummaryWords(maxWords int) Option      // <=0 = no limit
func WithRequestInputTokenBudget(tokens int) Option // default 70% of context window, cap 8192 when unknown
func WithSkipRecentContext(skipFunc ContextSkipRecentFunc) Option  // (WithSkipRecent deprecated)
```

Backend summary flow (ClickHouse, `session/clickhouse/summary.go:3918-3954,4114-4145,4150-4231`):

```go
func (s *Service) CreateSessionSummary(ctx context.Context, sess *session.Session, filterKey string, force bool) error
func (s *Service) EnqueueSummaryJob(ctx context.Context, sess *session.Session, filterKey string, force bool) error
func (s *Service) GetSessionSummaryText(ctx context.Context, sess *session.Session, opts ...session.SummaryOption) (string, bool)
```

Behavior: no-op nil when no summarizer; reject nil session (`session.ErrNilSession`); enforce `summaryFilterAllowlist` via `NewSummaryDispatchPolicy(...).AllowsFilterKey`; run `isummary.BeginAttempt` / `SummarizeSession` / `persistSessionSummary`; nil in-memory summary records `PersistNoSummary` with no INSERT and no staleness query; stale (boundary-moved-backwards) writes are skipped via `summaryWriteIsStale`/`summaryBoundaryBefore`; `EnqueueSummaryJob` uses `asyncWorker` or falls back to synchronous `CreateSessionSummaryWithCascade` (which cascades to `SummaryFilterKeyAllContents` unless `WithCascadeFullSessionSummary(false)`); `GetSessionSummaryText` checks in-memory first, then DB by `filterKey`, then falls back to full-session summary.

Event windows (`session/clickhouse/window.go:4943-4954`, `session/clickhouse/window.go:4951-5023`):

```go
const eventWindowBatchSize = 64
func (s *Service) GetEventWindow(ctx context.Context, req session.EventWindowRequest) (*session.EventWindow, error)
// validates Key, requires non-empty AnchorEventID, Before/After >= 0;
// loads active session created_at, anchor (role-filtered), then before/after
// neighbor batches ordered by (created_at, event_id); missing session/anchor -> ErrEventWindowAnchorNotFound.
```

## Skill (`skill/*.go`)

Covers `skill/repository.go`, `skill/context_repository.go`, `skill/scope.go`, `skill/state_keys.go`, `skill/state_order.go`, `skill/load_request.go`, `skill/url_root.go`.

Repository model (`skill/repository.go`):

```go
const skillFile = "SKILL.md"
const SkillFile = skillFile
const EnvSkillsRoot = "SKILLS_ROOT"
type Summary struct { Name string; Description string }
type Doc struct { Path string; Content string }
type Skill struct { Summary Summary; Body string; Docs []Doc }
type Repository interface {
	Summaries() []Summary
	Get(name string) (*Skill, error)
	Path(name string) (string, error)
}
type RootedRepository interface { Repository; Roots() []string }
type RefreshableRepository interface { Repository; Refresh() error }
func NewFSRepository(roots ...string) (*FSRepository, error)
func (r *FSRepository) Refresh() error
func (r *FSRepository) Path(name string) (string, error)
func (r *FSRepository) Roots() []string
```

Scan rules: `resolveSkillsRoot` per root, dedupe after `EvalSymlinks`, `WalkDir` for folders containing `SKILL.md`; `parseSummary` failures skipped; name falls back to folder base name when front matter lacks `name`; first occurrence wins on collisions; `Summaries()` revalidates via size+modTime signature and sorts by name; `Get` re-parses full file and attaches non-`SKILL.md` doc files (`skill/repository.go:150-260` chunk excerpt).

Scope (`skill/scope.go`):

```go
type SkillScopeMode string
const (
	SkillScopeNone SkillScopeMode = ""
	SkillScopeApp  SkillScopeMode = "app"
	SkillScopeUser SkillScopeMode = "user"
)
type SkillScope struct { AppName string; UserID string }
type RepositoryProvider interface { Repository(ctx context.Context, scope SkillScope) (Repository, error) }
func NormalizeSkillScopeMode(mode SkillScopeMode) SkillScopeMode  // unknown non-empty -> app
func NewSkillScope(mode SkillScopeMode, appName, userID string) (SkillScope, error)
func ScopePathParts(mode SkillScopeMode, scope SkillScope) ([]string, error)  // apps/{app} | users/{app}/{user}
```

`ScopePathParts` examples: `("app", {weather-bot})` → `["apps", "weather-bot"]`; `("user", {weather-bot, u-1})` → `["users", "weather-bot", "u-1"]`; unsafe segments (e.g. `org/workspace`, `user@example.com`) hashed to `id-<16 hex>` (`skill/scope_test.go:36-58`).

Context-aware access (`skill/context_repository.go`):

```go
type VisibilityFilter func(ctx context.Context, summary Summary) bool
type ContextRepository interface {
	Repository
	SummariesForContext(ctx context.Context) []Summary
	GetForContext(ctx context.Context, name string) (*Skill, error)
	PathForContext(ctx context.Context, name string) (string, error)
}
func NewFilteredRepository(base Repository, filter VisibilityFilter) ContextRepository  // nil base -> nil
func IsContextAwareRepository(repo Repository) bool
func SummariesForContext(ctx context.Context, repo Repository) []Summary  // falls back to Summaries()
func GetForContext(ctx context.Context, repo Repository, name string) (*Skill, error)
func PathForContext(ctx context.Context, repo Repository, name string) (string, error)
// missing skill error: fmt.Errorf("skill %q not found", name)
```

Session-state key helpers (`skill/state_keys.go`, `skill/state_order.go`):

```go
func LoadedKey(agentName string, skillName string) string  // legacy StateKeyLoadedPrefix+skill when agent empty
func DocsKey(agentName string, skillName string) string
func LoadedPrefix(agentName string) string
func DocsPrefix(agentName string) string
func LoadedOrderKey(agentName string) string  // JSON array oldest->newest
func ParseLoadedOrder(raw []byte) []string
func MarshalLoadedOrder(names []string) []byte
func TouchLoadedOrder(names []string, touched ...string) []string
```

Load declarations (`skill/load_request.go`):

```go
var ErrInvalidLoadRequest = errors.New("invalid skill load request")
var ErrSkillUnavailable = errors.New("skill unavailable")
type LoadRequest struct { Name string; Docs []string; IncludeAllDocs bool }
// SKILL.md always loaded; Docs are skill-root-relative; IncludeAllDocs
// mutually exclusive with Docs; same (Name, Docs, IncludeAllDocs) coalesced.
```

URL roots (`skill/url_root.go`, 517 lines): downloads remote `.zip`/tar archives to cache, enforces `maxExtractFileBytes` / `maxExtractTotalBytes` caps and path traversal checks (`extractZipFile`, `extractTarReader`, `addExtractedBytes`, `writeSingleSkillFile` in tail excerpt).

## Truncation note (chunk limits, not repo limits)

Many file bodies were truncated by the chunk distiller (`... (truncated, N more characters)`), so only the visible excerpts above are claimed here. Truncated in the chunk: `session/clickhouse/go.sum`, `session/clickhouse/service.go`, `session/clickhouse/service_extra_test.go`, `session/clickhouse/service_helper.go`, `session/clickhouse/service_helper_test.go`, `session/clickhouse/service_test.go`, `session/clickhouse/session_edge_test.go`, `session/inmemory/service.go`, `session/inmemory/service_test.go`, `session/inmemory/service_ttl_test.go`, `session/inmemory/state_initialization.go`, `session/inmemory/state_initialization_test.go`, `session/inmemory/summary_test.go`, `session/internal/summary/*` (async, cascade_diagnostics, diagnostics, summary, summary_test), `session/mongodb/*`, `session/mysql/*`, `session/postgres/*`, `session/pgvector/*`, `session/redis/*` (nearly all service/track/state/summary/window files), `session/session.go` (tail options/validation), `session/session_test.go`, `session/sqlite/*` (service_helper, service_test, session_state, summary, window), `session/summary/checker.go`, `session/summary/context_test.go`, `session/summary/options.go` (tail), `session/summary/report.go`, `session/summary/safe_prefix.go`, `session/summary/summarizer.go`, `session/summary/summarizer_test.go`, `session/summary/summary.go` tail, `skill/repository_test.go`, `skill/scope.go` tail. Line citations above refer to the inner source-file lines visible in the chunk, not chunk-global line numbers.

**Covers:** `session/session.go`, `session/hook.go`, `session/ingestor.go`, `session/state.go`, `session/track.go`, `session/noop/`, `session/inmemory/`, `session/sqlite/`, `session/clickhouse/`, `session/mongodb/`, `session/mysql/`, `session/postgres/`, `session/pgvector/`, `session/redis/`, `session/externalization/`, `session/summary/`, `session/internal/sessionopt/`, `session/internal/summary/`, `session/internal/summarycontext/`, `session/internal/summaryscope/`, `session/internal/window/`, `skill/repository.go`, `skill/context_repository.go`, `skill/scope.go`, `skill/state_keys.go`, `skill/state_order.go`, `skill/load_request.go`, `skill/url_root.go`
