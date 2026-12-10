> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# TEA Core Protocols: ACP, TCP and ECP Context
**In one sentence:** The chunk presents AgentOrchestra as implemented on the Tool-Environment-Agent (TEA) protocol with ACP-managed agents, TCP-managed tools and ECP-managed environments, a six-component agent interaction model, a central planning agent plus five specialized sub-agents, and GAIA/HLE/AIME/GPQA-Diamond empirical results led by 89.04% GAIA Test and 93.33% GAIA Validation accuracy for the Evolved variant.
## Key points
- TEA structures AgentOrchestra around three context managers/servers: Agent Context Protocol (ACP) for agent registration and coordination, Tool Context Protocol (TCP) for parameterized tool calls, and Environment Context Protocol (ECP) for external context, observation and action interfaces.
- Agents follow a six-component interaction model: Agent, Environment, Model, Memory, Observation (tasks, environment states, execution history, available tools/sub-agents), and Action via TCP, where one tool may support multiple actions.
- Agent behavior is a continuous perception–interpretation–action cycle: perceive observation, retrieve memory context, interpret via the unified model interface, execute in the managed environment, then record state transitions and insights back into memory until objectives or termination conditions are met.
- The planning agent (m=50) is the central orchestrator: it interprets the user goal, decomposes it into sub-tasks, dispatches to sub-agents or TCP tools via ACP-mediated communication, builds a unified invocation interface including E2T- and A2T-produced resources, and replans on environment shifts or failures with tracer-based logging.
- Five ACP-managed specialized sub-agents are instantiated: Deep Researcher (parallel breadth-first multi-engine search with follow-up queries), Browser Use (DOM- and pixel-level control integrating browser and computer environments), Deep Analyzer (multi-step multimodal reasoning over text/PDFs/images/audio/video/zip), Tool Generator (semantic search plus code synthesis of TCP-compliant tools), and Reporter (markdown synthesis with deduplicated references and normalized URLs).
- Experimental settings use four benchmarks — GAIA (301 test + 165 validation questions), HLE (2,500 multimodal questions), AIME and GPQA-Diamond — reporting pass@1, with gemini-3-flash-preview for planning (m=50), deep researcher (m=3), tool generator (m=10), deep analyzer (m=3) and reporter, and gpt-4.1 (m=5) plus computer-use-preview(4o) (m=50) for browser-use.
- Evolved (self-reflection-based evolution) outperforms Vanilla (base system without self-evolution): GAIA Test average 89.04% (Level 2: 85.53%, Level 3: 81.63%) and GAIA Validation average 93.33% versus Vanilla 89.70% and external baselines agent-2030 and Alita (87.27%), with the largest Vanilla-to-Evolved gain on Validation Level 2 (+5.26 points).
---
## Figure 2: TEA-based architecture
Figure caption present in chunk:

> "Figure 2: Architecture of AGENT ORCHESTRA implemented based on TEA protocol."

Figure labels visible in the garbled extraction include `Tool Context Protocol (TCP)`, `Environment Context Protocol (ECP)`, `Agent Tools` (Bash, Python, Searcher, Analyzer, Browser, Modify, Github with actions `clone`, `commit`, `create`, `push`, `click`, `scroll`, `keypress`, `type`), `General Tools` (Web, Todo), `MCP Tools`, `Environment Tools` (Computer, Browser, Github&Git, File System), `Local` / `Remote`, `Tools` / `Envs`, transitions `T2E` / `E2T` / `A2T` / `E2T`, `Basic Managers` (Model Manager, Memory Manager, Prompt Manager, Dynamic Manager, Version Manager), and `Self-Evolution Module` (`Tracer`, `TextGrad/Self-Reflection`).

**Covers:** Figure 2 caption and labels as extracted
## 4.1 Agent Design Principles
Within the TEA Protocol framework, agents are described as:

> "autonomous components that follow a structured interaction model with six core components. i) Agent: Managed via the ACP for registration and coordination. ii) Environment: External context and resources managed by the ECP, exposing unified interfaces for observation and action. iii) Model: LLM reasoning engines abstracted by the Basic Managers for model-agnostic interoperability and dynamic switching. iv) Memory: Session-based persistence that records trajectories and extracts reusable insights. v) Observation: The current context, including tasks, environment states, execution history, and available resources (tools and sub-agents). vi) Action: TCP-managed, executed via parameterized tool calls, where one tool may support multiple actions."

Design details for planning and specialized sub-agents are deferred:

> "design principles and the architecture of both planning and specialized sub-agents. Details can be found in Appendix D."

The perception–interpretation–action loop is stated as:

> "The agent first perceives the current observation and retrieves relevant context from memory. It then interprets this information through the unified model interface to determine the optimal action. The action is executed within the managed environment, and the resulting state transitions and insights are recorded back into memory to refine subsequent reasoning cycles. This iterative loop continues until the task objectives are satisfied or a termination condition is reached."

Further details are noted as:

> "Further details are provided in Appendix D.1."

**Covers:** §4.1 Agent Design Principles
## 4.2 Planning Agent
Role stated verbatim:

> "The planning agent is the central orchestrator of AGENT ORCHESTRA. It interprets the user goal, decomposes it into sub-tasks, and dispatches them to specialized sub-agents or TCP tools via ACP-mediated communication while tracking global progress and consolidating intermediate feedback."

Mechanisms stated verbatim:

> "To enable principled orchestration, it leverages long-term memory to guide resource selection and dynamically constructs a unified invocation interface, including resources produced through E2T and A2T transformations."

