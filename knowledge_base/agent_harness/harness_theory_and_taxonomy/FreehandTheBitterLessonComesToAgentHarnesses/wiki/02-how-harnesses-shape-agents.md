[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 2 How Harnesses Shape Agents
**In one sentence:** Beneath different implementations all mainstream single-agent harnesses share the same ReAct-style observe–reason–act loop but layer heavy external prescriptions on top along three axes — behavioral guidance (A1), specialized tools (A2), and threshold-driven context management (A3) — leaving multi-thousand-token prefixes, dozens of tools, and automatic compactors as the industry norm and raising the question of what happens when all three are removed at once.
## Key points
- All eight audited harnesses (Codex, Gemini CLI, Claude Code, DeepSeek Harness, OpenCode, Pi, GitHub Copilot CLI, Aider) share the same ReAct-style observe–reason–act loop: assembling context, invoking the model, executing actions, and appending observations.
- Beyond loop infrastructure (format-error retries, budget ceilings), harnesses intervene along three dimensions: A1 task-solving behavioral guidance, A2 specialized action/observation interfaces, and A3 threshold-driven context management; Freehand leaves all three to the model.
- Static prefixes are multi-thousand-token by default: Codex ∼15.1K, Gemini CLI ∼9.5K, Claude Code ∼8.5K, DeepSeek Harness ∼6.5K, OpenCode ∼5.2K, Pi ∼1.2K tokens, versus Freehand ∼0.35K.
- Default tool counts are large except for the minimal ends: Codex 23, Gemini CLI 16, Claude Code 22, DeepSeek Harness 34 (including 7 sub-agent/workflow tools), OpenCode 10, Pi 4 (`read`, `write`, `edit`, `bash`), versus Freehand 1 (`bash`).
- A1 guidance is prescriptive and runtime-active: e.g. Gemini CLI's ∼3.9K-word "Research → Strategy → Execution" lifecycle with loop detection plus an LLM loop checker from turn 30; Codex's ∼3.3K-word `rg`-first/parallel-batching/testing rules; Claude Code read-before-edit plus recurring `<system-reminder>` injections; DeepSeek reminders after 3, 5, and 8 consecutive identical tool calls.
- A3 is append-only history plus per-output truncation and passive threshold auto-compaction (e.g. Codex auto-summarization at 90% window; DeepSeek 8,192-char middle-pruning plus 80% auto-summary with 16% tail; Gemini 256 KiB masking; Claude Code compaction near window − 33K; OpenCode overflow summary with recent-tail retention; Pi summarization at window − 16,384).
- Despite stronger foundation models, hidden instruction stacks — especially tool definitions — have expanded across releases, and harness engineering keeps adding control/context mechanisms (environment injection, verification/risk middleware, execution guards, bespoke control flow), motivating the opposite question: what happens on frontier models when strategy, action interfaces, and context management prescriptions are removed simultaneously.
---
## Shared loop and audit setup
**Covers:** Section 2 (opening)

From the chunk:

> "Beneath surface differences in implementation, single-agent harnesses share the same ReAct-style observe–reason–act loop [6]: assembling context, invoking the language model, executing actions, and appending observations."

To examine what mainstream harnesses build around this core loop, the authors inspected eight widely used harnesses through source code and captured API requests:

- Codex, Gemini CLI, Claude Code, DeepSeek Harness, OpenCode, Pi, GitHub Copilot CLI, and Aider (inspection details and full inventory in Appendix A).

Beyond low-level loop infrastructure (e.g., format-error retries and budget ceilings), existing harnesses intervene in task execution along three dimensions (Table 1).

## Table 1 — Audited task-execution mechanisms
**Covers:** Section 2 (Table 1)

Table caption as given in the chunk:

> "**Table 1** Audited task-execution mechanisms across representative agent harnesses. Static call-path and isolated-request audit (Appendix A); _static_ _prefix_ sums default instructions and enabled built-in tool schemas, and A1 lists illustrative rules. Freehand leaves all three axes to the model."

| Harness | Static prefix | A1: Representative rules (examples) | A2: Default tools | A3: Default context management |
|---|---|---|---|---|
| Codex CLI | ∼ 15.1K | Parallel batching, `rg` search, test rules, etc. | 23 | Auto-summarization at 90% window |
| Gemini CLI | ∼ 9.5K | Research → Strategy → Execution & validation | 16 | Threshold compression + output masking |
| Claude Code | ∼ 8.5K | Read-before-edit, tool priority & reminders | 22 | Auto-summarization + output clearing |
| DeepSeek Harness | ∼ 6.5K | Concurrent sub-agents, read-before-edit & reminders | 34 | 8,192-char output pruning + 80% auto-summary |
| OpenCode | ∼ 5.2K | Dedicated-tool priority, batch reads & checks | 10 | Overflow summary + recent-tail retention |
| Pi | ∼ 1.2K | Explicit `read` / `edit` / `write` tool rules | 4 | Auto-summarization near window limit |
| **Freehand** | ∼ 0.35K | No preset rules | 1 (`bash`) | Direct model-side context self-management |

## A1: Task-solving behavioral guidance
**Covers:** Section 2 (A1)

To guide how models approach tasks, inspect codebases, and verify changes, harnesses embed explicit operational conventions in system prompts and mid-run injections:

- Gemini CLI's ∼ 3.9K-word prompt prescribes a "Research → Strategy → Execution lifecycle" and an "iterative Plan → Act → Validate cycle" backed by continuous pattern loop detection and an adaptive LLM loop checker from turn 30 [3].
- Codex's ∼ 3.3K-word prompt codifies `rg`-first search, parallel read/call batching, targeted testing guidelines, and related operational rules [1].
- OpenCode's ∼ 1.5K-word system prompt directs the model to prefer dedicated tools over shell commands, batch parallel reads, perform all edits through `apply_patch`, and verify modifications [7].
- Claude Code steers tool selection (requiring file reads prior to edits and preferring dedicated search/file tools over `Bash`), defines sub-agent delegation criteria, and injects recurring `<system-reminder>` blocks alongside tool outputs during execution.
- DeepSeek Harness encourages concurrent sub-agent or fork delegation to offload context, requires reading files before editing, and injects advisory reminders after 3, 5, and 8 consecutive identical tool calls [8].
- Even lightweight Pi explicitly directs the model to use `read` instead of `cat` or `sed` to inspect files, `edit` for targeted replacements, and `write` only for new files or full rewrites [4].

## A2: Specialized action and observation interfaces
**Covers:** Section 2 (A2)

Rather than relying on general shell execution alone, mainstream harnesses wrap everyday operations — file reading, structured patching, text search, web fetching, and sub-agent orchestration — into dozens of built-in tools, while mounting domain-specific interaction layers such as desktop GUI control as additional structured tools via extension protocols like the Model Context Protocol (MCP).

Stated rationale from the chunk:

> "Such wrappers aim to give the model a safer, more digestible interface than a raw terminal [10]: replacing free-form command scripting with pre-defined operations to lower exploration overhead, trial-and-error cost, and invocation mistakes, while curating outputs to shield context from raw system noise—narrowing the action space in exchange for predictable single-step behavior."

Default-session counts on the target frontier models (Table 1):

- Codex exposes 23 callable entry points (such as `apply_patch`, stateful `exec_command` / `write_stdin`, goal tracking, and `view_image`) within a ∼ 15.1K-token static prefix.
- Gemini CLI enables 16 built-in tools (∼ 9.5K tokens).
- Claude Code enables 22 built-in tools (∼ 8.5K initial prefix tokens).
- DeepSeek Harness registers 34 built-in tools (including 7 sub-agent and workflow orchestration tools; ∼ 6.5K tokens).
- OpenCode enables 10 built-in tools (∼ 5.2K tokens).
- Even lightweight Pi separates file access into four tools (`read`, `write`, `edit`, `bash`; ∼ 1.2K tokens).
- Most of these harnesses instruct the model in their prompts or tool descriptions to prefer dedicated tools over raw shell commands.

## A3: Threshold-driven context management
**Covers:** Section 2 (A3)

During normal execution, mainstream harnesses treat conversation history as an append-only log that accumulates monotonically, giving the model no way to prune or reorganize past context; to stay within context limits, audited harnesses combine per-output truncation with passive, threshold-triggered auto-compaction:

- Codex triggers LLM auto-summarization at 90% of the context window.
- DeepSeek Harness prunes the middle of tool outputs over 8,192 characters and triggers structured auto-summarization at 80% window pressure (retaining a 16% tail).
- Gemini CLI pairs threshold history compression with masking of historical tool responses above 256 KiB.
- Claude Code triggers auto-summarization near the window limit (∼ window − 33K) alongside historical tool-output clearing, explicitly advising the model that session compaction is handled automatically.
- OpenCode summarizes on input overflow while retaining a recent token tail.
- Pi triggers auto-summarization at window − 16,384.

## From growing scaffolding to a fundamental question
**Covers:** Section 2 (closing) and Section 3 opening (as contained in the chunk)

Despite rapid advances in foundation models, mainstream harnesses have not grown lighter:

> "Longitudinal audits of production coding agents show that hidden instruction stacks—especially tool definitions—have expanded sharply across releases in most audited agents [11], leaving multi-thousand-token static prefixes, specialized tool suites, and automatic threshold compactors as the industry norm; meanwhile, recent efforts in harness engineering and automated harness evolution continue in the same direction, manually crafting or automatically searching for additional external control and context mechanisms around the model—such as upfront environment injection, verification and risk-monitoring middleware, execution guards, and bespoke control flow [12–14]."

This leads to the opposite, more fundamental question stated in the chunk:

> "what happens on frontier models when external prescriptions across strategy, action interfaces, and context management are removed simultaneously?"

The chunk's opening answer is Freehand, a general-purpose harness retaining only the core observe–reason–act loop while returning strategy (A1), execution (A2), and working memory (A3) to the model, whose model-facing surface consists of a ∼ 200-word prompt, a single `bash` interface, and a one-line per-turn status footer (Figure 2; complete specification in Appendix B):

- **Descriptive ∼ 200-word prompt (A1):** describes only how the execution loop operates, what interface and context-editing capability are available, and what resource metrics appear in the status footer: _"Nothing else is decided for you. How you approach the task, how you use your context, and so on are all yours to manage."_ It specifies no workflows, coding conventions, or tool-use preferences and injects no runtime reminders.
- **Single `bash` primitive (A2):** one function tool `bash(command, timeout_s?)` with no task-specific wrappers or auxiliary tools; replying without a tool call terminates the loop cleanly, leaving a general, Turing-complete execution primitive (per-command durations, system utilities, libraries, custom scripts and domain tools written on the fly).
- **Direct context self-management and cost feedback (A3):** the active conversation history is exposed as a mutable JSON file (`transcript.json`) in the environment so the model can inspect, prune, condense, or reorganize turns and bulky outputs directly; using the provider's native message schema, the model can base64-encode screenshots or figures via `bash` and insert them as native image blocks to view on the next turn, then prune them; after each turn a one-line status footer reports turn index, active context size, cumulative tokens and cost, and elapsed time, so the model decides _whether_, _when_, and _how_ to curate working memory.
