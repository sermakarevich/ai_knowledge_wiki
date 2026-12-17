# **1 Introduction**

### **1 Introduction**

Search engines are a fundamental class of software systems that underpin a wide range of applications,
from web search (Bajaj et al., 2016; Craswell et al., 2025), question answering (Yang et al., 2018), and
online advertising to the increasingly prevalent retrieval-augmented generation (RAG) services powered by
LLMs (Lewis et al., 2020; Yang et al., 2024b; Asai et al., 2026). Given the diversity of data characteristics and
information needs across application scenarios, search engines often need to be customized or adapted to meet
specific requirements for search quality and operational efficiency. However, building effective search engines
requires substantial domain expertise and typically demands considerable effort from specialized engineers,
making customized development and optimization costly, time-consuming, and difficult to scale.


Recent advances in coding agents have demonstrated their potential to automate a broad range of software
engineering tasks (Yang et al., 2024a; Wang et al., 2025). With the increasing capabilities of foundation models,
coding agents are becoming capable of operating autonomously over extended horizons and tackling complex
tasks, ranging from repository-level bug fixing to substantial feature development and reverse engineering.
Yet existing agent benchmarks primarily focus on general software engineering, command-line workflows, or
specialized machine learning tasks (Jimenez et al., 2024; Merrill et al., 2026; Chan et al., 2025; Ouyang et al.,
2025; Starace et al., 2025), leaving the autonomous development of search engines largely unexplored. In this
context, we ask: **To what extent can coding agents autonomously build effective and efficient search engines?**


To systematically investigate this question, we introduce **Search-Engine Bench**, a benchmark comprising **47**
**realistic and challenging tasks** spanning the modern search stack, such as tuning search pipelines, optimizing
multimodal search functions, training search models, and setting up retrieval-augmented generation systems.
Each task provides the following assets: (1) concrete functional requirements, (2) public validation data for
iterative development, and (3) private held-out queries for isolated evaluation. Agents are required to produce
executable solutions which not only satisfy functional, runtime, resource, and rule-compliance requirements,
but also optimize the predefined task-specific performance metrics. The tasks cover heterogeneous data types
and both CPU and GPU environments, with development budgets ranging from 1 to 6 hours. To ensure task
quality and reliability, all tasks are curated from practical engineering workflows and recent research papers,
reviewed by domain experts, and audited through verifier validation and pilot trials. The benchmark is built
upon the Harbor framework (Merrill et al., 2026), thereby offering a unified, containerized evaluation toolkit
that facilitates the integration and evaluation of diverse foundation models and coding-agent harnesses.


We evaluate 14 agent configurations on Search-Engine Bench (Figure 1), pairing representative LLMs with
widely used agent harnesses. Our experiments reveal substantial performance disparities across configurations.
Claude Fable 5.2 paired with Claude Code achieves the highest Score@1 of **52.7%**, demonstrating the promising
capabilities of frontier coding agents. However, most other configurations score below 30%, highlighting the
limitations of current coding agents in autonomous search engine development. Further analysis of agent
trajectories identifies **four common capability bottlenecks** . First, agents often fall back on conventional search
pipelines rather than tailoring system designs to task-specific requirements. Second, balancing search quality
against latency and memory constraints remains a major challenge, with over half of zero-score runs failing to
meet quality thresholds or exceeding runtime limits. Third, agents make limited use of validation feedback
to guide system refinement and performance optimization. Fourth, agent-developed systems tend to overfit
public validation sets, exhibiting substantial performance degradation on unseen queries. These findings
highlight key directions for advancing coding agents in autonomous search engine development.


**Our contributions are summarized as follows:**


- We identify autonomous search engine development and optimization as an important and underexplored
problem for coding agents, requiring both functional correctness and the joint optimization of search quality
and operational efficiency under practical resource constraints.

- We introduce Search-Engine Bench, a benchmark of 47 realistic and challenging tasks covering diverse
search scenarios, data types, and engineering objectives, together with publicly available benchmark data, a
unified containerized evaluation toolkit, and support for community contributions.

- We conduct a systematic evaluation of 14 agent configurations on Search-Engine Bench and identify four
recurring capability bottlenecks through detailed trajectory analysis, providing empirical insights into the
limitations of current coding agents and directions for future research.


2

**a** **Task construction**


**Production**
**bottlenecks**


**Top-tier**


screened by 3 domain reviewers
realism · headroom · deduplication


**b** **Benchmark composition**



**Implementation & packaging**

natural prompt · pinned assets
verifier & anti-shortcut checks



**Pilot trials & refinement**

spec audit · end-to-end runs
expert trajectory & defect review



**47 tasks released**

containerized Harbor tasks
audited & reproducible



**revision** **→** **full re-verification**



**Search-stack stages** **Data types** **Design axes**

**37** **From scratch** **Baseline** **10**



![](../images/source-p3-1.png)

**31** **[Core Search Pipeline]** indexing · retrieval · ranking


**8** **Model Training** embeddings · rerankers · alignment

**8** **Retrieval-Augmented Generation** agentic search · long-term memory


**c** **Evaluation protocol**



**Structured** **Code** **Vectors**


**Domains** biomedicine · law · finance · humanities · …
**Languages** English · multilingual · cross-lingual



**24** **CPU** **Single GPU** **23**


**21** **Offline** **Gateway API** **26**


**42** **Quality** **Efficiency** **5**



**Harbor**
**task package**


**Requirement**
objective · target interface


**Initial workspace**
corpus · val split · baseline


**Pinned stack**
libs · weights · gateway APIs


**Budgets & rules**
dev time · runtime limits · rules



![](../images/source-p3-2.png)





![](../images/source-p3-3.png)





























**Figure 2** Overview of Search-Engine Bench. (a) **Task construction:** three domain reviewers screen candidate problems
from production workflows and top-tier papers, followed by Harbor implementation and verifier validation, and
agent-in-the-loop pilot trials with full re-verification after revisions. (b) **Benchmark composition:** 47 tasks span three
search-stack stages, six data types across diverse domains and multilingual or cross-lingual tasks, and balanced design
axes. (c) **Evaluation protocol:** agents iterate in an isolated container (Stage 1), after which a fresh verifier container
grades the deliverable under runtime limits and audits files and trajectories for compliance (Stage 2).
