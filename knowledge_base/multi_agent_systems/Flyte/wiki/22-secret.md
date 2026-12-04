[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Secret
**In one sentence:** The `secret` component is a `secret-service` HTTP/Connect gRPC microservice that stores Flyte secrets as Kubernetes Secrets in a single namespace and invalidates the pod-webhook cache on every write.
## Key points
- The binary entrypoint builds `app.App{Name: "secret-service", Short: "Secret Service for Flyte"}` and wires host, port, Kubernetes client, and namespace from `secretconfig.GetConfig()` before calling `secret.Setup(ctx, sc)` (secret/cmd/main.go:22).
- Default configuration binds `Server{Port: 8093, Host: "0.0.0.0"}`, points `Webhook` at `http://localhost:9444`, and sets `Kubernetes{Namespace: webhookconfig.DefaultSecretsNamespace, QPS: 100, Burst: 200, Timeout: "30s", ClusterName: "flyte-devbox"}` (secret/config/config.go:62).
- `Config` has exactly three sections — `Server ServerConfig`, `Webhook serviceclient.ServiceConfig`, `Kubernetes app.K8sConfig` — with `GetConfig()` returning `configSection.GetConfig().(*Config)` under section key `"secret"` (secret/config/config.go:80).
- `SecretService` implements `secretconnect.SecretServiceHandler` backed by a controller-runtime `client.Client`, a `webhookURL string`, and an `http.Client{Timeout: cacheInvalidationTimeout}` where `cacheInvalidationTimeout = 5 * time.Second` (secret/service/secret_service.go:481).
- Secret identity is scope-checked by `validateScope(domain, project)` (project requires domain), encoded with `flytesecret.EncodeSecretName(defaultOrganization, domain, project, name)`, and mapped to a k8s-safe resource name via `flytesecret.EncodeK8sSecretName(encoded)` (secret/service/secret_service.go:626).
- Every write path (`CreateSecret`, `UpdateSecret`, plus `DeleteSecret` per tests) calls `invalidateWebhookSecretCache`, which POSTs `webhook.InvalidateRequest{Org, Domain, Project, Name}` to one URL per resolved webhook-pod IP at `webhook.InvalidateSecretPath` and is best-effort (failures only warn that `the old value may be served until the webhook cache TTL expires`) (secret/service/secret_service.go:520).
- `Setup` constructs the service with `service.NewSecretServiceWithConfig(ctx, sc.K8sClient, cfg.Webhook)`, registers OpenTelemetry providers/tracer/meter for `"secret-service"`, and mounts the handler via `secretconnect.NewSecretServiceHandler(svc, connect.WithInterceptors(otelInterceptor))` on `sc.Mux` (secret/setup.go:1093).
- Truncated sources: `secret/service/secret_service.go` is cut mid-`GetSecret` after chunk line 743 (`if k8sErrors.IsN`, 5889 more characters withheld) and `secret/service/secret_service_test.go` is cut mid-`TestSecretService_Inval` after chunk line 1066 (7070 more characters withheld), so `GetSecret` tail, `ListSecrets`/`DeleteSecret` bodies, and `buildK8sSecret` are not visible in this chunk.
---
## Entrypoint — `secret/cmd/main.go`
Runs `app.App` named `secret-service`:

```go
a := &app.App{
    Name:  "secret-service",
    Short: "Secret Service for Flyte",
    Setup: func(ctx context.Context, sc *app.SetupContext) error {
        cfg := secretconfig.GetConfig()
        sc.Host = cfg.Server.Host
        sc.Port = cfg.Server.Port

        k8sClient, _, err := app.InitKubernetesClient(ctx, cfg.Kubernetes, nil)
        if err != nil {
            return fmt.Errorf("failed to initialize Kubernetes client: %w", err)
        }
        sc.K8sClient = k8sClient
        sc.Namespace = cfg.Kubernetes.Namespace

        return secret.Setup(ctx, sc)
    },
}
if err := a.Run(); err != nil {
    os.Exit(1)
}
```

Requires the Kubernetes client and namespace on the setup context before `secret.Setup` runs (secret/cmd/main.go:25, secret/setup.go:1092).
## Configuration — `secret/config/config.go`
Registered under section key:

```go
const configSectionKey = "secret"
```

```go
var defaultConfig = &Config{
    Server: ServerConfig{
        Port: 8093,
        Host: "0.0.0.0",
    },
    Webhook: serviceclient.ServiceConfig{URL: "http://localhost:9444"},
    Kubernetes: app.K8sConfig{
        Namespace:   webhookconfig.DefaultSecretsNamespace,
        QPS:         100,
        Burst:       200,
        Timeout:     "30s",
        ClusterName: "flyte-devbox",
    },
}
```

Types and doc comments (verbatim):

```go
type Config struct {
    Server ServerConfig `json:"server"`
    // Webhook configures the pod webhook's cache invalidation server. After a secret
    // is written, the service posts there so pods admitted next pick up the new value instead of
    // waiting out the webhook's cache TTL.
    //
    // This is the webhook's cache invalidation port (9444), NOT its admission port (9443).
    // Defaults to localhost, correct while the webhook shares this pod; point it at the headless
    // webhook Service once they are split, so every replica's cache is cleared rather than one.
    // Empty disables invalidation (writes then take effect after the TTL).
    Webhook serviceclient.ServiceConfig `json:"webhook" pflag:",Pod webhook cache invalidation service client configuration"`
    // Kubernetes client configuration (also carries ClusterName for status reporting).
    Kubernetes app.K8sConfig `json:"kubernetes"`
}

type ServerConfig struct {
    Port int    `json:"port" pflag:",Port to bind the HTTP server"`
    Host string `json:"host" pflag:",Host to bind the HTTP server"`
}
```

| Field | JSON key | Default |
|---|---|---|
| `Server.Port` | `server.port` | `8093` |
| `Server.Host` | `server.host` | `"0.0.0.0"` |
| `Webhook.URL` | `webhook.url` | `"http://localhost:9444"` |
| `Kubernetes.Namespace` | `kubernetes.namespace` | `webhookconfig.DefaultSecretsNamespace` |
| `Kubernetes.QPS` | `kubernetes.qps` | `100` |
| `Kubernetes.Burst` | `kubernetes.burst` | `200` |
| `Kubernetes.Timeout` | `kubernetes.timeout` | `"30s"` |
| `Kubernetes.ClusterName` | `kubernetes.clusterName` | `"flyte-devbox"` |
| `Kubernetes.KubeConfig` | `kubernetes.kubeconfig` | `""` (optional path) |

## Generated flags — `secret/config/config_flags.go` and `config_flags_test.go`
`GetPFlagSet(prefix string)` registers (verbatim flag names and help strings):

| Flag | Default source | Help |
|---|---|---|
| `server.port` | `defaultConfig.Server.Port` | `Port to bind the HTTP server` |
| `server.host` | `defaultConfig.Server.Host` | `Host to bind the HTTP server` |
| `webhook.url` | `defaultConfig.Webhook.URL` | `Pod webhook cache invalidation service base URL` |
| `webhook.auth.type` | `defaultConfig.Webhook.Auth.Type` | `Pod webhook authentication type` |
| `webhook.auth.issuerUrl` | `defaultConfig.Webhook.Auth.IssuerURL` | `Pod webhook OAuth 2.0 issuer URL` |
| `webhook.auth.clientId` | `defaultConfig.Webhook.Auth.ClientID` | `Pod webhook OAuth 2.0 client ID` |
| `webhook.auth.clientSecret` | `defaultConfig.Webhook.Auth.ClientSecret` | `Pod webhook OAuth 2.0 client secret` |
| `webhook.auth.clientSecretFile` | `defaultConfig.Webhook.Auth.ClientSecretFile` | `File containing the pod webhook OAuth 2.0 client secret` |
| `webhook.auth.scopes` | `defaultConfig.Webhook.Auth.Scopes` | `Pod webhook OAuth 2.0 scopes` |
| `webhook.auth.audience` | `defaultConfig.Webhook.Auth.Audience` | `Pod webhook OAuth 2.0 token audience` |
| `kubernetes.kubeconfig` | `defaultConfig.Kubernetes.KubeConfig` | `Path to kubeconfig file (optional)` |
| `kubernetes.namespace` | `defaultConfig.Kubernetes.Namespace` | `Kubernetes namespace` |
| `kubernetes.qps` | `defaultConfig.Kubernetes.QPS` | `Maximum queries per second to the Kubernetes API server` |
| `kubernetes.burst` | `defaultConfig.Kubernetes.Burst` | `Maximum burst above QPS for Kubernetes API server requests` |
| `kubernetes.timeout` | `defaultConfig.Kubernetes.Timeout` | `Request timeout for Kubernetes API server calls (e.g. 30s)` |
| `kubernetes.clusterName` | `defaultConfig.Kubernetes.ClusterName` | `Logical name of the Kubernetes cluster` |

`config_flags_test.go` (generated, `DO NOT EDIT`) only asserts `GetPFlagSet("")` `HasFlags()` and round-trips `Set`/`Get` overrides for `server.port`, `server.host`, `webhook.url`, `kubernetes.kubeconfig`, `kubernetes.namespace`, `kubernetes.qps`, `kubernetes.burst`, `kubernetes.timeout`, `kubernetes.clusterName` (secret/config/config_flags_test.go:278).
## Secret service — `secret/service/secret_service.go`
Constants (verbatim):

```go
managedSecretLabelKey   = "app.flyte.org/managed"
managedSecretLabelValue = "true"
projectLabelKey         = "app.flyte.org/project"
domainLabelKey          = "app.flyte.org/domain"
cacheInvalidationTimeout = 5 * time.Second
defaultCacheInvalidationPort = "9444"
schemeSeparator      = "://"
defaultWebhookScheme = "http" + schemeSeparator
staleWarning = "the old value may be served until the webhook cache TTL expires"
defaultOrganization = flytesecret.DefaultOrganization
```

Service struct and constructors:

```go
var _ secretconnect.SecretServiceHandler = (*SecretService)(nil)

type SecretService struct {
    k8sClient client.Client
    // webhookURL is the base URL of the pod webhook's cache invalidation server — its 9444
    // port, not the 9443 admission port. Empty disables invalidation, in which case writes
    // take effect after the webhook's TTL.
    webhookURL string
    httpClient *http.Client
}

func NewSecretService(k8sClient client.Client, webhookURL string) *SecretService
func NewSecretServiceWithConfig(ctx context.Context, k8sClient client.Client, webhookCfg serviceclient.ServiceConfig) (*SecretService, error)
```

`NewSecretServiceWithConfig` returns `NewSecretService(k8sClient, "")` when `webhookCfg.URL == ""`, otherwise builds an optionally authenticated client via `serviceclient.NewHTTPClient(ctx, &http.Client{Timeout: cacheInvalidationTimeout}, webhookCfg)` (secret/service/secret_service.go:504).

Scope and naming helpers:

```go
func validateScope(domain, project string) error {
    if domain == "" && project != "" {
        return fmt.Errorf("project-scoped secrets must also specify a domain, got project=%q domain=%q", project, domain)
    }
    return nil
}

func getK8sSecretName(_ context.Context, id *secretpb.SecretIdentifier) (string, string, error) {
    if err := validateScope(id.GetDomain(), id.GetProject()); err != nil {
        return "", "", err
    }
    encoded := flytesecret.EncodeSecretName(defaultOrganization, id.GetDomain(), id.GetProject(), id.GetName())
    return encoded, flytesecret.EncodeK8sSecretName(encoded), nil
}

func secretNamespace() string {
    return config.GetConfig().Kubernetes.Namespace
}
```

RPC surface visible in chunk: `CreateSecret` validates with `req.Msg.Validate()`, builds via `buildK8sSecret(encodedName, k8sSecretName, secretNamespace(), req.Msg.GetId(), req.Msg.GetSecretSpec())`, maps `IsAlreadyExists` to `connect.CodeAlreadyExists`, then invalidates (secret/service/secret_service.go:650). `UpdateSecret` `Get`s the existing `corev1.Secret` for its `ResourceVersion`, switches on `SecretSpec_StringValue` → `StringData` vs `SecretSpec_BinaryValue` → `Data` (clearing the other), maps `IsNotFound` to `connect.CodeNotFound`, then invalidates (secret/service/secret_service.go:681). `GetSecret` head validates, resolves names, and `Get`s `{k8sSecretName, secretNamespace()}` — tail truncated (secret/service/secret_service.go:728).

Cache invalidation (verbatim flow):

```go
func (s *SecretService) invalidateWebhookSecretCache(ctx context.Context, id *secretpb.SecretIdentifier)
func (s *SecretService) invalidationTargets(ctx context.Context) ([]string, error)
func (s *SecretService) postInvalidation(ctx context.Context, target string, body []byte) error
```

It no-ops when `s.webhookURL == ""`; otherwise detaches cancellation with `context.WithoutCancel`, marshals `webhook.InvalidateRequest{Org: defaultOrganization, Domain: id.GetDomain(), Project: id.GetProject(), Name: id.GetName()}`, resolves each pod IP via `net.DefaultResolver.LookupHost` (default scheme `http://`, default port `9444`, path `webhook.InvalidateSecretPath`), POSTs `application/json` per target, and warns on failures without failing the RPC (secret/service/secret_service.go:520).

## Service tests — `secret/service/secret_service_test.go`
Uses a fake controller-runtime client (`fake.NewClientBuilder().WithScheme(scheme).Build()`) and `connect.NewRequest` wrappers (secret/service/secret_service_test.go:779). Covered claims: `validateScope` allows global / domain-only / domain+project and rejects project-without-domain; `getK8sSecretName` encoding matches `flytesecret.EncodeSecretName`/`EncodeK8sSecretName` and distinct scopes hash differently; `CreateSecret`→`GetSecret` round-trips; `GetSecret` not-found surfaces the user name (e.g. `my-secret1`) not the `u__org__` encoded form; `ListSecrets` with empty / domain-only / domain+project filters (3 → 2 → 1) and rejects project-without-domain; `K8sSecretWriter` output is readable by `flytesecret.NewK8sSecretFetcher` through the project→domain→org fallback IDs; all three writes (`CreateSecret`, `UpdateSecret`, `DeleteSecret`) POST identical `webhook.InvalidateRequest{Org, Domain, Project, Name}` to `webhook.InvalidateSecretPath`; OAuth2 client-credentials flow attaches `Bearer webhook-token`; invalidation failures must not fail the RPC (test name truncated at `TestSecretService_Inval`, body withheld).
## Setup — `secret/setup.go`
```go
const otelServiceName = "secret-service"

func Setup(ctx context.Context, sc *app.SetupContext) error {
    cfg := config.GetConfig()
    svc, err := service.NewSecretServiceWithConfig(ctx, sc.K8sClient, cfg.Webhook)
    // ...
    path, handler := secretconnect.NewSecretServiceHandler(svc, connect.WithInterceptors(otelInterceptor))
    sc.Mux.Handle(path, handler)
    logger.Infof(ctx, "Mounted SecretService at %s", path)
    return nil
}
```

Requires `sc.K8sClient` and `sc.Namespace`; registers OTel providers/tracer/meter for `secret-service` and builds the interceptor with `otelconnect.WithoutServerPeerAttributes()` (secret/setup.go:1093).
**Covers:** `secret/cmd/main.go`, `secret/config/config.go`, `secret/config/config_flags.go`, `secret/config/config_flags_test.go`, `secret/service/secret_service.go` (truncated), `secret/service/secret_service_test.go` (truncated), `secret/setup.go`
