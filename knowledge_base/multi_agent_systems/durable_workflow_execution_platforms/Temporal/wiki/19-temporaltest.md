[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Temporaltest
**In one sentence:** The `temporaltest` package provides helpers for writing end-to-end tests against a real Temporal server runnable via `go test` (temporaltest/README.md:1).
## Key points
- `TestServer` is a Temporal server on a system-chosen loopback port for end-to-end tests whose methods are not safe for concurrent use (temporaltest/server.go:1).
- `TestServer` is created by `NewServer(opts ...TestServerOption)`, pre-registers a random `temporaltest-%d` namespace, runs an ephemeral SQLite-backed `LiteServer`, and auto-registers `Stop` via `t.Cleanup` when `WithT` is set (temporaltest/server.go:104).
- `LiteServer` wraps `temporal.Server` with an auto-configured SQLite backend, supporting `Ephemeral` in-memory mode or file persistence via `DatabaseFilePath` with automatic schema migrations (temporaltest/internal/lite_server.go:1).
- `LiteServerConfig.apply` forces single-shard SQLite persistence, one `active` cluster, four services (`frontend`, `history`, `matching`, `worker`), disabled archival, and system-chosen frontend/metrics/pprof ports (temporaltest/internal/lite_server.go:76).
- `TestServerOption` implementations `WithT`, `WithBaseClientOptions`, `WithBaseWorkerOptions`, and `WithBaseServerOptions` configure the test handle, default client/worker options, and raw `temporal.ServerOption` passthrough (temporaltest/options.go:1).
- Workers created by `NewWorker`/`NewWorkerWithOptions` always force `WorkflowPanicPolicy = worker.FailWorkflow`, are started immediately, and are stopped with clients on `Stop` (temporaltest/server.go:43).
- Clients default to the pre-registered test namespace and a `testLogger` writing to `t.Log`, dial with a 10s timeout, are tracked for close on `Stop`, and the package promises Go API backwards compatibility except `WithBaseServerOptions` and `TestServer` base config/behavior (temporaltest/server.go:88, temporaltest/README.md:3).
---
## Package contract: README and license
`temporaltest/README.md:1`, verbatim:

```
The `temporaltest` package provides helpers for writing end to end tests against a real Temporal server which can be run via the `go test` command.
```

Backwards-compatibility policy, verbatim (temporaltest/README.md:3):

```
This package must not break Go API backwards compatibility in accordance with semantic versioning. One exception to this policy is the `WithBaseServerOptions` function, which may have breaking changes in any Temporal server release.
```

```
The base configuration (eg. dynamic config values) and behavior of `TestServer` may also be modified in any release. Such changes should be for the purposes of improving performance or stability for testing scenarios.
```

License is MIT, copyright Temporal Technologies Inc. 2025, Uber Technologies 2020, Datadog 2021 (temporaltest/LICENSE:1):

```
The MIT License
Copyright (c) 2025 Temporal Technologies Inc.  All rights reserved.
Copyright (c) 2020 Uber Technologies, Inc.
Copyright (c) 2021 Datadog, Inc.
```

## Lite server config: `internal/lite_server.go`
`LiteServerConfig` encodes options for `LiteServer` instances (temporaltest/internal/lite_server.go:33):

```go
type LiteServerConfig struct {
	Ephemeral bool
	DatabaseFilePath string
	FrontendIP string
	FrontendPort int
	MetricsPort int
	Namespaces []string
	SQLitePragmas map[string]string
	Logger log.Logger
	BaseConfig *config.Config
	DynamicConfig dynamicconfig.StaticClient
	SearchAttributes map[string]enumspb.IndexedValueType
}
```

| Field | Semantics in chunk |
|---|---|
| `Ephemeral bool` | When true, disables file persistence, uses in-memory driver; state resets on restart (temporaltest/internal/lite_server.go:34) |
| `DatabaseFilePath string` | Persists state to file; created with migrations if missing; required if `Ephemeral` is false (temporaltest/internal/lite_server.go:37) |
| `FrontendIP string` / `FrontendPort int` | Address/port for frontend service (temporaltest/internal/lite_server.go:42) |
| `MetricsPort int` | Prometheus handler port; system-chosen when 0; ignored with `WithCustomMetricsHandler` (temporaltest/internal/lite_server.go:46) |
| `Namespaces []string` | Automatically registered on start (temporaltest/internal/lite_server.go:52) |
| `SQLitePragmas map[string]string` | Applied as pragma statements on start; only `journal_mode` and `synchronous` allowed (temporaltest/internal/lite_server.go:54, temporaltest/internal/lite_server.go:342) |
| `Logger log.Logger` | Overrides default zap logger (temporaltest/internal/lite_server.go:56) |
| `BaseConfig *config.Config` | Default server config; storage/client always overridden; prefer over `WithConfig` which overrides all LiteServer settings (temporaltest/internal/lite_server.go:58) |
| `DynamicConfig dynamicconfig.StaticClient` | Dynamic config values used by server (temporaltest/internal/lite_server.go:68) |
| `SearchAttributes map[string]enumspb.IndexedValueType` | Custom search attributes added to all namespaces created on start (temporaltest/internal/lite_server.go:70) |

`applyDefaults` creates an empty `config.Config` and an info-level stdout zap logger when unset (temporaltest/internal/lite_server.go:173):

```go
func (cfg *LiteServerConfig) applyDefaults() {
	if cfg.BaseConfig == nil {
		cfg.BaseConfig = &config.Config{}
	}
	if cfg.Logger == nil {
		cfg.Logger = log.NewZapLogger(log.BuildZapLogger(log.Config{
			Stdout:     true,
			Level:      "info",
			OutputFile: "",
		}))
	}
}
```

`validate` rejects unknown pragmas and illegal `Ephemeral`/`DatabaseFilePath` combinations (temporaltest/internal/lite_server.go:186):

```go
if cfg.Ephemeral && cfg.DatabaseFilePath != "" {
	return fmt.Errorf("config option DatabaseFilePath is not supported in ephemeral mode")
}
if !cfg.Ephemeral && cfg.DatabaseFilePath == "" {
	return fmt.Errorf("config option DatabaseFilePath is required when ephemeral mode disabled")
}
```

Supported pragmas, verbatim (temporaltest/internal/lite_server.go:342):

```go
var supportedPragmas = map[string]struct{}{
	"journal_mode": {},
	"synchronous":  {},
}
```

`apply` behavior (temporaltest/internal/lite_server.go:76):
- SQLite `PluginName` with `mode=memory` + `cache=shared` + randomized db name when ephemeral, else `mode=rwc`; pragmas stored as `ConnectAttributes["_"+k]` (temporaltest/internal/lite_server.go:76).
- System-chosen `FrontendPort`/`MetricsPort`/`pprofPort` via `freeport.MustGetFreePort` when 0 (temporaltest/internal/lite_server.go:94).
- `Global.Membership{MaxJoinDuration: 30 * time.Second, BroadcastAddress: "127.0.0.1"}`, Prometheus metrics at `FrontendIP:MetricsPort/metrics`, single-history-shard SQLite `DefaultStore`/`VisibilityStore`, single `active` cluster with `FailoverVersionIncrement: 10`, `DCRedirectionPolicy: "noop"`, four services via `mustGetService(0..3)`, disabled history/visibility archival, and `PublicClient.HostPort = 127.0.0.1:FrontendPort` (temporaltest/internal/lite_server.go:102).

## Lite server lifecycle: `NewLiteServer`, `Start`/`Stop`, clients
`LiteServer` is a wrapper holding the inner server and frontend address (temporaltest/internal/lite_server.go:203):

```go
type LiteServer struct {
	internal         temporal.Server
	frontendHostPort string
}
```

`NewLiteServer(liteConfig *LiteServerConfig, opts ...temporal.ServerOption)` sequence (temporaltest/internal/lite_server.go:216):
1. `applyDefaults` + `validate`, then `apply(BaseConfig)` (temporaltest/internal/lite_server.go:216).
2. If not ephemeral and db file missing, verifies parent dir exists then `sqlite.SetupSchema(sqlConfig)` (temporaltest/internal/lite_server.go:226).
3. Pre-creates namespaces via `sqlite.NewNamespaceConfig(CurrentClusterName, ns, false, SearchAttributes)` + `sqlite.CreateNamespaces` (temporaltest/internal/lite_server.go:242).
4. Instantiates authorizer/claim mapper from `BaseConfig.Global.Authorization` (temporaltest/internal/lite_server.go:259).
5. Builds `serverOpts` with `WithConfig`, `ForServices(DefaultServices)`, `WithLogger`, `WithAuthorizer`, `WithClaimMapper`, optional `WithDynamicConfigClient` (fails if file-based dynamic config also set), appends caller `opts`, then `temporal.NewServer` (temporaltest/internal/lite_server.go:269).

Lifecycle and client helpers, verbatim signatures (temporaltest/internal/lite_server.go:304, temporaltest/internal/lite_server.go:329):

```go
func (s *LiteServer) Start() error {
	return s.internal.Start()
}
```

```go
func (s *LiteServer) Stop() error {
	return s.internal.Stop()
}
```

```go
func (s *LiteServer) NewClient(ctx context.Context, namespace string) (client.Client, error) {
	return s.NewClientWithOptions(ctx, client.Options{Namespace: namespace})
}
```

```go
func (s *LiteServer) NewClientWithOptions(ctx context.Context, options client.Options) (client.Client, error) {
	options.HostPort = s.frontendHostPort
	return client.Dial(options)
}
```

```go
func (s *LiteServer) FrontendHostPort() string {
	return s.frontendHostPort
}
```

Note `options.HostPort` is always overridden and same-process callers should prefer `NewClient`/`NewClientWithOptions` (temporaltest/internal/lite_server.go:324).

## Test logger: `logger.go`
`testLogger` implements the Go SDK `log.Logger` by writing to test output, visible only on failure or `-test.v` (temporaltest/logger.go:11):

```go
var _ log.Logger = &testLogger{}

type testLogger struct {
	t *testing.T
}
```

```go
func (tl *testLogger) logLevel(lvl, msg string, keyvals ...any) {
	if tl.t == nil {
		return
	}
	args := []any{lvl, msg}
	args = append(args, keyvals...)
	tl.t.Log(args...)
}
```

Level shims, verbatim (temporaltest/logger.go:27):

```go
func (tl *testLogger) Debug(msg string, keyvals ...any) {
	tl.logLevel("DEBUG", msg, keyvals)
}
func (tl *testLogger) Info(msg string, keyvals ...any) {
	tl.logLevel("INFO ", msg, keyvals)
}
func (tl *testLogger) Warn(msg string, keyvals ...any) {
	tl.logLevel("WARN ", msg, keyvals)
}
func (tl *testLogger) Error(msg string, keyvals ...any) {
	tl.logLevel("ERROR", msg, keyvals)
}
```

## Test server options: `options.go`
Option machinery, verbatim (temporaltest/options.go:11):

```go
type TestServerOption interface {
	apply(*TestServer)
}

type applyFunc func(*TestServer)

func (f applyFunc) apply(s *TestServer) { f(s) }
```

| Constructor | Exact effect |
|---|---|
| `WithT(t *testing.T) TestServerOption` | Directs worker/client logs to test logger; auto-stops server on test completion via `t.Cleanup` (temporaltest/options.go:23) |
| `WithBaseClientOptions(o client.Options) TestServerOption` | Sets `defaultClientOptions` for default clients/workers (temporaltest/options.go:30) |
| `WithBaseWorkerOptions(o worker.Options) TestServerOption` | Sets `defaultWorkerOptions`; always forces `o.WorkflowPanicPolicy = worker.FailWorkflow` for fast failure on panic/non-determinism (temporaltest/options.go:37) |
| `WithBaseServerOptions(options ...temporal.ServerOption) TestServerOption` | Appends raw `temporal.ServerOption` values not otherwise exposed; the only API exempt from semver compatibility (temporaltest/options.go:48, temporaltest/README.md:3) |

```go
func WithBaseServerOptions(options ...temporal.ServerOption) TestServerOption {
	return applyFunc(func(server *TestServer) {
		server.serverOptions = append(server.serverOptions, options...)
	})
}
```

## Test server lifecycle: `server.go`
`TestServer` shape, verbatim fields (temporaltest/server.go:23):

```go
type TestServer struct {
	server               *temporalite.LiteServer
	defaultTestNamespace string
	defaultClient        client.Client
	clients              []client.Client
	workers              []worker.Worker
	t                    *testing.T
	defaultClientOptions client.Options
	defaultWorkerOptions worker.Options
	serverOptions        []temporal.ServerOption
}
```

`NewServer(opts ...TestServerOption)` startup, verbatim core (temporaltest/server.go:104):

```go
func NewServer(opts ...TestServerOption) *TestServer {
	testNamespace := fmt.Sprintf("temporaltest-%d", rand.Intn(1e6))
	ts := TestServer{
		defaultTestNamespace: testNamespace,
	}
	for _, opt := range opts {
		opt.apply(&ts)
	}
	if ts.t != nil {
		ts.t.Cleanup(ts.Stop)
	}
	s, err := temporalite.NewLiteServer(&temporalite.LiteServerConfig{
		Namespaces: []string{ts.defaultTestNamespace},
		Ephemeral:  true,
		Logger:     log.NewNoopLogger(),
		DynamicConfig: dynamicconfig.StaticClient{
			dynamicconfig.ForceSearchAttributesCacheRefreshOnRead.Key(): []dynamicconfig.ConstrainedValue{{Value: true}},
		},
		FrontendIP: "127.0.0.1",
	}, ts.serverOptions...)
```

After start it sleeps 100ms to avoid a ringpop-go swim panic, and callers without `WithT` must call `Stop` manually (temporaltest/server.go:104).

Client/worker API:

```go
func (ts *TestServer) NewWorker(taskQueue string, registerFunc func(registry worker.Registry)) worker.Worker {
	return ts.NewWorkerWithOptions(taskQueue, registerFunc, ts.defaultWorkerOptions)
}
```

```go
func (ts *TestServer) NewWorkerWithOptions(taskQueue string, registerFunc func(registry worker.Registry), opts worker.Options) worker.Worker {
	opts.WorkflowPanicPolicy = worker.FailWorkflow
	w := worker.New(ts.GetDefaultClient(), taskQueue, opts)
	registerFunc(w)
	ts.workers = append(ts.workers, w)
	if err := w.Start(); err != nil {
		ts.fatal(err)
	}
	return w
}
```

```go
func (ts *TestServer) GetDefaultClient() client.Client {
	if ts.defaultClient == nil {
		ts.defaultClient = ts.NewClientWithOptions(ts.defaultClientOptions)
	}
	return ts.defaultClient
}
```

```go
func (ts *TestServer) NewClientWithOptions(opts client.Options) client.Client {
	if opts.Namespace == "" {
		opts.Namespace = ts.defaultTestNamespace
	}
	if opts.Logger == nil {
		opts.Logger = &testLogger{ts.t}
	}
	ctx, cancel := context.WithTimeout(context.Background(), 10*time.Second)
	defer cancel()
	c, err := ts.server.NewClientWithOptions(ctx, opts)
	if err != nil {
		ts.fatal(fmt.Errorf("error creating client: %w", err))
	}
	ts.clients = append(ts.clients, c)
	return c
}
```

Above covers defaults, 10s dial timeout, and client tracking (temporaltest/server.go:65, temporaltest/server.go:88). `GetDefaultNamespace()` returns the random namespace and `GetFrontendHostPort()` delegates to `LiteServer.FrontendHostPort` (temporaltest/server.go:72). `fatal` panics without `WithT`, else `t.Fatal` (temporaltest/server.go:35). `Stop` stops workers, closes clients, and only logs (via `t.Logf`) server shutdown errors so as not to fail an already-passing test (temporaltest/server.go:110).

## Usage and test harness: `server_test.go`
Canonical example, verbatim (temporaltest/server_test.go:3):

```go
func ExampleNewServer() {
	ts := temporaltest.NewServer(temporaltest.WithT(t))
	c := ts.GetDefaultClient()
	ts.NewWorker("hello_world", func(registry worker.Registry) {
		RegisterWorkflowsAndActivities(registry)
	})
	wfr, err := c.ExecuteWorkflow(
		context.Background(),
		client.StartWorkflowOptions{TaskQueue: "hello_world"},
		Greet,
		"world",
	)
	if err != nil {
		t.Fatal(err)
	}
	var result string
	if err := wfr.Get(context.Background(), &result); err != nil {
		t.Fatal(err)
	}
	fmt.Println(result)
	// Output: Hello world
}
```

Example workflow/activity pair (temporaltest/server_test.go:354):

```go
func Greet(ctx workflow.Context, subject string) (string, error) {
	var greeting string
	if err := workflow.ExecuteActivity(
		workflow.WithActivityOptions(ctx, workflow.ActivityOptions{ScheduleToCloseTimeout: time.Second}),
		PickGreeting,
	).Get(ctx, &greeting); err != nil {
		return "", err
	}
	return fmt.Sprintf("%s %s", greeting, subject), nil
}
```

```go
func PickGreeting(ctx context.Context) (string, error) {
	return "Hello", nil
}
```

```go
func RegisterWorkflowsAndActivities(r worker.Registry) {
	r.RegisterWorkflow(Greet)
	r.RegisterActivity(PickGreeting)
	r.RegisterActivityWithOptions(HandleIntercept, activity.RegisterOptions{Name: "HandleIntercept"})
}
```

Harness coverage in the chunk (temporaltest/server_test.go:36): `TestNewServer` round-trip, `TestNewWorkerWithOptions` (custom `Identity: "test-worker-with-options"` verified via `DescribeTaskQueue`), `TestDefaultWorkerOptions` (concurrency sizes 1), `TestBaseServerOptions` (deny-all claim mapper + default authorizer expects `PermissionDenied`), `TestClientWithCustomInterceptor`, `TestSearchAttributeRegistration` (add keyword attr, run `SearchAttrWorkflow` doing `UpsertSearchAttributes`, assert `ListWorkflowExecutions` visibility), and `BenchmarkRunWorkflow` (no-`WithT` server with deferred `Stop`).

## Truncated-file note
The chunk renders `temporaltest/README.md`, `temporaltest/logger.go`, `temporaltest/options.go`, and `temporaltest/server.go` in full, but marks two files truncated instead of showing their tails: `temporaltest/internal/lite_server.go` (`... (truncated, 684 more characters)` cuts the `getAllowedPragmas` body tail and helpers after it) and `temporaltest/server_test.go` (`... (truncated, 211 more characters)` cuts the tail of the interceptor test helper). Only the visible portions above are claimed.

**Covers:** `temporaltest/LICENSE`, `temporaltest/README.md`, `temporaltest/internal/lite_server.go`, `temporaltest/logger.go`, `temporaltest/options.go`, `temporaltest/server.go`, `temporaltest/server_test.go`
