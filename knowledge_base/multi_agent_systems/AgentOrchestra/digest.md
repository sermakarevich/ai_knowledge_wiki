> [[index|Wiki]] | [[summary|Summary]]

# AgentOrchestra: Orchestrating Multi-Agent Intelligence with the Tool-Environment-Agent(TEA) Protocol — Digest

## 1. [[wiki/01-agentorchestra-overview|AgentOrchestra Overview: TEA Protocol Motivation and Framework]]

**In one sentence:** The chunk introduces the Tool-Environment-Agent (TEA) protocol as a lifecycle-aware, versioned unification of tools, environments, and agents, and presents AgentOrchestra as a hierarchical multi-agent framework built on TEA with a central planner, specialized sub-agents, and self-evolution that achieves 89.04% on the GAIA Test set.

- TEA models tools, environments, and agents as first-class, versioned resources with explicit lifecycles, end-to-end context and version management, and closed-loop evolution hooks driven by execution feedback.
- The chunk identifies three protocol-level gaps in A2A and MCP: fragmented lifecycle/context management, no protocol-level self-evolution, and environments not treated as first-class managed components with explicit boundaries and constraints.
- TEA is built around coroutine-based asynchronous execution with three layers — six Basic Managers, three Core Protocols (TCP, ECP, ACP), and bidirectional Protocol Transformations — plus a Self-Evolution Module.
- AgentOrchestra uses a central planner that decomposes user objectives and delegates sub-tasks to specialized sub-agents (research, web navigation, analysis, tool synthesis, reporting) via hierarchical delegation with localized tool ownership, keeping the orchestrator's decision scope bounded.
- The Self-Evolution Module wraps prompts, memory/tool/agent/environment code, and successful solutions as evolvable variables optimized via textgrad and self-reflection, registering improved versions through the version manager with history and rollback.
- Evaluated on four challenging benchmarks spanning expert-level agent tasks and scientific/mathematical reasoning, AgentOrchestra consistently outperforms strong baselines and reaches 89.04% on the GAIA Test set, claimed among the leading methods to the best of the authors' knowledge.
- TEA extends rather than replaces MCP and A2A, adding integrated lifecycle/version management and unifying tools, environments, and agents into a context-aware framework with six transformation pathways (A2T, T2A, E2T, T2E, A2E, E2A).

## 2. [[wiki/02-tea-core-protocols|TEA Core Protocols: ACP, TCP and ECP Context]]

**In one sentence:** The chunk presents AgentOrchestra as implemented on the Tool-Environment-Agent (TEA) protocol with ACP-managed agents, TCP-managed tools and ECP-managed environments, a six-component agent interaction model, a central planning agent plus five specialized sub-agents, and GAIA/HLE/AIME/GPQA-Diamond empirical results led by 89.04% GAIA Test and 93.33% GAIA Validation accuracy for the Evolved variant.

- TEA structures AgentOrchestra around three context managers/servers: Agent Context Protocol (ACP) for agent registration and coordination, Tool Context Protocol (TCP) for parameterized tool calls, and Environment Context Protocol (ECP) for external context, observation and action interfaces.
- Agents follow a six-component interaction model: Agent, Environment, Model, Memory, Observation (tasks, environment states, execution history, available tools/sub-agents), and Action via TCP, where one tool may support multiple actions.
- Agent behavior is a continuous perception–interpretation–action cycle: perceive observation, retrieve memory context, interpret via the unified model interface, execute in the managed environment, then record state transitions and insights back into memory until objectives or termination conditions are met.
- The planning agent (m=50) is the central orchestrator: it interprets the user goal, decomposes it into sub-tasks, dispatches to sub-agents or TCP tools via ACP-mediated communication, builds a unified invocation interface including E2T- and A2T-produced resources, and replans on environment shifts or failures with tracer-based logging.
- Five ACP-managed specialized sub-agents are instantiated: Deep Researcher (parallel breadth-first multi-engine search with follow-up queries), Browser Use (DOM- and pixel-level control integrating browser and computer environments), Deep Analyzer (multi-step multimodal reasoning over text/PDFs/images/audio/video/zip), Tool Generator (semantic search plus code synthesis of TCP-compliant tools), and Reporter (markdown synthesis with deduplicated references and normalized URLs).
- Experimental settings use four benchmarks — GAIA (301 test + 165 validation questions), HLE (2,500 multimodal questions), AIME and GPQA-Diamond — reporting pass@1, with gemini-3-flash-preview for planning (m=50), deep researcher (m=3), tool generator (m=10), deep analyzer (m=3) and reporter, and gpt-4.1 (m=5) plus computer-use-preview(4o) (m=50) for browser-use.
- Evolved (self-reflection-based evolution) outperforms Vanilla (base system without self-evolution): GAIA Test average 89.04% (Level 2: 85.53%, Level 3: 81.63%) and GAIA Validation average 93.33% versus Vanilla 89.70% and external baselines agent-2030 and Alita (87.27%), with the largest Vanilla-to-Evolved gain on Validation Level 2 (+5.26 points).

