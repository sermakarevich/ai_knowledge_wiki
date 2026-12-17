# **2 How Harnesses Shape Agents**

### **2 How Harnesses Shape Agents**

Beneath surface differences in implementation, single-agent harnesses share the same ReAct-style
observe–reason–act loop [6]: assembling context, invoking the language model, executing actions,
and appending observations. To examine what mainstream harnesses build around this core loop,
we inspected eight widely used harnesses through their source code and captured API requests:
Codex, Gemini CLI, Claude Code, DeepSeek Harness, OpenCode, Pi, GitHub Copilot CLI, and
Aider (inspection details and full inventory in Appendix A). Beyond low-level loop infrastructure
(e.g., format-error retries and budget ceilings), existing harnesses intervene in task execution along

three dimensions (Table 1).


**Table 1** Audited task-execution mechanisms across representative agent harnesses. Static call-path and
isolated-request audit (Appendix A); _static_ _prefix_ sums default instructions and enabled built-in tool
schemas, and A1 lists illustrative rules. Freehand leaves all three axes to the model.


Harness Static prefix A1: Representative rules (examples) A2: Default tools A3: Default context management


Codex CLI _∼_ 15.1K Parallel batching, `rg` search, test rules, etc. 23 Auto-summarization at 90% window
Gemini CLI _∼_ 9.5K Research _→_ Strategy _→_ Execution & validation 16 Threshold compression + output masking
Claude Code _∼_ 8.5K Read-before-edit, tool priority & reminders 22 Auto-summarization + output clearing
DeepSeek Harness _∼_ 6.5K Concurrent sub-agents, read-before-edit & reminders 34 8,192-char output pruning + 80% auto-summary
OpenCode _∼_ 5.2K Dedicated-tool priority, batch reads & checks 10 Overflow summary + recent-tail retention
Pi _∼_ 1.2K Explicit `read` / `edit` / `write` tool rules 4 Auto-summarization near window limit


**Freehand** _∼_ 0.35K No preset rules 1 ( `bash` ) Direct model-side context self-management


**A1:** **Task-solving behavioral guidance.** To guide how models approach tasks, inspect codebases,
and verify changes, harnesses embed explicit operational conventions in system prompts and
mid-run injections. Gemini CLI’s _∼_ 3.9K-word prompt prescribes a “Research _→_ Strategy _→_
Execution lifecycle” and an “iterative Plan _→_ Act _→_ Validate cycle” backed by continuous
pattern loop detection and an adaptive LLM loop checker from turn 30 [3]. Codex’s _∼_ 3.3K-word
prompt codifies `rg` -first search, parallel read/call batching, targeted testing guidelines, and related
operational rules [1]. OpenCode’s _∼_ 1.5K-word system prompt similarly directs the model to prefer
dedicated tools over shell commands, batch parallel reads, perform all edits through `apply_patch`,
and verify modifications [7]. Claude Code steers tool selection (requiring file reads prior to edits
and preferring dedicated search/file tools over `Bash` ), defines sub-agent delegation criteria, and
injects recurring `<system-reminder>` blocks alongside tool outputs during execution. DeepSeek
Harness encourages concurrent sub-agent or fork delegation to offload context, requires reading
files before editing, and injects advisory reminders after 3, 5, and 8 consecutive identical tool
calls [8]. Even lightweight Pi explicitly directs the model to use `read` instead of `cat` or `sed` to
inspect files, `edit` for targeted replacements, and `write` only for new files or full rewrites [4].


**A2:** **Specialized** **action** **and** **observation** **interfaces.** Rather than relying on general shell
execution alone, mainstream harnesses wrap everyday operations—file reading, structured patching,
text search, web fetching, and sub-agent orchestration—into dozens of built-in tools, while mounting
domain-specific interaction layers such as desktop GUI control as additional structured tools
via extension protocols like the Model Context Protocol (MCP). Such wrappers aim to give the
model a safer, more digestible interface than a raw terminal [10]: replacing free-form command
scripting with pre-defined operations to lower exploration overhead, trial-and-error cost, and
invocation mistakes, while curating outputs to shield context from raw system noise—narrowing
the action space in exchange for predictable single-step behavior. In default sessions on our target
frontier models (Table 1), Codex exposes 23 callable entry points (such as `apply_patch`, stateful
`exec_command` / `write_stdin`, goal tracking, and `view_image` ) within a _∼_ 15.1K-token static prefix;
Gemini CLI enables 16 built-in tools ( _∼_ 9.5K tokens); Claude Code enables 22 built-in tools ( _∼_ 8.5K
initial prefix tokens); DeepSeek Harness registers 34 built-in tools (including 7 sub-agent and
workflow orchestration tools; _∼_ 6.5K tokens); OpenCode enables 10 built-in tools ( _∼_ 5.2K tokens);


