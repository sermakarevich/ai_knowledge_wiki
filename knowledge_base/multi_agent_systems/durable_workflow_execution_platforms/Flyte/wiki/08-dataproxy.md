[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# dataproxy
**In one sentence:** dataproxy is the Flyte control-plane service that bridges clients to data-plane object storage by issuing signed upload/download URLs, persisting offloaded run inputs, streaming task pod logs, and translating Flyte literals to/from launch-form JSON.

## Key points
- Bridges control plane to data plane: lives in the Flyte control plane and issues URLs for uploading/downloading data to any configured storage backend (`dataproxy/README.md:8-9`).
- Boots as `dataproxy-service` on `0.0.0.0:8088` by default, initializes a `storage.DataStore` and delegates to `dataproxy.Setup` (`dataproxy/cmd/main.go:18-35`, `dataproxy/config/config.go:13-18`).
- `CreateUploadLocation` validates the request, verifies the project via ProjectService, builds a `storage_prefix/project/domain/...` path, guards overwrites via `checkFileExists`, and returns a PUT signed URL with `signedUrl`, `nativeUrl`, `expiresAt`, `headers` (`dataproxy/service/dataproxy_service.go:25-92`).
- Upload validation enforces `filename_root` or `content_md5` presence, `expires_in` <= `upload.maxExpiresIn`, and `content_length` <= `upload.maxSize` (`dataproxy/service/validation.go:13-28`).
- `UploadInputs` resolves org/project/domain from `run_id` or `project_id`, filters `cache_ignore_input_vars`, deterministically hashes inputs, and writes `<base>/org/project/domain/offloaded-inputs/<hash>/inputs.pb` (`dataproxy/service/dataproxy_service.go:225-290`).
- `K8sLogStreamer.TailLogs` streams pod logs with `Follow`, `Timestamps`, `TailLines: 1000` (or `SinceTime` from container start), following only when the pod phase is `Running` over a deadline-free stream context (`dataproxy/logs/k8s_log_streamer.go:41-78`).
- `ClusterService.SelectCluster` returns a scheme-qualified `ClusterEndpoint` from the `Host` header plus `X-Forwarded-Proto` (default `http`) (`dataproxy/service/cluster_service.go:32-62`).
- `TranslatorService`, served from the dataproxy binary, converts between literals and RSJF launch-form JSON and authorizes offloaded reads via `GetActionDataURIs` / `GetTriggerRevisionDetails` (`dataproxy/translator.go:21-50,71-104`).

---
## Entry and setup
`dataproxy/cmd/main.go:17-35` builds the service:

```go
a := &app.App{
    Name:  "dataproxy-service",
    Short: "Data Proxy Service for Flyte",
    Setup: func(ctx context.Context, sc *app.SetupContext) error {
        cfg := dataproxyconfig.GetConfig()
        sc.Host = cfg.Server.Host
        sc.Port = cfg.Server.Port
        // ...
        dataStore, err := storage.NewDataStore(storage.GetConfig(), promutils.NewTestScope())
        // ...
        return dataproxy.Setup(ctx, sc)
    },
}
```

`dataproxy/setup.go:31-63` registers OpenTelemetry, builds task/trigger/run/project clients against `cfg.RunService` (overridden by `sc.BaseURL`), optionally creates a `K8sLogStreamer` when `sc.K8sConfig != nil`, and mounts three handlers:

```go
svc := service.NewService(*cfg, sc.DataStore, taskClient, triggerClient, runClient, projectClient, logStreamer)
path, handler := dataproxyconnect.NewDataProxyServiceHandler(svc, connect.WithInterceptors(otelInterceptor))
sc.Mux.Handle(path, handler)
clusterSvc := service.NewClusterService()
clusterPath, clusterHandler := clusterconnect.NewClusterServiceHandler(clusterSvc, connect.WithInterceptors(otelInterceptor))
sc.Mux.Handle(clusterPath, clusterHandler)
translatorSvc := NewTranslatorService(sc.DataStore, runClient, triggerClient)
translatorPath, translatorHandler := workflowconnect.NewTranslatorServiceHandler(translatorSvc, connect.WithInterceptors(otelInterceptor))
sc.Mux.Handle(translatorPath, translatorHandler)
```

The ready check at `dataproxy/setup.go:85-91` fails with `storage connection error` when `sc.DataStore.GetBaseContainerFQN` is empty (`dataproxy/setup.go:85-91`).

`dataproxy/test/scripts/create_upload_location.sh:2-23` exercises `POST /flyteidl2.dataproxy.DataProxyService/CreateUploadLocation` with `project`, `domain`, `org`, `filename`, `filename_root`, `content_md5`, `expires_in`, `content_length` (`dataproxy/test/scripts/create_upload_location.sh:2-23`).

## Config
`dataproxy/config/config.go:13-28` defines defaults:

```go
var defaultConfig = &DataProxyConfig{
    Server: ServerConfig{Port: 8088, Host: "0.0.0.0"},
    Upload: DataProxyUploadConfig{
        MaxSize:               resource.MustParse("100Mi"),
        MaxExpiresIn:          config.Duration{Duration: 3600000000000}, // 1 hour
        DefaultFileNameLength: 20,
        StoragePrefix:         "uploads",
    },
    Download: DataProxyDownloadConfig{
        MaxExpiresIn: config.Duration{Duration: 3600000000000}, // 1 hour
    },
    RunService: serviceclient.ServiceConfig{URL: "http://localhost:8090"},
}
```

Structs at `dataproxy/config/config.go:32-55`: `DataProxyConfig{Server, Upload, Download, RunService}`, `ServerConfig{Port, Host}`, `DataProxyDownloadConfig{MaxExpiresIn}`, `DataProxyUploadConfig{MaxSize, MaxExpiresIn, DefaultFileNameLength, StoragePrefix}`; the comment on `RunService` notes the Runs component also hosts the Task, Trigger, and Project APIs used by dataproxy (`dataproxy/config/config.go:39-42`).

| Field | Description | Default |
|-------|-------------|---------|
| `dataproxy.server.host` / `server.port` | HTTP listener bind | `0.0.0.0` / `8088` |
| `dataproxy.upload.maxSize` | Maximum allowed upload size | `100Mi` |
| `dataproxy.upload.maxExpiresIn` | Max expiration for signed upload URLs | `1h` |
| `dataproxy.upload.defaultFileNameLength` | Auto-generated filename length | `20` |
| `dataproxy.upload.storagePrefix` | Prefix for all uploaded files | `uploads` |
| `dataproxy.download.maxExpiresIn` | Max expiration for download URLs | `1h` |
| `dataproxy.runService.url` | Runs service base URL | `http://localhost:8090` |
| `dataproxy.runService.auth.*` | Runs service OAuth2 client credentials (`type`, `issuerUrl`, `clientId`, `clientSecret`, `clientSecretFile`, `scopes`, `audience`) | empty |

Sources: `dataproxy/README.md:30-37`, `dataproxy/config/config.example.yaml:1-48`, `dataproxy/config/dataproxyconfig_flags.go:50-66`.

Storage backend settings from `dataproxy/README.md:41-52` and `dataproxy/config/config.example.yaml:23-48`:

| Field | Options |
|-------|---------|
| `storage.type` | `s3`, `stow`, `local`, `mem` (example uses `minio`) |
| `storage.container` | initial bucket, e.g. `flyte-data` |
| `storage.enable-multicontainer` | `true`/`false` |
| `storage.connection.endpoint` / `auth-type` (`iam`, `accesskey`) / `access-key` / `secret-key` / `region` (`us-east-1`) / `disable-ssl` | connection details |
| `storage.stow.kind` + `storage.stow.config.{auth_type, access_key_id, secret_key, endpoint, region, disable_ssl}` | RustFS/S3-compatible example |

Generated pflags (`dataproxy/config/dataproxyconfig_flags.go:50-66`) expose `server.port`, `server.host`, `upload.maxSize`, `upload.maxExpiresIn`, `upload.defaultFileNameLength`, `upload.storagePrefix`, `download.maxExpiresIn`, `runService.url`, `runService.auth.type`, `runService.auth.issuerUrl`, `runService.auth.clientId`, `runService.auth.clientSecret`, `runService.auth.clientSecretFile`, `runService.auth.scopes`, `runService.auth.audience`.

## DataProxy service (uploads, downloads, inputs)
`dataproxy/service/dataproxy_service.go:1-24` defines `Service{cfg config.DataProxyConfig, dataStore *storage.DataStore, taskClient, triggerClient, runClient, projectClient, logStreamer}` with constructor `NewService(cfg, dataStore, taskClient, triggerClient, runClient, projectClient, logStreamer)` (`dataproxy/service/dataproxy_service.go:1-24`).

`CreateUploadLocation` (`dataproxy/service/dataproxy_service.go:25-92`): logs `project/domain/filename`, calls `req.Msg.Validate()` then `validateUploadRequest`, then `validateProjectExists`, then `constructStoragePath`, then `checkFileExists`; defaults `expires_in` to `s.cfg.Upload.MaxExpiresIn.Duration` when nil; builds `storage.SignedURLProperties{Scope: stow.ClientMethodPut, ExpiresIn, ContentMD5: base64(ContentMd5), AddContentMD5Metadata}`; calls `dataStore.CreateSignedURL`; returns `SignedUrl`, `NativeUrl`, `ExpiresAt: now+expiresIn`, `Headers`.

`validateProjectExists` (`dataproxy/service/dataproxy_service.go:94-105`): `projectClient.GetProject(Id)`; maps `CodeNotFound` to `project %q not found`, other errors to `CodeInternal`.

`checkFileExists` (`dataproxy/service/dataproxy_service.go:107-154`): returns nil when `filename` or `filename_root` is empty; `dataStore.Head`; nil when `!metadata.Exists()`; `CodeAlreadyExists` when the file exists without `content_md5` (`content_md5 is required to verify safe overwrite`) or when `base64(content_md5) != metadata.ContentMD5()` (`with different content (hash mismatch)`); allows re-upload on hash match.

`constructStoragePath` (`dataproxy/service/dataproxy_service.go:155-181`): path patterns `storage_prefix/project/domain/filename_root/filename` or `storage_prefix/project/domain/base32_hash/filename` with URL-safe `base32.StdEncoding` of `content_md5`, filtering empty components before `ConstructReference` from `GetBaseContainerFQN`.

`UploadInputs` (`dataproxy/service/dataproxy_service.go:225-290`): validates the request; switches on `UploadInputsRequest_RunId` (`org/project/domain`) vs `UploadInputsRequest_ProjectId` (`organization/name/domain`), else `id is required`; validates the project; `resolveTaskTemplate`; `filterInputs(inputs, cacheIgnoreInputVars)`; `hashInputsProto`; path `<base>/org/project/domain/offloaded-inputs/<hash>/inputs.pb` where `req.base_dir` when set is used verbatim as the base reference, otherwise `Upload.StoragePrefix` under the base container.

## Validation
`dataproxy/service/validation.go:13-28`:

```go
func validateUploadRequest(ctx context.Context, req *dataproxy.CreateUploadLocationRequest, cfg config.DataProxyConfig) error {
    if len(req.FilenameRoot) == 0 && len(req.ContentMd5) == 0 {
        return fmt.Errorf("either filename_root or content_md5 must be provided")
    }
    // expires_in <= cfg.Upload.MaxExpiresIn.Duration; content_length <= cfg.Upload.MaxSize.Value()
}
```

Exact parameters: `FilenameRoot`, `ContentMd5`, `ExpiresIn`, `ContentLength` against `cfg.Upload.MaxExpiresIn.Duration` and `cfg.Upload.MaxSize.Value()` (`dataproxy/service/validation.go:13-28`).

## Logs
`dataproxy/logs/log_streamer.go:10-39` defines `LogStreamer{TailLogs(ctx, logContext, stream)}` and `GetPrimaryPodAndContainer`: errors `primary pod name is empty in log context`, `primary pod %s not found in log context`, `primary container %s not found in pod %s` via `PrimaryPodName` / `PrimaryContainerName` matching (`dataproxy/logs/log_streamer.go:15-39`).

`dataproxy/logs/k8s_log_streamer.go:1-41` defines `K8sLogStreamer{clientset}` and `NewK8sLogStreamer` which copies the REST config, clears `Timeout = 0`, and builds a clientset (`dataproxy/logs/k8s_log_streamer.go:23-33`). `TailLogs` (`dataproxy/logs/k8s_log_streamer.go:35-98`): resolves primary pod/container (`CodeNotFound` on failure); `PodLogOptions{Container, Follow: true, Timestamps: true, TailLines: &1000}`; overrides with `SinceTime` from `container.Process.ContainerStartTime` (clearing `TailLines`); fetches the pod and sets `Follow = (Phase == PodRunning)`; streams via a deadline-free `context.WithCancel(context.Background())` plus `context.AfterFunc(ctx, cancel)`; `GetLogs(...).Stream` then `podlogs.Stream` sending `TailLogsResponse{Logs: [{Lines}]}`.

## Cluster service
`dataproxy/service/cluster_service.go:12-31` defines `ClusterService` embedding `UnimplementedClusterServiceHandler` and `NewClusterService()` (`dataproxy/service/cluster_service.go:12-22`). `SelectCluster` (`dataproxy/service/cluster_service.go:23-62`): reads the `Host` header, defaults scheme to `http`, prefers `X-Forwarded-Proto` (first of a comma-separated chain, lowercased, only `http`/`https` accepted), and returns `ClusterEndpoint: scheme://host` (empty when host is empty).

## Converter (literals <-> JSON)
`dataproxy/converter/literal_json_converter.go:1-40` imports `msgpack`, `durationpb`, `structpb`, `timestamppb`, Flyte `core`/`task` IDL, and targets the RSJF spec; helpers include `variableMapToMap`, `digitsOnlyRegex`, `isMapType`, `collectDefaultsRecursively` (`dataproxy/converter/literal_json_converter.go:1-40`). Observed entry points:

- `TaskSpecToLaunchFormJson(ctx, taskSpec)` builds `{type: object, properties, required, title: "Launch Form"}` as `structpb.Struct` (`dataproxy/converter/literal_json_converter.go:41-78`).
- `JSONValuesToLiterals(ctx, variableMap, values)` treats nil `variableMap` as empty, errors on nil `values`, synthesizes a NONE-union literal for missing optional-union fields, errors `missing value for variable %q`, skips nil literals, and ignores unmapped JSON fields at debug level (`dataproxy/converter/literal_json_converter.go:79-178`).
- `LaunchFormJsonToLiterals(ctx, jsonSchema)` requires `properties`, re-adds `title = fieldName`, and reconstructs blob defaults (`uri`, `format`, `dimensionality` with `SINGLE`/`MULTIPART`) and struct nested defaults (`dataproxy/converter/literal_json_converter.go:234-329`).

## Translator service
`dataproxy/translator.go:20-30` defines `TranslatorService{dataStore, runClient, triggerClient}` served from the dataproxy binary so translation does not transit the control plane, with `NewTranslatorService(dataStore, runClient, triggerClient)` (`dataproxy/translator.go:20-30`).

- `LiteralsToLaunchFormJson` (`dataproxy/translator.go:41-65`): uses inline `literals`, or `readTriggerLiterals(trigger_id)`, or `readOffloadedLiterals(literals_uri)`, then `converter.LiteralsToLaunchFormJson`.
- `readOffloadedLiterals` (`dataproxy/translator.go:71-99`): requires `action_id` when `literals_uri` is set; calls `runClient.GetActionDataURIs`; rejects URIs matching neither `inputs_uri` nor `outputs_uri` (`literals_uri does not match any data URI of action %s`); `dataStore.ReadProtobuf(uri, task.Inputs)`.
- `readTriggerLiterals` (`dataproxy/translator.go:104-137`): `triggerClient.GetTriggerRevisionDetails`; errors when `offloadedInputData.uri` is empty (`has no offloaded input data`); appends `/inputs.pb` (via `ioutils.InputsSuffix`) unless already suffixed; `ReadProtobuf`.
- `LaunchFormJsonToLiterals` / `TaskSpecToLaunchFormJson` / `JsonValuesToLiterals` (`dataproxy/translator.go:139-171`) delegate to `converter.LaunchFormJsonToLiterals(json)`, `converter.TaskSpecToLaunchFormJson(taskSpec)`, `converter.JSONValuesToLiterals(variables, values)`.

## Truncated sources
The chunk embeds full text for README, `cmd/main.go`, `config/*`, `logs/*`, `service/cluster_service*`, `service/validation*`, `setup.go`, `test/scripts/create_upload_location.sh`, and `translator.go`, but truncates four large files: `converter/literal_json_converter.go` (1930 lines, cut after the struct/blob-default handling), `converter/literal_json_converter_test.go` (680 lines), `service/dataproxy_service.go` (584 lines, cut mid-`UploadInputs` path assembly), and `service/dataproxy_service_test.go` (883 lines). Claims above use only the visible portions; download-URL, remaining `UploadInputs`/`TailLogs` passthrough, and unshown converter branches are not described.

**Covers:** `dataproxy/README.md`, `dataproxy/cmd/main.go`, `dataproxy/config/config.example.yaml`, `dataproxy/config/config.go`, `dataproxy/config/dataproxyconfig_flags.go`, `dataproxy/config/dataproxyconfig_flags_test.go`, `dataproxy/config/service_config_test.go`, `dataproxy/converter/literal_json_converter.go` (partial), `dataproxy/converter/literal_json_converter_test.go` (partial), `dataproxy/logs/k8s_log_streamer.go`, `dataproxy/logs/k8s_log_streamer_test.go`, `dataproxy/logs/log_streamer.go`, `dataproxy/service/cluster_service.go`, `dataproxy/service/cluster_service_test.go`, `dataproxy/service/dataproxy_service.go` (partial), `dataproxy/service/dataproxy_service_test.go` (partial), `dataproxy/service/validation.go`, `dataproxy/service/validation_test.go`, `dataproxy/setup.go`, `dataproxy/test/scripts/create_upload_location.sh`, `dataproxy/translator.go`, `dataproxy/translator_test.go`