## 3. [[wiki/03-gaia-test-results|GAIA Test Results]]

**In one sentence:** AgentOrchestra Evolved reaches 93.33 average on GAIA validation (96.23 / 93.02 / 88.46 on Levels 1–3) and 59.6 on HLE, outperforming Vanilla by 4.05% and 7.97% respectively through staged sub-agents plus self- and tool-evolution.

- GAIA Validation (Table 2): Evolved scores 96.23 (L1), 93.02 (L2), 88.46 (L3), 93.33 avg versus Vanilla 92.45 / 88.37 / 88.46 / 89.70, an improvement of 4.09% / 5.26% / 0.00 / 4.05%.
- Evolved exceeds prior GAIA leaders in-chunk: agent-2030 and Alita both at 87.27 avg, Langfun at 79.39, AWorld at 77.58, Manus at 73.90.
- HLE with tools (Table 3): Evolved achieves 59.6 (open-source) versus Vanilla 55.2, an improvement of 7.97%, ahead of Kimi K2.6 Thinking (54.0), GPT-5.5 Pro (57.2), GPT-5.4 Pro (58.7), and Muse Spark (Contemplating) (58.4), but below Claude Mythos Preview (64.7).
- GPQA/AIME self-evolution (Table 4) is consistent across five backbones: Evolved improves GPQA on all five and AIME25 on all five, with the only flat result on AIME24 for grok-4.1-fast (96.67 to 96.67, base near saturation).
- Largest reasoning gains are on weaker backbones: gpt-4.1 improves 71.38% on AIME24 and 66.65% on AIME25, and gpt-4o doubles AIME25 (6.67 to 13.34, 100% improvement).
- Sub-agent ablation (Table 5): average rises 36.54 → 57.14 (+56.40%) adding Deep Researcher, → 72.76 (+27.33%) adding Browser Use Agent, → 79.07 (+8.67%) adding Deep Analyzer (Level 3: 46.94 → 61.22), → 89.04 (+12.61%) adding Tool Generator (Level 3: 61.22 → 81.63).
- Cost scales with complexity (30s / ~5k tokens simple; ~3 min / 25k medium; ~10 min / 100k complex multimodal), while the Tool Generator autonomously generated over 50 specialized tools with a 30% reuse rate.

## 4. [[wiki/04-agent-design-discussion|Agent Design Discussion: Why Agents, Tools, and Their Transformations Are Core to TEA]]

**In one sentence:** The chunk argues agents must be a core TEA pillar because they mediate internalizable versus non-internalizable tools, supply memory, grounding, and autonomy, while tools extend and hierarchize action and all six agent/tool/environment transformations plus self-evolution make the system modular, governable, and general-purpose.

