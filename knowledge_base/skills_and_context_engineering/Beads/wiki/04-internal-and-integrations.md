> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Integrations and Internal Packages

**In one sentence:** This component holds everything around the `bd` CLI core: thin agent integrations (an MCP server for Claude Desktop, a Claude Code slash command, a Junie setup) and the large `internal/` Go tree (tracker adapters, HTTP API, storage, config, Dolt server management, hooks, locking, and small utilities) that the CLI is built from.

## Key points

- `beads-mcp` is a Python FastMCP server that wraps the `bd` CLI; it is recommended only for MCP-only environments like Claude Desktop, because the CLI + hooks route costs about 1-2k tokens against 10-50k for MCP schemas (`integrations/beads-mcp/README.md:7`, `integrations/beads-mcp/pyproject.toml:10`).
- beads-mcp cuts context use with lazy tool discovery (`discover_tools()` then `get_tool_info()`), a smaller `IssueMinimal` model for lists, and result compaction when a query returns more than 20 issues (`integrations/beads-mcp/CONTEXT_ENGINEERING.md:21`, `:42`, `:85`).
- One beads-mcp instance serves many projects: a `current_workspace` ContextVar and a per-project client pool route each request to that project's own Dolt server (`integrations/beads-mcp/src/beads_mcp/tools.py:46`, `:49`; `integrations/beads-mcp/README.md:88`).
- The Claude Code and Junie integrations are small: a `/plan-to-beads` slash command that turns a plan file into an epic with sequential tasks, and a `bd setup junie` command that writes `.junie/guidelines.md` and `.junie/mcp/mcp.json` (`integrations/claude-code/commands/plan-to-beads.md:30`, `integrations/junie/README.md:19`, `:45`).
- External trackers (Linear, GitLab, GitHub, Jira, Notion, Azure DevOps) plug in through one `IssueTracker` interface, a `FieldMapper`, and a global registry, so the sync engine never imports a provider package (`internal/tracker/tracker.go:13`, `:81`; `internal/tracker/registry.go:20`, `:47`).
- `internal/httpapi` implements the `/v0` HTTP surface of `bd serve`; its spec is the source of truth, its handlers hold no query logic, and its Host allowlist is a DNS-rebinding defense with no off switch (`internal/httpapi/doc.go:137`, `:119`, `:35`).
- `internal/workapi` holds the work-query contract shared by every frontend, and must import neither cobra nor net/http (`internal/workapi/doc.go:19`).
- Process safety is handled by small dedicated packages: `doltserver` auto-starts the local Dolt server, `workspacegate` fences maintenance against normal commands with OS file locks, `atomicfile` writes via temp file plus rename, and `hooks` runs `.beads/hooks/` scripts after events (`internal/doltserver/doltserver.go:2`, `internal/workspacegate/gate.go:38`, `internal/atomicfile/atomicfile.go:2`, `internal/hooks/hooks.go:61`).

---

## `integrations/beads-mcp` (Python MCP server)

34 source files were captured for `integrations/`; most are beads-mcp source and tests.

### Packaging

| Item | Value | Cite |
|---|---|---|
| Package name / version | `beads-mcp` 1.3.0 | `integrations/beads-mcp/pyproject.toml:2-3` |
| Dependencies | `fastmcp==4.0.5`, `pydantic==2.13.5`, `pydantic-settings==2.15.0` | `pyproject.toml:10-12` |
| Console script | `beads-mcp = "beads_mcp.server:main"` | `pyproject.toml:41` |
| Build backend | `hatchling` | `pyproject.toml:44-45` |
| Type checking | `[tool.mypy]` with `strict = true` | `pyproject.toml:48` |

### Server (`server.py`)

