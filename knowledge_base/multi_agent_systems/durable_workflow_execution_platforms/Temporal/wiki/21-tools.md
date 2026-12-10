[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tools
**In one sentence:** The `tools/` tree packages every operator and developer CLI — Cassandra/SQL/Elasticsearch schema managers plus CI, flake, test-runner, debug (`tdbg`), and simulation helpers — on top of one shared `tools/common/schema` DB/task framework.
## Key points
- The Cassandra tool (`temporal-cassandra-tool`) creates keyspaces, sets up version tables, and runs setup/update schema flows through a `cqlClient` that implements the shared `schema.DB` interface (`tools/cassandra/cqlclient.go:84`, `tools/cassandra/cqlclient.go:136`, `tools/cassandra/cqlclient.go:164`).
- The SQL tool (`temporal-sql-tool`) is storage-engine agnostic (MySQL/Postgres via plugins) and delegates all version-table work to `sqlplugin.AdminDB` through a `Connection` that also implements `schema.DB` (`tools/sql/conn.go:24`, `tools/sql/conn.go:69`).
- All schema CLIs share one framework: `schema.Setup`/`schema.Update` build a `SetupConfig`/`UpdateConfig` from CLI flags and run `SetupTask.Run` / `UpdateTask.Run`, with `SetupConfig{SchemaFilePath, SchemaName, InitialVersion, Overwrite, DisableVersioning}` and `UpdateConfig{TargetVersion, SchemaDir, SchemaName, IsDryRun}` (`tools/common/schema/handler.go:12`, `tools/common/schema/types.go:19`, `tools/common/schema/setuptask.go:24`, `tools/common/schema/updatetask.go:34`).
- The Elasticsearch tool (`temporal-elasticsearch-tool`) only manages visibility-store concerns — cluster settings, the `temporal_visibility_v1_template` template, and index creation with idempotent skip-on-exists (`tools/elasticsearch/tasks.go:45`, `tools/elasticsearch/main.go:16`).
- `tdbg` is the live-cluster debugger: its `app.go` wires global connection/TLS flags and `getCommands(...)` plus a DLQ service provider, with command groups for workflows, batches, DLQs, task queues, CHASM decoding, and schedule audit/migrate (`tools/tdbg/batch_commands.go:53`, `tools/tdbg/app.go:100`).
- CI-side tools form a pipeline: `testrunner` runs `go test` with retries and emits JUnit + `test-summary.json`, `ci-notify` turns those artifacts into Slack failure/data-race/digest alerts, and `flakereport` aggregates JUnit artifacts into flake/timeout/crash reports with Bayesian bisect suspects (`tools/testrunner/testrunner.go:420`, `tools/ci-notify/app.go:23`, `tools/flakereport/flakereport.go:21`).
- Small utilities round out the tree: `fairsim` simulates fair task-queue dispatch (Zipf generation or script mode), `parallelize` auto-inserts `t.Parallel()` into `func TestXxx(t *testing.T)` bodies, and `optimize-test-sharding` picks a `-salt-N` shard salt minimizing max shard time (`tools/fairsim/sim.go:1`, `tools/parallelize/parallelize.go:16`, `tools/optimize-test-sharding/main.go:180`).
- This page is grounded only in the chunk; 18 files were truncated in the chunk so their internals past the cut are not described here (`tools/tdbg/commands.go:1`, `tools/tdbg/tdbg_commands.go:1`).

---
## Schema framework (`tools/common/schema`)
Shared types, CLI-flag vocabulary, and the two tasks every DB tool reuses.

```go
DB interface {
    Exec(stmt string, args ...any) error
    DropAllTables() error
    CreateSchemaVersionTables() error
    ReadSchemaVersion() (string, error)
    UpdateSchemaVersion(newVersion string, minCompatibleVersion string) error
    WriteSchemaUpdateLog(oldVersion string, newVersion string, manifestMD5 string, desc string) error
    Close()
    Type() string
}
```
(`tools/common/schema/types.go:41`)

```go
SetupConfig struct {
    SchemaFilePath    string
    SchemaName        string
    InitialVersion    string
    Overwrite         bool // overwrite previous data
    DisableVersioning bool // do not use schema versioning
}
UpdateConfig struct {
    DBName        string
    TargetVersion string
    SchemaDir     string
    SchemaName    string
    IsDryRun      bool
}
```
(`tools/common/schema/types.go:19`)

Entry points shared by all DB tools (`tools/common/schema/handler.go:12`):
```go
func Setup(cli *cli.Context, db DB, logger log.Logger) error {
    cfg, err := newSetupConfig(cli, db)
    ...
    return NewSetupSchemaTask(db, cfg, logger).Run()
}
func Update(cli *cli.Context, db DB, logger log.Logger) error {
    cfg, err := newUpdateConfig(cli, db)
    ...
    return NewUpdateSchemaTask(db, cfg, logger).Run()
}
```

`SetupTask.Run` drops tables when `Overwrite` is set, creates version tables unless `DisableVersioning`, executes the split schema file statements, then stamps the initial version and writes `"initial version"` to the update log (`tools/common/schema/setuptask.go:24`). `UpdateTask` reads each `vX.Y/manifest.json` (`CurrVersion`, `MinCompatibleVersion`, `Description`, `SchemaUpdateCqlFiles`, `AllowNoCqlFiles`), allows only `CREATE/ALTER/INSERT/DROP/DO` statement prefixes, and records an md5 + history row per applied version (`tools/common/schema/updatetask.go:34`).

Canonical flag/option names (`tools/common/schema/types.go:69`):

| Option (`CLIOpt*`) | Flags (`CLIFlag*`) | Used for |
|---|---|---|
| `endpoint` | `endpoint, ep` | host (`CASSANDRA_HOST`, `SQL_HOST`, `ES_SERVER`) |
| `port` | `port, p` | port |
| `user` / `password` | `user, u` / `password, pw` | auth |
| `keyspace` | `keyspace, k` | Cassandra keyspace |
| `database` | `database, db` | SQL database |
| `plugin` | `plugin, pl` | SQL plugin e.g. `mysql8`, `postgres12` |
| `version` | `version, v` | initial/target version |
| `schema-file` | `schema-file, f` | single schema file |
| `schema-dir` | `schema-dir, d` | versioned schema directory |
| `schema-name` | `schema-name, s` | embedded schema e.g. `mysql/v8/temporal` |
| `replication-factor` | `replication-factor, rf` | Cassandra RF (default `1`) |
| `datacenter` | `datacenter, dc` | enables `NetworkTopologyStrategy` |
| `quiet` | `quiet, q` | don't set exit status 1 on error |
| `force` | `force, f` | skip drop confirmation |

## Cassandra tool (`tools/cassandra`)
`RunTool` builds the `temporal-cassandra-tool` CLI (`tools/cassandra/main.go:16`, `tools/cassandra/main.go:32`):
```go
app.Name = "temporal-cassandra-tool"
app.Usage = "Command line tool for temporal cassandra operations"
```
Subcommands (`tools/cassandra/main.go:144`, `tools/cassandra/main.go:263`): `setup-schema` (alias `setup`), `update-schema` (alias `update`), `create-keyspace` (aliases `create`, `create-Keyspace`), `drop-keyspace` (alias `drop`, prompts `Are you sure you want to drop keyspace %q (y/N)?` unless `-f`), `validate-health` (alias `vh`, opens a CQL session to the `system` keyspace).

`newCQLClient(cfg *CQLClientConfig, logger log.Logger)` validates the connection via `commongocql.NewSession` before returning the client (`tools/cassandra/cqlclient.go:84`). `CQLClientConfig` carries `Hosts, Port, User, Password, AllowedAuthenticators, Keyspace, Timeout, Datacenter, Consistency, TLS, DisableInitialHostLookup, AddressTranslator` (`tools/cassandra/cqlclient.go:29`). Keyspace creation picks the strategy by config (`tools/cassandra/cqlclient.go:145`):
```go
CREATE KEYSPACE IF NOT EXISTS %v WITH replication = { 'class' : 'SimpleStrategy', 'replication_factor' : %v};
CREATE KEYSPACE IF NOT EXISTS %v WITH replication = { 'class' : 'NetworkTopologyStrategy', '%v' : %v};
```
Every `Exec` blocks on `AwaitSchemaAgreement` with the configured timeout (`tools/cassandra/cqlclient.go:203`, `tools/cassandra/cqlclient.go:296`). `Type()` returns `"cassandra"` (`tools/cassandra/cqlclient.go:303`).

## SQL tool (`tools/sql`)
`temporal-sql-tool` with `setup-schema` / `update-schema` / `create-database` (`create`) / `drop-database` (`drop`, same y/N prompt gated on `-f`) (`tools/sql/main.go:16`, `tools/sql/main.go:150`). `NewConnection` wraps `sql.NewSQLAdminDB` and every version-table method delegates with the database name (`tools/sql/conn.go:24`):
```go
func NewConnection(cfg *config.SQL, logger log.Logger) (*Connection, error) {
    db, err := sql.NewSQLAdminDB(sqlplugin.DbKindUnknown, cfg, resolver.NewNoopResolver(), logger, metrics.NoopMetricsHandler)
```
`Type()` returns `"sql"` (`tools/sql/conn.go:104`). The README documents the two-database pattern (`temporal`, `temporal_visibility`) and `--plugin mysql8` / `--plugin postgres12` with `--schema-name mysql/v8/temporal` style embedded schemas (`tools/sql/README.md:1`).

## Elasticsearch tool (`tools/elasticsearch`)
`temporal-elasticsearch-tool`, marked `(EXPERIMENTAL)` (`tools/elasticsearch/main.go:32`). `SetupTask` has exactly three phases (`tools/elasticsearch/tasks.go:20`):
```go
type SetupConfig struct {
    TemplateContent string
    SettingsContent string
    VisibilityIndex string
    FailSilently    bool
}
```
`setupClusterSettings` → `ClusterPutSettings`; `setupTemplate` → `IndexPutTemplate(... "temporal_visibility_v1_template" ...)`; `setupIndex` → `CreateIndex`, treating `resource_already_exists_exception` (400) as skip (`tools/elasticsearch/tasks.go:31`, `tools/elasticsearch/tasks.go:49`, `tools/elasticsearch/tasks.go:70`). `RunSchemaSetup` runs settings+template only; `RunTemplateUpgrade` runs template only (`tools/elasticsearch/tasks.go:100`).

## Live debugger `tdbg` (`tools/tdbg`)
`tdbg` speaks to a running cluster through `ClientFactory` (admin/workflow clients) with global `--address`, TLS (`--tls`, cert/key/ca, `--tls-disable-host-verification`, `--tls-server-name`), `--namespace`, and `--color auto|always|never` flags (`tools/tdbg/app.go:30`, `tools/tdbg/flags.go:10`). Batch entry (`tools/tdbg/batch_commands.go:20`):
```go
batchTypeTerminateWorkflows  = "terminate-workflows"
batchTypeDeleteWorkflows     = "delete-workflows"
batchTypeTerminateActivities = "terminate-activities"
batchTypeDeleteActivities    = "delete-activities"
```
`AdminBatchStart` requires `--namespace`, `--visibility-query`, `--reason`, `--batch-type` and delegates the operation to a batch workflow in `temporal-system` (`tools/tdbg/batch_commands.go:53`). DLQ support covers v1/v2 (`dlq_v1_service.go`, `dlq_v2_service.go`) with job services, task-queue commands, proto/CHASM decoders (`chasm_decoder.go`, `proto_decoder.go`, `task_encoder.go`), and a `scheduleaudit` analyzer with loaders/output/ratelimit subpackages (`tools/tdbg/scheduleaudit/analyzer.go:1`). **Truncated in chunk (contents past the cut not described):** `tools/tdbg/commands.go`, `tools/tdbg/tdbg_commands.go`, `tools/tdbg/dlq_service_test.go`, `tools/tdbg/dlq_v2_service.go`, `tools/tdbg/scheduleaudit/analyzer.go`, `tools/tdbg/scheduleaudit/analyzer_test.go`, `tools/tdbg/scheduleaudit/loaders.go`, `tools/tdbg/batch_commands_test.go`, `tools/tdbg/schedule_migrate_test.go`, `tools/tdbg/schedule_status_test.go`.

## CI pipeline: testrunner, ci-notify, flakereport
`tools/testrunner` wraps `go test` with retries and timeout handling; `Main()` dispatches on `test | crash-report | summary` subcommands (`tools/testrunner/testrunner.go:420`). It merges per-attempt JUnit (`junit.go`), classifies log failures (`log.go`), and writes `test-summary.json` rows with `kind/name/details/final` consumed downstream (`tools/testrunner/summary.go:20`). Row kinds include `Failed`, `OOM`, `DATA RACE`, `PANIC`, `CRASH` (`tools/ci-notify/artifacts.go:20`, `tools/testrunner/testdata/junit-alert-data-race.xml:1`). **Truncated:** `tools/testrunner/log.go`, `tools/testrunner/testrunner.go` (tails cut).

`tools/ci-notify` (`ci-notify`, `NewCliApp`) has `alert | data-race | digest` commands with `--run-id` (`GITHUB_RUN_ID`), `--slack-webhook` (`SLACK_WEBHOOK`), `--dry-run`, plus `--branch/--days/--workflow` for digest (`tools/ci-notify/app.go:23`). `BuildFailureReport` excludes the `Test Status` aggregator job and attaches `test-summary.json` failures (`tools/ci-notify/failure_report.go:10`, `tools/ci-notify/failure_report.go:44`); data-race parsing strips the `go.temporal.io/server/` prefix and dedupes by test+affected-lines fingerprint (`tools/ci-notify/datarace.go:130`, `tools/ci-notify/datarace.go:195`); digest compares success rate and avg/median durations against the previous period with `Under20/25/30MinutesPercent` (`tools/ci-notify/digest.go:90`, `tools/ci-notify/types.go:20`).

`tools/flakereport` (`flakesreport generate`) scans `--repository/--branch/--days/--workflow-id` with `--concurrency` workers and `--rps` GitHub rate limiting (`tools/flakereport/flakereport.go:21`). `ReportSummary` splits failures into `FlakyTests, Timeouts, TestRunnerTimeouts, Crashes, CIBreakers` plus per-suite `SuiteReport`s, rendered as markdown tables with sparklines and `failures.json` (`tools/flakereport/types.go:30`, `tools/flakereport/report.go:60`, `tools/flakereport/writer.go:20`). Bayesian `bisect` attributes culprits (`BisectResult{CommitSHA, Probability, PassesBefore/FailsBefore/PassesAfter/FailsAfter}`) with hot-commit Slack sections (`tools/flakereport/types.go:80`, `tools/flakereport/slack.go:20`). **Truncated:** `tools/flakereport/bisect.go`, `tools/flakereport/bisect_test.go`, `tools/flakereport/flakereport.go`, `tools/flakereport/parser.go`, `tools/flakereport/parser_test.go`.

## Shared helpers (`tools/common/github`, `slack`, `junit`)
- `tools/common/github`: `gh`-CLI + REST client with `GH_TOKEN`/`GITHUB_TOKEN` fallback and `DefaultAPIRPS = 10` burst-1 limiter with one `Retry-After` retry (`tools/common/github/api.go:20`, `tools/common/github/client.go:20`); paginated `ListRunArtifacts` and `DownloadArtifact`/`ExtractArtifactFiles` zip helpers (`tools/common/github/artifacts.go:60`); `ArtifactName{Type, RunID, JobID, RunAttempt, NameSuffix}` parsed from `--`-separated names (`tools/common/github/artifacts.go:37`); `Run/Job` types with `Conclusion{success, failure}` and `RunURL/JobURL/CommitURL` builders (`tools/common/github/runs.go:20`, `tools/common/github/url.go:1`).
- `tools/common/slack`: `Message{Text, Blocks}` with `AddHeader/AddSection/AddFields`, truncation suffix `\n\n...(truncated due to length)`, and webhook `Send` (`tools/common/slack/message.go:15`, `tools/common/slack/webhook.go:10`).
- `tools/common/junit`: type aliases over `go-junit-report` plus `Read` (accepts `testsuites` or `testsuite` roots), `ReadTestcases`, `Write` (`tools/common/junit/junit.go:22`).

## Simulation and code-shaping tools
- `tools/fairsim`: simulates fair task-queue dispatch; generation mode uses Zipf fairness keys (`-tasks`, `-keys`, `-zipf-s`, `-zipf-v`, `-fair`, `-partitions`, `-counter-params`), script mode pipes `task -pri/-fkey/-fweight/poll` lines (`tools/fairsim/README.md:1`). **Truncated:** `tools/fairsim/sim.go` (tail cut).
- `tools/parallelize`: `Main()` walks dirs for `*_test.go`, parses with `go/parser`, and inserts `\tt.Parallel()` after the `{` of each `func TestXxx(t *testing.T)` lacking one, skipping methods and `//parallelize:ignore` (`tools/parallelize/parallelize.go:16`).
- `tools/optimize-test-sharding`: downloads JUnit artifacts for latest green runs, aggregates per-test durations, and brute-forces `-salt-N` to minimize `maxShardTime` via `farm.Fingerprint32(testName+salt) % shards` (`tools/optimize-test-sharding/main.go:100`, `tools/optimize-test-sharding/main.go:180`).
- `tools/tests`: thin CLI-driver suites (`cql_cli_test.go`, `mysql_cli_test.go`, `postgresql_cli_test.go`) reusing `tools/sql/clitest` and `test_data.go` (`tools/tests/test_data.go:1`).

**Covers:** `tools/cassandra`, `tools/sql`, `tools/elasticsearch`, `tools/common/schema`, `tools/common/github`, `tools/common/slack`, `tools/common/junit`, `tools/ci-notify`, `tools/flakereport`, `tools/testrunner`, `tools/tdbg`, `tools/fairsim`, `tools/parallelize`, `tools/optimize-test-sharding`, `tools/tests`
