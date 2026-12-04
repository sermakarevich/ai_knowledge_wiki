> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# flytestdlib
**In one sentence:** `flytestdlib` is the shared Go standard library for Flyte services, providing typed config, pflag generation, object storage, caching, logging, metrics, and service-bootstrap primitives.
## Key points
- Service bootstrap `App` builds a cobra root command with a `--config` flag, wires viper-backed config init, and serves HTTP plus background workers with graceful shutdown (`flytestdlib/app/app.go:25`, `flytestdlib/app/app.go:43`, `flytestdlib/app/app.go:61`, `flytestdlib/app/app.go:164`).
- Typed config registers case-insensitive `Section`s (`RegisterSection`/`MustRegisterSection`) with JSON-marshalable structs carrying `json` + `pflag` tags, plus `Duration`/`URL`/`Port`/`Regexp` wrappers implementing pflag `Set`/`Type` (`flytestdlib/config/section.go:16`, `flytestdlib/config/section.go:57`, `flytestdlib/config/duration.go:10`, `flytestdlib/config/url.go:10`, `flytestdlib/config/port.go:11`).
- `cli/pflags` generates `GetPFlagSet` implementations from struct tags (`json` name + `pflag:"default,usage"`), restricted to viper-parseable kinds (ints, bool, string, `map[string]string`) (`flytestdlib/cli/pflags/api/tag.go:12`, `flytestdlib/cli/pflags/api/generator.go:20`).
- `storage.DataStore` abstracts blob access (`DataReference` string) over stow/S3/minio/local/mem/redis backends selected by `Config.Type`, with naive `copyImpl.CopyRaw` read-then-write fallback and a scheme-dispatching `routingStore` (`flytestdlib/storage/storage.go:23`, `flytestdlib/storage/storage.go:85`, `flytestdlib/storage/config.go:21`, `flytestdlib/storage/rawstores.go:14`, `flytestdlib/storage/copy_impl.go:33`).
- `cache` wraps gocache with `TypeInMemoryFixedSize` (freecache) or `TypeRedis` (go-redis), created via `NewFactory`, plus `NamespacedCache` key prefixing and proto/msgpack `Marshaler` (`flytestdlib/cache/config.go:21`, `flytestdlib/cache/factory.go:64`, `flytestdlib/cache/namespaced.go:37`, `flytestdlib/cache/marshaler.go:66`).
- Observability splits three ways: logrus-based context-aware `logger` (`Logger` section, `show-source`/`mute`/`level`/`formatter`), `profutils` HTTP endpoints (`/healthcheck`, `/metrics`, `/version`, `/config`), and `promutils.Scope` with OTEL exporters (`noop`/`file`/`jaeger`/`otlpgrpc`/`otlphttp`) (`flytestdlib/logger/config.go:11`, `flytestdlib/logger/config.go:39`, `flytestdlib/logger/logger.go:71`, `flytestdlib/profutils/server.go:19`, `flytestdlib/otelutils/config.go:17`, `flytestdlib/otelutils/factory.go:40`).
- Small primitives fill gaps: uint32-backed atomic `Bool`, `sets.Generic` keyed by `GetID()`, `futures.Future` (`Ready`/`Get`), `WeightedRandomList`, `BitSet`, `Filter` (fastcheck), `pbhash.ComputeHash`, coded `errors.Errorf`/`Wrapf`, and `version` ldflags-injected `Build`/`Version` (`flytestdlib/atomic/atomic.go:23`, `flytestdlib/sets/generic_set.go:11`, `flytestdlib/futures/future.go:11`, `flytestdlib/random/weighted_random_list.go:14`, `flytestdlib/bitarray/bitset.go:13`, `flytestdlib/fastcheck/iface.go:17`, `flytestdlib/pbhash/pbhash.go:24`, `flytestdlib/errors/error.go:57`, `flytestdlib/errors/error.go:65`, `flytestdlib/version/version.go:17`).
- Database and service clients are config-driven: `DbConfig` (pool sizes + `PostgresConfig`) opened by `GetDB`, `Migrate` for embedded migrations, and `ServiceConfig{URL, Auth}` building OAuth2 client-credentials HTTP clients (`flytestdlib/database/config.go:35`, `flytestdlib/database/db.go:14`, `flytestdlib/database/migrate.go:34`, `flytestdlib/serviceclient/client.go:24`, `flytestdlib/serviceclient/client.go:35`).
---
## app — shared service skeleton
`App` is the entry-point skeleton (`flytestdlib/app/app.go:25`):
```go
type App struct {
	Name string
	Short string
	Setup func(ctx context.Context, sc *SetupContext) error
}
```
- `Run()` executes `Command()` (`flytestdlib/app/app.go:43`); `Command()` sets `Use: a.Name`, `SilenceUsage: true`, `PersistentPreRunE: initConfig`, `RunE: a.serve` and registers `--config` plus viper pflags (`flytestdlib/app/app.go:61`).
- `serve` initializes the logger, builds a default `SetupContext{Host: "0.0.0.0", Port: 8080}`, calls `Setup`, registers `/healthz` + `/readyz`, wraps with optional `Middleware` and gzip-decompress middleware, starts the HTTP server and workers, and shuts down gracefully with a 30s deadline where a second SIGINT/SIGTERM forces exit (`flytestdlib/app/app.go:115`, `flytestdlib/app/app.go:164`).
- `SetupContext` carries `Host`, `Port`, `Mux *http.ServeMux`, `DB *sqlx.DB`, `K8sClient client.WithWatch`, `K8sConfig *rest.Config`, `K8sCache cache.Cache`, `DataStore *storage.DataStore`, `Namespace`, `BaseURL`, `Scope promutils.Scope`, `Middleware` (`flytestdlib/app/context.go:30`); `AddWorker(name, fn)` registers a `WorkerFunc func(ctx) error` and `AddReadyCheck(fn)` registers `/readyz` checks (`flytestdlib/app/context.go:74`).
- `K8sConfig` holds `KubeConfig`, `Namespace`, `QPS`, `Burst`, `Timeout`, `ClusterName` with `json`/`pflag` tags (`flytestdlib/app/k8s.go:22`); `InitKubernetesClient` tries in-cluster config then default kubeconfig, applies QPS/burst/timeout, creates `client.NewWithWatch`, and ensures the namespace exists (`flytestdlib/app/k8s.go:41`); `InitAppScheme` registers Knative Serving types into the client-go scheme.
- `ServerError` wraps `*status.Status` with `Code()`, `WithDetails(proto.Message)`, `GRPCStatus()`, constructed by `NewServerError(code, message)` / `NewServerErrorf` / `NewServerErrorFromStatus`.

