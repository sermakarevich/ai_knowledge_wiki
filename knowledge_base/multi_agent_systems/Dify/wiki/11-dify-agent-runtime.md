> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# dify-agent-runtime
**In one sentence:** dify-agent-runtime is the Go sandbox runtime that executes agent shell jobs in tmux sessions behind a `shellctl` HTTP API, with Landlock filesystem isolation, PTY/stdio capture modes, SQLite job persistence, Home snapshot save/restore, and a `dify-agent` CLI that talks to the Agent Stub.

## Key points
- `shellctl serve` exposes the job API (`POST /v1/jobs/run`, `/wait`, `/input`, `/terminate`, `GET /v1/jobs/{job_id}/log/tail`, `DELETE /v1/jobs/{job_id}`) plus `POST /v1/snapshot/save|restore`, all (except `GET /healthz`) behind bearer-auth middleware (dify-agent-runtime/internal/server/api.go:6640).
- Jobs run in two modes selected by `POST /v1/jobs/run` field `mode`: `pty` (default, merged sanitized output to `output.log`, accepts `/input`) vs `stdio` (child gets `/dev/null` stdin, separate `output.log`/`stderr.log` pipes, completes only after both streams EOF, no `/input`) (dify-agent-runtime/README.md:180).
- Each job is a tmux session whose pane runs `shellctl-runner <job_dir> <job_id> <cwd> [pty|stdio]`; the parent waits on the `start-gate` file, merges env overlay, then re-execs itself with `--exec [--landlock]` to apply Landlock and `exec` the script (dify-agent-runtime/cmd/runner/main.go:1286).
- Landlock sandbox grants RW to `$HOME` + job `cwd` (also used as `TMPDIR`/`TMP`/`TEMP`), RW to `/dev/null,/dev/zero,/dev/urandom,/dev/random,/dev/tty`, RO+exec to `/usr,/bin,/sbin,/lib,/lib64,/etc,/proc,/opt/dify-agent-tools,/opt/homebrew,/snap`, and denies everything else (dify-agent-runtime/README.md:236).
- Job state persists in SQLite (`shellctl.db`, `jobs` table, WAL + `synchronous=NORMAL`, single connection); schema v0 plus v1 migration adding `mode TEXT NOT NULL DEFAULT 'pty'`; exit recording is a CAS update that only transitions `created|starting|running` rows to `exited` (dify-agent-runtime/internal/server/db.go:7486).
- Home snapshots stream tar+zstd of `$HOME` with gitignore-syntax `{"excludes": [...]}` on save, `.local/share/shellctl` always excluded, one operation at a time (`409 snapshot_busy`), success signaled by trailers `X-Snapshot-Status: ok`, `X-Snapshot-Sha256`, `X-Snapshot-Bytes`; restore extracts under `os.Root` and is NOT transactional (dify-agent-runtime/README.md:255).
- The `dify-agent` CLI (cobra tree `connect|file|config`) forwards to the Agent Stub over HTTP (`POST /connections`, `/files/upload-request`, `/files/download-request`, `/config/manifest|push`, `PATCH /config/env`, `PUT /config/note`); its help text is snapshotted to JSON by `make gen-cli-help` via hidden `__dump-cli-help` (dify-agent-runtime/cmd/dify-agent-cli/main.go:6695).
- The Docker image builds 5 Go binaries then ships a `python:3.12-slim` runtime (Node 24.20.0, pnpm 11.9.0, uv 0.8.9, tmux, tini) running as user `dify` with `CMD ["shellctl", "serve", "--listen", "0.0.0.0:5004"]`; an E2B sync script pins published images by digest + `org.opencontainers.image.revision` label before `template create` (dify-agent-runtime/docker/Dockerfile:2163).
---
## shellctl server: routes and lifecycle
`Handler` wires auth around every route except health (dify-agent-runtime/internal/server/api.go:6640):

```go
mux.HandleFunc("GET /healthz", handleHealthz)
mux.HandleFunc("POST /v1/jobs/run", auth(handleRunJob(svc)))
mux.HandleFunc("POST /v1/jobs/{job_id}/wait", auth(handleWaitJob(svc, config)))
mux.HandleFunc("GET /v1/jobs/{job_id}/log/tail", auth(handleTailJob(svc, config)))
mux.HandleFunc("GET /v1/jobs/{job_id}", auth(handleJobStatus(svc)))
mux.HandleFunc("GET /v1/jobs", auth(handleListJobs(svc, config)))
mux.HandleFunc("POST /v1/jobs/{job_id}/input", auth(handleInputJob(svc, config)))
mux.HandleFunc("POST /v1/jobs/{job_id}/terminate", auth(handleTerminateJob(svc, config)))
mux.HandleFunc("DELETE /v1/jobs/{job_id}", auth(handleDeleteJob(svc, config)))
mux.HandleFunc("POST /v1/snapshot/save", auth(snap.handleSnapshotSave()))
mux.HandleFunc("POST /v1/snapshot/restore", auth(snap.handleSnapshotRestore()))
```

