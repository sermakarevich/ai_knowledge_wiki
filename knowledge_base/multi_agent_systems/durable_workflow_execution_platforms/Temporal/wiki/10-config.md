[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Config
**In one sentence:** The `config/` component provides static YAML server configs, an env-templated Docker config, file-based dynamic-config overrides, and JWT test helpers that together wire logging, persistence, services, cluster metadata, archival, and auth.
## Key points
- Static `config/development-*.yaml` files declare the full server boot config under top-level keys `log`, `persistence`, `global`, `services`, `clusterMetadata`, `dcRedirectionPolicy`, `archival`, `namespaceDefaults`, `dynamicConfigClient` (`config/development-cass-es.yaml:1`, `config/development-cass-es.yaml:86`, `config/development-cass-es.yaml:109`).
- `persistence` selects `defaultStore`/`visibilityStore` (`+secondaryVisibilityStore`) and `numHistoryShards`, with per-backend `datastores` blocks for `cassandra`, `elasticsearch`, `sql` (`mysql8`/`postgres12`/`sqlite`), `faultInjection`, `customDatastore`, and `s3store` (`config/development-cass-es.yaml:6`, `config/development-cass-es-fi.yaml:8`, `config/development-cass-es-dual.yaml:5`, `config/development-cass-s3.yaml:38`).
- `services` fixes the four roles `frontend`/`matching`/`history`/`worker` (plus `internal-frontend` in JWT config) with `rpc.grpcPort`, `rpc.membershipPort`, `rpc.bindOnLocalHost`, and frontend `httpPort` (`config/development-cass-es.yaml:41`, `config/development-jwt.yaml:71`).
- `clusterMetadata` plus `dcRedirectionPolicy` distinguish single-cluster (`enableGlobalNamespace: false`, `policy: "noop"`) from multi-cluster/XDC (`enableGlobalNamespace: true`, `policy: "all-apis-forwarding"`, `failoverVersionIncrement: 100`) setups (`config/development-cass-es.yaml:66`, `config/development-cluster-a.yaml:63`, `config/development-cluster-a.yaml:87`).
- `config/docker.yaml` is an env-templated (`# enable-template`) config that validates `DB` (`cassandra|mysql8|postgres12|postgres12_pgx`), branches `datastores.default`/`visibility` on `DB`/`ENABLE_ES`, and configures global `tls.internode`/`tls.frontend` from `TEMPORAL_TLS_*` env vars (`config/docker.yaml:1`, `config/docker.yaml:13`, `config/docker.yaml:94`, `config/docker.yaml:159`).
- File-based dynamic config in `config/dynamicconfig/development-*.yaml` (polled via `dynamicConfigClient.filepath` + `pollInterval: "10s"`) enables worker-versioning/deployment keys, Nexus callback template, and cache/replication tuning, with only `namespace`/`taskQueueName`/`taskType` constraints allowed per `README.md` (`config/development-cass-es.yaml:108`, `config/dynamicconfig/development-sql.yaml:41`, `config/dynamicconfig/README.md:5`).
- Local JWT auth is opt-in via `config/development-jwt.yaml` (`global.authorization` with `authorizer: "default"`, `claimMapper: "default"`, `jwtKeyProvider.keySourceURIs: file:///tmp/temporal-jwt-test/.well-known/jwks.json`) plus `config/jwt/setup-keys.sh` (RSA 2048 + JWKS `test-key-1`/`RS256`) and `config/jwt/generate-token.sh` (`sub`/`permissions`/`iat`/`exp+1h`) (`config/development-jwt.yaml:58`, `config/jwt/setup-keys.sh:1`, `config/jwt/generate-token.sh:12`).
---
## Static development configs (`development-*.yaml`)
All single-cluster `development-*` files share this skeleton (excerpt verbatim from `config/development-cass-es.yaml:1`):

```yaml
log:
  stdout: true
  level: info
persistence:
  defaultStore: cass-default
  visibilityStore: es-visibility
  numHistoryShards: 4
  datastores:
    cass-default:
      cassandra:
        hosts: "127.0.0.1"
        keyspace: "temporal"
    es-visibility:
      elasticsearch:
        version: "v7"
        logLevel: "error"
        url:
          scheme: "http"
          host: "127.0.0.1:9200"
        indices:
          visibility: temporal_visibility_v1_dev
        closeIdleConnectionsInterval: 15s
```

Common global/services tail (verbatim from `config/development-cass-es.yaml:27`):

```yaml
global:
  membership:
    maxJoinDuration: 30s
    broadcastAddress: "127.0.0.1"
  pprof:
    port: 7936
  metrics:
    prometheus:
      framework: "tally"
      timerType: "histogram"
      listenAddress: "127.0.0.1:8000"
services:
  frontend:
    rpc:
      grpcPort: 7233
      membershipPort: 6933
      bindOnLocalHost: true
      httpPort: 7243
  matching:
    rpc:
      grpcPort: 7235
      membershipPort: 6935
      bindOnLocalHost: true
  history:
    rpc:
      grpcPort: 7234
      membershipPort: 6934
      bindOnLocalHost: true
  worker:
    rpc:
      grpcPort: 7239
      membershipPort: 6939
      bindOnLocalHost: true
```

| Top-level key | Purpose in chunk | Example value |
|---|---|---|
| `log.stdout` / `log.level` | stdout logging switch + level | `true` / `info` (`config/development-cass-es.yaml:1`) |
| `persistence.numHistoryShards` | history shard count | `4` dev, `1` sqlite, `32` cluster-a/c, `16` cluster-b (`config/development-cass-es.yaml:6`, `config/development-sqlite.yaml:5`, `config/development-cluster-a.yaml:7`, `config/development-cluster-b.yaml:7`) |
| `clusterMetadata` | single vs global namespace, `masterClusterName`, `currentClusterName`, `clusterInformation.<name>.{enabled,initialFailoverVersion,rpcName,rpcAddress}` | `active/localhost:7233` vs `cluster-a/localhost:7233` (`config/development-cass-es.yaml:66`, `config/development-cluster-a.yaml:63`) |
| `dcRedirectionPolicy.policy` | dynamic-config redirection | `"noop"` dev, `"all-apis-forwarding"` XDC (`config/development-cass-es.yaml:78`, `config/development-cluster-a.yaml:87`) |
| `archival.history` / `archival.visibility` | provider-level archival `state: "enabled"`, `enableRead: true`, `provider.{filestore,gstorage,s3store}` | `filestore.fileMode: "0666"`, `dirMode: "0766"`, `gstorage.credentialsPath: "/tmp/gcloud/keyfile.json"` (`config/development-cass-es.yaml:81`) |
| `namespaceDefaults.archival` | per-namespace default `state` + `URI` | `disabled` + `file:///tmp/temporal_archival/development` (dev), `enabled` + `s3://temporal-development` (s3 variant) (`config/development-cass-es.yaml:99`, `config/development-cass-s3.yaml:55`) |
| `dynamicConfigClient` | file poller for dynamic config | `filepath: "config/dynamicconfig/development-cass.yaml"`, `pollInterval: "10s"` (`config/development-cass-es.yaml:108`) |

Persistence variants seen in the chunk:

| File | `defaultStore` / `visibilityStore` | `datastores` detail |
|---|---|---|
| `development-cass-archival.yaml` | `cass-default` / `es-visibility` | cassandra `temporal` + ES `temporal_visibility_v1_dev`; `namespaceDefaults` both `enabled` (`config/development-cass-archival.yaml:5`, `config/development-cass-archival.yaml:32`) |
| `development-cass-es-custom.yaml` | `cass-default` / `es-visibility` + `secondaryVisibilityStore: secondary-es-visibility` | secondary uses `customDatastore.name: "elasticsearch"` with `options.urls[]` and `temporal_visibility_v1_secondary` (`config/development-cass-es-custom.yaml:7`, `config/development-cass-es-custom.yaml:25`) |
| `development-cass-es-dual.yaml` | `es-visibility-1` + `secondary es-visibility-2` | two ES endpoints `:9200` / `:8200`, indices `temporal_visibility_v1_dev` / `temporal_visibility_v1_secondary` (`config/development-cass-es-dual.yaml:5`, `config/development-cass-es-dual.yaml:15`) |
| `development-cass-es-fi.yaml` | `cass-default` / `es-visibility` | `faultInjection.targets.dataStores.ExecutionStore.methods.{CreateWorkflowExecution,UpdateWorkflowExecution,GetWorkflowExecution,GetCurrentExecution,AppendHistoryNodes,ReadHistoryBranch}.errors.{ResourceExhausted,Timeout,ExecuteAndTimeout}` with rates e.g. `ResourceExhausted: 0.05` (`config/development-cass-es-fi.yaml:8`) |
| `development-cass-s3.yaml` | `cass-default` / `es-visibility` | `archival.*.provider.s3store.{region: us-east-1, endpoint: http://127.0.0.1:4566, s3ForcePathStyle: true}` (`config/development-cass-s3.yaml:38`) |
| `development-mysql-es.yaml` | `mysql-default` / `es-visibility` | `sql.pluginName: "mysql8"`, `databaseName: temporal`, `connectAddr: 127.0.0.1:3306`, `user/password: temporal`, `maxConns/maxIdleConns: 20`, `maxConnLifetime: 1h` (`config/development-mysql-es.yaml:9`) |
| `development-mysql8.yaml` | `mysql-default` / `mysql-visibility` | default `temporal` (20/20 conns) + visibility `temporal_visibility` (2/2 conns) (`config/development-mysql8.yaml:5`, `config/development-mysql8.yaml:17`) |
| `development-postgres-es.yaml` | `postgres-default` / `es-visibility` | `sql.pluginName: "postgres12"`, `connectAddr: 127.0.0.1:5432` (`config/development-postgres-es.yaml:7`) |
| `development-postgres12.yaml` | `postgres-default` / `postgres-visibility` | same split as mysql8 with `temporal` / `temporal_visibility` (`config/development-postgres12.yaml:5`) |
| `development-sqlite.yaml` / `-file.yaml` | `sqlite-default` / `sqlite-visibility` | `pluginName: "sqlite"`, `connectAttributes.{mode: memory vs setup:true,journal_mode: wal,synchronous: 2}`, `maxConns/maxIdleConns: 1`, `tls.enabled: false` (`config/development-sqlite.yaml:8`, `config/development-sqlite-file.yaml:8`) |
| `development-cluster-a/b/c.yaml` | `cass-default` / `es-visibility` | per-cluster `keyspace: temporal_cluster_{a,b,c}`, `indices.visibility: temporal_visibility_v1_dev_cluster_{a,b,c}`, staggered `grpcPort 7233/8233/9233`, `metrics.listenAddress 127.0.0.1:8000/8001/8002`, `metrics.framework: "opentelemetry"` (`config/development-cluster-a.yaml:7`, `config/development-cluster-b.yaml:35`, `config/development-cluster-c.yaml:35`) |

XDC/cluster verbatim excerpt (`config/development-cluster-a.yaml:63`):

```yaml
clusterMetadata:
  enableGlobalNamespace: true
  failoverVersionIncrement: 100
  masterClusterName: "cluster-a"
  currentClusterName: "cluster-a"
  clusterInformation:
    cluster-a:
      enabled: true
      initialFailoverVersion: 1
      rpcName: "frontend"
      rpcAddress: "localhost:7233"
dcRedirectionPolicy:
  policy: "all-apis-forwarding"
```

## Docker template (`docker.yaml`)
`config/docker.yaml:1` starts with `# enable-template` and templated log/shard counts (`config/docker.yaml:3`):

```yaml
log:
    stdout: true
    level: {{ default "info" (env "LOG_LEVEL") }}
persistence:
    numHistoryShards: {{ default "4" (env "NUM_HISTORY_SHARDS") }}
    defaultStore: default
    visibilityStore: visibility
```

DB selection guard verbatim (`config/docker.yaml:13`):

```yaml
    {{- $db := env "DB" -}}
    {{- if not (eq $db "cassandra" "mysql8" "postgres12" "postgres12_pgx") -}}
      {{- fail "Invalid DB value. Supported values are cassandra, mysql8, postgres12, postgres12_pgx" -}}
    {{- end }}
```

| Branch condition | Datastore rendered |
|---|---|
| `eq $db "cassandra"` | `cassandra.{hosts: CASSANDRA_SEEDS, keyspace: KEYSPACE, user, password, allowedAuthenticators, port, maxConns, tls.*, addressTranslator}` (`config/docker.yaml:20`) |
| `eq $db "mysql8"` | `sql.{pluginName, databaseName: DBNAME, connectAddr: MYSQL_SEEDS:DB_PORT, user: MYSQL_USER, password: MYSQL_PWD, connectAttributes.tx_isolation, maxConns, tls.*}` (`config/docker.yaml:51`) |
| `eq $db "postgres12" "postgres12_pgx"` | `sql.{pluginName, databaseName: DBNAME, connectAddr: POSTGRES_SEEDS:DB_PORT, user: POSTGRES_USER, ...}` (`config/docker.yaml:73`) |
| `eq (env "ENABLE_ES") "true"` | `elasticsearch.{version: ES_VERSION, url.{scheme: ES_SCHEME, host: ES_SEEDS:ES_PORT}, username: ES_USER, password: ES_PWD, indices.{visibility: ES_VIS_INDEX, secondary_visibility: ES_SEC_VIS_INDEX}}` (`config/docker.yaml:94`) |
| `ENABLE_ES != true` + mysql/postgres | SQL visibility with `coalesce`d `VISIBILITY_*` seeds/port/user/pwd over base `MYSQL_*/POSTGRES_*`, `databaseName: VISIBILITY_DBNAME` default `temporal_visibility` (`config/docker.yaml:107`, `config/docker.yaml:133`) |
| cassandra without ES | `fail "No visibility configured. Cassandra is no longer supported for visibility."` (`config/docker.yaml:155`) |

Global TLS/membership excerpt (`config/docker.yaml:159`):

```yaml
global:
    membership:
        maxJoinDuration: 30s
        broadcastAddress: "{{ env "TEMPORAL_BROADCAST_ADDRESS" }}"
    pprof:
        port: {{ default "0" (env "PPROF_PORT") }}
    tls:
        refreshInterval: {{ default "0s" (env "TEMPORAL_TLS_REFRESH_INTERVAL") }}
        expirationChecks:
            warningWindow: {{ default "0s" (env "TEMPORAL_TLS_EXPIRATION_CHECKS_WARNING_WINDOW") }}
            errorWindow: {{ default "0s" (env "TEMPORAL_TLS_EXPIRATION_CHECKS_ERROR_WINDOW") }}
            checkInterval: {{ default "0s" (env "TEMPORAL_TLS_EXPIRATION_CHECKS_CHECK_INTERVAL") }}
        internode:
            server:
                requireClientAuth: {{ default "false" (env "TEMPORAL_TLS_REQUIRE_CLIENT_AUTH") }}
                certFile: {{ env "TEMPORAL_TLS_SERVER_CERT" }}
                keyFile: {{ env "TEMPORAL_TLS_SERVER_KEY" }}
```

The chunk notes `config/docker.yaml` was truncated after the frontend `clie` line (4732 more characters not included), so remaining frontend-client, services, cluster, archival, and dynamic-config sections of the template were cut instead of guessed (`config/docker.yaml:229` truncation note).

## Dynamic config (`dynamicconfig/`)
Format rules verbatim from `config/dynamicconfig/README.md:1`:

```yaml
testGetBoolPropertyKey:
  - value: false
  - value: true
    constraints:
      namespace: "global-samples-namespace"
```

Only three constraint types exist: `namespace: string`, `taskQueueName: string`, `taskType: int` (`1:Workflow, 2:Activity`), and a value is selected only if all its constraints exactly match the query filters including count (`config/dynamicconfig/README.md:5`).

| Key | Value in chunk | Files |
|---|---|---|
| `frontend.workerVersioningDataAPIs` | `true` | cass + sql + xdc (`config/dynamicconfig/development-cass.yaml:30`, `config/dynamicconfig/development-sql.yaml:41`, `config/dynamicconfig/development-xdc.yaml:29`) |
| `frontend.workerVersioningWorkflowAPIs` | `true` | cass + sql + xdc (`config/dynamicconfig/development-cass.yaml:32`, `config/dynamicconfig/development-sql.yaml:43`) |
| `frontend.workerVersioningRuleAPIs` | `true` | cass + sql (absent xdc) (`config/dynamicconfig/development-cass.yaml:38`, `config/dynamicconfig/development-sql.yaml:45`) |
| `system.enableDeployments` / `system.enableDeploymentVersions` | `true` | cass has both; sql has both; xdc has neither (`config/dynamicconfig/development-cass.yaml:34`, `config/dynamicconfig/development-sql.yaml:47`) |
| `component.nexusoperations.callback.endpoint.template` | `http://localhost:7243/namespaces/{{.NamespaceName}}/nexus/callback` | all three (`config/dynamicconfig/development-cass.yaml:40`, `config/dynamicconfig/development-sql.yaml:51`, `config/dynamicconfig/development-xdc.yaml:33`) |
| `callback.allowedAddresses` | `[{Pattern: "*", AllowInsecure: true}]` | all three (`config/dynamicconfig/development-cass.yaml:42`, `config/dynamicconfig/development-sql.yaml:53`, `config/dynamicconfig/development-xdc.yaml:35`) |
| `matching.queryWorkflowTaskTimeoutLogRate` | `1.0` | all three (`config/dynamicconfig/development-cass.yaml:46`, `config/dynamicconfig/development-sql.yaml:57`) |
| `history.ReplicationEnableUpdateWithNewTaskMerge` | `true` | all three (`config/dynamicconfig/development-cass.yaml:48`, `config/dynamicconfig/development-xdc.yaml:41`) |
| `history.hostLevelCacheMaxSize` | `8192` | cass + sql only (`config/dynamicconfig/development-cass.yaml:50`, `config/dynamicconfig/development-sql.yaml:61`) |
| `history.EnableReplicationTaskTieredProcessing` | `true` | xdc only (`config/dynamicconfig/development-xdc.yaml:43`) |
| `limit.maxIDLength` | `255` with `constraints: {}` | sql only (`config/dynamicconfig/development-sql.yaml:38`) |

`development-sql.yaml` additionally documents commented replay-test knobs (`matching.deploymentWorkflowVersion`, `matching.PollerHistoryTTL`, `matching.wv.VersionDrainageStatus*`, `workercontroller.enabled/compute_providers/periodic_validation_interval_s`) that stay commented out (`config/dynamicconfig/development-sql.yaml:13`).

## JWT local-auth helpers (`development-jwt.yaml` + `jwt/`)
Auth block verbatim (`config/development-jwt.yaml:58`):

```yaml
global:
  authorization:
    authorizer: "default"
    claimMapper: "default"
    jwtKeyProvider:
      keySourceURIs:
        - "file:///tmp/temporal-jwt-test/.well-known/jwks.json"
```

`development-jwt.yaml` is sqlite in-memory (`defaultStore: sqlite-default`, `numHistoryShards: 1`, `connectAttributes.{mode: memory, cache: private}`) and adds `services.internal-frontend.{grpcPort: 7236, membershipPort: 6936}` plus `httpAddress: "localhost:7243"` on `clusterInformation.active` (`config/development-jwt.yaml:5`, `config/development-jwt.yaml:71`, `config/development-jwt.yaml:100`).

`config/jwt/README.md:1` states the setup uses an RSA keypair, a JWKS file loaded via `file://` URI, and `development-jwt.yaml`, started with `make start-jwt` without `--allow-no-auth` (`config/jwt/README.md:5`, `config/jwt/README.md:21`).

| Helper | Exact behavior in chunk |
|---|---|
| `config/jwt/setup-keys.sh` | Idempotent; `mkdir -p /tmp/temporal-jwt-test/.well-known`; `openssl genrsa -out private-key.pem 2048`; derives `n` via `openssl rsa -modulus \| xxd -r -p \| base64→base64url`, fixed `e: AQAB`, writes `{"keys":[{"kty":"RSA","kid":"test-key-1","use":"sig","alg":"RS256","n":"$N","e":"$E"}]}` (`config/jwt/setup-keys.sh:8`, `config/jwt/setup-keys.sh:24`) |
| `config/jwt/generate-token.sh` | `Header: {"alg":"RS256","typ":"JWT","kid":"test-key-1"}`, `Payload: {sub, permissions[], iat: now, exp: now+1h}` via `jq`, `base64url`, `openssl dgst -sha256 -sign`; defaults `SUBJECT=test-user@example.com`, `PERMISSIONS=["system:admin"]`; usage `temporal --tls=false --api-key "$TOKEN" workflow list` (`config/jwt/generate-token.sh:12`, `config/jwt/generate-token.sh:33`, `config/jwt/README.md:52`) |

**Covers:** `config/development-cass-archival.yaml`, `config/development-cass-es-custom.yaml`, `config/development-cass-es-dual.yaml`, `config/development-cass-es-fi.yaml`, `config/development-cass-es.yaml`, `config/development-cass-s3.yaml`, `config/development-cluster-a.yaml`, `config/development-cluster-b.yaml`, `config/development-cluster-c.yaml`, `config/development-jwt.yaml`, `config/development-mysql-es.yaml`, `config/development-mysql8.yaml`, `config/development-postgres-es.yaml`, `config/development-postgres12.yaml`, `config/development-sqlite-file.yaml`, `config/development-sqlite.yaml`, `config/docker.yaml` (truncated in source chunk), `config/dynamicconfig/README.md`, `config/dynamicconfig/development-cass.yaml`, `config/dynamicconfig/development-sql.yaml`, `config/dynamicconfig/development-xdc.yaml`, `config/jwt/README.md`, `config/jwt/generate-token.sh`, `config/jwt/setup-keys.sh`
