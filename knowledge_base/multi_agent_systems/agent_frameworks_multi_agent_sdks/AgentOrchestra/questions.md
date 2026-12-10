---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: AgentOrchestra: Orchestrating Multi-Agent Intelligence with the Tool-Environment-Agent(TEA) Protocol

### Q1. Which three protocol-level gaps in A2A and MCP motivate the TEA protocol, and what does TEA unify?
> [!tip]- Answer
> The three gaps are fragmented lifecycle and context management, no protocol-level self-evolution, and environments not treated as first-class managed components with explicit boundaries. TEA answers by modeling Tool, Environment, and Agent as first-class, versioned resources with explicit lifecycles, end-to-end context/version management, and closed-loop evolution hooks. It extends rather than replaces MCP and A2A. See [[wiki/01-agentorchestra-overview|AgentOrchestra Overview]].

### Q2. What do the TCP, ECP, and ACP protocols each manage, and what is the six-component agent interaction model?
> [!tip]- Answer
> ACP manages agent registration and coordination, TCP manages parameterized tool calls, and ECP manages external context with observation and action interfaces. The six agent components are Agent, Environment, Model, Memory, Observation (tasks, environment states, execution history, available tools/sub-agents), and Action executed via TCP. Agents run a continuous perception–interpretation–action cycle until objectives or termination conditions are met. See [[wiki/02-tea-core-protocols|TEA Core Protocols]].

### Q3. What scores does AgentOrchestra Evolved reach on GAIA Validation, and how do they compare with Vanilla and external baselines?
> [!tip]- Answer
> Evolved scores 96.23 (L1), 93.02 (L2), 88.46 (L3), 93.33 average versus Vanilla 92.45 / 88.37 / 88.46 / 89.70, an improvement of 4.09% / 5.26% / 0.00 / 4.05%. It exceeds external baselines agent-2030 and Alita (both 87.27 avg), Langfun (79.39), and AWorld (77.58). The largest Vanilla-to-Evolved gain is on Level 2 (+5.26 points) while the Level 3 score is preserved. See [[wiki/03-gaia-test-results|GAIA Test Results]].

### Q4. Why must agents be a core pillar of TEA, and what distinguishes internalizable from non-internalizable tools?
> [!tip]- Answer
> Agents mediate the tool boundary: symbolic tools such as math reasoning, JSON formatting, and code generation can be internalized into LLM parameters via RL/SFT, while tools tied to physical devices, external infrastructures (databases, APIs), or rigid proprietary protocols remain non-internalizable. Agents also supply memory that overcomes context limits, bridge the LLM "virtual world" into grounded execution validated by environmental feedback, and add autonomy via subgoals and adaptive replanning. VLA-style action mapping and CFG-constrained function calling are compromises, not true internalization. See [[wiki/04-agent-design-discussion|Agent Design Discussion]].

### Q5. How does TEA compare with A2A and MCP on features and scalability in Table 6?
> [!tip]- Answer
> TEA fully supports (✓) agent first-class, multi-agent, tracer, memory, entity lifecycle, version management, self-evolution, context management, and entity transformations, while A2A is partial (▲) on agent first-class, multi-agent, and context management and MCP is unsupported (×) on all of them. Scalability is O(log n) for TEA via tree-structured indexing and hierarchical routing, versus O(n²) for flat peer-to-peer A2A and O(n) for MCP candidate-pool traversal. All three are model-agnostic and framework-agnostic; key strengths are TEA "Unified", A2A "Interop.", MCP "Standard.". See [[wiki/05-related-work-comparison|Related-Work Comparison]].

### Q6. What are the six TEA protocol transformations, and how is the Self-Evolution Module formalized?
> [!tip]- Answer
> The six transformations are Agent-to-Tool (A2T), Tool-to-Agent (T2A), Environment-to-Tool (E2T), Tool-to-Environment (T2E), Agent-to-Environment (A2E), and Environment-to-Agent (E2A), enabling dynamic role reconfiguration such as packaging the deep-researcher workflow as a search tool or consolidating browser actions into a toolkit. The Self-Evolution Module wraps prompts, tool/agent/memory/environment code, and successful solutions as evolvable variables optimized by textgrad and self-reflection, registering accepted versions via the version manager with lineage and rollback. Formally, TEA = ⟨TCP, ECP, ACP, M, PTEA⟩ with interface consistency and closure/compositionality. See [[wiki/06-execution-environments|Execution Environments and Transformations]].

### Q7. How do the deep researcher, deep analyzer, and browser-use agents each work?
> [!tip]- Answer
> The deep researcher runs multi-round research with parallel searches across six engines (Baidu, Bing, Brave, DuckDuckGoSearch, Firecrawl, Google) plus LLM search models, issuing follow-up queries until completeness. The deep analyzer handles text, PDF, image, audio, video, and zip/URL inputs via LLM classification with extension fallback, an overall file-summary early-termination check, type-specific strategies, and multi-round refinement. The browser-use agent automates web interaction via the browser_use library with goto/input/scroll/click actions, a typical 50-step limit, and per-task call_id subdirectories holding GIF traces and logs. See [[wiki/07-reasoning-and-browser-use|Reasoning and Browser Use]].