4

and even lightweight Pi separates file access into four tools ( `read`, `write`, `edit`, `bash` ; _∼_ 1.2K
tokens). Most of these harnesses instruct the model in their prompts or tool descriptions to prefer
dedicated tools over raw shell commands.


**A3:** **Threshold-driven context management.** During normal execution, mainstream harnesses
treat conversation history as an append-only log that accumulates monotonically, giving the model
no way to prune or reorganize past context; to stay within context limits, audited harnesses
combine per-output truncation with passive, threshold-triggered auto-compaction. Codex triggers
LLM auto-summarization at 90% of the context window; DeepSeek Harness prunes the middle of
tool outputs over 8,192 characters and triggers structured auto-summarization at 80% window
pressure (retaining a 16% tail); Gemini CLI pairs threshold history compression with masking
of historical tool responses above 256 KiB; Claude Code triggers auto-summarization near the
window limit ( _∼_ window _−_ 33K) alongside historical tool-output clearing, explicitly advising the
model that session compaction is handled automatically; OpenCode summarizes on input overflow
while retaining a recent token tail; and Pi triggers auto-summarization at window _−_ 16 _,_ 384.


**From growing scaffolding to a fundamental question.** Despite rapid advances in foundation
models, mainstream harnesses have not grown lighter. Longitudinal audits of production coding
agents show that hidden instruction stacks—especially tool definitions—have expanded sharply
across releases in most audited agents [11], leaving multi-thousand-token static prefixes, specialized
tool suites, and automatic threshold compactors as the industry norm; meanwhile, recent efforts
in harness engineering and automated harness evolution continue in the same direction, manually
crafting or automatically searching for additional external control and context mechanisms around
the model—such as upfront environment injection, verification and risk-monitoring middleware,
execution guards, and bespoke control flow [12–14]. This leads us to ask the opposite, more
fundamental question: what happens on frontier models when external prescriptions across strategy,
action interfaces, and context management are removed simultaneously?





### **3 Freehand**


To answer this question, we build Freehand, a general-purpose harness designed around unlocking
model agency: it retains only the core observe–reason–act loop while returning strategy (A1),
execution (A2), and working memory (A3) entirely to the model. Its model-facing surface consists
of a _∼_ 200-word prompt, a single `bash` interface, and a one-line per-turn status footer (Figure 2;
complete specification in Appendix B).


**Descriptive** _∼_ **200-word prompt (A1).** Freehand’s prompt describes only how the execution
loop operates, what interface and context-editing capability are available, and what resource
metrics appear in the status footer: _“Nothing_ _else_ _is_ _decided_ _for_ _you._ _How_ _you_ _approach_ _the_ _task,_
_how_ _you_ _use_ _your_ _context,_ _and_ _so_ _on_ _are_ _all_ _yours_ _to_ _manage.”_ Rather than specifying workflows,

coding conventions, or tool-use preferences, it leaves task organization to the model and injects no
runtime reminders.


**Single** **`bash`** **primitive** **(A2).** Freehand exposes a single function tool— `bash(command,`
`timeout_s?)` —with no task-specific wrappers or auxiliary tools; replying without a tool call
terminates the loop cleanly. Rather than acting through a fixed vocabulary of pre-packaged
operations, the model wields a general, Turing-complete execution primitive: it sets execution
duration per command, freely invokes system utilities and software libraries, and writes custom
scripts and domain tools on the fly at the level of granularity each problem demands.


**Direct context self-management and cost feedback (A3).** Instead of delegating memory to
fixed-threshold compactors, Freehand exposes the active conversation history as a mutable
JSON file ( `transcript.json` ) within the environment so the model can inspect, prune, condense,


5

or reorganize historical turns and bulky outputs directly. Because the transcript uses the provider’s
native message schema, even visual inspection requires no dedicated image tool: via `bash`, the
model base64-encodes screenshots or figures and inserts them directly into `transcript.json` as
native image blocks to view on the next turn, then prunes them once no longer needed. After each
turn, the harness appends a concise one-line status footer reporting the turn index, active context
size, cumulative tokens and cost, and elapsed time. Armed with explicit resource feedback, the
model decides _whether_, _when_, and _how_ to curate its working memory—leaving short trajectories
untouched without extra management turns while pruning stale intermediate outputs at natural
subtask boundaries on long-horizon problems.
