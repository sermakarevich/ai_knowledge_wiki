# Technical Analysis: deerwork-ai/deer-workflow

**Repository:** https://github.com/deerwork-ai/deer-workflow
**Version analyzed:** unknown
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview / What Problem It Solves

Multi-agent coding runs fail in two directions: pure prompt orchestration hides control flow, inputs, retries, and failure handling inside an opaque conversation, while rigid pipeline frameworks force semantic work (research, drafting, review) into deterministic steps. Debugging, review, and reuse suffer in both cases.

deer-workflow is a Dynamic Workflow runtime that splits the two concerns: deterministic orchestration lives in reviewable TypeScript, and language understanding, judgment, and tool use happen inside node-scoped coding-agent loops (README.md:45, README.md:47-48). It is positioned as a pilot for DeerFlow 3.0, also known as DeerWork (README.md:24). The three design rules are code-owned planning, replaceable agents (Codex default; Claude Code and Pi built in; vendor-neutral public interface), and observable execution (phase-aware TUI for terminals, JSONL event stream for automation) (README.md:47-52). A bundled `workflow-creator` skill generates runnable TypeScript workflow modules from a natural-language description via `deer-workflow create` (README.md:65-67). The primary user is an agent-system builder who wants to author, run, and operate repeatable multi-step agent orchestrations from the CLI or from TypeScript.

## 2. High-Level Architecture

```
              natural-language request
                         │
                         ▼
            ┌────────────────────────┐
            │  deer-workflow create  │──► stdout: workflow.ts source
            │  src/cli/create.ts     │    (agent applies workflow-creator skill)
            └────────────────────────┘
                         │
                         ▼
            ┌────────────────────────┐
            │  deer-workflow run /   │
            │  WorkflowRunner.run()  │
            │  src/runner/           │
            └───────────┬────────────┘
                        │ loads module, validates meta
                        ▼
            ┌────────────────────────┐
            │  flow graph            │
            │  src/flow/             │──► phase() ─► parallel() ─► pipeline()
            │  workflow/phase/       │    agent() per node          │
            │  parallel/pipeline     │◄── WorkflowExecutionContext  │
            └───────────┬────────────┘    (AsyncLocalStorage)
                        │
        ┌───────────────┼───────────────┐
        ▼               ▼               ▼
 ┌────────────┐ ┌────────────┐ ┌────────────┐
 │ CodexAgent │ │ClaudeAgent │ │  PiAgent   │  CLI subprocesses over stdin
 │ codex exec │ │claude      │ │  pi        │  src/agents/
 └────────────┘ └────────────┘ └────────────┘
        │               │               │
        └───────────────┼───────────────┘
                        ▼
            ┌────────────────────────┐
            │  events + log sink     │──► stderr: TUI dashboard (TTY)
            │  src/events/           │    stderr: JSONL (redirected)
            │  src/logging/          │    stdout: JSONL (--print)
            └────────────────────────┘    stdout: final result (default)
```

Data-flow narrative (5 steps):

1. Generation: `deer-workflow create` resolves the prompt from argv or piped stdin (src/cli/create.ts:1608-1621), selects a generator harness (Codex default; `--agent claude|pi`), and runs it read-only with the bundled skill plus a `{source, exampleArgsJson}` schema; the emitted source goes to stdout and a copyable `run --input` hint to stderr (src/cli/create.ts:1432-1449, src/cli/create.ts:1559-1565).
2. Loading: `deer-workflow run` (or programmatic `WorkflowRunner.run`) resolves input (`--input` / `--input-file` / stdin JSON, else `undefined`), loads the target module, requires a `default` or `run` export, validates the optional `meta` literal, and freezes it (src/cli/run.ts:1757-1845, src/flow/workflow.ts:3190-3228).
3. Execution: the runner installs the event emitter and log sink into async-local state, then invokes the handler; `phase()` marks observable stages while `parallel()` fans out lazy thunks and `pipeline()` advances items through stages, and each node calls `agent()` for semantic work (src/runner/workflow-runner.ts:3581-3664, src/flow/context.ts:2537-2582).
4. Agent delegation: the selected `Agent.run(prompt, options)` spawns its CLI subprocess, streams the prompt over stdin, applies sandbox/model/schema/env/signal overrides per call, parses text or schema-constrained JSON from the result, and throws typed errors on failure (src/agents/codex-agent.ts:409-420, src/agents/claude-agent.ts:117-128, src/agents/pi-agent.ts:789-811).
5. Observation: every lifecycle transition and `log()` call becomes a sequenced, timestamped, frozen event delivered synchronously to subscribers; the CLI renders a live TUI on interactive stderr, JSONL on redirected stderr, or one-JSON-per-line on stdout under `--print`, while the handler return value goes to stdout in default mode (src/events/emitter.ts:2218-2276, src/cli/run.ts:1700-1717).

