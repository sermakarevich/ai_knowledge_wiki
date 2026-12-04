[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Api
**In one sentence:** The `api/` component is Hatchet's Echo-based REST control plane that authenticates, authorizes, populates, and serves every tenant-scoped operation through generated OpenAPI strict handlers.
## Key points
- AuthN tries strategies in fixed order bearer → custom → cookie and records the winner in `auth_strategy`, short-circuiting only in `authdisabled` builds via `authPreflight` (`api/v1/server/authn/middleware.go:53`, `api/v1/server/authn/middleware.go:119`, `api/v1/server/authn/authdisabled.go:19`).
- AuthZ dispatches on `auth_strategy` (`cookie`/`bearer`/`custom`), enforces verified email, tenant membership plus RBAC, and blocks bearer tokens from `ApiTokenList/Create/UpdateRevoke` (`api/v1/server/authz/middleware.go:46`, `api/v1/server/authz/middleware.go:74`, `api/v1/server/authz/middleware.go:91`).
- Payload visibility is gated by `CanViewPayloads`: API tokens are unrestricted, `OWNER`/`ADMIN` always pass, others need `CanViewPayloads` flag (`api/v1/server/authz/payloads.go:11`).
- RBAC roles form `OWNER → ADMIN → MEMBER → VIEWER` (plus `NOAUTH → MEMBER`) with `AllowedOperations`/`AllowedWriteOperations` bypasses in `authorizeTenantOperations` (`api/v1/server/authz/rbac.yaml:1`, `api/v1/server/authz/middleware.go:202`).
- Sessions persist `authenticated`, `user_id`, and `email_verified`; OAuth state uses single-use `oauth_state_<integration>` + `oauth_triggered` keys compared with `subtle.ConstantTimeCompare` (`api/v1/server/authn/session_helpers.go:30`, `api/v1/server/authn/session_helpers.go:175`, `api/v1/server/authn/session_helpers.go:206`).
- The middleware chain resolves each request against the OpenAPI spec (LRU-1000 cached `RouteInfo` with `OperationID`/`Security`/`Resources`), then runs populator → authn → authz; the populator loads `tenant`, `api-token`, `event`, `slack`, `tenant-invite` getters into Echo context (`api/v1/server/middleware/middleware.go:100`, `api/v1/server/middleware/populator/populator.go:50`, `api/v1/server/run/run.go:700`).
- Handlers are one `StrictServerInterface` (`apiService`) embedding ~25 services; legacy v0 event/step-run/workflow-run endpoints mostly return `400 deprecated`, while v1 tasks/events/workflows/webhooks do the real work (`api/v1/server/run/run.go:60`, `api/v1/server/handlers/events/create.go:9`, `api/v1/server/handlers/step-runs/cancel.go:9`).
---
## AuthN (`api/v1/server/authn/`)
Build-split preflight plus ordered strategy chain.

```go
func (a *AuthN) authenticate(c echo.Context, r *middleware.RouteInfo) error {
	if r.Security.IsOptional() {
		return nil
	}
	if r.Security.NoAuth() {
		return a.handleNoAuth(c)
	}
	if handled, err := a.authPreflight(c); handled {
		return err
	}
```
(`api/v1/server/authn/middleware.go:53`)

```go
//go:build authdisabled
c.Set("user", user)
c.Set("auth_strategy", "authdisabled")
```
(`api/v1/server/authn/authdisabled.go:19`); normal builds are a no-op returning `false, nil` (`api/v1/server/authn/default.go:6`).

Strategy order with exact context keys:

```go
if r.Security.BearerAuth() {
    bearerErr = a.handleBearerAuth(c)
    c.Set("auth_strategy", "bearer")
```

```go
if r.Security.CustomAuth() {
    customErr = a.handleCustomAuth(c, r)
    c.Set("auth_strategy", "custom")
```

```go
if r.Security.CookieAuth() {
    // FIXME(gregfurman): handleCookieAuth (practically) always creates a new UserSession entry.
    // Hence, the ordering of bearer -> custom -> cookie intentionally prevents this.
    cookieErr = a.handleCookieAuth(c)
    c.Set("auth_strategy", "cookie")
```
(`api/v1/server/authn/middleware.go:72`)

Bearer details:
- Token parsing splits `Authorization` on `"Bearer"` and detects exchange tokens via the `X-Exchange-Token` header: `func getBearerTokenFromRequest(r *http.Request) (token string, isExchangeToken bool, err error)` with `const exchangeTokenHeader = "X-Exchange-Token"` (`api/v1/server/authn/middleware.go:361`).
- Exchange tokens validate with `a.config.Auth.ExchangeTokenClient.ValidateExchangeToken(...)` and must match `c.Get("tenant")` when tenant-scoped; they set `middleware.IsExchangeTokenContextKey` and analytics keys `analytics.UserIDKey`, `analytics.TenantIDKey`, `analytics.SourceAPI` (`api/v1/server/authn/middleware.go:255`).
- Plain tenant tokens validate with `a.config.Auth.JWTManager.ValidateTenantToken(...)`, must equal `queriedTenant.ID`, and set `analytics.APITokenIDKey` (`api/v1/server/authn/middleware.go:321`).
- Non-tenant-scoped bearer attempts are forbidden: `"bearer token auth attempted on non-tenant-scoped endpoint"` (`api/v1/server/authn/middleware.go:314`).

Cookie details (`api/v1/server/authn/middleware.go:148`): reads `store.Get(c.Request(), store.GetName())`, requires `session.Values["authenticated"] == true` and `session.Values["user_id"]` as UUID, loads via `GetUserByID`, applies `sessionKeepsUserUnverified(session)` override, sets `c.Set("user", user)` / `c.Set("session", session)` plus `analytics.SourceUI`.

Save-error mapping: `sessionSaveError` returns `499` (`middleware.StatusClientClosedRequest`) with the save error as internal when `ctx.Err() != nil`, else a plain server error (`api/v1/server/authn/middleware.go:228`).

## Sessions and OAuth state (`api/v1/server/authn/session_helpers.go`)
`type SessionHelpers struct { ss *cookie.UserSessionStore }` with `NewSessionHelpers(ss)` (`api/v1/server/authn/session_helpers.go:18`).

```go
session.Values["authenticated"] = true
session.Values["user_id"] = user.ID.String()
session.Values[sessionEmailVerifiedKey] = strconv.FormatBool(user.EmailVerified)
```
where `const sessionEmailVerifiedKey = "email_verified"` (`api/v1/server/authn/session_helpers.go:28`).

```go
func sessionKeepsUserUnverified(session *sessions.Session) bool {
	value, ok := session.Values[sessionEmailVerifiedKey]
	if !ok || value == nil {
		return false
	}
	switch verified := value.(type) {
	case string:
		return verified != "true"
	case bool:
		return !verified
	default:
		return true
	}
}
```
(`api/v1/server/authn/session_helpers.go:45`)

| Helper | Exact behavior |
|---|---|
| `SaveUnauthenticated` | clears `session.Values`, sets `authenticated=false`, `session.Options.MaxAge = -1` (`api/v1/server/authn/session_helpers.go:61`) |
| `CurrentSessionID` | returns `nil` when `session.IsNew` or `session.ID == ""` or unparseable, else parsed UUID (`api/v1/server/authn/session_helpers.go:83`) |
| `SaveKV(c, k, v string)` / `GetKey` / `GetKeyUuid` / `RemoveKey` | string KV over session values; `GetKeyUuid` parses with `uuid.Parse` (`api/v1/server/authn/session_helpers.go:101`) |
| `SaveOAuthState(c, integration string)` | `random.Generate(32)`, stores `oauth_state_<integration>` + `oauth_triggered=true` (`api/v1/server/authn/session_helpers.go:175`) |
| `ValidateOAuthState(c, integration string)` | rejects missing `state` query param, missing session entry, and mismatch via `subtle.ConstantTimeCompare`; deletes both keys on success (single-use) (`api/v1/server/authn/session_helpers.go:206`) |

## AuthZ (`api/v1/server/authz/`)
Dispatch on the strategy AuthN recorded:

```go
switch c.Get("auth_strategy").(string) {
case "cookie":
    err = a.handleCookieAuth(c, r)
case "bearer":
    err = a.handleBearerAuth(c, r)
case "custom":
    err = a.handleCustomAuth(c, r)
default:
    return echo.NewHTTPError(http.StatusInternalServerError, "No authorization strategy was checked")
}
```
(`api/v1/server/authz/middleware.go:46`); `authdisabled` builds instead authorize `NOAUTH` and validate tenant permissions (`api/v1/server/authz/authdisabled.go:8`).

| Handler | Rule |
|---|---|
| `handleCookieAuth` | `ensureVerifiedEmail` then `validateUserTenantPermissions`, then optional `CustomAuthenticator.CookieAuthorizerHook` (`api/v1/server/authz/middleware.go:74`) |
| `handleBearerAuth` | exchange-token users get email + RBAC checks; plain bearer tokens are only blocked from `restrictedWithBearerToken` (`api/v1/server/authz/middleware.go:100`) |
| `handleCustomAuth` | delegates to `CustomAuthenticator.Authorize(c, r)` (`api/v1/server/authz/middleware.go:128`) |

```go
var restrictedWithBearerToken = []string{
	"ApiTokenList",
	"ApiTokenCreate",
	"ApiTokenUpdateRevoke",
}
```
(`api/v1/server/authz/middleware.go:91`).

```go
var permittedWithUnverifiedEmail = []string{
	"UserGetCurrent",
	"UserUpdateLogout",
}
```
(`api/v1/server/authz/middleware.go:136`); otherwise unverified users get `403 "Please verify your email before continuing"` (`api/v1/server/authz/middleware.go:141`).

Tenant check: when `c.Get("tenant")` exists, loads `GetTenantMemberByUserID`, sets `c.Set("tenant-member", tenantMember)`, then `authorizeTenantOperations(string(tenantMember.Role), r)`; any failure is `401 "Not authorized to view this resource"` (`api/v1/server/authz/middleware.go:159`).

```go
if rbac.OperationIn(r.OperationID, a.config.Auth.AllowedOperations) {
    return nil
}
if rbac.OperationIn(r.OperationID, a.config.Auth.AllowedWriteOperations) &&
    roleName != string(sqlcv1.TenantMemberRoleVIEWER) {
    return nil
}
```
(`api/v1/server/authz/middleware.go:202`).

Payload gating:

```go
func CanViewPayloads(c echo.Context) bool {
	member, ok := c.Get("tenant-member").(*sqlcv1.PopulateTenantMembersRow)
	// NOTE: this is the api token case, not the user case
	if !ok || member == nil {
		return true
	}
	if member.Role == sqlcv1.TenantMemberRoleOWNER || member.Role == sqlcv1.TenantMemberRoleADMIN {
		return true
	}
	return member.CanViewPayloads
}
```
(`api/v1/server/authz/payloads.go:11`); event data handlers return `403 "This member cannot view payloads"` when false (`api/v1/server/handlers/events/get_data.go:12`).

Spec/handler consistency test: every OpenAPI operation must declare `x-payloads: true|false`; `true` handlers must call `authz.CanViewPayloads`, `false` responses must not reach an `x-payload` schema field (`api/v1/server/authz/payloads_spec_test.go:20`).

## RBAC policy (`api/v1/server/authz/rbac.yaml`, `rbac.go`)
Loaded by embedding the YAML and pairing it with the generated spec:

```go
//go:embed rbac.yaml
var yamlFile []byte
func newHatchetAuthorizer() (*rbac.Authorizer, error) {
	permMap, err := rbac.LoadPermissionMap(yamlFile)
	spec, err := gen.GetSwagger()
	return rbac.NewAuthorizer(permMap, spec)
}
```
(`api/v1/server/authz/rbac.go:11`).

| Role | Inherits | Permissions (abridged) |
|---|---|---|
| `OWNER` | `ADMIN` | all of ADMIN (`api/v1/server/authz/rbac.yaml:2`) |
| `NOAUTH` | `MEMBER` | authdisabled role (`api/v1/server/authz/rbac.yaml:4`) |
| `ADMIN` | `MEMBER` | `TenantMemberUpdate`, `ApiTokenList/Create/UpdateRevoke`, `TenantInvite*`, `TenantMemberList` (`api/v1/server/authz/rbac.yaml:6`) |
| `MEMBER` | `VIEWER` | write ops e.g. `V1TaskCancel/Replay/Restore`, `V1WorkflowRunCreate`, `EventCreate`, `WorkflowRunCreate/Cancel`, `TenantCreate/Update`, `V1Filter/Webhook` write (`api/v1/server/authz/rbac.yaml:18`) |
| `VIEWER` | — | read ops e.g. `TenantGet`, `WorkflowRunList/Get`, `V1TaskGet`, `V1EventList/Get`, `UserGetCurrent`, `LivenessGet`, `ReadinessGet` (`api/v1/server/authz/rbac.yaml:69`) |

Tests pin this: ADMIN/OWNER pass every spec operation; MEMBER fails only `adminAndOwnerOnly` (invites, member update, API tokens); VIEWER fails `adminAndOwnerOnly` + `memberOnlyOps` (`api/v1/server/authz/rbac_test.go:29`, `api/v1/server/authz/rbac_test.go:99`, `api/v1/server/authz/rbac_test.go:114`).

## Handlers — tokens, tenants, users
Every handler group is a `*server.ServerConfig` struct with a `New*Service` constructor (e.g. `APITokenService`, `EventService`, `TenantService`, `RateLimitService`) (`api/v1/server/handlers/api-tokens/service.go:6`, `api/v1/server/handlers/tenants/service.go:6`).

API tokens (`api/v1/server/handlers/api-tokens/`):
- `ApiTokenCreate` validates with `Validator.ValidateAPI(request.Body)`, parses optional `request.Body.ExpiresIn` via `time.ParseDuration`, mints with `JWTManager.GenerateTenantToken(ctx, tenantId, request.Body.Name, false, expiresAt)`, and notes "This is the only time the token is sent over the API" (`api/v1/server/handlers/api-tokens/create.go:16`).
- `ApiTokenList` lists by tenant and maps with `transformers.ToAPIToken` (`api/v1/server/handlers/api-tokens/list.go:13`).
- `ApiTokenUpdateRevoke` refuses `apiToken.Internal` with `403 "Cannot revoke internal API tokens"`, else `RevokeAPIToken(apiToken.ID)` and returns `204` (`api/v1/server/handlers/api-tokens/revoke.go:12`).

Tenants (`api/v1/server/handlers/tenants/`):
- `TenantCreate` rejects when `!AllowCreateTenant` (`"tenant signups are disabled"`), rejects duplicate `Slug` (`"Tenant with that slug already exists."`), applies `DefaultTenantRetentionPeriod`, optional `EngineVersion`/`Environment`/`OnboardingData`, creates the tenant, applies `DefaultLimits()`, adds caller as `OWNER` (`api/v1/server/handlers/tenants/create.go:17`).
- `TenantInviteCreate` rejects when `!AllowInvites`, rejects existing members and non-OWNER promoting to `OWNER`, sets `ExpiresAt = now + 7*24h`, `Role`, `CanViewPayloads`, `MaxPendingInvites`, sends email async via `SendTenantInviteEmail` (`api/v1/server/handlers/tenants/create_invite.go:20`).
- `TenantMemberDelete` requires caller `OWNER`, forbids self-delete (`"You cannot delete yourself"`), checks `memberToDelete.TenantId == tenantId` (`api/v1/server/handlers/tenants/delete_member.go:16`).
- `TenantGet` emits `tenant:connect` analytics only when header `analytics.SourceMetadataKey == SourceCLI`, attaching `cli_version`/`command` props (`api/v1/server/handlers/tenants/get.go:29`).
- `TenantGetPrometheusMetrics` federates `{PrometheusServerURL}/federate?match[]={tenant_id="..."}` with optional basic auth when `TenantScoped` entitlement passes (`api/v1/server/handlers/tenants/get_prometheus_metrics.go:14`).

Users (`api/v1/server/handlers/users/`): login/logout/password, GitHub/Google/Slack OAuth start/callback pairs using `SaveOAuthState`/`ValidateOAuthState` + `SaveKV(ctx, "tenant", ...)`; invite accept/reject; membership and tenant-invite listing; `UserService` also carries GitHub/Google OAuth configs (`api/v1/server/handlers/users/service.go:10`, `api/v1/server/handlers/slack-app/oauth_start.go:12`, `api/v1/server/handlers/slack-app/oauth_callback.go:16`).

## Handlers — deprecated v0 vs active v1
Deprecated stubs return `400` with exact strings:

| Handler | Message |
|---|---|
| `EventCreateBulk` | `"EventCreateBulk is deprecated"` (`api/v1/server/handlers/events/bulk_create.go:10`) |
| `EventCreate` / `EventList` / `EventKeyList` / `EventUpdateReplay` | `"EventCreate is deprecated"` etc. (`api/v1/server/handlers/events/create.go:9`) |
| `EventUpdateCancel` | `"EventUpdateCancel is deprecated; please use V1TaskCancel instead"` (`api/v1/server/handlers/events/cancel.go:9`) |
| `StepRunUpdateCancel` | `"...; please use V1TaskCancel instead"` (`api/v1/server/handlers/step-runs/cancel.go:9`) |
| `StepRunUpdateRerun` | `"...; please use V1TaskReplay instead"` (`api/v1/server/handlers/step-runs/rerun.go:9`) |
| `StepRunGet/GetSchema/ListArchives/ListEvents/WorkflowRunListStepRunEvents` | `"... is deprecated"` (`api/v1/server/handlers/step-runs/get.go:9`) |
| Webhook-worker `create/delete/list/list_requests`, workflow `get_input/replay_batch/create/list_runs/get_shape/metrics/trigger/pause` | `"... is deprecated"` pattern (`api/v1/server/handlers/webhook-worker/create.go:9`, `api/v1/server/handlers/workflow-runs/get_input.go:9`) |

Still-live v0 reads: `EventGet` returns `transformers.ToEvent(event)` from `c.Get("event")` (`api/v1/server/handlers/events/get.go:9`); `InfoGetVersion` returns `i.config.Version` (`api/v1/server/handlers/info/version.go:11`).

Active v1 handlers (`api/v1/server/handlers/v1/`): `tasks/` (get/cancel/replay/restore/list/logs/metrics/point-metrics/events), `workflow-runs/` (get/list/get-status/get-timings/trigger/branch/list-task-events), `events/` (get/list/list-keys), `webhooks/` (create/get/list/update/delete/receive), `filters/`, `logs/`, `observability/traces`, `streams/payload`, `cel/debug`, `feature-flags/evaluate`, `durable-tasks/event_log`. Payload-gated list paths accept `IncludePayloads` param and set `payloadsRestricted` when false (`api/v1/server/handlers/v1/workflow-runs/get.go:60`, `api/v1/server/handlers/v1/workflow-runs/list.go:120`).

Two files were truncated in the chunk so their full bodies are not covered here: `api/v1/server/handlers/v1/webhooks/receive.go` (876 lines; visible portion covers HMAC `sha256/sha512/md5` + `hex/base64/base64url` verification and `ValidationError.ToResponse`) and `api/v1/server/handlers/v1/workflow-runs/list.go` (571 lines; visible portion covers `limit/offset/IncludePayloads` params and `OLAP().ListTasks`).

## Metadata, health, ingestors, rate limits, Slack
- `MetadataGet` builds `gen.APIMeta` with `Auth.Schemes` from `BasicAuthEnabled`→`"basic"`, `Google.Enabled`→`"google"`, `Github.Enabled`→`"github"`, plus `PylonAppId`, `FePosthog`, `AllowSignup/AllowInvites/AllowCreateTenant/AllowChangePassword`, `ObservabilityEnabled`, `PrometheusServerEnabled`, `AuthDisabled`/`AuthDisabledToken`, `Embedded` (`api/v1/server/handlers/metadata/get.go:11`).
- `CloudMetadataGet` returns `200` with `apierrors.NewAPIErrors("oss")` (`api/v1/server/handlers/metadata/get_cloud.go:11`).
- `MetadataListIntegrations` reports `slack` when `AdditionalOAuthConfigs["slack"]` exists and `email` when `Email.IsValid()` (`api/v1/server/handlers/metadata/list_integrations.go:14`).
- Health: `LivenessGet` always `200`; `ReadinessGet` checks `V1.Health().IsHealthy` + `MessageQueueV1.IsReady()` with 5s timeout, logs failures, appends `pg connections - acquired/idle/total`, returns `500` with `APIErrors` on failure (`api/v1/server/handlers/metadata/health.go:20`).
- SNS ingestors: `SnsUpdate` reads raw body, `json.Unmarshal` into `sns.Payload`, `VerifyPayload()`, looks up `GetSNSIntegration(tenantId, payload.TopicArn)`, handles `SubscriptionConfirmation/UnsubscribeConfirmation`, else `Ingestor.IngestEvent(...)` (`api/v1/server/handlers/ingestors/sns.go:16`); `SnsCreate/List/Delete` map via `transformers.ToSNSIntegration(..., ServerURL)` (`api/v1/server/handlers/ingestors/sns_create.go:20`).
- Rate limits: `RateLimitList` defaults `limit=50, offset=0`, maps `Search/OrderByField/OrderByDirection/Limit/Offset` params, computes `NumPages/NextPage/CurrentPage` (`api/v1/server/handlers/rate-limits/list.go:15`); `RateLimitDelete(tenantId, request.Params.Key)` with 30s timeout (`api/v1/server/handlers/rate-limits/delete.go:10`).
- Slack app: `UserUpdateSlackOauthStart` saves `tenant` KV + `SaveOAuthState(ctx, "slack")`, redirects to `oauth.AuthCodeURL(state, AccessTypeOffline)`; callback validates state, exchanges `code` via `slack.GetOAuthV2ResponseContext`, encrypts `IncomingWebhook.URL` with `Encryption.Encrypt(..., "incoming_webhook_url")`, upserts, redirects to `/settings/alerting` (`api/v1/server/handlers/slack-app/oauth_start.go:12`, `api/v1/server/handlers/slack-app/oauth_callback.go:16`).
- Monitoring `MonitoringPostRunProbe` returns `403` whether or not `m.enabled` (stub) with fields `enabled/permittedTenants/eventName="monitoring:probe"/workflowName="probe-workflow"/probeTimeout/tlsRootCAFile` (`api/v1/server/handlers/monitoring/probe.go:6`, `api/v1/server/handlers/monitoring/service.go:12`).

## Middleware: routing, populator, CORS, headers, telemetry, rate limits
Core router (`api/v1/server/middleware/middleware.go`):

```go
type RouteInfo struct {
	OperationID string
	Security    SecurityRequirement
	Resources   []string
	Route       *routers.Route
}
```
(`api/v1/server/middleware/middleware.go:20`); `SecurityRequirement` exposes `IsOptional/NoAuth/CookieAuth/BearerAuth/CustomAuth` backed by `cookieAuth/bearerAuth/customAuth` requirement keys plus `x-security-optional` and `x-resources` extensions (`api/v1/server/middleware/middleware.go:28`). `NewMiddlewareHandler` uses an LRU-1000 `RouteInfo` cache keyed by `req.Method + ":" + req.URL.Path`; unknown routes return `400` (`RouteError`) (`api/v1/server/middleware/middleware.go:90`). Middleware redirect short-circuit: `errors.Is(err, redirect.ErrRedirect)` stops the chain with `nil` (`api/v1/server/middleware/middleware.go:160`).

Populator (`api/v1/server/middleware/populator/populator.go`): `RegisterGetter(resourceKey, getter)` with `ResourceGetterFunc func(config, parentId, id string)` (`api/v1/server/middleware/populator/populator.go:22`); builds a parent→child chain from `r.Resources` + Echo params, `traverseNode` populates each node, returns `404` on `pgx.ErrNoRows` and `403 "not authorized to access this resource"` on parent disagreement, then `c.Set(key, resource)` and tags the trace/ analytics tenant (`api/v1/server/middleware/populator/populator.go:50`).

| Middleware | Exact behavior |
|---|---|
| `cors.Middleware` | `AllowedOrigins` glob (`path.Match`, e.g. `https://*.example.com`); empty list → `Access-Control-Allow-Origin: *`; OPTIONS mismatch → `403`; reflects `Access-Control-Request-Headers` else `Origin, Content-Type, Authorization, x-exchange-token`; adds `Vary: Origin` for specific origins (`api/v1/server/middleware/cors/cors.go:20`) |
| `headers.Middleware` | sets `Strict-Transport-Security: max-age=776000; includeSubDomains; preload`, `Content-Security-Policy: script-src 'self'; frame-ancestors 'self'; object-src 'none'; base-uri 'self'`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, restrictive `Permissions-Policy`, `Cross-Origin-Embedder-Policy: require-corp`, `Cross-Origin-Opener-Policy: same-origin`, `Cross-Origin-Resource-Policy: same-origin` (`api/v1/server/headers/middleware.go:10`) |
| `telemetry` | span attributes for tenant/user/token (`api/v1/server/middleware/telemetry/telemetry.go:10`) |
| `ratelimit` + `webhook_rate_limit.go` | per-route rate limiting incl. webhook ingress (`api/v1/server/middleware/ratelimit/ratelimit.go:10`, `api/v1/server/middleware/webhook_rate_limit.go:10`) |
| `redirect` | `GetRedirectWithError/GetRedirectNoError` + `ErrRedirect` sentinel for login/OAuth flows (`api/v1/server/middleware/redirect/redirect.go:8`) |
| constants | `IsExchangeTokenContextKey = "is_exchange_token"`, `StatusClientClosedRequest = 499` (`api/v1/server/middleware/constants.go:5`) |

## OAS: codegen, errors, transformers
`api/v1/server/oas/gen/codegen.yaml` (`api/v1/server/oas/gen/codegen.yaml:1`):

```yaml
package: gen
output: ./api/v1/server/oas/gen/openapi.gen.go
generate:
  models: true
  echo-server: true
  strict-server: true
  embedded-spec: true
```

plus custom `strict-interface`/`strict-echo` templates mapping each `OperationId` to `{{$opid}}(ctx echo.Context, request {{$opid | ucFirst}}RequestObject)` returning `ResponseObject` with `Visit{{$opid}}Response(w http.ResponseWriter)` handling JSON/Text/Formdata/Multipart branches.

```go
func NewAPIErrors(description string, field ...string) gen.APIErrors
```
wraps one `gen.APIError{Description}` (optional `Field`) into `gen.APIErrors` (`api/v1/server/oas/apierrors/apierrors.go:6`).

Transformers (`api/v1/server/oas/transformers/`): `ToAPIToken`, `ToEvent`, `ToSNSIntegration(sns, serverURL)`, `ToSlackWebhook`, `ToTenant(tenant, serverURL)`, `ToTenantInviteLink`, `ToTenantAlertEmailGroup/Settings`, `ToRateLimitFromSQLC`, and `v1/` variants `ToV1Event/List`, `ToV1Filter/List`, `ToV1LogLine`, `ToTaskSummary/Rows`, `ToV1WorkflowRun`, all accepting `PayloadOption` (`includePayloads`) to redact input/output (`api/v1/server/oas/transformers/api_token.go:8`, `api/v1/server/oas/transformers/tenant.go:10`, `api/v1/server/oas/transformers/v1/tasks.go:30`). The `tasks.go` transformer file (581 lines) was truncated in the chunk after the `ToTaskSummaryRows` helpers.

## Server bootstrap (`api/v1/server/run/run.go`)
`apiService` embeds every handler service:

```go
type apiService struct {
	*users.UserService
	*tenants.TenantService
	*events.EventService
	*rate_limits.RateLimitService
	*logs.LogsService
	*workflows.WorkflowService
	*workers.WorkerService
	*metadata.MetadataService
	*apitokens.APITokenService
	*stepruns.StepRunService
	*ingestors.IngestorsService
	*slackapp.SlackAppService
	*webhookworker.WebhookWorkersService
	*workflowruns.WorkflowRunsService
	*monitoring.MonitoringService
	*info.InfoService
	*tasks.TasksService
	*workflowrunsv1.V1WorkflowRunsService
	*eventsv1.V1EventsService
	*filtersv1.V1FiltersService
	*webhooksv1.V1WebhooksService
	*celv1.V1CELService
	*observability.V1ObservabilityService
	*featureflagsv1.V1FeatureFlagsService
	*durabletasksv1.DurableTasksService
	*streamsv1.V1StreamsService
}
```
(`api/v1/server/run/run.go:60`), built by `newAPIService(config)` calling each `New*Service(config)` (`api/v1/server/run/run.go:90`).

`type APIServer struct { config *server.ServerConfig; additionalMiddlewares []hatchetmiddleware.MiddlewareFunc }` with `NewAPIServer`, `Run(opts ...APIServerExtensionOpt)`, `RunWithMiddlewares`, `RunWithServer` which logs `registered route: %s %s` and `e.Start(":<port>")` (`api/v1/server/run/run.go:120`). Extensions register as their own Echo group validated against their own spec: `APIServerExtensionOpt func(config) (*openapi3.T, func(*echo.Group, *populator.Populator) error, error)` (`api/v1/server/run/run.go:130`).

Core Echo setup (`getCoreEchoService`): `gen.GetSwagger()`, `cors.Middleware(config)`, `HideBanner/HidePort`, `IPExtractor = hatchetIPExtractor(APITrustPrivateProxies, APITrustedProxies, Logger)`, request `rate.Limit` limiting, telemetry/populator/authn/authz registration, strict handler `gen.NewStrictHandler(apiService, ...)` (`api/v1/server/run/run.go:200`). `hatchetIPExtractor` trusts loopback/link-local/private nets when configured, parses `apiTrustedProxies` CIDRs (ignoring invalid with a warning), prefers `X-Forwarded-For` else `X-Real-IP`, else direct (`api/v1/server/run/run.go:170`). The tail of `run.go` (populator getter registrations for `api-token`, `tenant-invite`, `slack`, etc., ~14k chars) was truncated in the chunk.

## Serverutils (`api/v1/server/serverutils/`)
```go
type ParamContext interface {
	Get(key string) interface{}
	Set(key string, val interface{})
	Param(name string) string
	ParamNames() []string
	ParamValues() []string
}
```
(`api/v1/server/serverutils/param_context.go:8`); `RequestContext` bridges Echo to go-context by cloning the request with `context.WithValue` on `Set` (needed for `StrictServerInterface` methods that receive a request context, not Echo context); `GoContext` reads Echo context first, then go context (`api/v1/server/serverutils/param_context.go:28`). Test helper `TestContext` implements `ParamContext` over a map (`api/v1/server/serverutils/testutils/param_context.go:10`).

**Covers:** `api/v1/server/authn/`, `api/v1/server/authz/`, `api/v1/server/handlers/`, `api/v1/server/middleware/`, `api/v1/server/headers/`, `api/v1/server/oas/`, `api/v1/server/run/`, `api/v1/server/serverutils/`
