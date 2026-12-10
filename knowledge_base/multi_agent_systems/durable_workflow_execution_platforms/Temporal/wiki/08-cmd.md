[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# cmd
**In one sentence:** `cmd/` holds the `temporal` server binary entrypoint plus thin `main` shims and build-time code generators that bootstrap, validate, and emit server code.
## Key points
- The server binary in `cmd/server/main.go:36-39` runs `main() { app := buildCLI(); app.Run(os.Args) }`, naming the app `temporal` with `Version = headers.ServerVersion` (`cmd/server/main.go:42-46`).
- `start` in `cmd/server/main.go:133-253` loads config three ways (`--config-file` vs `--config/--env/--zone` vs embedded), builds the Zap logger, resolves authorizer/claim/audience mappers, then calls `temporal.NewServer()` with `ForServices/WithConfig/WithLogger/InterruptOn/WithAuthorizer/WithClaimMapper/WithAudienceGetter` and `s.Start()` (`cmd/server/main.go:162-251`).
- Most `cmd/tools/*/main.go` shims only delegate: `cassandra.RunTool(os.Args)` (`cmd/tools/cassandra/main.go:10-14`), `elasticsearch.RunTool(os.Args)` (`cmd/tools/elasticsearch/main.go:10-14`), `sql.RunTool(os.Args)` (`cmd/tools/sql/main.go:25-29`), `tdbg.NewCliApp().Run(os.Args)` (`cmd/tools/tdbg/main.go:10-15`), `cinotify.NewCliApp().Run(os.Args)` (`cmd/tools/ci-notify/main.go:10-15`).
- `cmd/tools/check-dependencies/main.go:349-395` enforces `go.temporal.io/api` + `go.temporal.io/sdk` version policy by `--mode {check,plan-api-release}` and `--base-branch`, branching on `release/*`, `cloud/*`, `main` in `runCheck()` (`cmd/tools/check-dependencies/main.go:397-409`).
- `cmd/tools/codegen/helpers.go:1697-1739` centralizes generation via `GenerateToFile(generator, generatorArg, outPath, outFileName)`, `GenerateTemplateToWriter(tmpl, data, w)`, `GenerateTemplateToFile(tmpl, data, outPath, outFileName)`, plus `FatalIfErr/Fatalf` and `CamelCaseToSnakeCase/SnakeCaseToPascalCase/IsASCIIUpper` (`cmd/tools/codegen/helpers.go:1746-1776`).
- Generators emit checked-in code from proto/reflection: `gendynamicconfig` writes `setting` from `Types`+`Precedences` (`cmd/tools/gendynamicconfig/main.go:2228-2230`), `genroutingkeyextractor` writes `routing_key_extractor` from `temporal-resource-id` header annotations (`cmd/tools/genroutingkeyextractor/main.go:2276-2282`), `genrpcserverinterceptors` writes per-server `*_server_interceptors` from `workflowTagGetters` (`cmd/tools/genrpcserverinterceptors/main.go:2519-2526`), `gensearchattributehelpers` writes `event` helpers from `HistoryEvent.Get*EventAttributes` (`cmd/tools/gensearchattributehelpers/main.go:3171-3201`).
- `cmd/tools/getproto/main.go:3521-3544` serializes a `FileDescriptorSet` to `--out` using the `importMap` in `files.go`, re-running via `run.sh` until output is not `<rerun>` (`cmd/tools/getproto/run.sh:5-11`); `cmd/tools/protogen/main.go:4077-4118` orchestrates full proto regeneration with required `--proto-out/--proto-root/--root/--api-binpb/--protogen-bin/--goimports-bin/--mockgen-bin/--protoc-gen-go-bin/--protoc-gen-go-grpc-bin/--protoc-gen-go-helpers-bin/--protoc-gen-go-chasm-bin` flags.
- Truncated in this chunk (contents not fully visible, not summarized beyond headers): tail of `cmd/tools/check-dependencies/main.go`, tail of `cmd/tools/check-dependencies/main_test.go`, bulk of `cmd/tools/genrpcwrappers/main.go`, tail of `cmd/tools/protogen/main.go`.
---
## Server entrypoint (`cmd/server/`)
`buildCLI() *cli.App` (`cmd/server/main.go:42-56`) sets:

```go
app.Name = "temporal"
app.Usage = "Temporal server"
app.Version = headers.ServerVersion
```

Global flags (`cmd/server/main.go:48-86`):

| Flag | Aliases | Default | EnvVars | Usage |
|---|---|---|---|---|
| `--root` | `-r` | `.` | `config.EnvKeyRoot` | root directory (deprecated) |
| `--config` | `-c` | `config` | `config.EnvKeyConfigDir` | config dir relative to root (deprecated) |
| `--env` | `-e` | `development` | `config.EnvKeyEnvironment` | runtime environment (deprecated) |
| `--zone` | `--az` | — | `config.EnvKeyAvailabilityZone`, `config.EnvKeyAvailabilityZoneTypo` | availability zone (deprecated) |
| `--config-file` | — | — | `config.EnvKeyConfigFile` | path to config file (absolute or relative to cwd) |
| `--allow-no-auth` | — | — | `config.EnvKeyAllowNoAuth` | allow no authorizer |

Commands (`cmd/server/main.go:88-254`):

- `validate-dynamic-config <file> ...` (`cmd/server/main.go:89-115`): `os.ReadFile(fileName)` then `dynamicconfig.LoadYamlFile(contents)`, prints `error:`/`warning:` lines via template and returns `fmt.Errorf("%d total errors", total)` when `total > 0`.
- `render-config` (`cmd/server/main.go:116-132`): `config.Load(config.WithEnv(...), config.WithConfigDir(...), config.WithZone(...))` then `fmt.Println(cfg.String())`.
- `start` (`cmd/server/main.go:133-253`): flags `--service/--svc` (default `temporal.DefaultServices`, env `TEMPORAL_SERVICES`) plus hidden deprecated `--services`. `Before` rejects positional args and rejects mixing `--config-file` with `--config/--env/--zone/--root` (`cmd/server/main.go:152-161`).

`start` action (`cmd/server/main.go:162-253`):

```go
cfg, err = config.Load(config.WithConfigFile(c.String("config-file")))
// or config.WithEnv/WithConfigDir(path.Join(root, config))/WithZone
// or config.Load(config.WithEmbedded())
logger := log.NewZapLogger(log.BuildZapLogger(cfg.Log))
authorizer, err := authorization.GetAuthorizerFromConfig(&cfg.Global.Authorization)
claimMapper, err := authorization.GetClaimMapperFromConfig(&cfg.Global.Authorization, logger)
audienceMapper, err := authorization.GetAudienceMapperFromConfig(&cfg.Global.Authorization)
s, err := temporal.NewServer(
  temporal.ForServices(services),
  temporal.WithConfig(cfg),
  temporal.WithLogger(logger),
  temporal.InterruptOn(temporal.InterruptCh()),
  temporal.WithAuthorizer(authorizer),
  temporal.WithClaimMapper(...),
  temporal.WithAudienceGetter(...),
)
err = s.Start()
```

It also embeds `time/tzdata` and blank-imports `mysql/postgresql/sqlite` SQL plugins (`cmd/server/main.go:18-31`), and logs `git-time/git-revision/git-modified/go-arch/go-os/go-version/cgo-enabled/server-version/debug-mode` (`cmd/server/main.go:192-203`).

## Thin tool shims (`cmd/tools/*/main.go`)
Each is a 10–17 line `package main` delegating to `tools/` or `cmd/tools/codegen` consumers (`cmd/tools/cassandra/main.go:10-14`, `cmd/tools/elasticsearch/main.go:10-14`, `cmd/tools/sql/main.go:25-29`, `cmd/tools/tdbg/main.go:10-15`, `cmd/tools/ci-notify/main.go:10-15`, `cmd/tools/flakereport/main.go:16-22`, `cmd/tools/test-runner/main.go:10-15`):

```go
func main() {
  if err := cassandra.RunTool(os.Args); err != nil { os.Exit(1) }
}
func main() {
  app := tdbg.NewCliApp()
  if err := app.Run(os.Args); err != nil { os.Exit(1) }
}
func main() { testrunner.Main() }
```

Variants: `fairsim.RunTool(os.Args[1:])` with `Error: %v` to stderr (`cmd/tools/fairsim/main.go:10-16`), `parallelize.Main()` printing `err` to stderr (`cmd/tools/parallelize/main.go:10-16`), `optimizetestsharding.Main()` printing `Error:` to stderr (`cmd/tools/optimize-test-sharding/main.go:10-16`).

## Dependency policy (`cmd/tools/check-dependencies/`)
`main()` (`cmd/tools/check-dependencies/main.go:349-395`) defines:

```go
mode := flag.String("mode", "check", ...)
baseBranch := flag.String("base-branch", "", "Branch the policy applies to ...")
goModPath := flag.String("go-mod", "go.mod", "Path to go.mod")
```

then `modfile.Parse()` and dispatches `runCheck` vs `runPlanAPIRelease`, exiting 1 on `unknown mode` or `runErr`. Constants (`cmd/tools/check-dependencies/main.go:338-347`): `modeCheck="check"`, `modePlanAPIRelease="plan-api-release"`, `releaseBranchPrefix="release/"`, `cloudBranchPrefix="cloud/"`, `mainBranch="main"`. `knownModules` pins `go.temporal.io/api → https://github.com/temporalio/api-go.git (main)` and `go.temporal.io/sdk → https://github.com/temporalio/sdk-go.git (main)` (`cmd/tools/check-dependencies/main.go:325-336`).

Policy (`cmd/tools/check-dependencies/main.go:280-293,397-409`):

| Base branch | Rule |
|---|---|
| `release/*` | both modules must be tagged semver releases (`validateReleaseBranch`, `validateTaggedModule` at `cmd/tools/check-dependencies/main.go:411-443`) |
| `cloud/*` | as release, except `go.temporal.io/api` may be a pseudo-version whose commit carries a release tag (`validateCloudBranch/validateCloudModule` at `cmd/tools/check-dependencies/main.go:449-515`) |
| `main` | tagged releases accepted; pseudo-versions must reference a commit on the default branch (`validateMainBranch/validateMainModule` at `cmd/tools/check-dependencies/main.go:576-633`) |
| other | no policy, prints `No dependency policy ... skipping validation` |

Prereleases never count as releases on `release/*` or `cloud/*` (`cmd/tools/check-dependencies/main.go:291-293`). Git helpers: `remoteTags()` runs `git ls-remote --tags` and prefers `refs/tags/<name>^{}` dereferenced lines (`cmd/tools/check-dependencies/main.go:523-548`); `releaseTagsAt()` filters by `shortHash` prefix plus `semver.IsValid` and empty `Prerelease` (`cmd/tools/check-dependencies/main.go:553-566`); `resolveModuleOriginForSpec()` clones `--bare --filter=blob:none --single-branch --branch <defaultBranch>` then `merge-base --is-ancestor` (doc comment at `cmd/tools/check-dependencies/main.go:644-658`, tail truncated).

`plan.go` (`cmd/tools/check-dependencies/plan.go:1093-1159`): `apiGoRepoSlug="temporalio/api-go"`, actions `noop/release/error`, `releasePlan{action,reason,version,tag,baseTag,apiGoSHA,apiRef}`, `derivePseudoRelease()` reads `rev` via `PseudoVersionRev` and `base` via `PseudoVersionBase`, rejecting empty base and prerelease base. `planAPIRelease()` only allows `cloud/*` (`cmd/tools/check-dependencies/plan.go:1162-1169`), returns `noop` for tagged releases, `noop` when `releaseTagsAt` finds the commit already tagged, errors when `baseTag` is missing or target `tag` already exists, otherwise resolves `apiGoSHA/apiRef` via injectable `resolveCommit` (default `resolveAPIGoCommit`). `resolveAPIGoCommit()` expands the short sha then reads the `proto/api` submodule pointer via `GET repos/.../commits/...` and `GET repos/.../contents/proto/api` (`cmd/tools/check-dependencies/plan.go:1256-1269`); `githubSHA()` sets `Accept: application/vnd.github+json` and optional `Authorization: Bearer $GITHUB_TOKEN` (`cmd/tools/check-dependencies/plan.go:1273-1306`). `runPlanAPIRelease()` prints and appends `action/reason/version/tag/base_tag/api_go_sha/api_ref` to `$GITHUB_OUTPUT` with whitespace collapsed (`cmd/tools/check-dependencies/plan.go:1314-1359`). Tests cover release/cloud/main validation, tag shapes (lightweight/annotated/prerelease/non-semver/untagged), and plan decisions (`cmd/tools/check-dependencies/main_test.go:696-788`, `cmd/tools/check-dependencies/plan_test.go:1380-1615`).

## Shared codegen helpers (`cmd/tools/codegen/`)
`helpers.go` (`cmd/tools/codegen/helpers.go:1697-1776`):

```go
func GenerateToFile[T any](generator func(io.Writer, T) error, generatorArg T, outPath string, outFileName string)
// writes filepath.Join(outPath, outFileName+"_gen.go"), validates with parser.ParseFile
func GenerateTemplateToWriter(tmpl string, data any, w io.Writer) error
func GenerateTemplateToFile(tmpl string, data any, outPath string, outFileName string)
func FatalIfErr(err error)
func Fatalf(format string, v ...any)
func CamelCaseToSnakeCase(s string) string
func SnakeCaseToPascalCase(s string) string
func IsASCIIUpper(c rune) bool
```

`helpers_test.go` pins `SnakeCaseToPascalCase` cases e.g. `hello_world→HelloWorld`, `user_id→UserId`, `http_server_v2→HttpServerV2` (`cmd/tools/codegen/helpers_test.go:1786-1814`).

## Dynamic-config generator (`cmd/tools/gendynamicconfig/`)
`main.go` (`cmd/tools/gendynamicconfig/main.go:2116-2230`) embeds `dynamic_config.tmpl` and calls `codegen.GenerateTemplateToFile(dynamicConfigTemplate, data, "", "setting")`. `data` lists `Types`: `Bool/bool`, `Int/int`, `Float/float64`, `String/string`, `Duration/time.Duration`, `Map/map[string]any`, `Typed/<generic> (IsGeneric)` (`cmd/tools/gendynamicconfig/main.go:2138-2169`), and `Precedences` with exact `GoArgs`/`Expr`:

| Precedence | `GoArgs` | `Expr` |
|---|---|---|
| `Global` | `""` | `[]Constraints{{}}` |
| `Namespace` | `namespace string` | `[]Constraints{{Namespace: namespace}, {}}` |
| `NamespaceID` | `namespaceID namespace.ID` | `[]Constraints{{NamespaceID: namespaceID.String()}, {}}` |
| `TaskQueue` | `namespace string, taskQueue string, taskQueueType enumspb.TaskQueueType` | 5-level chain (namespaced+typed → namespaced → name-only → namespace → global) |
| `ShardID` | `shardID int32` | `[]Constraints{{ShardID: shardID}, {}}` |
| `TaskType` | `taskType enumsspb.TaskType` | `[]Constraints{{TaskType: taskType}, {}}` |
| `Destination` | `namespace string, destination string` | namespaced+destination → destination → namespace → global |
| `ChasmTaskType` | `chasmTaskType string` | `[]Constraints{{ChasmTaskType: chasmTaskType}, {}}` |

The template (`cmd/tools/gendynamicconfig/dynamic_config.tmpl:1878-2102`) emits `Precedence*` consts plus `*TypedSetting[T]`/`*TypedConstrainedDefaultSetting[T]` with `New*TypedSetting`, `New*TypedSettingWithConverter`, `New*TypedSettingWithConstrainedDefault`, `Key/Precedence/Validate/WithDefault/Get/Subscribe/dispatchUpdate`, and per-type aliases like `type NamespaceBoolSetting = NamespaceTypedSetting[bool]` with `NewNamespaceBoolSetting` and `BoolPropertyFn`.

## Routing-key extractor generator (`cmd/tools/genroutingkeyextractor/`)
`main()` takes `--out` (default `.`) and calls `codegen.GenerateTemplateToFile(templateStr, data, *outFlag, "routing_key_extractor")` (`cmd/tools/genroutingkeyextractor/main.go:2276-2282`). `buildTemplateData()` finds `temporal/api/workflowservice/v1/service.proto` in the global registry, iterates `svc.Methods()`, keeps methods with a `temporal-resource-id` (`resourceIDHeader`) `E_RequestHeader` annotation containing exactly one `{field.path}` interpolation, converts it via `fieldPathToAccessor` (e.g. `workflow_execution.workflow_id → r.GetWorkflowExecution().GetWorkflowId()`), wraps bare `resource_id` as `routingIDFromResourceID(...)`, and sets `Strategy = namespace.RoutingStrategyPollerGroup` only when the terminal field is `poller_group_id` (`cmd/tools/genroutingkeyextractor/main.go:2284-2369`). Output template generates `workflowServiceRequestRoutingKey(req any) namespace.RoutingKey` switching on `*workflowservice.<RequestType>` (`cmd/tools/genroutingkeyextractor/template.tmpl:2411-2432`).

## RPC server-interceptor generator (`cmd/tools/genrpcserverinterceptors/`)
`main()` takes `--out` and loops `grpcServers` (WorkflowService, AdminService, HistoryService, MatchingService server interfaces) calling `GenerateTemplateToFile(serverInterceptorsTemplate, getGrpcServerData(t), out, CamelCaseToSnakeCase(t.Name()))` (`cmd/tools/genrpcserverinterceptors/main.go:2519-2526`). `maxMessageDepth=5` (`cmd/tools/genrpcserverinterceptors/main.go:2457`); `fieldNameRegex=^(?:.*Request|Completion|UpdateRef|ParentExecution|WorkflowState|ExecutionInfo|ExecutionState)$` gates recursion (`cmd/tools/genrpcserverinterceptors/main.go:2491`); `excludeTaskTokenTypes` skips `RespondQueryTaskCompleted/RespondNexusTaskCompleted/RespondNexusTaskFailed` (`cmd/tools/genrpcserverinterceptors/main.go:2494-2498`). `workflowTagGetters()` prefers `GetExecution()/GetWorkflowExecution()/GetTaskToken()`, falls back to `GetWorkflowId/GetRunId/GetActivityId/GetOperationId`, recurses into pointer-struct fields first-match-wins, and at depth 0 reclassifies `run_id` as `ChasmRunID` when a business ID (activity/operation) exists without a workflow ID (`cmd/tools/genrpcserverinterceptors/main.go:2555-2632`). Template emits `extractFrom<Server>Message(message any) []tag.Tag` in `package logtags` using `tag.WorkflowID/WorkflowRunID/ActivityID/OperationID/ChasmRunID` or `fromTaskToken` (`cmd/tools/genrpcserverinterceptors/server_interceptors.tmpl:2747-2788`).

## RPC wrapper generator (`cmd/tools/genrpcwrappers/`)
Headers list `services = frontend/admin/operator/history/matching` with `clientType` (`*workflowservice.WorkflowServiceClient`, `*adminservice.AdminServiceClient`, `*operatorservice.OperatorServiceClient`, `*historyservice.HistoryServiceClient`, `*matchingservice.MatchingServiceClient`) and generators `generateFrontendOrAdminClient/generateHistoryClient/generateMatchingClient` (`cmd/tools/genrpcwrappers/main.go:2852-2879`); maps `longPollContext`, `largeTimeoutContext`, `stateSyncTimeoutContext`, `longPollRetryPolicy` (e.g. `retryableClient.matching.PollWorkflowTaskQueue → pollPolicy`), `ignoreMethod` (streaming replication + Nexus metrics exceptions), `loadBalancedMethods` (e.g. `matching.AddActivityTask {ACTIVITY}`, `PollWorkflowTaskQueue {WORKFLOW, read, longPoll}`), and `ignoreField` (e.g. `SignalWorkflowExecutionRequest.ExternalWorkflowExecution`) (`cmd/tools/genrpcwrappers/main.go:2881-2945`). Helpers include `verifyFieldExists`, `findNestedField/findOneNestedField/tryFindOneNestedField`, `historyRoutingOptions` (reads `historyservice.routing` proto extension), `toGetter`, `makeGetHistoryClient` (single-directive check over `AnyHost/ShardId/WorkflowId/TaskToken/TaskInfos/ComponentRef`; `AnyHost → shardID := c.getRandomShard()`) (`cmd/tools/genrpcwrappers/main.go:2964-3089`). Bulk of this 968-line file was truncated in the chunk after `verifyFieldExists(t, n` — remaining routing/client-emission logic not visible.

## Search-attribute helpers generator (`cmd/tools/gensearchattributehelpers/`)
`main()` takes `--out` and emits `event` from `getSearchAttributesHelpersData()` (`cmd/tools/gensearchattributehelpers/main.go:3171-3176`), which reflects over `*historypb.HistoryEvent` methods matching `^Get(.+EventAttributes)$` with one return value exposing `GetSearchAttributes` (`cmd/tools/gensearchattributehelpers/main.go:3178-3201`). Template emits `SetToEvent(event, sas) bool` and `GetFromEvent(event) (*SearchAttributes, bool)` switching on `*historypb.HistoryEvent_<AttributesTypeName>` (`cmd/tools/gensearchattributehelpers/search_attribute_helpers.tmpl:3207-3239`).

## Proto plumbing (`cmd/tools/getproto/`, `cmd/tools/protogen/`, `cmd/tools/protoc-gen-go-chasm/`)
`getproto/files.go` is generated (`DO NOT EDIT — delete to regenerate`) and fills `importMap[path]protoreflect.FileDescriptor` for `google/*`, `nexusannotations/*`, and `temporal/api/*` protos (`cmd/tools/getproto/files.go:3244-3344`). `getproto/main.go` walks `proto/internal` for `import "...proto"` lines starting with `temporal/api/|google/|nexus/` (`cmd/tools/getproto/main.go:3384-3407`), maps them to Go imports (`getImportName/mangle/genFileList`), regenerates `files.go` via `addImports/initSeeds` printing `<rerun>`, checks transitive imports in `checkImports`, then marshals a `FileDescriptorSet` to `--out` (`cmd/tools/getproto/main.go:3409-3544`). `run.sh` loops `go run ./cmd/tools/getproto "$@"` until output differs from `<rerun>` (`cmd/tools/getproto/run.sh:3550-3562`).

`protogen/main.go` (`cmd/tools/protogen/main.go:3950-4308`, tail truncated) provides `generator{rootDir,tempOut,tempProtoRoot,protoOut,protoBackup,apiBinpb,protoRoot,protogenBin,goimportsBin,mockgenBin,protocGenGoBin,protocGenGoGrpcBin,protocGenGoHelpersBin,protocGenGoChasmBin,chasmLibDirs}` with all-flags-required validation, plus steps: clear `chasm/lib/*/gen`, backup `protoOut→protoOut.old`, copy `protoRoot→protoRoot.tmp`, copy `chasm/lib/*/proto` with `import "chasm → import "temporal/server/chasm` rewrite, run `protogen --descriptor_set_in --root --rewrite-enum=BuildId_State:BuildId -p plugin=... -p go-grpc_out/go-helpers_out/go-chasm_out`, run `goimports -w`, generate `servicemock/*.mock.go` via `mockgen` (skipping `api.new/temporal/server/chasm/lib`), and patch `GetWorkflowExecutionHistory/RecordWorkflowTaskStarted/PollWorkflowTaskQueue` signatures to `*...WithRaw/WithRawHistory` variants before moving `temporal/server/api` and chasm outputs into place.

`protoc-gen-go-chasm/main.go` (`cmd/tools/protoc-gen-go-chasm/main.go:3604-3947`) implements `protogen.Options{}.Run(Plugin.Run)` generating `*_client.pb.go` only for files whose `GoImportPath` contains `go.temporal.io/server/chasm/lib` with services (`cmd/tools/protoc-gen-go-chasm/main.go:3672-3683`). `genAssignShard()` requires a `routingspb.RoutingOptions` extension: `Random` yields `shardID := int32(rand.Intn(int(c.numShards)) + 1)` and rejects combined `namespace_id/business_id`; otherwise it resolves `namespace_id` (default `namespace_id`) and `business_id[0..]` getters via `goFieldPath`/`SnakeCaseToPascalCase`, emitting `common.WorkflowIDToHistoryShard(...)` with first-non-empty fallback (`cmd/tools/protoc-gen-go-chasm/main.go:3723-3772`). Each service gets `<Svc>LayeredClient{metricsHandler,numShards,redirector,retryPolicy}`, constructor `New<Svc>LayeredClient(lc, dc, rpcFactory, monitor, config, logger, metricsHandler)` wiring connection pool + caching/basic redirector + `fx.StopHook(client.Stop)`, plus per-method `call<M>NoRetry` (metrics `OperationTag/NamespaceTag/ServiceRoleTag`, `redirector.Execute(ctx, shardID, op)` with `history.DefaultTimeout`) and retrying `<M>` via `backoff.ThrottleRetryContextWithReturn` (`cmd/tools/protoc-gen-go-chasm/main.go:3801-3939`).

## Test-selection helper (`cmd/tools/test/`, `cmd/tools/test-runner/`)
`find_altered_tests.go` (`cmd/tools/test/find_altered_tests.go:4351-4520`) accepts `-c` (repeatable `multiFlag`), `-s` (source ref), `-t` (target ref), requires all three, maps categories via `CategoryDirs = {unit: [./client ./common ./internal ./service ./temporal ./tools ./cmd], integration: [./common/persistence/tests ./tools/tests ./temporaltest], functional: [./tests], functional_ndc: [./tests/ndc], functional_xdc: [./tests/xdc]}` (`cmd/tools/test/find_altered_tests.go:4390-4396`), runs `git diff --name-only <s> <t>` keeping `*_test.go`, extracts `func Test*Suite(` names, and prints `modified_<category>_test_suites=<a|b>` (`cmd/tools/test/find_altered_tests.go:4451-4536`).

**Covers:** `cmd/server/main.go`, `cmd/tools/cassandra/main.go`, `cmd/tools/check-dependencies/main.go`, `cmd/tools/check-dependencies/main_test.go`, `cmd/tools/check-dependencies/plan.go`, `cmd/tools/check-dependencies/plan_test.go`, `cmd/tools/ci-notify/main.go`, `cmd/tools/codegen/helpers.go`, `cmd/tools/codegen/helpers_test.go`, `cmd/tools/elasticsearch/main.go`, `cmd/tools/fairsim/main.go`, `cmd/tools/flakereport/main.go`, `cmd/tools/gendynamicconfig/dynamic_config.tmpl`, `cmd/tools/gendynamicconfig/main.go`, `cmd/tools/genroutingkeyextractor/main.go`, `cmd/tools/genroutingkeyextractor/template.tmpl`, `cmd/tools/genrpcserverinterceptors/main.go`, `cmd/tools/genrpcserverinterceptors/main_test.go`, `cmd/tools/genrpcserverinterceptors/server_interceptors.tmpl`, `cmd/tools/genrpcwrappers/main.go`, `cmd/tools/gensearchattributehelpers/main.go`, `cmd/tools/gensearchattributehelpers/search_attribute_helpers.tmpl`, `cmd/tools/getproto/files.go`, `cmd/tools/getproto/main.go`, `cmd/tools/getproto/run.sh`, `cmd/tools/optimize-test-sharding/main.go`, `cmd/tools/parallelize/main.go`, `cmd/tools/protoc-gen-go-chasm/main.go`, `cmd/tools/protogen/main.go`, `cmd/tools/sql/main.go`, `cmd/tools/tdbg/main.go`, `cmd/tools/test/find_altered_tests.go`, `cmd/tools/test-runner/main.go`
