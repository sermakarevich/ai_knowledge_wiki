> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Cache Service
**In one sentence:** Standalone `cache-service` binary that stores cache-key → output-URI lookup records plus metadata in Postgres and coordinates serialized cache population with heartbeat-based reservations.
## Key points
- Standalone binary `cache-service` wires DB, object storage, and handler via `cache_service.Setup` with host/port from `cache_service` config section (`cache_service/cmd/main.go:20`, `cache_service/cmd/main.go:24`, `cache_service/setup.go:23`).
- `Manager` owns core policy — read/write cached outputs, maintain metadata timestamps, and coordinate serialized population — while the service layer only translates V2 transport requests and repositories only persist rows (`cache_service/manager/manager.go:22`).
- `Put` persists only output URIs (payload stays in object storage) and rejects existing keys with `AlreadyExists` unless `overwrite.overwrite` is set or `overwrite.max_age` has expired (`cache_service/manager/manager.go:90`, `cache_service/manager/manager.go:106`).
- `Delete` removes only the metadata row, explicitly not the referenced object-storage blob (`cache_service/manager/manager.go:137`).
- `GetOrExtendReservation` prefixes keys as `reservation:<key>`, sets `ExpiresAt = now + heartbeat × heartbeatGracePeriodMultiplier`, and lets the same owner or an expired reservation refresh while a different active owner keeps ownership (`cache_service/manager/manager.go:157`, `cache_service/manager/manager.go:165`).
- `ReleaseReservation` deletes by key-and-owner and treats missing reservations as already-released for idempotent cleanup (`cache_service/manager/manager.go:217`).
- Transport layer scopes every key as `<project>-<domain>-<key>` from `Identifier` and validates `base_request`, `base_request.key`, and `base_request.owner_id` before delegating to `Manager` (`cache_service/service/service.go:173`, `cache_service/service/service.go:31`).
---
## Entrypoint (`cmd`) and setup
Binary constructs `app.App{Name: "cache-service", Short: "Cache Service for Flyte"}` (`cache_service/cmd/main.go:1`, `cache_service/cmd/main.go:20`).

`Setup` closure in `cache_service/cmd/main.go:22` (`cache_service/cmd/main.go:22`):

```go
cfg := cacheserviceconfig.GetConfig()
sc.Host = cfg.Server.Host
sc.Port = cfg.Server.Port
db, err := database.GetDB(ctx, database.GetConfig())
sc.DB = db
labeled.SetMetricKeys(contextutils.ProjectKey, contextutils.DomainKey, contextutils.WorkflowIDKey, contextutils.TaskIDKey)
dataStore, err := storage.NewDataStore(storage.GetConfig(), promutils.NewScope("cache-service"))
sc.DataStore = dataStore
return cache_service.Setup(ctx, sc)
```

`cache_service.Setup` (`cache_service/setup.go:23`) runs migrations via `migrations.RunMigrations(ctx, sc.DB)` (`cache_service/setup.go:25`), registers OpenTelemetry providers under `otelServiceName = "cache-service"` (`cache_service/setup.go:19`), mounts the Connect handler with an OTel interceptor (`cache_service/setup.go:43`):

```go
path, handler := v2connect.NewCacheServiceHandler(service.NewCacheService(cfg, sc.DB), connect.WithInterceptors(otelInterceptor))
sc.Mux.Handle(path, handler)
```

Readiness check pings the DB and requires a non-empty `sc.DataStore.GetBaseContainerFQN` (`cache_service/setup.go:47`).

## Config
Defined in `cache_service/config/config.go:24` (`cache_service/config/config.go:24`):

```go
type Config struct {
    Server ServerConfig `json:"server"`
    HeartbeatGracePeriodMultiplier int                `json:"heartbeatGracePeriodMultiplier" pflag:",Number of heartbeats before a reservation expires without an extension."`
    MaxReservationHeartbeat        stdconfig.Duration `json:"maxReservationHeartbeat" pflag:",Maximum reservation heartbeat interval."`
}
```

Defaults in `cache_service/config/config.go:13` (`cache_service/config/config.go:13`):

| Field | Default | Flag description |
|---|---|---|
| `server.port` | `8094` | Port to bind the HTTP server |
| `server.host` | `"0.0.0.0"` | Host to bind the HTTP server |
| `heartbeatGracePeriodMultiplier` | `3` | Number of heartbeats before a reservation expires without an extension. |
| `maxReservationHeartbeat` | `10 * time.Second` | Maximum reservation heartbeat interval. |

