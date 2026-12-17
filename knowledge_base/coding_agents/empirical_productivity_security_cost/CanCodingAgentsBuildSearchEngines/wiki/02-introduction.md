> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 1 Introduction
**In one sentence:** Building customized search engines still demands scarce specialist effort, and the paper introduces the 47-task Search-Engine Bench to test how far coding agents can autonomously build effective and efficient ones — finding a best Score@1 of only 52.7% across 14 configurations and four recurring capability bottlenecks.
## Key points
- Search engines underpin web search, question answering, online advertising, and retrieval-augmented generation (RAG), and because data characteristics and information needs differ by scenario they often must be customized for search quality and operational efficiency — but building them "requires substantial domain expertise" and makes "customized development and optimization costly, time-consuming, and difficult to scale."
- Coding agents can increasingly operate autonomously over extended horizons on repository-level bug fixing, feature development, and reverse engineering, yet existing benchmarks mainly cover general software engineering, command-line workflows, or specialized machine learning tasks, leaving autonomous search-engine development largely unexplored.
- The paper asks verbatim: "To what extent can coding agents autonomously build effective and efficient search engines?"
- Search-Engine Bench comprises 47 realistic and challenging tasks spanning the modern search stack — tuning search pipelines, optimizing multimodal search functions, training search models, and setting up RAG systems — with heterogeneous data types, both CPU and GPU environments, and development budgets ranging from 1 to 6 hours.
- Each task provides (1) concrete functional requirements, (2) public validation data for iterative development, and (3) private held-out queries for isolated evaluation, and agents must produce executable solutions satisfying functional, runtime, resource, and rule-compliance requirements while optimizing predefined task-specific performance metrics.
- Tasks are curated from practical engineering workflows and recent research papers, reviewed by domain experts, and audited through verifier validation and pilot trials; the benchmark is built on the Harbor framework, "offering a unified, containerized evaluation toolkit" for diverse foundation models and coding-agent harnesses.
- Of 14 agent configurations evaluated, Claude Fable 5.2 paired with Claude Code achieves the highest Score@1 of 52.7%, while most other configurations score below 30%.
- Trajectory analysis identifies four bottlenecks: falling back on conventional pipelines instead of tailoring designs, failing to balance quality against latency/memory (over half of zero-score runs failed quality thresholds or exceeded runtime limits), making limited use of validation feedback, and overfitting public validation sets with substantial degradation on unseen queries.
---
## Why search engines, why coding agents now

Search engines are "a fundamental class of software systems" behind web search, question answering, online advertising, and increasingly prevalent LLM-powered retrieval-augmented generation (RAG) services. Because data characteristics and information needs vary across application scenarios, search engines often need customization or adaptation for specific requirements for search quality and operational efficiency — yet that customization is costly, time-consuming, and difficult to scale because it demands substantial domain expertise.

Recent advances in coding agents show potential to automate a broad range of software engineering tasks, and with increasing foundation-model capabilities agents are "becoming capable of operating autonomously over extended horizons" on complex tasks from repository-level bug fixing to substantial feature development and reverse engineering. Existing agent benchmarks, however, primarily focus on general software engineering, command-line workflows, or specialized machine learning tasks. Autonomous development of search engines is largely unexplored, which motivates the central question:

> "To what extent can coding agents autonomously build effective and efficient search engines?"

## Search-Engine Bench

To investigate systematically, the paper introduces **Search-Engine Bench**, a benchmark of **47 realistic and challenging tasks** spanning the modern search stack, such as tuning search pipelines, optimizing multimodal search functions, training search models, and setting up retrieval-augmented generation systems.

Each task provides:

| # | Asset provided to the agent / evaluator |
|---|---|
| 1 | Concrete functional requirements |
| 2 | Public validation data for iterative development |
| 3 | Private held-out queries for isolated evaluation |

Agents must produce executable solutions that not only satisfy functional, runtime, resource, and rule-compliance requirements, but also optimize the predefined task-specific performance metrics. Tasks cover heterogeneous data types and both CPU and GPU environments, with development budgets ranging from 1 to 6 hours.

To ensure quality and reliability, all tasks are curated from practical engineering workflows and recent research papers, reviewed by domain experts, and audited through verifier validation and pilot trials. The benchmark is built upon the Harbor framework (Merrill et al., 2026), "thereby offering a unified, containerized evaluation toolkit that facilitates the integration and evaluation of diverse foundation models and coding-agent harnesses."

