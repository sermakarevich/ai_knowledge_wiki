> [[index|Wiki]] | [[summary|Summary]]
# deerwork-ai/deer-workflow — Digest
## 1. [[wiki/01-overview|Overview]]
**In one sentence:** deer-workflow is an open-source Dynamic Workflow runtime for building observable, reusable Agent graphs, piloting DeerFlow 3.0 (DeerWork) (README.md:21-24).
## Key points
- deer-workflow is an open-source Dynamic Workflow runtime for building observable, reusable Agent graphs (README.md:21-22).
- It is a pilot project for DeerFlow 3.0, also known as DeerWork (README.md:24).
- It implements Graph Engineering code-first: TypeScript defines valid execution paths while Coding Agents do semantic work inside each node (README.md:45).
- Control flow, phases, inputs, and failure handling live in reviewable TypeScript rather than an opaque Agent conversation (README.md:47-48).
- Codex is the default Agent runtime, Claude Code and Pi are built in, and the public Agent interface remains vendor-neutral (README.md:49-50).
- Interactive runs provide a phase-aware TUI while automation can consume a stable JSONL event stream (README.md:51-52).
- A bundled `workflow-creator` Skill generates runnable TypeScript Workflow modules from a natural-language description via `deer-workflow create` (README.md:65-67).
## 2. [[wiki/02-src|src]]
**In one sentence:** `src/` is the whole Deer Workflow runtime — CLI entry, flow graph (`workflow`/`phase`/`parallel`/`pipeline`), pluggable CLI-backed agent runtimes (Codex/Claude/Pi), typed event stream, `WorkflowRunner`, logging sink, and interactive TUI dashboard.
## Key points
- `src/cli.ts:2101-2111` parses `Bun.argv.slice(2)` into `command` and dispatches only `create`, `run`, and `skill`, printing usage and exiting `1` on unknown or missing commands.
- `src/agents/index.ts:639,655` exposes a shared `defaultAgent = new CodexAgent()` and a callable `agent = bindAgent(defaultAgent)` that forwards `prompt, options` to `runtime.run()` (`src/agents/agent.ts:17-22`).
- Each agent runtime spawns its CLI over stdin with per-run overrides: `ClaudeAgent.run(prompt, options)` (`src/agents/claude-agent.ts:141-144`), `CodexAgent.run(prompt, options)` (`src/agents/codex-agent.ts:434-437`), and `PiAgent.run(prompt, options)` (`src/agents/pi-agent.ts:777-780`) all reject empty prompts with `TypeError` and honor `options.signal`, `options.cwd`, `options.model`, `options.sandbox`, `options.schema`, `options.env`, and `options.additionalWritableDirectories`.
- `src/flow/workflow.ts:3105-3108,3035` implements `workflow(target, args)` with host depth `0`, one nested level, and `WorkflowNestingError` beyond `MAX_NESTED_WORKFLOW_DEPTH = 1`; modules must export `default` or `run` or `WorkflowLoadError` is thrown (`src/flow/workflow.ts:3215-3221`).
- `src/events/emitter.ts:2249-2261` assigns each event `sequence: ++this.#sequence` plus `new Date().toISOString()` timestamp, freezes it, and delivers synchronously in subscription order; `src/runner/workflow-runner.ts:3593-3598` attaches `createJsonEventWriter` so every event is one compact JSON line by default.
- `src/cli/run.ts:1690-1692,1700-1720` runs `deer-workflow run` via `WorkflowRunner.run(scriptPath, input)`, writing final result to stdout and events/TUI to stderr, or JSONL-only to stdout in `--print` mode; `src/cli/create.ts:1498-1505` generates workflows with `sandbox: "read-only"` plus a `{source, exampleArgsJson}` schema and prints a copyable `deer-workflow run ./workflow.ts --input '<json>'` next step (`src/cli/create.ts:1559-1565`).
- `src/logging/log.ts:3462-3469` routes `log(message)` to the async-local sink or `console.error` by default so logs never corrupt stdout results, while `WorkflowRunner.run()` bridges that sink into typed `log` events with optional `phase` (`src/runner/workflow-runner.ts:3619-3636`).
- Chunk truncations: `src/agents/pi-agent.ts` is cut after chunk line 1060 (`... (truncated, 808 more characters)`) and `src/tui/workflow-dashboard.ts` is cut after chunk line 4961 (`... (truncated, 3134 more characters)`), so helpers after those points (e.g. `mergeEnvironment` tail, stacked/single-column render tail) are not described here.
## 3. [[wiki/03-docs|Docs]]
**In one sentence:** `docs/` is the execution-model documentation for Deer Workflow, pairing a step-by-step getting-started guide with a bilingual API reference for workflow modules, agents, flow, logging, and events.
## Key points
- `docs/` holds 4 source files: `docs/api.md`, `docs/api.zh-CN.md`, `docs/index.md`, `docs/index.zh-CN.md` (chunk header: docs:6).
- Public APIs are importable from the package root and from focused subpaths (`agents`, `flow`, `events`, `logging`, `runner`) (docs/api.md:18-47).
- A runnable Workflow module uses explicit ESM imports and exports its Handler as `default` or named `run`, with an optional statically-readable `meta` export validated at load and emitted as `workflow:meta` (docs/api.md:49-80).
- The Handler signature is `WorkflowHandler<TArgs, TOutput> = (args: TArgs, context: Readonly<WorkflowExecutionContext<TArgs>>) => TOutput | PromiseLike<TOutput>`, where `args` is caller input and `context` exposes Runner, lifecycle, phase, event, and logging facilities (docs/api.md:82-98).
- `agent()` runs a complete Codex CLI Agent Loop via the shared `defaultAgent`, returning text without `schema` and parsing the structured final response with one; `AgentOptions.schema` constrains only the final response, never reduces the loop to a single completion, and failures reject rather than returning `null` (docs/api.md:109-160).
- `parallel()` starts all lazy tasks immediately with no documented concurrency limit and maps a throw/rejection to `null` without cancelling siblings; `pipeline()` advances each item independently through ordered stages, skipping remaining stages as `null` on failure (docs/api.md:348-405).
- The getting-started guide builds a topic-report Workflow (`Research` → `Draft`) using `agent()` + `parallel()` + `pipeline()` + `phase()` + `log()` + `meta`, then runs it via `deer-workflow run --input/--input-file/stdin`, interactive TUI, or `--print` event mode, and from TypeScript via `WorkflowRunner` (docs/index.md:1-60).
## 4. [[wiki/04-skills|Skills]]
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
## 5. [[wiki/05-examples|Examples]]
**In one sentence:** The `examples/` component provides two runnable agent-workflow demos — `blog-writer` and `deep-research` — that show how to combine deterministic orchestration (`phase`, `pipeline`, `parallel`) with `agent` judgment to produce a Markdown article and a self-contained HTML report.
## Key points
- `blog-writer` runs `Outline → Pipeline(Draft → Review) → Assembly`, drafting and reviewing each outline section independently so one failed section does not cancel the rest (examples/blog-writer/README.md:15-17, examples/blog-writer/README.md:57-58).
- `blog-writer` validates `topic`/`audience` with `trim()` and throws `TypeError("Blog Writer requires a topic and audience.")` on empty input, defaulting `tone` to `"clear, practical, and direct"` and `keywords` to `"none"` (examples/blog-writer/workflow.ts:38-45).
- `deep-research` runs `Discovery Search → Plan → Parallel Research → Synthesis → Present`, starting with a lightweight scoping search so the planner does not design angles from an uninformed prompt (examples/deep-research/README.md:10-16).
- `deep-research` fans out one research agent per planned angle via `parallel()`, maps failed branches to `null`, filters them out, and synthesizes only completed findings into dynamically designed 3–7 editorial sections (examples/deep-research/README.md:66-68, examples/deep-research/workflow.ts:231-260).
- Both examples support CLI (`deer-workflow run <workflow.ts> --input '<json>'`), server/automation print mode (`-p`/`--print` JSONL event stream on stdout, diagnostics on stderr), and programmatic `WorkflowRunner.run()` with `runner.dispose()` (examples/blog-writer/README.md:21-33, examples/deep-research/README.md:21-34).
- `deep-research` never overwrites existing files: filename collisions become `report-2.html`, `report-3.html`, and an explicit `outputPath` overrides the agent-proposed kebab-case filename (examples/deep-research/README.md:63-65, examples/deep-research/workflow.ts:344-348).
- `deep-research` returns compact metadata (`outputPath`, `format: "html"`, `sections`, `sources`, `presented`) instead of raw HTML, and the artifact is a polished self-contained HTML report with embedded CSS/JS needing no external assets (examples/deep-research/README.md:69-73, examples/deep-research/types.ts:89-105).
## 6. [[wiki/06-tests|tests]]
**In one sentence:** `tests/` is the `bun:test` validation suite that pins every runtime surface — agent CLIs, `create`/`run`/`skill` commands, events, flow graph, logging, runner, TUI, and examples — with stub CLIs and temp-dir fixtures.
## Key points
- Agent suites stub the real CLIs with temp `*-stub.ts` scripts driven via `command: process.execPath, commandArgs: [stubPath]` and assert text, schema, failure, and missing-CLI paths (`tests/agents/claude-agent.test.ts:149-155`, `tests/agents/codex-agent.test.ts:280-286`, `tests/agents/pi-agent.test.ts:651-657`).
- `ClaudeAgent` tests cover `mock: hello` text return, `structured_output` schema parsing, `ClaudeAgentError` with `exitCode` 1, non-JSON rejection, and `ClaudeCliNotFoundError` install hints (`tests/agents/claude-agent.test.ts:76-147`).
- `CodexAgent` tests cover text return, `--output-schema` JSON parsing, `CodexAgentError` with `exitCode` 7 plus `stderr`, and `CodexCliNotFoundError` install/login guidance (`tests/agents/codex-agent.test.ts:216-278`).
- `PiAgent` tests cover ephemeral print runs, terminating-tool schema runs, sandbox allowlists (`read-only` vs `workspace-write`), workspace-policy confinement with symlink escape, abort propagation, reserved-flag rejection, malformed JSONL, and per-run `model`/`env` overrides (`tests/agents/pi-agent.test.ts:427-649`).
- CLI suites spawn the real entry `src/cli.ts` via `Bun.spawn([process.execPath, cliPath, ...args])` and assert exit codes, stdout/stderr splits, and event sequences for `create`, `run`, and `skill install` (`tests/cli/create.test.ts:928-955`, `tests/cli/run.test.ts:1131-1153`, `tests/cli/skill.test.ts:1313-1336`).
- Flow/runner/events/logging suites assert ordering and isolation semantics: `parallel` order plus `null` on failure, `pipeline` per-item `null` and no global barrier, `WorkflowRunner` 9-event JSONL sequence with `workflow:meta`, emitter `sequence`/`timestamp`/freeze/unsubscribe, and async-local log-sink isolation (`tests/flow/parallel.test.ts:1526-1563`, `tests/flow/pipeline.test.ts:1573-1631`, `tests/runner/workflow-runner.test.ts:1995-2093`, `tests/events/emitter.test.ts:1356-1394`, `tests/logging/log.test.ts:1856-1918`).
- TUI and example suites pin rendering and safety: `renderTerminalMarkdown` headings/lists/quotes/links, wrapping, control-char stripping, CJK columns; `TerminalUI` task/next-step/failure/TTY/`NO_COLOR`/dashboard behavior; deep-research schema compatibility, escaped HTML without `javascript:` links, `saveHtmlReport` dedup, and OS `presentationCommand` (`tests/tui/markdown.test.ts:2108-2168`, `tests/tui/terminal-ui.test.ts:2194-2510`, `tests/examples/deep-research.test.ts:1414-1516`).
## 7. [[wiki/07-top-level-files|top-level-files]]
**In one sentence:** The repository root defines packaging, runtime, formatting, lint, type-check, and contributor identity for `deer-workflow` — Bun plus strict TypeScript, Prettier/ESLint/lint-staged gates, path aliases, and bilingual entry docs.
## Key points
- `.gitignore` excludes build, test-cache, and local artifacts (`node_modules/`, `dist/`, `coverage/`, `.eslintcache`, `.DS_Store`, `*.log`) so only source is versioned (`.gitignore:1-6`).
- `.prettierignore` excludes `node_modules/`, `coverage/`, `dist/`, and `bun.lock` from formatting, while `.prettierrc.json` fixes style to `endOfLine: lf`, `printWidth: 80`, `semi: true`, `singleQuote: false`, `trailingComma: all` (`.prettierignore:1-4`, `.prettierrc.json:2-6`).
- `AGENTS.md` is the canonical contributor contract: it names the repo `deer-workflow` at `https://github.com/deerwork-ai/deer-workflow`, mandates Bun with strict TypeScript, publishes as `@deerwork-ai/deer-workflow` with CLI `deer-workflow`, and keeps `run` as execution and `create` as the Agent-backed generator (`AGENTS.md:1-5`, `AGENTS.md:10-24`).
- `AGENTS.md` pins Codex CLI as the default Agent runtime with `--agent codex|claude|pi` selection, a read-only sandbox, stdout-only source emission, JSON-Lines-on-stderr / TUI event routing, and `--input` / `--input-file` / stdin input precedence (`AGENTS.md:25-45`).
- `CLAUDE.md` contains only `@AGENTS.md`, delegating all Claude guidance to the shared contract instead of duplicating it (`CLAUDE.md:1`).
- `eslint.config.js` (Flat Config: `eslint.configs.recommended` + `tseslint.configs.recommended` + `eslint-config-prettier`, ignoring `coverage/**`, `dist/**`, `node_modules/**`, enforcing `@typescript-eslint/consistent-type-imports`) and `lint-staged.config.js` (`*.{js,mjs,cjs,ts}` → `eslint --fix --max-warnings=0` + `prettier --write`; `*.{json,md,yaml,yml}` → `prettier --write`) enforce the pre-commit gates (`eslint.config.js:1-29`, `lint-staged.config.js:2-5`).
- `tsconfig.json` targets `ESNext` with `module: Preserve`, `moduleResolution: bundler`, `strict: true`, `noEmit: true`, `noUncheckedIndexedAccess`, path aliases `@deerwork-ai/deer-workflow` → `./src/index.ts` and `@deerwork-ai/deer-workflow/*` → `./src/*/index.ts`, including only `examples/**/*.ts`, `src/**/*.ts`, `tests/**/*.ts` (`tsconfig.json:2-21`).
- `README.zh-CN.md` is the Simplified Chinese mirror of the English README: code-first Graph Engineering positioning, `bun install --global @deerwork-ai/deer-workflow` install, `create` → `run --input` quickstart, `deep-research` / `blog-writer` examples, `bun run check` gate, and MIT license (`README.zh-CN.md:13-16`, `README.zh-CN.md:48-76`, `README.zh-CN.md:99-132`).
## 8. [[wiki/08-github|.github]]
**In one sentence:** The `.github/` component publishes the package to GitHub Packages when a release is published (or on manual dispatch) via a single Bun-based workflow.
## Key points
- The component consists of one workflow file, `.github/workflows/publish-github-package.yml` (.github/workflows/publish-github-package.yml:1).
- The workflow is named `Publish GitHub Package` (.github/workflows/publish-github-package.yml:1).
- It triggers on `release` events of type `published` and on `workflow_dispatch` (.github/workflows/publish-github-package.yml:3–6).
- It requests `contents: read` and `packages: write` permissions (.github/workflows/publish-github-package.yml:8–10).
- It serializes concurrent runs per ref with `concurrency.group: publish-github-package-${{ github.ref }}` and `cancel-in-progress: false` (.github/workflows/publish-github-package.yml:12–14).
- Its single `publish` job runs on `ubuntu-latest` (.github/workflows/publish-github-package.yml:16–18).
- The job checks out the release with `actions/checkout@v6`, sets up Bun `1.3.14` with `oven-sh/setup-bun@v2`, installs with `bun install --frozen-lockfile`, and gates publishing on `bun run check` (.github/workflows/publish-github-package.yml:20–33).
- Publishing runs `bun publish --access public --tolerate-republish --ignore-scripts` against the GitHub Packages registry `https://npm.pkg.github.com` authenticated with `secrets.GITHUB_TOKEN` (.github/workflows/publish-github-package.yml:35–40).
## 9. [[wiki/09-husky|.husky]]
**In one sentence:** The `.husky` component is a single `pre-commit` git hook that enforces local quality gates by running staged-file linting followed by a typecheck.
## Key points
- The `.husky` component consists of exactly one source file, `.husky/pre-commit` (.husky/pre-commit:1).
- The hook's first command runs staged-file checks via `bunx lint-staged` (.husky/pre-commit:1).
- The hook's second command runs the repository typecheck via `bun run typecheck` (.husky/pre-commit:2).
- The two commands run in fixed order: `bunx lint-staged` precedes `bun run typecheck` (.husky/pre-commit:1, .husky/pre-commit:2).
- No other hooks, scripts, or configuration files are present in this component beyond `.husky/pre-commit` (.husky/pre-commit:1).
## The system in five moves
1. Position the runtime as a code-first Dynamic Workflow engine where TypeScript owns control flow and replaceable CLI agents do semantic work, observable via TUI or JSONL.
2. Implement the runtime in `src/` with explicit-import flow primitives, pluggable Codex/Claude/Pi harnesses, sequenced events, a bridging runner, and stderr-safe logging.
3. Teach generation through the `workflow-creator` skill so agents emit statically-readable `meta`, safe orchestration, sandboxed prompts, and artifact-first outputs.
4. Demonstrate the pattern with `blog-writer` and `deep-research` examples that fan out, tolerate partial failure, and return compact metadata plus durable files.
5. Document, pin, and gate the whole thing with bilingual docs, stub-CLI test coverage, strict repo roots, a single publish workflow, and a pre-commit lint-plus-typecheck hook.