Persistent state: the runtime keeps no database and no cross-run store. All execution state (workflow context, phase, event emitter, log sink) lives in process-memory `AsyncLocalStorage` scoped to a single run and is discarded when the handler settles (src/flow/context.ts:2537-2582, src/events/context.ts:2166-2199, src/logging/context.ts:3397-3423). Durability is delegated to caller-written artifact files (Markdown, single-file HTML, JSON/CSV) produced with atomic exclusive-create plus numbered-sibling fallback (skills/workflow-creator/assets/workflow.ts:141-187, examples/deep-research/workflow.ts:344-373).

## 3. The Workflow Module

Representation: a Workflow is an ordinary ESM TypeScript module. It imports orchestration APIs explicitly (no globals), exports an `async` handler as `default` or named `run`, takes caller input as the first parameter conventionally named `args`, optionally takes the execution context second, and relies on `WorkflowRunner` to provide lifecycle, phase, event, and logging context through async-local state (skills/workflow-creator/SKILL.md:39-48, docs/api.md:99-105). An optional pure-literal `meta` export declares identity, phase plan, and runnable example input; the runner validates it after load and emits it as `workflow:meta` before the handler (docs/api.md:74-80).

Named kinds and types with locations:

- `WorkflowHandler<TArgs, TOutput> = (args, context: Readonly<WorkflowExecutionContext<TArgs>>) => TOutput | PromiseLike<TOutput>` (docs/api.md:84-98; skills/workflow-creator/references/api.md:10-24).
- `WorkflowExecutionContext { id, parentId?, depth, scriptPath, args, phase? }` (src/flow/types.ts:2928-2946; skills/workflow-creator/references/api.md:232-247).
- `WorkflowMeta { name, description, phases, exampleArgs? }` with kebab-case `name`, one-line `description`, non-empty unique trimmed phase titles, JSON-safe finite `exampleArgs` (src/flow/types.ts:2949-2959; src/flow/workflow.ts:3234-3356).
- `WorkflowTarget = string | { scriptPath }` (src/flow/types.ts:2964-2967).
- `WorkflowEventType = "workflow:start"|"workflow:meta"|"workflow:end"|"workflow:error"|"workflow:phase:start"|"workflow:phase:end"|"log"`; envelope adds `{ workflowId, parentWorkflowId?, depth, scriptPath }` plus `{ sequence, timestamp }` (src/events/types.ts:2370-2405; docs/api.zh-CN.md:893-931).
- `Agent` / `AgentFunction`: `run<TOutput = string>(prompt, options?: AgentOptions): Promise<TOutput>` (src/agents/types.ts:1124-1138).
- `AgentOptions { cwd?, model?, schema?, sandbox?, additionalWritableDirectories?, env?, signal? }` with `sandbox = "read-only"|"workspace-write"|"danger-full-access"` (src/agents/types.ts:1092-1119).
- `AgentSandbox` union above; sandbox has no `label`, `phase`, `isolation`, retry, or token-budget fields (skills/workflow-creator/references/api.md:109-140).

Key queries (lookup operations on the abstraction):

- Load and run a module: `workflow(target, args)` (src/flow/workflow.ts:3105-3163); nested paths resolve relative to the parent file; host depth is 0; deeper than one level throws `WorkflowNestingError` (`MAX_NESTED_WORKFLOW_DEPTH = 1`, src/flow/workflow.ts:3035).
- Read current phase: `getCurrentPhase(): string | undefined` (src/flow/phase.ts:2721-2723).
- Read execution context: `getWorkflowContext<TArgs>()` (docs/api.zh-CN.md:845-863; src/flow/context.ts:2537-2582).
- Subscribe to lifecycle: `runner.on(listener)` on `WorkflowRunner.events` (src/runner/workflow-runner.ts:3581-3664); `emitter.on/off/clear/listenerCount` (src/events/emitter.ts:2218-2276).

