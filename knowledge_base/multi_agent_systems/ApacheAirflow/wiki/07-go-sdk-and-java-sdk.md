[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Go SDK and Java SDK
**In one sentence:** The Go SDK and Java (JVM/Kotlin) SDK are non-Python Airflow Task SDK runtimes that run task bodies in compiled/JVM bundles driven by the Python supervisor over the coordinator protocol (`--comm`/`--logs`).
## Key points
- The Go SDK lets authors write task functions in Go with native access to the Airflow "model" (Variables, Connections, XCom) instead of Python (`go-sdk/README.md:3`).
- Both SDKs are built on the Task Execution Interface (TEI / Task API) from AIP-72 in Airflow 3.0.0, which decoupled task language from Airflow core over an HTTP Execution API (`go-sdk/README.md:7`).
- The Go SDK is explicitly experimental and its APIs, wire protocols, and tooling may change without notice (`go-sdk/README.md:13`).
- A Go bundle is a single self-contained executable produced by `airflow-go-pack`, which appends a metadata footer (manifest of `dag_id`s/`task_id`s plus source files) to the compiled binary (`go-sdk/README.md:20`, `go-sdk/adr/0004-self-contained-executable-bundle.md:1`).
- Non-Python DAG shape still requires a small Python stub file using `@task.stub(queue="golang")`; the `queue=` value routes the task to the Go runtime (`go-sdk/README.md:28`).
- The retired Go Edge Worker / go-plugin gRPC path is gone; the sole execution architecture is `ExecutableCoordinator`, which forks `<binary> --comm=<addr> --logs=<addr>` per task (`go-sdk/adr/0005-retire-go-edge-worker.md:1`, `go-sdk/adr/0003-coordinator-protocol-msgpack-ipc.md:1`).
- The Java SDK is Kotlin-implemented, requires Java 11+ at runtime, serves via `Server.create(args).serve(bundle)` over `--comm`/`--logs`, and ships bundles as JARs carrying Dag sources under `META-INF/airflow/` (`java-sdk/README.md:1`, `java-sdk/sdk/src/main/kotlin/org/apache/airflow/sdk/Server.kt:60`).
---
## Go task authoring (mixed-language handlers)
Author a bundle with `airflow.Bundle()`, one `airflow.TaskHandler(dag_id, task_id, fn)` per task, and `Serve` last (`go-sdk/README.md:60`, `go-sdk/airflow/bundle.go:42`):

```go
func main() {
    bundle := airflow.Bundle()
    bundle.Register(
        airflow.TaskHandler("simple_dag", "extract", extract),
        airflow.TaskHandler("simple_dag", "transform", transform),
    )
    if err := bundle.Serve(); err != nil {
        log.Fatal(err)
    }
}
```

- `TaskHandler` names `dag_id` and `task_id` explicitly; neither is derived from the Go function name (`go-sdk/README.md:63`, `go-sdk/adr/0007-mixed-lang-task-handler-interface.md:7`).
- Signature checking happens at registration and panics on failure (e.g. a variadic `...` parameter no stub argument can fill); `Register` after `Serve` panics instead of changing the running bundle (`go-sdk/README.md:64`, `go-sdk/airflow/bundle.go:95`).
- A task is an ordinary Go function whose first parameter is `airflow.Context`; an optional `(any, error)` return becomes the task's XCom and an `error` return marks failure (`go-sdk/README.md:68`).
- Parameters after the Context are data parameters filled in declaration order from the Python stub TaskFlow call: literals decode directly, upstream outputs are pulled from XCom; arity/type mismatch fails the task before its body runs (`go-sdk/README.md:70`, `go-sdk/adr/0006-cross-language-argument-binding.md:20`).
- Stub parameters left at Python defaults need no Go parameter and do not break already-bound handlers (`go-sdk/README.md:73`).
- A package can export handlers as `[]airflow.Registerable` for `main` to splat: `bundle.Register(reports.Handlers()...)` (`go-sdk/README.md:66`, `go-sdk/airflow/bundle.go:70`).

Example handler pair (`go-sdk/README.md:78`):

```go
func extract(actx airflow.Context) (any, error) {
    conn, err := actx.Client().GetConnection(actx, "test_http")
    return map[string]any{"go_version": runtime.Version()}, nil
}
func transform(actx airflow.Context, country string, extracted map[string]any) error {
    val, err := actx.Client().GetVariable(actx, "my_variable")
    if err != nil {
        return err
    }
    actx.Logger().InfoContext(actx, "Obtained variable", "my_variable", val, "country", country)
    return nil
}
```

### Name-based struct binding
When a task's sole data parameter is a struct, fields bind by name (keyword-style) with no opt-in marker (`go-sdk/README.md:90`):

```go
type CombineInput struct {
    Region    string `arg:"region_code"` // renamed
    Threshold float64
}
// Python stub calls combine(region_code="uk", threshold=0.5).
func Combine(actx airflow.Context, input CombineInput) (any, error) {
    return nil, nil
}
```

- An exported field binds the argument matching its Go name with case/underscore folding (`Threshold` takes `threshold`); use an `arg:"<name>"` tag when names genuinely differ (`go-sdk/README.md:94`).
- Taking more/fewer arguments than Python passes only warns (`Dag's call passed argument(s) the task handler does not declare` / `Task handler declares argument(s) the Dag's call did not pass`) and a field with no match keeps its Go zero value (`go-sdk/README.md:97`, `go-sdk/adr/0006-cross-language-argument-binding.md:45`).
- A non-sole struct parameter decodes whole from its one positional argument; `arg:` tags apply only to the sole-parameter form (`go-sdk/README.md:101`).

### The task context
`airflow.Context` is the first parameter of every handler and is itself a `context.Context` (`go-sdk/airflow/context.go:20`):

| Method | What it returns |
| --- | --- |
| `actx.Logger()` | the `*slog.Logger` writing to the task's Airflow log |
| `actx.Client()` | the `sdk.Client` for Variables, Connections and XCom |
| `actx.TaskInstance()` | `DagID`, `RunID`, `TaskID`, `MapIndex` (nil unmapped), `TryNumber` |
| `actx.DagRun()` | `DagID`, `RunID`, `LogicalDate`, `DataIntervalStart`, `DataIntervalEnd` (`*time.Time`, nil when absent) |

- Pass it straight to client calls or `http.NewRequestWithContext`; select on `actx.Done()` for supervisor-requested stop; cleanup that must outlive cancellation runs under `context.WithoutCancel(actx)` (`go-sdk/README.md:105`).
- A helper typed as plain `context.Context` recovers the surface with `airflow.FromContext` (`go-sdk/airflow/context.go:75`).
- `airflow.NewContext(ctx, logger, client, ti, dagRun)` builds one (panics on nil `ctx`/`logger`/`client`), so a handler is an ordinary call in a unit test (`go-sdk/airflow/context.go:51`, `go-sdk/example/bundle/main_test.go:45`):

```go
actx := airflow.NewContext(
    context.Background(), slog.Default(), &mockVars{},
    airflow.TaskInstance{}, airflow.DagRun{},
)
err := transform(actx, "uk", map[string]any{"go_version": "go1.24"})
```

- In coordinator mode `actx.Logger()` filters on Airflow `[logging] logging_level` and honours `[logging] namespace_levels` via `WithGroup` (e.g. `actx.Logger().WithGroup("example.database")`) with longest dotted-prefix matching (`go-sdk/README.md:112`).

## Go bundle registration and native DAGs
`airflow.Bundle()` returns an empty `*BundleRef`; `Register(items ...Registerable)` takes `TaskHandler` values and/or `*DagRef` from `airflow.Dag`, and `Serve()` ends registration (`go-sdk/airflow/bundle.go:42`, `go-sdk/adr/0007-mixed-lang-task-handler-interface.md:1`):

```go
func Bundle() *BundleRef
func (b *BundleRef) Register(items ...Registerable)
func (b *BundleRef) Serve() error
func TaskHandler(dagID, taskID string, fn any) Registerable
type Registerable interface{ registerable() }
```

- A `dag_id` belongs to exactly one kind: a duplicate task, duplicate Dag, handler+Dag sharing a `dag_id`, nil `*DagRef`, embedded-foreign `Registerable`, or `Register`-after-`Serve` all panic (`go-sdk/airflow/bundle.go:95`).
- A Dag's cycle check runs at `Register` over the whole graph at once, including `Inputs` edges and task-group expansions (`go-sdk/airflow/bundle.go:80`, `go-sdk/adr/0008-native-dag-interface.md:40`).
- `taskHandlerMap` keeps registration order and `ListTaskHandlers` returns a clone; `--airflow-metadata` lists tasks in that order (`go-sdk/airflow/bundle.go:130`).
- `LookupTask` checks Go-authored Dags first, then task handlers, since `Register` guarantees a `dag_id` is in only one side (`go-sdk/airflow/bundle.go:200`).

Native-Dag interface (proposed, `go-sdk/adr/0008-native-dag-interface.md:1`):

```go
func Dag(dagID string, spec ...DagSpec) *DagRef
func (d *DagRef) Task(fn any, opts ...TaskOption) *TaskRef
func Inputs(in ...Input) TaskOption
func Literal(value any) Input
func Label(node Node, text string) Node
```

- `airflow.Dag(dagID, spec)` constructs then `bundle.Register(dag)` takes it; tasks register via `dag.Task(fn, opts...)`; at most one `TaskSpec` per task (`go-sdk/adr/0008-native-dag-interface.md:5`).
- `task_id` defaults to the Go function name spelled exactly; `TaskSpec{TaskID:...}` overrides it (`go-sdk/adr/0008-native-dag-interface.md:8`).
- `airflow.Inputs(refs...)` declares data+edge in one call; `airflow.Literal(v)` passes a value without an edge; `Before`/`After` on `Node` are order-only edges (`>>`/`<<`) returning the argument set as one `Node` for chaining (`go-sdk/adr/0008-native-dag-interface.md:9`).
- `DagSpec`/`TaskSpec`/`TaskGroupSpec` are generated from `airflow-core/src/airflow/serialization/schema.json` into the `airflow` package (via `go generate ./airflow/...`); `TaskSpec` implements `TaskOption` (`go-sdk/Justfile:30`, `go-sdk/adr/0008-native-dag-interface.md:16`).
- Coordinator models (`models.gen.go`) are regenerated from the task-sdk supervisor schema via `go generate ./pkg/execution/genmodels/...` (`go-sdk/Justfile:27`).

## Go packer, footer bundle, and coordinator protocol
Pack with the `tool`-directive packer (`go-sdk/go.mod:5`, `go-sdk/adr/0002-use-go-tool-directive-for-bundle-packer.md:1`):

```bash
go tool airflow-go-pack ./example/bundle -- -trimpath -tags=prod
go tool airflow-go-pack --goos linux --goarch amd64 --output /opt/airflow/go-task-handlers/sample-dag-bundle ./example/bundle
```

| Flag | Meaning |
| --- | --- |
| positional `[./pkg]` (default `.`) | Go package containing the bundle `main` |
| `-- <flags>` | forwarded verbatim to internal `go build` (`-tags`, `-trimpath`, `-ldflags`, …) |
| `--source <path>` | override auto-detected `func main()` file |
| `--executable <path>` | skip `go build`, pack a prebuilt host-runnable binary (mutually exclusive with `--` and `--goos/--goarch`) |
| `--airflow-metadata <path>` | supply a captured manifest (YAML default or `--format json`) instead of exec introspection; the deterministic cross-compile path with `--executable` |
| `--goos/--goarch` | cross-compile the deployable bundle (prefer over `GOOS`/`GOARCH` env under `go tool`) |
| `--output <path>` | override default output path (parent created if missing) |

- Manifest population execs the freshly built binary (or a host-arch sidecar when cross-compiling) with the single introspection flag `--airflow-metadata`, which prints `airflow_bundle_metadata_version`, `sdk{language,version,supervisor_schema_version}`, and the `dags` mapping with `RegisterDags` as the single source of identity (`go-sdk/adr/0002-use-go-tool-directive-for-bundle-packer.md:30`, `go-sdk/internal/airflowmetadata/airflowmetadata.go:20`).
- `sdk.version` comes from `runtime/debug.ReadBuildInfo()`; `--format yaml|json` selects encoding (YAML default, JSON is a YAML subset for the packer decoder) (`go-sdk/adr/0002-use-go-tool-directive-for-bundle-packer.md:45`).

Self-contained executable footer (`AFBNDL01`, `go-sdk/internal/bundlefooter/footer.go:1`, `go-sdk/adr/0004-self-contained-executable-bundle.md:1`):

```text
<native executable ELF/Mach-O/PE>
<source bytes, len source_len, MAY be 0>
<metadata bytes (airflow-metadata.yaml), len metadata_len>
<trailer 64B LE: source_len u32 | metadata_len u32 | footer_ver u32 (=1)
 | binary_sha256[32] | reserved[12]=0 | magic "AFBNDL01">
```

- Reader seeks to `EOF-64`, checks magic, parses `footer_ver`, slices `metadata`/`source`, requires a non-empty binary region, and SHA-256-verifies `[0, source_start)` (cached by path/inode/mtime/size); mismatch is a hard skip-with-log (`go-sdk/adr/0004-self-contained-executable-bundle.md:30`).
- Manifest drops `executable` (the binary is the file) and redefines `source` as a display filename for UI highlighting (`go-sdk/adr/0004-self-contained-executable-bundle.md:35`).
- Scanner iterates all regular files (not `*.zip`), ignores non-magic files, and execs the file directly with no archive materialisation (`go-sdk/adr/0004-self-contained-executable-bundle.md:50`).
- Strip before append; sign after append to cover the trailer; UPX-style compressors are unsupported; Windows Authenticode is incompatible with the layout (`go-sdk/adr/0004-self-contained-executable-bundle.md:45`).

Coordinator mode (sole mode after ADR 0005):

| Trigger | Mode |
| --- | --- |
| `--airflow-metadata` | metadata dump for the packer, then exit |
| `--comm=<host:port> --logs=<host:port>` (both required) | coordinator: msgpack-over-TCP IPC |
| exactly one of `--comm`/`--logs` | hard error, no silent fallback |
| none | legacy go-plugin default (removed by ADR 0005) |

- Comm frames are 4-byte big-endian length + msgpack payload; requests `[id, body]`, responses `[id, body, error]`; first inbound frame dispatches on `type`: `DagFileParseRequest` (one-shot DAG parse returning `DagFileParsingResult`, then exit) or `StartupDetails` (multi-round task execution with `GetConnection`/`GetVariable`/`GetXCom`/`SetXCom`, ending `SucceedTask`/`TaskState`) (`go-sdk/adr/0003-coordinator-protocol-msgpack-ipc.md:25`).
- Logs channel carries newline-terminated JSON-line `slog` records; on disconnect the handler falls back to stderr (`go-sdk/adr/0003-coordinator-protocol-msgpack-ipc.md:35`).
- A Python task runner executes the Go task directly with no separate Go worker; Go inherits remote logs, full task states, and alternate XCom backends from the mature Python supervisor (`go-sdk/README.md:118`).
- `StartupDetails.TIContext.ArgBindings` flow through `convertArgBindings → []binding.Arg → Task.Execute → Plan.Resolve → function.Call`, with concurrent XCom pulls keyed `return_value` cancelled together on first failure and results published as `return_value` XCom (`go-sdk/adr/0006-cross-language-argument-binding.md:30`).

## Go task-facing client (`sdk` package)
`actx.Client()` returns the full `sdk.Client` (`go-sdk/sdk/sdk.go:150`):

```go
type Client interface {
    VariableClient
    ConnectionClient
    XComClient
    TaskStateStoreClient
}
```

| Interface | Methods |
| --- | --- |
| `VariableClient` | `GetVariable`, `UnmarshalJSONVariable`, `SetVariable`, `DeleteVariable`; env fallback `AIRFLOW_VAR_<KEY>` checked first; missing wraps `VariableNotFound` |
| `ConnectionClient` | `GetConnection`; missing wraps `ConnectionNotFound` |
| `XComClient` | `GetXCom(dagID, runID, taskID, mapIndex, key, value)`, `PushXCom`; most tasks just return a value instead; missing wraps `XComNotFound` |
| `TaskStateStore` | `Get`, `UnmarshalJSONValue`, `Set` (+`WithRetention`/`NeverExpire`), `Delete`, `Clear`; scoped by dag/run/task/map-index, shared across tries |

- `XComReturnValueKey = "return_value"`; `NeverExpire = math.MaxInt64` nanoseconds mirrors Python's never-expire (`go-sdk/sdk/sdk.go:10`).
- Helpers take the narrowest interface they need (e.g. `sdk.VariableClient`) to document Airflow surface and accept fakes (`go-sdk/README.md:85`).

## Java SDK: bundle, server, and authoring
Typical entry point (`java-sdk/sdk/src/main/kotlin/org/apache/airflow/sdk/Server.kt:60`):

```java
public static void main(String[] args) {
    Server.create(args).serve(new MyBundleBuilder().build());
}
```

| CLI flag | Meaning |
| --- | --- |
| `--comm host:port` | task-execution (msgpack) channel; required unless `--describe-sources` |
| `--logs host:port` | log-forwarding channel; required unless `--describe-sources` |
| `--describe-sources file` | write JSON map of Java-declared Dag ID → declaring class binary name into `file` and return without connecting; for the Gradle plugin, not users |

- `serve(bundle)` blocks from `main`; `serveAsync(bundle)` is the suspending variant for existing coroutine scopes; both open `--comm` and `--logs` concurrently and return when the coordinator closes the connection (normally after one task-instance execution) (`java-sdk/sdk/src/main/kotlin/org/apache/airflow/sdk/Server.kt:75`).
- First inbound frame dispatches to `runTask` (`StartupDetails`) or `parseDags` (`DagFileParseRequest`); anything else is `ApiError` (`java-sdk/sdk/src/main/kotlin/org/apache/airflow/sdk/Server.kt:150`).
- `Bundle` holds Java-declared `dags` plus Python-owned `taskHandlers`; `register(dag)`, `register(annotatedClass)`, and `register(dagId, taskId, definition)` all chain; `Server.serve` calls `finalizeRegistration()` so later `register` fails (`java-sdk/sdk/src/main/kotlin/org/apache/airflow/sdk/Bundle.kt:30`).
- Registration validates upstreams are in the same Dag, decider-type/`If`/`Switch` pairing, case membership, duplicate IDs, handler-vs-native-Dag ID collisions, and cycles (`java-sdk/sdk/src/main/kotlin/org/apache/airflow/sdk/Bundle.kt:60`).
- `register(Class)` reads `@Builder.Dag` / `@Builder.TaskHandler` via the generated builder/registrar (annotation processor must be on the `annotationProcessor` path) (`java-sdk/sdk/src/main/kotlin/org/apache/airflow/sdk/Bundle.kt:100`).
- Logging bridges SLF4J + JPL/JUL/Log4j2 appenders to the task log (`java-sdk/capabilities.yaml:40`, `java-sdk/jpl/.../AirflowSystemLoggerFinder.kt:1`, `java-sdk/jul/.../AirflowJulHandler.kt:1`, `java-sdk/log4j2/.../AirflowLog4jAppender.java:1`).

Packaging and running the Java example (`java-sdk/README.md:60`):

```bash
./gradlew publishToMavenLocal -PskipSigning=true
cd example && ../gradlew bundle   # -> ./example/build/bundle; JAR embeds Dag sources under META-INF/airflow/
```

- Route tasks with `AIRFLOW__SDK__COORDINATORS` (`airflow.sdk.coordinators.java.JavaCoordinator` + `task_handler_bundle_name`), `AIRFLOW__SDK__QUEUE_TO_COORDINATOR` (`{"java":"java"}`), and a `LocalDagBundle` entry pointing at the bundle dir; set them on Dag processor and worker (API server needs nothing); `task_handler_bundle_name` is only for mixed-language `@task.stub` Dags (`java-sdk/README.md:80`).
- The Gradle plugin (`java-sdk/plugin/.../AirflowSdkPlugin.kt:1`, `PackDagSources.kt:1`) and annotation processor (`java-sdk/processor/.../BuilderProcessor.kt:1`) generate builders/registrars and bundle sources; publishing goes to Maven Central via ASF Nexus staging with GPG signing (`java-sdk/README.md:110`).
- Verification metadata (`java-sdk/gradle/verification-metadata.xml:1`) pins SHA-256 checksums in strict mode; regenerate via `prek run regenerate-java-sdk-verification-metadata --all-files` from a trusted network and review the diff (`java-sdk/README.md:30`).

## Capability and state matrices
Both `capabilities.yaml` files pin `supervisor_schema_version: "2026-10-30"` in sync with the code constant (`SupervisorSchemaVersion` / `airflowSupervisorSchemaVersion`), enforced by a render hook (`go-sdk/capabilities.yaml:8`, `java-sdk/capabilities.yaml:8`).

| Capability | Go | Java |
| --- | --- | --- |
| `mixed-lang-stub-target` (`@task.stub`) | true (3.3) | true (3.3) |
| `taskflow-binding` | false | false |
| `task-logging` | true (3.3, slog over logs socket) | true (3.3, SLF4J+JPL) |
| `xcom-read-write` | true (3.3) | true (3.3) |
| `connection-read` | true (3.3) | true (3.3) |
| `variable-read-write` | true (3.4) | true (3.3) |
| `self-contained-bundle` | true (3.3, `AFBNDL01` binary) | true (3.3, metadata in JAR) |
| `task-state-store` | true (3.4) | true (3.3) |
| `native-dag-authoring` | false | true (3.4) |
| `task-args` / `taskflow-dependencies` / `branching` / `task-group` | false | true (3.4) |
| `retry-policy`, `asset-*`, `dag-params`, `dag-test`, `dynamic-task-mapping`, `object-store` | false | false |

Task terminal states: both support `success`, `failed`, `up_for_retry` (`RetryTask`), `skipped` (TriggerDagRun only), `deferred` (TriggerDagRun deferrable), and `removed`; neither emits `RescheduleTask` (`up_for_reschedule`) or `AwaitInputTask` (`awaiting_input`) yet (`go-sdk/capabilities.yaml:15`, `java-sdk/capabilities.yaml:15`).

## Truncation note
The chunk truncates the bodies of many files; only the headers, ADRs/README excerpts, and fully shown small files above were used. Truncated (do-not-guess) files include: `go-sdk/README.md`, `go-sdk/adr/0001`, `0002`, `0003`, `0004`, `0008`, `go-sdk/airflow/bundle_test.go`, `conformance_test.go`, `dag.go`, `dag_test.go`, `if_test.go`, `inputs_test.go`, `node.go`, `node_test.go`, `serialize.go`, `serialize_test.go`, `switch_test.go`, `task_group.go`, `task_group_test.go`, `trigger_dag_run.go`, `trigger_dag_run_test.go`, `go-sdk/cmd/airflow-go-pack/pack.go`, `pack_integration_test.go`, `pack_test.go`, `sources_test.go`, `go-sdk/internal/bundle/task.go`, `task_test.go`, `go-sdk/internal/genspec/authoring.go`, `authoring_test.go`, `go-sdk/pkg/binding/binding.go`, `binding_test.go`, `go-sdk/pkg/execution/client.go`, `client_test.go`, `comms_test.go`, `genmodels/discriminators.gen.go`, `genmodels/gen/main.go`, `genmodels/models.gen.go`, `execution/integration_test.go`, `logger_test.go`, `messages_test.go`, `trigger_runner.go`, `trigger_runner_test.go`, `go-sdk/schema/dag-schema.json`, `supervisor-schema.json`, `java-sdk/README.md`, `java-sdk/adr/0001`, `0002`, `java-sdk/gradle/verification-metadata.xml`, `java-sdk/plugin/.../AirflowSdkPluginTest.kt`, `java-sdk/processor/.../BuilderProcessor.kt`, `BuilderTest.kt`, `java-sdk/sdk/build.gradle.kts`, `java-sdk/sdk/schema/dag-schema.json`, `schema.json`, `java-sdk/sdk/.../Client.kt`, `DagDef.kt`, `execution/Serde.kt`, `execution/TriggerRunner.kt`, `internal/ArgValues.kt`, `execution/CommTest.kt`, `SerdeTest.kt`, `TaskTest.kt`, `TriggerRunnerTest.kt`.
**Covers:** `go-sdk/airflow/`, `go-sdk/cmd/airflow-go-pack/`, `go-sdk/pkg/binding/`, `go-sdk/pkg/execution/`, `go-sdk/pkg/logging/`, `go-sdk/sdk/`, `go-sdk/internal/bundlefooter/`, `go-sdk/internal/bundle/`, `go-sdk/internal/airflowmetadata/`, `go-sdk/internal/genspec/`, `go-sdk/example/bundle/`, `go-sdk/example/native/`, `go-sdk/adr/`, `go-sdk/capabilities.yaml`, `go-sdk/go.mod`, `go-sdk/Justfile`, `java-sdk/sdk/src/main/kotlin/org/apache/airflow/sdk/` (`Bundle.kt`, `Server.kt`, `Client.kt`, `DagDef.kt`, `execution/`, `internal/`), `java-sdk/plugin/`, `java-sdk/processor/`, `java-sdk/jpl/`, `java-sdk/jul/`, `java-sdk/log4j2/`, `java-sdk/slf4j/`, `java-sdk/example/`, `java-sdk/adr/`, `java-sdk/capabilities.yaml`, `java-sdk/README.md`