## config — typed sections over viper
Core abstraction (`flytestdlib/config/section.go:16`):
```go
type Section interface {
	GetConfig() Config
	GetConfigUpdatedHandler() SectionUpdated
	SetConfig(config Config) error
	GetConfigChangedAndClear() bool
	GetSection(key SectionKey) Section
	GetSections() SectionMap
	RegisterSectionWithUpdates(key SectionKey, configSection Config, updatesFn SectionUpdated) (Section, error)
	MustRegisterSectionWithUpdates(key SectionKey, configSection Config, updatesFn SectionUpdated) Section
	RegisterSection(key SectionKey, configSection Config) (Section, error)
	MustRegisterSection(key SectionKey, configSection Config) Section
}
```
- `Accessor` (`flytestdlib/config/accessor.go:32`) exposes `InitializePflags`, `UpdateConfig`, `GetConfig`, `GetSection`; the viper implementation searches `cfgFile`, `.`, `/etc/flyte/config` and supports `StrictMode`.
- Scalar wrappers: `Duration{time.Duration}` marshals as string, accepts float64 nanoseconds or duration strings (`flytestdlib/config/duration.go:10`); `URL{url.URL}` marshals to string, parses via `url.Parse` (`flytestdlib/config/url.go:10`); `Port{Port int}` accepts `"8080"` or float64 in `[0, 65535]` (`flytestdlib/config/port.go:11`); `Regexp` wraps regex strings; `CloudDeployment` enum (`None`/`AWS`/`GCP`/`Sandbox`/`Local`).
- Helpers: `DeepCopyConfig`/`DeepEqual` via JSON round-trip and `AllConfigsAsMap(root)` for the `/config` dump endpoint; `NewConfigCommand(accessorProvider)` exposes config get/set CLI (`flytestdlib/config/config_cmd.go:33`); file finder resolves grouped YAMLs.

