> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# tests
**In one sentence:** `tests/` is the `bun:test` validation suite that pins every runtime surface — agent CLIs, `create`/`run`/`skill` commands, events, flow graph, logging, runner, TUI, and examples — with stub CLIs and temp-dir fixtures.
## Key points
- Agent suites stub the real CLIs with temp `*-stub.ts` scripts driven via `command: process.execPath, commandArgs: [stubPath]` and assert text, schema, failure, and missing-CLI paths (`tests/agents/claude-agent.test.ts:149-155`, `tests/agents/codex-agent.test.ts:280-286`, `tests/agents/pi-agent.test.ts:651-657`).
- `ClaudeAgent` tests cover `mock: hello` text return, `structured_output` schema parsing, `ClaudeAgentError` with `exitCode` 1, non-JSON rejection, and `ClaudeCliNotFoundError` install hints (`tests/agents/claude-agent.test.ts:76-147`).
- `CodexAgent` tests cover text return, `--output-schema` JSON parsing, `CodexAgentError` with `exitCode` 7 plus `stderr`, and `CodexCliNotFoundError` install/login guidance (`tests/agents/codex-agent.test.ts:216-278`).
- `PiAgent` tests cover ephemeral print runs, terminating-tool schema runs, sandbox allowlists (`read-only` vs `workspace-write`), workspace-policy confinement with symlink escape, abort propagation, reserved-flag rejection, malformed JSONL, and per-run `model`/`env` overrides (`tests/agents/pi-agent.test.ts:427-649`).
- CLI suites spawn the real entry `src/cli.ts` via `Bun.spawn([process.execPath, cliPath, ...args])` and assert exit codes, stdout/stderr splits, and event sequences for `create`, `run`, and `skill install` (`tests/cli/create.test.ts:928-955`, `tests/cli/run.test.ts:1131-1153`, `tests/cli/skill.test.ts:1313-1336`).
- Flow/runner/events/logging suites assert ordering and isolation semantics: `parallel` order plus `null` on failure, `pipeline` per-item `null` and no global barrier, `WorkflowRunner` 9-event JSONL sequence with `workflow:meta`, emitter `sequence`/`timestamp`/freeze/unsubscribe, and async-local log-sink isolation (`tests/flow/parallel.test.ts:1526-1563`, `tests/flow/pipeline.test.ts:1573-1631`, `tests/runner/workflow-runner.test.ts:1995-2093`, `tests/events/emitter.test.ts:1356-1394`, `tests/logging/log.test.ts:1856-1918`).
- TUI and example suites pin rendering and safety: `renderTerminalMarkdown` headings/lists/quotes/links, wrapping, control-char stripping, CJK columns; `TerminalUI` task/next-step/failure/TTY/`NO_COLOR`/dashboard behavior; deep-research schema compatibility, escaped HTML without `javascript:` links, `saveHtmlReport` dedup, and OS `presentationCommand` (`tests/tui/markdown.test.ts:2108-2168`, `tests/tui/terminal-ui.test.ts:2194-2510`, `tests/examples/deep-research.test.ts:1414-1516`).
---
## Agents (`tests/agents/`)
Stub pattern shared by all three suites (`tests/agents/claude-agent.test.ts:23-74`):
```ts
beforeAll(async () => {
  temporaryDirectory = await mkdtemp(
    join(tmpdir(), "deer-workflow-claude-agent-test-"),
  );
  stubPath = join(temporaryDirectory, "claude-stub.ts");
  await writeFile(stubPath, `...`, "utf8");
});
afterAll(async () => {
  await rm(temporaryDirectory, { recursive: true, force: true });
});
function createStubAgent(): ClaudeAgent {
  return new ClaudeAgent({
    command: process.execPath,
    commandArgs: [stubPath],
    cwd: temporaryDirectory,
  });
}
```
Claude stub branches on prompt (`tests/agents/claude-agent.test.ts:31-67`): `"fail"` → `{type: "result", subtype: "error", is_error: true, result: "mock failure"}` exit 1; `"not-json"` → `not json` exit 0; `--json-schema` present → `{type: "result", subtype: "success", result: JSON.stringify({ok: true, prompt}), structured_output: {ok: true, prompt}}`, else `mock: ${prompt}`. Assertions (`tests/agents/claude-agent.test.ts:106-129`): failure preserves `exitCode` 1 and `message` containing `mock failure`; non-JSON message contains `non-JSON`; missing command expects `npm install -g @anthropic-ai/claude-code` and `claude auth login` (`tests/agents/claude-agent.test.ts:131-146`).

