> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Events
**In one sentence:** The events component is a thin `events-service` HTTP proxy that accepts action events and forwards them synchronously to the internal run service.
## Key points
- The binary entrypoint defines an `app.App` named `events-service` and delegates startup to `events.Setup` after copying `cfg.Server.Host/Port` into the setup context (events/cmd/main.go:13-26).
- Configuration is registered under the `events` section key with defaults `Server.Port 8092`, `Server.Host "0.0.0.0"`, and `RunService.URL "http://localhost:8090"` (events/config/config.go:8-14).
- `Config` holds only `Server ServerConfig` and `RunService serviceclient.ServiceConfig`, while `ServerConfig` holds only `Port int` and `Host string` (events/config/config.go:19-31).
- The generated pflag set exposes `server.port`, `server.host`, `runService.url`, and `runService.auth.*` flags (issuerUrl, clientId, clientSecret, clientSecretFile, scopes, audience) (events/config/config_flags.go:50-62).
- `EventsProxyService` wraps a `workflowconnect.InternalRunServiceClient` and its `Record` method validates the request, short-circuits empty event lists, and forwards the rest via `RecordActionEvents` (events/service/events_proxy_service.go:13-36).
- `Record` maps missing client to `CodeFailedPrecondition`, validation failures to `CodeInvalidArgument`, and forward errors or non-zero run-service status codes to `CodeInternal` (events/service/events_proxy_service.go:23-44).
- `Setup` registers OpenTelemetry providers/interceptors, builds the run-service HTTP client (overriding URL from `sc.BaseURL` when set), and mounts the `EventsProxyService` handler on `sc.Mux` (events/setup.go:21-53).
---
## Entrypoint (`events/cmd/main.go`)
Binary bootstrap for `events-service` (events/cmd/main.go:13-26):

```go
a := &app.App{
    Name:  "events-service",
    Short: "Events Service for Flyte",
    Setup: func(ctx context.Context, sc *app.SetupContext) error {
        cfg := eventsconfig.GetConfig()
        sc.Host = cfg.Server.Host
        sc.Port = cfg.Server.Port

        return events.Setup(ctx, sc)
    },
}
```

**Covers:** `events/cmd/main.go`

## Configuration (`events/config/config.go`)
Registered section, defaults, and struct shape (events/config/config.go:8-36):

```go
const configSectionKey = "events"

//go:generate pflags Config --default-var=defaultConfig

var defaultConfig = &Config{
    Server: ServerConfig{
        Port: 8092,
        Host: "0.0.0.0",
    },
    RunService: serviceclient.ServiceConfig{URL: "http://localhost:8090"},
}
```

```go
type Config struct {
    Server ServerConfig `json:"server"`
    RunService serviceclient.ServiceConfig `json:"runService" pflag:",Internal run service client configuration"`
}

type ServerConfig struct {
    Port int    `json:"port" pflag:",Port to bind the HTTP server"`
    Host string `json:"host" pflag:",Host to bind the HTTP server"`
}
```

| Field | JSON key | Default | pflag description |
|---|---|---|---|
| `Server.Port` | `port` | `8092` | `Port to bind the HTTP server` |
| `Server.Host` | `host` | `"0.0.0.0"` | `Host to bind the HTTP server` |
| `RunService` | `runService` | `URL: "http://localhost:8090"` | `Internal run service client configuration` |

`GetConfig()` returns `configSection.GetConfig().(*Config)` (events/config/config.go:34-36).

**Covers:** `events/config/config.go`

## Generated flags (`events/config/config_flags.go`, `events/config/config_flags_test.go`)
Generated pflag bindings for every config field (events/config/config_flags.go:50-62):

```go
cmdFlags.Int(fmt.Sprintf("%v%v", prefix, "server.port"), defaultConfig.Server.Port, "Port to bind the HTTP server")
cmdFlags.String(fmt.Sprintf("%v%v", prefix, "server.host"), defaultConfig.Server.Host, "Host to bind the HTTP server")
cmdFlags.String(fmt.Sprintf("%v%v", prefix, "runService.url"), defaultConfig.RunService.URL, "Internal run service base URL")
cmdFlags.String(fmt.Sprintf("%v%v", prefix, "runService.auth.type"), string(defaultConfig.RunService.Auth.Type), "Internal run service authentication type")
cmdFlags.String(fmt.Sprintf("%v%v", prefix, "runService.auth.issuerUrl"), defaultConfig.RunService.Auth.IssuerURL, "Internal run service OAuth 2.0 issuer URL")
cmdFlags.String(fmt.Sprintf("%v%v", prefix, "runService.auth.clientId"), defaultConfig.RunService.Auth.ClientID, "Internal run service OAuth 2.0 client ID")
cmdFlags.String(fmt.Sprintf("%v%v", prefix, "runService.auth.clientSecret"), defaultConfig.RunService.Auth.ClientSecret, "Internal run service OAuth 2.0 client secret")
cmdFlags.String(fmt.Sprintf("%v%v", prefix, "runService.auth.clientSecretFile"), defaultConfig.RunService.Auth.ClientSecretFile, "File containing the internal run service OAuth 2.0 client secret")
cmdFlags.StringSlice(fmt.Sprintf("%v%v", prefix, "runService.auth.scopes"), defaultConfig.RunService.Auth.Scopes, "Internal run service OAuth 2.0 scopes")
cmdFlags.String(fmt.Sprintf("%v%v", prefix, "runService.auth.audience"), defaultConfig.RunService.Auth.Audience, "Internal run service OAuth 2.0 token audience")
```

