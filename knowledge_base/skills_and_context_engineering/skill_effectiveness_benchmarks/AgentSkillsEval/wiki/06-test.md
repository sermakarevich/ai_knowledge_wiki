> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Test
**In one sentence:** The `test/` suite verifies the runner's isolation, artifact, CLI, grading, and HTTP contracts with mocked providers and fixture skills.
## Key points
- `test/agent-runtime.test.mjs` drives `executeAgentRun` with a fake `probe()`/`run` adapter to prove parallel `with_skill`/`without_skill` modes start from matching bytes and clean scratch dirs (test/agent-runtime.test.mjs:29-57).
- The same runtime suite proves verifier-created files cannot leak into target evidence or another verifier's copy, and that verifier crashes leave the frozen snapshot intact (test/agent-runtime.test.mjs:70-83, test/agent-runtime.test.mjs:167-175).
- Target failures, cooperative cancellation, and pre-abort/timeout paths retain partial `trace`/`snapshot` evidence while skipping verification and removing scratch work dirs (test/agent-runtime.test.mjs:85-113, test/agent-runtime.test.mjs:190-198).
- `test/cli.test.mjs` spawns `dist/cli.js` against a mock OpenAI HTTP server to check YAML-config runs, JSONL logging, report artifacts, and `--eval-id` filtering (test/cli.test.mjs:309-359, test/cli.test.mjs:361-409).
- `test/skills.test.mjs` uses mock `provider()`/`judgeProvider()` completions to cover `loadSkill`, `discoverSkills`, `gradeOutputs` fail-closed JSON handling, `buildBenchmark`, `runEval`, `evaluateSkills`, and local `runToolAssertions` (test/skills.test.mjs:481-499, test/skills.test.mjs:501-552, test/skills.test.mjs:715-740).
- `test/fs-utils.test.mjs` pins `slugify` semantics for separator runs, empty input, and 1M-character inputs, and `test/user-agent.test.mjs` pins the `User-Agent` header and explicit-override/retry behavior of `OpenAICompatibleProvider` (test/fs-utils.test.mjs:419-426, test/user-agent.test.mjs:754-783).
- `test/skills.test.mjs` is truncated in the source chunk after the `tool_assertions` case, so claims after `value: 45.75` are not covered here (test/skills.test.mjs:740).
---
## test/agent-runtime.test.mjs
Fixture setup creates an isolated temp root with `fixture/input.txt`, `skill/SKILL.md`, `skill/helper.mjs`, and `skill/evals/answers.json`:

```js
fs.writeFileSync(path.join(fixtureDir, 'input.txt'), 'original input');
fs.writeFileSync(path.join(dir, 'SKILL.md'), 'Use helper.mjs');
fs.writeFileSync(path.join(dir, 'helper.mjs'), 'console.log("helper")');
fs.writeFileSync(path.join(dir, 'evals', 'answers.json'), 'secret rubric');
return { root, fixtureDir, skill: { name: 'demo', dir }, mode: 'with_skill', prompt: 'perform task', outputDir: path.join(root, 'out') };
```
— test/agent-runtime.test.mjs:16-28

Fake runtime adapter (exact parameter/field names):

```js
function adapter(run = async () => completed()) {
  return {
    async probe() {
      return { name: 'fake', version: 'fixture-v1', adapterVersion: 'test-v1', model: null, configuration: 'explicit', skillDirectory: '.fake/skills', capabilities: { toolOutcomes: true, skillLoading: true }, limitations: ['Fixture adapter; global configuration and MCP state are not isolated'] };
    },
    run,
  };
}
```
— test/agent-runtime.test.mjs:29-36

Covered behaviors (each a `test(...)` case):