Verbatim snippet (loader contract, docs/api.md:49-52):

```typescript
// A runnable Workflow module uses explicit ESM imports and exports its
// Handler as either default or a named run export.
export const meta = {
  name: "workflow-name",
  description: "One-line description.",
  phases: [{ title: "Plan" }, { title: "Execute" }],
  exampleArgs: { topic: "A realistic example topic" },
};
```

(verbatim `meta` shape per docs/api.md:58-65; validation rules at src/flow/workflow.ts:3234-3356 require kebab-case name, one-line description, unique phase titles, JSON-safe `exampleArgs`.)

## 4. LLM / External Service Integration

Providers: no model API is called directly. All language work goes through three external coding-agent CLIs spawned as subprocesses: Codex CLI (default), Claude Code CLI, and Pi coding agent 0.84.1 (README.md:49-50, docs/api.md:196-344).

- Required calls: whichever harness executes `agent()` prompts. `create` always invokes exactly one generator harness (Codex unless `--agent claude|pi`); `run` invokes agent CLIs once per `agent()` call in the workflow graph. Prompts travel over stdin; results return as text or schema-constrained JSON (src/cli/create.ts:1441-1449, src/agents/codex-agent.ts:409-420, src/agents/claude-agent.ts:117-128, src/agents/pi-agent.ts:789-811).
- Optional calls: schema runs add per-runtime structured-output machinery (`--output-schema` temp file for Codex, `--json-schema` for Claude, temp extension registering `deer_workflow_final_response` for Pi); `workspace-write` adds a generated policy extension for Pi; none of these contact a separate service beyond the agent CLI itself (src/agents/codex-agent.ts:445-460, src/agents/claude-agent.ts:263-265, src/agents/pi-agent.ts:813-827).
- Authentication and environment: the wiki documents no API keys or model-endpoint env vars for the runtime. Auth is external to the repo via each CLI's own login (`codex login`, `claude auth login`, `pi auth check`; Desktop vs CLI installs are distinct) (docs/index.md:47-82, tests/agents/claude-agent.test.ts:131-146, tests/agents/codex-agent.test.ts:259-277, tests/agents/pi-agent.test.ts:470-486). Per-run `AgentOptions.env` merges into (or deletes from) the agent subprocess environment with per-run values winning over constructor config (src/agents/types.ts:1098-1119, AGENTS.md:191-201). CI publish uses `BUN_CONFIG_REGISTRY=https://npm.pkg.github.com` with `NPM_CONFIG_TOKEN=${{ secrets.GITHUB_TOKEN }}` (.github/workflows/publish-github-package.yml:35-40); `NO_COLOR` and `TERM=dumb` switch the TUI to passthrough mode (tests/tui/terminal-ui.test.ts:2276-2327).

## 5. The Create-Run-Observe Pipeline

