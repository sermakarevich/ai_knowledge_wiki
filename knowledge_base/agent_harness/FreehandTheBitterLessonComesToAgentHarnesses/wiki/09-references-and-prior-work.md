> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References and Nine-Harness Mechanism Audit
**In one sentence:** This chunk lists five prior-work references on harness effects and then audits nine harnesses (eight developer harnesses plus mini-swe-agent) and states the exact Freehand system prompt and single-bash-tool design.
## Key points
- The chunk cites five 2026 arXiv references ([27]–[31]) on harness effects, tool calling, data agents, ML-engineering harnesses, and model–harness fit.
- The audit covers eight developer harnesses (Codex, Claude Code, Gemini CLI, DeepSeek Harness, OpenCode, Pi, Copilot CLI, Aider) plus the minimal baseline mini-swe-agent.
- Open-source harnesses were traced from entry points through prompt assembly, tool filtering, scheduling, truncation, loop continuation, and compaction; proprietary harnesses (Claude Code, Copilot CLI) were checked via releases plus isolated outbound API payloads.
- Verified facts (compaction formulas, tool schemas, loop detectors) are separated from causal claims, and Freehand's three axes (A1 guidance, A2 interface, A3 context) are split from two extra mechanisms: A4 runtime control and A5 multi-agent orchestration.
- Exact captures are given: Claude Code has 30+ tools in standard sessions (22 in isolated print mode) and Codex CLI has 23 entry points on gpt-6-astra (11 direct + 12 nested in functions.exec; 22 on custom providers).
- Freehand uses one ~200-word core system prompt with no task- or model-specific rules, one bash tool, an editable transcript file (default /freehand/transcript.json), and a per-turn meter line (turn number, context size, tokens, cost, elapsed time).
---
## Cited prior work [27]–[31]
**Covers:** reference entries [27], [28], [29], [30], [31]

| Ref | Authors | Title | arXiv |
|---|---|---|---|
| [27] | Haichuan Hu, Quanjun Zhang, Shengcheng Yu, Zhifei Chen, Tianyu Luo, Chunrong Fang, Zhenyu Chen, and Liang Xiao | Beyond the model: Demystifying harness effects in software engineering agents | arXiv:2609.32459, 2026 |
| [28] | Ishan Patel, Sahil Sen, Elias Lumer, and Vamse Kumar Subbiah | The bitter lesson of tool calling | arXiv:2608.06370, 2026 |
| [29] | Liana Patel, Siddharth Jha, Negar Arabzadeh, Carlos Guestrin, Ion Stoica, and Matei Zaharia | What happens when the model eats the stack? Rethinking the research agenda for data agents to withstand the bitter lesson | arXiv:2609.03141, 2026 |
| [30] | Kirill Brilliantov, Alejandro Hernández-Cano, and Emmanuel Abbé | How much of a harness does a strong agent need for autonomous ML engineering? | arXiv:2609.40303, 2026 |
| [31] | Yixuan Li, Yiyun Zhou, Yao Long Teng, Fuchao Yang, Yanchen Deng, Zhiyi Lyu, Xuyu Dong, Feng Chen, and Bo An | Finding the right fit: Model–harness interactions across agent tasks | arXiv:2610.00917, 2026 |

## Nine-harness mechanism audit (Appendix A)
**Covers:** Appendix A, Table 3 (audit method, per-harness architecture, A4/A5 split, exact tool counts)

Audit method from the chunk: Table 1 in Section 2 draws on a source-code and API-request audit of eight developer harnesses plus mini-swe-agent (Table 3). For open-source repos (Codex, Gemini CLI, DeepSeek Harness, OpenCode, Pi, Aider, mini-swe-agent), the authors traced entry points from CLI/SDK initialization through prompt assembly, tool registration/filtering, execution scheduling, observation truncation, loop continuation, and history compaction. For proprietary distributions (Claude Code and GitHub Copilot CLI), they inspected official releases and captured isolated outbound API payloads to see the exact prompts and tool schemas.

Table 3 as given in the chunk (evaluated versions in Section 4 are listed separately in Table 4):

