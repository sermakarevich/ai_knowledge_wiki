> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skills
**In one sentence:** The `skills/workflow-creator` Agent Skill teaches a coding agent how to generate runnable, strictly-typed Deer Workflow ESM modules with valid metadata, explicit imports, and safe orchestration patterns.
## Key points
- The skill is invoked whenever the user asks to turn a repeatable multi-step task into a Workflow, generate a `deer-workflow` script, coordinate Agent Loops with `parallel` or `pipeline`, or repair a Workflow that assumes globally injected APIs (skills/workflow-creator/SKILL.md:2-3).
- Every generated module must import APIs explicitly from `@deerwork-ai/deer-workflow`, export a pure-literal `meta` object (`name`, `description`, `phases`, `exampleArgs`), and export an `async` handler as `default` or named `run` taking caller input as first parameter `args` (skills/workflow-creator/SKILL.md:39-46).
- The older destructured-injection signature `export default async function ({ agent, parallel, args }) {}` is forbidden, as are the unsupported `budget` contract and `AgentOptions` fields `label`, `phase`, and `isolation` (skills/workflow-creator/SKILL.md:50-61).
- `meta` must be statically readable (only object/array/string/number/boolean/`null` literals, kebab-case `name`, non-empty unique phase titles matching `phase()` calls, JSON-safe `exampleArgs` whose keys match properties read from `args`) or Workflow loading fails (skills/workflow-creator/SKILL.md:80-96).
- Orchestration keeps deterministic mechanics (mapping, filtering, counting, dedup, ordering, threshold checks) in code and delegates semantic work (research, planning, drafting, classification, review) to `agent()`; `parallel()` is for independent fan-out, `pipeline()` for per-item stages, `workflow()` only for composing an existing Workflow with one nesting level (skills/workflow-creator/SKILL.md:98-119).
- `phase()` is set once before concurrent work and never changed from inside a `parallel()` task or `pipeline()` stage, while `log()` is required before every slow operation, at phase entry, during fan-out, and before/after artifact writes using compact Markdown (skills/workflow-creator/SKILL.md:122-152).
- Agent prompts must be self-contained, schema-backed whenever code parses the result (`additionalProperties: false` for closed objects), Codex-compatible (no `format: "uri"`, URLs as plain strings), sandboxed least-privilege (`read-only` / `workspace-write` / `danger-full-access`), and independently verified for findings or audits (skills/workflow-creator/SKILL.md:187-234).
- Substantial output must become a durable artifact file (Markdown, single-file HTML, JSON/CSV, or source) written deterministically with atomic `open(candidate, "wx")` numbered-sibling selection (`report-2.md`) instead of silent overwrite, returning only compact JSON-safe metadata (skills/workflow-creator/SKILL.md:155-181).
---
## SKILL.md — generator contract
Covers the top-level skill definition consumed by `deer-workflow create` and Agent Skills installers (skills/workflow-creator/SKILL.md:1-96).

Front matter declares the trigger (skills/workflow-creator/SKILL.md:1-3):

```md
---
name: workflow-creator
description: Create or revise runnable Deer Workflow orchestration modules from a user's task description. Use this skill whenever the user asks to turn a repeatable multi-step task into a Workflow, generate a deer-workflow script, coordinate several Agent Loops with parallel or pipeline, or repair a Workflow that assumes APIs are globally injected.
---
```

Target inference requires deciding kebab-case Workflow name, one-line description, input object, return value, durable artifact files, lifecycle phases, deterministic-vs-Agent split, and fan-out vs. pipeline vs. staged fan-out topology; questions are asked only when a missing answer changes whether user data is read or modified (skills/workflow-creator/SKILL.md:12-28).

Before generating code the agent must read `references/api.md` as source of truth and `references/patterns.md` for concurrency, multiple Agents, structured output, verification, file changes, or nesting (skills/workflow-creator/SKILL.md:30-37).

Runtime model verbatim (skills/workflow-creator/SKILL.md:39-48):

