> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Codeexecutor and Docs
**In one sentence:** `codeexecutor/` defines the `CodeExecutor` front-door API plus workspace, CodeAct, and local/container/E2E-Jupyter/sandbox backends for running model-generated code, and `docs/` holds the MkDocs user guides (English + Chinese) documenting it.
## Key points
- `CodeExecutor` exposes `ExecuteCode(ctx, CodeExecutionInput) (CodeExecutionResult, error)` plus `CodeBlockDelimiter()`, with `CodeExecutionInput{CodeBlocks, ExecutionID}` and `CodeExecutionResult{Output, OutputFiles}` (`codeexecutor/codeexecutor.go:27`).
- `codeact.Gateway` is the host-side capability allowlist: `NewGateway(tools ...tool.CallableTool)` rejects nil/unnamed/duplicate tools and compiles input/output JSON schemas, and `Call` validates args, invokes one tool, then validates/serializes the result (`codeexecutor/codeact/gateway.go:41`).
- `codeact.Runtime` (`ExecuteCodeAct(ctx, Request, ToolCallHandler) (Result, error)`) has `LocalRunner` (dev-only local Python), `SandboxRunner` (OS-sandboxed Python), and custom remote/container runtimes; `Execute` validates runtime/handler/code before dispatch (`codeexecutor/codeact/types.go:73`).
- `Workspace`/`WorkspaceHandle` separate logical workspace identity (`ID`, `Path`) from physical instance identity (`WorkspaceInstanceID`), with `ErrWorkspaceStale`/`ErrWorkspaceRetryUnsafe`/`ErrPartialOutputCommit` and `IsWorkspaceRetrySafe` governing invalidation vs replay (`codeexecutor/workspace.go:189`).
- `WorkspaceRegistry.Acquire/AcquireHandle` coalesces concurrent creates per id and `Invalidate(handle)` evicts only the exact token-matching entry (`codeexecutor/registry.go:66`).
- The `sandbox` backend enforces OS isolation via `PermissionProfile` (`ReadOnlyProfile`, `WorkspaceWriteProfile`, `DangerFullAccessProfile`, `ExternalSandboxProfile`) plus path/network/shell-env policies and `Option` tuning (`codeexecutor/sandbox/profile.go:76`, `codeexecutor/sandbox/options.go:47`).
- Artifact bridging (`LoadArtifactHelper`, `SaveArtifactHelper`, `ParseArtifactRef`, `WithArtifactService/WithArtifactSession`) resolves `name@version` through context-attached `artifact.Service` (`codeexecutor/artifacts.go:30`).
- `docs/` ships parallel `docs/mkdocs/en/` and `docs/mkdocs/zh/` guides including `codeexecutor.md`, `blog/codeexecutor.md`, and `codeexecutor/sandbox/docs/` policy docs (`docs/mkdocs/en/codeexecutor.md`, `docs/mkdocs/zh/codeexecutor.md`).
---
## Core contract: `CodeExecutor`, blocks, results
```go
type CodeExecutor interface {
	ExecuteCode(context.Context, CodeExecutionInput) (CodeExecutionResult, error)
	CodeBlockDelimiter() CodeBlockDelimiter
}
type CodeExecutionInput struct {
	CodeBlocks  []CodeBlock `json:"code_blocks"`
	ExecutionID string      `json:"execution_id,omitempty"`
}
type CodeExecutionResult struct {
	Output      string `json:"output"`
	OutputFiles []File `json:"output_files,omitempty"`
}
type File struct {
	Name string `json:"name"`; Content string `json:"content,omitempty"`
	MIMEType string `json:"mime_type"`; SizeBytes int64 `json:"size_bytes,omitempty"`
	Truncated bool `json:"truncated,omitempty"`
}
type CodeBlock struct { Code string `json:"code"`; Language string `json:"language"` }
type CodeBlockDelimiter struct { Start string; End string }
```
(`codeexecutor/codeexecutor.go:27`). `ExtractCodeBlock(input, delimiter)` pulls fenced blocks with a `(?s)` start-delimiter/language-line/body/end-delimiter regexp and trims the language tag (`codeexecutor/codeexecutor.go:84`). `File.Content` is omitted when empty (`codeexecutor/codeexecutor_test.go:2553`). `IsTextMIME` returns true for `text/*`, `application/json`, and `*+json` after `mime.ParseMediaType` normalization (`codeexecutor/mime.go:16`).