- Some symbolic tools (math reasoning, structured text formatting, code generation/debugging, JSON formatting, logical inference, grammar correction) can be internalized into LLM parameters via RL/SFT, while tools tied to physical devices (keyboards, mice, robotic arms), external infrastructures (databases, APIs), or proprietary rigid-protocol software remain non-internalizable.
- VLA (Black et al., 2025) mapping perception to actions and post-GPT-5 CFG-constrained function calling (OpenAI, 2025) are compromises/syntactic constraints adapting outputs to environmental action spaces, not true internalization.
- In TEA, memory is placed at the infrastructure layer rather than as a core protocol component, on the expectation LLMs may internalize memory mechanisms, so external memory is a transitional solution for continuity and experiential learning across sessions.
- Agents bridge the LLM "virtual world" into grounded execution by translating abstract reasoning into concrete actions and validating against environmental feedback, and add autonomy via subgoals, planned sequences, and adaptive replanning.
- Tools extend the operational boundary (from hammers, keyboards, robotic arms to databases, APIs, code execution engines), form a hierarchy from atomic actions ("clicking a button", "moving one step") to compound tools ("opening a file", "conducting a search") to strategy-like constructs ("writing a report", "planning a trip", "completing a financial transaction"), and shift along a fluid tool/ability boundary into a "core capability layer" plus an "extended layer".
- Six transformations are motivated: A2T (agent folded into black-box tool, e.g. "deep research agent" into "research tool"), T2A (tools as operational actuators, e.g. SQL query and visualization tools executing "analyze the database and generate a report"), E2T (raw actions into typed plannable toolkit with pre/postconditions), T2E (scattered tools into stateful environment, e.g. code editing/compilation/debugging), A2E (agent as environment, e.g. "market agent", navigation agent, human edits as feedback), and E2A (environment as agent, e.g. opponent traffic, smart-city manager, dungeon opponent).
- Self-evolution is motivated because static prompts, tools, and coordination policies grow brittle under shifting tasks and evolving environments, so TEA couples refinement from execution feedback with version management, tracing, lineage, reproducibility, audit, and rollback, amortizing cost by reusing evolved components.

## 5. [[wiki/05-related-work-comparison|Related-Work Comparison: TEA Protocol vs A2A vs MCP]]

**In one sentence:** TEA unifies Tool, Environment, and Agent as managed, versioned, traceable and transformable entities with hierarchical O(log n) routing and six basic managers plus three context protocols, versus A2A's flat peer-to-peer agent-tool interop (O(n²)) and MCP's static model-tool standardization (O(n)) with no lifecycle, versioning, tracing, memory, self-evolution, or transformations.

- Table 6 compares TEA ("Our work") vs Google A2A vs Anthropic MCP on core entity (Tool/Environment/Agent vs Agent/Tool vs Model), protocol focus, 9 agent/system features, and 5 general/ecosystem dimensions.
- TEA fully supports (✓) agent first-class, multi-agent, tracer, memory, entity lifecycle, version management, self-evolution, context management, and entity transformations; A2A is partial (▲) on agent first-class, multi-agent, context management and otherwise unsupported (×); MCP is unsupported (×) on all of them.
- Scalability is stated as O(log n) for TEA via tree-structured indexing and hierarchical routing, O(n2) for A2A via flat peer-to-peer dense pairwise interactions, and O(n) for MCP via flat candidate-pool traversal.
- TEA supports six component transformations — A2T, T2A, E2T, T2E, A2E, E2A — enabling dynamic role reconfiguration; A2A and MCP have fixed roles and no transformations.
- TEA provides session-based memory management (isolated sessions by session/agent/task ID, workflow-agent summarization and insight extraction) and a tracer (structured records with observation, tool invocations, session/task IDs, timestamps, record IDs, JSON persistence with file locking); A2A and MCP define neither.
- TEA provides unified lifecycle management (creation, registration, state tracking, execution monitoring, decommissioning via TCP/ECP/ACP) and semantic versioning (major/minor/patch, history, rollback, deprecation/archiving); A2A treats agents as static endpoints and MCP treats tools as immutable resources with no lifecycle or versioning.
- All three protocols are model-agnostic and framework-agnostic (✓); key strengths are TEA "Unified", A2A "Interop.", MCP "Standard."; open ecosystem is ✓ for TEA vs ▲ partial for A2A/MCP.

## 6. [[wiki/06-execution-environments|Contextual Execution Environments and Protocol Transformations]]

**In one sentence:** The TEA Protocol provides unified contextual management for tools (TCP), environments (ECP), and agents (ACP) plus six typed transformations between them and a self-evolution module, all formalized as tuples with versioned configs, semantic retrieval, and contract generation.

