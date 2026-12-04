[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Temporal
**In one sentence:** The `temporal` package is the top-level server bootstrapper that wires config, persistence, metrics, TLS, and the frontend/history/matching/worker services together via Uber Fx and exposes `NewServer`/`Server` lifecycle plus environment and cluster-metadata helpers.
## Key points
- `NewServer(opts ...ServerOption)` builds the server via `NewServerFx(TopLevelModule, opts...)`, and `Server` is only `Start() error` / `Stop() error` (temporal/server.go:44-46, temporal/server.go:16-20).
- `TopLevelModule` provides `NewServerFxImpl`, `ServerOptionsProvider`, the four service providers plus internal-frontend, `ApplyClusterMetadataConfigProvider`, and includes `dynamicconfig.Module`, `pprof.Module`, `TraceExportModule`, `chasm.Module`, `serialization.Module`, `FxLogAdapter`, and `ServerLifetimeHooks` (temporal/fx.go:137-158).
- `ServerOptionsProvider` applies defaults for logger, metrics handler, dynamic-config client (file-based or noop), TLS provider, Elasticsearch client, static-host validation, and remote-cluster auth checks before returning the full `serverOptionsProvider` struct (temporal/fx.go:174-335).
- `ServerImpl.Start` initializes system namespaces then starts services, while `Stop` closes `stoppedCh`, stops services in reverse `initOrder`, and stops the metrics handler (temporal/server_impl.go:88-107, temporal/server_impl.go:109-124).
- Multi-service processes start in `initOrder` matching=1, history=2, frontend/internal-frontend=3, worker=4 and stop in reverse order with `serviceStartTimeout=15s` doubled against `MaxJoinDuration` (temporal/server_impl.go:47-53, temporal/server_impl.go:126-146, temporal/server.go:9-13).
- `ClusterMetadataLoader.LoadAndMergeWithStaticConfig` iterates all DB cluster records via `cluster.GetAllClustersIter`, converts with `ClusterInformationFromDB`, backfills shard count, and overwrites `svc.ClusterMetadata.ClusterInformation[clusterName]` (temporal/cluster_metadata_loader.go:30-42, temporal/cluster_metadata_loader.go:44-50).
- For the current cluster the DB record keeps the static-config `RPCAddress` (`newMetadata.RPCAddress = currentMetadata.RPCAddress`); for remote clusters static-config entries are deprecated and ignored with a warning to use TCTL, and zero `ShardCount` is backfilled from `svc.Persistence.NumHistoryShards` (temporal/cluster_metadata_loader.go:53-69, temporal/cluster_metadata_loader.go:73-77).
- Server code never reads env vars directly except `GetLocalhostIP()` for gRPC/ringpop listeners; `temporal/environment` helpers supply only test/tool defaults for Cassandra/MySQL/Postgres/ES hosts and ports (temporal/environment/env.go:10-17, temporal/environment/env.go:58-67).
---
## Server entrypoint and service sets
`temporal/server.go:9-13`:
```go
const (
	mismatchLogMessage  = "Supplied configuration key/value mismatches persisted cluster metadata. Continuing with the persisted value as this value cannot be changed once initialized."
	serviceStartTimeout = time.Duration(15) * time.Second
	serviceStopTimeout  = time.Duration(5) * time.Minute
)
```
`temporal/server.go:16-20`:
```go
type (
	Server interface {
		Start() error
		Stop() error
	}
)
```
`temporal/server.go:25-40`:
```go
Services = []string{
	string(primitives.FrontendService),
	string(primitives.InternalFrontendService),
	string(primitives.HistoryService),
	string(primitives.MatchingService),
	string(primitives.WorkerService),
}
DefaultServices = []string{
	string(primitives.FrontendService),
	string(primitives.HistoryService),
	string(primitives.MatchingService),
	string(primitives.WorkerService),
}
```
`temporal/server.go:44-46`:
```go
func NewServer(opts ...ServerOption) (Server, error) {
	return NewServerFx(TopLevelModule, opts...)
}
```
`Services` keeps the `ServerOptions` interface stable as strings (temporal/server.go:23-25); `DefaultServices` is used when services are not given on the command line (temporal/server.go:35-37).

## Fx wiring (`temporal/fx.go`)
Init errors (temporal/fx.go:67-70):
```go
clusterMetadataInitErr           = errors.New("failed to initialize current cluster metadata")
missingCurrentClusterMetadataErr = errors.New("missing current cluster metadata under clusterMetadata.ClusterInformation")
missingServiceInStaticHosts      = errors.New("hosts are missing in static hosts for service: ")
```
Service grouping types (temporal/fx.go:73-94):
```go
ServicesGroupOut struct {
	fx.Out
	Services *ServicesMetadata `group:"services"`
}
ServicesGroupIn struct {
	fx.In
	Services []*ServicesMetadata `group:"services"`
}
ServicesMetadata struct {
	app         *fx.App
	serviceName primitives.ServiceName
	logger      log.Logger
}
ServerFx struct {
	app                        *fx.App
	startupSynchronizationMode synchronizationModeParams
	logger                     log.Logger
}
```
`serverOptionsProvider` carries `ServerOptions`, `StopChan`, `StartupSynchronizationMode`, `Config`, `PProfConfig`, `LogConfig`, `ServiceNames`, `NamespaceLogger`, `ServiceResolver`, custom datastore/visibility/archiver factories, `SearchAttributesMapper`, frontend/stream interceptors, `Authorizer`, `ClaimMapper`, `AudienceGetter`, `TokenProvider`, `ServiceHosts`, plus overridable `Logger`, `ClientFactoryProvider`, `PersistenceFactoryProvider`, `DynamicConfigClient`, `TLSConfigProvider`, `EsClient`, `MetricsHandler`, `TestHooks`, `EventLoggerProvider` (temporal/fx.go:95-134).
Top-level module (temporal/fx.go:137-158):
```go
TopLevelModule = fx.Options(
	fx.Provide(
		NewServerFxImpl,
		ServerOptionsProvider,
		resource.ArchivalMetadataProvider,
		TaskCategoryRegistryProvider,
		HistoryServiceProvider,
		MatchingServiceProvider,
		FrontendServiceProvider,
		InternalFrontendServiceProvider,
		WorkerServiceProvider,
		ApplyClusterMetadataConfigProvider,
	),
	dynamicconfig.Module,
	pprof.Module,
	TraceExportModule,
	chasm.Module,
	serialization.Module,
	FxLogAdapter,
	fx.Invoke(ServerLifetimeHooks),
)
```
Constructor (temporal/fx.go:160-172):
```go
func NewServerFx(topLevelModule fx.Option, opts ...ServerOption) (*ServerFx, error) {
	var s ServerFx
	s.app = fx.New(
		topLevelModule,
		fx.Supply(opts),
		fx.Populate(&s.startupSynchronizationMode),
		fx.Populate(&s.logger),
	)
	if err := s.app.Err(); err != nil {
		return nil, err
	}
	return &s, nil
}
```
`ServerOptionsProvider` behavior visible in the chunk (temporal/fx.go:174-335): loads/validates options, builds Zap logger when unset, verifies persistence version, creates stop channel, defaults `client.FactoryProvider` and `PersistenceFactoryProvider()`, builds metrics handler, selects OTEL no-op `LoggerProvider` unless `WithCustomEventLoggerProvider` was used, builds file-based or noop dynamic-config client, merges `testHooks`, builds TLS provider, builds ES client from primary or secondary visibility store and injects `elasticsearchHttpClient`, validates that static hosts cover all `DefaultServices`, and rejects `RemoteClusterAuth.Require` without `TokenProvider` or `TokenProvider` without remote-cluster TLS.

> Truncated: `temporal/fx.go` (1260 lines) is cut in the chunk after `// Start temp` — lifecycle hooks, cluster-metadata init/update helpers (`initCurrentClusterMetadataRecord`, `updateCurrentClusterMetadataRecord`, `overwriteCurrentClusterMetadataWithDBRecord`, `updateIndexSearchAttributes`), and per-service providers are not visible; do not infer them. `temporal/fx_test.go` (437 lines) is cut mid-table (`TestUpdateIndexSearchAttributes` onward) — remaining cases and helpers are not visible.

## Server implementation (`temporal/server_impl.go`)
Struct (temporal/server_impl.go:28-42):
```go
ServerImpl struct {
	so               *serverOptions
	servicesMetadata []*ServicesMetadata
	stoppedCh        chan any
	logger           log.Logger
	namespaceLogger  resource.NamespaceLogger
	persistenceConfig          config.Persistence
	clusterMetadata            *cluster.Config
	persistenceFactoryProvider persistenceClient.FactoryProviderFn
	metricsHandler             metrics.Handler
	tracerProvider             trace.TracerProvider
	serializer                 serialization.Serializer
}
```
Start order (temporal/server_impl.go:47-53):
```go
var initOrder = map[primitives.ServiceName]int{
	primitives.MatchingService:         1,
	primitives.HistoryService:          2,
	primitives.InternalFrontendService: 3,
	primitives.FrontendService:         3,
	primitives.WorkerService:           4,
}
```
Worker depends on frontend, which depends on matching and history (temporal/server_impl.go:44-46). `NewServerFxImpl(opts, logger, namespaceLogger, stoppedCh, servicesGroup, persistenceConfig, clusterMetadata, persistenceFactoryProvider, metricsHandler, serializer)` appends non-nil grouped services and stores the serializer for `Start()` (temporal/server_impl.go:56-86). `Start(ctx)` logs service names and config, calls `initSystemNamespaces`, then `startServices()` (temporal/server_impl.go:88-107). `Stop(ctx)` closes `stoppedCh`, sorts a clone by `-initOrder`, stops each `svc`, then stops `metricHandler` (temporal/server_impl.go:109-124). `startServices()` uses `timeout := max(serviceStartTimeout, 2*MaxJoinDuration)`, sorts a clone by `initOrder`, and aggregates per-service errors with `multierr` (temporal/server_impl.go:126-146). `initSystemNamespaces` builds a datastore factory with `ClusterName(currentClusterName)`, `ServiceNameTag(primitives.ServerService)`, and `telemetry.NoopTracerProvider`, opens a metadata manager, and calls `InitializeSystemNamespaces(ctx, currentClusterName)` with a 30s `SystemBackgroundHighCallerInfo` context (temporal/server_impl.go:148-198).

## Server options (`temporal/server_option.go`, `temporal/server_options.go`)
`ServerOption` is `apply(*serverOptions)` with `applyFunc` adapter (temporal/server_option.go:27-34). Exact option names and parameters visible in the chunk:

| Option | Parameter |
|---|---|
| `WithConfig` | `cfg *config.Config` |
| `WithConfigLoader` | `configDir string, env string, zone string` |
| `WithServerConfigFilePath` | `filePath string` |
| `ForServices` | `names []string` |
| `WithStaticHosts` | `hostsByService map[primitives.ServiceName]static.Hosts` |
| `InterruptOn` | `interruptCh <-chan any` |
| `WithLogger` | `logger log.Logger` |
| `WithNamespaceLogger` | `namespaceLogger log.Logger` |
| `WithAuthorizer` | `authorizer authorization.Authorizer` |
| `WithTLSConfigFactory` | `tlsConfigProvider encryption.TLSConfigProvider` |
| `WithClaimMapper` | `claimMapper func(cfg *config.Config) authorization.ClaimMapper` |
| `WithAudienceGetter` | `audienceGetter func(cfg *config.Config) authorization.JWTAudienceMapper` |
| `WithPersistenceServiceResolver` | `r resolver.ServiceResolver` |
| `WithElasticsearchHttpClient` | `c *http.Client` |
| `WithDynamicConfigClient` | `c dynamicconfig.Client` |
| `WithCustomDataStoreFactory` | `customFactory persistenceclient.AbstractDataStoreFactory` |
| `WithCustomVisibilityStoreFactory` | `customFactory visibility.VisibilityStoreFactory` |
| `WithCustomHistoryArchiverFactory` | `factory provider.CustomHistoryArchiverFactory` |
| `WithCustomVisibilityArchiverFactory` | `factory provider.CustomVisibilityArchiverFactory` |
| `WithClientFactoryProvider` | `clientFactoryProvider client.FactoryProvider` |
| `WithPersistenceFactoryProvider` | `persistenceFactoryProvider persistenceclient.FactoryProviderFn` |
| `WithSearchAttributesMapper` | `m searchattribute.Mapper` |
| `WithChainedFrontendGrpcInterceptors` | `interceptors ...grpc.UnaryServerInterceptor` |
| `WithAdditionalStreamInterceptors` | `interceptors ...grpc.StreamServerInterceptor` |
| `WithTokenProvider` | `tp auth.TokenProvider` |
| `WithCustomMetricsHandler` | `provider metrics.Handler` |
| `WithTestHooks` | `testHooks testhooks.TestHooks` |
| `WithCustomEventLoggerProvider` | `loggerProvider otellog.LoggerProvider` |

`WithStaticHosts` requires at least one host for all required services and a self-address for every `ForServices` entry (temporal/server_option.go:67-74). `WithChainedFrontendGrpcInterceptors` appends after internal `ServerInterceptors` in supplied order (temporal/server_option.go:200-210); `WithAdditionalStreamInterceptors` appends to `additionalStreamInterceptors` (temporal/server_option.go:212-221). `WithTokenProvider` is for outbound remote-cluster auth (temporal/server_option.go:223-227). `WithCustomEventLoggerProvider` feeds `events.NewHandler`; unset discards via no-op (temporal/server_option.go:246-254).

`serverOptions` fields: `serviceNames`, `config`, `configDir`, `env`, `zone`, `configFilePath`, `hostsByService`, `startupSynchronizationMode`, `logger`, `namespaceLogger`, `authorizer`, `tlsConfigProvider`, `claimMapper`, `audienceGetter`, `persistenceServiceResolver`, `elasticsearchHttpClient`, `dynamicConfigClient`, custom datastore/visibility/archiver factories, `clientFactoryProvider`, `persistenceFactoryProvider`, `searchAttributesMapper`, `customFrontendInterceptors`, `additionalStreamInterceptors`, `metricHandler`, `eventLoggerProvider`, `tokenProvider`, `testHooks` (temporal/server_options.go:35-69). `newServerOptions` defaults `persistenceServiceResolver` to `resolver.NewNoopResolver()` then applies each opt (temporal/server_options.go:72-82). `loadAndValidate` rejects any service not in `Services`, loads config when nil, then validates (temporal/server_options.go:84-104). `loadConfig` forbids combining `configFilePath` with `env`/`configDir`/`zone` and uses `config.WithConfigFile` or `WithEnv`/`WithConfigDir`/`WithZone` (temporal/server_options.go:106-130). `validateConfig` calls `so.config.Validate()` and requires `so.config.Services[string(name)]` for each requested service (temporal/server_options.go:132-143).

## Cluster metadata loader (`temporal/cluster_metadata_loader.go`)
Type and constructor (temporal/cluster_metadata_loader.go:14-27):
```go
// ClusterMetadataLoader loads cluster metadata from the database and merges it with the static config.
// TODO: move this to the [cluster] package. It is here temporarily to avoid a circular dependency.
type ClusterMetadataLoader struct {
	manager persistence.ClusterMetadataManager
	logger  log.Logger
}
func NewClusterMetadataLoader(manager persistence.ClusterMetadataManager, logger log.Logger) *ClusterMetadataLoader {
```
Main loop (temporal/cluster_metadata_loader.go:30-42):
```go
func (c *ClusterMetadataLoader) LoadAndMergeWithStaticConfig(ctx context.Context, svc *config.Config) error {
	iter := cluster.GetAllClustersIter(ctx, c.manager)
	for iter.HasNext() {
		item, err := iter.Next()
		if err != nil {
			return err
		}
		newMetadata := cluster.ClusterInformationFromDB(item)
		c.mergeMetadataFromDBWithStaticConfig(svc, item.ClusterName, newMetadata)
	}
	return nil
}
```
Merge (temporal/cluster_metadata_loader.go:44-50):
```go
func (c *ClusterMetadataLoader) mergeMetadataFromDBWithStaticConfig(svc *config.Config, clusterName string, newMetadata *cluster.ClusterInformation) {
	c.backfillShardCount(svc, newMetadata)
	if currentMetadata, ok := svc.ClusterMetadata.ClusterInformation[clusterName]; ok {
		c.reconcileMetadata(svc, clusterName, currentMetadata, newMetadata)
	}
	svc.ClusterMetadata.ClusterInformation[clusterName] = *newMetadata
}
```
Current-cluster reconciliation keeps static RPC address and logs `Use rpc address %v for cluster %v.`; remote static entries log `ClusterInformation in static config is deprecated. Please use TCTL tool to configure remote cluster connections` (temporal/cluster_metadata_loader.go:53-69). Backfill (temporal/cluster_metadata_loader.go:73-77):
```go
func (c *ClusterMetadataLoader) backfillShardCount(svc *config.Config, newMetadata *cluster.ClusterInformation) {
	if newMetadata.ShardCount == 0 {
		newMetadata.ShardCount = svc.Persistence.NumHistoryShards
	}
}
```
Test `TestNewClusterMetadataLoader` shows current-cluster `RPCAddress: "rpc_old"` preserved while `HTTPAddress` updates to `"http_new"`, remote `remote_cluster1` fully overwritten to `rpc_new`/`http_new`, and new `remote_cluster2` added (temporal/cluster_metadata_loader_test.go:31-86).

## Environment helpers (`temporal/environment/env.go`)
Only `GetLocalhostIP()` is used by server listeners; the rest serve persistence/functional tests and DB-tool flag defaults, and server code otherwise uses the config file built from `config_template.yaml` plus env vars (temporal/environment/env.go:10-17). Lookup prefers first IPv4, falls back to last IP or `127.0.0.1` on error/empty (temporal/environment/env.go:41-55):
```go
func GetLocalhostIP() string {
	localhostIP := os.Getenv(localhostIPEnv)
	ip := net.ParseIP(localhostIP)
	if ip != nil {
		return ip.String()
	}
	return lookupLocalhostIP("localhost")
}
```

| Helper | Env var | Default when unset |
|---|---|---|
| `GetLocalhostIP` | `LOCALHOST_IP` | lookup `localhost`, fallback `127.0.0.1` |
| `GetCassandraAddress` | `CASSANDRA_SEEDS` | `GetLocalhostIP()` |
| `GetCassandraPort` | `CASSANDRA_PORT` | `9042` |
| `GetESAddress` | `ES_SEEDS` | `GetLocalhostIP()` |
| `GetESPort` | `ES_PORT` | `9200` |
| `GetESVersion` | `ES_VERSION` | `v7` |
| `GetMySQLAddress` | `MYSQL_SEEDS` | `GetLocalhostIP()` |
| `GetMySQLPort` | `MYSQL_PORT` | `3306` |
| `GetPostgreSQLAddress` | `POSTGRES_SEEDS` | `GetLocalhostIP()` |
| `GetPostgreSQLPort` | `POSTGRES_PORT` | `5432` |

All rows grounded in (temporal/environment/env.go:18-39, temporal/environment/env.go:58-165). Port getters `panic(fmt.Sprintf("error getting env %v", ...))` on non-numeric values (temporal/environment/env.go:79-90, temporal/environment/env.go:100-111, temporal/environment/env.go:130-143, temporal/environment/env.go:154-165). Tests cover `lookupLocalhostIP("localhost")` is loopback, missing host returns `127.0.0.1`, and `"::1"` returns IPv6 when only IPv6 exists (temporal/environment/env_test.go:10-39).

## Interrupt (`temporal/interrupt.go`)
```go
func InterruptCh() <-chan any {
	c := make(chan os.Signal, 1)
	signal.Notify(c, os.Interrupt, syscall.SIGTERM)
	ret := make(chan any, 1)
	go func() {
		s := <-c
		ret <- s
		close(ret)
	}()
	return ret
}
```
Buffered signal channel listens for `os.Interrupt` and `SIGTERM`, forwards the first signal as `any`, then closes (temporal/interrupt.go:9-21). Pairs with `InterruptOn`, which sets `blockingStart=true` and stores the channel (temporal/server_option.go:76-82).

## Tests (`temporal/server_test.go`, `temporal/fx_test.go`)
`TestNewServer` / `TestNewServerWithOTEL` / `TestNewServerWithJSONEncoding` all run `runAndTestServer`, which loads `development-sqlite` config with a random DB name and free ports, starts `DefaultServices` with an error-log detector and static dynamic-config partition counts, registers a namespace, executes `SimpleWorkflow` returning `"Hello World"`, asserts the workflow task backlogs via `GetTaskQueueTasks`, runs an SDK worker, and asserts the result (temporal/server_test.go:42-70, temporal/server_test.go:71-156). `loadSQLiteConfig` pins `development-sqlite` plus `dynamicconfig/development-sql.yaml`; `setTestPorts` randomizes Prometheus, gRPC/membership/HTTP, and pprof ports (temporal/server_test.go:167-204). `TestInitCurrentClusterMetadataRecord` expects `SaveClusterMetadata` with `Version 0` and shard count from `NumHistoryShards`; `TestUpdateCurrentClusterMetadataRecord` expects empty `ClusterName`, zero shard count, `Version 1`; `TestOverwriteCurrentClusterMetadataWithDBRecord` copies `FailoverVersionIncrement=10000`, `EnableGlobalNamespace=true`, `NumHistoryShards=1024` from the DB record (temporal/fx_test.go:20-51, temporal/fx_test.go:53-88, temporal/fx_test.go:90-114).

**Covers:** `temporal/cluster_metadata_loader.go`, `temporal/cluster_metadata_loader_test.go`, `temporal/environment/env.go`, `temporal/environment/env_test.go`, `temporal/fx.go` (truncated), `temporal/fx_test.go` (truncated), `temporal/interrupt.go`, `temporal/server.go`, `temporal/server_impl.go`, `temporal/server_option.go`, `temporal/server_options.go`, `temporal/server_test.go`
