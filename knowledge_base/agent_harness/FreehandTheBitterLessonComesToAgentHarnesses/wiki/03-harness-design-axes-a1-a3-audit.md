> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Harness Design Axes A1–A3 Audit
**In one sentence:** Mainstream harnesses stack multi-thousand-token static prefixes, dozens of dedicated tools, and threshold-triggered auto-compaction to prescribe strategy, action interfaces, and memory — while Freehand strips all three back to a ~200-word prompt, one bash tool, and model-managed context.
## Key points
- Seven harnesses carry static prefixes from ~15.1K (Codex CLI) down to ~0.35K tokens (Freehand), with Gemini CLI ~9.5K, Claude Code ~8.5K, DeepSeek ~6.5K, OpenCode ~5.2K, and Pi ~1.2K.
- A1 behavioral guidance means hard-coded workflows in prompts plus mid-run reminder injections, e.g. Gemini CLI's ~3.9K-word "Research → Strategy → Execution" lifecycle with a loop checker from turn 30, and DeepSeek's reminders after 3, 5, and 8 identical tool calls.
- Codex's ~3.3K-word prompt codifies rg-first search, parallel read/call batching, and targeted testing rules; OpenCode's ~1.5K-word prompt prefers dedicated tools over shell, batch parallel reads, all edits via apply_patch, and verification.
- A2 tool suites replace raw shell with dozens of wrappers: Codex 23, Gemini CLI 16, Claude Code 22, DeepSeek 34 (including 7 sub-agent/workflow tools), OpenCode 10, Pi 4 — most prompts instruct preferring dedicated tools over shell.
- A3 memory is an append-only log plus per-output truncation and passive threshold auto-compaction: Codex at 90% window, DeepSeek 8,192-char pruning plus 80% summarization (16% tail), Gemini 256 KiB masking, Claude Code at ~window − 33K, OpenCode on overflow with tail, Pi at window − 16,384.
- Freehand returns all three axes to the model: a ~200-word descriptive prompt ("Nothing else is decided for you."), a single bash(command, timeout_s?) primitive where no tool call ends the loop, and a mutable transcript.json plus a one-line per-turn status footer (turn, context size, tokens, cost, time).
- Via bash the model base64-encodes screenshots/figures into transcript.json as native image blocks with no dedicated image tool, then prunes them; it leaves short trajectories untouched and prunes stale outputs at subtask boundaries on long horizons.
---
## Static prefix audit table
**Covers:** chunk Table 1 rows (Codex CLI through Freehand)

| Harness | Static prefix | A1: Representative rules | A2: Default tools | A3: Default context management |
|---|---|---|---|---|
| Codex CLI | ~15.1K | Parallel batching, rg search, test rules, etc. | 23 | Auto-summarization at 90% window |
| Gemini CLI | ~9.5K | Research → Strategy → Execution & validation | 16 | Threshold compression + output masking |
| Claude Code | ~8.5K | Read-before-edit, tool priority & reminders | 22 | Auto-summarization + output clearing |
| DeepSeek Harness | ~6.5K | Concurrent sub-agents, read-before-edit & reminders | 34 | 8,192-char output pruning + 80% auto-summary |
| OpenCode | ~5.2K | Dedicated-tool priority, batch reads & checks | 10 | Overflow summary + recent-tail retention |
| Pi | ~1.2K | Explicit read/edit/write tool rules | 4 | Auto-summarization near window limit |
| Freehand | ~0.35K | No preset rules | 1 (bash) | Direct model-side context self-management |

## A1: Task-solving behavioral guidance
**Covers:** chunk A1 section

- Harnesses embed explicit operational conventions in system prompts and mid-run injections to guide task approach, codebase inspection, and change verification.
- Gemini CLI's ~3.9K-word prompt prescribes a "Research → Strategy → Execution lifecycle" and an "iterative Plan → Act → Validate cycle" backed by continuous pattern loop detection and an adaptive LLM loop checker from turn 30.
- Codex's ~3.3K-word prompt codifies rg-first search, parallel read/call batching, targeted testing guidelines, and related operational rules.
- OpenCode's ~1.5K-word system prompt directs the model to prefer dedicated tools over shell commands, batch parallel reads, perform all edits through apply_patch, and verify modifications.
- Claude Code steers tool selection (requiring file reads prior to edits and preferring dedicated search/file tools over Bash), defines sub-agent delegation criteria, and injects recurring `<system-reminder>` blocks alongside tool outputs during execution.
- DeepSeek Harness encourages concurrent sub-agent or fork delegation to offload context, requires reading files before editing, and injects advisory reminders after 3, 5, and 8 consecutive identical tool calls.
- Even lightweight Pi explicitly directs the model to use read instead of cat or sed to inspect files, edit for targeted replacements, and write only for new files or full rewrites.

