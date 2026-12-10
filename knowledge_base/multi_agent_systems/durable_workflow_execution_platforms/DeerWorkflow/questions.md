---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: deerwork-ai/deer-workflow

### Q1. What is deer-workflow and what are its three design principles?

> [!tip]- Answer
> Deer-workflow is an open-source Dynamic Workflow runtime for building observable, reusable Agent graphs, piloting DeerFlow 3.0 (DeerWork).
> Its principles are code is the plan (control flow and failure handling in reviewable TypeScript), agents are replaceable (Codex default with Claude Code and Pi built in), and execution is observable (phase-aware TUI plus stable JSONL event stream). See [[wiki/01-overview|Overview]].

### Q2. How do you install, generate, and run a Workflow from the README quickstart?

> [!tip]- Answer
> Install Bun, sign in to Codex CLI, then run `bun install --global @deerwork-ai/deer-workflow`.
> Generate with `deer-workflow create "..." > workflow.ts` (optionally `--agent claude|pi`) and execute with `deer-workflow run ./workflow.ts --input '{...}'`, adding `--print`/`-p` for JSONL automation output. See [[wiki/01-overview|Overview]].

### Q3. How do the Codex, Claude, and Pi agent runtimes execute prompts?

> [!tip]- Answer
> All three expose `run(prompt, options)`, reject empty prompts, and spawn their CLI over stdin with per-run `signal`, `cwd`, `model`, `sandbox`, `schema`, `env`, and `additionalWritableDirectories` overrides.
> Codex uses `codex exec` with temp schema/result files, Claude uses `claude --print --output-format json` with `--json-schema`, and Pi uses `--print` for text or `--mode json` with a terminating final-response extension for schema runs. See [[wiki/02-src|src]].

### Q4. What are the semantics of `parallel()`, `pipeline()`, `phase()`, and nested `workflow()`?

> [!tip]- Answer
> `parallel()` starts all zero-argument thunks at once via `Promise.all`, preserves input order, and maps a throw or rejection to `null` without cancelling siblings.
> `pipeline()` advances each item independently through ordered stages with per-item `null` on failure, `phase()` sets shared Workflow phase state before concurrent work and emits start/end events, and `workflow()` allows only one nesting level before throwing `WorkflowNestingError`. See [[wiki/02-src|src]].

### Q5. How are CLI execution, events, logging, and the TUI wired together?

> [!tip]- Answer
> `deer-workflow run` uses `WorkflowRunner.run()`, printing the final result to stdout while events and the TUI go to stderr, or JSONL-only to stdout in `--print` mode; the emitter assigns monotonic `sequence` plus ISO timestamps and freezes each event.
> `log()` routes to the async-local sink (bridged into typed `log` events) or `console.error` so stdout results stay clean, and `TerminalUI` renders phases and Markdown logs interactively only on a TTY without `NO_COLOR`/`dumb`. See [[wiki/02-src|src]].

### Q6. What is the Workflow module contract and how is it executed?

> [!tip]- Answer
> A module uses explicit ESM imports, exports its handler as `default` or named `run` with signature `(args, context)`, and optionally exports a statically-readable literal `meta` with kebab-case `name`, one-line `description`, ordered `phases`, and JSON-safe `exampleArgs`.
> It runs via `deer-workflow run --input/--input-file/stdin` with live TUI or `--print` JSONL events, or programmatically via `new WorkflowRunner()` plus `run()` and `dispose()`. See [[wiki/03-docs|Docs]].

### Q7. What must a `workflow-creator` generated module contain, and what is forbidden?

> [!tip]- Answer
> Every module must import APIs explicitly from `@deerwork-ai/deer-workflow`, export a pure-literal `meta` object, and export an `async` handler as `default` or `run` taking caller input as first parameter `args`.
> The destructured-injection signature, the `budget` contract, and `AgentOptions` fields `label`, `phase`, and `isolation` are forbidden, and `meta` must be statically readable or loading fails. See [[wiki/04-skills|Skills]].

### Q8. What orchestration patterns does the skill teach for concurrency, verification, and artifacts?