| Flag | Type | Default source |
|---|---|---|
| `server.port` | `Int` | `defaultConfig.Server.Port` |
| `server.host` | `String` | `defaultConfig.Server.Host` |
| `runService.url` | `String` | `defaultConfig.RunService.URL` |
| `runService.auth.type` | `String` | `defaultConfig.RunService.Auth.Type` |
| `runService.auth.issuerUrl` | `String` | `defaultConfig.RunService.Auth.IssuerURL` |
| `runService.auth.clientId` | `String` | `defaultConfig.RunService.Auth.ClientID` |
| `runService.auth.clientSecret` | `String` | `defaultConfig.RunService.Auth.ClientSecret` |
| `runService.auth.clientSecretFile` | `String` | `defaultConfig.RunService.Auth.ClientSecretFile` |
| `runService.auth.scopes` | `StringSlice` | `defaultConfig.RunService.Auth.Scopes` |
| `runService.auth.audience` | `String` | `defaultConfig.RunService.Auth.Audience` |

The companion test file only exercises flag plumbing: `decode_Config` with `StringToTimeDuration` / `StringToSlice(",")` hooks and `TestConfig_GetPFlagSet` / `TestConfig_SetFlags` overrides for `server.port`, `server.host`, and `runService.url` (events/config/config_flags_test.go:104-145).

**Covers:** `events/config/config_flags.go`, `events/config/config_flags_test.go`

## Proxy service (`events/service/events_proxy_service.go`)
The service struct and constructor hold the downstream run client (events/service/events_proxy_service.go:13-19):

```go
type EventsProxyService struct {
    runClient workflowconnect.InternalRunServiceClient
}

func NewEventsProxyService(runClient workflowconnect.InternalRunServiceClient) *EventsProxyService {
    return &EventsProxyService{runClient: runClient}
}
```

`Record` implements the synchronous forward path (events/service/events_proxy_service.go:22-47):

```go
func (s *EventsProxyService) Record(ctx context.Context, req *connect.Request[workflow.RecordRequest]) (*connect.Response[workflow.RecordResponse], error) {
    if s.runClient == nil {
        return nil, connect.NewError(connect.CodeFailedPrecondition, fmt.Errorf("run client is not initialized"))
    }
    if err := req.Msg.Validate(); err != nil {
        logger.Errorf(ctx, "invalid EventsProxyService.Record request: %v", err)
        return nil, connect.NewError(connect.CodeInvalidArgument, err)
    }
    if len(req.Msg.GetEvents()) == 0 {
        return connect.NewResponse(&workflow.RecordResponse{}), nil
    }

    recordEventReq := &workflow.RecordActionEventsRequest{Events: req.Msg.GetEvents()}
    recordActionResp, err := s.runClient.RecordActionEvents(ctx, connect.NewRequest(recordEventReq))
    if err != nil {
        logger.Warnf(ctx, "failed to forward action events to run service: %v", err)
        return nil, connect.NewError(connect.CodeInternal, err)
    }
    status := recordActionResp.Msg.GetStatus()
    if status != nil && status.Code != 0 {
        logger.Warnf(ctx, "run service returned non-ok status for action events: code=%d, msg=%s", status.Code, status.Message)
        return nil, connect.NewError(connect.CodeInternal, fmt.Errorf("run service failed: %s", status.Message))
    }

    return connect.NewResponse(&workflow.RecordResponse{}), nil
}
```

**Covers:** `events/service/events_proxy_service.go`

## Setup (`events/setup.go`)
Wires telemetry, the run client, and the Connect handler (events/setup.go:21-53):

```go
const otelServiceName = "events-service"

func Setup(ctx context.Context, sc *app.SetupContext) error {
    cfg := config.GetConfig()

    otelCfg := otelutils.GetConfig()
    if err := otelutils.RegisterProvidersWithContext(ctx, otelServiceName, otelCfg); err != nil {
        return fmt.Errorf("registering otel providers: %w", err)
    }
    otelInterceptor, err := otelconnect.NewInterceptor(
        otelconnect.WithTracerProvider(otelutils.GetTracerProvider(otelServiceName)),
        otelconnect.WithMeterProvider(otelutils.GetMeterProvider(otelServiceName)),
        otelconnect.WithoutServerPeerAttributes(),
    )
    if err != nil {
        return fmt.Errorf("creating otel interceptor: %w", err)
    }

    runServiceCfg := cfg.RunService
    if sc.BaseURL != "" {
        runServiceCfg.URL = sc.BaseURL
    }
    runHTTPClient, err := serviceclient.NewHTTPClient(ctx, http.DefaultClient, runServiceCfg)
    if err != nil {
        return fmt.Errorf("events: configure run service client: %w", err)
    }
    runClient := workflowconnect.NewInternalRunServiceClient(runHTTPClient, runServiceCfg.URL, connect.WithInterceptors(otelInterceptor))

    eventsSvc := service.NewEventsProxyService(runClient)

    path, handler := workflowconnect.NewEventsProxyServiceHandler(eventsSvc, connect.WithInterceptors(otelInterceptor))
    sc.Mux.Handle(path, handler)
    logger.Infof(ctx, "Mounted EventsProxyService at %s", path)

    return nil
}
```

**Covers:** `events/setup.go`
**Covers:** events/cmd/main.go, events/config/config.go, events/config/config_flags.go, events/config/config_flags_test.go, events/service/events_proxy_service.go, events/setup.go
