> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# A Nine-Harness Mechanism Audit
**In one sentence:** The chunk audits nine harnesses (eight developer harnesses plus the `mini-swe-agent` baseline) at the source-code/API-payload level to fix verified implementation facts — tool inventories, loop controls, and context-maintenance formulas — separately from causal performance claims tested later, and then specifies Freehand's minimal counterpoint (one `bash` tool plus an editable transcript).
## Key points
- Audits eight developer harnesses plus the minimal evaluation baseline `mini-swe-agent` (Table 3); open-source repos (Codex, Gemini CLI, DeepSeek Harness, OpenCode, Pi, Aider, mini-swe-agent) are traced from CLI/SDK initialization through prompt assembly, tool registration/filtering, execution scheduling, observation truncation, loop continuation, and history compaction.
- Proprietary distributions (Claude Code and GitHub Copilot CLI) are inspected via official releases plus isolated outbound API payloads to observe exact assembled prompts and tool schemas without inheriting user configurations.
- Separates _verified implementation facts_ (e.g., compaction formulas, enabled tool schemas, loop detectors) from _causal performance claims_ tested experimentally in Sections 4–5.
- Distinguishes the three Freehand intervention axes (A1 behavioral guidance, A2 action/observation interface, A3 context maintenance) from two additional mechanisms that operate even with prompts/schemas fixed: (A4) runtime execution control and (A5) multi-agent computation orchestration.
- Records exact isolated tool counts because registry symbols are conflated with enabled session tools: Claude Code enables 30+ built-ins by default but shows 22 active in isolated non-interactive print mode (25 with SDK stdio); Codex CLI exposes 23 callable entry points on the OpenAI provider (22 on custom providers).
- Documents loop/execution controls including Codex read/write parallel locks with active-goal continuation; Claude Code concurrency-safe queue with malformed-tool retry and stop-hook cap (8); Gemini CLI parallel batching except `edit`/`update_topic` plus continuous pattern detection and adaptive LLM loop checker from turn 30.
- Specifies Freehand as a ~200-word core runtime system prompt plus a single `bash(command: string, timeout_s?: integer)` schema (default 120 s, allowable 1–86,400 s), with the active provider-native message array serialized to `transcript.json` and re-adopted when edited, plus a one-line status footer on every turn.
---
## Audit methodology and scope boundaries
**Covers:** Section 2 / Table 1 and Table 3 (audit scope), plus Appendix B (Freehand specification)

> "Table 1 in Section 2 draws on a source-code and APIrequest audit of eight developer harnesses plus the minimal evaluation baseline `mini-swe-agent` (Table 3)."

- Open-source repositories audited: Codex, Gemini CLI, DeepSeek Harness, OpenCode, Pi, Aider, mini-swe-agent.
- Trace path: entry points from CLI/SDK initialization through prompt assembly, tool registration/filtering, execution scheduling, observation truncation, loop continuation, and history compaction.
- Proprietary distributions audited: Claude Code and GitHub Copilot CLI.
- Method for proprietary: inspected official releases and captured isolated outbound API payloads to observe the exact assembled prompts and tool schemas without inheriting user configurations.
- Evaluated versions in Section 4 are listed separately in Table 4 (not reproduced in this chunk).

## Table 3 — Architectural summary of the nine audited harnesses
**Covers:** Table 3 as given in the chunk (evaluated versions are in Table 4, not here)