| Case | Asserts |
|---|---|
| `parallel modes start from matching task bytes and preserve source payloads` | `taskFiles` equal, `baselineComparability === 'unverified'`, skill `evals/` stripped, skill mutations and `input.txt` edits do not leak back (test/agent-runtime.test.mjs:41-68) |
| `verifier-created files cannot appear in target evidence or another verifier` | `changedFiles === []`, no `report.txt` in snapshot, statuses `['passed','failed']` (test/agent-runtime.test.mjs:70-83) |
| `target errors retain partial events and files, skip verification, and clean scratch` | `execution.status === 'failed'`, `changedFiles === ['partial.txt']`, verification `skipped` (test/agent-runtime.test.mjs:85-100) |
| `cooperative cancellation retains evidence and prevents verification` | `execution.status === 'cancelled'`, trace matches `/partial/` (test/agent-runtime.test.mjs:102-113) |
| `failed tool/skill outcomes remain failed and unknown usage stays absent` | `toolEvents[0].status === 'failed'`, `skillLoading.status === 'failed'`, no `usage` key in `run.json` (test/agent-runtime.test.mjs:115-126) |
| `existing artifact directories and directories overlapping inputs are rejected` | `EEXIST` and `disjoint` rejections, `keep.txt` preserved (test/agent-runtime.test.mjs:128-137) |
| `rejects native skill/config fixtures, invalid discovery paths, and symlink resources` | `reserved`, `relative`, and `Symlink` rejections plus `harness-error.json` (test/agent-runtime.test.mjs:139-151) |
| `unsafe target artifacts retain trace and terminal evidence without following links` | `execution.json` + `trace.jsonl` kept, scratch removed (test/agent-runtime.test.mjs:153-165) |
| `verifier failure does not mutate frozen target and subsequent checks still run` | statuses `['failed','passed']`, snapshot `input.txt` intact (test/agent-runtime.test.mjs:167-175) |
| `sequential reruns do not inherit previous target edits` | second run `changedFiles === ['leftover.txt']` (test/agent-runtime.test.mjs:177-188) |
| `pre-aborted runs create no artifacts and timeout outcomes stay distinct` | aborted run rejects `/abort/i` with no `outputDir`; `timed_out` status kept (test/agent-runtime.test.mjs:190-198) |
| `output aliases cannot bypass input overlap checks` | symlinked `outputDir` rejected with `/disjoint/` (test/agent-runtime.test.mjs:200-206) |

## test/cli.test.mjs
Helpers build a `basic-skill` fixture with `SKILL.md`, `evals/files/revenue.csv`, and `evals/evals.json` containing `top` and `bottom` evals, plus a mock OpenAI server distinguishing judge prompts (`Return STRICT JSON only`, `Assertions:`) from target prompts (test/cli.test.mjs:227-307).

Case 1 — `CLI runs from YAML config and writes JSONL logs plus report artifacts` (test/cli.test.mjs:309-359):

```yaml
root: "<root>"
workspace: "<workspace>"
baseline: true
target: mock-target
judge: mock-judge
baseUrl: "<mock.url>"
apiKeyEnv: MOCK_OPENAI_KEY
layout: iteration
strict: true
report:
  enabled: true
  title: CLI Test Report
logging:
  format: jsonl
  file: "<logFile>"
```
invoked as `dist/cli.js --config <configPath>` with `MOCK_OPENAI_KEY=test-key`; asserts `failed === 0`, `grading.json` and `report/index.html` exist, first JSONL event is `suite-start`, and `mock.requests.length >= 4` (test/cli.test.mjs:318-355).

Case 2 — `CLI filters eval cases by id` (test/cli.test.mjs:361-409), invoked with exact flags:

```
dist/cli.js <root> --workspace <workspace> --target mock-target --judge mock-judge --base-url <mock.url> --api-key-env MOCK_OPENAI_KEY --layout iteration --strict --no-report --log-format silent --eval-id bottom
```
asserts only `eval-bottom-month/with_skill/grading.json` exists, `mock.requests.length === 2`, and the request body contains `Find the bottom revenue month.` but not `Find the top revenue month.` (test/cli.test.mjs:368-405).

## test/fs-utils.test.mjs
Single case `slugify preserves naming semantics for separator runs and long input` importing `{ slugify }` from `../dist/fs-utils.js` (test/fs-utils.test.mjs:415-419):