## CodeAct: gateway, runtime types, stdio protocol
`Request{Code, Language}`, `Result{Value json.RawMessage, Stdout string}`, `ToolCall{ID, Name, Args}`, `ToolCallHandler{HandleToolCall}`, `Runtime{ExecuteCodeAct}` (`codeexecutor/codeact/types.go:48`). `Execute(ctx, runtime, handler, code)` rejects nil runtime/handler and empty code, then dispatches with `Language: "python"` (`codeexecutor/codeact/types.go:80`).

`Gateway` (`codeexecutor/codeact/gateway.go:41`):
```go
func NewGateway(tools ...tool.CallableTool) (*Gateway, error)
func (g *Gateway) Names() []string
func (g *Gateway) Call(ctx context.Context, name string, args json.RawMessage) (json.RawMessage, error)
func (g *Gateway) HandleToolCall(ctx context.Context, call ToolCall) (json.RawMessage, error)
```
Construction rejects nil tools (including typed nils via reflection), nil declarations, blank names, duplicates, uncompilable schemas, and external `$ref`s via `rejectExternalSchemaLoader` (`codeexecutor/codeact/gateway.go:54`). `Call` errors on nil gateway, non-allowlisted names (`tool %q is not allowlisted`), invalid input JSON/schema, tool errors, result-encode failures, and invalid output (`codeexecutor/codeact/gateway.go:113`). Package doc states CodeAct does not make Python safe by itself; the package owns the host-side capability boundary with Go-side schema validation (`codeexecutor/codeact/doc.go:8`).

Stdio runners share `executeStdio` over `protocolMessage{Type, ID, Name, Args, Code}` / `protocolResponse{Type, ID, Result, Error}` frames with `run` → `tool_call`* → `complete` sequencing, a 4 MiB scanner buffer, guest wait/kill timeouts (`completedGuestWaitTimeout = 2s`, `completedGuestKillWaitTimeout = 100ms`), and stderr diagnostics attachment (`codeexecutor/codeact/stdio.go:140`). `LocalRunner{Python string}` keeps positional-literal compatibility (`codeexecutor/codeact/compatibility_test.go:7`); `NewLocalRunner(LocalRunnerConfig)` adds advanced config:

| `LocalRunnerConfig` field | Effect |
|---|---|
| `Python string` | Interpreter; default `python3` |
| `Timeout time.Duration` | Bounds full execution incl. tool calls; zero relies on caller context |
| `MaxCodeBytes int` | Default 64 KiB; negative disables |
| `Env []string` | Approved guest env; shell/loader/preload vars still filtered |
| `WorkDir string` | Guest cwd; empty creates and removes a temp dir |

(`codeexecutor/codeact/stdio.go:84`). Only `""`/`python` languages are accepted (`validateLocalLanguage`) (`codeexecutor/codeact/stdio.go:208`).

Guest side (`codeexecutor/codeact/guest.py:1`): `send(v)` writes compact JSON to real stdout; `call_tool(name, **kwargs)` emits `{"type":"tool_call","id","name","args"}` and awaits a matching `tool_result` line; `main(code)` wraps code as `async def __codeact_main__`, execs it with only `call_tool`/`asyncio` in scope, captures stdout, and sends `{"type":"complete","args":result,"code":stdout}` (or `name: ExcType: msg` on failure).

`SandboxRunner` (`codeexecutor/codeact/sandbox.go:56`):
```go
type SandboxRunner struct { Python string; Timeout time.Duration; MaxCodeBytes int; runner *sandboxpython.Runner }
func NewSandboxRunner(opts ...sandbox.Option) *SandboxRunner
func (r *SandboxRunner) ExecuteCodeAct(ctx context.Context, req Request, handler ToolCallHandler) (Result, error)
```
Defaults use a fresh one-shot OS-sandboxed workspace; guest stderr is captured up to `sandboxGuestStderrLimit = 1 MiB` with `[stderr truncated]` marking (`codeexecutor/codeact/sandbox.go:22`). `Python == ""` resolves `python3` from the sandbox clean PATH; non-empty values resolve via host PATH (`docs/mkdocs/en/blog/codeexecutor.md` security section).