| Harness | Inspected release / source | Action & loop highlights | Context & memory highlights |
|---|---|---|---|
| Codex CLI | `openai/codex` (`0.167.0-alpha.3.2`) | 23 entry points on `gpt-6-astra` OpenAI provider (11 direct + 12 in `functions.exec`; 22 on custom provider); read/write parallel locks; active-goal continuation | (see context-bullets list below; chunk row order is garbled) |
| Claude Code | Official releases `2.1.314` / `2.1.319` | 30+ built-in tools enabled by default in standard sessions (22 active in isolated non-interactive print mode; 25 with SDK stdio); concurrency-safe queue; malformed-tool retry & stop-hook cap (8) | (see context-bullets list below) |
| Gemini CLI | `google-gemini/gemini-cli` | 16 active tools; parallel batching except `edit` / `update_topic`; continuous pattern detection + adaptive LLM loop checker from turn 30 | (see context-bullets list below) |
| DeepSeek Harness | `deepseek-ai/deepseek-harness` (`0.2.3-alpha.2`) | (action column not separately legible in chunk) | Auto-compaction base at 90% window; per-tool output truncation; optional `TokenBudget` (`new_context_window`) off by default |
| OpenCode | `anomalyco/opencode` (`v1.19.5`) | Cordis plugin stack; 34 default tools (35 with `profileContext`), including 7 sub-agent/workflow tools (`subagent`, `subagent_fork`, `workflow`); `repeat-tool-reminder` at 3/5/8 repeats | (see context-bullets list below) |
| Pi | `earendil-works/pi` | 4 default tools (`read`, `write`, `edit`, `bash`); parallel tool execution by default; 2,000-line / 50 KiB head/tail truncation | Auto-compaction when tokens > window − 16,384; preserves 20,000 recent tokens without splitting tool results |
| Copilot CLI | Official release `1.0.107` | Dynamic regex/semantic tool search; configurable autopilot continuation, no-progress stop, and `new_context` task-completion reviewer | Background compaction (~80%/95% docs); gated `new_context` tool archives history after checkpoint validation without summary |
| Aider | `Aider-AI/aider` | Text edit formats (diff/udiff/whole) rather than JSON tool schemas; up to 3 lint/test auto-reflections; optional dual-model `architect` → `editor` | Tree-sitter PageRank `repo-map` dynamically budgeted by multiplier; asynchronous background chat history summarization |
| mini-swe-agent | `SWE-agent/mini-swe-agent` (`v2.4.6`) | Single `bash` tool in fresh subshell; 30 s default timeout; exits on `COMPLETE_TASK...` stdout marker; exits after 3 format errors | Elides middle of observations > 10,000 chars (5K head + 5K tail); no history compaction in `DefaultAgent` |

Additional action/context details stated in the chunk whose exact row attribution is garbled, reproduced verbatim without re-attribution:

- "10 default callable tools (`gpt.txt`, 1,492 words; `websearch` adds 1 when enabled; Claude swaps `apply_patch` for `edit` / `write`); fuzzy edit matching; depth-1 `Task` sub-agents."
- "Threshold _W_ sel _−_ min(_O_ max_,_ 20K) _−_ 13K; old tool-result micro-clearing; circuit breaker after 3 failed compactions."
- "Default 50% compression fallback (overridable); 256 KiB old function-response masking; 2-call LLM summary + verification."
- "Middle-prunes tool outputs _>_ 8_,_192 chars (4,096 head + 1,024 tail); structured auto-summary at 80% pressure (16% verbatim tail) + image offload."
- "Overflow at input_limit _−_ min(20K_, O_ max) (or context _−_ _O_ max); retains 2K–15K recent tail; `prune` off by default."

## Verified facts vs causal claims, and the A1–A5 axes
**Covers:** Section 2 framing (verified implementation vs Sections 4–5 causal testing)

> "Crucially, we separate _verified_ _implementation_ _facts_ (e.g., compaction formulas, enabled tool schemas, loop detectors) from _causal_ _performance_ _claims_, which are tested experimentally in Sections 4–5."

- Verified implementation facts: e.g., compaction formulas, enabled tool schemas, loop detectors.
- Causal performance claims: tested experimentally in Sections 4–5, not asserted from the audit alone.
- Three intervention axes studied in Freehand: (A1) behavioral guidance, (A2) action/observation interface, (A3) context maintenance.
- Two additional harness mechanisms operating even when prompts and schemas are held fixed:
  - (A4) runtime execution control (format-error recovery, loop detection, stop hooks, turn/cost caps).
  - (A5) multi-agent computation orchestration (sub-agent lifecycles, isolated histories, dual-model architect/editor splits as in Aider).

## Exact captured tool inventories for first-party harnesses
**Covers:** Isolated captures for Claude Code and Codex CLI

> "Because public discussions often conflate candidate registry symbols with enabled session tools, we record exact isolated captures:"