1. `parse CLI argv` — `src/cli.ts:2101-2111`: reads `Bun.argv.slice(2)`, dispatches to exactly one of `create`, `run`, `skill`; unknown or missing command prints usage and exits 1.
2. `runCreateCommand` — `src/cli/create.ts:1490-1523`: resolves the generation prompt from argv or piped stdin (`src/cli/create.ts:1608-1621`); rejects empty prompt; selects `ClaudeAgent` / `PiAgent` / `new CodexAgent({ skipGitRepositoryCheck: true })` (`src/cli/create.ts:1432-1434`); asserts `skills/workflow-creator/SKILL.md` exists; opens a `TerminalUI().startTask()` spinner; calls the agent once with `{ cwd: process.cwd(), sandbox: "read-only", schema: workflowCreatorOutputSchema }` (`src/cli/create.ts:1441-1449`); unwraps one ```` ```ts ```` fence (`src/cli/create.ts:1634-1645`); writes source to stdout and a `deer-workflow run ./workflow.ts --input '<json>'` hint to stderr (`src/cli/create.ts:1559-1565`).
3. `parseRunArguments` — `src/cli/run.ts:1757-1815`: accepts one positional `scriptPath` plus `--print|-p`, `--input <json>`, `--input-file <path>`; `--input` and `--input-file` are mutually exclusive; non-empty stdin JSON is the fallback; otherwise input is `undefined` (`src/cli/types.ts:2075-2087`).
4. `runWorkflowCommand` — `src/cli/run.ts:1700-1720,1817-1886`: constructs `WorkflowRunner`, subscribes `runner.on((event) => task.handleEvent(event))` to a `TerminalUI().startWorkflowTask()` dashboard in interactive mode, awaits `WorkflowRunner.run(scriptPath, input)`, then prints strings raw / `JSON.stringify` for other values / nothing for `undefined`; `--print` mode routes compact JSON events to stdout and diagnostics to stderr instead.
5. `WorkflowRunner.run` — `src/runner/workflow-runner.ts:3581-3664`: rejects after `dispose()`; wraps execution in `runWithWorkflowEventEmitter` plus `withLogSink` so `log()` becomes a typed `log` event carrying the active phase (`src/runner/workflow-runner.ts:3619-3636`); installs `createJsonEventWriter` in the constructor so every event serializes to one JSON line (`src/runner/workflow-runner.ts:3593-3598`).
6. `workflow` — `src/flow/workflow.ts:3105-3163`: computes `depth`, resolves the target path (`src/flow/workflow.ts:3165-3188`), emits `workflow:start`, loads and validates the module (`src/flow/workflow.ts:3190-3228,3234-3356`), emits `workflow:meta`, awaits the handler inside `runInWorkflowContext`, then emits `workflow:end { durationMs }` or `workflow:error { durationMs, error }` and rethrows.
7. `phase` — `src/flow/phase.ts:2690-2713`: trims the title, throws `PhaseContextError` outside a run (`src/flow/phase.ts:2667-2675`), no-ops on repeat title, otherwise emits `workflow:phase:end` for the prior phase and `workflow:phase:start` for the new one.
8. `parallel` — `src/flow/parallel.ts:2637-2651`: starts all zero-argument thunks via `Promise.all`, maps throw/rejection to `null` per task without cancelling siblings, preserves input order.
9. `pipeline` — `src/flow/pipeline.ts:2845-2863` (typed overloads to five stages, `src/flow/pipeline.ts:2794-2838`): chains `value = await stage(value, original, index)` per item independently with no global barrier; an item failure yields `null` and skips its remaining stages.
10. `agent` via `bindAgent` — `src/agents/agent.ts:17-22`: forwards `(prompt, options)` to the shared `defaultAgent = new CodexAgent()` (`src/agents/index.ts:639,655`); per-runtime `run` entry points are `ClaudeAgent.run` (`src/agents/claude-agent.ts:141-144`), `CodexAgent.run` (`src/agents/codex-agent.ts:434-437`), `PiAgent.run` (`src/agents/pi-agent.ts:777-780`), each rejecting empty prompts and honoring `signal/cwd/model/sandbox/schema/env/additionalWritableDirectories`.
11. `log` — `src/logging/log.ts:3462-3469`: throws on blank input; routes to the active async-local sink or `console.error` so stdout results stay clean; `withLogSink` (`src/logging/log.ts:3495-3500`) scopes sinks per nested/concurrent chain.
12. `emit` — `src/events/emitter.ts:2249-2261`: assigns `sequence` and ISO timestamp, freezes the event, delivers synchronously in subscription order; `createJsonEventWriter` (`src/events/json-writer.ts:2353-2359`) and `Error` serialization (`src/events/error.ts:2290-2305`) feed the CLI/TUI outputs.
13. `runSkillCommand` / `installWorkflowCreatorSkill` — `src/cli/skill.ts:1926-2026`: implements only `skill install` (plus `--help`); copies the bundled skill into existing `~/.agents/skills/workflow-creator` and `~/.claude/skills/workflow-creator`, reporting `installed[]` vs `skipped[]`.

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `src/cli.ts` | 2101-2155 (cited) | Bun entry (`#!/usr/bin/env bun`); parses argv; dispatches `create`/`run`/`skill`; usage text; exit-1 error routing |
| `src/cli/create.ts` | 1432-1645 (cited) | `create` command: prompt resolution, harness selection, read-only schema-backed generation, fence unwrap, run-hint output |
| `src/cli/run.ts` | 1690-1886 (cited) | `run` command: argument/input parsing, runner wiring, TUI subscription, `--print` routing, result printing |
| `src/cli/skill.ts` | 1926-2026 (cited) | `skill install`: copies bundled skill into `~/.agents/skills` and `~/.claude/skills`; installed/skipped reporting |
| `src/flow/workflow.ts` | 3035-3356 (cited) | `workflow()` loader/executor: depth tracking, path resolution, module validation, `meta` checks, start/meta/end/error events |
| `src/flow/phase.ts` | 2667-2723 (cited) | `phase()` / `getCurrentPhase()`: observable stage transitions with `performance.now()` durations |
| `src/flow/parallel.ts` | 2637-2651 (cited) | `parallel()`: concurrent fan-out, order-preserving, per-task `null` on failure |
| `src/flow/pipeline.ts` | 2794-2863 (cited) | `pipeline()`: per-item staged chains, no global barrier, per-item `null` short-circuit |
| `src/agents/codex-agent.ts` | 362-576 (cited) | Default harness: `codex exec` over stdin, ephemeral sessions, temp schema/result files, typed errors |
| `src/agents/claude-agent.ts` | 70-285 (cited) | Claude harness: `claude --print --output-format json`, permission-mode sandbox map, structured-output parsing |
| `src/agents/pi-agent.ts` | 703-1045 (cited) | Pi harness: print vs JSON-extension schema runs, tool allowlists, workspace-policy guard, JSONL parsing |
| `src/runner/workflow-runner.ts` | 3581-3664 (cited) | `WorkflowRunner`: emitter/log-sink installation, `run()`, `on()`, JSON writer attachment, `dispose()` |
| `src/events/emitter.ts` | 2218-2276 (cited) | Synchronous typed emitter: sequence/timestamp assignment, freeze, subscribe/unsubscribe |
| `src/logging/log.ts` | 3462-3500 (cited) | `log()` / `withLogSink()`: AsyncLocalStorage-routed progress channel isolated per chain |
| `src/tui/workflow-dashboard.ts` | 4616-4841 (cited) | Live two-pane phases/logs dashboard: event handling, phase tracking, responsive layout (tail truncated in source) |
| `skills/workflow-creator/SKILL.md` | 1-96, 236-275 (cited) | Generator contract: triggers, target inference, runtime model, `meta` rules, output format |
| `examples/deep-research/workflow.ts` | 19-400 (cited) | Reference workflow: discover, plan, parallel research, synthesis, collision-free HTML report, presentation |
| `examples/blog-writer/workflow.ts` | 15-193 (cited) | Reference workflow: schema-backed outline, per-section draft-review pipeline, assembly |