- Environment Context Protocol (ECP) uses two core components — EnvironmentContextManager and ECPServer — mirroring TCP architecture to manage environments rather than standalone tools.
- Each environment exposes a set of invocable actions plus state (observation) via state queries, where actions modify state and ECP maintains state coherence through standardized action interfaces.
- Agent Context Protocol (ACP) uses AgentContextManager and ACPServer, managing agents via semantically enriched metadata capturing roles, competencies, and objectives, with cooperative, competitive, and hierarchical relationship representations.
- Six protocol transformations enable dynamic role reconfiguration: Agent-to-Tool (A2T), Environment-to-Tool (E2T), Agent-to-Environment (A2E), Tool-to-Environment (T2E), Tool-to-Agent (T2A), and Environment-to-Agent (E2A).
- Self-Evolution Module wraps prompts, tool code, agent code, memory code, environment code, and execution solutions as evolvable variables, optimized by textgrad (Yuksekgonul et al., 2025) and self-reflection, with accepted versions registered via the version manager with lineage and rollback support.
- Formal TEA definition: `TEA = ⟨TCP, ECP, ACP, M, PTEA⟩` where M includes model, prompt, memory, dynamic, version managers and tracer, and PTEA requires interface consistency and closure/compositionality.
- All three context protocols (TCP/ECP/ACP) support loading from local registries and persistent configurations, version management, semantic retrieval via vector database (embedding service ξ), and contract generation.

## 7. [[wiki/07-reasoning-and-browser-use|Reasoning tasks and the browser-use agent]]

**In one sentence:** The chunk defines TEA agent design principles and the planning orchestrator, then specifies the deep researcher, deep analyzer for complex reasoning tasks, browser-use agent for automated web interaction, and tool generator for TCP-based tool evolution.

- Agent operates in a perception–interpretation–action cycle managed via ACP (agents), ECP (environments), TCP (actions/tools), and Infrastructure Layer (LLMs unified interface, session-based memory).
- Planning agent orchestrates via a 4-stage pipeline — task interpretation, task decomposition, resource allocation, execution and coordination — with structured reasoning, ACP/TCP unified invocation, and adaptive replanning on objective shifts or errors.
- Deep researcher agent runs multi-round research: task analysis and query generation, parallel multi-engine web search, result merging and completeness evaluation, iterative follow-up queries, then Reporter Agent markdown report with numbered citations.
- Deep researcher integrates six primary search engines — Baidu, Bing, Brave, DuckDuckGoSearch, Firecrawl, Google — plus LLM-based search models to mitigate single-platform coverage and bias limits.
- Deep analyzer agent handles complex reasoning over text, PDF, image, audio, video, zip/URLs via LLM-based classification (extension fallback), overall file-summary check for early termination, type-specific strategies, and multi-round refinement until answer or limit.
- Browser-use agent automates web interaction via the browser_use library with ChatOpenAI for planning and extraction, supporting goto/input/scroll/click with typically 50 max steps, multi-strategy result extraction, and Reporter Agent documentation.
- Browser-use agent isolates concurrent executions by unique call_id subdirectories for GIFs, logs, and reports, and auto-generates GIF visual traces plus conversation logs for debugging and transparency.

## 8. [[wiki/08-pipeline-workflow|Pipeline Workflow: Core Tool-Lifecycle Pipeline and Reporter Agent]]

**In one sentence:** The chunk describes a systematic five-stage tool lifecycle (analyze → retrieve → create → evaluate → register) integrated with TCP plus the Reporter Agent's incremental add/extract/cite/export pipeline, and attributes AgentOrchestra's GAIA (89.04% Test, 93.33% Validation) and HLE (59.6) gains to hierarchical decomposition, ECP state preservation, and on-demand tool synthesis with self-evolution.

