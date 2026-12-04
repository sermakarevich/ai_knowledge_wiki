> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# api
**In one sentence:** The `api` component is the Echo-based HTTP v1 server that authenticates, authorizes, populates, and serves every REST operation through OpenAPI-generated strict handlers.
## Key points
- The server authenticates each request in `AuthN.authenticate` by skipping optional/no-auth routes and then trying bearer, custom, then cookie strategies in that order (`api/v1/server/authn/middleware.go:53`, `api/v1/server/authn/middleware.go:106`).
- Bearer auth supports exchange tokens via the `X-Exchange-Token` header and tenant JWT validation, rejecting non-tenant-scoped bearer use and tenant-id mismatches (`api/v1/server/authn/middleware.go:361`, `api/v1/server/authn/middleware.go:365`).
- Cookie sessions carry `authenticated`, `user_id`, and `email_verified`, and a stored non-`true` verified flag forces `user.EmailVerified = false` for the request (`api/v1/server/authn/session_helpers.go:28`, `api/v1/server/authn/session_helpers.go:30`, `api/v1/server/authn/session_helpers.go:45`).
- Authorization dispatches on the `auth_strategy` context value (`cookie`/`bearer`/`custom`), blocks bearer tokens from `ApiTokenList`, `ApiTokenCreate`, `ApiTokenUpdateRevoke`, and requires verified email except for `UserGetCurrent` and `UserUpdateLogout` (`api/v1/server/authz/middleware.go:46`, `api/v1/server/authz/middleware.go:91`, `api/v1/server/authz/middleware.go:136`).
- Tenant membership is enforced by loading the member and running RBAC from embedded `rbac.yaml` plus `AllowedOperations`/`AllowedWriteOperations` bypasses, where OWNER inherits ADMIN, ADMIN inherits MEMBER, and MEMBER inherits VIEWER (`api/v1/server/authz/middleware.go:159`, `api/v1/server/authz/middleware.go:202`, `api/v1/server/authz/rbac.go:11`).
- Payload visibility is gated by `CanViewPayloads`: API tokens with no `tenant-member` and OWNER/ADMIN roles are unrestricted, others depend on the member `CanViewPayloads` flag (`api/v1/server/authz/payloads.go:11`).
- Routing resolves each request against the OpenAPI spec into a cached `RouteInfo` keyed by `METHOD:path`, reading `x-security-optional` and `x-resources` extensions (`api/v1/server/middleware/middleware.go:25`, `api/v1/server/middleware/middleware.go:102`, `api/v1/server/middleware/middleware.go:214`).
- The `Populator` hydrates `x-resources` path params with registered getters (`tenant`, `member`, `api-token`, `tenant-invite`, `slack`, and others) and rejects child resources whose parent id differs with 403 (`api/v1/server/middleware/populator/populator.go:21`, `api/v1/server/middleware/populator/populator.go:37`, `api/v1/server/middleware/populator/populator.go:135`, `api/v1/server/run/run.go:268`).
---
## authn
Authentication lives in `api/v1/server/authn/` around `AuthN`:

```go
type AuthN struct {
	config *server.ServerConfig
	helpers *SessionHelpers
	l *zerolog.Logger
}
```
(`api/v1/server/authn/middleware.go:25`)

Dispatch order is bearer, then custom, then cookie, deliberately so cookie handling (which can create a new `UserSession` row) runs last:

```go
// FIXME(gregfurman): handleCookieAuth (practically) always creates a new UserSession entry.
// Hence, the ordering of bearer -> custom -> cookie intentionally prevents this.
```
(`api/v1/server/authn/middleware.go:105`)

Token parsing splits the `Authorization` header on `Bearer` and treats the request as an exchange-token request when `X-Exchange-Token` is present:

```go
const exchangeTokenHeader = "X-Exchange-Token"
func getBearerTokenFromRequest(r *http.Request) (token string, isExchangeToken bool, err error) {
```
(`api/v1/server/authn/middleware.go:361`, `api/v1/server/authn/middleware.go:365`)

Session-save failures map a done request context to 499 (`StatusClientClosedRequest`) while keeping the underlying error internal, and live-request failures stay plain server errors (`api/v1/server/authn/middleware.go:228`, `api/v1/server/middleware/constants.go:11`).

Build-split preflight: the `authdisabled` build resolves the request as the seeded admin user and sets `auth_strategy` to `authdisabled`, while the normal build is a no-op returning `false, nil` (`api/v1/server/authn/authdisabled.go:11`).