| Section key | Type | Selected fields / defaults | Meaning |
|---|---|---|---|
| `Logger` | `logger.Config` | `show-source=false`, `mute=false`, `level=WarnLevel`, `formatter.type=json` | Global logrus behavior (`flytestdlib/logger/config.go:11`, `flytestdlib/logger/config.go:39`, `flytestdlib/logger/config.go:78`) |
| `Storage` | `storage.Config` | `type=stow` (s3 `us-east-1`), `GetLimitMegabytes=2`, `MaxIdleConns=1024`, `IdleConnTimeout=90s`, `enable-multicontainer=false` | Blob backend selection (`flytestdlib/storage/config.go:18`, `flytestdlib/storage/config.go:57`) |
| `cache` | `cache.Config` | `type=inMemory` (100M, 24h expiry) or `redis` (24h expiry) | gocache backend (`flytestdlib/cache/config.go:21`) |
| `database` | `database.DbConfig` | `maxIdle=10`, `maxOpen=100`, `connMaxLife=1h`, postgres `localhost:30001/postgres` | SQL connection pool (`flytestdlib/database/config.go:35`) |
| `otel` | `otelutils.Config` | `type=noop`; file `/tmp/trace.txt`; jaeger `http://localhost:14268/api/traces`; otlp-grpc `http://localhost:4317`; sampler `always`, ratio `0.01` | Tracing/metrics export (`flytestdlib/otelutils/config.go:17`) |
| `prof` | `profutils.Config` | `DisableConfigEndpoint` | Toggles `/config` dump (`flytestdlib/profutils/config.go:15`) |

## cli/pflags — flag generation from structs
- Tag syntax parsed by `ParseTag` (`flytestdlib/cli/pflags/api/tag.go:12`):
```go
const TagName = "pflag"
const JSONTagName = "json"
// type Foo struct {
//   StringValue string `json:"str" pflag:"\"hello world\",This is a string value"`
// }
```
`Name` comes from the `json` tag, default from the `pflag` tag name (URL-unescaped), usage from joined options.
- `PFlagProviderGenerator` emits `GetPFlagSet` per struct; only viper-parseable kinds are allowed (ints, bool, string, `map[string]string`), slices use `StringSlice`/`IntSlice`-style flags or JSON-unmarshalable element strategy; `PFlagProvider` struct and `//go:generate pflags Config --default-var=defaultConfig` directives wire each config struct to generated bind code.