The server module docstring lists the context-engineering optimizations (lazy schema loading, minimal issue models, result compaction for more than 20 issues, on-demand `show()`) and says they cut context from about 10-50k to about 2-5k tokens (`integrations/beads-mcp/src/beads_mcp/server.py:2-10`). The FastMCP app is created with `name="Beads"` (`server.py:126`), and a `beads://quickstart` resource is registered with `@mcp.resource("beads://quickstart", name="Beads Quickstart Guide")` (`server.py:327`). Logs go to stderr so they do not pollute the stdio protocol (`server.py:~63`, comment "Ensure logs don't pollute stdio protocol"). Imported tool functions include `beads_ready_work`, `beads_list_issues`, `beads_show_issue`, `beads_create_issue`, `beads_update_issue`, `beads_close_issue`, `beads_claim_issue`, `beads_add_dependency`, `beads_add_comment`, `beads_list_comments`, `beads_add_note`, `beads_blocked`, `beads_stats`, `beads_validate`, `beads_init` (`server.py:35-58`). `server.py` is cut off in the chunk (1440 lines; 39,892 more characters not shown), so the tool decorators themselves are not visible.

### Tools and workspace routing (`tools.py`, `workspace.py`)

```python
# ContextVar for request-scoped workspace routing
current_workspace: ContextVar[str | None] = ContextVar("workspace", default=None)

# Connection pool for per-project clients
_connection_pool: dict[str, BdClientBase] = {}
_pool_lock = asyncio.Lock()
```
(`integrations/beads-mcp/src/beads_mcp/tools.py:45-50`)

Defaults are `DEFAULT_ISSUE_TYPE: IssueType = "task"` and `DEFAULT_DEPENDENCY_TYPE: DependencyType = "blocks"` (`tools.py:~58-59`). `tools.py` is cut off (790 lines; 16,089 more characters not shown).

`workspace.py` maps a path to the repo that owns the beads workspace. In a git worktree with no local `.beads` but a `.beads` in the main repo, it returns the main repo root:

```python
local_beads = os.path.join(worktree_root, ".beads")
main_beads = os.path.join(main_repo_root, ".beads")
if worktree_root != main_repo_root and not os.path.isdir(local_beads) and os.path.isdir(main_beads):
    return main_repo_root
```
(`integrations/beads-mcp/src/beads_mcp/workspace.py:52-55`, inside `resolve_workspace_root` at `:47`). The worktree and main root come from `git rev-parse --show-toplevel --git-common-dir` (`workspace.py:14-23`).

### Configuration (`config.py`)

`Config(BaseSettings)` (`config.py:30`) reads these fields from the environment with `env_prefix=""`:

| Field / env var | Default | Validation | Cite |
|---|---|---|---|
| `beads_path` / `BEADS_PATH` | `shutil.which("bd")`, else `~/.local/bin/bd` | Must exist (or resolve on PATH) and be executable | `config.py:13-27`, `:35-70` |
| `beads_dir` / `BEADS_DIR` | `None` | Must be an existing directory | `config.py:83` |
| `beads_db` / `BEADS_DB` | `None` | Must be an existing file; README and error text call it deprecated in favour of `BEADS_DIR` | `config.py:~105`, `:158` |
| `beads_actor` / `BEADS_ACTOR` | `None` (README: `$USER`) | none | `config.py:~35` |
| `beads_no_auto_flush` | `False` | none | `config.py:~36` |
| `beads_no_auto_import` | `False` | none | `config.py:~37` |
| `beads_working_dir` / `BEADS_WORKING_DIR` | `None` (README: `$PWD`) | none | `config.py:~38` |

`load_config()` (`config.py:142`) catches any error, prints an install hint plus the list of variables to stderr, and raises `ConfigError`.

### Context engineering (`CONTEXT_ENGINEERING.md`, `CONTEXT_MANAGEMENT.md`, `CHANGELOG.md`)

