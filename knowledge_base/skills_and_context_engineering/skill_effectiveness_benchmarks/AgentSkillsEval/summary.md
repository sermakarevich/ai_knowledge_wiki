# Technical Analysis: darkrishabh/agent-skills-eval

**Repository:** https://github.com/darkrishabh/agent-skills-eval
**Version analyzed:** 0.1.1
**Date:** 2026-10-19
**Wiki:** [[index]]

## 1. Overview

Problem space: Agent Skills (agentskills.io) defines a portable `SKILL.md` convention for injecting domain knowledge into agents, but shipping a skill provides no evidence that model behavior improves on a task (`README.md:30`). The primary user is a skill author or CI owner who needs a repeatable measurement of skill lift independent of any specific agent runtime (`README.md:34`).

How the repo addresses it: `agent-skills-eval` is a TypeScript SDK + CLI test runner that executes each eval twice — `with_skill` (skill body in context) and `without_skill` (baseline, skill stripped) — then has a judge model grade both outputs against the same assertions for a side-by-side report (`README.md:32`, `README.md:97`). A single invocation (`npx agent-skills-eval ./skills --target gpt-4o-mini --judge gpt-4o-mini --baseline --strict`) produces `agent-skills-workspace/iteration-1/` with `meta.json`, `benchmark.json`, per-eval `with_skill/` and `without_skill/` outputs, and `report/index.html` (`README.md:41`, `README.md:51`). Grading is pass/fail with cited assertion evidence; `--baseline` controls whether the comparison arm runs (`README.md:71`, `README.md:128`, `README.md:189`). The runner works with any OpenAI chat-completions-compatible endpoint, adds deterministic tool-call assertions, and emits portable JSON + JSONL artifacts (`README.md:73`, `README.md:74`, `README.md:75`).

## 2. High-Level Architecture

```
skills/ (.md + evals/*.json) ─► discoverSkills ─► loadSkill ─► runEval × modes
                                                            │                  ▼
CLI / evaluateSkills ─► target Provider ─► outputs ─► judge Provider ─► gradeOutputs
        │                       ▼                                              ▼
  consoleReporter /      writeRunArtifacts                               buildBenchmark
  jsonlReporter /                                                              ▼
  generateReport ◄── agent-skills-workspace/ (meta, grading, timing, benchmark, HTML)
```

Data-flow narrative (5 steps):

1. Discovery and validation: `discoverSkills` walks `root` for `SKILL.md`, applies `include`/`exclude` globs, and `loadSkill` parses frontmatter, references, scripts, and `evals/evals.json` cases, optionally enforcing agentskills.io frontmatter rules under `--strict` (`src/discover.ts:59-82`, `src/skill.ts:40-79`, `src/cli.ts:72`).
2. Fan-out execution: `evaluateSkills` builds `(skill, evalCase)` tasks and drains them through a bounded-concurrency FIFO worker pool (`concurrency` default 4), running `["with_skill"]` or both modes when `baseline: true` (`src/evaluate-skills.ts:142-152`, `src/evaluate-skills.ts:156`, `src/evaluate-skills.ts:171`).
3. Model calls: per mode, `runEval` constructs system/user prompts (skill injected only in `with_skill`), calls the target provider via `completeWithFallback`, and records raw output, timing, and prompts (`src/run-eval.ts:188-210`, `src/run-eval.ts:227-252`).
4. Grading: `gradeOutputs` sends rubric assertions to the judge LLM under a strict-JSON contract and evaluates `tool_assertions` deterministically locally with no judge call (`src/grade.ts:16-29`, `src/grade.ts:134-156`, `src/grade.ts:172-242`).
5. Materialization and reporting: `writeRunArtifacts` persists per-run files, `buildBenchmark` rolls up means/stddevs, and `consoleReporter` / `jsonlReporter` / `generateReport` project the same `suite-start` / `eval-start` / `eval-end` / `suite-end` event stream to console, JSONL, or offline HTML (`src/artifacts.ts:46-60`, `src/artifacts.ts:101-118`, `src/report.ts:27-38`, `src/console-reporter.ts:31-71`).

Persistent state lives on the filesystem under the configured `workspace` (default `./agent-skills-workspace`): per-skill `meta.json`, per-run `grading.json` / `timing.json` / `outputs/response.txt` / `prompts.json` / optional `tool_calls.json`, rolled-up `benchmark.json`, archived `.history/iteration-N/` copies, and `report/index.html` (`src/artifacts.ts:46-60`, `src/artifacts.ts:134-206`, `src/report.ts:27-38`, `docs/artifact-contract.md:11-28`). No database or server-side state exists; `CI=true` resets the iteration layout to `iteration-1` (`src/artifacts.ts:174-206`).