## storage — DataStore and RawStores
```go
type DataReference string
type DataStore struct {
	ComposedProtobufStore
	ReferenceConstructor
	metrics *dataStoreMetrics
}
```
(`flytestdlib/storage/storage.go:23`, `flytestdlib/storage/storage.go:85`)
- `Config` (`flytestdlib/storage/config.go:57`) with `Type` one of `mem`/`s3`/`local`/`minio`/`stow`/`redis` (`flytestdlib/storage/config.go:21`), `StowConfig{Kind, Config map}`, `RedisConfig`, `InitContainer container`, `MultiContainerEnabled enable-multicontainer`, per-scheme overrides, `Limits`, `DefaultHTTPClient`, `Stow` dims; default is stow/S3 `us-east-1` (`flytestdlib/storage/config.go:18`).
- Backend registry maps each `Type` to a constructor (`flytestdlib/storage/rawstores.go:14`):
```go
var stores = map[string]dataStoreCreateFn{
	TypeMemory: NewInMemoryRawStore,
	TypeLocal:  newStowRawStore,
	TypeMinio:  newStowRawStore,
	TypeS3:     newStowRawStore,
	TypeStow:   newStowRawStore,
	TypeRedis:  NewRedisRawStore,
}
```
plus `createHTTPClient` honoring `MaxIdleConns`/`MaxIdleConnsPerHost`/`MaxConnsPerHost`/`IdleConnTimeout` and header-injecting `proxyTransport`.
- `copyImpl.CopyRaw(ctx, source, destination, opts)` reads fully (buffering non-seekable streams via `ioutils`) then `WriteRaw`, counting unrelated read/write failures (`flytestdlib/storage/copy_impl.go:33`); `routingStore` dispatches per URL scheme with lazy memoized backends and routes cross-scheme copies through itself.
- `InMemoryStore{cache map[DataReference]rawFile, rwMutex}` implements `Head` (md5 etag), prefix `List`, `ReadRaw`, `Delete`, `WriteRaw` (`flytestdlib/storage/mem_store.go:17`); `RedisStore` and `StowStore` (s3/azure/gcs via stow) provide durable backends; `protobuf_store.go` adds `protoMetrics`-instrumented typed protobuf reads/writes; `cached_rawstore.go` layers caching; `url_path.go` normalizes trailing separators.

## cache — gocache factory with namespaces
- `Type` enum (`flytestdlib/cache/config.go:21`): `TypeInMemoryFixedSize = iota` (freecache, 100M, 24h default expiry), `TypeRedis` (go-redis, 24h expiry); registered as `cache` section.
- `NewFactory(ctx, c, secretManager, scope)` builds `Factory{cfg, inMemoryCache, redisCacheStore}`; `NewRedisClient` resolves `RedisOptions.GetOptions` via secret manager, registers a redisprometheus collector under a `redis` subscope, and attaches `NewRedisInstrumentationHook` (`flytestdlib/cache/factory.go:64`).
- `NewNamespacedCache[T](namespace, underlying)` prefixes every key `namespace + ":" + key` for `Get`/`Set`/`Delete` (`flytestdlib/cache/namespaced.go:37`); `Marshaler` serializes with `proto.Marshal` (`NewProtoMarshaler`) or msgpack (`NewMsgPackMarshaler`) (`flytestdlib/cache/marshaler.go:66`); legacy `autorefreshcache`/`utils/auto_refresh_cache.go` provide refresh-on-access wrappers.

## logger + contextutils
- `logger.Config` (`flytestdlib/logger/config.go:39`): `show-source`, `mute`, `level`, `formatter{type: json|text|gcp}`; levels `PanicLevel..DebugLevel` with default `WarnLevel` (`flytestdlib/logger/config.go:78`); `SetConfig`/`GetConfig` go through the `Logger` section with an update handler switching logrus formatter/level (`flytestdlib/logger/config.go:11`).
- `getLogger(ctx)` returns `noopLogger` when muted, else logrus entry enriched with `contextutils.GetLogFields(ctx)` and optional `src` file:line via `runtime.Caller(3)` (`flytestdlib/logger/logger.go:71`); `WithIndent`, `GetLogWriter` (io pipe) helpers.
- `contextutils.Key` string keys (`flytestdlib/contextutils/context.go:15`): `app_name`, `ns`, `tasktype`, `project`, `domain`, `wf`, `node`, `task`, `exec_id` (high-cardinality warning), `job_id`, `phase`, `routine`, `lp`, `res_ver`, `signal`, `x-request-id`, `org`, `service_name`, `cluster_id`; `With*` constructors (`WithNamespace`, `WithJobID` appending `old/new`, `WithAppName`, `WithPhase`, `WithResourceVersion`) plus gRPC metadata propagation and pprof labels.