Request shapes (`RunJobRequest`, `WaitJobRequest`, `InputJobRequest`, `TerminateJobRequest`) (dify-agent-runtime/internal/server/types.go:10464):

```go
type RunJobRequest struct {
	Script           string            `json:"script"`
	Cwd              *string           `json:"cwd,omitempty"`
	Env              map[string]string `json:"env,omitempty"`
	Terminal         *TerminalSize     `json:"terminal,omitempty"`
	Mode             jobmode.Mode      `json:"mode,omitempty"`
	Timeout          float64           `json:"timeout,omitempty"`
	OutputLimit      int               `json:"output_limit,omitempty"`
	IdleFlushSeconds float64           `json:"idle_flush_seconds,omitempty"`
}
```

`handleRunJob` rejects empty `script` with `400 invalid_request`, rejects bad `mode` with `422 validation_error`, and rejects env names containing `=` or NUL (dify-agent-runtime/internal/server/api.go:6668). `Service.RunJob` writes `script`, `.job-env.json`, `output.log` (mode `0600`), inserts a `created` row, transitions to `starting`, calls `startJob`, then blocks in `WaitJob` for initial output (dify-agent-runtime/internal/server/service.go:9057). `startJob` creates the tmux session, attaches the PTY pipe only in `pty` mode (waiting on `.pipe-ready` with `PipeReadyTimeout`), writes the `start-gate` file, and transitions `starting→running` (dify-agent-runtime/internal/server/service.go:9186). `WaitJob` polls with exponential backoff (`PollInterval`→`MaxPollInterval`), returning on done, truncation, output idle-flush, or deadline (dify-agent-runtime/internal/server/service.go:9255). Background loops run GC (`GCInterval`) and the pipe monitor (`PipeMonitorInterval`) reconciling PTY pipe/drain state and stdio completion from exit artifacts (dify-agent-runtime/internal/server/service.go:9018).

## Server config and persistence
Defaults (dify-agent-runtime/internal/server/config.go:7187):

| Constant | Value |
|---|---|
| `DefaultListen` | `127.0.0.1:8765` |
| `DefaultTimeoutSeconds` / `DefaultMaxWaitTimeoutSeconds` | `30.0` / `600.0` |
| `DefaultIdleFlushSeconds` | `0.5` |
| `DefaultTerminalCols` / `DefaultTerminalRows` | `200` / `50` |
| `DefaultOutputLimitBytes` / `MaxOutputLimitBytes` | `16 KiB` / `512 KiB` |
| `DefaultListLimit` / `MaxListLimit` | `50` / `200` |
| `DefaultTerminateGraceSeconds` | `10.0` |
| `DefaultGCIntervalSeconds` / `DefaultGCFinishedJobRetentionSeconds` | `60.0` / `300.0` |
| `DefaultPollInterval` / `DefaultMaxPollInterval` | `5ms` / `50ms` |
| `DefaultPipeMonitorInterval` / `DefaultPipeReadyTimeout` | `1s` / `10s` |
| `DefaultSQLiteBusyTimeoutMs` | `5000` |
| `DefaultAuthTokenEnv` | `SHELLCTL_AUTH_TOKEN` |
| `DefaultSnapshotTimeoutSeconds` / `SnapshotTimeoutEnv` | `45.0` / `SHELLCTL_SNAPSHOT_TIMEOUT` |

Derived paths: `JobsDir()` = `<StateDir>/jobs`, `DBPath()` = `<StateDir>/shellctl.db`, `TmuxSocket()` = `<RuntimeDir>/tmux.sock`, `RunnerPath()` = `<RuntimeDir>/bin/shellctl-runner` (dify-agent-runtime/internal/server/config.go:7287). `SHELLCTL_SNAPSHOT_TIMEOUT` accepts Go durations (`10m`, `15m30s`); unset/empty uses the default, unparseable or non-positive values fail startup (dify-agent-runtime/internal/server/config.go:7319).