## 3. The Skill Eval Unit

Representation: a `Skill` is a directory containing `SKILL.md` (YAML frontmatter + Markdown instructions), optional `references/**/*.{md,mdx}` and `scripts/*` payloads, and `evals/evals.json` defining one or more eval cases plus optional `evals/files/*` attachments (`src/skill.ts:40-79`, `src/skill.ts:131-156`, `examples/basic-skill/SKILL.md:1-14`, `examples/basic-skill/evals/evals.json:1-17`).

Named kinds/types:

- `SkillRef` (`src/discover.ts:6-11`): `{name, dir, pluginName?, relPath}`; discovery skips `node_modules/.git/dist/.next`, stops descending at `SKILL.md`, and sorts by `relPath` (`src/discover.ts:59-82`).
- `Skill` (`src/types.ts:104-163`): `{name, description?, license?, compatibility?, metadata?, allowedTools?, dir, skillMd, references, scripts, evals, evalFilesDir?, defaults?}` with `SkillDefaults = {target?: {params?}, judge?: {params?}, tools?}`.
- `AgentSkillsEval` (`src/types.ts:26-66`): `{id?, name?, prompt, expected_output?, files?, assertions?, params?, tools?, tool_choice?, tool_assertions?}`; `prompt` is the only required field (`src/skill.ts:31-38`).
- `RunMode = "with_skill" | "without_skill"` (`src/types.ts:104-163`); modes derive from `baseline ? ["with_skill","without_skill"] : ["with_skill"]` (`src/evaluate-skills.ts:156-161`).
- Tool-assertion vocabulary (6 types): `tool-called`, `tool-not-called`, `tool-arg-equals`, `tool-arg-contains`, `tool-arg-matches`, `tool-call-count` with `min`/`max` (`src/skill.ts:31-38`, `src/grade.ts:172-242`).

Key queries: glob filtering over `relPath` where `**` maps to `.*` and `*` to `[^/]*`, `exclude` winning and empty `include` meaning all (`src/discover.ts:16-27`); per-skill `evalIds` subset selection that fails the run on missing IDs (`src/evaluate-skills.ts:19-83`, `README.md:196`); locating a skill's output via the parent of `skills[].benchmarkPath` or by discovering `meta.json` alongside `benchmark.json` rather than assuming fixed depth (`docs/artifact-contract.md:11-20`).

Verbatim snippet (`src/run-eval.ts:172-175`):

```ts
// Precedence (low → high): caller programmatic args, skill defaults, eval-level.
const effectiveTools: ToolDef[] | undefined =
  args.eval.tools ?? args.skill.defaults?.tools;
```

Verbatim snippet (`src/run-eval.ts:221-226`, paraphrased logic): `eval.assertions` if non-empty else `The output satisfies this expected output: ${expected_output}` else `[]`.

## 4. LLM / External Service Integration

The repo calls LLMs for both target execution and judging; there is no offline grading path for rubric assertions. Both roles accept any backend implementing the `Provider` interface or speaking the OpenAI chat-completions API (`README.md:73`, `src/provider.ts:55-61`, `src/openai-compatible-provider.ts:97-124`).

- Required calls: target `complete`/`completeChat` per (eval × mode); judge `complete`/`completeChat` per (eval × mode) when rubric assertions are non-empty (`src/run-eval.ts:188-210`, `src/grade.ts:157-170`).
- Optional/local calls: `tool_assertions` are graded locally via `getByPath`/`deepEqual` with no judge invocation (`src/grade.ts:172-242`).
- Provider: `OpenAICompatibleProvider.completeChat` POSTs `{model, messages, tools, tool_choice}` plus passthrough params to `{baseUrl}/chat/completions`, remaps `max_tokens` to `max_completion_tokens` for `o`-series/`gpt-5`, parses `tool_calls`, and retries 2 attempts with `backoffMs * attempt` (`src/openai-compatible-provider.ts:131-165`, `src/openai-compatible-provider.ts:233-243`).
- Env vars: `OPENAI_BASE_URL` (fallback for `baseUrl`), `OPENAI_API_KEY` (default for `apiKeyEnv`); the example config uses `OPENROUTER_API_KEY` with `https://openrouter.ai/api/v1` (`src/cli.ts:61-62`, `src/cli.ts:86-87`, `examples/agent-skills-eval.yaml:3-7`). Keys are never written to config; headers send `Authorization: Bearer <key>` plus `User-Agent: agent-skills-eval/<version>` (`src/openai-compatible-provider.ts:179-243`, `README.md:193`).
- Inference params: `targetParams`/`judgeParams` (e.g. `temperature: 0`) are config-only passthrough objects merged as caller args < skill `defaults` < eval `params` (`src/config.ts:34-35`, `src/run-eval.ts:176-186`, `examples/agent-skills-eval.yaml:13-23`).
- Experimental native runtimes (`AgentRuntime.probe/run`, `executeAgentRun`) are documented in `docs/runtime-foundation.md:1-5` and `src/agent-runtime.ts:1` as not wired into the CLI or `evaluateSkills`; they ship no adapter, judge, or CLI integration (`docs/runtime-foundation.md:98-111`).

