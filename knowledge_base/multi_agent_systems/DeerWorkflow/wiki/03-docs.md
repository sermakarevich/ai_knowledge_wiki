> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs
**In one sentence:** `docs/` is the execution-model documentation for Deer Workflow, pairing a step-by-step getting-started guide with a bilingual API reference for workflow modules, agents, flow, logging, and events.
## Key points
- `docs/` holds 4 source files: `docs/api.md`, `docs/api.zh-CN.md`, `docs/index.md`, `docs/index.zh-CN.md` (chunk header: docs:6).
- Public APIs are importable from the package root and from focused subpaths (`agents`, `flow`, `events`, `logging`, `runner`) (docs/api.md:18-47).
- A runnable Workflow module uses explicit ESM imports and exports its Handler as `default` or named `run`, with an optional statically-readable `meta` export validated at load and emitted as `workflow:meta` (docs/api.md:49-80).
- The Handler signature is `WorkflowHandler<TArgs, TOutput> = (args: TArgs, context: Readonly<WorkflowExecutionContext<TArgs>>) => TOutput | PromiseLike<TOutput>`, where `args` is caller input and `context` exposes Runner, lifecycle, phase, event, and logging facilities (docs/api.md:82-98).
- `agent()` runs a complete Codex CLI Agent Loop via the shared `defaultAgent`, returning text without `schema` and parsing the structured final response with one; `AgentOptions.schema` constrains only the final response, never reduces the loop to a single completion, and failures reject rather than returning `null` (docs/api.md:109-160).
- `parallel()` starts all lazy tasks immediately with no documented concurrency limit and maps a throw/rejection to `null` without cancelling siblings; `pipeline()` advances each item independently through ordered stages, skipping remaining stages as `null` on failure (docs/api.md:348-405).
- The getting-started guide builds a topic-report Workflow (`Research` → `Draft`) using `agent()` + `parallel()` + `pipeline()` + `phase()` + `log()` + `meta`, then runs it via `deer-workflow run --input/--input-file/stdin`, interactive TUI, or `--print` event mode, and from TypeScript via `WorkflowRunner` (docs/index.md:1-60).
---
## API reference (`docs/api.md`, `docs/api.zh-CN.md`)
English reference is `docs/api.md` (722 lines); Chinese mirror is `docs/api.zh-CN.md` (677 lines) (chunk: docs:6, docs:420). Both open with the same import contract:
```typescript
import {
  agent,
  log,
  parallel,
  phase,
  pipeline,
  workflow,
  WorkflowEventEmitter,
  WorkflowRunner,
} from "@deerwork-ai/deer-workflow";
```
(docs/api.md:21-32), with equivalents `deer-workflow/agents`, `/flow`, `/events`, `/logging`, `/runner` (docs/api.md:34-47).
### Workflow module contract
`A runnable Workflow module uses explicit ESM imports and exports its Handler as either default or a named run export.` (docs/api.md:49-52). `meta` shape (docs/api.md:58-65):
```typescript
export const meta = {
  name: "workflow-name",
  description: "One-line description.",
  phases: [{ title: "Plan" }, { title: "Execute" }],
  exampleArgs: { topic: "A realistic example topic" },
};
```
Rules: `name` stable kebab-case; `description` one-line; `phases` ordered `{ title }` matching `phase()` calls; `exampleArgs` optional JSON-safe matching `args` properties (docs/api.md:67-72). `Keep meta statically readable: use only literal values, arrays, and objects. Do not use variables, function calls, spreads, computed properties, or template literals.` (docs/api.md:74-76). Runtime validates present `meta` after load and emits `workflow:meta` before the Handler; names kebab-case, descriptions non-empty one-line, phase titles non-empty unique; still optional (docs/api.md:76-80).
Handler and context (docs/api.md:84-98):
```typescript
type WorkflowHandler<TArgs, TOutput> = (
  args: TArgs,
  context: Readonly<WorkflowExecutionContext<TArgs>>,
) => TOutput | PromiseLike<TOutput>;
```
`args is the caller-provided input and should be the first Handler parameter.` When the CLI provides no input it is `undefined` (docs/api.md:91-93). `context exposes the current execution context, including the Runner, lifecycle, phase, event, and logging facilities.` (docs/api.md:95-98). `Workflow APIs are imported explicitly ... The CLI does not inject agent, parallel, pipeline, phase, workflow, or log as globals.` The Runner establishes async context before the Handler (docs/api.md:99-105).
### Agents
```typescript
function agent<TOutput = string>(
  prompt: string,
  options?: AgentOptions,
): Promise<TOutput>;
```
(docs/api.md:111-116). `Runs a complete Codex CLI Agent Loop through the default CodexAgent.` (docs/api.md:118-120).
| Parameter / type | Verbatim contract | Source |
|---|---|---|
| `prompt: string` | first argument of `agent()` and `Agent.run()` | docs/api.md:111-116 |
| `options?: AgentOptions` | `cwd`, `model`, `schema`, `sandbox`, `additionalWritableDirectories`, `env`, `signal` | docs/api.md:146-156 |
| `sandbox` | `"read-only" \| "workspace-write" \| "danger-full-access"` | docs/api.md:150 |
| `defaultAgent: CodexAgent` | `The shared CodexAgent instance used by the exported agent() function.` | docs/api.md:162-168 |
| `Agent` interface | `run<TOutput = string>(prompt: string, options?: AgentOptions): Promise<TOutput>` — vendor-neutral contract for another runtime | docs/api.md:170-181 |
`CodexAgent implements Agent` with `constructor(config?: CodexAgentConfig)` and `run()` (docs/api.md:183-194); non-interactive `codex exec`, prompts over stdin, ephemeral sessions, temp schema/result files removed after each call (docs/api.md:196-198). `CodexAgentConfig` fields: `command`, `commandArgs`, `cwd`, `model`, `sandbox`, `ephemeral`, `skipGitRepositoryCheck`, `extraArgs`, `env` (docs/api.md:200-212). Failures/invalid schema responses throw `CodexAgentError` with `exitCode`, `stdout`, `stderr`; unresolvable executable throws `CodexCliNotFoundError` before temp files/process, with npm install, login/version checks, and Codex Desktop separation note (docs/api.md:213-221).
`ClaudeAgent implements Agent` backed by non-interactive `claude --print`; stdin prompts, `--output-format json` parsing, ephemeral via `--no-session-persistence` (docs/api.md:223-239). `ClaudeAgentConfig`: `command`, `commandArgs`, `cwd`, `model`, `sandbox`, `ephemeral`, `extraArgs`, `env` (docs/api.md:250-261). Sandbox mapping: `read-only` → `--permission-mode plan`, `workspace-write` → `--permission-mode acceptEdits`, `danger-full-access` → `--dangerously-skip-permissions`; `schema` via `--json-schema`, preferring `structured_output`, falling back to parsing `result` as JSON (docs/api.md:263-268). Errors: `ClaudeAgentError` (with `exitCode`/`stdout`/`stderr`), `ClaudeCliNotFoundError` with npm install + login check (docs/api.md:270-275).
`PiAgent implements Agent` targeting Pi Coding Agent 0.84.1; text calls via ephemeral `pi --print` over stdin; schema calls via `pi --mode json` plus a unique per-run extension registering a terminating final-response tool with the supplied JSON Schema, returning `tool_execution_end` details only (docs/api.md:277-295). `PiAgentConfig`: `command`, `commandArgs`, `cwd`, `model`, `sandbox`, `ephemeral`, `extraArgs`, `env` (docs/api.md:306-317). Conservative sandbox mapping since Pi 0.84.1 has no OS sandbox (docs/api.md:319-328): `read-only` enables only `read`, `grep`, `find`, `ls`; `workspace-write` adds `edit`/`write` with a path guard for `cwd` + `additionalWritableDirectories` and no bash; `danger-full-access` uses normal host-process capabilities; omitted `sandbox` keeps normal host behavior. Constrained modes disable discovered extensions/unapproved resources; symlink/traversal escapes rejected by canonical path checks; unrestricted execution needs an external container/VM (docs/api.md:330-334). `extraArgs` output/session/extension/trust/tool-control flags are reserved and rejected (docs/api.md:336-338). `PiAgentError` on process failure/invalid JSONL/missing results; `PiCliNotFoundError` before temp files with Pi 0.84.1 install/auth steps; per-run extensions/policy files removed after success/failure/abort (docs/api.md:340-344).
### Flow, logging, events, runner (documented via Chinese mirror; English file truncated)
`parallel()` signature (docs/api.zh-CN.md:749-752):
```typescript
function parallel<const TTasks extends readonly ParallelTask[]>(
  tasks: TTasks,
): Promise<ParallelResults<TTasks>>;
```
Starts all lazy tasks at once, waits for settle, preserves input order; throw/rejection → `null` without cancelling siblings; no documented concurrency/item-count limit (docs/api.zh-CN.md:754-757).
`pipeline()` (docs/api.zh-CN.md:769-774):
```typescript
function pipeline<TOriginal>(
  items: readonly TOriginal[],
  ...stages: Array<PipelineStage<unknown, TOriginal, unknown>>
): Promise<Array<unknown | null>>;
```
Each input advances independently without a global barrier (docs/api.zh-CN.md:776-778); stage type `(value, original, index) => TNext | PromiseLike<TNext>`, first stage `value` is the original item (docs/api.zh-CN.md:790-798); one item's failure skips its remaining stages as `null`, others continue; inference covers up to five stages (docs/api.zh-CN.md:798-800).
`phase(title: string): void` sets the active phase; transition emits `workflow:phase:end` then `workflow:phase:start`; outside a Workflow throws `PhaseContextError`; set before `parallel()`/`pipeline()` since concurrent branches racing on shared phase is a race (docs/api.zh-CN.md:802-811). `getCurrentPhase(): string | undefined` returns the name, `undefined` outside a Workflow or before `phase()` (docs/api.zh-CN.md:813-819).
`workflow<TOutput, TArgs>(target: string | { scriptPath: string }, args?: TArgs): Promise<TOutput>` loads and runs a module exporting `default` or `run()`; host depth `0`, nesting resolved relative to parent file, max one nesting level; bad module/entry throws `WorkflowLoadError`, over-nesting throws `WorkflowNestingError`, missing input gives `args === undefined` (docs/api.zh-CN.md:821-843). `getWorkflowContext<TArgs>(): WorkflowExecutionContext<TArgs> | undefined` exposes `{ id, parentId?, depth, scriptPath, args, phase? }` (docs/api.zh-CN.md:845-863).
`log(message: string): void` sends a progress message, default stderr, converted to a `log` event under `WorkflowRunner.run()`; Markdown allowed, JSONL consumers get raw Markdown, TUI renders headings/emphasis/inline code/links/quotes/lists/fences (docs/api.zh-CN.md:867-876). `withLogSink<TOutput>(sink, callback): TOutput` temporarily installs a sink isolated per nested/concurrent chain via `AsyncLocalStorage`, restoring afterward (docs/api.zh-CN.md:878-889).
Event protocol `WorkflowEventType = "workflow:start" | "workflow:meta" | "workflow:end" | "workflow:error" | "workflow:phase:start" | "workflow:phase:end" | "log"` (docs/api.zh-CN.md:893-903); every event carries `WorkflowEventContext { workflowId, parentWorkflowId?, depth, scriptPath }` plus envelope `{ sequence, timestamp }` (docs/api.zh-CN.md:905-919); per-event table: `start` none, `meta` → `meta`, `end` → `durationMs`, `error` → `durationMs` + `error`, `phase:start` → `phase`, `phase:end` → `phase` + `durationMs`, `log` → `message` + optional `phase` (docs/api.zh-CN.md:921-931); error serializes as `{ name, message, stack? }` (docs/api.zh-CN.md:933-941). `WorkflowEventEmitter { on/off/emit/clear/listenerCount }` is synchronous and typed; `emit()` auto-adds increasing `sequence` and ISO-8601 `timestamp`; listeners run in subscription order (docs/api.zh-CN.md:943-956). `createJsonEventWriter(logWriter?)` begins at the truncation point (docs/api.zh-CN.md:958-964).
## Getting-started guide (`docs/index.md`, `docs/index.zh-CN.md`)
English guide `docs/index.md` (378 lines); Chinese mirror `docs/index.zh-CN.md` (355 lines) (chunk: docs:967, docs:1337). Promise: `This guide takes you from a natural-language orchestration request to a runnable, observable TypeScript Workflow.` (docs/index.md:1-2).
Example Workflow will: (1) research topics concurrently; (2) advance each success through drafting/editing; (3) expose progress as named phases + Markdown logs; (4) return completed sections tolerating partial failure (docs/index.md:16-22). Core-primitive table (docs/index.md:24-31):
| API | Role |
|---|---|
| `agent()` | Run a complete tool-using Agent Loop. |
| `parallel()` | Start independent lazy tasks together and preserve input order. |
| `pipeline()` | Let each item advance independently through ordered stages. |
| `phase()` | Mark the active observable phase of the Workflow. |
| `log()` | Emit Markdown progress to stderr or the active event stream. |
| `meta` | Declare the Workflow identity, phase plan, and runnable example input. |
Model: `A Workflow is an ordinary TypeScript module with a default or named run export. TypeScript owns the deterministic decisions ... Coding Agents handle work that requires language understanding, judgment, or tools.` (docs/index.md:34-40). APIs are explicit ESM imports; Runner establishes async context for lifecycle/phase/event/logging, never injects `globalThis` or destructured Handler args (docs/index.md:42-45).
Install: Bun + Codex CLI (`npm install -g @openai/codex`, `codex login`, `codex --version`; Desktop ≠ CLI), then `bun install --global @deerwork-ai/deer-workflow` (docs/index.md:47-66); bare `bun install` does not install the global CLI (docs/index.md:68-70). Alternatives: Claude Code CLI + `create --agent claude`; Pi 0.84.1 (`npm install -g --ignore-scripts @earendil-works/pi-coding-agent@0.84.1`, `pi auth check`) + `create --agent pi` (docs/index.md:72-82).
`create` asks the selected agent to apply `the bundled workflow-creator Skill` with the user prompt appended; runs read-only; resolves the Skill from the installed package; writes source to stdout without executing (docs/index.md:94-102). `deer-workflow skill install` copies `workflow-creator` into existing `~/.agents/skills` and `~/.claude/skills`, reporting installed/skipped; Pi 0.84.1 discovers shared `~/.agents/skills` so needs no duplicate (docs/index.md:104-113).
Generated `topic-report` module imports `{ agent, log, parallel, phase, pipeline }`, declares literal `meta { name, description, phases: [{title:"Research"},{title:"Draft"}], exampleArgs }`, runs `phase("Research")` → `parallel(topics.map(topic => () => agent(...)))` → filter non-null → `phase("Draft")` → `pipeline(completed, draft-agent, edit-agent)` → filter, `log`, join (docs/index.md:119-174). Metadata rules: pure JSON-safe literal, kebab-case `name`, one-line `description`, ordered unique `phases` exactly matching `phase()`, runnable `exampleArgs` matching `args` reads; Runner validates and emits `workflow:meta`; TUI uses phases, `create` uses `exampleArgs` for the next command (docs/index.md:176-189). Failure semantics: `parallel()` every task immediately, settle, order preserved, throw/rejection → `null`; `pipeline()` per-item independence, failure → `null` skipping rest; neither retries/queues/fails-fast/limits-concurrency; callers filter nullables (docs/index.md:191-203). Phases are whole-Workflow shared state: set before `parallel()`/`pipeline()`, never change from concurrent branches, repeat title is no-op, new title ends previous, completion ends active (docs/index.md:205-210).
Run: `deer-workflow run ./workflow.ts --input '{"topics":["Agent Skills","Dynamic Workflows"]}'`; also `--input-file` or non-empty stdin; `--input` + `--input-file` cannot combine; explicit options beat stdin (docs/index.md:212-223). Interactive stderr shows name/path/cwd/phases/rendered logs in a live TUI with final result on stdout; redirected stderr disables TUI and emits JSON Lines events there (docs/index.md:226-232). `--print`/`-p` for servers/CI/queues/pipelines/collectors disables TUI, one compact event per stdout line, stderr for diagnostics, suppresses separate final result; events `workflow:start/meta/phase:start/phase:end/log/end/error`; args/results excluded by default to avoid leaking large/sensitive values (docs/index.md:234-258). From TypeScript: `new WorkflowRunner()` + `runner.run<string>("./workflow.ts", {...})` + `runner.dispose()`; standalone Runner writes one JSON event per stdout line, reusable concurrently with isolated async contexts sharing one monotonic sequence (docs/index.md:260-281). Agent choice: `create --agent codex|claude|pi` defaults Codex and selects only the generator harness; module-level `agent()` default stays Codex; direct `new ClaudeAgent({model:"sonnet"})` / `new PiAgent({model:"anthropic/claude-sonnet-4"})` + `run(prompt,{sandbox:"read-only"})`; Pi `read-only` non-mutating allowlist, `workspace-write` guarded edit/write scoped to `cwd`/`additionalWritableDirectories` without bash, `danger-full-access` = Pi process permissions (docs/index.md:287-326). All three adapters share vendor-neutral `Agent`; schema calls constrain/parse the final response without collapsing the loop to one completion (docs/index.md:328-330). Continue via Deep Research, Blog Writer, API reference, and `workflow-creator/SKILL.md` (docs/index.md:332-342). Dev setup `git clone ... / cd deer-workflow / bun install` and `bun run check`; command table (`dev`, `lint`, `lint:fix`, `format`, `format:check`, `lint:staged`, `prepare`, `bun test`, `typecheck`, `check`) begins at the truncation point (docs/index.md:344-364).
Truncated sources (contents beyond the cut not claimed): `docs/api.md` cuts mid-`phase()` at ~line 409 of 722 with ~10424 further characters withheld; `docs/api.zh-CN.md` cuts mid-`createJsonEventWriter()` at ~line 536 of 677 with ~3940 characters withheld; `docs/index.md` cuts mid command-table row `bun run dev -- <args>` at ~line 333 of 378 with ~1005 characters withheld (chunk: docs:407-419, docs:958-965, docs:1329-1335).
**Covers:** `docs/api.md` (public imports, workflow contract, agents, partial flow); `docs/api.zh-CN.md` (same contract in Chinese plus flow/logging/events/runner details); `docs/index.md` (getting-started model, install, create, generated module, run modes, TS use, agent choice, dev commands); `docs/index.zh-CN.md` (Chinese mirror of the guide)
