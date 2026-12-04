[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# src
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
---
## CLI entry (`src/cli.ts`)
Verbatim:
```
program
  .name("agent-skills-eval")
  .description("Evaluate agentskills.io-style skills and write portable benchmark artifacts")
  .argument("[root]", "Directory to scan for SKILL.md files", ".")
```
(`src/cli.ts:52-54`)

| Flag | Meaning / default |
|---|---|
| `--config <path>` | YAML or JSON config file (`src/cli.ts:56`) |
| `--workspace <path>` | Artifact workspace, default `./agent-skills-workspace` (`src/cli.ts:57`, `src/cli.ts:82`) |
| `--baseline` | Run both `with_skill` + `without_skill` modes (`src/cli.ts:58`) |
| `--target <model>` / `--judge <model>` | Model names; judge defaults to target; defaults `gpt-4o-mini` (`src/cli.ts:59-60`, `src/cli.ts:83-84`) |
| `--base-url <url>` / `--api-key-env <name>` | Gateway URL (or `OPENAI_BASE_URL`) and key env (default `OPENAI_API_KEY`); both required (`src/cli.ts:61-62`, `src/cli.ts:86-87`, `src/cli.ts:104-109`) |
| `--include/--exclude <glob>`, `--eval-id <id>` | Skill relPath globs and eval-id restriction, repeatable (`src/cli.ts:63-66`) |
| `--concurrency <number>` | Eval cases in parallel, default `4`, must be positive int (`src/cli.ts:67`, `src/cli.ts:93`, `src/cli.ts:113-115`) |
| `--report` / `--no-report` | HTML report toggle, default true (`src/cli.ts:68-69`, `src/cli.ts:96`) |
| `--layout <iteration\|flat>` | Artifact layout; CLI default `iteration` (`src/cli.ts:71`, `src/cli.ts:94`) |
| `--strict` | Validate frontmatter before running (`src/cli.ts:72`) |
| `--log-format <pretty\|jsonl\|silent>`, `--log-file`, `--verbose`, `--no-color`, `--report-title`, `--report-output` | Logging/reporting controls wired to `config.logging` (`src/cli.ts:73-77`, `src/cli.ts:99-102`) |

Exit contract (verbatim): `process.stdout.write(...)` the result JSON and `process.exitCode = result.failed > 0 ? 1 : 0` (`src/cli.ts:170-171`).

## Config (`src/config.ts`)
Verbatim excerpt:
```
export type LogFormat = "pretty" | "jsonl" | "silent";
export type WorkspaceLayout = "flat" | "iteration";
```
(`src/config.ts:5-6`)

| Key | Type / rule |
|---|---|
| `root`, `workspace`, `target`, `judge`, `baseUrl`, `apiKeyEnv` | optional strings (`src/config.ts:8-15`) |
| `baseline`, `strict` | optional booleans (`src/config.ts:10`, `src/config.ts:19`) |
| `include`, `exclude`, `evalIds` | string arrays (`src/config.ts:16-18`) |
| `concurrency` | finite number (`src/config.ts:19`) |
| `layout` | `"flat"` \| `"iteration"` else throw (`src/config.ts:21`, `src/config.ts:77-81`) |
| `report` | `boolean` \| `{enabled?, title?, output?}` (`src/config.ts:22-26`, `src/config.ts:89-98`) |
| `logging` | `{format?, verbose?, color?, snippetLength?, file?}`; color must be `true/false/"auto"` (`src/config.ts:27-33`, `src/config.ts:100-114`) |
| `targetParams`, `judgeParams` | passthrough objects (`src/config.ts:34-35`, `src/config.ts:71-75`) |

`loadConfigFile` resolves the path, throws `config file not found` when missing, parses `.json` with `JSON.parse` and anything else as YAML via `js-yaml load`, then returns `normalizeConfig(raw)` (`src/config.ts:139-146`).

## Discovery and skill loading (`src/discover.ts`, `src/skill.ts`)
`SkillRef` (verbatim):
```
export interface SkillRef {
  name: string;
  dir: string;
  pluginName?: string;
  relPath: string;
}
```
(`src/discover.ts:6-11`)

- `discoverSkills(root, {include?, exclude?})` walks from `path.resolve(root)`, skips dirs named `node_modules`, `.git`, `dist`, `.next`, stops descending once a `SKILL.md` is found, records `hasEvals = existsSync(<dir>/evals/evals.json)`, resolves `pluginName` from the nearest `.claude-plugin/plugin.json`, and returns results sorted by `relPath` (`src/discover.ts:59-82`).
- Glob matching converts `**` to `.*` and `*` to `[^/]*` and tests the posix-normalized relPath; `exclude` wins, empty `include` means all (`src/discover.ts:16-27`).
- `skill.ts` splits `SKILL.md` on a leading `---\n` YAML block, keeps `name`, `description`, `license`, `compatibility`, string-only `metadata`, and `allowed-tools` (`src/skill.ts:42-76`).
- Strict validation errors include `SKILL.md must start with YAML frontmatter`, `frontmatter.name is required`, name max 64 chars and `^[a-z0-9]+(?:-[a-z0-9]+)*$`, name must match parent dir, `description` required max 1024, `compatibility` 1–500 when present (`src/skill.ts:79-111`).
- References are `references/**/*.{md,mdx}` via `REFERENCE_EXTENSIONS = new Set([".md", ".mdx"])`; scripts are `scripts/*` files read with `readAttachedFile` when `includeScriptBodies` else a shebang-only manifest (`src/skill.ts:40`, `src/skill.ts:131-156`).
- Each eval case requires a non-empty `prompt` string; `assertions` accepts `string` or `{text|value|criterion}`; `tools`/`tool_choice`/`tool_assertions`/`params` use `parseTools` / `parseToolChoice` / `parseToolAssertions` / `parseParams` with six tool-assertion types `tool-called`, `tool-not-called`, `tool-arg-equals`, `tool-arg-contains`, `tool-arg-matches`, `tool-call-count` (`src/skill.ts:31-38`, `src/types.ts:26-42`).

## Orchestration (`src/evaluate-skills.ts`)
`EvaluateSkillsArgs` exact parameter names: `root`, `workspace`, `baseline?`, `target: {model, provider}`, `judge: {model, provider}`, `include?`, `exclude?`, `evalIds?`, `targetParams?`, `judgeParams?`, `onEvent?`, `onLog?`, `loop?`, `workspaceLayout?`, `strict?`, `report?`, `reportTitle?`, `reportOutput?`, `concurrency?` (`src/evaluate-skills.ts:19-83`).
Key behavior:
- `modes = baseline ? ["with_skill","without_skill"] : ["with_skill"]`; `workspaceLayout ?? "flat"`; `iteration` layout calls `allocateIterationWorkspace`, `flat` uses `args.workspace` directly (`src/evaluate-skills.ts:156-161`).
- Default observability: `onEvent ?? (onLog ? undefined : consoleReporter())` (`src/evaluate-skills.ts:176-183`); `concurrency = Math.max(1, args.concurrency ?? 4)` (`src/evaluate-skills.ts:171`).
- Phase 1 writes `<skillDir>/meta.json` with `{name, slug, relPath, target, judge, modes, generated_at}` and emits `suite-start` in discovery order (`src/evaluate-skills.ts:177-214`).
- Phase 2 flattens `(skill, evalCase)` tasks into a shared-FIFO `runPool` (each worker `shift()`s the queue until drained); completion order is non-deterministic but `eval-start` strictly precedes `eval-end` per case (`src/evaluate-skills.ts:142-152`, `src/evaluate-skills.ts:219-224`).
- Empty-eval skills immediately write `buildBenchmark([])` and emit `suite-end`; otherwise per-mode `passRate/durationMs/tokens` accumulate and `suite-end` fires when `completed === skill.evals.length` (`src/evaluate-skills.ts:227-288`).

## Single-eval runner (`src/run-eval.ts`)
`RunEvalArgs` exact names: `skill`, `eval`, `modes`, `target`, `judge`, `workspace`, `iteration`, `gradingPrompt?`, `index?`, `evalRootDir?`, `targetParams?`, `judgeParams?`, `onEvent?` (`src/run-eval.ts:20-40`).
Verbatim precedence rule:
```
// Precedence (low → high): caller programmatic args, skill defaults, eval-level.
const effectiveTools: ToolDef[] | undefined =
  args.eval.tools ?? args.skill.defaults?.tools;
```
(`src/run-eval.ts:172-175`) with `effectiveToolChoice = eval.tool_choice ?? (tools?.length ? "auto" : undefined)`, `effectiveTargetParams = mergeParams(targetParams, defaults.target.params, eval.params)`, `effectiveJudgeParams = mergeParams(judgeParams, defaults.judge.params)` (`src/run-eval.ts:176-186`).
Per mode: `runDir = <evalRootDir ?? workspace/iteration-N>/<evalSlug>/<mode>`; `system = mode === "with_skill" ? renderSkillSystemMessage(skill) : undefined`; target called via `completeWithFallback` (uses `completeChat` + attachments only when `capabilities.attachments` and `systemRole` allow, else inlines files as `<file>` XML and merges system into the user text) (`src/run-eval.ts:188-210`).
`renderSkillSystemMessage` (verbatim skeleton): `<skill name="...">`, `<description>`, `<instructions>` + `skillMd`, optional `<references>` / `<scripts>`, `</skill>` (`src/run-eval.ts:170-192`).
Assertions fallback (verbatim logic): `eval.assertions` if non-empty else `` `The output satisfies this expected output: ${expected_output}` `` else `[]` (`src/run-eval.ts:221-226`); then `gradeOutputs(...)`, `timingFrom(completion)` (`total_tokens = inputTokens + outputTokens`, `duration_ms = latencyMs`), and `writeRunArtifacts` with `prompts {system, user, judgePrompt, fileCount, tools, tool_choice}` (`src/run-eval.ts:227-252`).

## Grading (`src/grade.ts`)
`GradeOutputsArgs` exact names: `modelOutput`, `outputFiles?`, `assertions`, `toolCalls?`, `toolAssertions?`, `judge {model, provider}`, `judgeParams?`, `gradingPrompt?` (`src/grade.ts:16-29`).
- Judge prompt demands `STRICT JSON only` with shape `{"assertion_results":[{"text":"...","passed":true,"evidence":"..."}],"summary":{...}}`, requires copying every assertion verbatim, concrete evidence per PASS, no benefit of the doubt, and recomputes `summary` caller-side (`passed/total`, `pass_rate = passed/total` or `1` when empty) (`src/grade.ts:134-156`).
- `callJudge` prefers `provider.completeChat({system: "You are a strict JSON-only evaluator.", user: prompt, params})` when `capabilities.systemRole` exists, else `provider.complete(prompt)` (`src/grade.ts:157-170`).
- Failure handling is fail-closed: missing `assertion_results` throws; omitted per-index results become `{passed: false, evidence: "judge omitted this assertion result"}`; unparseable judge JSON retries once with `Previous response was not parseable JSON...` then maps every assertion to `passed: false` (`src/grade.ts:59-87`).
- Deterministic tool assertions graded locally via `getByPath` (dot/bracket path), order-insensitive `deepEqual` for objects but order-sensitive for arrays, and per-type rules (`tool-called`, `tool-not-called`, `tool-arg-equals`, `tool-arg-contains`, `tool-arg-matches`, `tool-call-count` with `min`/`max`) (`src/grade.ts:172-242`).

## Providers (`src/provider.ts`, `src/openai-compatible-provider.ts`)
`Provider` interface (verbatim):
```
export interface Provider {
  readonly name: string;
  readonly model: string;
  readonly capabilities?: ProviderCapabilities;
  complete(prompt: string): Promise<ProviderResult>;
  completeChat?(args: CompleteChatArgs): Promise<ProviderResult>;
}
```
(`src/provider.ts:55-61`) where `ProviderResult = {provider, model, output, latencyMs, inputTokens, outputTokens, costUsd, error?, toolCalls?}` and `CompleteChatArgs = {system?, user, model?, attachments?, tools?, toolChoice?, params?}` (`src/provider.ts:33-53`).
`OpenAICompatibleProvider`:
- `capabilities = { systemRole: true, attachments: false, toolCalls: true }`; constructor takes either `(name, baseUrl, apiKey, model?, options?)` or `({...providerName?, baseUrl, apiKey, model?, maxTokens?, temperature?, extraHeaders?, timeoutMs?, retry?})` (`src/openai-compatible-provider.ts:97-124`).
- Caller `params` always win over constructor `maxTokens`/`temperature`; `max_tokens` is renamed to `max_completion_tokens` for tails matching `/^o\d/` or `gpt-5` (`src/openai-compatible-provider.ts:149-175`).
- Request body is `{model, messages: [system?, user], ...params, tools?, tool_choice?}` with `tool_choice ?? "auto"` when tools exist; headers merge `extraHeaders` + `User-Agent: agent-skills-eval/<version> (...)` + `Authorization: Bearer <key>`; fetch targets `${baseUrl}/chat/completions` with optional `AbortController` timeout and `attempts ?? 2` / `backoffMs ?? 1500` linear backoff (`src/openai-compatible-provider.ts:179-243`).
- `usage.prompt_tokens/completion_tokens` become `inputTokens/outputTokens`; `usage.costs.prompt/completion` sum to `costUsd`; `choices[0].message.tool_calls` with a `function.name` parse into `{id, type: "function", function: {name, arguments}, parsedArguments?}` (unparseable JSON yields `parsedArguments: undefined`); any throw becomes `{output: "", error: message}` (`src/openai-compatible-provider.ts:197-226`).
- `createStaticProvider(output, partialResult?)` returns a stub `Provider` named `static`/`static-model` for tests (`src/provider.ts:63-81`).

## Artifacts and workspaces (`src/artifacts.ts`)
`writeRunArtifacts(runDir, timing {total_tokens, duration_ms}, grading, rawOutput, outputFiles?, prompts?, toolCalls?)` writes `timing.json`, `grading.json`, `outputs/response.txt`, plus `prompts.json` and `tool_calls.json` when present, then `writeFileInside(outputs, ...)` for extras (`src/artifacts.ts:46-60`).
`RunPrompts` exact fields: `system?`, `user`, `judgePrompt?`, `fileCount`, `tools?`, `tool_choice?` (`src/artifacts.ts:20-33`).
`buildBenchmark(runs)` aggregates `with_skill` always and adds `without_skill` + `delta {pass_rate, time_seconds, tokens}` only when baseline runs exist; stats are `{mean, stddev}` rounded to 6 decimals over `passRate`, `durationMs/1000`, `tokens` (`src/artifacts.ts:101-118`).

| Helper | Behavior |
|---|---|
| `ensureSkillWorkspaceDir(workspace, slug)` | Resolves `<workspace>/<slug>`, wipes it if present, recreates empty; this is the canonical current-run dir (`src/artifacts.ts:134-142`) |
| `allocateHistoryIteration(workspace)` | Creates monotonically increasing `<workspace>/.history/iteration-N/` from max existing `iteration-\d+` (`src/artifacts.ts:149-165`) |
| `snapshotSkillToHistory(skillDir, historyDir, slug)` | `cpSync` recursive to `<historyDir>/<slug>` (`src/artifacts.ts:167-172`) |
| `ensureIterationDir` (deprecated) / `allocateIterationWorkspace` | Legacy `iteration-N` layout; `CI=true` pins `iteration-1` (`src/artifacts.ts:174-206`) |

## Reporters and HTML report (`src/console-reporter.ts`, `src/jsonl-reporter.ts`, `src/report.ts`)
- `consoleReporter({color?: "auto"|boolean, verbose?, out?, snippetLength? = 200})` buffers per `(skill, evalIndex, mode)` and flushes one atomic block on `eval-end`; non-verbose clips to one line via `clip()`, verbose prints full system/user/output/judge prompt; color honors `NO_COLOR` / `FORCE_COLOR` / TTY; suite-end prints `with_skill X% vs without_skill Y%` with `Δ` pass-rate/time/tokens when baseline exists (`src/console-reporter.ts:31-71`, `src/console-reporter.ts:118-171`).
- `jsonlReporter({out?, file?})` writes `{ts: isoString, ...event}` per line, appending to `file` when set; `close()` ends the stream (`src/jsonl-reporter.ts:7-28`).
- `generateReport({workspace, output? = <workspace>/report, title? = "Agent Skills Eval report", target?, judge?})` reads the flat layout `<workspace>/<skill-slug>/{meta.json, benchmark.json, eval-*/{with_skill,without_skill}/{grading.json, timing.json, prompts.json, outputs/response.txt}}`, skips `report`/`.history`/dot dirs, sorts skills failures-first, emits one self-contained HTML file with `<details>` collapsibles and no JS runtime (`src/report.ts:27-38`, `src/report.ts:4-20`, `src/report.ts:185-201`).

## Native runtime, files, types, public API (`src/agent-runtime.ts`, `src/fs-utils.ts`, `src/types.ts`, `src/index.ts`)
- `agent-runtime.ts` header: `Experimental native-runtime lifecycle. Not wired into the stable Provider API.` (`src/agent-runtime.ts:1`); `RuntimeInfo = {name, version|null, adapterVersion|null, model|null, configuration: "explicit"|"inherited", skillDirectory, capabilities {toolOutcomes, skillLoading}, limitations[]}` (`src/agent-runtime.ts:7-18`); `AgentExecution = {status: completed|failed|timed_out|cancelled, output, error?, toolEvents[], skillLoading, usage?}` (`src/agent-runtime.ts:27-34`); `executeAgentRun({runtime, fixtureDir, skill {name, dir}, mode, prompt, outputDir, signal?, verification?})` rejects symlinks/special files, disjoint-output violations, reserved fixture dirs (`.git`, `.agents`, `.claude`, `.opencode`, `evals`), and fixture/`skillDirectory` collisions, records JSONL trace events, always writes `execution.json` + `target/` snapshot + `run.json`, and verifies against a copy (`src/agent-runtime.ts:59-68`, `src/agent-runtime.ts:126-151`).
- `fs-utils.ts`: `DEFAULT_MAX_FILE_BYTES = 64 * 1024`; `toPosixPath`/`pathToPosix`/`normalizePosix` split on `path.sep`; `safeResolve` returns `null` when escaping root; `readAttachedFile` yields `{path, content, kind: text|binary-skipped|missing|too-large, bytes?}` (null-byte probe over first 4096 bytes, truncation at max bytes); `writeFileInside` throws on escape; `slugify` lowercases, collapses `[^a-z0-9]+` to `-`, trims dashes, caps 64 chars (`src/fs-utils.ts:5-30`, `src/fs-utils.ts:45-106`).
- `types.ts`: `AgentSkillsEval = {id?, name?, prompt, expected_output?, files?, assertions?, params?, tools?, tool_choice?, tool_assertions?}`; `SkillDefaults = {target?: {params?}, judge?: {params?}, tools?}`; `Skill = {name, description?, license?, compatibility?, metadata?, allowedTools?, dir, skillMd, references, scripts, evals, evalFilesDir?, defaults?}`; progress events `suite-start | eval-start | eval-end | suite-end` with `RunMode = "with_skill" | "without_skill"` (`src/types.ts:26-66`, `src/types.ts:104-163`).
- `index.ts` only re-exports types and functions (`discoverSkills`, `evaluateSkills`, `generateReport`, `gradeOutputs`/`runToolAssertions`, `jsonlReporter`, `loadConfigFile`/`normalizeConfig`, `OpenAICompatibleProvider`, `runEval`, `loadSkill`, `createStaticProvider`, artifact helpers, `consoleReporter`); it defines no runtime logic (`src/index.ts:1-56`).

Truncated in chunk: `src/evaluate-skills.ts` (353 lines stated) was cut after Phase-3 history/report aggregation (`... (truncated, 740 more characters)`); `src/grade.ts` (429 lines) was cut mid-`tool-arg-matches` (`... (truncated, 3495 more characters)`); `src/report.ts` (525 lines) was cut mid-`renderSkillSection` (`... (truncated, 9689 more characters)`); `src/skill.ts` (400 lines) was cut mid-`parseEval` (`... (truncated, 3810 more characters)`). Claims above cover only the visible portions; cut tails are not described.

**Covers:** `src/agent-runtime.ts`, `src/artifacts.ts`, `src/cli.ts`, `src/config.ts`, `src/console-reporter.ts`, `src/discover.ts`, `src/evaluate-skills.ts`, `src/fs-utils.ts`, `src/grade.ts`, `src/index.ts`, `src/jsonl-reporter.ts`, `src/openai-compatible-provider.ts`, `src/provider.ts`, `src/report.ts`, `src/run-eval.ts`, `src/skill.ts`, `src/types.ts`