```js
assert.equal(slugify(" --- Hello / WORLD ___ "), "hello-world");
assert.equal(slugify("---"), "item");
assert.equal(slugify("", "fallback"), "fallback");
assert.equal(slugify("a".repeat(100)), "a".repeat(64));
assert.equal(slugify(`a${"-".repeat(1_000_000)}b`), "a-b");
assert.equal(slugify("-".repeat(1_000_000)), "item");
```
— test/fs-utils.test.mjs:420-426

## test/skills.test.mjs
Mocks (exact names `toolCall`, `tempRoot`, `writeSkill`, `provider`, `judgeProvider`) (test/skills.test.mjs:450-499):

```js
function toolCall(name, parsedArguments) {
  return { type: "function", function: { name, arguments: JSON.stringify(parsedArguments) }, parsedArguments };
}
async complete(prompt) {
  this.prompts.push(prompt);
  return { provider: "mock", model: "mock-model", output, latencyMs: 25, inputTokens: 3, outputTokens: 4, costUsd: 0 };
}
```
— test/skills.test.mjs:450-492

Covered cases visible before truncation:

| Case | Asserts |
|---|---|
| `loadSkill reads spec files and safe attachment states` | `references[0].kind === 'text'`, script content, one eval (test/skills.test.mjs:501-509) |
| `discoverSkills finds nested skills and plugin names` | `pluginName === 'demo-plugin'`, `hasEvals === true` (test/skills.test.mjs:511-521) |
| `gradeOutputs returns spec grading JSON and fails closed` | unparseable judge output yields `failed === 1` with `/unparseable/` evidence (test/skills.test.mjs:523-539) |
| `buildBenchmark and ensureIterationDir follow spec shapes` | `delta.pass_rate === 0.5`, `time_seconds.mean === 1` (test/skills.test.mjs:541-552) |
| `runEval supports complete-only provider fallback and writes artifacts` | `---USER REQUEST---`, `<skill name=`, `<file path="evals/files/data.csv"` prompt markers; `grading.json` and `timing.json` written (test/skills.test.mjs:554-578) |
| `evaluateSkills produces spec workspace layout and summary` | `benchmark.run_summary.with_skill/without_skill` present; `outputs` dir exists (test/skills.test.mjs:580-597) |
| `evaluateSkills filters eval cases by string id` / `matches numeric eval ids from string filters` / `fails when eval id filters are missing` | `evalIds: ["case-b"]` / `["1"]` filtering, `/missing eval ids for skill partial-filter: missing/` rejection (test/skills.test.mjs:599-683) |
| `loadSkill normalizes mixed-shape assertions to strings` | `{ text }`, `{ value }`, `{ criterion }` normalize to strings (test/skills.test.mjs:685-713) |
| `loadSkill parses tool_assertions and runToolAssertions grades them locally` | truncated after `{ type: "tool-arg-equals", name: "compute_rushship_total", path: "total", value: 45.75 }`; remainder not in chunk (test/skills.test.mjs:715-740) |

Truncated file: `test/skills.test.mjs` is cut at chunk line 740 (`... (truncated, 11207 more characters)`); contents beyond the `tool_assertions` fixture are not summarized.

## test/user-agent.test.mjs
Case `HTTP requests identify the installed package, including retries and explicit overrides` reads `version` from `../package.json` and uses `OpenAICompatibleProvider` with `{ baseUrl, apiKey: 'test-key', retry: { attempts: 2, backoffMs: 0 } }` (test/user-agent.test.mjs:746-773):

```js
const expected = `agent-skills-eval/${version} (+https://github.com/darkrishabh/agent-skills-eval; node/${process.versions.node})`;
assert.equal(requests[0]['user-agent'], expected);
assert.equal(requests[1]['user-agent'], expected);
assert.equal(requests[1].authorization, 'Bearer test-key');
```
— test/user-agent.test.mjs:774-777

Explicit `extraHeaders` overrides (`User-Agent`, `user-agent`, `USER-AGENT` → `custom-eval-client`) are asserted on the last request after a `503` retry (test/user-agent.test.mjs:754-782).

**Covers:** `test/agent-runtime.test.mjs`, `test/cli.test.mjs`, `test/fs-utils.test.mjs`, `test/skills.test.mjs` (truncated), `test/user-agent.test.mjs`