> [!tip]- Answer
> Keep deterministic mechanics in code and semantic work in `agent()` calls, using `parallel()` for independent fan-out, `pipeline()` for per-item stages, `phase()` set once before concurrent work, and `workflow()` only for reusable units.
> Verify findings with a separate agent per candidate, use closed schemas with `additionalProperties: false`, and write substantial output to durable artifacts via atomic `open(candidate, "wx")` numbered-sibling selection returning only compact metadata. See [[wiki/04-skills|Skills]].

### Q9. How does the `blog-writer` example orchestrate drafting and tolerate failure?

> [!tip]- Answer
> Blog-writer runs Outline then a per-section Draft-to-Review `pipeline()` and finally Assembly, validating `topic`/`audience` with `trim()` and defaulting `tone` and `keywords`.
> Each outline section drafts and reviews independently with schema-backed agents, so one failed section becomes `null`, is filtered out, and the run reports surviving sections without cancelling the rest. See [[wiki/05-examples|Examples]].

### Q10. How does the `deep-research` example plan, research, and present its report?

> [!tip]- Answer
> Deep-research runs Discovery Search, Plan, Parallel Research, Synthesis, and Present, merging agent-proposed angles with caller angles and fanning out one `read-only` agent per angle via `parallel()` with failures filtered to `null`.
> It synthesizes only completed findings into 3–7 editorial sections, saves collision-free HTML via exclusive `wx` open (`report-2.html` fallback), and returns compact metadata instead of raw HTML. See [[wiki/05-examples|Examples]].

### Q11. How does the `bun:test` suite validate agents, CLI, flow, and rendering?

> [!tip]- Answer
> Agent suites stub real CLIs with temp scripts and assert text, schema, failure, and missing-CLI paths, while CLI suites spawn `src/cli.ts` via `Bun.spawn` to check exit codes and stdout/stderr event splits.
> Flow, runner, events, and logging suites pin `parallel`/`pipeline` null semantics, the 9-event `WorkflowRunner` sequence, emitter sequencing and freezing, and async-local sink isolation, with TUI suites pinning Markdown rendering and TTY behavior. See [[wiki/06-tests|tests]].

### Q12. What do the repository root files define for toolchain, style, and contributor contract?

> [!tip]- Answer
> The root mandates Bun with strict TypeScript, publishes as `@deerwork-ai/deer-workflow` with CLI `deer-workflow`, and names `AGENTS.md` the canonical contract with `CLAUDE.md` delegating to it via `@AGENTS.md`.
> Prettier fixes `lf`, width 80, semicolons, double quotes, and trailing commas; ESLint Flat Config plus lint-staged gates run on commit; and `tsconfig.json` sets `ESNext`, `strict`, `noUncheckedIndexedAccess`, and `@deerwork-ai/deer-workflow` path aliases. See [[wiki/07-top-level-files|top-level-files]].

### Q13. What does the `.github` publish workflow do and when does it run?

> [!tip]- Answer
> The single workflow `Publish GitHub Package` publishes to GitHub Packages on `release: published` or manual `workflow_dispatch` with `contents: read` and `packages: write` permissions.
> Its `publish` job on `ubuntu-latest` checks out the release, sets up Bun 1.3.14, installs with `--frozen-lockfile`, gates on `bun run check`, then runs `bun publish` against `https://npm.pkg.github.com`. See [[wiki/08-github|.github]].

### Q14. What does the `.husky` pre-commit hook enforce?

> [!tip]- Answer
> The `.husky` component consists of exactly one file, `.husky/pre-commit`, with two commands run in fixed order.
> It first runs staged-file checks via `bunx lint-staged`, then the repository typecheck via `bun run typecheck`. See [[wiki/09-husky|.husky]].

### Q15. Should a team adopt deer-workflow for repeatable multi-agent research pipelines?

> [!tip]- Answer
> Yes for teams that want code-first, observable orchestration: deterministic TypeScript control flow with replaceable Codex/Claude/Pi agents, partial-failure tolerance via `parallel`/`pipeline` null filtering, and durable HTML or Markdown artifacts as shown in the examples.
> Avoid it for one-off chat-style automation where the TUI, event protocol, and `workflow-creator` skill overhead outweigh the benefits, or where nested workflows beyond one level are required. See [[wiki/01-overview|Overview]].