Sessions in `api/v1/server/authn/session_helpers.go`:

```go
const sessionEmailVerifiedKey = "email_verified"
func (s *SessionHelpers) SaveAuthenticated(c echo.Context, user *sqlcv1.User) error {
```
(`api/v1/server/authn/session_helpers.go:28`, `api/v1/server/authn/session_helpers.go:30`)

```go
func sessionKeepsUserUnverified(session *sessions.Session) bool {
```
(`api/v1/server/authn/session_helpers.go:45`)

OAuth state uses `oauth_state_<integration>` plus `oauth_triggered` keys, compares with `subtle.ConstantTimeCompare`, rejects empty/missing state, and deletes the single-use keys after validation (`api/v1/server/authn/session_helpers.go:206`, `api/v1/server/authn/session_helpers.go:227`).

## authz and RBAC
Authorization lives in `api/v1/server/authz/` around `AuthZ`:

```go
type AuthZ struct {
	config *server.ServerConfig
	rbac   *rbac.Authorizer
	l      *zerolog.Logger
}
```
(`api/v1/server/authz/middleware.go:16`)

```go
func (a *AuthZ) authorize(c echo.Context, r *middleware.RouteInfo) error {
```
(`api/v1/server/authz/middleware.go:46`)

It switches on `c.Get("auth_strategy").(string)` with cases `"cookie"`, `"bearer"`, `"custom"` (`api/v1/server/authz/middleware.go:46`). Bearer-token restrictions:

```go
var restrictedWithBearerToken = []string{
	"ApiTokenList",
	"ApiTokenCreate",
	"ApiTokenUpdateRevoke",
}
```
(`api/v1/server/authz/middleware.go:91`)

Exchange-token requests (marked by `IsExchangeTokenContextKey = "is_exchange_token"`) get the same email-verified and tenant-permission checks as cookie auth (`api/v1/server/middleware/constants.go:6`, `api/v1/server/authz/middleware.go:46`).

Unverified-email bypass list:

```go
var permittedWithUnverifiedEmail = []string{
	"UserGetCurrent",
	"UserUpdateLogout",
}
```
(`api/v1/server/authz/middleware.go:136`)

Membership validation loads `GetTenantMemberByUserID`, sets `tenant-member` in context, then calls `authorizeTenantOperations` (`api/v1/server/authz/middleware.go:159`):

```go
func (a *AuthZ) authorizeTenantOperations(roleName string, r *middleware.RouteInfo) error {
```
(`api/v1/server/authz/middleware.go:202`)

That function first honors `AllowedOperations` and non-VIEWER `AllowedWriteOperations` before consulting the embedded permission map (`api/v1/server/authz/middleware.go:202`):

```go
//go:embed rbac.yaml
```
(`api/v1/server/authz/rbac.go:11`)

| Role | Inherits | Grants (selection) |
|---|---|---|
| VIEWER | — | reads: `TenantGet`, `WorkflowRunGet`, `V1TaskGet`, `EventList`, `UserGetCurrent`, `UserUpdateLogout` |
| MEMBER | VIEWER | writes/triggers: `WorkflowRunCreate`, `EventCreate`, `V1TaskCancel`, `V1TaskReplay`, `WorkflowCronTrigger`, `TenantUpdate` |
| ADMIN | MEMBER | `TenantMemberUpdate`, `ApiTokenList`, `ApiTokenCreate`, `ApiTokenUpdateRevoke`, `TenantInviteList`, `TenantInviteCreate`, `TenantInviteUpdate`, `TenantInviteDelete`, `TenantMemberList` |
| OWNER | ADMIN | full operations via inheritance |
| NOAUTH (`authdisabled` only) | MEMBER | authorizes through `authorizeTenantOperations("NOAUTH", r)` |

Payload gating:

```go
func CanViewPayloads(c echo.Context) bool {
```
(`api/v1/server/authz/payloads.go:11`)

No `tenant-member` (API-token case) returns `true`; OWNER/ADMIN return `true`; MEMBER/VIEWER return the `CanViewPayloads` member flag.

## handlers
Handlers in `api/v1/server/handlers/` implement the generated `StrictServerInterface`, one service per domain (api-tokens, events, tenants, users, workers, workflows, step-runs, rate-limits, metadata, ingestors, slack-app, webhook-worker, workflow-runs, monitoring, info, plus `v1/*`: cel, durable-tasks, events, feature-flags, filters, logs, observability, streams, tasks, webhooks, workflow-runs).

API tokens:

```go
expiresIn, err := time.ParseDuration(*request.Body.ExpiresIn)
token, err := a.config.Auth.JWTManager.GenerateTenantToken(ctx.Request().Context(), tenantId, request.Body.Name, false, expiresAt)
```
(`api/v1/server/handlers/api-tokens/create.go:30`, `api/v1/server/handlers/api-tokens/create.go:41`)

Revocation refuses internal tokens with `Cannot revoke internal API tokens` (`api/v1/server/handlers/api-tokens/revoke.go:18`).

Legacy event endpoints are deprecated stubs returning 400:

```go
"EventCreate is deprecated",
```
(`api/v1/server/handlers/events/create.go:12`)

Event data endpoints gate on payloads and return 403 `This member cannot view payloads` when denied (`api/v1/server/handlers/events/get_data.go:13`, `api/v1/server/handlers/events/get_data.go:41`).

Users enforce restricted email domains:

```go
func (u *UserService) checkUserRestrictionsForEmail(conf *server.ServerConfig, email string) error {
var ErrNotInRestrictedDomain = errors.New("email is not in the restricted domain group")
```
(`api/v1/server/handlers/users/service.go:20`, `api/v1/server/handlers/users/service.go:36`)

Truncated in the chunk, so contents are not fully verifiable here: `api/v1/server/handlers/v1/webhooks/receive.go` (876 lines) and `api/v1/server/handlers/v1/workflow-runs/list.go` (498 lines) were cut mid-file.

## middleware, headers, and cross-cutting HTTP behavior
Core router middleware in `api/v1/server/middleware/middleware.go`:

```go
type SecurityRequirement interface {
	IsOptional() bool
	NoAuth() bool
	CookieAuth() bool
	BearerAuth() bool
	CustomAuth() bool
}
type RouteInfo struct {
	OperationID string
	Security    SecurityRequirement
	Resources   []string
	Route       *routers.Route
}
```
(`api/v1/server/middleware/middleware.go:17`, `api/v1/server/middleware/middleware.go:25`)

Route cache holds 1000 entries (`api/v1/server/middleware/middleware.go:102`):

```go
cache, err := lru.New[string, *RouteInfo](1000)
```

Cache key:

```go
func getCacheKey(req *http.Request) string {
```
(`api/v1/server/middleware/middleware.go:214`)

which returns `req.Method + ":" + req.URL.Path`. Per-request resolution falls back to global spec security when operation security is nil and reads `x-security-optional` and `x-resources` (`api/v1/server/middleware/middleware.go:161`).

Shared constants (`api/v1/server/middleware/constants.go`):

```go
IsExchangeTokenContextKey = "is_exchange_token"
StatusClientClosedRequest = 499
```
(`api/v1/server/middleware/constants.go:6`, `api/v1/server/middleware/constants.go:11`)

Populator in `api/v1/server/middleware/populator/populator.go`:

```go
type ResourceGetterFunc func(config *server.ServerConfig, parentId, id string) (result interface{}, uniqueParentId string, err error)
func (p *Populator) RegisterGetter(resourceKey string, getter ResourceGetterFunc) {
func (p *Populator) traverseNode(c echo.Context, node *resource) error {
```
(`api/v1/server/middleware/populator/populator.go:21`, `api/v1/server/middleware/populator/populator.go:37`, `api/v1/server/middleware/populator/populator.go:135`)

CORS (`api/v1/server/middleware/cors/cors.go`):

```go
func Middleware(config *server.ServerConfig) echo.MiddlewareFunc {
func resolveAllowOrigin(origin string, allowedOrigins []string) (string, bool) {
```
(`api/v1/server/middleware/cors/cors.go:22`, `api/v1/server/middleware/cors/cors.go:76`)

Empty `AllowedOrigins` returns `("*", true)`; configured origins use `path.Match` glob, echo the exact origin, add `Vary: Origin`, and reject unmatched OPTIONS preflights with 403.

Telemetry (`api/v1/server/middleware/telemetry/telemetry.go`) skips `/api/ready` and `/api/live`, excludes OAuth callback routes from query tagging, redacts `code`, `state`, `token`, `access_token`, `refresh_token`, `api_key`, `secret`, `client_secret`, `password`, `authorization` (and variants), and marks 4xx/5xx spans as errors except 499 (`api/v1/server/middleware/telemetry/telemetry.go:43`, `api/v1/server/middleware/telemetry/telemetry.go:50`, `api/v1/server/middleware/telemetry/telemetry.go:99`).