- Import APIs explicitly from `@deerwork-ai/deer-workflow`.
- Export a pure-literal `meta` object containing `name`, `description`, `phases`, and `exampleArgs`.
- Export an `async` handler as `default` or as named `run`.
- Receive caller input as the handler's first argument, named `args`.
- Optionally receive the Workflow execution context as the second argument.
- Let `WorkflowRunner` provide lifecycle, phase, event, and logging context through async-local state.

Canonical `meta` shape (skills/workflow-creator/SKILL.md:69-78):

```ts
export const meta = {
  name: "deep-research",
  description: "Researches independent angles and synthesizes a report.",
  phases: [{ title: "Plan" }, { title: "Research" }, { title: "Synthesize" }],
  exampleArgs: {
    question: "How are Agent Skills evolving?",
  },
};
```

The Runner validates `meta` and emits it in a `workflow:meta` event before calling the handler; the CLI uses the ordered phase list for its execution TUI, and `exampleArgs` is used by `deer-workflow create` to print a runnable next command (skills/workflow-creator/SKILL.md:92-96).

Output rule: TypeScript by default (`.js` only on request); when a destination path is given write the module there, otherwise return exactly one fenced code block with the complete module and no tutorial (skills/workflow-creator/SKILL.md:236-242). NOTE: the chunk truncates the SKILL.md module-shape template after `export default async function` (skills/workflow-creator/SKILL.md:274-275 in-file, chunk lines 282-283 note `... (truncated, 2221 more characters)`), so the remainder of that template is not covered here.

## assets/workflow.ts — reference implementation
Covers the runnable plan → parallel-execute → synthesize template (skills/workflow-creator/assets/workflow.ts:1-188).

It exports the same contract the skill teaches (skills/workflow-creator/assets/workflow.ts:6-19):

```ts
export const meta = {
  name: "planned-workflow",
  description:
    "Plans independent tasks, executes them, and synthesizes results.",
  phases: [{ title: "Plan" }, { title: "Execute" }, { title: "Synthesize" }],
  exampleArgs: {
    objective: "Compare three approaches and recommend one",
  },
};
```

| Type | Fields |
|---|---|
| `WorkflowInput` | `objective: string`, `outputPath?: string` (skills/workflow-creator/assets/workflow.ts:16-19) |
| `WorkflowOutput` | `outputPath: string`, `format: "markdown"`, `completedTasks: number` (skills/workflow-creator/assets/workflow.ts:21-25) |
| `Plan` | `tasks: string[]`, `outputFileName: string` (skills/workflow-creator/assets/workflow.ts:27-30) |

Flow: `phase("Plan")` + planning `agent<Plan>` with `sandbox: "read-only"` and closed `planSchema` (`tasks` array `minItems: 1`, `outputFileName`, `required`, `additionalProperties: false`), then `phase("Execute")` + `parallel(plan.tasks.map(...))` with per-task start/completion `log()` and 160-char finding excerpt, `filter(result !== null)` for partial completion, then `phase("Synthesize")` + synthesis `agent()` and `writeWithoutOverwrite()` returning `{ outputPath, format, completedTasks }` (skills/workflow-creator/assets/workflow.ts:49-139).

Helpers sanitize and protect artifacts: `normalizeFileName()` basenames, replaces `[^a-zA-Z0-9._-]+` with `-`, forces `.md` (default `./workflow-report.md`); `writeWithoutOverwrite()` resolves, `mkdir(recursive: true)`, loops `name.ext`, `name-2.ext`, … with `open(candidate, "wx")`, retrying on `EEXIST` and logging `## Writing report` with the destination (skills/workflow-creator/assets/workflow.ts:141-187).

## evals/evals.json — acceptance tests
Covers the three skill evaluations (skills/workflow-creator/evals/evals.json:1-24).

