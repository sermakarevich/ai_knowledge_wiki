[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# pkg
**In one sentence:** `pkg/` holds Hatchet's shared Go libraries — analytics batching/reporting, auth (sessions, JWT, OAuth, RBAC), config, repository/SQLC data access, scheduling, worker/client runtimes, and cross-cutting utilities.
## Key points
- `pkg/analytics` batches high-throughput `Count` events in an `Aggregator` keyed by resource/action/tenant/token plus hashed properties, flushing periodically via `FlushFunc` (pkg/analytics/aggregating.go:82, pkg/analytics/aggregating.go:101, pkg/analytics/aggregating.go:125).
- The `Analytics` interface defines `Enqueue/Count/Identify/Tenant/Group/IsFeatureEnabled/Close`, with `Resource`/`Action`/`Source` string enums, context-key helpers, `DistinctID` precedence (user > token > tenant), and a `NoOpAnalytics` fallback (pkg/analytics/analytics.go:895, pkg/analytics/analytics.go:810, pkg/analytics/analytics.go:951).
- `pkg/analytics/posthog` implements `Analytics` over `posthog-go`, embeds an `Aggregator`, merges `source` into counted events, and emits `count` plus `aggregate_first_event_at`/`aggregate_last_event_at` on flush (pkg/analytics/posthog/posthog.go:1048, pkg/analytics/posthog/posthog.go:1055, pkg/analytics/posthog/posthog.go:1174).
- `pkg/auth/cookie` persists Gorilla sessions in Postgres (`http_sessions` via `UserSessionRepository`): `NewUserSessionStore` requires a repo plus cookie domain and an even number of secrets, and `Save` with `MaxAge < 0` deletes the DB row and clears the browser cookie (pkg/auth/cookie/sessionstore.go:1461, pkg/auth/cookie/sessionstore.go:1536, pkg/auth/cookie/sessionstore.go:1654).
- Tenant API tokens are Tink JWTs carrying `token_id`/`server_url`/`grpc_broadcast_address` claims; `ValidateTenantToken` verifies signature, issuer/audience, server-URL match, DB existence, revocation, and expiry (default 90 days) (pkg/auth/token/token.go:2516, pkg/auth/token/token.go:2521, pkg/auth/token/token.go:2550, pkg/auth/token/token.go:2696).
- `pkg/auth` also covers Tink exchange tokens (`tenant_id` claim + subject user ID), Google/GitHub/Slack OAuth configs with fixed callback paths, and YAML RBAC validated against the OpenAPI spec (pkg/auth/exchangetoken/token.go:2038, pkg/auth/oauth/configs.go:2285, pkg/auth/rbac/rbac.go:2365, pkg/auth/rbac/rbac.go:2482).
- `pkg/authmode` selects auth behavior at compile time (`IsDisabled` true only under the `authdisabled` build tag) with an embedded EC256 keyset and one pinned long-lived token; `pkg/cleanup` runs ordered shutdown functions with a 15s `TimeLimit` and deferred log draining (pkg/authmode/authdisabled.go:3122, pkg/authmode/token.go:3266, pkg/cleanup/cleanup.go:3293, pkg/cleanup/cleanup.go:3314).
- Most of `pkg/` (client, repository, scheduling, worker, sqlcv1, operator, config/server, etc.) is present in the chunk only as file headers with truncated bodies — 109 files were cut (see Truncated section) so their internals are not described here (13-pkg.md:4473, 13-pkg.md:19421, 13-pkg.md:33567, 13-pkg.md:85520, 13-pkg.md:67155).
---
## Analytics: aggregator
Non-blocking counter batching intended to be embedded in an `Analytics` implementation (pkg/analytics/aggregating.go:84).

```go
type FlushFunc func(resource Resource, action Action, tenantID uuid.UUID, tokenID *uuid.UUID, count int64, firstEventAt, lastEventAt time.Time, properties Properties)
```
(pkg/analytics/aggregating.go:82)

```go
func NewAggregator(l *zerolog.Logger, enabled bool, interval time.Duration, maxKeys int64, fn FlushFunc) *Aggregator {
```
(pkg/analytics/aggregating.go:101) — defaults `interval` to 60 minutes when `0` and `maxKeys` to 500 when `<= 0` (pkg/analytics/aggregating.go:101).

```go
func (a *Aggregator) Count(resource Resource, action Action, tenantID uuid.UUID, tokenID *uuid.UUID, n int64, props ...Properties) {
```
(pkg/analytics/aggregating.go:125) — hashes `Properties` into the bucket key so different feature combinations count separately; `sync.Map.Load` + `atomic.Add` hot path; drops new keys past `maxKeys` with an error log; retries when `flush` evicted the entry (`evictedCount = math.MinInt64 / 2`) (pkg/analytics/aggregating.go:64, pkg/analytics/aggregating.go:125, pkg/analytics/aggregating.go:179).

`Start` ticks `interval` and flushes, `Shutdown` closes `done` and waits then does a final flush; `flush` swaps counts/markers separately so `firstEventAt`/`lastEventAt` are approximate bounds and can be zero or inverted under interleaving (pkg/analytics/aggregating.go:206, pkg/analytics/aggregating.go:229, pkg/analytics/aggregating.go:234).

## Analytics: interface and taxonomy
```go
type Analytics interface {
	Enqueue(ctx context.Context, resource Resource, action Action, resourceId string, properties Properties)
	Count(ctx context.Context, resource Resource, action Action, props ...Properties)
	Identify(userId uuid.UUID, properties Properties)
	Tenant(tenantId uuid.UUID, data Properties)
	Group(groupType string, groupKey string, data Properties)
	IsFeatureEnabled(ctx context.Context, flagKey string, tenantID uuid.UUID, user *FeatureFlagUser, isEnabledIfNoPosthog bool) (bool, error)
	Close() error
}
```
(pkg/analytics/analytics.go:895)

| Group | Values (verbatim) | Source |
|---|---|---|
| `Resource` | `user`, `user-invite`, `tenant`, `api-token`, `workflow`, `event`, `workflow-run`, `task-run`, `durable-task`, `worker`, `rate-limit`, `webhook`, `log`, `stream-event`, `otel-span` | pkg/analytics/analytics.go:812 |
| `Action` | `create`, `revoke`, `accept`, `reject`, `login`, `delete`, `cancel`, `replay`, `list`, `get`, `register`, `subscribe`, `listen`, `release`, `refresh`, `send`, `evict`, `restore`, `branch`, `memo`, `wait-for`, `connect` | pkg/analytics/analytics.go:833 |
| `Source` | `ui`, `api`, `grpc`, `cli` | pkg/analytics/analytics.go:863 |
| Context keys | `api_token_id`, `tenant_id`, `organization_id`, `account_id`, `user_id`, `source`, plus `x-hatchet-source`, `x-hatchet-cli-version`, `x-hatchet-cli-command` | pkg/analytics/analytics.go:872 |

`DistinctID` returns `$user_<uuid>` if userID set, else `$token_<uuid>`, else `$tenant_<uuid>`, else `""`; account ID never contributes (grouping, not actor) (pkg/analytics/analytics.go:951, pkg/analytics/analytics.go:926). `Props(kvs ...interface{})` keeps non-nil values, skips non-string keys, returns nil on odd arg counts (pkg/analytics/analytics.go:967).

## Analytics: PostHog backend
```go
type PosthogAnalyticsOpts struct {
	ApiKey           string
	Endpoint         string
	Logger           *zerolog.Logger
	AggregateEnabled bool
	FlushInterval    time.Duration
	MaxKeys          int64
	ServerURL        string
}
```
(pkg/analytics/posthog/posthog.go:1055)

`NewPosthogAnalytics` errors when `ApiKey`/`Endpoint` empty or `Logger` nil (pkg/analytics/posthog/posthog.go:1065). `Enqueue` builds event `resource:action`, sets `resource_id`, `user_id`/`token_id`/`source`/`server_url`, and PostHog groups `tenant`/`organization`/`account` (pkg/analytics/posthog/posthog.go:1096). `Count` merges caller props with `source` and delegates to `aggregator.Count(..., 1, merged)` (pkg/analytics/posthog/posthog.go:1152). `flushCount` emits `count` plus `aggregate_first_event_at`/`aggregate_last_event_at` (deleting caller-spoofed values; omitting zero times) via `Enqueue` on a background context carrying tenant/token IDs (pkg/analytics/posthog/posthog.go:1174). `IsFeatureEnabled` evaluates by tenant group (plus user email when present) and returns `isEnabledIfNoPosthog` on error or non-bool result (pkg/analytics/posthog/posthog.go:1237).

## Auth: cookie sessions
```go
type UserSessionStoreOpts struct {
	maxAge int
	repo          v1.UserSessionRepository
	cookieSecrets []string
	isInsecure    bool
	cookieDomain  string
	cookieName    string
	logger        *zerolog.Logger
}
```
(pkg/auth/cookie/sessionstore.go:1471) — defaults: `maxAge 86400*30`, secrets `["secret1","secret2"]`, `cookieName "hatchet"` (pkg/auth/cookie/sessionstore.go:1485).

| Option | Effect |
|---|---|
| `WithCookieSecrets(secrets ...string)` | sets `cookieSecrets` (pkg/auth/cookie/sessionstore.go:1498) |
| `WithCookieDomain(domain string)` | sets `cookieDomain` (required) (pkg/auth/cookie/sessionstore.go:1504) |
| `WithCookieName(name string)` | sets `cookieName` (pkg/auth/cookie/sessionstore.go:1510) |
| `WithCookieAllowInsecure(allow bool)` | sets `isInsecure`, controls `Secure: !isInsecure` (pkg/auth/cookie/sessionstore.go:1516) |
| `WithSessionRepository(repo)` | sets repo (required) (pkg/auth/cookie/sessionstore.go:1522) |
| `WithLogger(l)` | diagnostics logger, else discarded (`zerolog.Nop`) (pkg/auth/cookie/sessionstore.go:1530) |

`NewUserSessionStore` fails when repo nil, domain empty, or secrets empty/odd-count, and validates codecs accept 16/24/32-byte secrets; cookie options are `Path "/"`, `MaxAge 86400*30`, `HttpOnly true`, `SameSite LaxMode` (pkg/auth/cookie/sessionstore.go:1536). `New` decodes the session-ID cookie then `load`s the DB row (tolerating `pgx.ErrNoRows` and `expired timestamp`); `save` encodes `session.Values` into `sessionDataJSON{Data}` JSON and creates/updates the row with `ExpiresAt` and `user_id` from `UserSessionKey` (pkg/auth/cookie/sessionstore.go:1608, pkg/auth/cookie/sessionstore.go:1696, pkg/auth/cookie/sessionstore.go:1771). Logout path (`MaxAge < 0`) deletes the row (logging but not failing on delete error) and sets an expired cookie; `ClearingCookie` builds a `MaxAge=-1` cookie populating both `MaxAge` and `Expires` (pkg/auth/cookie/sessionstore.go:1654, pkg/auth/cookie/sessionstore.go:1601).

## Auth: tokens, exchange tokens, OAuth, RBAC
Tenant JWT manager (pkg/auth/token/token.go:2516):
```go
type JWTManager interface {
	GenerateTenantToken(ctx context.Context, tenantId uuid.UUID, name string, internal bool, expires *time.Time) (*Token, error)
	ValidateTenantToken(ctx context.Context, token string) (uuid.UUID, uuid.UUID, error)
}
type TokenOpts struct {
	Issuer               string
	Audience             string
	ServerURL            string
	GRPCBroadcastAddress string
}
type Token struct {
	TokenId   uuid.UUID
	ExpiresAt time.Time
	Token     string
}
```
`GenerateTenantToken` signs via the encryption service and persists via `CreateAPIToken`; `ValidateTenantToken` checks audience/issuer, `token_id` claim, optional `server_url` match, DB row existence/revocation/expiry, and subject==tenant (pkg/auth/token/token.go:2585, pkg/auth/token/token.go:2606). Default expiry is `now + 90*24h` when `expires` nil (pkg/auth/token/token.go:2696).

Exchange tokens (pkg/auth/exchangetoken/token.go:2034):
```go
type ExchangeTokenOpts struct {
	Issuer   string
	Audience string
}
```
`ValidateExchangeToken` requires `tenant_id` string claim (UUID) and subject claim (user UUID) after Tink `VerifyAndDecode` with `ExpectIssuedInThePast` (pkg/auth/exchangetoken/token.go:2069).

OAuth (pkg/auth/oauth/configs.go:2285):
```go
type Config struct {
	ClientID     string
	ClientSecret string
	Scopes       []string
	BaseURL      string
}
```
Endpoints: Google `https://accounts.google.com/o/oauth2/v2/auth` / `https://oauth2.googleapis.com/token`; GitHub `https://github.com/login/oauth/authorize` / `.../access_token`; Slack `https://slack.com/oauth/v2/authorize` / `https://slack.com/api/oauth.v2.access`, with callbacks `BaseURL + /api/v1/users/{google,github,slack}/callback` (pkg/auth/oauth/configs.go:2292, pkg/auth/oauth/configs.go:2301).

RBAC (pkg/auth/rbac/rbac.go:2365): `Role{Inherits *[]string; Permissions *[]string}`, `PermissionMap{Roles}`, `HasPermission` checks direct then inherited roles, `ValidInheritance`/`Validate` check targets exist, `ValidateSpec` requires exact parity between `rbac.yaml` operation IDs and OpenAPI `OperationID`s, `LoadPermissionMap` unmarshals YAML then validates (pkg/auth/rbac/rbac.go:2403, pkg/auth/rbac/rbac.go:2421, pkg/auth/rbac/rbac.go:2445, pkg/auth/rbac/rbac.go:2482).

## Authmode and cleanup
Build-tag split: `authdisabled` build sets `IsDisabled = true` and embeds `keyset/private_ec256.key`, `keyset/public_ec256.key`, `keyset/token.jwt` (trimmed); default build sets `IsDisabled = false` and returns nil/empty (pkg/authmode/authdisabled.go:3122, pkg/authmode/default.go:3149). Pinned embedded-token claims (pkg/authmode/token.go:3266): `EmbeddedTokenIssuer/Audience/ServerURL = "http://localhost:8888"`, `EmbeddedTokenGRPCAddress = "localhost:7077"`, `EmbeddedTokenTenantID = "707d0855-80ab-4e1f-a156-f1c4546cbf52"`, `EmbeddedTokenID = "0a0a0a0a-0000-4000-8000-000000000001"`. `pkg/authmode/keyset/gen/main.go` regenerates `token.jwt` (issued 2024-01-01, expires 2100-01-01) via `go run ./pkg/authmode/keyset/gen` (pkg/authmode/keyset/gen/main.go:3168).

Cleanup (pkg/cleanup/cleanup.go:3293):
```go
type Cleanup struct {
	logger    *zerolog.Logger
	Fns       []CleanupFn
	TimeLimit time.Duration
}
```
`New` sets empty `Fns` and `TimeLimit 15s`; `Add(fn, name)` appends; `Run` buffers log lines, runs fns in registration order, promotes logs to error on deadline, and waits for the logger drain before returning (pkg/cleanup/cleanup.go:3299, pkg/cleanup/cleanup.go:3307, pkg/cleanup/cleanup.go:3314).

## Legacy client action listener (fully visible excerpt)
Deprecated v0 package (use `sdks/go`); `ListenerStrategy` `v1` (legacy `Listen`) vs `v2` (`ListenV2`) with automatic fallback to `v1` on `Unimplemented` (pkg/client/action_listener.go:3403, pkg/client/action_listener.go:3428, pkg/client/action_listener.go:3550). `Actions` spawns a 4s heartbeat loop (100ms ticker, warns when actual interval exceeds expected by >1s) and an action loop over a `ReconnectingStream` mapping `START_STEP_RUN`/`CANCEL_STEP_RUN`/`START_GET_GROUP_KEY`/`START_BATCH` to `Action` (pkg/client/action_listener.go:3452, pkg/client/action_listener.go:3464, pkg/client/action_listener.go:3610).

## Truncated in chunk — not verified here
The chunk lists 485 files under `pkg/`; the following 109 had their bodies cut with `... (truncated, N more characters)` markers, so only their paths/line-counts are evidenced and their behavior is intentionally not described (chunk lines are the trunc-marker lines):

`pkg/analytics/aggregating_test.go:796`, `pkg/client/admin.go:4473`, `pkg/client/client.go:4900`, `pkg/client/cloud/rest/gen.go:5258`, `pkg/client/dispatcher.go:6185`, `pkg/client/durable_listener_test.go:6876`, `pkg/client/durable_task_listener.go:7277`, `pkg/client/durable_task_listener_test.go:7757`, `pkg/client/listener.go:9008`, `pkg/client/listener_reconnect_invariant_test.go:9493`, `pkg/client/listener_test.go:9901`, `pkg/client/mocks_test.go:10391`, `pkg/client/operatorclient/acks_test.go:10794`, `pkg/client/operatorclient/actions.go:11237`, `pkg/client/operatorclient/client.go:11644`, `pkg/client/operatorclient/session.go:12305`, `pkg/client/operatorclient/session_test.go:12728`, `pkg/client/operatore2e/operator_e2e_test.go:13116`, `pkg/client/streaming/listen_test.go:15168`, `pkg/client/streaming/reconnecting_stream_test.go:16074`, `pkg/config/cli/profilestore/store.go:17839`, `pkg/config/cli/profilestore/store_test.go:18286`, `pkg/config/cli/profilestore/writer_test.go:18622`, `pkg/config/loader/loader.go:19421`, `pkg/config/server/server.go:20351`, `pkg/operator/dagoperator/dag.go:25949`, `pkg/operator/dagoperator/dag_test.go:26601`, `pkg/operator/dagoperator/e2e/cancel_test.go:26970`, `pkg/operator/dagoperator/operator.go:27347`, `pkg/operator/hostgrpc/durable.go:28072`, `pkg/operator/hostgrpc/durable_test.go:28435`, `pkg/operator/hostgrpc/host.go:28813`, `pkg/operator/hostgrpc/host_test.go:29286`, `pkg/operator/hostgrpc/session.go:29738`, `pkg/operator/operator.go:30406`, `pkg/operator/safeclient/safeclient.go:31762`, `pkg/repository/durable_events.go:33567`, `pkg/repository/durable_events_test.go:34030`, `pkg/repository/match.go:36307`, `pkg/repository/match_scope_test.go:36870`, `pkg/repository/olap.go:38002`, `pkg/repository/olap_operator_dag_test.go:38341`, `pkg/repository/olap_status_update_test.go:38965`, `pkg/repository/payloadstore.go:40035`, `pkg/repository/scheduler_concurrency.go:42068`, `pkg/repository/scheduler_queue.go:42904`, `pkg/repository/scheduler_queue_test.go:43314`, `pkg/repository/sqlcv1/concurrency-overwrite.go:45388`, `pkg/repository/sqlcv1/concurrency.sql:45798`, `pkg/repository/sqlcv1/concurrency.sql.go:46147`, `pkg/repository/sqlcv1/durable_event_log.sql:47251`, `pkg/repository/sqlcv1/durable_event_log.sql.go:47532`, `pkg/repository/sqlcv1/matches-overwrite.go:49627`, `pkg/repository/sqlcv1/matches.sql.go:50297`, `pkg/repository/sqlcv1/models.go:50760`, `pkg/repository/sqlcv1/olap-overwrite.go:51509`, `pkg/repository/sqlcv1/olap.sql:51924`, `pkg/repository/sqlcv1/olap.sql.go:52312`, `pkg/repository/sqlcv1/payload-store.sql.go:54045`, `pkg/repository/sqlcv1/queue.sql:54899`, `pkg/repository/sqlcv1/queue.sql.go:55323`, `pkg/repository/sqlcv1/rate_limits.sql.go:55982`, `pkg/repository/sqlcv1/streams.sql:56960`, `pkg/repository/sqlcv1/streams.sql.go:57307`, `pkg/repository/sqlcv1/sync.sql.go:57919`, `pkg/repository/sqlcv1/tasks-overwrite.go:58296`, `pkg/repository/sqlcv1/tasks.sql:58712`, `pkg/repository/sqlcv1/tasks.sql.go:59083`, `pkg/repository/sqlcv1/tenant_limits.sql.go:60189`, `pkg/repository/sqlcv1/tenants.sql:60612`, `pkg/repository/sqlcv1/tenants.sql.go:61050`, `pkg/repository/sqlcv1/ticker.sql.go:61915`, `pkg/repository/sqlcv1/users.sql.go:62894`, `pkg/repository/sqlcv1/workers.sql:63726`, `pkg/repository/sqlcv1/workers.sql.go:64121`, `pkg/repository/sqlcv1/workflow_schedules.sql.go:64778`, `pkg/repository/sqlcv1/workflows.sql:65230`, `pkg/repository/sqlcv1/workflows.sql.go:65673`, `pkg/repository/streams.go:66015`, `pkg/repository/streams_repository_test.go:66630`, `pkg/repository/task.go:67155`, `pkg/repository/tenant.go:68784`, `pkg/repository/tenant_limit.go:70035`, `pkg/repository/trigger.go:70899`, `pkg/repository/worker.go:72621`, `pkg/repository/worker_action_hash_test.go:73280`, `pkg/repository/workflow.go:74022`, `pkg/repository/workflow_schedules.go:74927`, `pkg/scheduling/v1/batch_scheduler.go:75798`, `pkg/scheduling/v1/batch_scheduler_test.go:76366`, `pkg/scheduling/v1/concurrency/dynamic_max_runs_test.go:77727`, `pkg/scheduling/v1/concurrency/strategy.go:79708`, `pkg/scheduling/v1/concurrency_integration_test.go:81345`, `pkg/scheduling/v1/dynamic_max_runs_integration_test.go:81673`, `pkg/scheduling/v1/lease_manager.go:82169`, `pkg/scheduling/v1/queuer.go:83959`, `pkg/scheduling/v1/queuer_test.go:84332`, `pkg/scheduling/v1/rate_limit_test.go:85129`, `pkg/scheduling/v1/scheduler.go:85520`, `pkg/scheduling/v1/scheduler_shape_bench_test.go:86532`, `pkg/scheduling/v1/scheduler_test.go:86920`, `pkg/scheduling/v1/shared_concurrency_integration_test.go:87305`, `pkg/scheduling/v1/tenant_manager.go:88509`, `pkg/testing/harness/engine.go:90055`, `pkg/v1/task/task.go:92585`, `pkg/v1/workflow/declaration.go:93194`, `pkg/worker/context.go:94761`, `pkg/worker/worker.go:95941`, `pkg/worker/workflow.go:96297`.

**Covers:** `pkg/analytics`, `pkg/auth/cookie`, `pkg/auth/exchangetoken`, `pkg/auth/oauth`, `pkg/auth/rbac`, `pkg/auth/token`, `pkg/authmode`, `pkg/cleanup`, `pkg/client/action_listener.go` (fully evidenced above); plus header-only evidence for `pkg/client`, `pkg/cmdutils`, `pkg/config`, `pkg/constants`, `pkg/encryption`, `pkg/errors`, `pkg/grpc`, `pkg/integrations`, `pkg/listener`, `pkg/loadtest`, `pkg/logger`, `pkg/migratediag`, `pkg/o11yusage`, `pkg/operator`, `pkg/random`, `pkg/randomticker`, `pkg/repository`, `pkg/scheduling`, `pkg/security`, `pkg/telemetry`, `pkg/testing`, `pkg/v1`, `pkg/validator`, `pkg/worker` (component header lists 485 source files at 13-pkg.md:5).