Codex stub (`tests/agents/codex-agent.test.ts:181-210`) reads stdin prompt, honors `--output-last-message <path>` and `--output-schema`, exits 7 with `mock failure` on `"fail"`, exits 8 on missing output path, and writes `JSON.stringify({ok: true, prompt})` vs `` mock: ${prompt} `` via `Bun.write(outputPath, body)`. Assertions: `exitCode` 7 with `stderr` containing `mock failure` (`tests/agents/codex-agent.test.ts:246-257`); missing CLI message contains `npm install -g @openai/codex`, `codex login`, and `Codex CLI and Codex Desktop are separate installations` (`tests/agents/codex-agent.test.ts:259-277`).

Pi stub (`tests/agents/pi-agent.test.ts:310-421`) enforces `--no-session`, `--print`, `--mode json` + `--extension` with `"required":["ok","prompt"]` schema check, and emits JSONL `agent_start` → `tool_execution_end` (`toolName: "deer_workflow_final_response"`, `details: {ok: true, prompt}`) → `agent_end`. Special prompts: `"fail"` exit 7, `"wait-for-abort"` sleeps 10s, `"inspect-args"` echoes `args` JSON, `"inspect-runtime"` echoes `{args, cwd, base, removed}`, `"inspect-policy"` loads the workspace-policy extension and probes `write`/`edit` on allowed/outside/symlink paths. Key assertions:

| Case | Expectation |
|---|---|
| `sandbox: "read-only"` on `inspect-args` | args contain `--no-extensions`, `["--tools", "read,grep,find,ls"]`, no `bash`/`edit`/`write` (`tests/agents/pi-agent.test.ts:506-521`) |
| `sandbox: "workspace-write"` on `inspect-policy` | `["--tools", "read,grep,find,ls,edit,write"]`, `allowed` undefined, `outside.block`/`symlink.block` true with `outside the writable roots` (`tests/agents/pi-agent.test.ts:523-559`) |
| `extraArgs: ["--tools", "bash"]` | rejects with `reserved Pi CLI option: --tools` (`tests/agents/pi-agent.test.ts:572-582`) |
| `malformed-jsonl` + schema | rejects with `invalid JSON Event Stream` (`tests/agents/pi-agent.test.ts:584-600`) |
| abort | `controller.abort(reason)` propagates same `reason` (`tests/agents/pi-agent.test.ts:561-570`) |
| per-run overrides | `--model run-model` not `base-model`, no `--no-session`, `cwd` is `realpath(temporaryDirectory)`, `PI_TEST_BASE` is `run`, `PI_TEST_REMOVE` deleted (`tests/agents/pi-agent.test.ts:602-636`) |
| missing CLI | message contains `@earendil-works/pi-coding-agent@0.84.1`, `pi auth check`, `pi --version` (`tests/agents/pi-agent.test.ts:470-486`) |

## CLI (`tests/cli/`)
`create` builds `codex`/`claude`/`pi` executable stubs asserting read-only invocation (`tests/cli/create.test.ts:674-783`): codex requires `--skip-git-repo-check` and `--sandbox read-only`; claude requires `--json-schema` and `--permission-mode plan`; pi requires `--mode json` + `--extension` and `--tools read,grep,find,ls,deer_workflow_final_response`. CLI cases (`tests/cli/create.test.ts:789-926`):