- Lazy loading: `discover_tools()` returns about 500 bytes (`{ "tools": { "ready": "Find ready tasks", ... }, "count": 15 }`), and `get_tool_info("ready")` returns about 300 bytes per tool; the document claims about 95% less schema overhead (`CONTEXT_ENGINEERING.md:21-35`).
- `IssueMinimal` is about 80 bytes per issue against about 400 bytes for a full `Issue`; it carries `id`, `title`, `status`, `priority`, `issue_type`, `assignee`, `labels`, `dependency_count`, `dependent_count` (`CONTEXT_ENGINEERING.md:42-62`).
- Compaction applies when a result has more than 20 issues (`CONTEXT_ENGINEERING.md:85`); to get full data the document offers `show()`, a narrower query, or checking type hints (`CONTEXT_ENGINEERING.md:~186-210`).
- The Unreleased changelog adds `comment`, `comments`, and `note` tools wrapping `bd comment` / `bd comments` / `bd note`, and fixes a `pydantic literal_error` in `show()` by making `DependencyType` a plain `str` (`CHANGELOG.md:6-18`).

### Environment and multi-repo behaviour (`README.md`)

README environment variables: `BEADS_PATH`, `BEADS_DB`, `BEADS_WORKING_DIR`, `BEADS_ACTOR`, `BEADS_NO_AUTO_FLUSH`, `BEADS_NO_AUTO_IMPORT` (`README.md:64-69`). The recommended setup is one server for all projects ("LSP model"): it detects the workspace, routes to the per-project Dolt server by working directory, and auto-starts it if not running (`README.md:~80-98`). Claude Desktop config is `{"mcpServers": {"beads": {"command": "beads-mcp"}}}` (`README.md:~28-36`).

### Other files in this directory

`bd_client.py` (995 lines, 21,507 more characters not shown), `models.py` (364 lines), and the test files (`test_bd_client.py`, `test_mcp_server_integration.py`, `test_multi_project_switching.py`, `test_tools.py`, `test_workspace_auto_detect.py`, `test_worktree_separate_dbs.py`, and others) are in the chunk; several are truncated and their tails are not shown. This page makes no claims about the cut text.

## `integrations/claude-code` and `integrations/junie`

`/plan-to-beads` is documented in `integrations/claude-code/README.md` and implemented by `commands/plan-to-beads.md`. It runs a Task sub-agent (`subagent_type='general-purpose'`) that finds the newest plan in `~/.claude/plans/`, creates an epic, creates a task per phase, chains phases with `bd dep add`, and links tasks to the epic:

```bash
bd create "[Plan Title]" -t epic -p 1 -d "[summary]. Files: N to modify." --json
bd create "[Phase title]" -t task -p 2 -d "[description]" --json
```
(`integrations/claude-code/commands/plan-to-beads.md:30`, `:37`)

Prerequisite: `bd setup claude` installs the hooks that inject workflow context (`integrations/claude-code/README.md:13`). The slash command is installed by copying it to `~/.claude/commands/` (`README.md:~19`).

Junie: `bd setup junie` creates `.junie/guidelines.md` and `.junie/mcp/mcp.json`; `--check` verifies and `--remove` removes (`integrations/junie/README.md:19-22`, `:73`). The MCP config launches the server as `"command": "bd", "args": ["mcp"]` (`junie/README.md:~42-47`). Tools listed include `mcp_beads_ready`, `mcp_beads_list`, `mcp_beads_show`, `mcp_beads_create`, `mcp_beads_update`, `mcp_beads_close`, `mcp_beads_dep`, `mcp_beads_blocked`, `mcp_beads_stats` (`junie/README.md:60-68`).

## `internal/` overview