Section key is `cache_service` (`cache_service/config/config.go:9`); generated pflags expose `server.port`, `server.host`, `heartbeatGracePeriodMultiplier`, `maxReservationHeartbeat` (`cache_service/config/config_flags.go:47`).

`Manager.New` clamps non-positive inputs back to `10 * time.Second` and `3` (`cache_service/manager/manager.go:42`).

## Manager — cache entries
`Manager` struct (`cache_service/manager/manager.go:30`):

```go
type Manager struct {
    outputs                         interfaces.CachedOutputRepo
    reservations                    interfaces.ReservationRepo
    heartbeatGracePeriodMultiplier  int
    maxReservationHeartbeatInterval time.Duration
}
```

- `Get(ctx, *GetCacheRequest) (*CacheEntry, error)` requires non-empty `key`, maps repository `sql.ErrNoRows` to `connect.CodeNotFound`, unmarshals stored `metadata` bytes, and returns `{OutputURI, Metadata}` (`cache_service/manager/manager.go:62`).
- `Put(ctx, *PutCacheRequest)` requires non-empty `key` and non-nil `output.output_uri`; on existing rows it computes `expired = time.Since(existing.LastUpdated) > maxAge.AsDuration()` when `overwrite.max_age` is set and returns `CodeAlreadyExists` when neither `overwrite.overwrite` nor `expired` is true (`cache_service/manager/manager.go:90`).
- Metadata merge in `mergeMetadata` preserves existing `CreatedAt` when the request omits it, always sets `CreatedAt = now` when absent and `LastUpdatedAt = now` (`cache_service/manager/manager.go:243`); the row stores `LastUpdated = metadata.GetLastUpdatedAt().AsTime()` (`cache_service/manager/manager.go:120`).
- `Delete` requires `key`, maps `IsNotFound` to `CodeNotFound`, and does not delete the object-storage blob (`cache_service/manager/manager.go:137`).

## Manager — reservations
Reservation keys are namespaced with `const reservationPrefix = "reservation"` (`cache_service/manager/manager.go:20`) as `reservation:<key>` (`cache_service/manager/manager.go:165`).

`resolvedHeartbeat` caps the caller-requested `heartbeat_interval` at `maxReservationHeartbeatInterval` and falls back to the max when the request is nil/non-positive (`cache_service/manager/manager.go:235`):

```go
heartbeat := m.maxReservationHeartbeatInterval
if requested != nil && requested.AsDuration() > 0 && requested.AsDuration() < heartbeat {
    heartbeat = requested.AsDuration()
}
```

`GetOrExtendReservation(ctx, req, now)` requires `key` and `owner_id`, builds `models.Reservation{Key, OwnerID, HeartbeatSeconds, ExpiresAt: now.Add(heartbeat * multiplier)}`, then on an existing row calls `UpdateIfExpiredOrOwned` (same-owner-or-expired wins) and on a missing row calls `Create`, re-reading and returning the current holder on `IsReservationNotClaimable` or `IsAlreadyExists` races (`cache_service/manager/manager.go:157`).

`ReleaseReservation` requires `key` and `owner_id`, calls `DeleteByKeyAndOwner`, and swallows `IsNotFound` as success (`cache_service/manager/manager.go:217`).

`reservationFromModel` maps `HeartbeatSeconds` to `durationpb.New(... * time.Second)` and `ExpiresAt` to `timestamppb.New` (`cache_service/manager/manager.go:276`).

## Service transport (`service`)
Constructor `NewCacheService(cfg, db)` builds repositories and a `Manager` (`cache_service/service/service.go:20`). All five handlers (`Get`, `Put`, `Delete`, `GetOrExtendReservation`, `ReleaseReservation`) first call `msg.Validate()`, require non-nil `base_request`, and validate `base_request.key` (plus `owner_id` for reservation paths) before scoping the key and delegating to `Manager` (`cache_service/service/service.go:31`, `cache_service/service/service.go:54`, `cache_service/service/service.go:79`, `cache_service/service/service.go:96`, `cache_service/service/service.go:124`).

Key scoping (`cache_service/service/service.go:173`):

```go
func scopedKey(key string, id *cacheservicev2.Identifier) string {
    return fmt.Sprintf("%s-%s-%s", id.GetProject(), id.GetDomain(), key)
}
```

`Put` additionally requires `base.GetOutput() != nil` (`cache_service/service/service.go:65`); request/response types bridge `cacheservicev2` (transport with `base_request` + `identifier`) to `cacheservicepb` manager calls (`cache_service/service/service.go:42`, `cache_service/service/service.go:68`).

