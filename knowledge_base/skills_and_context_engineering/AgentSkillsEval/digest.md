> [[index|Wiki]] | [[summary|Summary]]

# darkrishabh/agent-skills-eval — Digest

## 1. [[wiki/01-overview|Overview]]
**In one sentence:** `agent-skills-eval` is a test runner for Agent Skills that runs each eval twice — `with_skill` and `without_skill` — and has a judge model grade both outputs for a side-by-side report.
## Key points
- A test runner for [Agent Skills](https://agentskills.io): write a `SKILL.md`, drop in evals, and empirically test whether the skill improves the model (`README.md:9`, `README.md:11`).
- Core loop runs the same prompt twice — once `with_skill` loaded into context, once `without_skill` baseline — then a judge model grades both outputs (`README.md:32`).
- Quickstart is one CLI call pointing at a skills folder with `--target`, `--judge`, `--baseline`, `--strict`, producing a workspace with artifacts and a static HTML report (`README.md:41`, `README.md:48`).
- Each run writes `agent-skills-workspace/iteration-1/` with `meta.json`, `benchmark.json`, per-eval `with_skill/` and `without_skill/` outputs, and `report/index.html` (`README.md:51`).
- Judge grading is pass/fail with cited assertions, and the `--baseline` flag is what enables the comparison; without it only `with_skill` runs (`README.md:71`, `README.md:128`).
- Works out of the box with anything speaking the OpenAI chat API, plus deterministic tool-call assertions and portable JSON + JSONL artifacts (`README.md:73`, `README.md:75`).
- Implements the full agentskills.io spec: `SKILL.md` validation, `evals/evals.json`, official `iteration-N` layout, and frontmatter rules (`README.md:77`).

## 2. [[wiki/02-github|.github]]
**In one sentence:** The `.github` component defines issue/PR templates, dependency updates, and CI/docs/publish/security automation for the repo.
## Key points
- Bug-report form (`.github/ISSUE_TEMPLATE/bug_report.yml:9`) collects `summary`, `reproduction` (rendered as `shell`), `version`, and `logs or artifacts`, with `summary` and `reproduction` marked `required: true` (`.github/ISSUE_TEMPLATE/bug_report.yml:19`).
- Feature-request form (`.github/ISSUE_TEMPLATE/feature_request.yml:1`) collects `problem`, `proposal`, and `alternatives`, with `problem` and `proposal` marked `required: true` (`.github/ISSUE_TEMPLATE/feature_request.yml:12`).
- Pull-request template (`.github/PULL_REQUEST_TEMPLATE.md:5`) requires `Summary`, `Validation` with `npm test` and `npm pack --dry-run`, and `Notes` sections (`.github/PULL_REQUEST_TEMPLATE.md:7`).
- Dependabot config (`.github/dependabot.yml:1`) schedules weekly updates for `npm` (`directory: /`, `open-pull-requests-limit: 5`) and `github-actions` (`.github/dependabot.yml:7`).
- CI workflow (`.github/workflows/ci.yml:1`) runs on `pull_request` and `push` to `main` across Node `[18, 20, 22]` with `fail-fast: false`, executing `npm ci`, `npm run typecheck`, `npm test`, and `npm pack --dry-run` (`.github/workflows/ci.yml:18`).
- CodeQL workflow (`.github/workflows/codeql.yml:1`) is gated by `vars.CODEQL_ADVANCED_ENABLED == 'true'`, analyzes `actions` and `javascript-typescript` with `build-mode: none` and a 30-minute timeout (`.github/workflows/codeql.yml:10`).
- Docs workflow (`.github/workflows/pages.yml:1`) deploys `docs` to GitHub Pages on `push` to `main` touching `docs/**`, plus `workflow_dispatch`, using `pages: write` / `id-token: write` permissions (`.github/workflows/pages.yml:12`).
- Publish workflow (`.github/workflows/publish.yml:1`) runs on `release: [published]`, uses Node 22 with `registry-url: https://registry.npmjs.org`, and runs `npm publish --provenance --access public` with `NODE_AUTH_TOKEN: ${{ secrets.NPM_TOKEN }}` (`.github/workflows/publish.yml:22`).

## 3. [[wiki/03-docs|Docs]]
**In one sentence:** The `docs/` component documents evaluator artifact locations and semantics, the static marketing/quickstart site, and the experimental native-runtime contract without shipping runtime code itself.
## Key points
- `docs/artifact-contract.md` defines the JSON written by the provider-based evaluator, states adapters should pin the supported package version and validate required fields, and declares there is no embedded schema-version field or signed provenance (docs/artifact-contract.md:3-7).
- Skill output is located via the parent directory of the SDK result's `skills[].benchmarkPath` when available, otherwise by discovering `meta.json` alongside `benchmark.json` rather than assuming fixed depth, with `layout: iteration` single-skill, multi-skill, and `workspaceLayout: flat` path forms (docs/artifact-contract.md:11-20).
- Per-run records are `grading.json` (`assertion_results` of `{text, passed, evidence}` plus `summary` `{passed, failed, total, pass_rate}`), `timing.json` (`duration_ms`, `total_tokens` excluding judge work), `outputs/response.txt`, `prompts.json`, and optional `tool_calls.json`, with `pass_rate` as `passed / total` (1 when zero assertions) to be treated as ungraded rather than proof of quality (docs/artifact-contract.md:33-45).
- `benchmark.json` carries only a `run_summary` object where `with_skill` and optional `without_skill` each hold `pass_rate`, `time_seconds`, and `tokens` as `{mean, stddev}`, plus optional `delta` (with-skill mean minus without-skill mean), using equally-weighted completed runs, population stddev, six-decimal rounding, and no per-case results, cost, sample counts, or pass/fail flag (docs/artifact-contract.md:54-69).
- `docs/index.html` is the static site (`agent-skills-eval` title, `SDK and CLI for evaluating agentskills.io-style skills` description) with `Quickstart`, `Config`, `SDK`, `Skill Format`, and `Artifacts And Reports` sections plus `npm install agent-skills-eval` and `npx agent-skills-eval --config agent-skills-eval.yaml` hero commands (docs/index.html:5-30).
- `docs/runtime-foundation.md` is the first implementation slice of issue #38 exported from `agent-skills-eval/experimental/runtime` whose contracts are open for review and which is not wired into the existing CLI or `evaluateSkills` yet (docs/runtime-foundation.md:1-5).
- `docs/styles.css` provides only presentation for the static site (light `color-scheme`, `--bg: #fafafa`, `--accent: #0f766e`, hero/nav/grid/article/pre/footer rules and a 760px responsive breakpoint) with no runtime semantics (docs/styles.css:1-5, docs/styles.css:167-181).

## 4. [[wiki/04-examples|Examples]]
**In one sentence:** The `examples/` component provides a minimal runnable skill-plus-eval fixture that demonstrates how a SKILL.md, eval definition, CSV input, and runner YAML config fit together.
## Key points
- The component comprises 4 source files under `examples/`: a runner YAML, a SKILL.md, an evals JSON, and a CSV fixture (`examples/agent-skills-eval.yaml:1`, `examples/basic-skill/SKILL.md:1`, `examples/basic-skill/evals/evals.json:1`, `examples/basic-skill/evals/files/revenue.csv:1`).
- The runner config sets `root: ./examples` and `workspace: ./agent-skills-workspace` to scope execution to the examples tree (`examples/agent-skills-eval.yaml:1-2`).
- The runner config enables a baseline run (`baseline: true`) against `target: deepseek/deepseek-v4-flash-0731` with `judge: openai/gpt-4o-mini` via `baseUrl: https://openrouter.ai/api/v1` and `apiKeyEnv: OPENROUTER_API_KEY` (`examples/agent-skills-eval.yaml:3-7`).
- The runner config filters execution with `include: ["basic-skill"]`, `concurrency: 2`, `layout: iteration`, and `strict: true` (`examples/agent-skills-eval.yaml:8-12`).
- The runner config enables a titled report and pretty non-verbose logging, with deterministic `temperature: 0` for both target and judge (`examples/agent-skills-eval.yaml:13-23`).
- The `basic-skill` SKILL.md declares frontmatter `name: basic-skill`, `description: Summarize small CSV files and identify the highest revenue month`, `license: MIT`, `compatibility: Works with text-capable chat models`, and `metadata: {owner: example, domain: analytics}` (`examples/basic-skill/SKILL.md:1-8`).
- The eval `top-revenue-month` prompts `Use the attached CSV to identify the month with the highest revenue`, attaches `files: ["evals/files/revenue.csv"]`, and checks via `expected_output` and two `assertions` that the answer names February with value 18 (`examples/basic-skill/evals/evals.json:5-12`).
- The CSV fixture contains exactly three rows — January/12, February/18, March/15 — making February/18 the unambiguous expected winner (`examples/basic-skill/evals/files/revenue.csv:1-5`).

## 5. [[wiki/05-src|src]]
**In one sentence:** `src` is the eval-execution core that discovers `SKILL.md` skills, runs target-model cases in `with_skill` (and optional `without_skill` baseline) modes, grades outputs with an LLM judge plus deterministic tool assertions, and writes portable `benchmark.json` / per-run artifacts plus a static HTML report.
## Key points
- `evaluateSkills` discovers skills with evals, runs `["with_skill"]` or both modes when `baseline: true`, and drives them through a bounded-concurrency worker pool before writing `benchmark.json` and emitting `suite-start` / `suite-end` events (`src/evaluate-skills.ts:156`, `src/evaluate-skills.ts:142`, `src/evaluate-skills.ts:176-183`).
- `runEval` sends the skill body as a `system` message only in `with_skill` mode, merges inference params as caller args < skill `defaults` < eval `params`, falls back from `assertions` to `expected_output`, and persists each mode under `<eval-slug>/<mode>/` via `writeRunArtifacts` (`src/run-eval.ts:192`, `src/run-eval.ts:172-186`, `src/run-eval.ts:221-237`).
- `gradeOutputs` grades free-form rubric assertions with a strict-JSON LLM judge (`assertion_results` + recomputed summary, fail-closed on unparseable output) and grades `tool_assertions` locally with no judge (`src/grade.ts:16-29`, `src/grade.ts:134-135`, `src/grade.ts:172-173`).
- `OpenAICompatibleProvider.completeChat` POSTs `{model, messages, tools, tool_choice}` plus passthrough `params` to `{baseUrl}/chat/completions`, remaps `max_tokens` to `max_completion_tokens` for o-series / `gpt-5`, parses `tool_calls`, and retries 2 attempts with `backoffMs * attempt` (`src/openai-compatible-provider.ts:131-165`, `src/openai-compatible-provider.ts:233-243`).
- `artifacts.ts` writes `timing.json` + `grading.json` + `outputs/response.txt` + optional `prompts.json` / `tool_calls.json`, aggregates `buildBenchmark` means/stddevs with a `delta` only when `without_skill` runs exist, and manages `flat` vs `iteration` vs `.history/iteration-N` workspace layouts (`src/artifacts.ts:46-60`, `src/artifacts.ts:101-118`, `src/artifacts.ts:134-176`).
- Skill loading parses `SKILL.md` frontmatter (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`), collects `references/*.md|mdx` and `scripts/*`, and validates `evals/evals.json` cases (`prompt` required; `tools`, `tool_choice`, `tool_assertions`, `params` parsed); `discoverSkills` skips `node_modules/.git/dist/.next` and filters by `include`/`exclude` globs (`src/skill.ts:40-79`, `src/discover.ts:59-82`).
- The CLI (`agent-skills-eval [root]`) plus `normalizeConfig`/`loadConfigFile` resolve every flag from CLI > config file > built-in default, while `consoleReporter`, `jsonlReporter`, and `generateReport` render the same `suite-start` / `eval-start` / `eval-end` / `suite-end` event stream as colored console blocks, JSONL lines, or offline `<details>` HTML (`src/cli.ts:52-76`, `src/config.ts:116-146`, `src/report.ts:4-20`).
- `agent-runtime.ts` is an experimental native-runner lifecycle (`AgentRuntime.probe/run`, `PreparedAgentRun`, `AgentExecution`, `AgentRunResult` with `baselineComparability: 'unverified'`) that stages fixtures in an isolated scratch dir and is explicitly not wired into the stable `Provider` API (`src/agent-runtime.ts:7-14`, `src/agent-runtime.ts:51-59`, `src/agent-runtime.ts:126-138`).

## 6. [[wiki/06-test|Test]]
**In one sentence:** The `test/` suite verifies the runner's isolation, artifact, CLI, grading, and HTTP contracts with mocked providers and fixture skills.
## Key points
- `test/agent-runtime.test.mjs` drives `executeAgentRun` with a fake `probe()`/`run` adapter to prove parallel `with_skill`/`without_skill` modes start from matching bytes and clean scratch dirs (test/agent-runtime.test.mjs:29-57).
- The same runtime suite proves verifier-created files cannot leak into target evidence or another verifier's copy, and that verifier crashes leave the frozen snapshot intact (test/agent-runtime.test.mjs:70-83, test/agent-runtime.test.mjs:167-175).
- Target failures, cooperative cancellation, and pre-abort/timeout paths retain partial `trace`/`snapshot` evidence while skipping verification and removing scratch work dirs (test/agent-runtime.test.mjs:85-113, test/agent-runtime.test.mjs:190-198).
- `test/cli.test.mjs` spawns `dist/cli.js` against a mock OpenAI HTTP server to check YAML-config runs, JSONL logging, report artifacts, and `--eval-id` filtering (test/cli.test.mjs:309-359, test/cli.test.mjs:361-409).
- `test/skills.test.mjs` uses mock `provider()`/`judgeProvider()` completions to cover `loadSkill`, `discoverSkills`, `gradeOutputs` fail-closed JSON handling, `buildBenchmark`, `runEval`, `evaluateSkills`, and local `runToolAssertions` (test/skills.test.mjs:481-499, test/skills.test.mjs:501-552, test/skills.test.mjs:715-740).
- `test/fs-utils.test.mjs` pins `slugify` semantics for separator runs, empty input, and 1M-character inputs, and `test/user-agent.test.mjs` pins the `User-Agent` header and explicit-override/retry behavior of `OpenAICompatibleProvider` (test/fs-utils.test.mjs:419-426, test/user-agent.test.mjs:754-783).
- `test/skills.test.mjs` is truncated in the source chunk after the `tool_assertions` case, so claims after `value: 45.75` are not covered here (test/skills.test.mjs:740).

## 7. [[wiki/07-top-level-files|top-level-files]]
**In one sentence:** The top-level files define the repo's editor formatting rules, ignored build paths, locked npm dependency tree and package metadata, security reporting policy, and TypeScript compiler configuration.
## Key points
- `.editorconfig` sets `root = true` and enforces UTF-8, LF line endings, and trailing-whitespace trimming for all files (`.editorconfig:1`, `.editorconfig:4`, `.editorconfig:9`).
- `.editorconfig` mandates 2-space indentation with a final newline on every file (`.editorconfig:7-8`).
- `.gitignore` excludes `dist`, `node_modules`, `*.log`, and `agent-skills-workspace` from version control (`.gitignore:1-4`).
- `package-lock.json` pins the package as `agent-skills-eval@0.1.1` (MIT) with runtime dependencies `commander ^12.1.0` and `js-yaml ^4.3.2` and a `bin` entry at `dist/cli.js` (`package-lock.json:2-3`, `package-lock.json:12-13`, `package-lock.json:16-17`).
- `package-lock.json` declares dev dependencies on `@types/js-yaml`, `@types/node`, and `typescript ^7.0.2` with an `engines` requirement of `node >=18` (`package-lock.json:19-21`, `package-lock.json:23-24`).
- `SECURITY.md` limits security fixes to the latest published version and requires private reports (email or GitHub private reporting) with affected version, reproduction steps, and impact (`SECURITY.md:3-5`, `SECURITY.md:7-11`, `SECURITY.md:13-17`).
- `SECURITY.md` warns that the tool reads local skill files and sends prompts, file contents, and optional tool definitions to the model provider (`SECURITY.md:21-22`).
- `tsconfig.json` targets `ES2022` with `NodeNext` module resolution, `strict` mode, and `src/**/*.ts` compiled to `dist` from `src` root (`tsconfig.json:2`, `tsconfig.json:5-6`, `tsconfig.json:11-12`, `tsconfig.json:17`).

## The system in five moves
1. Ship a SKILL.md plus evals and prove lift by running every prompt twice — with_skill in context versus without_skill baseline — for a judge-graded side-by-side report.
2. Drive runs from one CLI/SDK surface with YAML config, OpenAI-compatible providers, bounded-concurrency orchestration, strict frontmatter validation, and portable JSON/JSONL artifacts plus a static HTML report.
3. Ground the demo in the minimal basic-skill fixture — runner YAML, SKILL.md, evals.json, and a three-row CSV where February/18 is the unambiguous winner.
4. Execute through the src core — discovery, single-eval runner, strict-JSON judge plus local tool assertions, workspace layouts, reporters — with an experimental native runtime kept unwired from the stable Provider API.
5. Verify with mocked-provider and fixture-skill tests covering isolation, artifacts, CLI, grading, and HTTP contracts, backed by CI/typecheck/pack automation and docs that pin artifact semantics.
6. Package as a spec-compliant, formatted, and locked TypeScript repo whose top-level files fix editor rules, ignores, dependencies, security policy, and compiler config.