The chunk lists 2083 source files under `internal/`. By package (file counts from the chunk's file headers):

| Package(s) | Files | What its package doc says it is |
|---|---|---|
| `storage/*` (`dolt` 306, `schema` 200, `embeddeddolt` 186, `issueops` 183, `uow` 118, `domain` 111, `dbproxy` 53, ...) | 1367 | Storage layer; the 28 subpackages are visible only as file headers here |
| `httpapi` | 84 | `/v0` HTTP surface of `bd serve` |
| `workapi` | 60 | Work-query contract shared by every frontend |
| `doltserver` | 53 | Lifecycle of a local `dolt sql-server` |
| `testutil`, `telemetry` | 42, 38 | Test helpers; OpenTelemetry |
| `tracker`, `linear`, `formula`, `config`, `github`, `ado`, `gitlab`, `notion`, `jira` | 28, 26, 26, 25, 15, 20, 13, 13, 10 | Tracker framework and adapters; formula engine; config |
| `beads` | 22 | "Minimal public API for extending bd with custom orchestration" (`internal/beads/beads.go:1`) |
| smaller utilities | 3-19 each | See below |

### Tracker framework (`internal/tracker`)

The plugin interface every tracker integration implements (abridged):

```go
type IssueTracker interface {
	Name() string
	DisplayName() string
	ConfigPrefix() string
	Init(ctx context.Context, store Store) error
	Validate() error
	Close() error
	FetchIssues(ctx context.Context, opts FetchOptions) ([]TrackerIssue, error)
	FetchIssue(ctx context.Context, identifier string) (*TrackerIssue, error)
	CreateIssue(ctx context.Context, issue *types.Issue) (*TrackerIssue, error)
	UpdateIssue(ctx context.Context, externalID string, issue *types.Issue) (*TrackerIssue, error)
	FieldMapper() FieldMapper
	IsExternalRef(ref string) bool
	ExtractIdentifier(ref string) string
	BuildExternalRef(issue *TrackerIssue) string
}
```
(`internal/tracker/tracker.go:13-48`)

Optional capabilities are separate interfaces: `BatchPushTracker`, `BatchPushDryRunner`, `PullStatsProvider` (`tracker.go:63-80`). `FieldMapper` converts priority (beads 0-4), status, and type both ways and does full issue conversion with `IssueToBeads` / `IssueToTracker` (`tracker.go:81-107`).

Registration is a mutex-guarded global map filled from adapter `init()` functions:

```go
type TrackerFactory func() IssueTracker
func Register(name string, factory TrackerFactory)
func Get(name string) TrackerFactory
func List() []string            // sorted
func NewTracker(name string) (IssueTracker, error)
```
(`internal/tracker/registry.go:8-47`). An unknown name errors with `tracker %q not registered; available: %v`.

The sync engine (`engine.go`, 1674 lines, truncated tail not shown) defines `PullHooks` (`GenerateID`, `TransformIssue`, `ShouldImport`, `AfterConvert`) and `PushHooks` (starting with `FormatDescription`) (`internal/tracker/engine.go:44-65`, `:69`). Rate limiting uses two interfaces: `RateLimitedError` with `RateLimitRetryAfter() time.Duration` (`errors.go:13`) and `rateLimitExhaustedError` that aborts the loop instead of cascading errors (`engine.go:31-40`).

Adapters are in `internal/ado` (Azure DevOps REST API, `types.go:1`), `internal/github` (REST, `client.go:1`), `internal/gitlab` (REST, `client.go:1`), `internal/linear` (GraphQL, `types.go:1`), `internal/jira`, and `internal/notion`. Each GitHub, GitLab, and ADO package has `client`, `fieldmapper`/`mapping`, `links`, `tracker`, and `types` files, as shown by the file headers.

### HTTP API (`internal/httpapi`) and work queries (`internal/workapi`)

Design rules from `internal/httpapi/doc.go`:

- "The spec is the source of truth. Types come from it (`make api-gen`), never the other way round, and `make api-check` fails a change that edits one without the other." (`doc.go:137-139`)
- "There is no wire struct": responses marshal `internal/types` values directly, so a serialized field on `types.Issue` cannot change without breaking both the CLI `--json` output and the HTTP contract (`doc.go:141-145`).
- `routes.go` is the router, the spec and the router are tied by `TestSpecRouteParity`, and a handshake `ContextResponse.capabilities` is derived from the same table (`doc.go:~7-12`).
- Two routes (`GET /healthz`, `GET /v0/beads/context`) touch no database and carry `bypassSemaphore` (`doc.go:~14-17`).
- Lint rules `httpapi-transport-boundary` (depguard) deny `internal/workapi` in non-test files, a forbidigo rule denies naming `types.IssueFilter` / `types.WorkFilter`, and `httpapi-domain-boundary` denies `internal/storage/domain` (`doc.go:35`, `:95`).
- The Host allowlist is the DNS-rebinding defense: loopback spellings and the bound address are accepted; a wildcard bind accepts any numeric IP literal and refuses foreign DNS names (`doc.go:119-130`).

Route constants in `routes.go`:

| Constant | Value | Purpose | Cite |
|---|---|---|---|
| `ProjectIDHeader` | `"Bd-Project-Id"` | Optional workspace stamp; mismatch is refused | `routes.go:35` |
| `CapProjectEnforce` | `"project.enforce"` | Advertises that stamped requests will be checked | `routes.go:41` |
| `CapBatchApplyLarge` | `"issues.batchApplyLarge"` | Up to `issueops.MaxApplyBatchItems` (1000) items and a 16 MiB body | `routes.go:44-61` |
| `customMethodPattern` | `"/v0/beads/issues/{idop}"` | Single wildcard shared by `{id}:verb` custom methods | `routes.go:21` |

`internal/workapi/doc.go:1-17` says the package must not import `github.com/spf13/cobra` or `net/http`, must not read process-local state, and is guarded by the `workapi-frontend-boundary` depguard rule in `.golangci.yml`.

### Server, locking, and safety packages

- `doltserver`: manages a local `dolt sql-server`; by default Start asks the OS for a free port via `net.Listen(":0")` and writes it to `dolt-server.port`; explicit `BEADS_DOLT_SERVER_PORT` or config uses that port; state files live in `.beads/` (`internal/doltserver/doltserver.go:2-16`). `ServerMode` has three values (`servermode.go:18-28`):

  | Mode | Meaning |
  |---|---|
  | `ServerModeOwned` | beads auto-starts and manages the server (default) |
  | `ServerModeExternal` | user manages it (systemd, Docker, Hosted Dolt); chosen by explicit `dolt_server_port` or `BEADS_DOLT_SHARED_SERVER` |
  | `ServerModeEmbedded` | legacy in-process path, `dolt_mode` is `"embedded"` |

- `lockfile`: `ErrLockBusy = errors.New("lock busy: held by another process")` and `IsLocked(err)` (`internal/lockfile/lock.go:13-17`); per-OS files exist for unix, windows, and wasm.
- `workspacegate`: a two-level cross-process fence; normal commands take a shared gate, maintenance (migration, restore, repair) takes it exclusively; gate files live beside, never inside, `.beads` (e.g. `<dir>/.beads.gate.lock`); there is no shared-to-exclusive upgrade; it is cooperative only (`internal/workspacegate/gate.go:1-64`).
- `atomicfile`: temp file in the same directory, fsync, then rename, so readers never see a partial file (`internal/atomicfile/atomicfile.go:2-7`).
- `creds`: `ResolveLadder` walks an ordered chain of `Source`s, first configured hit wins, and fails closed if a configured source errors; `CommandSource` runs an external helper (`internal/creds/creds.go:2-12`).
- `worktreeremove`: side-effect-free policy with modes `Normal` (needs cleanliness and containment) and `Force` (skips those but never identity checks) (`internal/worktreeremove/policy.go:12-19`).
- Also present as file headers: `ceiling`, `execenv`, `fdhygiene`, `gitenv`, `githooksenv`, `gittraceenv`, `procid`, `debug`, `doltremote`, `doltversion`.

### Hooks (`internal/hooks`)

```go
const (
	EventCreate = "create"
	EventUpdate = "update"
	EventClose  = "close"
)
const (
	HookOnCreate = "on_create"
	HookOnUpdate = "on_update"
	HookOnClose  = "on_close"
)
```
(`internal/hooks/hooks.go:21-31`)

Hooks are executables in `.beads/hooks/`; `NewRunner` sets a 10-second timeout (`hooks.go:50`). `Run` skips silently if the file is missing, a directory, or not executable, then runs asynchronously (`hooks.go:61-80`). `Wait(timeout)` blocks until in-flight hooks finish or the timeout passes, because a CLI process would otherwise exit before they start (`hooks.go:99-126`). Output sent to telemetry is truncated to `maxOutputBytes` (`hooks.go:171-173`).

### Compaction (`internal/compact`)

`Compactor` summarizes old issues with Claude Haiku. It needs a store implementing `compactableStore` (`CheckEligibility`, `GetIssue`, `SnapshotIssue`, `UpdateIssue`, `ApplyCompaction`, `AddComment`) and a `summarizer` with `SummarizeTier1` (`internal/compact/compactor.go:36-47`).

```go
type Config struct {
	APIKey       string
	Concurrency  int
	DryRun       bool
	AuditEnabled bool
	Actor        string
}
```
(`compactor.go:18-24`). Concurrency defaults to 5 (`compactor.go:14`); if no API key is available the compactor falls back to dry-run (`compactor.go:~64-70`). `haiku.go` retries up to `maxRetries = 3` with `initialBackoff = 1 * time.Second` (`haiku.go:27-28`).

### Small utilities

| Package | What it does | Cite |
|---|---|---|
| `idgen` | `GenerateHashID(prefix, title, description, creator string, timestamp time.Time, length, nonce int)`: SHA-256 of `title\|description\|creator\|unixnano\|nonce`, base36; length 3 uses 2 bytes, 4 uses 3, 5-6 use 4, 7-8 use 5, default 3 | `internal/idgen/hash.go:56-85` |
| `memoryapi` | `DeriveKey`: lowercase, collapse non-alphanumerics to one hyphen, keep first 8 segments, cap at 60 bytes; quirks are "load-bearing" and pinned by a golden test | `internal/memoryapi/memoryapi.go:54-70` |
| `routing` | `UserRole` is `Maintainer` or `Contributor`; `DetectUserRole` checks git config `beads.role`, then a URL heuristic with a deprecation warning, then defaults to maintainer for local projects | `internal/routing/routing.go:32`, `:43` |
| `query` | Query language: `status=open`, `priority>1`, `updated>7d`, `AND`/`OR`/`NOT`, parentheses | `internal/query/lexer.go:4-14` |
| `telemetry` | OpenTelemetry, opt-in only: nothing exports unless `BD_OTEL_ENABLED=true` | `internal/telemetry/telemetry.go:3-11` |
| `beads` | Public Go API; `CanonicalDatabaseName = "beads.db"`, `RedirectFileName = "redirect"` | `internal/beads/beads.go:33`, `:36` |

Also in the chunk as file headers only: `formula` (advice, condition, controlflow, expand, parser, range, schema), `config`, `configfile`, `eventsjournal`, `metrics`, `migration`, `molecules`, `recipes`, `remotecache`, `templates`, `timeparsing`, `types`, `ui`, `uimd`, `utils`, `validation`, `versioncheck`, `audit`, `gitignore`.

**Truncation note:** the chunk cuts many large files mid-way ("... (truncated, N more characters)"), including `bd_client.py`, `server.py`, `tools.py`, `internal/tracker/engine.go`, `internal/doltserver/doltserver.go`, `internal/config/config.go`, `internal/config/yaml_config.go`, `internal/beads/beads.go`, `internal/httpapi/*` large files, and most `_test.go` files. The chunk's final file, `internal/worktreeremove/*`, ends in a test file. Claims above are limited to text that was visible. Line numbers marked `~` are approximate.

**Covers:** `integrations/beads-mcp/` (README, CONTEXT_ENGINEERING.md, CHANGELOG.md, pyproject.toml, `src/beads_mcp/{config,workspace,tools,server,models,bd_client}.py`, tests), `integrations/claude-code/`, `integrations/junie/`, and `internal/{tracker,ado,github,gitlab,linear,jira,notion,httpapi,workapi,doltserver,lockfile,workspacegate,atomicfile,creds,worktreeremove,hooks,compact,idgen,memoryapi,routing,query,telemetry,beads,storage}` and the other small packages listed by file header.