- The core pipeline implements five stages: task analysis (tool name, description, parameter schema, implementation plan), TCP semantic-search retrieval with compatibility check, LLM-based creation following the Tool base class pattern with error handling/logging, evaluation (load class, check `name`/`description`/`__call__`, structural correctness, discard failures), and TCP registration with version management, contract generation, and JSON-manifest persistence.
- TCP integration avoids redundant creation by semantic retrieval on functional similarity, and newly registered tools become immediately available to all agents through the unified TCP interface.
- The Reporter Agent (Figure 9) runs two phases — Pipeline for incremental content addition and Report generation with automated citation management — exposing actions `add` (add content), `cite` (add citations), `ref` (extract ref), and `export` (generate report), looping "Next Round (Task & Summaries)" with a "Check Results" gate.
- Each `add` accepts text strings, dictionaries, and file paths, then LLM-extracts content (preserving `[1](url)` markers), a concise 2–3 sentence summary, and references (IDs, descriptions, URLs); `complete` then collects, deduplicates on normalized keys (URLs prioritized over descriptions), renumbers sequentially from 1, and generates URLs (file paths → `file://`, preserve HTTP/HTTPS, extract URLs from descriptions when needed).
- Final reports are LLM-organized markdown with integrated summaries, `[number](url)` citations, a numerical References section with URLs/descriptions, absolute file paths, file-locked writes for concurrent safety, plus per-call caching/locking; users are deep researcher, deep analyzer, and browser.
- On GAIA, Evolved reaches 89.04% average on Test (Level 2: 85.53%, Level 3: 81.63%) and 93.33% on Validation (Level 1: 96.23%, Level 2: 93.02%, Level 3: 88.46%), up from Vanilla 89.70% on Validation with the largest gain on Level 2 (+5.26 points); on HLE, Evolved scores 59.6 versus Vanilla 55.2 (+7.97%), beating Kimi K2.6 Thinking (54.0), GPT-5.5 Pro (57.2), and GPT-5.4 Pro (58.7) but trailing Claude Mythos Preview (64.7).
- Cumulative ablation on GAIA Test: Planning alone 36.54 → +Researcher 57.14 → +Browser 72.76 → +Analyzer 79.07 (Level 3: 46.94 → 61.22) → +Tool Generator 89.04 (Level 3: 61.22 → 81.63); costs scale from ~30 s / ~5k tokens (simple) to ~3 min / 25k tokens (medium) to ~10 min / 100k tokens (high-complexity multimodal); the Tool Generator produced over 50 TCP-registered tools with ~30% reuse.

## 9. [[wiki/09-planning-fragment|Planning Fragment: Structured Plan Generation and Adaptive Execution]]

**In one sentence:** This garbled fragment states that AGENTORCHESTRA first generates a structured plan then sequentially invokes specialized sub-agents, with the planning agent updating the strategy when errors occur or expediting delivery when the solution is obtained early.

- AGENTORCHESTRA first generates a structured plan and then executes it by sequentially invoking specialized sub-agents, as illustrated in Figure 11.
- The deep_analyzer_agent is initially employed to extract and analyze code embedded in an image, followed by the python_interpreter tool executing the extracted code.
- The browser_use_agent retrieves a referenced target URL / C++ source code and analyzes its algorithmic structure.
- When the required solution is obtained ahead of schedule, the agent expedites delivery of the final answer.
- If errors or incomplete results are detected, the planning agent promptly updates the execution strategy to ensure robust and reliable task completion.
- The fragment includes a garbled Level 1 task trace (Task ID: 1f975693-876d-457b-a649-393859e79bf3) for extracting Calculus page numbers from audio, with progress markers from 1/5 (20.0%) to 5/5 (100.0%).
- The trace reports final page numbers 132, 133, 134, 197, 245, parsed, sorted in ascending order, and formatted as a comma-delimited list.

## 10. [[wiki/10-algorithmic-structure|Algorithmic-Structure Inference and Cross-Modal Case Studies]]

**In one sentence:** Even without a C++ runtime, AgentOrchestra infers quicksort structure to solve a Python-to-C++ sorting task (answer 47), transcribes audio page numbers into a sorted list, and corrects a browser agent's miscount (6 → 4) in a video letter-counting task via coordinated planning and specialized sub-agents.

- Without a C++ runtime environment, AgentOrchestra infers the retrieved code implements the quicksort algorithm and the deep_analyzer_agent reasons directly about the expected sorted output to generate the final answer.
- Level-2 task (ID: b7f857e4-d8aa-4387-af2a-0e844df5b9d8) chains Python-script execution to a URL containing C++ source, browser retrieval of that source, and sorting of `[35, 12, 8, 99, 21, 5]`.
- The sorted list is `[5, 8, 12, 21, 35, 99]` (0-based indexing), so the 3rd integer is 12, the 5th is 35, and their sum is 47.
- The Planning Agent creates a 5-step plan (steps 0–4, 0/5 completed at trace start): extract Python from image, execute it to get URL, browser-retrieve C++ code, compile/run against the array, and sum the 3rd and 5th integers.
- Example 3 (Audio, Level 1) requires transcription of a professor's announcement, extraction of all referenced page numbers, and output as a comma-delimited list sorted in ascending order.
- Example 4 (Video) requires web navigation to a video episode, navigation to a timestamp, visual extraction of an on-screen phrase, and character-level counting of a specified letter.
- The gpt-4.1-powered browser_use_agent misidentifies the phrase "EPISODE SELECT" as containing six instances of "E", while the subsequent deep_analyzer_agent corrects this to four through fine-grained analysis.