### Q8. What are the five stages of the tool-lifecycle pipeline, and how does the Reporter Agent manage citations?
> [!tip]- Answer
> The pipeline runs task analysis (name, description, parameter schema, plan), TCP semantic-search retrieval with compatibility check, LLM-based creation following the Tool base class, evaluation (checking `name`/`description`/`__call__`, discarding failures), and TCP registration with versioning, contract generation, and JSON-manifest persistence. The Reporter Agent exposes `add`, `cite`, `ref`, and `export` actions, LLM-extracts content plus 2–3 sentence summaries and references from each addition, then deduplicates on normalized keys, renumbers from 1, and emits markdown with a numerical References section. Newly registered tools are immediately available to all agents through TCP. See [[wiki/08-pipeline-workflow|Pipeline Workflow]].

### Q9. What is the plan-then-execute pattern in Figure 11, and how does the planning agent adapt mid-execution?
> [!tip]- Answer
> AgentOrchestra first generates a structured plan and then executes it by sequentially invoking specialized sub-agents — e.g., deep_analyzer_agent extracting code from an image, python_interpreter running it, and browser_use_agent retrieving the referenced C++ source. When the solution is obtained ahead of schedule the agent expedites delivery of the final answer, while errors or incomplete results trigger a prompt strategy update. A garbled Level-1 audio trace in the same figure reports Calculus page numbers 132, 133, 134, 197, 245 sorted as a comma-delimited list. See [[wiki/09-planning-fragment|Planning Fragment]].

### Q10. How does AgentOrchestra solve the Python-to-C++ sorting task without a C++ runtime, and what error-correction pattern appears across modalities?
> [!tip]- Answer
> On the Level-2 task chaining a Python script to a Rosetta Code C++ quicksort URL, the system infers the retrieved code implements quicksort and the deep_analyzer_agent reasons directly about the expected sorted output of [35, 12, 8, 99, 21, 5] → [5, 8, 12, 21, 35, 99], summing the 3rd (12) and 5th (35) integers to 47. The same correction pattern appears in the video task, where the gpt-4.1 browser_use_agent miscounts six "E"s in "EPISODE SELECT" and the deep_analyzer_agent corrects it to four. Planning coordinates both cases through explicit 5-step plans executed by sequential sub-agents. See [[wiki/10-algorithmic-structure|Algorithmic-Structure Inference]].

### Q11. In the Game Grumps video case study, what phrase is found, what is the letter count, and how does planning terminate?
> [!tip]- Answer
> The browser sub-task navigates to the "Sonic '06: Oh No - PART 1 - Game Grumps" episode and observes the phrase "EPISODE SELECT" in white letters on a red background at about 30 seconds. Character-by-character and word-by-word analysis counts 4 occurrences of the letter "E" (two in EPISODE, two in SELECT). The planning agent under plan game_grumps_sonic_analysis verifies the output satisfies the objectives and terminates early to avoid unnecessary sub-agent calls. See [[wiki/11-multimodal-audio-evidence|Multimodal Audio Evidence]].

### Q12. How does AgentOrchestra solve the Level-3 spreadsheet-plus-XML ZIP task, and what is the final answer?
> [!tip]- Answer
> Under the 5-step food_analysis_plan, deep_analyzer_agent unpacks the ZIP, parses the 99-item food_duplicates.xls spreadsheet, and systematically matches near-universal synonym pairs (e.g., dried cranberries ↔ craisins, pop ↔ soda, cilantro ↔ coriander). Exactly one entry has no counterpart — "turtle soup" — so the only logically accommodating XML CATEGORIES text element is "Soups and Stews". The case demonstrates cross-format reasoning integrating tabular and structured data with semantic category mapping. See [[wiki/12-case-study-task-trace|Level-3 Case Trace]].

### Q13. What are ENVIRONMENT_CONTEXT_RULES, and how is the agent system prompt assembled?
> [!tip]- Answer
> ENVIRONMENT_CONTEXT_RULES is a list of per-environment rules, each with `<state>`, `<vision>` (if screenshots are available), and `<interaction>` components. The system prompt is assembled via SYSTEM_PROMPT_TEMPLATE from agent_profile, agent_introduction, language_settings, input, agent/environment/tool context rules, example_rules, reasoning_rules, and output. The underlying agent is a ReAct thinking-then-action architecture emitting rigid JSON (thinking, evaluation, memory, next goal, tool) with a `done` tool, illustrated by ACP-coordinated debate, GitHub Sokoban deployment, and dual-mode DOM plus pixel-level browser operation. See [[wiki/13-environment-context-rules|Environment Context Rules]].

### Q14. [Evaluation] Your team needs an auditable multi-agent platform whose tools and prompts keep improving from production feedback — should you adopt TEA over A2A or MCP, and what caveat from the paper should shape the decision?
> [!tip]- Answer
> You should recommend TEA, because unlike A2A and MCP it provides unified lifecycle and semantic versioning, tracer-based audit trails, and protocol-level self-evolution that turn prompts, tools, and solutions into versioned assets with lineage and rollback. The caveat is cost and overhead: complex multimodal tasks take ~10 minutes and ~100k tokens with multi-agent latency, and fine-grained visual localization remains weak, so budget for staged sub-agent use and stronger vision models. This balances TEA's governance and continual-improvement strengths against its efficiency limits. See [[wiki/05-related-work-comparison|Related-Work Comparison]].