## promutils + profutils + otelutils + grpcutils
- `promutils.Scope` interface (`flytestdlib/promutils/scope.go:162`) scopes counters/gauges/stopwatches per component; `labeled` subpackage adds label-keyed metrics; `promutils/client.go` registers k8s client-go request/rate-limiter metrics via `init()` (`flytestdlib/promutils/client.go:12`); `workqueue.go` instruments rate-limited queues.
- `profutils` serves `healthcheck = "/healthcheck"`, `metricsPath = "/metrics"`, `versionPath = "/version"`, `configPath = "/config"` (`flytestdlib/profutils/server.go:19`) with `WriteStringResponse`/`WriteJSONResponse` helpers and `BuildVersion{build, version, timestamp}` from `version` vars; `Config.DisableConfigEndpoint` gates `/config` (`flytestdlib/profutils/config.go:15`).
- OTEL: exporter types `noop`/`file`/`jaeger`/`otlpgrpc`/`otlphttp`, samplers `always`/`traceid` (`flytestdlib/otelutils/config.go:17`); `RegisterProvidersWithContext(ctx, serviceName, config)` installs tracer/meter providers (file → stdout exporters, plus jaeger/OTLP variants) (`flytestdlib/otelutils/factory.go:40`); well-known tracers `blobstore-client`, `k8s-client`.
- `grpcutils`: `GrpcClientMetrics`/`GrpcServerMetrics` singletons (`sync.Once`) under `v2` namespace via grpc-ecosystem prometheus middleware (`flytestdlib/grpcutils/factory.go:24`); `metrics` package adds `SuccessAndFailureCounter.Inc(err)` (`flytestdlib/metrics/count.go:14`).

## atomic / sets / bitarray / futures / utils / fastcheck / random / pbhash
- `atomic.Bool{v uint32}` stores bool as uint32 with `NewBool`, `Load`, `CompareAndSwap`, `Store`, `Swap`, `Toggle` (`toBool` checks `n&1==1`) (`flytestdlib/atomic/atomic.go:23`); plus `Uint32`/`Int32` wrappers and a non-blocking lock.
- `sets.Generic map[string]SetObject` keyed by `GetID()` with `Insert`/`Delete`/`Has`/`HasAll`/`HasAny`/`Difference`/`Union`/`Intersection`/`IsSuperset`/`Equal` (`flytestdlib/sets/generic_set.go:11`); `bitarray.BitSet []Block` and `CompactArray` (`Item = uint64`) for dense id sets.
- `futures.Future` (`flytestdlib/futures/future.go:11`):
```go
type Future interface {
	Ready() bool
	Get(ctx context.Context) (interface{}, error)
}
```
with immediate `SyncFuture{val, err}`/`NewSyncFuture` and channel-based `AsyncFuture` (mutex + `doneChannel`, `ErrAsyncFutureCanceled`).
- `utils`: `UnmarshalStructToPb`/`MarshalPbToStruct`/`MarshalPbToString`/`UnmarshalStringToPb`/`MarshalPbToBytes`/`UnmarshalBytesToPb` via jsonpb (`AllowUnknownFields: true`) (`flytestdlib/utils/marshal_utils.go:21`); `RateLimiter` interface (`flytestdlib/utils/rate_limiter.go:12`), `Sequencer` (`flytestdlib/utils/sequencer.go:10`), variable utils, proto asserts.
- `fastcheck.Filter` interface (`flytestdlib/fastcheck/iface.go:17`) with LRU + opposite-bloom (`oppobloom`) implementations; `WeightedRandomList` interface (`flytestdlib/random/weighted_random_list.go:14`); `pbhash.ComputeHash(ctx, pb)` (`flytestdlib/pbhash/pbhash.go:24`).
- `errors`: coded `err{code, message}` (`"[%v] %v"`), `Errorf(code, msgFmt, args)`, `Wrapf(code, cause, msgFmt, args)` with `Cause()`/`Unwrap()`, `GetErrorCode`, `IsCausedBy`/`IsCausedByError`, gRPC code checks (`flytestdlib/errors/error.go:57`, `flytestdlib/errors/error.go:65`).