## 11. [[wiki/11-multimodal-audio-evidence|Multimodal Audio Evidence — Example 4: Counting "E" in "EPISODE SELECT"]]

**In one sentence:** In Example 4, AgentOrchestra decomposes a Game Grumps Sonic (2006) video question into browser navigation and phrase-analysis sub-tasks, identifies the on-screen phrase as "EPISODE SELECT", and counts 4 occurrences of the letter "E" while the planning agent verifies completion and terminates the flow early to avoid unnecessary sub-agent calls.

- The question asks for the Game Grumps Sonic the Hedgehog (2006) Let's Play begun in 2012, specifically the phrase in white letters on a red background shown 30 seconds into the first episode.
- The task plan (ID: game_grumps_sonic_analysis) has 5 steps at 0/5 completed (0.0%), with 0 completed, 0 in progress, 0 blocked, 5 not started.
- The browser sub-task navigates to https://www.youtube.com/watch?v=t7AtQHXCW5s, identified as "Sonic '06: Oh No - PART 1 - Game Grumps" by channel GameGrumps, upload year 2012.
- At approximately 30 seconds the observed phrase is "EPISODE SELECT", described as appearing at the top left above a game menu with Sonic shown.
- The identified phrase has length 14, and the total count of letter "E" (uppercase or lowercase) is 4.
- Character-by-character analysis places "E" at positions 1, 7, 10, and 12 of "EPISODE SELECT" (position 8 is a space).
- Word-by-word analysis reports "EPISODE" contains 2 "E"s (positions 1 and 7) and "SELECT" contains 2 "E"s (positions 2 and 4), for 4 total.
- The planning agent evaluates whether the output satisfies task objectives, dynamically verifies completion, and terminates the flow early with each step's outcome recorded, as shown in "Figure 13: Execution trajectory of AGENTORCHESTRA for Example 4."

## 12. [[wiki/12-case-study-task-trace|Level-3 Deep-Task Case Trace — Spreadsheet, XML in ZIP (Task 9b54f9d9)]]

**In one sentence:** AgentOrchestra solves a Level-3 multi-modal task by planning five steps and using the deep_analyzer_agent to unpack a ZIP, match 99 spreadsheet foods into synonym pairs to isolate “turtle soup” as the sole singleton, and map it to the XML CATEGORIES text element “Soups and Stews” (Figure 14).

- The question asks which text element under CATEGORIES in the XML would contain the one food that does not appear a second time under a different name, from ZIP `9b54f9d9-35ee-4a14-b62f-d130ea00317f.zip` containing XML plus spreadsheet `food_duplicates.xls`.
- The spreadsheet holds 99 food items arranged in 11 × 9 cells, where almost every item is paired with a synonym elsewhere (e.g., “dried cranberries” ↔ “craisins”, “pop” ↔ “soda”, “cilantro” ↔ “coriander”, plus “foie gras = fatty goose liver”, “pigeon = squab”, “cow meat = beef”, “crawdad = mudbug”, “hot wings = buffalo wings”).
- Systematic synonym matching leaves exactly one entry with no counterpart: “turtle soup” appears only once, so the only logically accommodating XML category is “Soups and Stews”.
- The verbatim final answer in the trace is: the text element “Soups and Stews” under CATEGORIES is the one that would contain the single non-duplicated food item.
- The Planning Agent creates plan `food_analysis_plan` with 5 steps at 0/5 completed (0.0%; 0 completed, 0 in progress, 0 blocked, 5 not started): extract ZIP, parse spreadsheet for duplicates, parse XML CATEGORIES, identify the unique food, map it to the XML element and answer.
- The planning agent supervises, validates intermediate outputs, and dynamically adapts the plan on ambiguity/error, while `deep_analyzer_agent` is tasked with unpacking the ZIP, enumerating foods and synonym pairs, isolating the unique item, and parsing XML categories.
- The example is framed as complex multi-modal reasoning requiring extraction of a compressed archive plus cross-format integration of tabular (spreadsheet) and structured (XML) data with semantic mapping to categories.