## 5. The With-Skill vs Baseline Evaluation Pipeline

- `discoverSkills(root, {include?, exclude?})` (`src/discover.ts:59-82`): resolve root, recursive walk skipping `node_modules/.git/dist/.next`, record `hasEvals` and nearest `.claude-plugin/plugin.json` name, glob-filter `relPath`, return sorted `SkillRef[]`.
- `loadSkill(dir)` (`src/skill.ts:42-76`): split `SKILL.md` on leading `---\n` YAML block, keep `name/description/license/compatibility/metadata/allowed-tools`, collect `references` and `scripts`, parse `evals/evals.json` via `parseEval`/`parseTools`/`parseToolChoice`/`parseToolAssertions`/`parseParams`.
- `normalizeConfig(raw)` (`src/config.ts:116-146`) + `loadConfigFile(path)` (`src/config.ts:139-146`): merge CLI > config file > defaults; validate `layout`, `report`, `logging`, `concurrency`; parse `.json` with `JSON.parse`, else YAML via `js-yaml`.
- `evaluateSkills(args)` (`src/evaluate-skills.ts:19-83`): resolve `modes`, `workspaceLayout ?? "flat"`, `concurrency = Math.max(1, args.concurrency ?? 4)`, default `onEvent ?? consoleReporter()`; Phase 1 writes `<skillDir>/meta.json` and emits `suite-start` (`src/evaluate-skills.ts:177-214`); Phase 2 runs the FIFO `runPool` with `eval-start`/`eval-end` ordering per case (`src/evaluate-skills.ts:142-152`, `src/evaluate-skills.ts:219-224`); Phase 3 aggregates `buildBenchmark([])` for empty skills or per-mode pass-rate/timing/token accumulations and emits `suite-end` (`src/evaluate-skills.ts:227-288`).
- `runEval(args)` (`src/run-eval.ts:20-40`): resolve `effectiveTools/effectiveToolChoice/effectiveTargetParams/effectiveJudgeParams` (`src/run-eval.ts:172-186`); per mode compute `runDir = <evalRootDir ?? workspace/iteration-N>/<evalSlug>/<mode>` and `system = with_skill ? renderSkillSystemMessage(skill) : undefined` (`src/run-eval.ts:188-210`); call target via `completeWithFallback` (attachments only when `capabilities.attachments` and `systemRole` allow, else inline files as `<file>` XML); fall back assertions to `expected_output` (`src/run-eval.ts:221-226`); call `gradeOutputs`, `timingFrom`, `writeRunArtifacts` (`src/run-eval.ts:227-252`).
- `gradeOutputs(args)` (`src/grade.ts:16-29`): build strict-JSON judge prompt demanding verbatim assertion copies and concrete evidence (`src/grade.ts:134-156`); dispatch via `completeChat` when `capabilities.systemRole` else `complete` (`src/grade.ts:157-170`); fail closed on missing/unparseable results with one retry (`src/grade.ts:59-87`); grade tool assertions locally (`src/grade.ts:172-242`).
- `writeRunArtifacts(runDir, ...)` (`src/artifacts.ts:46-60`) + `buildBenchmark(runs)` (`src/artifacts.ts:101-118`): persist `timing.json`/`grading.json`/`outputs/response.txt`/`prompts.json`/`tool_calls.json`; aggregate `{mean, stddev}` at 6-decimal precision with `delta` only when baseline runs exist.
- `generateReport({workspace, output?, title?})` (`src/report.ts:27-38`): read flat layout, skip `report`/`.history`/dot dirs, sort failures-first, emit self-contained `<details>` HTML with no JS runtime (`src/report.ts:185-201`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `src/evaluate-skills.ts` | 353 | Orchestrates discovery, FIFO worker pool, `meta.json`, `benchmark.json`, `suite-*` events |
| `src/run-eval.ts` | ~252 | Per-eval dual-mode runner: prompt assembly, provider fallback, grading, artifact writes |
| `src/grade.ts` | 429 | Strict-JSON LLM judge plus deterministic local tool-assertion grader, fail-closed |
| `src/openai-compatible-provider.ts` | ~243 | OpenAI-compatible HTTP provider: body mapping, token remap, retries, usage parsing |
| `src/provider.ts` | ~81 | `Provider`/`ProviderResult`/`CompleteChatArgs` contracts and `createStaticProvider` stub |
| `src/skill.ts` | 400 | `SKILL.md` frontmatter parsing, strict validation, references/scripts/eval parsing |
| `src/discover.ts` | ~82 | Recursive skill discovery with ignore dirs and `include`/`exclude` glob matching |
| `src/artifacts.ts` | ~206 | Run-file writers, `buildBenchmark` aggregation, `flat`/`iteration`/`.history` layouts |
| `src/config.ts` | ~146 | Option types, CLI>file>default merge, YAML/JSON loading, field validation |
| `src/cli.ts` | ~171 | `agent-skills-eval [root]` definition, flag wiring, exit-code contract |
| `src/report.ts` | 525 | Static offline HTML report builder from flat-layout artifacts |
| `src/console-reporter.ts` | ~171 | Buffered atomic-block pretty console reporter with `Δ` baseline line |
| `src/jsonl-reporter.ts` | ~28 | `{ts, ...event}` JSONL event sink with file append and `close()` |
| `src/agent-runtime.ts` | ~151 | Experimental native-runner lifecycle, explicitly not wired to stable API |
| `src/types.ts` | ~163 | `AgentSkillsEval`, `Skill`, `SkillDefaults`, `RunMode`, progress-event types |
| `src/fs-utils.ts` | ~106 | `safeResolve`, `readAttachedFile`, `writeFileInside`, `slugify`, path helpers |
| `src/index.ts` | 56 | Public re-export surface only; no runtime logic |
| `examples/basic-skill/evals/evals.json` | 17 | Canonical one-eval fixture (`top-revenue-month`, February/18 assertions) |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `commander` | `^12.1.0` | CLI argument parsing and `agent-skills-eval` command definition |
| `js-yaml` | `^4.3.2` | YAML parsing for `SKILL.md` frontmatter and YAML config files |
| `@types/js-yaml` | `^4.0.9` | (dev) Type definitions for `js-yaml` |
| `@types/node` | `^26.6.3` | (dev) Node type definitions |
| `typescript` | `^7.0.2` | (dev) Typecheck and `src/**/*.ts` compilation to `dist` |

Engine requirement: `node >=18` (`package-lock.json:23-24`); binary entry `agent-skills-eval: dist/cli.js` (`package-lock.json:16-17`); CI matrix tests Node `[18, 20, 22]` with `npm ci`, `npm run typecheck`, `npm test`, `npm pack --dry-run` (`.github/workflows/ci.yml:18`). Lockfile pins `agent-skills-eval@0.1.1` MIT (`package-lock.json:2-3`).

## 8. CLI / Usage Surface

Entry points: `agent-skills-eval [root]` CLI (`src/cli.ts:52-54`); programmatic `evaluateSkills`, `runEval`, `gradeOutputs`, `generateReport`, `loadConfigFile`, `OpenAICompatibleProvider`, `consoleReporter`/`jsonlReporter` from `"agent-skills-eval"` (`src/index.ts:1-56`, `README.md:225`).

Commands:

| Invocation | Effect |
|---|---|
| `npx agent-skills-eval ./skills --target gpt-4o-mini --judge gpt-4o-mini --baseline --strict` | Canonical quickstart: dual-mode run with strict validation and HTML report (`README.md:40`) |
| `npx agent-skills-eval --config agent-skills-eval.yaml` | File-driven run; CLI flags override file values (`README.md:139`, `README.md:173`) |
| `npx agent-skills-eval --config agent-skills-eval.yaml --eval-id basic` | Iterate on one case (`README.md:212`) |
| `npm install agent-skills-eval` / `npx agent-skills-eval --help` | Install and help (`README.md:83`, `README.md:90`) |

Selected flags (`src/cli.ts:52-77`): `--config`, `--workspace` (default `./agent-skills-workspace`), `--baseline`, `--target`/`--judge` (default `gpt-4o-mini`, judge defaults to target), `--base-url`/`--api-key-env` (default `OPENAI_API_KEY`), `--include/--exclude` (repeatable globs), `--eval-id` (repeatable), `--concurrency` (default 4, positive int), `--report/--no-report`, `--layout iteration|flat`, `--strict`, `--log-format/--log-file/--verbose/--no-color/--report-title/--report-output`. Exit contract: write result JSON to stdout and set `process.exitCode = result.failed > 0 ? 1 : 0` (`src/cli.ts:170-171`).

Env-var table:

| Variable | Default / role |
|---|---|
| `OPENAI_API_KEY` | Default `apiKeyEnv`; key sent as `Authorization: Bearer` (`src/cli.ts:86-87`) |
| `OPENAI_BASE_URL` | Fallback for `baseUrl` when `--base-url` absent (`src/cli.ts:86-87`) |
| `OPENROUTER_API_KEY` | Example alternate key env with `https://openrouter.ai/api/v1` (`examples/agent-skills-eval.yaml:3-7`) |
| `CI` | When `true`, iteration layout resets to `iteration-1` (`src/artifacts.ts:174-206`) |
| `NO_COLOR` / `FORCE_COLOR` | Honor/force ANSI color in pretty reporter (`src/console-reporter.ts:31-71`) |

Config table (all optional; excerpt `README.md:187-210`, `src/config.ts:8-35`): `root`, `workspace`, `baseline`, `target`, `judge`, `baseUrl`, `apiKeyEnv`, `include`/`exclude`, `evalIds`, `concurrency`, `strict`, `layout`, `report` (`boolean|{enabled?,title?,output?}`), `logging` (`{format?,verbose?,color?,snippetLength?,file?}`), `targetParams`/`judgeParams` (config-only passthrough). Example: `root: ./examples`, `target: deepseek/deepseek-v4-flash-0731`, `judge: openai/gpt-4o-mini`, `include: ["basic-skill"]`, `concurrency: 2` (`examples/agent-skills-eval.yaml:1-23`).

## 9. Extensibility Points

- Custom model backend: implement `Provider` (`src/provider.ts:55-61`) — five fields plus `complete(prompt)`, optional `completeChat` — and pass as `target`/`judge` to `evaluateSkills` (`README.md:276`).
- Custom reporting/dashboard: subscribe to `onEvent` (`suite-start`/`eval-start`/`eval-end`/`suite-end`) or wrap `consoleReporter()`/`jsonlReporter({file})` (`src/evaluate-skills.ts:176-183`, `README.md:253`).
- Config loading: reuse `loadConfigFile`/`normalizeConfig` (`src/config.ts:139-146`) to build CI wrappers around file-driven runs.
- Tool-aware evals: extend eval JSON with `tools`/`tool_choice`/`tool_assertions` parsed by `parseTools`/`parseToolChoice`/`parseToolAssertions` and graded by `runToolAssertions` (`src/skill.ts:31-38`, `src/grade.ts:172-242`).
- Artifact adapters: consume `grading.json`/`timing.json`/`prompts.json`/`benchmark.json` per `docs/artifact-contract.md:33-79` as external packages (EvalPort/receipt integrations stay out of core).
- Native agent runtimes: implement `AgentRuntime.probe/run` and call `executeAgentRun` from `agent-skills-eval/experimental/runtime` (`docs/runtime-foundation.md:52-65`, `src/agent-runtime.ts:59-68`); not yet connected to CLI/`evaluateSkills` and therefore currently harness-only.

## 10. Limitations and Gotchas

- **Baseline comparability is unverified:** `baselineComparability` is hardcoded `'unverified'` and parallel `with_skill`/`without_skill` runs only assert matching starting bytes in tests; the harness does not control for model nondeterminism or cross-run contamination (`src/agent-runtime.ts:51-59`, `test/agent-runtime.test.mjs:41-68`).
- **`pass_rate` with zero assertions is 1, not proof of quality:** `pass_rate = passed/total` or `1` when empty, so ungraded evals look perfect; treat them as ungraded and retain the original eval definition to distinguish rubric rows from local tool rows (`docs/artifact-contract.md:33-45`, `src/grade.ts:134-156`).
- **Filesystem copies are not a sandbox:** the experimental runtime stages fixtures by copy/hash, rejects symlinks and reserved dirs, but provides no OS isolation; credentials must never appear in runtime info/events and verifiers run on disposable copies that callers must not conflate with proof of execution (`docs/runtime-foundation.md:41-48`, `docs/runtime-foundation.md:98-111`).
- **Judge is fail-closed and brittle by design:** unparseable judge JSON retries once then marks every assertion `passed: false` with `judge omitted this assertion result` handling per index; weak judges (e.g. same small model as target) increase false failures (`src/grade.ts:59-87`).
- **History handling destroys local continuity:** `flat` layout wipes the prior skill directory, `iteration` increments locally but `CI=true` pins `iteration-1`; adapters needing reproducibility must archive artifacts before reruns, and `timing.json` carries no cost while missing provider usage appears as zero (`docs/artifact-contract.md:26-28`, `docs/artifact-contract.md:47-50`).
- **Skill-payload leakage is the author's responsibility:** the harness excludes top-level `evals` and `.git` when staging skills but cannot catch answer material under other names; task fixtures must separately exclude `.git/.agents/.claude/.opencode/evals` (`docs/runtime-foundation.md:41-48`).

## 11. How It Compares to Alternatives

- OpenAI Evals: registry-based LLM evaluation framework with eval templates and graders; broader model-quality benchmarking, whereas `agent-skills-eval` is narrowly scoped to skill-lift (`with_skill` vs `without_skill`) with agentskills.io artifact conventions.
- EleutherAI `lm-evaluation-harness`: task-centric harness for perplexity/accuracy over standard benchmarks; deterministic metric focus, whereas this repo uses an LLM judge plus local tool assertions on author-defined prompts.
- UK AISI `Inspect`: agent-eval platform with solvers/scorers/sandboxes for agentic tasks; heavier execution model, whereas this repo defaults to single-turn chat-completions calls and only experiments with native runtimes.
- Ragas / LangSmith-style evaluators: RAG- and trace-oriented quality scorers (faithfulness, retrieval relevance); complementary assertion libraries, whereas this repo owns the runner, workspace layout, and static HTML report end to end.

Positioning: `agent-skills-eval` occupies the narrow skill-A/B niche — minimal-dependency, OpenAI-compatible, file-artifact-first proof that a `SKILL.md` changes model outputs — rather than competing as a general benchmark harness or hosted observability suite.

## Appendix: Selected Code Snippets

1. Provider contract (`src/provider.ts:55-61`):

```ts
export interface Provider {
  readonly name: string;
  readonly model: string;
  readonly capabilities?: ProviderCapabilities;
  complete(prompt: string): Promise<ProviderResult>;
  completeChat?(args: CompleteChatArgs): Promise<ProviderResult>;
}
```

2. Custom provider skeleton (`README.md:278`):

```ts
import type { Provider, ProviderResult } from "agent-skills-eval";

export const provider: Provider = {
  name: "my-provider",
  model: "my-model",
  async complete(prompt: string): Promise<ProviderResult> {
    return {
      provider: "my-provider",
      model: "my-model",
      output: "model output",
      latencyMs: 0,
      inputTokens: 0,
      outputTokens: 0,
      costUsd: 0,
    };
```

3. SDK quickstart (`README.md:225`):

```ts
import {
  OpenAICompatibleProvider,
  consoleReporter,
  evaluateSkills,
} from "agent-skills-eval";

const provider = new OpenAICompatibleProvider({
  baseUrl: "https://api.openai.com/v1",
  apiKey: process.env.OPENAI_API_KEY!,
  model: "gpt-4o-mini",
  providerName: "openai",
});

const result = await evaluateSkills({
  root: "./skills",
  workspace: "./agent-skills-workspace",
  baseline: true,
  concurrency: 4,
  workspaceLayout: "iteration",
  strict: true,
  target: { model: provider.model, provider },
  judge: { model: provider.model, provider },
  onEvent: consoleReporter(),
});
```

4. Minimal eval fixture (`examples/basic-skill/evals/evals.json:1-17`):

```json
{
  "skill_name": "basic-skill",
  "evals": [
    {
      "id": "top-revenue-month",
      "name": "top revenue month",
      "prompt": "Use the attached CSV to identify the month with the highest revenue.",
      "files": ["evals/files/revenue.csv"],
      "expected_output": "The response identifies February as the highest revenue month with revenue of 18.",
      "assertions": [
        "The output names February as the highest revenue month.",
        "The output includes the value 18."
      ]
    }
  ]
}
```