| Args | Expectation |
|---|---|
| `["create", "Research", "three", "markets"]` | exit 0, empty stderr, starts `/* Generating a DeerFlow Dynamic Workflow with Codex */`, contains `$workflow-creator` and `skills/workflow-creator/SKILL.md`, ends `--- USER REQUEST ---\nResearch three markets`, not fenced (`` ``` ``) |
| `["create"]` + stdin `Build a release verification Workflow` | exit 0, ends with stdin prompt |
| `["create", "--agent", "claude", ...]` / `["create", "--agent=pi", ...]` | `/* ... with Claude */` / `/* ... with Pi */` headers |
| `["create"]` no stdin | exit 1, `The create command requires a prompt argument or stdin.` |
| `["create", "--agent", "claude", "--help"]` / `["--help"]` | contains `deer-workflow create [--agent codex\|claude\|pi]` |
| `["agent", ...]` | exit 1, `Unknown command: agent` |
| `buildRunCommand({topic})` | `` deer-workflow run ./workflow.ts --input '{"topic":"Agent workflows"}' `` with `'\''` quoting for `What's new` |

`run` fixture (`tests/cli/run.test.ts:977-1011`): `echo.ts` (`phase("Echo")`, `log("Returning CLI input")`, returns `{input: args, depth: context.depth}`), `failing.ts` (throws `workflow failed`), `input.json` (`{source: "file"}`). Cases (`tests/cli/run.test.ts:1017-1129`): inline `--input` → `{input: {source: "inline"}, depth: 0}` plus stderr event types `[workflow:start, workflow:phase:start, log, workflow:phase:end, workflow:end]`; `--input-file`; stdin JSON; `--print` moves events to stdout (stderr empty, every `sequence > 0`); `-p` on failure keeps events on stdout `[workflow:start, workflow:error]` with `workflow failed` on stderr; `--input {invalid` → exit 1, `Invalid JSON from --input`, no events.

`skill` cases (`tests/cli/skill.test.ts:1187-1303`): `installWorkflowCreatorSkill(sourceDirectory, homeDirectory)` copies `SKILL.md` into `~/.agents/skills/workflow-creator` and `~/.claude/skills/workflow-creator` (`installed`), skips missing `~/.claude/skills` (`skipped`); CLI `["skill", "install"]` with `HOME` override prints `Installed or updated workflow-creator Skill:` plus `Skipped missing Skill directories:`; `runSkillCommand([])` → `The skill command requires a subcommand.`; `["remove"]` → `Unknown skill command: remove`; `["install", "--global"]` → `Unknown skill install option: --global`; install help mentions `~/.agents/skills`, `~/.claude/skills`, `Pi 0.84.1 discovers ~/.agents/skills`. Shared harness:
```ts
async function runCli(args: readonly string[], stdin = "") {
  const subprocess = Bun.spawn([process.execPath, cliPath, ...args], {
    cwd: projectDirectory, stdin: "pipe", stdout: "pipe", stderr: "pipe",
  });
  subprocess.stdin.write(stdin);
  subprocess.stdin.end();
  const [stdout, stderr, exitCode] = await Promise.all([
    new Response(subprocess.stdout).text(),
    new Response(subprocess.stderr).text(),
    subprocess.exited,
  ]);
  return { stdout: stdout.trim(), stderr: stderr.trim(), exitCode };
}
```
(`tests/cli/run.test.ts:1131-1153`); `parseEventLines` keeps only lines starting with `{` and `JSON.parse`s each (`tests/cli/run.test.ts:1155-1161`).

## Events (`tests/events/emitter.test.ts`)
With `eventContext = {workflowId: "workflow-1", depth: 0, scriptPath: "/tmp/workflow.ts"}` (`tests/events/emitter.test.ts:1350-1354`): first `emit({type: "workflow:start", ...eventContext})` yields `sequence` 1, valid `timestamp`, frozen object; `unsubscribe()` stops the second `workflow:end` from delivery and `listenerCount` returns 0 (`tests/events/emitter.test.ts:1357-1378`). `createJsonEventWriter((line) => lines.push(line))` serializes exactly one compact line per event with no embedded `\n` round-tripping to the emitted event (`tests/events/emitter.test.ts:1380-1393`).

## Examples (`tests/examples/deep-research.test.ts`)
Imports `deepResearchReportSchema, presentationCommand, renderHtmlReport, researchDiscoverySchema, researchFindingSchema, saveHtmlReport` from `../../examples/deep-research/workflow` (`tests/examples/deep-research.test.ts:1405-1412`): schemas contain no `"format":"uri"` (Codex-compatible) (`tests/examples/deep-research.test.ts:1415-1425`); `renderHtmlReport` with `Agents & <Workflows>` title produces `<!DOCTYPE html>` with `--paper:#f4f1eb`, `--cobalt:#0a4ecb`, `hero`/`evidence-board`/`report-section` classes, `01 / Market signal`, `id="theme-toggle"`/`id="toc"`/`id="filter"`, escaped `Agents &amp; &lt;Workflows&gt;`, and no `href="javascript:`, `<link `, `<img `, `>Research question<`, `>Evidence synthesis<` (`tests/examples/deep-research.test.ts:1427-1470`); `saveHtmlReport(html, requestedPath)` returns the absolute path and dedups to `result-2.html` on collision (`tests/examples/deep-research.test.ts:1472-1500`); `presentationCommand(path, platform)` maps `darwin→open`, `linux→xdg-open`, `win32→explorer.exe` (`tests/examples/deep-research.test.ts:1502-1515`).

## Flow (`tests/flow/`)
`parallel` (`tests/flow/parallel.test.ts:1526-1563`): `completionOrder` proves concurrency (`["fast", "slow"]` while results stay `["first", 2]`); sync and async throws both become `null` (`["ok", null, null]`); `parallel([])` → `[]`.
`pipeline` (`tests/flow/pipeline.test.ts:1573-1631`): stages receive `(value, original, index)` (`["0:2:20", "1:3:30"]`); fast item reaches stage 2 before slow item finishes stage 1 (no global barrier); failing item yields `null` and skips later stages (`[11, null, 31]`, `secondStageItems` `[1, 3]`); no stages returns originals.
`workflow` (`tests/flow/workflow.test.ts:1789-1846`): `phase("Analyze")` outside context throws `PhaseContextError`; `workflow(rootWorkflowPath, {value: 42})` returns `{args, depth: 0, phase: "Analyze"}` and clears `getWorkflowContext()`; nested `{scriptPath: parentWorkflowPath}` resolves relative to parent with `depth` 1 and string `parentId`; deeper than one level rejects `WorkflowNestingError`; missing `default`/`run` export rejects `WorkflowLoadError`; bad meta throws `meta.name must be kebab-case`; non-JSON-safe `exampleArgs` throws `meta.exampleArgs must contain only JSON-safe values`.

## Logging (`tests/logging/log.test.ts`)
`withLogSink((message) => messages.push(message), () => { log("Research started"); log("Research finished"); })` routes exactly those messages (`tests/logging/log.test.ts:1857-1869`); concurrent `Promise.all` + `Bun.sleep(10)` sinks stay isolated (`first` vs `second`) (`tests/logging/log.test.ts:1871-1893`); nested `withLogSink` restores the parent (`outer-before`/`outer-after` vs `inner`) (`tests/logging/log.test.ts:1895-1913`); `log("   ")` throws `TypeError` (`tests/logging/log.test.ts:1915-1917`).

## Runner (`tests/runner/workflow-runner.test.ts`)
`new WorkflowRunner({logWriter: (line) => lines.push(line)})` on the `successful` fixture (meta `successful`, phases `Research`/`Synthesis`, `exampleArgs: {topic: "Agent runtimes"}`) returns `"done"` with 9 sequenced events `[workflow:start, workflow:meta, workflow:phase:start, log, workflow:phase:end, workflow:phase:start, log, workflow:phase:end, workflow:end]`, sequences `[1..9]`, one `workflowId`, `meta.name` `successful`, first log `{phase: "Research", message: "Collecting sources"}` (`tests/runner/workflow-runner.test.ts:1995-2041`); failing run rejects `verification failed` with `[workflow:start, workflow:phase:start, log, workflow:phase:end, workflow:error]` and `error: {name: "Error", message, durationMs >= 0}` (`tests/runner/workflow-runner.test.ts:2043-2071`); default writer uses `console.log` and emits `[workflow:start, workflow:end]` for `() => 42` (`tests/runner/workflow-runner.test.ts:2073-2092`).

## TUI (`tests/tui/`)
`renderTerminalMarkdown(markdown, width, new TuiStyle(false))` (`tests/tui/markdown.test.ts:2108-2168`): `## Research update` + `- **Primary** evidence from [source](https://example.com)` + `> Confidence is *moderate*.` + `` `complete` `` → `Research update` / `• Primary evidence from source (https://example.com)` / `│ Confidence is moderate.` / `complete`; fenced ```` ```text ```` block wraps at width 24 (`│ research --all` / `  --verify`); `\u001B[2J` control chars and tabs are stripped (`Safe[2J text aligned`); CJK bullet wraps to more than one line with `visibleLength <= 24` matching `Bun.stringWidth`.
`TerminalUI` with `MemoryTerminal(isTTY, columns, rows)` (`tests/tui/terminal-ui.test.ts:2180-2193`): `startTask({activity, estimate, successMessage, failureMessage, nextSteps})` + `succeed()` renders `🦌`, `Deer Workflow`, activity, estimate, `⠋`, `✓`, success message, `Next`, label, and `deer-workflow run ./workflow.ts` (`tests/tui/terminal-ui.test.ts:2195-2226`); `NO_COLOR` keeps `⠋` but drops `\u001B[36m`/`\u001B[32m` (`tests/tui/terminal-ui.test.ts:2309-2327`); non-TTY or `TERM: "dumb"` passes `writeLine('{"type":"workflow:start"}')` through untouched (`tests/tui/terminal-ui.test.ts:2276-2307`); `fail()` twice then `succeed()` shows `✗` + failure only (`tests/tui/terminal-ui.test.ts:2254-2274`); overlapping `startTask` throws `The terminal UI already has an active task.` (`tests/tui/terminal-ui.test.ts:2369-2390`); `startWorkflowTask({workingDirectory: "/tmp", ...})` + `handleEvent(...)` renders `Workflow   research`, `File       ./workflow.ts`, `Directory  /tmp`, `Phases`/`Logs` two-column header, `✓ Plan · 2s`, spinner `Research · \d+s`, `• Three research angles`, `Press Ctrl+C to stop`, all lines within `stream.columns` (`tests/tui/terminal-ui.test.ts:2392-2461`).

**Covers:** `tests/agents/claude-agent.test.ts`, `tests/agents/codex-agent.test.ts`, `tests/agents/pi-agent.test.ts`, `tests/cli/create.test.ts`, `tests/cli/run.test.ts`, `tests/cli/skill.test.ts`, `tests/events/emitter.test.ts`, `tests/examples/deep-research.test.ts`, `tests/flow/parallel.test.ts`, `tests/flow/pipeline.test.ts`, `tests/flow/workflow.test.ts`, `tests/logging/log.test.ts`, `tests/runner/workflow-runner.test.ts`, `tests/tui/markdown.test.ts`, `tests/tui/terminal-ui.test.ts`