## 13. [[wiki/13-environment-context-rules|Environment context rules — strategically based on task]]

**In one sentence:** The chunk defines `ENVIRONMENT_CONTEXT_RULES` as a list of per-environment rules with `<state>`, `<vision>`, and `<interaction>` components, embedded in a ReAct-based tool-calling system prompt alongside case studies (multi-agent debate, GitHub Sokoban deployment, browser operation) that show how environment interaction is managed.

- `ENVIRONMENT_CONTEXT_RULES` are provided as a list where each rule consists of three components: `<state>`, `<vision>` (if screenshots of the environment are available), and `<interaction>`.
- The debate example uses a debate manager agent plus Alice as Finance Expert (market trends, financial metrics, investment strategies) and Bob as Mathematics Expert (quantitative analysis, statistical models, risk assessments) coordinated via the ACP protocol.
- The G.3 GitHub case builds an HTML Sokoban mini-game via `create_dir('sokoban-mini')`, `write()` of 691 bytes, 1634 bytes, and 3267 bytes, then `create_repository(name='sokoban-mini')`, `git_init`, `git_commit(message='Initial commit: Simple HTML Sokoban mini-game')` yielding commit `abe2b70d`, `git_push`, and `get_repository` verification with push-error recovery.
- The G.4 browser case searches for "python programming" using simultaneous DOM-structure plus visual-element processing, hierarchical DOM parsing, and handling of JavaScript-driven/async content, popups, redirects, and dynamic changes.
- The browser environment is dual-mode: conventional multi-modal models with DOM manipulation (limited to clicking and controlling page elements without pixel-level operations) plus `computer-use-preview` for operator-like pixel-level precision operations.
- The foundational agent is a ReAct-based tool-calling architecture with a "thinking-then-action" paradigm, memory summarization, and a `done` tool called when the TASK is complete, when `max_steps` is reached, or when continuation is absolutely impossible.
- The system prompt is split into a static system prompt (role, capabilities, behavioral guidelines) and a dynamic agent message prompt (task instructions, environmental state, execution history), assembled via `SYSTEM_PROMPT_TEMPLATE` from `agent_profile`, `agent_introduction`, `language_settings`, `input`, `agent_context_rules`, `environment_context_rules`, `tool_context_rules`, `example_rules`, `reasoning_rules`, and `output`.

## The argument in five moves

1. Start from protocol gaps: A2A and MCP leave lifecycle, versioning, context, self-evolution, and environments-as-first-class unmanaged, so TEA unifies Tool, Environment, and Agent as versioned resources with explicit lifecycles, context/version management, and evolution hooks.
2. Build the machinery: coroutine-based async execution with six Basic Managers, three context protocols (TCP/ECP/ACP) with managers plus servers, six bidirectional transformations (A2T/T2A/E2T/T2E/A2E/E2A), and a Self-Evolution Module using textgrad and self-reflection with version-manager lineage and rollback.
3. Instantiate AgentOrchestra hierarchically: a central planning agent decomposes goals and routes sub-tasks to specialized sub-agents (deep researcher, browser-use, deep analyzer, tool generator, reporter) with localized tool ownership, perception–interpretation–action cycles, adaptive replanning, and TCP/ECP/ACP-mediated coordination.
4. Show it works empirically: Evolved beats Vanilla and strong external baselines with 89.04% GAIA Test and 93.33% GAIA Validation, 59.6 HLE with tools, consistent GPQA/AIME gains across backbones, and cumulative ablations where each added sub-agent plus the tool generator (50+ tools, ~30% reuse) lifts scores, at costs scaling from seconds to minutes by task complexity.
5. Ground it in traces and prompts: plan-then-execute case studies (Kipchoge/Moon computation, Python-to-C++ quicksort inference, audio page lists, video phrase counting with analyzer error-correction, spreadsheet/ZIP synonym-to-category mapping, Sokoban/GitHub and browser operations, debate coordination) run under ReAct thinking-then-action prompts with agent/environment/tool context rules and reporter-managed citations.
