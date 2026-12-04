[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs
**In one sentence:** The `docs/` component documents evaluator artifact locations and semantics, the static marketing/quickstart site, and the experimental native-runtime contract without shipping runtime code itself.
## Key points
- `docs/artifact-contract.md` defines the JSON written by the provider-based evaluator, states adapters should pin the supported package version and validate required fields, and declares there is no embedded schema-version field or signed provenance (docs/artifact-contract.md:3-7).
- Skill output is located via the parent directory of the SDK result's `skills[].benchmarkPath` when available, otherwise by discovering `meta.json` alongside `benchmark.json` rather than assuming fixed depth, with `layout: iteration` single-skill, multi-skill, and `workspaceLayout: flat` path forms (docs/artifact-contract.md:11-20).
- Per-run records are `grading.json` (`assertion_results` of `{text, passed, evidence}` plus `summary` `{passed, failed, total, pass_rate}`), `timing.json` (`duration_ms`, `total_tokens` excluding judge work), `outputs/response.txt`, `prompts.json`, and optional `tool_calls.json`, with `pass_rate` as `passed / total` (1 when zero assertions) to be treated as ungraded rather than proof of quality (docs/artifact-contract.md:33-45).
- `benchmark.json` carries only a `run_summary` object where `with_skill` and optional `without_skill` each hold `pass_rate`, `time_seconds`, and `tokens` as `{mean, stddev}`, plus optional `delta` (with-skill mean minus without-skill mean), using equally-weighted completed runs, population stddev, six-decimal rounding, and no per-case results, cost, sample counts, or pass/fail flag (docs/artifact-contract.md:54-69).
- `docs/index.html` is the static site (`agent-skills-eval` title, `SDK and CLI for evaluating agentskills.io-style skills` description) with `Quickstart`, `Config`, `SDK`, `Skill Format`, and `Artifacts And Reports` sections plus `npm install agent-skills-eval` and `npx agent-skills-eval --config agent-skills-eval.yaml` hero commands (docs/index.html:5-30).
- `docs/runtime-foundation.md` is the first implementation slice of issue #38 exported from `agent-skills-eval/experimental/runtime` whose contracts are open for review and which is not wired into the existing CLI or `evaluateSkills` yet (docs/runtime-foundation.md:1-5).
- `docs/styles.css` provides only presentation for the static site (light `color-scheme`, `--bg: #fafafa`, `--accent: #0f766e`, hero/nav/grid/article/pre/footer rules and a 760px responsive breakpoint) with no runtime semantics (docs/styles.css:1-5, docs/styles.css:167-181).
---
## Artifact contract
Locating a skill's output follows these verbatim layouts (docs/artifact-contract.md:15-20):
```
- CLI default, `layout: iteration`, one skill:
  `<workspace>/iteration-N/<eval-slug>/<mode>/grading.json`.
- Iteration layout, multiple skills:
  `<workspace>/iteration-N/<skill-slug>/<eval-slug>/<mode>/grading.json`.
- SDK default, `workspaceLayout: flat`:
  `<workspace>/<skill-slug>/<eval-slug>/<mode>/grading.json`.
```
`meta.json` lives at the parent of the eval directories and contains `name`, `slug`, `relPath`, `target`, `judge`, `modes`, and `generated_at` (docs/artifact-contract.md:22-24). `Modes` are `with_skill` and optionally `without_skill`; slugs are sanitized labels, not persistent globally unique IDs (docs/artifact-contract.md:24-26). Flat layout replaces the prior skill directory, iteration layout increments locally but resets to `iteration-1` when `CI=true`, and adapters should archive artifacts before a subsequent run if historical reproducibility matters (docs/artifact-contract.md:26-28).
Per-run records (docs/artifact-contract.md:33-38):

| File | Fields / interpretation |
|---|---|
| `grading.json` | `assertion_results`: array of `{text: string, passed: boolean, evidence: string}`; `summary`: `{passed, failed, total, pass_rate}`. Counts are assertion counts. |
| `timing.json` | `duration_ms`, `total_tokens` for the target provider, excluding judge work. |
| `outputs/response.txt` | Target output text; provider errors can appear as `ERROR: ...`. |
| `prompts.json` | `user`, optional `system`, optional `judgePrompt`, `fileCount`, optional `tools`, optional `tool_choice`. |
| `tool_calls.json` | Optional nonempty array of `{id?, type: "function", function: {name, arguments}, parsedArguments?}`. `arguments` is a JSON string from the provider and can be malformed; `parsedArguments` is optional. |

Grading rows do not label rubric versus local tool assertions, so the original eval definition must be retained to classify them rather than labeling every row an LLM judge result, and a captured tool call records a request, not independent proof the operation succeeded (docs/artifact-contract.md:42-45). Token/cost completeness depends on the provider, missing usage may appear as zero, `timing.json` holds no cost amount, and adapters must not manufacture billing data, signatures, generation hashes, or judge sample hashes (docs/artifact-contract.md:47-50). Adapter policy keeps EvalPort and receipt-format integrations as external packages, maps each mode into its own result set carrying mode and source artifact paths as metadata, preserves raw rows when the destination format is lossy, validates against the destination's current schema in the adapter project, and treats imports as declarations rather than cryptographically attested executions (docs/artifact-contract.md:72-79). Artifact tests use deterministic fixture providers to validate serialization, not model quality (docs/artifact-contract.md:81-83).
## Static site
The hero declares `Open source evaluator for Agent Skills` and `Evaluate agentskills.io-style skills from a CLI, SDK, or CI workflow`, with lead text stating it runs skill-aware and baseline model calls, grades with a judge model, writes portable artifacts, and publishes static reports without a larger benchmark app (docs/index.html:21-27). Install and run commands are verbatim (docs/index.html:29-30, docs/index.html:41-52):
```
npm install agent-skills-eval
npx agent-skills-eval --config agent-skills-eval.yaml
```
```
OPENAI_BASE_URL=https://api.openai.com/v1 \
OPENAI_API_KEY=... \
npx agent-skills-eval ./skills \
  --target gpt-4o-mini \
  --judge gpt-4o-mini \
  --baseline \
  --strict
```
YAML config keys are exact (docs/index.html:59-80):

| Key | Example value |
|---|---|
| `root` | `./skills` |
| `workspace` | `./agent-skills-workspace` |
| `baseline` | `true` |
| `target` | `gpt-4o-mini` |
| `judge` | `gpt-4o-mini` |
| `baseUrl` | `https://api.openai.com/v1` |
| `apiKeyEnv` | `OPENAI_API_KEY` |
| `evalIds` | `["basic"]` |
| `concurrency` | `4` |
| `layout` | `iteration` |
| `strict` | `true` |
| `report.enabled` / `report.title` | `true` / `Agent Skills Report` |
| `logging.format` / `logging.verbose` | `pretty` / `false` |
| `targetParams.temperature` / `judgeParams.temperature` | `0` / `0` |

CLI flags override config values (docs/index.html:58). SDK usage imports exactly `OpenAICompatibleProvider`, `consoleReporter`, `evaluateSkills` from `"agent-skills-eval"` and calls `evaluateSkills` with `root`, `workspace`, `baseline`, `workspaceLayout: "iteration"`, `strict`, `target: { model, provider }`, `judge: { model, provider }`, `onEvent: consoleReporter()` (docs/index.html:84-107). Skill format shows `SKILL.md` frontmatter keys `name`, `description`, `license` and `evals/evals.json` shape `{evals: [{id, prompt, files, assertions}]}` with the verbatim `basic` / `Find the highest revenue month.` / `evals/files/revenue.csv` example (docs/index.html:114-137). Artifacts section states runs produce the official `iteration-N` layout with prompts, outputs, timings, grading, optional tool calls, benchmarks, and static HTML report, rooted at `agent-skills-workspace/iteration-1/meta.json`, `benchmark.json`, `eval-basic/with_skill/{prompts.json, timing.json, grading.json, outputs/response.txt}`, and `without_skill/...` (docs/index.html:141-159).
## Runtime foundation
The slice builds on PR #25 (OpenCode SDK sessions, delegated-work handling, real repository fixture) and PR #35 (explicit native execution, isolated workspaces, raw traces, deterministic checks), implementing only the common lifecycle; neither adapter is copied or replaced and the OpenCode adapter may retain its SDK/server transport (docs/runtime-foundation.md:8-19). The boundary assigns `AgentRuntime.probe()` to describe runtime/adapter versions, model, configuration profile, discovery directory, observation capabilities, and limitations, while `run(prepared, signal)` owns the agent loop, sessions/processes, cancellation, receives a run-owned directory, prompt, skill path (with-skill only), and synchronous `recordEvent` sink, must record native and harness-continuation events as they occur, never put credentials in info/events, and must terminate owned work before settling without writing afterwards (docs/runtime-foundation.md:22-30). `executeAgentRun` owns six steps verbatim (docs/runtime-foundation.md:32-39): (1) copying declared task fixtures into a unique workspace, (2) copying skill payloads for with-skill mode preserving top-level helper files and executable permissions while excluding top-level `evals` and `.git`, (3) persisting raw events and terminal status, (4) capturing target snapshot and file hashes before verification, (5) running each verifier on its own disposable copy, (6) saving versioned `run.json` and cleaning temporaries. Task and skill inputs stay separate; task fixtures must exclude top-level `.git`, `.agents`, `.claude`, `.opencode`, `evals`; the declared skill directory must contain only agent-accessible payload since excluding `evals` cannot catch answer material under other names; symlinks/special files are rejected; and `outputDir` must be new and not overlap an input directory even via symlink alias (docs/runtime-foundation.md:41-48). Adapter-facing call is verbatim (docs/runtime-foundation.md:52-65):
```ts
import { executeAgentRun, type AgentRuntime } from 'agent-skills-eval/experimental/runtime';
async function evaluateOne(runtime: AgentRuntime) {
  return executeAgentRun({
    runtime,
    fixtureDir: './fixtures/task-only',
    skill: { name: 'review', dir: './skills/review' },
    mode: 'with_skill',
    prompt: 'Review the supplied project.',
    outputDir: './runs/case-1-with-skill',
  });
}
```
The caller repeats with `mode: 'without_skill'` and a different output directory using the same fixed fixture source and compares `taskFiles` hashes (docs/runtime-foundation.md:67-70). `run.json` holds runtime identity/limitations, execution status, native tool outcomes, skill-loading observations, optional usage, initial/target hashes, changed paths (including deletions and executable-bit changes), and independent verification results; `target/` is the saved pre-verification state, `trace.jsonl` holds adapter events, `execution.json` preserves the terminal result even if snapshot capture fails, and harness failures write `harness-error.json` and reject (docs/runtime-foundation.md:74-81). Verifier success does not change `execution.status`, `changedFiles`, or `targetFiles`; verifiers are skipped after target failure/timeout/cancellation; each starts from the same target state so dependent steps must be grouped in one verifier (docs/runtime-foundation.md:83-88). Tool events keep `attempted/succeeded/failed/unknown` states, failed skill-loading is not success, missing usage stays absent, adapters use `unknown` where observation is unavailable, and the harness does not authenticate adapter events (docs/runtime-foundation.md:90-94). Limits state filesystem copies are not an OS sandbox, baseline comparability is always `unverified`, cancellation is cooperative, and the slice ships no native OpenCode/Codex/Claude adapter, preflight, CLI integration, judge, grader, report integration, git-history fixture, scheduler, or quota with synchronous copy/hash for small fixtures only (docs/runtime-foundation.md:98-111).
## Stylesheet
`docs/styles.css` sets `:root` tokens `--bg: #fafafa`, `--fg: #171717`, `--muted: #666`, `--line: #dedede`, `--panel: #fff`, `--accent: #0f766e`, `--accent-dark: #115e59`, `--code: #111827` with `color-scheme: light` (docs/styles.css:1-10). It styles `body` (Inter/system font stack, `line-height: 1.55`), `.hero` (gradient plus inline SVG grid background, `border-bottom`), `.nav`/`.brand`/`.links`, `.hero-inner`/`.eyebrow`/`h1`/`lead`/`.commands code`, `main`/`section`, `.grid.two` (`repeat(2, minmax(0, 1fr))`), `article`, `pre`, inline `code`, and `footer` (docs/styles.css:12-65). The single responsive rule collapses `.nav` to a column, `.grid.two` to `1fr`, and adjusts `.hero-inner` padding at `max-width: 760px` (docs/styles.css:167-181).
**Covers:** `docs/artifact-contract.md`, `docs/index.html`, `docs/runtime-foundation.md`, `docs/styles.css`