| Harness | Inspected release / source | Action and loop highlights | Context and memory highlights |
|---|---|---|---|
| Codex CLI | openai/codex (0.167.0-alpha.3.2) | 23 entry points on gpt-6-astra OpenAI provider (11 direct + 12 in functions.exec; 22 on custom provider); read/write parallel locks; active-goal continuation | Auto-compaction base at 90% window; per-tool output truncation; optional TokenBudget (new_context_window) off by default |
| Claude Code | Official releases 2.1.314 / 2.1.319 | 30+ built-in tools by default (22 active in isolated non-interactive print mode; 25 with SDK stdio); concurrency-safe queue; malformed-tool retry and stop-hook cap (8) | Threshold Wsel − min(Omax, 20K) − 13K; old tool-result micro-clearing; circuit breaker after 3 failed compactions |
| Gemini CLI | google-gemini/gemini-cli | 16 active tools; parallel batching except edit/update_topic; continuous pattern detection + adaptive LLM loop checker from turn 30 | Default 50% compression fallback (overridable); 256 KiB old function-response masking; 2-call LLM summary + verification |
| DeepSeek Harness | deepseek-ai/deepseek-harness (0.2.3-alpha.2) | Cordis plugin stack; 34 default tools (35 with profileContext), incl. 7 sub-agent/workflow tools (subagent, subagent_fork, workflow); repeat-tool-reminder at 3/5/8 repeats | Middle-prunes tool outputs > 8,192 chars (4,096 head + 1,024 tail); structured auto-summary at 80% pressure (16% verbatim tail) + image offload |
| OpenCode | anomalyco/opencode (v1.19.5) | 10 default callable tools (gpt.txt, 1,492 words; websearch adds 1 when enabled; Claude swaps apply_patch for edit/write); fuzzy edit matching; depth-1 Task sub-agents | Overflow at input_limit − min(20K, Omax) (or context − Omax); retains 2K–15K recent tail; prune off by default |
| Pi | earendil-works/pi | 4 default tools (read, write, edit, bash); parallel tool execution by default; 2,000-line / 50 KiB head/tail truncation | Auto-compaction when tokens > window − 16,384; preserves 20,000 recent tokens without splitting tool results |
| Copilot CLI | Official release 1.0.107 | Dynamic regex/semantic tool search; configurable autopilot continuation, no-progress stop, and task-completion reviewer | Background compaction (~80%/95% docs); gated new_context tool archives history after checkpoint validation without summary |
| Aider | Aider-AI/aider | Text edit formats (diff/udiff/whole) rather than JSON tool schemas; up to 3 lint/test auto-reflections; optional dual-model architect→editor | Tree-sitter PageRank repo-map dynamically budgeted by multiplier; asynchronous background chat history summarization |
| mini-swe-agent | SWE-agent/mini-swe-agent (v2.4.6) | Single bash tool in fresh subshell; 30 s default timeout; exits on COMPLETE_TASK... stdout marker; exits after 3 format errors | Elides middle of observations > 10,000 chars (5K head + 5K tail); no history compaction in DefaultAgent |

Two extra mechanism axes stated in the chunk: the authors distinguish the three Freehand axes (A1 behavioral guidance, A2 action/observation interface, A3 context maintenance) from (A4) runtime execution control (format-error recovery, loop detection, stop hooks, turn/cost caps) and (A5) multi-agent computation orchestration (sub-agent lifecycles, isolated histories, dual-model architect/editor splits as in Aider).

Exact tool inventories stated in the chunk:
- Claude Code (2.1.314 / 2.1.319, claude-opus-5-5): over 30 built-in tools in standard interactive sessions; isolated non-interactive print-mode capture records 22 active built-in tools (Agent [Task in init], Bash, CronCreate, CronDelete, CronList, Edit, EnterWorktree, ExitWorktree, ListAgents, Monitor, NotebookEdit, Read, ReportFindings, ScheduleWakeup, SendMessage, Skill, TaskStop, ToolSearch, WebFetch, WebSearch, Workflow, and Write; SDK stdio adds AskUserQuestion, EnterPlanMode, and ExitPlanMode; additional tools such as Glob, Grep, LS, and TaskCreate/Get/List/Update activate by session mode and model branch).
- Codex CLI (0.167.0-alpha.3.2, gpt-6-astra, OpenAI provider, 23 callable entry points): 11 direct tools (functions.exec, functions.wait, functions.request_user_input, functions.request_user_input_async, clock.sleep, and 6 collaboration.* agent tools) plus 12 nested TypeScript declarations inside functions.exec (apply_patch, create_goal, exec_command, get_goal, list_mcp_resource_templates, list_mcp_resources, read_mcp_resource, update_goal, view_image, write_stdin, clock__curr_time, and web__run; custom Responses providers omit web__run, yielding 22).

## Freehand specification and context-editing protocol (Appendix B, partial)
**Covers:** Appendix B up to the tool-schema line where the chunk ends

Verbatim system prompt quoted in the chunk (same across every model and benchmark; `{transcript_path}` defaults to `/freehand/transcript.json`; `{image_part}` is the provider's native image block; interactive web/desktop sessions append a short Markdown display note omitted in headless runs):

> You are a coding agent. You run inside a minimal framework: one loop that sends this conversation to you, executes the tools you call, and appends their results. Nothing else is decided for you. How you approach the task, how you use your context, and so on are all yours to manage. We do not restrict how you complete the task; your goal is to complete it as efficiently and accurately as possible, giving it your best effort.
> Tool:   bash.
> Your editable context is stored in {transcript_path}. The framework writes it after every turn. You can edit it to remove, shorten or reorganize anything; if the file changes, your version is what gets sent next. Good context management should reduce overhead and remove irrelevant information from the context so you can stay more focused and do better work. To view an image, add it as {image_part} to {transcript_path}; you will see it on the next turn.
>
> After each turn the framework appends one line with the turn number, the current context size, tokens and cost so far, and elapsed time.    When the task is done, reply without calling a tool:   that reply ends the task, so say what was produced and where.

Tool schema line where the chunk text ends (incomplete in source chunk): `bash(command: string, timeout_s?: integer): Executes command via bash -lc inside` — the sentence cuts off here in the chunk, so no further execution detail is stated.