Job lifecycle states are `created|starting|running` (non-terminal) and `exited|terminated|failed|lost` (terminal) (dify-agent-runtime/internal/server/db.go:7497). `OpenDB` uses `journal_mode(WAL)` + `synchronous(NORMAL)` with `SetMaxOpenConns(1)` (dify-agent-runtime/internal/server/db.go:7543). Out-of-process exit recording (`shellctl-runner-exit --state-dir --job-id --exit-code --ended-at --sqlite-busy-timeout-ms`, defaults `5000`) applies the same CAS rule and is a no-op for already-terminal rows (dify-agent-runtime/internal/runner_exit/runner_exit.go:6058).

## tmux execution backend
`TmuxController` drives a dedicated socket (`tmux -S <runtime>/tmux.sock`), clearing `TMUX=` to avoid nesting (dify-agent-runtime/internal/server/tmux.go:10253). Session creation runs the installed runner with the mode arg (dify-agent-runtime/internal/server/tmux.go:10096):

```go
runnerCmd := shellJoin([]string{
	t.config.RunnerPath(), jobDir, jobID, cwd, string(mode),
})
```

PTY output flows through `pipe-pane -o` into `shellctl-sanitize-pty --ready-file <ready> >> output.log 2> pipe-error.log`, followed by a drain finalizer that touches `.pipe-drained` and invokes `shellctl-runner-exit --exit-code "$(cat runner-exit-code)" --ended-at "$(cat runner-ended-at)"` only when both exit artifacts are non-empty (dify-agent-runtime/internal/server/tmux.go:10202). Input uses `load-buffer` + `paste-buffer` with a `shellctl-in-<jobID>` buffer; interrupts use `send-keys C-c`; cleanup is best-effort `kill-session` (dify-agent-runtime/internal/server/tmux.go:10139).

## runner: parent/child roles and stream modes
Invoked as `shellctl-runner <job_dir> <job_id> <cwd> [pty|stdio]`, defaulting to parent mode unless argv[1] is `--exec`; `startGatePollInterval = 5ms` (dify-agent-runtime/cmd/runner/main.go:1322). Parent mode strips `TMUX,SHELLCTL_STATE_DIR,SHELLCTL_RUNTIME_DIR,SHELLCTL_TMUX_SOCKET,SHELLCTL_RUNNER,SHELLCTL_AUTH_TOKEN` from the inherited env, merges `.job-env.json`, and forces `TMPDIR=TMP=TEMP=<cwd>` (dify-agent-runtime/cmd/runner/main.go:1361). It re-execs itself adding `--landlock` only when `PathIsolationEnabled()`, forwarding SIGINT/SIGTERM/SIGHUP to the child (dify-agent-runtime/cmd/runner/main.go:1390). Both modes publish `runner-exit-code` and `runner-ended-at` (`2006-01-02T15:04:05Z`) via atomic temp-file + rename (dify-agent-runtime/cmd/runner/main.go:1430).

`runStdio` gives the child `/dev/null` stdin, pipes stdout→`output.log` and stderr→`stderr.log` (both `0600`), and does not return until both drains reach EOF — descendants holding a write end keep the runner alive, and exit artifacts stay invisible until then (dify-agent-runtime/cmd/runner/main.go:1443). `commandExitCode` returns the child status, or `125` for infrastructure failures (dify-agent-runtime/cmd/runner/main.go:1552). Child mode chdirs, picks argv by shebang (`#!` → exec directly after `chmod 0755`, else `sh <script>`), resolves the binary via `LookPath` before sandboxing, applies `landlock.Restrict(ConfigFromEnv(home, cwd, jobDir))` best-effort (warn to stderr, continue unisolated), then `syscall.Exec` (dify-agent-runtime/cmd/runner/main.go:1564).