| id | Prompt | Expected output |
|---|---|---|
| 1 | Deep-research Workflow: topic → independent angles, concurrent investigation, per-claim separate-Agent verification, one structured report | Runnable module with pure-literal metadata, explicit imports, schema-backed planning/verification, safe parallel failure handling, phases outside concurrent branches, handler first parameter named `args` (skills/workflow-creator/evals/evals.json:4-8) |
| 2 | `workflow.ts` Electron release: inspect version, decide next version, changelog, checks, packaging, artifact review; same-repo edits must not race | Runnable module with pure-literal metadata, `workspace-write` Agent with explicit `cwd`, sequential overlapping edits, structured outputs where code branches, `args` handler parameter, no invented worktree isolation or injected globals (skills/workflow-creator/evals/evals.json:9-13) |
| 3 | Fix legacy Dynamic Workflow `export default async function ({ agent, parallel, phase, args, budget }) { phase('Audit'); return parallel(args.files.map(f => agent(...))); }` | Corrected module with pure-literal metadata, explicit imports, first handler parameter `args`, zero-argument parallel thunks, no `budget` API, phase before fan-out, nullable result handling (skills/workflow-creator/evals/evals.json:14-18) |

All three evals carry `"files": []` (skills/workflow-creator/evals/evals.json:8,13,18).

## references/api.md — implemented public contract
Covers the authoritative runtime surface the generator must not exceed (skills/workflow-creator/references/api.md:1-8).

Module contract (skills/workflow-creator/references/api.md:10-24):

```ts
type WorkflowHandler<TArgs, TOutput> = (
  args: TArgs,
  context: Readonly<WorkflowExecutionContext<TArgs>>,
) => TOutput | PromiseLike<TOutput>;
```

There is no global API injection; caller input is the first handler parameter conventionally named `args`, not a `globalThis` property (skills/workflow-creator/references/api.md:56-58).

| API | Signature / options |
|---|---|
| `agent<TOutput = string>(prompt: string, options?: AgentOptions)` | `cwd?: string`, `model?: string`, `schema?: JsonSchema`, `sandbox?: "read-only" \| "workspace-write" \| "danger-full-access"`, `additionalWritableDirectories?: string[]`, `env?: Record<string, string \| undefined>`, `signal?: AbortSignal`; no `label`, `phase`, `isolation`, retry, or token-budget fields; direct failures throw (skills/workflow-creator/references/api.md:109-140) |
| `parallel<const TTasks extends readonly ParallelTask[]>(tasks: TTasks)` | Tasks must be zero-argument lazy functions, start concurrently, results in input order; thrown/rejected task yields `null` without cancelling siblings; no documented concurrency limit (skills/workflow-creator/references/api.md:142-161) |
| `pipeline<TOriginal>(items, ...stages)` | Stages receive `(currentValue, originalItem, originalIndex)`; first stage `currentValue` is the original item; failed stage yields item `null` and skips remaining stages (skills/workflow-creator/references/api.md:163-188) |
| `phase(title: string): void` | Changes phase, emits lifecycle events; throws outside active Workflow; set before concurrent work, not inside branches (skills/workflow-creator/references/api.md:190-197) |
| `log(message: string): void` | Inside `WorkflowRunner` emits typed `log` event with active-context phase; Markdown rendered by CLI; outside Runner writes stderr; standalone Runner JSON via `console.log`, CLI pure JSONL on redirected stderr, TUI on interactive terminal (skills/workflow-creator/references/api.md:199-212) |
| `workflow<TOutput, TArgs>(target: string \| { scriptPath: string }, args?: TArgs)` | Nested relative paths resolve from parent module; one nested level; child gets own args and execution context (skills/workflow-creator/references/api.md:220-230) |
| `WorkflowExecutionContext` | `id: string`, `parentId?: string`, `depth: number`, `scriptPath: string`, `args: TArgs`, `phase?: string`; most Workflows need only `args` (skills/workflow-creator/references/api.md:232-247) |

Imports: prefer package root (`agent, log, parallel, phase, pipeline, workflow` from `@deerwork-ai/deer-workflow`); focused exports also at `/agents`, `/flow`, `/logging` (skills/workflow-creator/references/api.md:91-106).

