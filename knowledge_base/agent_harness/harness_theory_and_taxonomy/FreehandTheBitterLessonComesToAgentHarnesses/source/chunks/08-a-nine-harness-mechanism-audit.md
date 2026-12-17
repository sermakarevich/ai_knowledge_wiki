# **A Nine-Harness Mechanism Audit**

### **A Nine-Harness Mechanism Audit**

**Audit methodology and scope boundaries.** Table 1 in Section 2 draws on a source-code and APIrequest audit of eight developer harnesses plus the minimal evaluation baseline `mini-swe-agent`
(Table 3). For open-source repositories (Codex, Gemini CLI, DeepSeek Harness, OpenCode, Pi,

Aider, mini-swe-agent), we traced entry points from CLI/SDK initialization through prompt assembly, tool registration/filtering, execution scheduling, observation truncation, loop continuation,
and history compaction. For proprietary distributions (Claude Code and GitHub Copilot CLI),
we inspected official releases and captured isolated outbound API payloads to observe the exact
assembled prompts and tool schemas without inheriting user configurations.


**Table 3** Architectural summary of the nine audited harnesses. Evaluated versions in Section 4 are listed
separately in Table 4.


Harness Inspected release / source Action & loop highlights Context & memory highlights



Codex CLI `openai/codex`
( `0.167.0-alpha.3.2` )



23 entry points on `gpt-6-astra`
OpenAI provider (11 direct + 12 in
`functions.exec` ; 22 on custom
provider); read/write parallel locks;
active-goal continuation.



Claude Code Official releases `2.1.314` / 30+ built-in tools enabled by default
`2.1.319` in standard sessions (22 active in
isolated non-interactive print mode;
25 with SDK stdio);
concurrency-safe queue;
malformed-tool retry & stop-hook
cap (8).


Gemini CLI `google-gemini/gemini-cli` 16 active tools; parallel batching
except `edit` / `update_topic` ;
continuous pattern detection +
adaptive LLM loop checker from
turn 30.



DeepSeek
Harness


```
deepseek-ai/
deepseek-harness
```

( `0.2.3-alpha.2` )



Auto-compaction base at 90%
window; per-tool output truncation;
optional `TokenBudget`
( `new_context_window` ) off by default.


Threshold
_W_ sel _−_ min( _O_ max _,_ 20K) _−_ 13K; old
tool-result micro-clearing; circuit
breaker after 3 failed compactions.


Default 50% compression fallback
(overridable); 256 KiB old

function-response masking; 2-call
LLM summary + verification.


Middle-prunes tool outputs _>_ 8 _,_ 192
chars (4,096 head + 1,024 tail);
structured auto-summary at 80%
pressure (16% verbatim tail) +
image offload.


Overflow at
input_limit _−_ min(20K _, O_ max) (or
context _−_ _O_ max); retains 2K–15K
recent tail; `prune` off by default.



OpenCode `anomalyco/opencode`
( `v1.19.5` )



Cordis plugin stack; 34 default tools
(35 with `profileContext` ), including

7 sub-agent/workflow tools
( `subagent`, `subagent_fork`, `workflow` );

`repeat-tool-reminder` at 3/5/8
repeats.


10 default callable tools ( `gpt.txt`,
1,492 words; `websearch` adds 1 when
enabled; Claude swaps `apply_patch`
for `edit` / `write` ); fuzzy edit matching;
depth-1 `Task` sub-agents.



Pi `earendil-works/pi` 4 default tools ( `read`, `write`, `edit`,
`bash` ); parallel tool execution by
default; 2,000-line / 50 KiB
head/tail truncation.



Pi `earendil-works/pi` 4 default tools ( `read`, `write`, `edit`, Auto-compaction when
`bash` ); parallel tool execution by tokens _>_ window _−_ 16 _,_ 384;
default; 2,000-line / 50 KiB preserves 20,000 recent tokens
head/tail truncation. without splitting tool results.


Copilot CLI Official release `1.0.107` Dynamic regex/semantic tool search; Background compaction
configurable autopilot continuation, ( _∼_ 80%/95% docs); gated
no-progress stop, and `new_context` tool archives
task-completion reviewer. after checkpoint validation



Background compaction
( _∼_ 80%/95% docs); gated



no-progress stop, and `new_context` tool archives history
task-completion reviewer. after checkpoint validation without

summary.

Aider `Aider-AI/aider` Text edit formats (diff/udiff/whole) Tree-sitter PageRank `repo-map`
rather than JSON tool schemas; up dynamically budgeted by multiplier;
to 3 lint/test auto-reflections; asynchronous background chat
optional dual-model history summarization.
`architect` _→_ `editor` .



Tree-sitter PageRank `repo-map`
dynamically budgeted by multiplier;
asynchronous background chat
history summarization.



mini-swe-agent `SWE-agent/mini-swe-agent`
( `v2.4.6` )



Single `bash` tool in fresh subshell;
30 s default timeout; exits on
`COMPLETE_TASK...` stdout marker;
exits after 3 format errors.



Elides middle of observations