## database + serviceclient + k8s/misc
- `DbConfig{MaxIdleConnections, MaxOpenConnections, ConnMaxLifeTime, Postgres PostgresConfig}` (`flytestdlib/database/config.go:35`); `PostgresConfig{host, readReplicaHost, port, dbname, username, password/passwordPath, options, debug}`; `GetDB` panics on nil config, creates postgres DB (creating it if missing) and sets pool limits (`flytestdlib/database/db.go:14`); `GetReadOnlyDB` requires `ReadReplicaHost`; `Migrate(ctx, db, prefix, migrations)` applies embedded FS migrations (`flytestdlib/database/migrate.go:34`).
- `ServiceConfig{URL, Auth AuthConfig}` (`flytestdlib/serviceclient/client.go:24`); `AuthType` `""` (none) or `OAuth2ClientCredentials` (`flytestdlib/serviceclient/client.go:35`); `AuthConfig{type, issuerUrl, clientId, clientSecret/clientSecretFile, scopes, audience}`; `NewHTTPClient` rejects settings-without-type and unsupported types, resolving OAuth2 via discovery + client-credentials flow.
- `k8s.EnsureNamespaceExists(ctx, k8sClient, name)` (`flytestdlib/k8s/namespace.go:17`); `namespaceutils.GetNamespaceName(template, org, project, domain)` (`flytestdlib/namespaceutils/namespaceutils.go:12`); `resolver` k8s DNS resolver; `sentryutils.Disabled()` gate (`flytestdlib/sentryutils/sentryutils.go:32`); `ioutils.BytesReadCloser`/`TimedReaders`; `sandboxutils.Processor`; `version` vars `Build`/`Version`/`BuildTime`/`GitBranch` injected via `-X .../version.Build` ldflags (`flytestdlib/version/version.go:17`); `godownloader.sh` + `.goreleaser.yml` ship the `pflags` CLI (`main: ./cli/pflags/main.go`, `CGO_ENABLED=0`).

Truncated in chunk (contents cut, not fully visible — claims above avoid their bodies): `actions/service/mocks/mocks.go`, `autorefreshcache/auto_refresh.go`, `autorefreshcache/mocks/mocks.go`, `cache/in_memory_auto_refresh.go`, `cache/mocks/mocks.go`, `cli/pflags/api/generator.go`, `cli/pflags/api/testdata/testtype_bind_test.go`, `cli/pflags/api/testdata/testtype_test.go`, `config/tests/accessor_test.go`, `config/viper/viper.go`, all `flyteplugins/.../mocks/mocks.go` (catalog, core, io, k8s, secret, webapi, workqueue, internal/webapi), `flytestdlib/autorefreshcache/mocks/mocks.go`, `flytestdlib/cache/mocks/mocks.go`, `flytestdlib/storage/mocks/mocks.go`, `gen/go/flyteidl2/.../mocks/mocks.go` (actions, connector, project), `logger/logger_test.go`, `promutils/labeled/histogram_stopwatch_test.go`, `promutils/scope.go`, `storage/mocks/mocks.go`, `storage/stow_store.go`, `storage/stow_store_test.go`.

**Covers:** `flytestdlib/app/`, `flytestdlib/atomic/`, `flytestdlib/autorefreshcache/`, `flytestdlib/bitarray/`, `flytestdlib/cache/`, `flytestdlib/cli/pflags/`, `flytestdlib/config/`, `flytestdlib/contextutils/`, `flytestdlib/database/`, `flytestdlib/errors/`, `flytestdlib/fastcheck/`, `flytestdlib/futures/`, `flytestdlib/grpcutils/`, `flytestdlib/internal/utils/`, `flytestdlib/ioutils/`, `flytestdlib/k8s/`, `flytestdlib/logger/`, `flytestdlib/metrics/`, `flytestdlib/namespaceutils/`, `flytestdlib/otelutils/`, `flytestdlib/pbhash/`, `flytestdlib/profutils/`, `flytestdlib/promutils/`, `flytestdlib/random/`, `flytestdlib/resolver/`, `flytestdlib/sandboxutils/`, `flytestdlib/sentryutils/`, `flytestdlib/serviceclient/`, `flytestdlib/sets/`, `flytestdlib/storage/`, `flytestdlib/utils/`, `flytestdlib/version/`, plus repo files `README.md`, `Makefile`, `.golangci.yml`, `.goreleaser.yml`
