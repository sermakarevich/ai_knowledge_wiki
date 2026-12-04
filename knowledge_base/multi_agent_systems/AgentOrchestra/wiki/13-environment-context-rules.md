[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Environment context rules — strategically based on task
**In one sentence:** The chunk defines `ENVIRONMENT_CONTEXT_RULES` as a list of per-environment rules with `<state>`, `<vision>`, and `<interaction>` components, embedded in a ReAct-based tool-calling system prompt alongside case studies (multi-agent debate, GitHub Sokoban deployment, browser operation) that show how environment interaction is managed.
## Key points
- `ENVIRONMENT_CONTEXT_RULES` are provided as a list where each rule consists of three components: `<state>`, `<vision>` (if screenshots of the environment are available), and `<interaction>`.
- The debate example uses a debate manager agent plus Alice as Finance Expert (market trends, financial metrics, investment strategies) and Bob as Mathematics Expert (quantitative analysis, statistical models, risk assessments) coordinated via the ACP protocol.
- The G.3 GitHub case builds an HTML Sokoban mini-game via `create_dir('sokoban-mini')`, `write()` of 691 bytes, 1634 bytes, and 3267 bytes, then `create_repository(name='sokoban-mini')`, `git_init`, `git_commit(message='Initial commit: Simple HTML Sokoban mini-game')` yielding commit `abe2b70d`, `git_push`, and `get_repository` verification with push-error recovery.
- The G.4 browser case searches for "python programming" using simultaneous DOM-structure plus visual-element processing, hierarchical DOM parsing, and handling of JavaScript-driven/async content, popups, redirects, and dynamic changes.
- The browser environment is dual-mode: conventional multi-modal models with DOM manipulation (limited to clicking and controlling page elements without pixel-level operations) plus `computer-use-preview` for operator-like pixel-level precision operations.
- The foundational agent is a ReAct-based tool-calling architecture with a "thinking-then-action" paradigm, memory summarization, and a `done` tool called when the TASK is complete, when `max_steps` is reached, or when continuation is absolutely impossible.
- The system prompt is split into a static system prompt (role, capabilities, behavioral guidelines) and a dynamic agent message prompt (task instructions, environmental state, execution history), assembled via `SYSTEM_PROMPT_TEMPLATE` from `agent_profile`, `agent_introduction`, `language_settings`, `input`, `agent_context_rules`, `environment_context_rules`, `tool_context_rules`, `example_rules`, `reasoning_rules`, and `output`.
---
## Multi-agent debate illustration
**Covers:** pp. 45–46, debate example preceding G.3

| Agent | Role | Contribution per chunk |
|---|---|---|
| Debate manager agent | Initiates discussion | Invites Alice and Bob to debate "Let's debate about the stock of AAPL. Is it a good investment?" |
| Alice | Finance Expert | Market trends, financial metrics, and investment strategies |
| Bob | Mathematics Expert | Quantitative analysis, statistical models, and risk assessments |

Verbatim mechanism:

> "The ACP protocol ensures seamless communication between agents, allowing for real-time argument exchange, counter-arguments, and collaborative reasoning."

Claimed significance in chunk: example of how the TEA protocol enables "dynamic agent coordination, specialized expertise integration, and structured knowledge synthesis across diverse domains."

## G.3 GitHub usage — Sokoban mini-game deployment
**Covers:** p. 46, G.3 + Figure 17

Workflow reconstructed from text and Figure 17 labels:

| Step | Call / output (verbatim) |
|---|---|
| Create Project Directory | `create_dir('sokoban-mini')` → `Successfully created directory sokoban-mini` |
| Write Game Files | `write('index.html', html_content)` → `Successfully wrote 691 bytes`; `write('style.css', css_content)` → `Successfully wrote 1634 bytes`; `write('main.js', js_content)` → `Successfully wrote 3267 bytes` |
| Create GitHub Repository | `create_repository(name='sokoban-mini', description='Simple HTML Sokoban web mini-game.', private=False)` → `Successfully created repository sokoban-mini` |
| Initialize Git & Commit | `git_init(local_path='sokoban-mini', remote_url='https://github.com/...')` → `Git repository initialized`; `git_commit(message='Initial commit: Simple HTML Sokoban mini-game')` → `Commit created: abe2b70d` |
| Push with error branch | `git_push(local_path='sokoban-mini', remote='origin', branch='main')` → `PushSuccess? Yes` / `No` → `Handle Push Error` → `Successfully pushed branch 'main' to remote 'origin'` |
| Verify Repository | `get_repository(repo='sokoban-mini')` → `Repository: <USERNAME>/sokoban-mini`, `URL: https://github.com/<USERNAME>/sokoban-mini`, `Language: JavaScript`, `Private: False`, `Complete` |

Additional claims: agent coordinated "file system operations, version control management, and remote repository interactions"; included "error handling mechanisms when encountering push failures, with the agent successfully recovering"; final interface is "basic, functional" given simple requirements, with more sophisticated output possible with detailed specifications.

## G.4 Browser operation — "python programming" search
**Covers:** pp. 46–47, G.4 + Figure 18

- Objective in chunk: comprehensive web interaction scenario involving the search for `"python programming"` content.
- Sensing: simultaneously processing both DOM (Document Object Model) structures and visual elements to understand layout and functionality; identifying interactive components and assessing relevance.
- Technical components named: hierarchical DOM parsing algorithms for semantic representations, precise element localization and interaction planning; visual processing for responsive design, dynamic content loading, multi-modal interface components; strength in JavaScript-driven interactions and asynchronous content loading.
- Resilience claim: "error recovery mechanisms when encountering unexpected webpage behaviors, such as dynamic content changes, popup interventions, or navigation redirects" achieved through "continuous monitoring of page state changes and adaptive strategy modification based on real-time feedback from the browser environment."
- Dual-mode architecture (verbatim-limited):

> "supports not only conventional multi-modal models combined with DOM manipulation (limited to clicking and controlling page elements without pixel-level operations), but also integrates computer-use-preview functionality that enables operator-like pixel-level precision operations"

## H Prompts — ReAct tool-calling foundation and rule blocks
**Covers:** pp. 47–51, H Prompts through closing synthesis

Foundation claims:

> "Our foundational agent framework is built upon a ReAct-based tool-calling agent architecture, which follows a systematic 'thinking-then-action' paradigm."

- Agent records decision-making process and execution trajectory, summarizing experiences via memory mechanism; uses `done` tool for reliable termination.
- Planning agent is built on the tool-calling foundation to coordinate resources, while specialized agents "such as the deep researcher, deep analyzer, browser operator, and tool manager utilize optimized custom workflows to achieve an optimal balance between high task completion rates and reduced resource consumption."
- Detailed prompts for other specialized agents and self-evolution module are not provided; reader is referred to source code in supplementary materials.

Prompt-structure claim: two primary components — static system prompt (role, capabilities, behavioral guidelines) and dynamic agent message prompt (task instructions, environmental state, execution history).

Code-template blocks shown (names verbatim):

| Block | Content summary per chunk |
|---|---|
| `AGENT_PROFILE` | "You are an AI agent that operates in iterative steps and uses registered tools to accomplish the user's task. Your goals are to solve the task accurately, safely, and efficiently." |
| `AGENT_INTRODUCTION` (`<intro>`) | Excel at analyzing/breaking down tasks, selecting/using tools, reasoning systematically, tracking progress, adapting on obstacles, completing accurately and efficiently |
| `LANGUAGE_SETTINGS` | Default working language **English**; respond in same language as user request |
| `INPUT` | `<agent_context>`, `<environment_context>`, `<tool_context>`, `<examples>` definitions |
| `AGENT_CONTEXT_RULES` | `workdir_rules` (absolute paths under `{{ workdir }}`), `task_rules` (TASK highest priority; specific vs open-ended handling; three `done`-call cases), `agent_history_rules` (`<step_[step_number]>` with Evaluation/Memory/Next Goal/Tool Results), `memory_rules` (`<summaries>`/`<insights>`) |
| `ENVIRONMENT_CONTEXT_RULES` | See next section |
| `TOOL_CONTEXT_RULES` | `tool_use_rules` (only `<available_tools>`, max `{{ max_tools }}` per step, no `output` field in calls, sequential list execution, efficiency guidelines) + `todo_rules` (MUST use `todo` for complex/multi-step/file/research/long-running tasks; may skip for single-step/simple queries; `todo.md` with `replace` updates) |
| `EXAMPLE_RULES` | Few-shot good/bad patterns for reference, never copy directly |
| `REASONING_RULES` | Explicit systematic `thinking` block: track history, reflect on Next Goal/Tool Result, evaluate success/failure/uncertainty, detect stuck loops, maintain concise memory, verify before `done`, align with `<task>` |
| `OUTPUT` | Valid JSON only with `thinking`, `evaluation_previous_goal`, `memory`, `next_goal`, `tool` (never empty); no ```json fences |
| `SYSTEM_PROMPT_TEMPLATE` | `{{ agent_profile }} {{ agent_introduction }} {{ language_settings }} {{ input }} {{ agent_context_rules }} {{ environment_context_rules }} {{ tool_context_rules }} {{ example_rules }} {{ reasoning_rules }} {{ output }}` |
| `AGENT_MESSAGE_PROMPT_TEMPLATE` | `{{ agent_context }} {{ environment_context }} {{ tool_context }} {{ examples }}` (Jinja2 syntax) |

## Environment context rules definition (focal rule)
**Covers:** p. 49, `# Environment context rules = strategically based on task` + `ENVIRONMENT_CONTEXT_RULES`

Verbatim template:

> `ENVIRONMENT_CONTEXT_RULES = """ <environment_context_rules> Environments rules will be provided as a list, with each environment rule consisting of three main components: <state>, <vision> (if screenshots of the environment are available), and <interaction>. </environment_context_rules> """`

Closing synthesis (verbatim gist, pp. 50–51): system prompt supports TEA through context management and rule enforcement across three components — Agent Context (role, capabilities, task/workdir/history/memory rules), Environment Context (environment rules defining "interaction patterns, state transitions, and multimodal feedback mechanisms"), and Tool Context (tool-use rules, efficiency guidelines, strategic `todo` planning), underpinned by reasoning rules and rigid JSON output protocol for coordination "between agent reasoning, environmental awareness, and tool utilization within the TEA distributed architecture."
**Covers:** pp. 45–51 (debate fragment; G.3 GitHub usage; G.4 Browser operation; H Prompts including ENVIRONMENT_CONTEXT_RULES and system-prompt synthesis)