- Claude Code (**`2.1.314`** / **`2.1.319`**, **`claude-opus-5-5`**): Standard interactive sessions enable over 30 built-in tools across file access, search, execution, sub-agents, scheduling, worktrees, notebooks, planning, and web access; isolated non-interactive print-mode capture records 22 active built-in tools (`Agent` [`Task` in init], `Bash`, `CronCreate`, `CronDelete`, `CronList`, `Edit`, `EnterWorktree`, `ExitWorktree`, `ListAgents`, `Monitor`, `NotebookEdit`, `Read`, `ReportFindings`, `ScheduleWakeup`, `SendMessage`, `Skill`, `TaskStop`, `ToolSearch`, `WebFetch`, `WebSearch`, `Workflow`, and `Write`; SDK stdio adds `AskUserQuestion`, `EnterPlanMode`, and `ExitPlanMode`; additional built-in search and task-management tools such as `Glob`, `Grep`, `LS`, and `TaskCreate/Get/List/Update` activate by session mode and model branch).
- Codex CLI (**`0.167.0-alpha.3.2`**, **`gpt-6-astra`**, OpenAI provider, 23 callable entry points): 11 direct tools (`functions.exec`, `functions.wait`, `functions.request_user_input`, `functions.request_user_input_async`, `clock.sleep`, and 6 `collaboration.*` agent tools) plus 12 nested TypeScript declarations inside `functions.exec` (`apply_patch`, `create_goal`, `exec_command`, `get_goal`, `list_mcp_resource_templates`, `list_mcp_resources`, `read_mcp_resource`, `update_goal`, `view_image`, `write_stdin`, `clock__curr_time`, and `web__run`; custom Responses providers omit `web__run`, yielding 22).

## B Freehand Specification and Context-Editing Protocol
**Covers:** Appendix B (system prompt, tool schema, editable transcript)

### Verbatim system prompt
**Covers:** Appendix B, core runtime prompt (same across every model and benchmark)

> "Across every model and every benchmark, Freehand uses the same _∼_ 200-word core runtime system prompt without task- or model-specific behavioral rules (where `{transcript_path}` resolves to the session transcript, defaulting to `/freehand/transcript.json`, and `{image_part}` names the provider's native image block: `an` `input_image` `part` for OpenAI Responses, `an` `image` `block` for Anthropic, or `an` `image_url` `part` for Chat Completions; interactive web/desktop sessions append a short Markdown display note omitted in headless runs):"

![Freehand core runtime system prompt](images/source-p18-1.png)

*Figure carries the verbatim prompt text; the chunk gives only the placeholder/variant definitions above, not the prompt body in text form.*

### Tool schema and execution semantics
**Covers:** Appendix B, single-function schema

- Freehand exposes a single function schema:
  - `bash(command:` `string,` `timeout_s?:` `integer)`: Executes `command` via `bash` `-lc` inside the task working directory and returns combined `stdout` / `stderr` together with the exit code.
- Default timeout when `timeout_s` is omitted is 120 seconds (from `config.json`).
- The model may specify any duration between 1 and 86,400 seconds (e.g., `timeout_s:` `1800` for long scientific simulations or full-system builds) according to the workload.
- Replying without invoking `bash` terminates the control loop cleanly and hands control to the benchmark verifier.

### Editable transcript, multimodal inspection, and status feedback
**Covers:** Appendix B, `transcript.json` editing loop

- After turn _t_, Freehand serializes the active conversation message array in the provider's native API schema to `transcript.json` inside the session directory (`$FREEHAND_SESSION`, default `/freehand`).
- After executing turn _t_ + 1's `bash` call(s), Freehand checks whether `transcript.json` was modified: if changed, it adopts the edited array (automatically reverting with error feedback if malformed or rejected by the API), appends the current turn's tool output together with the one-line status footer, and dispatches that updated context on turn _t_ + 2.
- Status footer format: `[harness]` `turn` `<t>` `|` `context` `<c>` `tokens` `|` `total` `in` `<i>` `(cached` `<k>)` `out` `<o>` `|` `$<d>` `|` `<m>` `min` `elapsed`.
- Because `transcript.json` carries the provider's native message format, the model inspects screenshots or figures purely through `bash` by base64-encoding the image and inserting the corresponding native image block into `transcript.json`, and later removes stale images via the same mechanism.
- Unedited prefixes retain standard provider prompt-cache hits automatically, while editing trades a partial cache rebuild against permanently lower context volume on all subsequent turns.