### Benchmark composition and construction (Figure 2)

![Figure 2, part 1](images/source-p3-1.png)
![Figure 2, part 2](images/source-p3-2.png)
![Figure 2, part 3](images/source-p3-3.png)

Figure 2 is a three-part overview: **(a) Task construction** — three domain reviewers screen candidate problems from production workflows and top-tier papers, followed by Harbor implementation and verifier validation, and agent-in-the-loop pilot trials with full re-verification after revisions; **(b) Benchmark composition**; **(c) Evaluation protocol** — agents iterate in an isolated container (Stage 1), after which a fresh verifier container grades the deliverable under runtime limits and audits files and trajectories for compliance (Stage 2).

Task construction screened candidates on realism, headroom, and deduplication ("screened by 3 domain reviewers"), then packaged each task with a natural prompt and pinned assets plus verifier and anti-shortcut checks, ran pilot trials with spec audit, end-to-end runs, and expert trajectory and defect review, released "47 tasks" as "containerized Harbor tasks, audited & reproducible," and sent any revision through "full re-verification."

The 47 tasks break down by search-stack stage as follows:

| Search-stack stage | Tasks | Scope |
|---|---:|---|
| Core Search Pipeline | 31 | indexing · retrieval · ranking |
| Model Training | 8 | embeddings · rerankers · alignment |
| Retrieval-Augmented Generation | 8 | agentic search · long-term memory |
| **Total** | **47** | |

Other composition axes shown in Figure 2:

| Axis | Breakdown |
|---|---|
| Design starting point | 37 From scratch · 10 Baseline |
| Compute environment | 24 CPU · 23 Single GPU |
| Access mode | 21 Offline · 26 Gateway API |
| Objective emphasis | 42 Quality · 5 Efficiency |
| Data types | Structured · Code · Vectors |
| Domains | biomedicine · law · finance · humanities · … |
| Languages | English · multilingual · cross-lingual |

The Harbor task package for evaluation contains a requirement (objective · target interface), an initial workspace (corpus · val split · baseline), a pinned stack (libs · weights · gateway APIs), and budgets & rules (dev time · runtime limits · rules).

## What the evaluation found

The paper evaluates 14 agent configurations on Search-Engine Bench (Figure 1), pairing representative LLMs with widely used agent harnesses, and finds "substantial performance disparities across configurations":

> "Claude Fable 5.2 paired with Claude Code achieves the highest Score@1 of **52.7%**, demonstrating the promising capabilities of frontier coding agents. However, most other configurations score below 30%, highlighting the limitations of current coding agents in autonomous search engine development."

### Four common capability bottlenecks

Further analysis of agent trajectories identifies **four common capability bottlenecks**:

| # | Bottleneck | Evidence described in the Introduction |
|---|---|---|
| 1 | Agents often fall back on conventional search pipelines rather than tailoring system designs to task-specific requirements. | Qualitative pattern from trajectory analysis. |
| 2 | Balancing search quality against latency and memory constraints remains a major challenge. | Over half of zero-score runs failed to meet quality thresholds or exceeded runtime limits. |
| 3 | Agents make limited use of validation feedback to guide system refinement and performance optimization. | Qualitative pattern from trajectory analysis. |
| 4 | Agent-developed systems tend to overfit public validation sets. | Substantial performance degradation on unseen queries. |

These findings, the paper states, "highlight key directions for advancing coding agents in autonomous search engine development."

## Contributions

The Introduction summarizes its contributions as follows:

- It identifies autonomous search engine development and optimization as an important and underexplored problem for coding agents, requiring both functional correctness and the joint optimization of search quality and operational efficiency under practical resource constraints.
- It introduces Search-Engine Bench, a benchmark of 47 realistic and challenging tasks covering diverse search scenarios, data types, and engineering objectives, together with publicly available benchmark data, a unified containerized evaluation toolkit, and support for community contributions.
- It conducts a systematic evaluation of 14 agent configurations on Search-Engine Bench and identifies four recurring capability bottlenecks through detailed trajectory analysis, providing empirical insights into the limitations of current coding agents and directions for future research.

**Covers:** Section 1 Introduction — motivation, the Search-Engine Bench idea (47 tasks, Harbor-based, 1–6 hour budgets), the 14-configuration evaluation with best Score@1 of 52.7%, the four capability bottlenecks, stated contributions, and Figure 2's overview of task construction, benchmark composition, and evaluation protocol.