## Repository and models
Interfaces in `cache_service/repository/interfaces/cached_output.go:8` (`cache_service/repository/interfaces/cached_output.go:8`) expose `Get/Put/Delete`; in `cache_service/repository/interfaces/reservation.go:10` (`cache_service/repository/interfaces/reservation.go:10`) expose `Get/Create/UpdateIfExpiredOrOwned/DeleteByKeyAndOwner`; aggregated by `Repository{CachedOutputRepo(), ReservationRepo()}` (`cache_service/repository/interfaces/repository.go:3`); constructed by `repository.NewRepository(db)` wiring `impl.NewCachedOutputRepo` and `impl.NewReservationRepo` (`cache_service/repository/repository.go:15`).

Models (`cache_service/repository/models/cached_output.go:5`, `cache_service/repository/models/reservation.go:5`):

```go
type CachedOutput struct {
    Key         string    `db:"key"`
    OutputURI   string    `db:"output_uri"`
    Metadata    []byte    `db:"metadata"`
    LastUpdated time.Time `db:"last_updated"`
}
type Reservation struct {
    Key              string    `db:"key"`
    OwnerID          string    `db:"owner_id"`
    HeartbeatSeconds int64     `db:"heartbeat_seconds"`
    ExpiresAt        time.Time `db:"expires_at"`
}
```

SQL in `cache_service/repository/impl/cached_output.go:23` (`cache_service/repository/impl/cached_output.go:23`): `SELECT * FROM cache_service_outputs WHERE key = $1`; upsert with `ON CONFLICT (key) DO UPDATE SET output_uri, metadata, last_updated`; delete returns `sql.ErrNoRows` when `RowsAffected() == 0`.

SQL in `cache_service/repository/impl/reservation.go:25` (`cache_service/repository/impl/reservation.go:25`): `Create` uses `ON CONFLICT (key) DO NOTHING` returning `ErrAlreadyExists` on zero rows; `UpdateIfExpiredOrOwned` uses `WHERE key = $5 AND (expires_at <= $6 OR owner_id = $7)` returning `ErrReservationNotClaimable` on zero rows; `DeleteByKeyAndOwner` uses `WHERE key = $1 AND owner_id = $2` returning `sql.ErrNoRows` on zero rows.

Sentinels in `cache_service/repository/errors/errors.go:8` (`cache_service/repository/errors/errors.go:8`): `ErrReservationNotClaimable`, `ErrAlreadyExists`, with `IsNotFound` (`sql.ErrNoRows`), `IsAlreadyExists`, `IsReservationNotClaimable` helpers.

## Migrations and tests
`migrations.RunMigrations` embeds `sql/*.sql` and calls `database.Migrate(ctx, db, "cache_service", migrationFS)` (`cache_service/migrations/migrations.go:14`). Initial schema `20260408110000_init_schema.sql` creates `cache_service_outputs(key VARCHAR(512) PRIMARY KEY, output_uri TEXT, metadata BYTEA, last_updated TIMESTAMPTZ)` with index on `last_updated`, and `cache_service_reservations(key VARCHAR(512) PRIMARY KEY, owner_id TEXT, heartbeat_seconds INTEGER, expires_at TIMESTAMPTZ)` with indexes on `owner_id` and `expires_at` (`cache_service/migrations/sql/20260408110000_init_schema.sql:3`).

Tests: `manager/main_test.go` runs `database.RunTestMain(m, 15434, "flyte_cache_test", ...)` with `migrations.RunMigrations` (`cache_service/manager/main_test.go:12`); `manager_test.go` verifies `Put`+`Get` round-trips `s3://bucket/path` and that a second owner observing an active reservation gets back `owner-a` (`cache_service/manager/manager_test.go:16`, `cache_service/manager/manager_test.go:33`).

**Covers:** `cache_service/cmd/main.go`, `cache_service/config/config.go`, `cache_service/config/config_flags.go`, `cache_service/manager/manager.go`, `cache_service/migrations/migrations.go`, `cache_service/migrations/sql/20260408110000_init_schema.sql`, `cache_service/repository/errors/errors.go`, `cache_service/repository/impl/cached_output.go`, `cache_service/repository/impl/reservation.go`, `cache_service/repository/interfaces/`, `cache_service/repository/models/`, `cache_service/repository/repository.go`, `cache_service/service/service.go`, `cache_service/setup.go`