_>_ 10 _,_ 000 chars (5K head + 5K tail);
no history compaction in
`DefaultAgent` .



Crucially, we separate _verified_ _implementation_ _facts_ (e.g., compaction formulas, enabled tool
schemas, loop detectors) from _causal_ _performance_ _claims_, which are tested experimentally in
Sections 4–5. We also distinguish the three intervention axes studied in Freehand (A1 behavioral
guidance, A2 action/observation interface, A3 context maintenance) from two additional harness
mechanisms that operate even when prompts and schemas are held fixed: (A4) runtime execution


17

control (format-error recovery, loop detection, stop hooks, turn/cost caps) and (A5) multi-agent
computation orchestration (sub-agent lifecycles, isolated histories, dual-model architect/editor
splits as in Aider).


**Exact captured tool inventories for first-party harnesses.** Because public discussions often
conflate candidate registry symbols with enabled session tools, we record exact isolated captures:


 - Claude Code ( **`2.1.314`** / **`2.1.319`**, **`claude-opus-5-5`** ): Standard interactive sessions enable over 30 built-in tools across file access, search, execution, sub-agents, scheduling,
worktrees, notebooks, planning, and web access; our isolated non-interactive printmode capture records 22 active built-in tools ( `Agent` [ `Task` in init], `Bash`, `CronCreate`,
`CronDelete`, `CronList`, `Edit`, `EnterWorktree`, `ExitWorktree`, `ListAgents`, `Monitor`,
`NotebookEdit`, `Read`, `ReportFindings`, `ScheduleWakeup`, `SendMessage`, `Skill`, `TaskStop`,
`ToolSearch`, `WebFetch`, `WebSearch`, `Workflow`, and `Write` ; SDK stdio adds `AskUserQuestion`,
`EnterPlanMode`, and `ExitPlanMode` ; additional built-in search and task-management tools
such as `Glob`, `Grep`, `LS`, and `TaskCreate/Get/List/Update` activate by session mode and
model branch).


 - Codex CLI ( **`0.167.0-alpha.3.2`**, **`gpt-6-astra`**, OpenAI provider, 23 callable entry points):
11 direct tools ( `functions.exec`, `functions.wait`, `functions.request_user_input`,
`functions.request_user_input_async`, `clock.sleep`, and 6 `collaboration.*` agent tools)
plus 12 nested TypeScript declarations inside `functions.exec` ( `apply_patch`, `create_-`
`goal`, `exec_command`, `get_goal`, `list_mcp_resource_templates`, `list_mcp_resources`,
`read_mcp_resource`, `update_goal`, `view_image`, `write_stdin`, `clock__curr_time`, and
`web__run` ; custom Responses providers omit `web__run`, yielding 22).





### **B Freehand Specification and Context-Editing Protocol**


**Verbatim system prompt.** Across every model and every benchmark, Freehand uses the same
_∼_ 200-word core runtime system prompt without task- or model-specific behavioral rules (where
`{transcript_path}` resolves to the session transcript, defaulting to `/freehand/transcript.json`,

and `{image_part}` names the provider’s native image block: `an` `input_image` `part` for OpenAI
Responses, `an` `image` `block` for Anthropic, or `an` `image_url` `part` for Chat Completions; interactive web/desktop sessions append a short Markdown display note omitted in headless runs):



![](../images/source-p18-1.png)

**Tool schema and execution semantics.** Freehand exposes a single function schema:


 - `bash(command:` `string,` `timeout_s?:` `integer)` : Executes `command` via `bash` `-lc` inside


18

the task working directory and returns combined `stdout` / `stderr` together with the exit code.
When `timeout_s` is omitted, the default timeout is 120 seconds (from `config.json` ); the

model may specify any duration between 1 and 86,400 seconds (e.g., `timeout_s:` `1800` for
long scientific simulations or full-system builds) according to the workload. Replying without
invoking `bash` terminates the control loop cleanly and hands control to the benchmark verifier.


**Editable** **transcript,** **multimodal** **inspection,** **and** **status** **feedback.** After turn _t_, Freehand serializes the active conversation message array in the provider’s native API schema to
`transcript.json` inside the session directory ( `$FREEHAND_SESSION`, default `/freehand` ). After
executing turn _t_ + 1’s `bash` call(s), Freehand checks whether `transcript.json` was modified:
if changed, it adopts the edited array (automatically reverting with error feedback if malformed
or rejected by the API), appends the current turn’s tool output together with the one-line
status footer ( `[harness]` `turn` `<t>` `|` `context` `<c>` `tokens` `|` `total` `in` `<i>` `(cached` `<k>)`
`out` `<o>` `|` `$<d>` `|` `<m>` `min` `elapsed` ), and dispatches that updated context on turn _t_ + 2.
Because `transcript.json` carries the provider’s native message format, the model inspects
screenshots or figures purely through `bash` by base64-encoding the image and inserting the
corresponding native image block into `transcript.json`, and later removes stale images via the
same mechanism. Unedited prefixes retain standard provider prompt-cache hits automatically,
while editing trades a partial cache rebuild against permanently lower context volume on all
subsequent turns.