## Artifact helpers
```go
func LoadArtifactHelper(ctx context.Context, name string, version *int) ([]byte, string, int, error)
func SaveArtifactHelper(ctx context.Context, filename string, data []byte, mime string) (int, error)
func ParseArtifactRef(ref string) (string, *int, error)
func WithArtifactService(ctx context.Context, svc artifact.Service) context.Context
func ArtifactServiceFromContext(ctx context.Context) (artifact.Service, bool)
func WithArtifactSession(ctx context.Context, info artifact.SessionInfo) context.Context
```
(`codeexecutor/artifacts.go:30`). `version == nil` loads latest via max of `ListVersions`; empty mime defaults to `application/octet-stream`; missing service/artifacts error (`codeexecutor/artifacts.go:28`). `ParseArtifactRef` splits on the last `@` only when the suffix is all-decimal (`"item@123"` → `("item", 123)`; `"tail@"`, `"bad@v1"`, `"a@b@c"` stay whole; `"@123"` errors) (`codeexecutor/artifacts.go:76`).

## Workspace model, manifest, metadata, registry
`Workspace{ID, Path}` is logical and reusable across physical instances; `WorkspaceHandle{Workspace, InstanceID}` binds it to one backend instance plus one registry token (`codeexecutor/workspace.go:189`). `WorkspacePolicy{Isolated, Persist, MaxDiskBytes}`, `PutFile{Path, Content, Mode}`, `ResourceLimits{CPUPercent, MemoryMB, MaxPIDs}`, `RunProgramSpec{Cmd, Args, Env, CleanEnv, Cwd, Stdin, Timeout, Limits}`, `RunResult{Stdout, Stderr, ExitCode, Duration, TimedOut}` (`codeexecutor/workspace.go:281`). Span/attribute constants cover `workspace.create/cleanup/stage.files/stage.dir/run/collect/inline` (`codeexecutor/workspace.go:160`).

`InputSpec{From, To, Mode, Pin}` accepts `artifact://name[@version]`, `host://abs/path`, `workspace://rel/path`, `skill://name/rel/path`; `To` defaults to `WORK_DIR/inputs/<name>`; `Mode` is `link` or `copy` (`codeexecutor/manifest.go:23`). `OutputSpec{Globs, MaxFiles, MaxFileBytes, MaxTotalBytes, Save, NameTemplate, Inline}` accepts both `MaxFiles` and `max_files` keys with snake_case winning, and supports `**` globs; `FileRef{Name, MIMEType, Content, SavedAs, Version, SizeBytes, Truncated}` and `OutputManifest{Files, LimitsHit}` carry results (`codeexecutor/manifest.go:27`).

Workspace layout constants `DirSkills = "skills"`, `DirWork = "work"`, `DirRuns = "runs"`, `DirOut = "out"`, `MetaFileName = "metadata.json"`; runtime env keys `SKILLS_DIR`, `WORK_DIR`, `OUTPUT_DIR`, `RUN_DIR`, `SKILL_NAME` (`codeexecutor/metadata.go:22`). `EnsureLayout` creates the four dirs plus `metadata.json`; `LoadMetadata` returns defaults when missing; `SaveMetadata` writes atomically via unique `MetadataTempFileName()` temp + rename at mode `0600`; `DirDigest` hashes sorted `rel-path + NUL + bytes` entries with SHA-256; `WithWorkspaceMetadataLock` serializes per-root read-modify-write (`codeexecutor/metadata.go:76`).

Registry: `NewWorkspaceRegistry()`; `Acquire`/`AcquireHandle` coalesce first-time concurrent creates and revalidate `WorkspaceInstanceProvider.InstanceID` outside the lock; `Invalidate(handle)` deletes only on exact token match and never calls `Cleanup` (`codeexecutor/registry.go:58`).

Interactive sessions (`codeexecutor/interactive.go:18`): `InteractiveProgramSpec{RunProgramSpec; TTY bool}`, `ProgramPoll{Status, Output, Offset, NextOffset, ExitCode}`, `ProgramLog{Output, Offset, NextOffset}`, `ProgramSession{ID, Poll, Log, Write(data, newline), Kill(grace), Close}`, optional `ProgramStateProvider{State}` / `ProgramResultProvider{RunResult}`, `InteractiveProgramRunner{StartProgram}`. Status values `running`/`exited` (`codeexecutor/interactive.go:10`).