> "Execution follows an iterative loop of interpretation, allocation, and action, with automatic replanning under environment shifts or execution failures."

> "Session management and tracer-based logging provide auditability and support robust long-horizon task completion."

**Covers:** §4.2 Planning Agent
## 4.3 Specialized Sub-Agents
Introductory claim:

> "To address diverse real-world challenges, AGENT ORCHESTRA instantiates specialized sub-agents tailored for task domains. These sub-agents are managed via the ACP and coordinate through the planning agent to execute complex workflows"

Five sub-agents listed:

- i) Deep Researcher Agent: "Specialized for comprehensive information gathering through multi-round research workflows. It performs parallel breadth-first searches across multiple engines and recursively issues follow-up queries until task objectives are satisfied, producing relevance-ranked, source-cited summaries."
- ii) Browser Use Agent: "Provides automated, fine-grained web interaction by integrating both browser and computer environments under the ECP. It supports DOM-level and pixel-level operations (e.g., mouse movements), achieving unified control over interactive elements."
- iii) Deep Analyzer Agent: "A workflow-oriented module designed for multi-step reasoning on heterogeneous multimodal data (e.g., text, PDFs, images, audio, video or zip). It applies type-specific analysis strategies and iterative refinement to synthesize insights into coherent conclusions."
- iv) Tool Generator Agent: "Facilitates intelligent tool evolution through the automated creation, retrieval, and systematic reuse of TCP-compliant tools. It employs semantic search to identify tools and initiates a code synthesis process to develop new capabilities when gaps are identified."
- v) Reporter Agent: "It aggregates and harmonizes evidence collected by upstream agents (e.g., the Deep Researcher Agent, Browser Use Agent, and Deep Analyzer Agent), then composes structured markdown with automatically deduplicated references and normalized URLs for consistent source attribution."

**Covers:** §4.3 Specialized Sub-Agents (i–v)
## 5 Empirical Studies — settings and GAIA performance in this chunk
Scope stated as:

> "This section presents our experimental setup and results, including benchmark evaluations, baseline comparisons, and comprehensive analysis. Additional examples are provided in the Appendix F."

Settings table (values exactly as in chunk):

| Item | Value in chunk |
|---|---|
| Benchmarks evaluated | GAIA (Mialon et al., 2023), HLE (Phan et al., 2025), AIME, GPQA-Diamond (Rein et al., 2024) |
| GAIA size | 301 test and 165 validation questions |
| HLE size | 2,500 multimodal questions |
| Metric | pass@1 |
| Planning agent backbone | gemini-3-flash-preview, m=50 |
| Deep researcher | gemini-3-flash-preview, m=3 |
| Tool generator | gemini-3-flash-preview, m=10 |
| Deep analyzer | gemini-3-flash-preview, m=3 |
| Reporter | gemini-3-flash-preview (uses gemini-3-flash-preview per "and reporter use gemini-3-flash-preview") |
| Browser-use agent | gpt-4.1 (m=5) and computer-use-preview(4o) (m=50) |
| Meaning of m | maximum number of steps |
| Vanilla definition | base system without self-evolution |
| Evolved definition | variant with self-reflection-based evolution |
| Backbones compared (§5 intro) | two lower-reasoning models (gpt-4o and gpt-4.1), two medium-reasoning models (claude-sonnet-4.5 and grok-4.1-fast), one higher-reasoning model (gemini-3-flash-preview) |
| Scientific/math benchmark setup | instantiate only the Deep Analyzer Agent since deep web research and browser interaction are unnecessary; self-evolution restricted to the analyzer's prompt and solution traces |

GAIA results stated verbatim or with exact numbers:

> "Figure 3 shows that the AGENT ORCHESTRA Evolved variant achieves 89.04% average accuracy on the GAIA Test set, placing it among the leading reported methods rather than merely excelling on a single subset."

> "the gains remain strong on the harder partitions, reaching 85.53% on Level 2 and 81.63% on Level 3, which suggests that the framework scales beyond shallow retrieval-heavy cases."

> "Table 2 further shows that AGENT ORCHESTRA Evolved achieves state-of-the-art performance on the GAIA Validation set with 93.33% average accuracy, improving over both strong external baselines such as agent-2030 and Alita (87.27%) and our Vanilla variant (89.70%)."

Three findings stated in chunk:

1. "the advantage is concentrated on the more agentically demanding settings rather than only on easy questions, indicating that hierarchical decomposition is most useful when the system must coordinate retrieval, interaction, and analysis over long horizons."
2. "the improvement from Vanilla to Evolved is largest on Validation Level 2 (+5.26 points) while preserving the strongest Level 3 score, suggesting that self-evolution primarily strengthens robustness in medium-to-hard coordination regimes instead of overfitting to simple instances."
3. "the combination of strong Test performance and Validation SOTA suggests that the benefit comes from system design rather than benchmark-specific tricks: TEA's explicit environment management reduces failure during cross-environment transitions, while online tool refinement helps recover from capability gaps that would otherwise stall execution."

Design lesson stated:

> "For future agent systems, these results suggest a clear design lesson: competitive GAIA performance requires not only stronger"

Note: the final clause after "stronger" is truncated in the chunk extraction; the Figure 3 numeric block (lines 129–232 in the chunk file) is garbled PDF-text extraction and is not transcribed as reliable numbers beyond the 89.04% / 85.53% / 81.63% / 93.33% / 89.70% / 87.27% / +5.26 figures quoted above.

**Covers:** §5 Experimental Settings through §5.1 GAIA Test/Validation results; Figure 3 garbled numeric block (unreliable extraction, not quoted)