## 7. Dependencies

Required runtime tools first; the wiki component pages do not reproduce `package.json`, so npm library pins below are install specifiers quoted verbatim from docs/tests rather than manifest ranges. No `package.json` manifest content is covered by the wiki pages.

| Package | Version constraint | Purpose |
|---|---|---|
| Bun | `1.3.14` (CI `bun-version`, .github/workflows/publish-github-package.yml:27) | Runtime, package manager, test runner (`bun install`, `bun test`, `Bun.spawn`, `Bun.stringWidth`) |
| `@openai/codex` | `npm install -g @openai/codex` (docs/index.md:47-66; asserted in tests/agents/codex-agent.test.ts:259-277) | Default agent harness CLI; authenticated via `codex login` |
| `@anthropic-ai/claude-code` | `npm install -g @anthropic-ai/claude-code` (asserted in tests/agents/claude-agent.test.ts:131-146) | Alternate harness CLI; authenticated via `claude auth login` |
| `@earendil-works/pi-coding-agent` | `@earendil-works/pi-coding-agent@0.84.1`, installed via `npm install -g --ignore-scripts @earendil-works/pi-coding-agent@0.84.1` (docs/index.md:72-82) | Alternate harness CLI (pinned to 0.84.1 behavior); authenticated via `pi auth check` |
| `@deerwork-ai/deer-workflow` | `bun install --global @deerwork-ai/deer-workflow` (README.md:58-59; docs/index.md:47-66) | The published package and `deer-workflow` CLI itself |
| TypeScript (strict, `ESNext`, `module: Preserve`, `moduleResolution: bundler`, `noUncheckedIndexedAccess`) | constraint string not stated in wiki (tsconfig.json:2-21) | Language and type gate (`bun run typecheck`, `noEmit: true`) |
| ESLint + `typescript-eslint` + `eslint-config-prettier` (+ `globals`) | constraint strings not stated in wiki (eslint.config.js:1-29) | Flat-config lint; single custom rule `@typescript-eslint/consistent-type-imports` |
| Prettier | `endOfLine: lf, printWidth: 80, semi: true, singleQuote: false, trailingComma: all` (.prettierrc.json:2-6) | Sole formatter; enforced via `format:check` and `lint-staged` |
| `lint-staged` + Husky | `bunx lint-staged` then `bun run typecheck` (.husky/pre-commit:1-2) | Pre-commit gate: staged ESLint/Prettier fixes plus project typecheck |
| `actions/checkout` / `oven-sh/setup-bun` (CI actions) | `actions/checkout@v6`, `oven-sh/setup-bun@v2` (.github/workflows/publish-github-package.yml:22-25) | Release publish pipeline on `ubuntu-latest` gated by `bun run check` |