CLI surface: `deer-workflow run ./workflow.ts --input '{"key":"value"}'` (alternatives `--input-file`, stdin JSON; `--input`/`--input-file` mutually exclusive, explicit input wins); `run --print` / `run -p` disables TUI, one compact JSON event per stdout line for servers/CI/pipelines, stderr reserved for diagnostics; default mode returns handler value on stdout, events/logs as JSONL on stderr (TUI when interactive); substantial content should be an artifact file with atomic exclusive creation plus numeric suffix, never overwrite (skills/workflow-creator/references/api.md:34-54). `deer-workflow create ["Desc"] > workflow.ts` generates without executing (Codex default; `--agent claude` / `--agent pi` select harness; interactive spinner, 1–5 min note, next-step `run` hint; `NO_COLOR`, `TERM=dumb`/non-interactive handling); `deer-workflow skill install` copies `workflow-creator` into `~/.agents/skills` and `~/.claude/skills` (Pi 0.84.1 discovers shared `~/.agents/skills`) (skills/workflow-creator/references/api.md:59-89).

Schema constraint: Codex structured-output subset only; URL fields as plain `{ type: "string" }` with absolute HTTP(S) instruction plus deterministic validation — never `format: "uri"` (skills/workflow-creator/references/api.md:121-124).

## references/patterns.md — orchestration guidance
Covers design patterns, explicitly not APIs (skills/workflow-creator/references/patterns.md:1-3).

- Discover before planning: for unfamiliar/ambiguous/niche/current subjects run a cheap broad scoping search (subject, context, seed sources, assumptions to verify) and feed it to the planning Agent; research branches still verify discovery claims rather than treating them as fact (skills/workflow-creator/references/patterns.md:5-16).
- Plan → fan out → synthesize: structured planning Agent with closed schema, `parallel()` independent work, one synthesis Agent over survivors; `filter(result !== null)`; compact Markdown logs with start-before-slow-call and fact-bearing completions (counts, approaches, confidence), JSONL retains Markdown for CLI rendering (skills/workflow-creator/references/patterns.md:17-71).
- Observable long-running work: log every stall-ambiguous interval (phase entry with scope, per-angle start/completion with summary + source count); milestones over heartbeats; never log credentials, private inputs, full prompts, large responses (skills/workflow-creator/references/patterns.md:73-101).
- Durable file output: return small automation-friendly values, write substantial content via `open(candidate, "wx")` atomic numbered-sibling selection preserving extension; Markdown for portable docs, self-contained HTML for polished reports; synthesis returns semantic `sections[]` rendered generically; planner-proposed filename sanitized before use (skills/workflow-creator/references/patterns.md:103-134).
- Per-item stages vs. global barriers: `pipeline(items, draftStage, editStage)` when items need no cross-synchronization; never pipeline a global editorial pass needing all sections — pipeline first, then one final Agent call (skills/workflow-creator/references/patterns.md:136-149). Global ops (ranking, clustering, exact-key dedup) run in TypeScript between barriers; semantic equivalence via structured-output Agent; source URLs as `items: { type: "string" }`, never `format: "uri"` (skills/workflow-creator/references/patterns.md:151-170).
- Independent verification: collect candidates, verify each with a different Agent call preserving index association (`parallel()` preserves order), handle `null` without shifting indexes, keep `findings.filter((_, i) => verdicts[i]?.confirmed === true)` (skills/workflow-creator/references/patterns.md:172-195).
- Repository changes: precise `cwd`, `workspace-write` sandbox, acceptance criteria, checks to run; concurrent Agents share one working tree so avoid parallel overlapping writes (no automatic worktree isolation); prefer sequential implement-then-review ownership (skills/workflow-creator/references/patterns.md:197-215).
- Nested Workflow: only for already-meaningful reusable units via `workflow<Out, In>("./research.ts", { question })`; never decompose every Agent call; one nested level supported (skills/workflow-creator/references/patterns.md:217-230).

**Covers:** `skills/workflow-creator/SKILL.md`, `skills/workflow-creator/assets/workflow.ts`, `skills/workflow-creator/evals/evals.json`, `skills/workflow-creator/references/api.md`, `skills/workflow-creator/references/patterns.md`