Env injection (`codeexecutor/env_provider.go:20`): `RunEnvProvider func(ctx) map[string]string`; `NewEnvInjectingEngine`/`NewEnvInjectingCodeExecutor` merge provider entries without overriding spec `Env` (fresh map, caller map never mutated), scrubbing provider entries via `envscrub` when `CleanEnv` is set.

## Backends: local, container, E2B, Jupyter, sandbox
- `local/` (headers: `local.go` 404 lines, `workspace_runtime.go`, `workspace_runtime_interactive.go`, `pty_unix.go`, `pty_windows.go`): local process backend with workspace runtime plus interactive sessions and workspace-inputs handling.
- `container/`: Docker backend (`codeexecutor/container/container.go:1`). Defaults: image `python:3.9-slim`, working dir `/`, `AutoRemove: true`, `Privileged: false`, `NetworkMode: "none"`, keep-alive `Cmd: ["tail","-f","/dev/null"]`, auto inputs on (`codeexecutor/container/container.go:73`). Options: `WithHost`, `WithDockerFilePath`, `WithHostConfig`, `WithContainerName`, `WithContainerConfig`, `WithBindMount(src, dest, mode)`, `WithAutoInputs` (`codeexecutor/container/container.go:155`). `ExecuteCode` maps `bash/sh` → `/bin/bash -c`, `python`/`""` → `python3 -c`, others to an `unsupported language` error; delimiter is `` ``` ``/`` ``` `` (`codeexecutor/container/container.go:219`). Also exposes `Engine()` (with `SupportsCleanEnv: true`), `CreateWorkspace`, `Cleanup`, `PutFiles`, `PutDirectory`, `RunProgram`, `Collect`, `ExecuteInline` via a cached `workspaceRuntime` (`codeexecutor/container/container.go:233`).
- `e2b/`: remote E2B backend (`e2b.go`, `workspace_runtime.go`, `envtoken.go`, vendored `internal/codeinterpreter/` and `internal/envdprocess/` clients with `spec/process.proto` + generated `process.pb.go`/`process.connect.go`).
- `jupyter/`: Jupyter server backend (`codeexecutor/jupyter/jupyter.go:1`). Options `WithIP`, `WithPort`, `WithToken`, `WithKernelName`, `WithLogFile`, `WithLogLevel` (`codeexecutor/jupyter/jupyter.go:28`).
- `sandbox/`: managed OS sandbox (`codeexecutor/sandbox/backend.go:1`, `executor.go`, `runner.go`, `runtime.go`, `fs.go`, `process.go`, `seccomp_linux.go`, `seatbelt_profile_macos.go`, `denial_diagnostics*.go`, `path_policy.go`, `shell_env_policy.go`, `network_policy.go`, `filesystem_policy.go`, `session_policy.go`, `errors.go`, `env.go`, `limited_buffer.go`, `manifest.go`).

Sandbox options (`codeexecutor/sandbox/options.go:47`):

| Option | Effect (defaults) |
|---|---|
| `WithBackend(BackendType)` | Select backend when non-empty |
| `WithPermissionProfile(PermissionProfile)` | Full profile (normalized) |
| `WithSessionPolicy(SessionPolicy)` | Lifecycle; default per-session persistence, serial runs |
| `WithShellEnvironmentPolicy(ShellEnvironmentPolicy)` | Inherit/overrides; default inherit-all |
| `WithWorkspaceRoot(root)` | Session dir; default `os.TempDir()/trpc-agent-go-sandbox` |
| `WithOutputMaxBytes(n)` | Per-stream cap when `> 0`; default 1 MiB |
| `WithDefaultTimeout(d)` | Used when spec timeout empty; default 30s |
| `WithDenialFilter(DenialFilter)` | User denial filtering (macOS collects) |
| `WithManifest(Manifest)` | Initial session manifest |