## 8. CLI / Usage Surface

Entry points: `src/cli.ts` (`#!/usr/bin/env bun`, `Bun.argv.slice(2)`) is the CLI entry (AGENTS.md:53); `bun run dev -- <args>` runs it from source; the published binary is `deer-workflow` from `@deerwork-ai/deer-workflow` (AGENTS.md:13-14). Programmatic entry is `new WorkflowRunner()` plus `runner.run(target, args)` with `runner.dispose()` in `finally` (docs/index.md:260-281).

Commands:

| Command | Form | Behavior |
|---|---|---|
| `create` | `deer-workflow create [--agent codex\|claude\|pi] "Describe the Workflow" [--help]`; prompt also accepted via piped stdin | Runs one generator harness read-only against the bundled skill; writes module source to stdout without executing; prints next-step `run` command to stderr |
| `run` | `deer-workflow run <workflow> [--print\|-p] [--input '<json>'] [--input-file <path>]` | Loads and executes the module; default mode prints the handler result to stdout and events/TUI to stderr; `--print`/`-p` streams one JSON event per stdout line, diagnostics to stderr, no separate result |
| `skill install` | `deer-workflow skill install [--help]` | Copies `workflow-creator` into existing `~/.agents/skills/workflow-creator` and `~/.claude/skills/workflow-creator`; reports installed vs skipped; rejects other subcommands/flags |

Input precedence: `--input`, then `--input-file`, then non-empty stdin; `--input` + `--input-file` together is rejected (AGENTS.md:43-45). Output routing: final result on stdout; events as JSONL on redirected stderr, live TUI on interactive stderr, pure JSONL on stdout under `--print` (AGENTS.md:37-42; docs/index.md:226-258).

Env-var table:

| Variable | Effect |
|---|---|
| `NO_COLOR` | Disables TUI color (spinner kept); non-interactive `writeLine` passes through (tests/tui/terminal-ui.test.ts:2309-2327) |
| `TERM=dumb` (with non-TTY) | Disables interactive TUI; events pass through as JSONL (tests/tui/terminal-ui.test.ts:2276-2307) |
| `HOME` | Overrides home for `skill install` target roots (tests/cli/skill.test.ts:1187-1303) |
| `BUN_CONFIG_REGISTRY` / `NPM_CONFIG_TOKEN` | Publish registry `https://npm.pkg.github.com` and `${{ secrets.GITHUB_TOKEN }}` auth (CI only) |
| Per-run `AgentOptions.env` | Merged into the agent subprocess env; `undefined` deletes a key; per-run wins over constructor config |

Config-file table:

| File | Role |
|---|---|
| `skills/workflow-creator/SKILL.md` | Bundled generator skill consumed by `create` |
| `~/.agents/skills/workflow-creator`, `~/.claude/skills/workflow-creator` | Installed skill copies (`skill install` targets; Pi 0.84.1 discovers the shared `~/.agents/skills` path) |
| `tsconfig.json` | Strict TS settings, `@deerwork-ai/deer-workflow` path aliases, `examples`/`src`/`tests` include set |
| `eslint.config.js`, `lint-staged.config.js`, `.prettierrc.json`, `.prettierignore` | Lint/format/staged-file gates |
| `.husky/pre-commit` | `bunx lint-staged` then `bun run typecheck` |
| `.github/workflows/publish-github-package.yml` | Release/`workflow_dispatch` publish to GitHub Packages |

## 9. Extensibility Points