## PTY sanitizer
`PtySanitizer` (`Feed`/`Flush`) strips CSI (`ESC [` … `@`–`~`) and OSC (`ESC ]` … `BEL` or `ESC \`) sequences, collapses `CR`-without-`LF` progress overwrites keeping only the final line, passes `CRLF` through as `LF`, and replaces invalid bytes with U+FFFD (dify-agent-runtime/internal/sanitize/sanitize.go:6375). `Run(readyFile, stdin, stdout)` touches the ready file first, then streams 64 KiB chunks stdin→stdout with flush per chunk (dify-agent-runtime/internal/sanitize/sanitize.go:6489). The binary is a stdin→stdout filter: `sanitize.Run(*readyFile, os.Stdin, os.Stdout)` with a single `--ready-file` flag (dify-agent-runtime/cmd/sanitize-pty/main.go:2049).

## Landlock isolation and env vars
`Config{Home, Cwd, JobDir, RWPaths, ROPaths, RWDevPaths}`; defaults: `DefaultRWPaths = []`, `DefaultROPaths = [/usr /bin /sbin /lib /lib64 /etc /proc /opt/dify-agent-tools /opt/homebrew /snap]`, `DefaultRWDevPaths = [/dev/null /dev/zero /dev/urandom /dev/random /dev/tty]` (dify-agent-runtime/internal/landlock/config.go:5868). `ConfigFromEnv` replaces each list wholesale when its env var is set, even to empty (dify-agent-runtime/internal/landlock/config.go:5924). Rules: `RWDirs(home[, cwd])`, `RODirs(existing RO + jobDir)`, `RWFiles(existing dev files)`, filtering to paths that exist via `os.Stat` (dify-agent-runtime/internal/landlock/landlock_linux.go:5975). Non-Linux builds return `ErrNotSupported` (dify-agent-runtime/internal/landlock/landlock_stub.go:6028).

| Env var | Meaning | Default |
|---|---|---|
| `SHELLCTL_ENABLE_PATH_ISOLATION` | master switch; unset ⇒ enabled, only `"true"` enables when set | enabled |
| `SHELLCTL_LANDLOCK_RW_PATHS` | override extra RW dirs (comma-separated) | none |
| `SHELLCTL_LANDLOCK_RO_PATHS` | override RO+exec dirs | `/usr,/bin,…` above |
| `SHELLCTL_LANDLOCK_RW_DEV_PATHS` | override RW device files | `/dev/null,…` above |
| `DIFY_AGENT_STUB_API_BASE_URL` / `DIFY_AGENT_STUB_AUTH_JWE` | Agent Stub endpoint + per-request JWE | required |
| `SHELLCTL_AUTH_TOKEN` | shellctl bearer token | empty |
| `SHELLCTL_SNAPSHOT_TIMEOUT` | snapshot I/O deadline (Go duration) | `45s` |

(dify-agent-runtime/internal/envvar/envvar.go:5745). `jobmode.Parse("")` returns `pty` for backward compatibility; anything other than `pty|stdio` errors (dify-agent-runtime/internal/jobmode/mode.go:5807).

## Home snapshots
`SaveRequest{Excludes []string}` with `maxSaveRequestBytes = 64<<10`; empty body ⇒ nil excludes (dify-agent-runtime/internal/server/snapshot.go:9525). Both handlers take a `sync.Mutex` gate via `TryLock`, else `409 snapshot_busy`; save sets a write deadline + context timeout of `SnapshotTimeout`, streams `application/octet-stream` with `Trailer: X-Snapshot-Status, X-Snapshot-Sha256, X-Snapshot-Bytes`, and on mid-stream failure after bytes were written aborts the connection so the missing `ok` trailer signals failure (dify-agent-runtime/internal/server/snapshot.go:9570). Restore sets a read deadline, calls `snapshot.RestoreHome`, mapping `ErrMalformed`→`400 archive_malformed` and other errors→`500 restore_failed`, returning `{"entries": N, "bytes_written": M}` (dify-agent-runtime/internal/server/snapshot.go:9616). `Excluder` always drops `RuntimeStateDir = ".local/share/shellctl"` before consulting caller gitignore patterns, so no `!` negation can re-include runtime state (dify-agent-runtime/internal/snapshot/excluder.go:10665).

## dify-agent CLI and Agent Stub client
`StubClient` splits control-plane (`Connect`, `CreateFileUploadURL`, `CreateToolFileUploadURL`, `CreateFileDownloadURL`, `GetConfigManifest`, `CreateConfigDownloadURL`, `PushConfig`, `PatchConfigEnv`, `PutConfigNote`) from data-plane (`UploadFileToURL`, `DownloadFromURL` over signed URLs) (dify-agent-runtime/internal/agentcli/client.go:2776). HTTP mapping: `POST /connections` with `{"argv","metadata"}`; `POST /files/upload-request[?expose_expiration=true]`; `POST /files/download-request` with `{"file":{"transfer_method",…},"for_frontend"}` or `{"config":{"kind","name"}}`; `GET /config/manifest`; `POST /config/push`; `PATCH /config/env {"env_text"}`; `PUT /config/note {"note"}` (dify-agent-runtime/internal/agentcli/client_http.go:2831).

`Environment{URL, AuthJWE}` is read from `DIFY_AGENT_STUB_API_BASE_URL` + `DIFY_AGENT_STUB_AUTH_JWE`; `ParseEndpoint` requires `http|https`, no query/fragment/userinfo, and path empty or `/agent-stub` (normalized to `<scheme>://<host>/agent-stub`) (dify-agent-runtime/internal/agentcli/env.go:4056). `RunConnect(env, argv, jsonOutput)` prints `connected <id>` or the JSON `{"connection_id","status"}` (dify-agent-runtime/internal/agentcli/connect.go:3940). Config pulls default to `./.dify_conf/skills|files`, fan out with concurrency limit `4` (`configPullConcurrencyLimit`), preserve input order in `--json` output; skills require a `SKILL.md` on push and are zipped excluding `.git,__pycache__,.pytest_cache,.mypy_cache,.ruff_cache,.venv,node_modules,.DS_Store` while refusing symlinks; zips extract with path-traversal checks (dify-agent-runtime/internal/agentcli/config.go:3040). `uploadConfigFile` mints a tool-file URL, uploads, and returns `{"kind":"tool_file","id"}` for the `POST /config/push` payload; deletes send `file_ref: null` (dify-agent-runtime/internal/agentcli/config.go:3393).

The cobra surface is `dify-agent [connect|file|config]` with `file upload|download|public-url` and `config manifest|skills|files|env|note` (+ hidden singular `config skill|file pull` aliases); `connect` argv is forwarded verbatim (bypassing flag parsing except `--help`), bare unknown words become implicit `connect`, and root `--help` renders when the stub env is missing (dify-agent-runtime/cmd/dify-agent-cli/main.go:6695). `dumpCLIHelp` maps each space-joined path (e.g. `"config note push"`) to its verbatim `--help` output, keys sorted by `json.MarshalIndent`; drift from the checked-in `dify-agent/src/dify_agent/layers/_agent_cli_help.json` fails tests (dify-agent-runtime/cmd/dify-agent-cli/dumphelp.go:6542).

## Build, Docker, E2B
`make build` produces `bin/shellctl, bin/shellctl-sanitize-pty, bin/shellctl-runner-exit, bin/shellctl-runner, bin/dify-agent` then regenerates the CLI help JSON; `make test` = `golangci-lint run ./...` + `go test ./...`; `make integration[-up,-test,-down]` boots isolated + `SHELLCTL_ENABLE_PATH_ISOLATION=false` containers on random ports, polling `/healthz`, driving `go test -tags=integration ./tests/...` (dify-agent-runtime/Makefile:13). The Dockerfile builds all five binaries `CGO_ENABLED=0` (pure-Go `modernc.org/sqlite`, no CGO), then layers dev tools + Node/pnpm + uv over `python:3.12-slim-bookworm`, creating user `dify` owning `/home/dify` and `/workspace`, exposing `5004` under `tini -g` (dify-agent-runtime/docker/Dockerfile:2164). `sync-e2b-template.sh` defaults: template `dify-agent-local-sandbox`, repo `langgenius/dify-agent-local-sandbox`, platform `linux/amd64`, CLI `2.13.3`, wait `600s`/poll `10s`, `2` vCPU / `1024` MiB, start `SHELLCTL_ENABLE_PATH_ISOLATION=false shellctl serve --listen 0.0.0.0:5004`, ready `curl -fsS http://localhost:5004/healthz`; it resolves the tag to a platform digest, verifies `org.opencontainers.image.revision == <source SHA>`, and builds a 3-line `FROM … / USER dify / WORKDIR /home/dify` Dockerfile for `e2b template create` (dify-agent-runtime/docker/sync-e2b-template.sh:2251). Module: `github.com/langgenius/dify/dify-agent-runtime`, `go 1.26`, direct deps `klauspost/compress, landlock-lsm/go-landlock, spf13/cobra, modernc.org/sqlite` (dify-agent-runtime/go.mod:2505).

**Covers:** dify-agent-runtime/Makefile, README.md, benchmarks/e2e_test.go, cmd/dify-agent-cli/{dumphelp.go, main.go}, cmd/runner/main.go, cmd/runner-exit/main.go, cmd/sanitize-pty/main.go, cmd/shellctl/main.go, docker/{Dockerfile, sync-e2b-template.sh}, go.mod/go.sum, internal/agentcli/{archive.go, client.go, client_http.go, config.go, connect.go, env.go, file.go, httpclient.go}, internal/{cmdutil/cmdutil.go, envvar/envvar.go, jobmode/mode.go, landlock/config.go, landlock_linux.go, landlock_stub.go, runner_exit/runner_exit.go, sanitize/sanitize.go}, internal/server/{api.go, config.go, db.go, errors.go, output.go, runtime.go, service.go, snapshot.go, tmux.go, types.go}, internal/snapshot/{excluder.go, save.go, restore.go, gitignore/*}, packaging_test.go, tests/acceptance_test.go
