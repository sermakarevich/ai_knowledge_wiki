---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: A Survey on Agent Workflow -- Status and Future

### Q1. What two dimensions does the survey use to classify agent-workflow systems, and how many systems does it compare?

> [!tip]- Answer
> The survey classifies systems along functional capabilities (e.g. planning, multi-agent collaboration, external API integration) and architectural features (e.g. agent roles, orchestration flows, specification languages).
> It applies this scheme to over 20 representative systems spanning academic frameworks and industrial implementations to highlight common patterns, technical challenges, and emerging trends.
> See [[wiki/01-survey-overview|Survey Overview]].

### Q2. What three features must be validated before a system counts as an agent, and what are the brain and body of an agent?

> [!tip]- Answer
> A system qualifies as an agent rather than a static LLM wrapper only once autonomy, interactivity, and adaptability are validated, with LLMs dynamically directing their own processes and tool usage.
> The brain (usually an LLM) handles reasoning, planning, and reflection, while the body of built-in memory plus external tools completes actions.
> See [[wiki/02-definitions-and-framework|Agent, Workflow, MAS and Framework]].

### Q3. What are the three layers of the typical agent-workflow architecture and the five workflow modes?

> [!tip]- Answer
> The three layers are UI/UX for intuitive user interaction, Workflow Management coordinating execution between the other two layers, and Agent Collaboration enabling multiple agents to cooperate, communicate, and delegate subtasks.
> The five modes are Chain, Parallelization, Routing, Orchestrator–Workers, and Evaluator–Optimizer, executed as either static fixed-order or dynamic adaptive workflows.
> See [[wiki/02-definitions-and-framework|Agent, Workflow, MAS and Framework]].

### Q4. How is a workflow represented, what are the four stages of workflow evolution, and what is the auto-pervasive target?

> [!tip]- Answer
> A workflow manages repetitive ordered tasks (asking the user for information, invoking tools, responding) and is commonly represented as a directed graph whose nodes are decision points and whose edges are temporal or dependency relations.
> Evolution runs from Business Process Management through Data-driven Science and Research Workflow and Agent Workflow to Autonomous Pervasive, whose target is auto-pervasive agents that act only from general prompts while continuously acting, reasoning, and adapting.
> See [[wiki/02-definitions-and-framework|Agent, Workflow, MAS and Framework]].

### Q5. How does ReWoo's reasoning strategy differ from ReAct's, and what follows from that difference?

> [!tip]- Answer
> ReAct interleaves natural-language reasoning traces with task-specific actions in a step-by-step tool-feedback loop, and it underpins LangChain Agent, AutoGPT, WebGPT, HuggingGPT, and DSPy.
> ReWoo instead uses reasoning-without-observation: it plans tool calls in advance and executes them collectively in a planner-plus-executor pattern, giving low token cost and low coupling between components.
> See [[wiki/03-comparative-analysis|Comparative Analysis]].

### Q6. How does AutoGen's OptiGuide workflow divide labor, and what dimensions does Table 2 use to contrast architectures?

> [!tip]- Answer
> In OptiGuide a Commander agent coordinates a Writer for code generation and explanation and a Safeguard for code safety checking, executing Python and routing debugging information back until completion or timeout.
> Table 2 contrasts systems by Agent Roles, Flow (Control/Mixed/Data), Representation (e.g. DAG, stage-based, trace), Language, Protocol, and Deployment.
> See [[wiki/03-comparative-analysis|Comparative Analysis]].

### Q7. What are the four workflow-level optimization strategies and their key limitations?

> [!tip]- Answer
> The four strategies are manual reconstruction, heuristic algorithms, Bayesian optimization, and generative (LLM-based) optimizers, motivated by token consumption where each LLM invocation escalates cumulative cost and forces a performance-versus-latency/cost trade-off.
> Manual methods fail for many-agent workflows, heuristics fall into local optima with brittle manually set parameters, Bayesian methods are unverified on larger workflows, and generative optimizers hardly handle non-text parameters and underperform on stateful and distributed workflows.
> See [[wiki/04-optimization-and-applications|Workflow Optimization and Applications]].

### Q8. Across which five domains are agent workflows applied, and what does scene customization involve?

> [!tip]- Answer
> Applications span healthcare (TxAGENT, LangChain medical QA), urban planning (cyclical planning–simulation–optimization), finance (FinRobot, multi-agent investment analysis), education (MOOC feedback, von Neumann MAS), and law (MASER legal simulation).
> Scene customization adapts a general framework to a domain by tailoring task flows, specialized agent roles, domain tools, and feedback mechanisms, such as literature retrieval for research assistants versus code generation and debugging for programming agents.
> See [[wiki/04-optimization-and-applications|Workflow Optimization and Applications]].

### Q9. What does the supplied chunk for Security, Future Work and Conclusion actually contain, and why can no conclusion claims be extracted?

> [!tip]- Answer
> The chunk contains no conclusion prose, findings, or future-work statements, only garbled two-column bibliography fragments for references [12]–[65] following a bare "IX.CONCLUSION" header.
> Per the no-invention rule, the wiki page therefore records the chunk as empty/garbled for its planned topic rather than summarizing the survey's conclusion.
> See [[wiki/05-security-future-conclusion|Security, Future Work and Conclusion]].

### Q10. What do bibliography entries [53]–[76] cite, and what anomaly does entry [53] represent?

> [!tip]- Answer
> Entries [54]–[73] cite agent-workflow frameworks, platforms, and protocols including AgentUniverse, AgentVerse, Agno, CAMEL, ChatDev, LangGraph, Magentic-One, n8n, Semantic Kernel, and the Agent2Agent (A2A) protocol, with most GitHub entries accessed 2025-04-14.
> Entry [53] is the anomaly: a MAPF-search paper by Ivanashev, Andreychuk, and Yakovlev (Springer, 2022), alongside Zhao et al.'s Swift and workflow-notation papers in entries [74]–[75].
> See [[wiki/06-references|References [53]–[76]: Frameworks, Platforms, and Protocols]].

### Q11. For a large stateful distributed workflow with many agents under tight token and latency budgets, which optimization strategy would you recommend and why?

> [!tip]- Answer
> I would recommend against manual reconstruction and Bayesian optimization because the former cannot scale to many agents and the latter is unverified on large workflows, and against a pure generative optimizer because it underperforms on stateful distributed execution and non-text parameters.
> I would instead pilot heuristic or reinforcement-based adaptive scheduling with multi-objective, resource-aware tuning while containing LLM-optimizer use to text-level suggestions, since that best matches scale, discreteness, and dynamic uncertainty despite heuristic parameter sensitivity.
> See [[wiki/04-optimization-and-applications|Workflow Optimization and Applications]].
