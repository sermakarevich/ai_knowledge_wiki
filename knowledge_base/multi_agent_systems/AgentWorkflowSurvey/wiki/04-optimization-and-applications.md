> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Workflow Optimization and Applications

**In one sentence:** Agent-workflow optimization is underexplored despite extensive work on agent learning and efficiency, and the survey groups it into four strategies — manual reconstruction, heuristic algorithms, Bayesian optimization, and generative (LLM-based) optimizers — while showing workflows already applied across healthcare, urban planning, finance, education, and law via domain-specific scene customization.

## Key points

- Few works explicitly optimize the agent workflow itself (scheduling, coordination structure, workflow representation), despite extensive research on learning strategies, reward shaping, and system efficiency [24].
- Token usage is a significant optimization target because each LLM invocation incurs token consumption whose cumulative cost escalates quickly, forcing a trade-off between model performance and latency/cost control.
- Manual reconstruction works for workflows with few agents after careful analysis and comparison, but workflows with more agents can hardly be optimized this way.
- Heuristic algorithms handle implicit, intricate workflows efficiently and handle discrete models naturally, but easily fall into local optima and depend on manually set parameters that cause large efficiency differences [25].
- Bayesian optimization searches discrete spaces efficiently, improved small-size workflow efficiency and achieved multi-objective optimization, but its effect on larger workflows still needs verification [26].
- Generative (LLM-based) optimizers describe the whole workflow to an LLM, add suggestions back into the workflow, and iterate [27]; they support scalar feedback, natural language, and error messages, but hardly optimize non-text parameters and underperform on stateful and distributed workflows.
- Applications span five domains (TxAGENT and LangChain QA in healthcare [28]; cyclical urban planning [29]; FinRobot and multi-agent investment analysis [30][31]; MOOC feedback and von Neumann MAS in education [32][33]; MASER legal simulation [34]), unified by scene customization of flows, roles, tools, and feedback.

---

## Optimization background

**Covers:** Section V — motivation and goals

Although there has been extensive research on agent optimization techniques — including learning strategies, reward shaping, and system efficiency improvements [24] — "few works have explicitly focused on optimizing the agent workflow itself, such as scheduling, coordination structure, or workflow representation."

Optimization directions named from the workflow view:

- multi-task scheduling
- multi-objective optimization
- resource-aware allocation
- reinforcement learning-based adaptive schedulers

> "Reinforcement-based strategies are particularly promising in dynamic environments, where agents must make decisions under uncertainty and learn optimal policies for long-term efficiency."

Cost/latency mechanism (verbatim claim):

> "Each invocation of a large language model incurs token consumption, and the cumulative cost can quickly escalate. Therefore, there is a necessary trade-off between model performance and latency and cost control."

## Four optimization strategies

**Covers:** Section V — four categories

| Strategy | Mechanism | Strengths | Limitations |
|---|---|---|---|
| Manual Reconstruction | For workflows with a few agents, apply optimization manually after careful analysis and comparison between different strategies | Workable at small scale | Workflows with more agents can hardly be optimized this way |
| Heuristic Algorithm | Optimizers handle workflows that are implicit and intricate without checking each detail; naturally discrete, so they handle discrete models | Largely increases workflow efficiency without checking each detail; handles discrete models | Easy to fall into local optima; manually set parameters cause huge differences in optimization efficiency even with the same algorithm [25] |
| Bayesian Optimization | Search in discrete space [26] | Greatly improved efficiency of small-size workflows; successfully achieved multi-objective optimization | Effect on larger workflows still needs to be verified |
| Generative Optimizer | Describe the whole workflow to LLMs to generate suggestions, add suggestions to the workflow, and give it back to LLMs for more suggestions [27] | Great adaptability; supports scalar feedback, natural language, and error messages for optimization | Dependency on LLM means non-text parameters can hardly be optimized; performance on stateful functions and distributed workflows not in line with expectations |

## Applications across domains

**Covers:** Section VI — Application (Fig. 3, refs [28]–[34])

> "Currently, agent workflows have been applied across various fields, including healthcare, urban, finance, education, and law." (Fig. 3. Applications of Agent Workflow in Various Fields)

- **Healthcare:** Gao, S. et al. [28] developed TxAGENT, a precision-medicine therapeutic agent based on a multi-modal adaptive model employing multi-step reasoning and real-time biomedical knowledge retrieval to dynamically generate personalized treatment plans; Min, R. et al. studied a LangChain + LLM medical question-answering system with a dynamic tool-selection mechanism switching between knowledge graphs and search engines to improve accuracy.
- **Urban Planning:** Ni, H. et al. [29] proposed a multi-agent LLM-based cyclical urban planning framework employing automated profiling generation and memory reflection mechanisms for a dynamic closed-loop process of planning, simulation, and optimization.
- **Finance:** Yang, H. et al. [30] proposed FinRobot — an open-source AI agent platform where modular agents collaborate and Chain-of-Thought (CoT) technology simulates human analysts' reasoning, decomposing complex financial problems into logical steps and optimizing task execution through dynamic scheduling; Han, X. et al. [31] optimized a multi-agent collaborative system to enhance investment analysis, leveraging agent collaboration architectures to improve accuracy.
- **Education:** Morales-Chan, M. et al. [32] developed an AI agent workflow using the LangChain framework and OpenAI API to provide personalized feedback for massive open online courses (MOOCs); Jiang, Y. H. et al. [33] proposed a von Neumann multi-agent system simulating human cognitive processes, enabling task deconstruction, self-reflection, and short-term/long-term memory management for complex information integration and personalized teaching.
- **Law:** Yue, S. et al. [34] studied the Multi-agent Legal Simulation Driver (MASER), which generates scalable synthetic data by simulating interactive legal scenarios, providing a rich training resource for legal AI.

## Scene customization

**Covers:** Section VI — Scene Customization paragraph

> "Scene Customization refers to the process of adapting a general-purpose agent workflow framework to meet the requirements of specific application domains—such as academic research assistants, financial analysts, programming companions, or DevOps engineering assistants."

It involves customizing task flows, defining specialized agent roles, selecting and integrating domain-specific tools, and designing appropriate feedback mechanisms. Examples given:

- a research assistant may emphasize literature retrieval, citation formatting, and document summarization
- a programming agent focuses on code generation, debugging, and API usage
- a DevOps agent is tailored for deployment workflows, log analysis, and system health monitoring

**Covers:** Section V (Optimization) and Section VI up to Scene Customization; refs [24]–[34] and Fig. 3 as present in the chunk.