Security headers (`api/v1/server/headers/middleware.go`) set `Strict-Transport-Security: max-age=776000; includeSubDomains;  preload`, restrictive `Content-Security-Policy`, `Referrer-Policy`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, locked-down `Permissions-Policy`, `Cross-Origin-Embedder-Policy: require-corp`, `Cross-Origin-Opener-Policy: same-origin`, and `Cross-Origin-Resource-Policy: same-origin` (`api/v1/server/headers/middleware.go:16`).

## oas and transformers
Codegen config `api/v1/server/oas/gen/codegen.yaml` sets `package: gen`, `output: ./api/v1/server/oas/gen/openapi.gen.go`, and generates models plus Echo and strict servers with an embedded spec (`api/v1/server/oas/gen/codegen.yaml:2`).

`api/v1/server/oas/transformers/` converts repository rows to generated API types:

```go
func ToTenant(tenant *sqlcv1.Tenant, serverURL string) *gen.Tenant {
func ToTenantResourcePolicy(_limits []*sqlcv1.TenantResourceLimit) *gen.TenantResourcePolicy {
func ToTaskStats(stats map[string]v1.TaskStat, requiredNames []string) gen.TaskStats {
```
(`api/v1/server/oas/transformers/tenant.go:12`, `api/v1/server/oas/transformers/tenant.go:57`, `api/v1/server/oas/transformers/tenant.go:97`)

`ToTenantResourcePolicy` skips `math.MaxInt32` limits and `STREAMRETENTION` entries. Truncated in the chunk and not fully verifiable here: `api/v1/server/oas/transformers/v1/tasks.go` (581 lines) was cut mid-file.

## run (server wiring)
`api/v1/server/run/run.go` composes all handler services:

```go
type apiService struct {
```
(`api/v1/server/run/run.go:60`)

embedding `UserService`, `TenantService`, `EventService`, `RateLimitService`, `LogsService`, `WorkflowService`, `WorkerService`, `MetadataService`, `APITokenService`, `StepRunService`, `IngestorsService`, `SlackAppService`, `WebhookWorkersService`, `WorkflowRunsService`, `MonitoringService`, `InfoService`, `TasksService`, `V1WorkflowRunsService`, `V1EventsService`, `V1FiltersService`, `V1WebhooksService`, `V1CELService`, `V1ObservabilityService`, `V1FeatureFlagsService`, `DurableTasksService`, and `V1StreamsService`.

```go
func NewAPIServer(config *server.ServerConfig) *APIServer {
```
(`api/v1/server/run/run.go:125`)

Core wiring loads the Swagger spec, applies CORS, hides the banner/port, installs the IP extractor, registers the spec, builds the strict handler, and calls `gen.RegisterHandlers(g, myStrictApiHandler)` (`api/v1/server/run/run.go:259`).

```go
func (t *APIServer) registerSpec(g *echo.Group, spec *openapi3.T) (*populator.Populator, error) {
populatorMW.RegisterGetter("tenant", func(config *server.ServerConfig, parentId, id string) (result interface{}, uniqueParentId string, err error) {
func hatchetIPExtractor(trustPrivateProxies bool, trustedProxies []string, logger *zerolog.Logger) echo.IPExtractor {
```
(`api/v1/server/run/run.go:264`, `api/v1/server/run/run.go:268`, `api/v1/server/run/run.go:192`)

The IP extractor trusts private proxies/loopback/link-local on request, parses `apiTrustedProxies` CIDRs (ignoring invalid entries with a warning), prefers `X-Forwarded-For` when present, and otherwise falls back to `Real-IP` or direct extraction. Truncated in the chunk and not fully verifiable here: `api/v1/server/run/run.go` (833 lines) was cut during the later `RegisterGetter` registrations.

## serverutils
`api/v1/server/serverutils/param_context.go` defines test-friendly context adapters:

```go
type ParamContext interface {
type RequestContext struct {
type GoContext struct {
```
(`api/v1/server/serverutils/param_context.go:10`, `api/v1/server/serverutils/param_context.go:31`, `api/v1/server/serverutils/param_context.go:51`)

`RequestContext.Get/Set` reads/writes the request (`http.Request`) context rather than the Echo context for strict-handler compatibility, and `GoContext.Value` checks the Echo context first, then the Go context.

**Covers:** `api/v1/server/authn/`, `api/v1/server/authz/`, `api/v1/server/handlers/`, `api/v1/server/middleware/`, `api/v1/server/headers/`, `api/v1/server/oas/`, `api/v1/server/run/`, `api/v1/server/serverutils/`