- New agent runtime: implement `Agent { run<TOutput>(prompt, options?: AgentOptions): Promise<TOutput> }` in a new `src/agents/<name>-agent.ts` following `src/agents/types.ts:1124-1138`, add matching `<Name>AgentError` / `<Name>CliNotFoundError` carrying `{exitCode, stdout, stderr}` per `src/agents/claude-agent.ts:70-93`, wire construction errors through `Bun.which(command)` per `src/agents/claude-agent.ts:218-222`, and re-export from `src/agents/index.ts:639-655`.
- Custom default harness: `bindAgent(runtime)` in `src/agents/agent.ts:17-22` turns any `Agent` into a callable; module code can bind its own runtime instead of the shared Codex-backed `agent` (docs/index.md:287-326 shows direct `new ClaudeAgent(...)` / `new PiAgent(...)` use).
- Generator-harness choice: extend `CliAgentName` and the `--agent` parser in `src/cli/agent-selection.ts:1346-1411` plus the `create` harness switch in `src/cli/create.ts:1432-1434`.
- New orchestration primitive: add to `src/flow/` beside `parallel`/`pipeline`/`phase`/`workflow`, carry state through `WorkflowExecutionContext` and `AsyncLocalStorage` in `src/flow/context.ts:2537-2582`, and declare types in `src/flow/types.ts:2928-3010`.
- New lifecycle signal: extend `WorkflowEventType` and payloads in `src/events/types.ts:2370-2495`, emit via `emitWorkflowEvent` in `src/events/context.ts:2166-2199`, and consume through `runner.on(listener)` in `src/runner/workflow-runner.ts:3581-3664`.
- Rendering and logging: extend the TUI via `TerminalUI`/`WorkflowDashboard` (`src/tui/terminal-ui.ts:4349-4424`, `src/tui/workflow-dashboard.ts:4616-4710`), Markdown subset (`src/tui/markdown.ts:3716-3776`), and style/measure helpers (`src/tui/style.ts:4005-4043`, `src/tui/terminal-text.ts:4280-4322`); custom progress channels use `withLogSink` in `src/logging/log.ts:3495-3500`.
- Generator behavior: edit the skill contract (`skills/workflow-creator/SKILL.md`), its source of truth (`skills/workflow-creator/references/api.md`), patterns (`skills/workflow-creator/references/patterns.md`), reference template (`skills/workflow-creator/assets/workflow.ts`), and acceptance evals (`skills/workflow-creator/evals/evals.json:1-24`).
- New example workflow: copy `examples/blog-writer/` or `examples/deep-research/` structure (`meta` + typed input/output + schema-backed agents + atomic artifact writer + `WorkflowRunner` run/present path) and pin with a `tests/examples/`-style suite.

## 10. Limitations and Gotchas

- **One nesting level only.** `MAX_NESTED_WORKFLOW_DEPTH = 1` (src/flow/workflow.ts:3035): a child workflow cannot call `workflow()` again; deeper composition throws `WorkflowNestingError` (tests/flow/workflow.test.ts:1789-1846). Factor shared logic into imported functions, not nested workflows.
- **`parallel()` has no concurrency cap and never cancels.** All thunks start at once; a throw becomes `null` while siblings keep running (src/flow/parallel.ts:2637-2651). Fanning out dozens of agent loops can exhaust processes, temp dirs, and CLI rate limits; callers must filter nullables.
- **`phase()` is whole-workflow shared state.** Setting it inside a `parallel()` task or `pipeline()` stage races with siblings; set phases before concurrent work, and a repeated title is a silent no-op (docs/index.zh-CN.md:802-811, docs/index.md:205-210).
- **`meta` must be statically readable or loading fails.** Only literal values/arrays/objects; no variables, calls, spreads, computed keys, or template literals; `name` must be kebab-case, phase titles non-empty and unique, `exampleArgs` JSON-safe (docs/api.md:74-80, skills/workflow-creator/SKILL.md:80-96).
- **Pi 0.84.1 has no OS sandbox.** `read-only`/`workspace-write` are CLI tool allowlists plus a path guard (symlink/traversal rejected by canonical checks), not kernel isolation; unrestricted runs need an external container/VM (docs/api.md:319-334).
- **Events exclude args and results by default.** The JSONL stream carries lifecycle, durations, phases, and log Markdown, not handler inputs/outputs, to avoid leaking large or sensitive values (docs/index.md:234-258). Consumers needing values must persist them as artifacts.
- **Schemas use the Codex structured-output subset.** `format: "uri"` is forbidden; URL fields are plain `{ type: "string" }` with prompt-level absolute-URL instructions plus deterministic validation (skills/workflow-creator/references/api.md:121-124; tests/examples/deep-research.test.ts:1415-1425).
- **Legacy signatures are rejected.** Destructured handler injection (`function ({ agent, parallel, args })`), the `budget` contract, and `AgentOptions` fields `label`/`phase`/`isolation` are unsupported and must be repaired to explicit imports plus `args`-first handlers (skills/workflow-creator/SKILL.md:50-61, skills/workflow-creator/evals/evals.json:14-18).

