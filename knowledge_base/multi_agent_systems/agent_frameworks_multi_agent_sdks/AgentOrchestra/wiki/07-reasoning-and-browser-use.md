[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Reasoning tasks and the browser-use agent
**In one sentence:** The chunk defines TEA agent design principles and the planning orchestrator, then specifies the deep researcher, deep analyzer for complex reasoning tasks, browser-use agent for automated web interaction, and tool generator for TCP-based tool evolution.
## Key points
- Agent operates in a perception–interpretation–action cycle managed via ACP (agents), ECP (environments), TCP (actions/tools), and Infrastructure Layer (LLMs unified interface, session-based memory).
- Planning agent orchestrates via a 4-stage pipeline — task interpretation, task decomposition, resource allocation, execution and coordination — with structured reasoning, ACP/TCP unified invocation, and adaptive replanning on objective shifts or errors.
- Deep researcher agent runs multi-round research: task analysis and query generation, parallel multi-engine web search, result merging and completeness evaluation, iterative follow-up queries, then Reporter Agent markdown report with numbered citations.
- Deep researcher integrates six primary search engines — Baidu, Bing, Brave, DuckDuckGoSearch, Firecrawl, Google — plus LLM-based search models to mitigate single-platform coverage and bias limits.
- Deep analyzer agent handles complex reasoning over text, PDF, image, audio, video, zip/URLs via LLM-based classification (extension fallback), overall file-summary check for early termination, type-specific strategies, and multi-round refinement until answer or limit.
- Browser-use agent automates web interaction via the browser_use library with ChatOpenAI for planning and extraction, supporting goto/input/scroll/click with typically 50 max steps, multi-strategy result extraction, and Reporter Agent documentation.
- Browser-use agent isolates concurrent executions by unique call_id subdirectories for GIFs, logs, and reports, and auto-generates GIF visual traces plus conversation logs for debugging and transparency.
---
## D.1 Agent design principles
**Covers:** D.1 Agent, Environment, Model, Memory, Observation, Action, perception–interpretation–action cycle

| Element | Mechanism in chunk |
|---|---|
| Agent | Autonomous computational entity; perceives/interprets environment, maintains history, generates actions; managed through ACP (registration, representation, coordination) |
| Environment | External context/resources for action execution and information access; managed through ECP (unified inputs, outputs, environment rules) |
| Model | LLMs as reasoning/decision drivers; managed through Infrastructure Layer unified interface; dynamic select/switch per task requirement |
| Memory | Persistent complete execution history; managed through Infrastructure Layer as session-based workflow agent; auto-summarizes and extracts insights |
| Observation | Task description, attached files, execution history, environment state, available tools and sub-agents |
| Action | Managed under TCP, executed through pre-defined tools; single tool supports multiple actions via parameters (e.g. planning tool: create, update, delete) |

> "An agent is an autonomous computational entity that perceives and interprets the environment, maintains a history of actions and observations, and flexibly generates actions to accomplish a wide variety of user-specified tasks across diverse domains."
> "An agent operates in a perception–interpretation–action cycle. It observes the environment and stores information in memory, interprets context with the unified LLMs interface, and determines an action. The action is executed in a sandbox, with results recorded back to memory to refine reasoning and adaptation. This loop continues until objectives are achieved or a termination condition is met."

## D.2 Planning agent
**Covers:** D.2 central orchestrator, Figure 4 workflow, pipeline, adaptive planning

| Element | Mechanism in chunk |
|---|---|
| Role | Central orchestrator for high-level reasoning, task decomposition, adaptive planning; coordinates sub-agents and tools |
| Structured reasoning | Captures reasoning processes, evaluation of previous goals, memory insights, next objectives, tool/agent selections; builds unified interface combining ACP sub-agents + TCP tools (including E2T- and A2T-transformed) |
| Pipeline (4 stages) | 1. Task interpretation (objectives, constraints, context) → 2. Task decomposition into executable sub-tasks → 3. Resource allocation to specialized agents/tools → 4. Execution and coordination with continuous feedback |
| Todo actions | add (new plan), update, clear (delete plan), complete (mark step completed); track execution states for complex tasks simultaneously |
| Adaptive handling | Objective shifts → update plans, return to interpretation; unexpected errors → re-evaluate and adjust plan; session management, memory storage/retrieval, execution tracking |

> "The planning agent serves as the central orchestrator in our hierarchical framework, dedicated to high-level reasoning, task decomposition, and adaptive planning."

## D.3 Deep researcher agent
**Covers:** D.3 Figure 5 workflow, search engines, pipeline, iterative process

| Element | Mechanism in chunk |
|---|---|
| Role | Specialized for comprehensive information gathering through multi-round research workflows with multimodal capabilities; uses Reporter Agent (D.7) for structured reports |
| Search engines (six) | Baidu (Chinese-language), Bing, Brave and DuckDuckGoSearch (general web), Firecrawl (crawling + full-page extraction), Google (global); plus specialized LLM-based search models |
| Pipeline | Task analysis + query generation → parallel query-based web search → insight extraction + completeness evaluation → next-round query update or summarize insights |
| Iterative control | After each round check completeness; if incomplete, update/refine queries from gaps; each round's queries, results, evaluations added to Reporter Agent; stops at complete answer or max rounds; final numbered-citation markdown report + summary |

> "The multi-engine approach is essential because different search platforms have varying coverage, indexing strategies, and content biases, ensuring comprehensive information retrieval while mitigating the limitations of individual search engines."

## D.4 Deep analyzer agent
**Covers:** D.4 Figure 6 workflow, file support, pipeline, iterative analysis, task-only analysis

| Element | Mechanism in chunk |
|---|---|
| Role | Complex reasoning over diverse data sources via workflow-oriented pipeline with multimodal support; uses Reporter Agent (D.7) |
| File support | Text, PDFs, images, audio, video, compressed archives; local files and URLs; LLM-based classification with extension fallback; URL pattern/extension detection |
| Mdify/tool actions | Caption image, read text file, transcribe audio, read zip contents, convert files to markdown; enhance task, extract insights, summarize |
| Pipeline | File validation/classification (accessibility, size, type) → overall file summary (metadata: sizes, types, timestamps; early termination if answerable) → type-specific analysis → report generation + summary |
| Type-specific strategies | Text: markdown conversion + chunk analysis; PDF: direct LLM then markdown/chunk fallback; image: direct multimodal LLM then multi-step; audio: direct multimodal LLM; video: direct LLM then markdown-transcript chunk analysis; each step checks for early stopping |
| Iterative rounds | Each round processes all files per type, synthesizes summaries, evaluates completeness; next round refines strategies; all content added to Reporter Agent; stops at answer or max rounds with numbered citations |
| Task-only (no files) | Direct multi-round step-by-step reasoning for text games, math, logic puzzles, reasoning challenges: break down components, identify constraints, generate insights/partial solutions |

## D.5 Browser-use agent
**Covers:** D.5 Figure 7 workflow, browser_use integration, pipeline, concurrency, records

| Element | Mechanism in chunk |
|---|---|
| Role | Automated web interaction and task completion through the browser_use library; uses Reporter Agent (D.7) |
| Integration | browser_use intelligent automation with LLM-driven decisions; ChatOpenAI for task planning and page content extraction; handles URL navigation, form filling, clicking, scrolling, extraction; handles dynamic/JS-rendered/complex UIs |
| Browser actions | goto (go to URL), input (input text), scroll (down/up), click (button/position); generate next goal until completion; summarize actions |
| Pipeline | Prepare (browser environment + Report instance, record task) → Generate (next actions list) → Execute (actions list) → Evaluate (check answer) → Record (execution state); loops via Next Step (update next goal) + Check Results |
| Execution bounds | Maximum step limit typically 50 steps; generates GIF animations and conversation logs during execution |
| Result extraction | Multi-strategy: extracted content summaries → final results → last step action results; robust to output-format variation |
| Concurrency | Unique call_id per task creates isolated subdirectories with unique paths for GIFs, logs, reports; prevents conflicts for simultaneous multi-agent browser tasks |
| Records | GIF visual traces of interactions/page states + detailed conversation logs (LLM interactions, decisions, extractions) in per-call subdirectories; report includes task, results, references to GIFs/logs |

> "The browser use agent is a specialized component designed for automated web interaction and task completion through the browser_use library."

## D.6 Tool generator agent (fragment in chunk)
**Covers:** D.6 opening + Figure 8 pipeline start

| Element | Mechanism in chunk |
|---|---|
| Role | Intelligent tool evolution through automated creation, dynamic retrieval, systematic reuse under TCP |
| Pipeline start | Task analysis (user tasks) → Retrieve (TCP tools retrieval) → Create (generate tool code) → Evaluate (tool evaluation) → Register or Discard |
| TCP reuse glimpse | Reuse: read URL, query wiki page, run code, locate position; get tool context, get parameters and execute tool; registration handles version tracking, contract documentation, persistence |

**Covers:** Chunk 07 Sections D.1–D.6 (pp. 33–38 in source pagination; Figures 4–8 referenced)