Profiles (`codeexecutor/sandbox/profile.go:76`): `ReadOnlyProfile()` (managed, read-only root, restricted net), `WorkspaceWriteProfile()` (adds writable workspace/work/home/tmp/runs/out/skills), `DangerFullAccessProfile()` (sandboxing disabled, network enabled), `ExternalSandboxProfile(network)` (outside system enforces). Chained grants: `WithNetworkPolicy`, `WithMacOSWeakerNetworkIsolation`, `WithMacOSUnixSocketPaths`, `WithReadPaths`, `WithWritePaths`, `WithNoAccessPaths`, `WithNoAccessGlobs`; per-command `AdditionalPermissions{ReadPaths, WritePaths, Network}` via `WithAdditionalPermissions(ctx, add)` (`codeexecutor/sandbox/profile.go:328`). Policy docs: `sandbox/docs/FILE_SYSTEM_POLICY.md`, `NETWORK_POLICY.md`, `MACOS_BACKEND.md`, `SHELL_ENVIRONMENT_POLICY.md`, `SANDBOX_DENIAL_DIAGNOSTICS.md`, `DEPLOYMENT_INSIDE_DOCKER.md`, `README.md`.

## Docs guides (`docs/`)
`docs/mkdocs.yml` (330 lines) drives parallel English (`docs/mkdocs/en/`) and Chinese (`docs/mkdocs/zh/`) guides covering every framework area (agent, model, tool, session, memory, knowledge, runner, team, plugin, prompt, evaluation, evolution, graph, event, observability, ecosystem, callbacks, a2a, dynamic-workflow, dify, openclaw-runtime, skill, taskrun, error-handling, session backends, vector stores). Code-execution docs: `docs/mkdocs/en/codeexecutor.md` (1127 lines), `docs/mkdocs/zh/codeexecutor.md` (1026 lines), `docs/mkdocs/en/blog/codeexecutor.md` (440 lines), `docs/mkdocs/zh/blog/codeexecutor.md` (446 lines). The visible blog body documents the CodeAct trust model (`LLM -> execute_tool_code -> Runtime -> guest call_tool -> Go Gateway -> trpc Tool`), `LocalRunner`-vs-`SandboxRunner` selection, `NewSandboxRunner()` one-shot clean-env defaults, `SandboxRunner.Timeout` semantics, `Python` resolution rules, and an HTTP-from-guest policy table (prefer host adapter tools; `LocalRunner` is not the security control), plus a `toolcode.NewTool(runtime, managedTools)` → `execute_tool_code` wiring example (`docs/mkdocs/en/blog/codeexecutor.md`).

Note on evidence: the chunk embeds ~157 `codeexecutor/` source files plus the full `docs/` tree but truncates long bodies with `... (truncated, N more characters)` markers. Truncated `codeexecutor/` files (claims above use only visible heads/bodies): `codeact/stdio_test.go`, `container/container.go`, `container/container_test.go`, `container/workspace_runtime.go`, `container/workspace_runtime_test.go`, `e2b/e2b.go`, `e2b/internal/codeinterpreter/integration_test.go`, `e2b/internal/codeinterpreter/sandbox_test.go`, `e2b/internal/envdprocess/client.go`, `e2b/internal/envdprocess/process_integration_test.go`, `e2b/internal/envdprocess/process_protocol_test.go`, `e2b/internal/envdprocess/process_test.go`, `e2b/internal/envdprocess/run_test.go`, `e2b/internal/envdprocess/spec/process.pb.go`, `e2b/internal/envdprocess/spec/processconnect/process.connect.go`, `e2b/workspace_process_test.go`, `e2b/workspace_runtime.go`, `e2b/workspace_runtime_test.go`, `jupyter/jupyter_client_test.go`, `jupyter/jupyter_test.go`, `local/local_test.go`, `local/workspace_runtime.go`, `local/workspace_runtime_interactive.go`, `local/workspace_runtime_interactive_test.go`, `local/workspace_runtime_test.go`, `registry_test.go`, `sandbox/backend_linux.go`, `sandbox/backend_linux_test.go`, `sandbox/backend_macos_test.go`, `sandbox/denial_diagnostics_macos.go`, `sandbox/denial_diagnostics_macos_test.go`, `sandbox/fs.go`, `sandbox/path_policy.go`, `sandbox/policy_test.go`, `sandbox/runtime_test.go`, `sandbox/seatbelt_profile_macos.go`, `sandbox/seccomp_linux.go`, `sandbox/seccomp_linux_test.go`, `workspace.go`, `workspace_init_test.go`, `workspaceio/workspace_io.go`, `workspaceio/workspace_io_test.go`; nearly all large `docs/mkdocs/{en,zh}/**` guides are likewise truncated.

**Covers:** `codeexecutor/` sandboxed execution and `docs/` guides