## 11. How It Compares to Alternatives

- bytedance/deer-flow (DeerFlow): the upstream project this repo pilots as DeerFlow 3.0 / DeerWork (README.md:24). DeerFlow owns the full research-product surface; deer-workflow isolates the runtime idea (code-first graph, replaceable CLI harnesses, event observability) as a reusable package.
- langchain-ai/langgraph: graph-based agent orchestration with checkpointed state machines and rich persistence. deer-workflow keeps no cross-run store and resolves state in-process via `AsyncLocalStorage`; it trades LangGraph's durability and Studio tooling for a smaller surface (five flow functions, one event envelope).
- temporalio/sdk-typescript: durable execution with replay, retries, and queues for long-lived workflows. deer-workflow has no retry/queue/fail-fast semantics (`parallel`/`pipeline` map failure to `null`) and no replay; it fits short-lived generation runs rather than sagas requiring exactly-once guarantees.
- apache/airflow (and DAG schedulers generally): static DAGs scheduled on cron with a central metadata DB. deer-workflow builds dynamic fan-out/fan-in at call time inside TypeScript (`parallel` order-preserving, `pipeline` barrier-free) with observability as a stdout/stderr event stream instead of a web UI plus database.

Positioning: deer-workflow occupies the code-first, CLI-harness, zero-store niche — TypeScript defines the valid paths, external coding-agent CLIs do the semantic work, and a typed JSONL stream makes runs legible to both terminals and pipelines.

## Appendix: Selected Code Snippets

1. Vendor-neutral agent contract and binding (src/agents/types.ts:1124-1138; src/agents/agent.ts:17-22):

```typescript
export interface Agent {
  run<TOutput = string>(prompt: string, options?: AgentOptions): Promise<TOutput>;
}
export type AgentFunction = <TOutput = string>(prompt: string, options?: AgentOptions) => Promise<TOutput>;
```

```typescript
export function bindAgent(runtime: Agent): AgentFunction {
  return <TOutput = string>(prompt: string, options?: AgentOptions): Promise<TOutput> => runtime.run<TOutput>(prompt, options);
}
```

2. Workflow handler and literal `meta` contract (docs/api.md:58-65, docs/api.md:84-98):

```typescript
export const meta = {
  name: "workflow-name",
  description: "One-line description.",
  phases: [{ title: "Plan" }, { title: "Execute" }],
  exampleArgs: { topic: "A realistic example topic" },
};
```

```typescript
type WorkflowHandler<TArgs, TOutput> = (
  args: TArgs,
  context: Readonly<WorkflowExecutionContext<TArgs>>,
) => TOutput | PromiseLike<TOutput>;
```

3. Canonical generator `meta` taught by the skill (skills/workflow-creator/SKILL.md:69-78):

```typescript
export const meta = {
  name: "deep-research",
  description: "Researches independent angles and synthesizes a report.",
  phases: [{ title: "Plan" }, { title: "Research" }, { title: "Synthesize" }],
  exampleArgs: {
    question: "How are Agent Skills evolving?",
  },
};
```

4. Collision-free artifact write pattern from deep-research (examples/deep-research/workflow.ts:344-373):

```typescript
for (let number = 1; ; number += 1) {
  const candidate = resolve(
    directory,
    number === 1 ? `${name}${ext}` : `${name}-${number}${ext}`,
  );
  try {
    const file = await open(candidate, "wx");
    /* writeFile + close, then return candidate */
  } catch (cause) {
    if (isAlreadyExistsError(cause)) { continue; }
    throw cause;
  }
}
```