## A2: Specialized action and observation interfaces
**Covers:** chunk A2 section

- Rather than general shell execution alone, mainstream harnesses wrap file reading, structured patching, text search, web fetching, and sub-agent orchestration into dozens of built-in tools, plus domain layers such as desktop GUI control via extension protocols like the Model Context Protocol (MCP).
- The stated aim: "a safer, more digestible interface than a raw terminal" — replacing free-form command scripting with pre-defined operations to lower exploration overhead, trial-and-error cost, and invocation mistakes, while curating outputs to shield context from raw system noise.
- Trade-off stated in the chunk: "narrowing the action space in exchange for predictable single-step behavior."
- Default-session counts on the target frontier models: Codex 23 callable entry points (e.g. apply_patch, stateful exec_command/write_stdin, goal tracking, view_image) within a ~15.1K-token static prefix; Gemini CLI 16 built-in tools (~9.5K tokens); Claude Code 22 built-in tools (~8.5K initial prefix tokens); DeepSeek Harness 34 built-in tools including 7 sub-agent and workflow orchestration tools (~6.5K tokens); OpenCode 10 built-in tools (~5.2K tokens); Pi 4 tools (read, write, edit, bash; ~1.2K tokens).
- Most harnesses instruct the model in prompts or tool descriptions to prefer dedicated tools over raw shell commands.

## A3: Threshold-driven context management
**Covers:** chunk A3 section

- During normal execution, mainstream harnesses treat conversation history as an append-only log that accumulates monotonically, giving the model no way to prune or reorganize past context.
- To stay within limits they combine per-output truncation with passive, threshold-triggered auto-compaction: Codex LLM auto-summarization at 90% of the context window; DeepSeek Harness prunes the middle of tool outputs over 8,192 characters and triggers structured auto-summarization at 80% window pressure (retaining a 16% tail); Gemini CLI pairs threshold history compression with masking of historical tool responses above 256 KiB; Claude Code triggers auto-summarization near the window limit (~window − 33K) alongside historical tool-output clearing, explicitly advising the model that session compaction is handled automatically; OpenCode summarizes on input overflow while retaining a recent token tail; Pi triggers auto-summarization at window − 16,384.

## From growing scaffolding to Freehand
**Covers:** chunk closing paragraphs (scaffolding trend; Freehand A1/A2/A3 design)

- Longitudinal audits show hidden instruction stacks — especially tool definitions — have expanded sharply across releases in most audited agents, leaving multi-thousand-token static prefixes, specialized tool suites, and automatic threshold compactors as the industry norm; harness engineering and automated harness evolution continue the same direction (upfront environment injection, verification and risk-monitoring middleware, execution guards, bespoke control flow).
- The chunk's question: "what happens on frontier models when external prescriptions across strategy, action interfaces, and context management are removed simultaneously?"
- Freehand's answer-by-design: retain only the core observe–reason–act loop; return strategy (A1), execution (A2), and working memory (A3) entirely to the model via a ~200-word prompt, a single bash interface, and a one-line per-turn status footer.
- Descriptive ~200-word prompt (A1): describes only loop operation, interface and context-editing capability, and status-footer metrics: "Nothing else is decided for you. How you approach the task, how you use your context, and so on are all yours to manage." No workflows, coding conventions, tool-use preferences, or runtime reminders.
- Single bash primitive (A2): one function tool — bash(command, timeout_s?) — with no task-specific wrappers; replying without a tool call terminates the loop cleanly; the model sets per-command duration, invokes utilities and libraries, and writes custom scripts and domain tools on the fly.
- Direct context self-management and cost feedback (A3): active history exposed as mutable transcript.json using the provider's native message schema; model inspects, prunes, condenses, or reorganizes turns and bulky outputs; per-turn footer reports turn index, active context size, cumulative tokens and cost, and elapsed time.
