# Can Coding Agents Build Search Engines?
Source: https://arxiv.org/pdf/2612.16984
Kind: pdf
Fetched: 2026-12-17T09:15:06.746422+00:00
Tool: pdfparse

# **Can Coding Agents Build Search Engines?**

**Jianlyu Chen** [1] _[,]_ [2] _[,]_ [8] _[†]_ **, Bingyu Yan** [2] _[†]_ **, Haoran Jin** [1] _[,]_ [2] _[,]_ [8] _[†]_ **, Niklas Muennighoff** [3] **, Jianjin Zhang** [2] **, Nan Wang** [4] **,**

**Jiahao Wang** [2] _[,]_ [5] **, Lei Xiong** [2] _[,]_ [6] **, Siqi Bao** [7] **, Chaozhuo Li** [2] **, Qiwei Ye** [2] **, Defu Lian** [1] _[,]_ [8] _[∗]_ **, Zheng Liu** [2] _[,]_ [9] _[‡∗]_


1University of Science and Technology of China 2Beijing Academy of Artificial Intelligence 3Stanford University
4Independent 5Institute of Automation, Chinese Academy of Sciences 6Renmin University of China
7Hong Kong University of Science and Technology 8State Key Laboratory of Cognitive Intelligence
9Hong Kong Polytechnic University


_†_ Equal contribution _‡_ Project lead _∗_ Corresponding authors



![](../images/source-p1-1.png)

**60**


**50**


**40**


**30**


**20**


**10**


**0**


|52.7 48.4 Claude Code Codex|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|Col24|Col25|Col26|Col27|Col28|Col29|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|
|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|||||||||||||||||||||||||||||
|||||**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|
|||||**42.5**<br>**Proprietary**<br>**Open-weight**|||||||||||||||||||||||||
|||||**42.5**<br>**Proprietary**<br>**Open-weight**|||||||||||||||||||||||||
|||||||||||**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|
|||||||||||**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|
|||||||||||**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|||||||||||||||||||
|||||||||||||||||||||||~~**13.1**~~|~~**13.1**~~|~~**13.1**~~|~~**13.1**~~|~~**13.1**~~|~~**13.1**~~|~~**13.1**~~|
|||||||||||||||||||||||~~**13.1**~~|||||||
|||||||||||||||||||||||~~**13.1**~~|||||||
||||||||||||||||||||||||||||||



**Claude**
**Fable 5.2**









**Claude**
**Opus 5.5**



**GPT-6.1**

**Sol**



**GPT-6**

**Astra**



**GPT-6.1**

**Terra**



**DeepSeek**
**V4.1 Flash**



**Kimi**
**K3.1 Pro**



**Kimi**

**K3**



**Step 5**
**Preview**



**MiMo-**
**V2.6-Pro**



**GLM**



**GLM** **GLM 5.3**

**5.3** **Flash**



**Flash**



**MiMo-**
**V2.6-Flash**



**GPT-6**

**Luna**



**Figure** **1** Overall Score@1 (%) across all 47 Search-Engine Bench tasks for the 14 evaluated agent configurations,
covering six proprietary models in solid bars and eight open-weight models in hatched bars. Each model runs at its
highest available reasoning effort. Search-Engine Bench remains challenging: Claude Fable 5.2 with Claude Code leads
at 52.7%, all other configurations stay below 50%, and all open-weight models score below 30%.


1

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

### **2 Search-Engine Bench**


Search-Engine Bench evaluates autonomous search-system engineering through 47 containerized tasks that
leave system design open while holding corpora, resource limits, and held-out evaluation fixed. These tasks
span core search pipelines, backbone model training, and retrieval-augmented generation across heterogeneous
data types and compute environments. Figure 2 provides an overview of Search-Engine Bench across its task
construction pipeline (Section 2.1), benchmark composition (Section 2.2), and evaluation protocol (Section 2.3).


**2.1** **Task Construction**


Each Search-Engine Bench task is built on the Harbor framework (Merrill et al., 2026) as a containerized,
outcome-driven engineering problem that specifies target objectives and constraints while leaving implementation choices open. Specifically, a task package exposes four agent-facing components: 1) a _requirement_
specifying the search need and target interface, 2) an _initial_ _workspace_ containing the corpus, public validation
split, and optional working baseline, 3) a _pinned_ _stack_ of libraries, local model weights, and optional gateway


3

APIs, and 4) _budgets_ _and_ _integrity_ _rules_ covering development budgets, runtime limits, and prohibited
shortcuts. Alongside these public inputs, each task pairs a private held-out evaluation objective with an
expected executable deliverable, such as a standalone search program, an optimized pipeline component, or a
trained model. To ensure task realism, diversity, and reliability, we construct and audit Search-Engine Bench
through a three-stage pipeline (Figure 2a; Appendix B).


**Candidate Sourcing and Expert Curation.** We first draft candidate problems from two complementary sources:
1) production search workflows and 2) recent top-tier research papers. Task authors design experience-driven
problems around recurring bottlenecks in practical search systems. For research-inspired problems, we use
frontier AI agents to extract core search requirements from published papers and frame them as open-ended
engineering tasks without prescribing each paper’s method. Each problem draft specifies the task requirements,
data sources, resource constraints, and scoring criteria. After drafting, three domain reviewers among the
authors independently evaluate every candidate and retain a problem only if it reflects a realistic search-system
need, admits objective and isolated held-out scoring, and offers clear optimization headroom. Finally, we
deduplicate candidates that target the same underlying technical bottleneck.


**Task** **Implementation** **and** **Packaging.** For each accepted candidate, task authors expand the draft into a
structured specification defining its input–output interfaces, resource limits, scoring logic, and integrity
rules. To mirror realistic developer workflows, this specification is rewritten into a natural-language user
request, while the Harbor container and private verifier are built to enforce the same constraints. All corpora,
dependencies, and model weights are pinned to fixed versions for reproducibility, and held-out queries and
labels remain isolated inside the verifier to prevent leakage. Once packaged, task authors validate each verifier
against reference, defective, and rule-violating submissions to confirm that the container environment, scoring
logic, and compliance checks operate as intended.


**Pilot Trials and Iterative Refinement.** Finally, each validated package undergoes two rounds of agent-in-the-loop
auditing before release. First, a coding agent inspects the prompt, workspace, and verifier for inconsistencies,
such as undocumented output formats. Next, we run end-to-end pilot trials with coding agents, and domain
experts review the resulting scores and full trajectories to confirm task soundness, solvability, appropriate
difficulty, and shortcut resistance. This review distinguishes genuine agent limitations from task defects, such
as ambiguous wording or scoring errors. Identified defects are repaired without lowering the intended difficulty,
and any substantive revision triggers a full re-execution of verifier validation and pilot trials so that all audit
evidence reflects the final released task.


**2.2** **Benchmark Composition**


The initial release of Search-Engine Bench contains 47 verified tasks that are diverse across three dimensions
(Figure 2b): 1) search-stack stages, 2) data types, domains, and languages, and 3) task settings and execution

environments. The full task list and provenance are provided in Appendix A.


**Search-Stack Stages.** These tasks cover three stages of a modern search stack. 1) _Core_ _Search_ _Pipeline_ (31
tasks): Tasks examine how agents design and optimize core indexing, retrieval, and ranking pipelines, such
as rust-bm25-search, filtered-ann-retrieval, and long-document-reranking, while balancing retrieval quality
against strict latency, memory, and storage limits. 2) _Model_ _Training_ (8 tasks): Tasks evaluate whether
agents can train, adapt, and generalize key search models, such as instruction-following-embedding and
code-reranker-finetuning, covering data construction, training objectives, and checkpoint selection under
limited supervision or tight deployment constraints. 3) _Retrieval-Augmented_ _Generation_ (8 tasks): Tasks
assess how agents build and coordinate search pipelines for multi-step evidence retrieval and grounded question
answering, such as agentic-search and evolving-personal-memory, under strict action or memory budgets.


**Data Types, Domains, and Languages.** The benchmark spans six data types: unstructured text, long documents,
multimodal data, structured data, source code, and raw embedding vectors. Multimodal tasks involve images,
video, speech, and proteins, while structured tasks operate over tables, knowledge graphs, and molecular
libraries. Across these collections, corpora cover diverse domains such as biomedicine, law, and finance,
with the full domain breakdown provided in Appendix A. The benchmark also includes multilingual and
cross-lingual retrieval, such as Khmer and Classical Chinese.


**Task Settings and Execution Environments.** Across the 47 tasks, 37 require building a system from scratch


4

and 10 start from a working baseline. Independently, 42 optimize search quality under fixed resource limits,
while 5 adopt quality-gated efficiency objectives (Section 2.3). Compute and network settings are similarly
balanced (Appendix C), with 24 CPU and 23 single-GPU tasks, 21 offline and 26 gateway-restricted API
tasks, 1–6 hour development budgets, and 512 MiB–32 GiB runtime memory limits. Restricting GPU tasks
to a single device without mandating a fixed GPU model keeps Search-Engine Bench focused on end-to-end
search-system design rather than distributed scaling.


**2.3** **Evaluation Protocol**


To measure trade-offs between search quality and deployment constraints fairly while preventing shortcuts,
Search-Engine Bench standardizes evaluation across three components (Figure 2c): 1) two-stage isolated
execution, 2) task metrics and variance control, and 3) gated scoring and aggregation.


**Two-Stage Execution.** Each coding agent attempts every task once across two isolated stages (Section 3.1). In
Stage 1 (Development), the agent operates inside a network-restricted container within its development time
budget to explore the workspace, build or train candidate solutions, and iterate on local validation. When
Stage 1 ends, only the declared deliverable is exported for execution, so submissions must be self-contained or
reproducibly built from the supplied inputs. The full agent trajectory is archived separately for auditing. In
Stage 2 (Verification), a fresh verifier container rebuilds or loads the deliverable, evaluates it on private held-out
queries under strict runtime limits, and audits both the submitted artifacts and the recorded trajectory for
rule compliance.


**Task Metrics and Variance Control.** Each task _i_ defines a held-out metric _gi_ _∈_ [0 _,_ 1] under one of three scoring
regimes (Appendix C). _Standalone_ _quality_ tasks score retrieval or answer quality using metrics such as
nDCG@10, Accuracy@ _k_, or evidence-set F1. _Quality-improvement_ tasks rescale performance relative to a
provided baseline, frozen backbone, or reference engine into [0 _,_ 1], either assigning 0 at or below that reference
(normalized gain) or awarding partial milestone credit at the reference via a piecewise linear mapping ( _ϕa,b_ ).
_Quality-gated_ _efficiency_ tasks enforce a minimum quality threshold before rewarding reductions in latency,

memory, or index size against fixed targets or a paired reference baseline in the same container. Deterministic
scripts score ranked lists and structured outputs, while open-ended QA and evidence tasks use an LLM judge
with task-specific rubrics. To control verification variance in Stage 2, the verifier averages three independent
judgments per item on LLM-judged tasks and takes the median of five timing runs on latency-sensitive tasks.


**Gated Scoring and Aggregation.** Given the held-out metric _gi_, Search-Engine Bench assigns a continuous score
in [0 _,_ 1] on task _i_ only when the submission passes both validity and compliance gates:


Score@1 _i_ = I[valid _i_ ] _·_ I[compliant _i_ ] _· gi,_ (1)


where I[ _·_ ] _∈{_ 0 _,_ 1 _}_ is the indicator function. A submission achieves I[valid _i_ ] = 1 when it builds or loads
without error, exposes the required interface, produces well-formed outputs, and satisfies all task runtime
limits (Section 3.1). Achieving I[compliant _i_ ] = 1 requires passing deterministic checks and LLM-assisted
audits of submitted files and trajectories for shortcuts such as hard-coded labels, unauthorized API calls,
altered frozen weights, or verifier tampering. Separating the Stage 1 _development_ _budget_ from Stage 2 _runtime_
_limits_ decouples iterative exploration from deployment cost.


Overall performance is reported as the unweighted mean across all _N_ = 47 tasks on a 0–100 scale:



Overall Score@1 = [100]

_N_



_N_
∑︂


_i_ =1



Score@1 _i._ (2)



Invalid or non-compliant submissions (I[valid _i_ ] = 0 or I[compliant _i_ ] = 0) receive 0 and remain in the average,
whereas verifier infrastructure or judge failures invalidate the run and trigger a fresh re-execution. Because
open-ended search optimization admits no fixed algorithmic ceiling, the 0–100 scale measures normalized task
utility rather than a completion rate, with reference-anchor comparisons detailed in Appendix C.4.


5

### **3 Experimental Setup**

We evaluate frontier coding agents across all 47 Search-Engine Bench tasks in a standardized containerized

environment. We describe the evaluation environment in Section 3.1 and the agent configurations in Section 3.2.


**3.1** **Evaluation Environment**


**Container Runtime.** Tasks run in isolated Docker containers orchestrated by Harbor (Merrill et al., 2026),
extending shared CPU and GPU base images (Python, PyTorch, FAISS, and standard retrieval, reranking,
and document libraries) with task-specific dependencies, corpora, and checkpoints (Appendix C.1), under
isolated compute, memory, and storage quotas (Appendix C). While Search-Engine Bench accepts any single
GPU with leaderboard disclosure, the 14 configurations evaluated here ran all 23 GPU tasks on a single
NVIDIA A100-SXM4 40GB GPU across Stages 1 and 2 (Appendix D).


**Network Isolation.** A per-container egress gateway enforces hostname rules separately for Stage 1 and Stage 2
and blocks general internet access during both development and verification (Appendix C.1). Submissions
on offline tasks have no outbound network access, whereas API-enabled tasks permit only openrouter.ai,
api.jina.ai, or a task-defined subset, and several require offline final execution during verification (Appendix C).


**Submission APIs.** On API-enabled tasks, submissions access designated OpenRouter and Jina endpoints
via isolated keys separate from agent and verifier credentials. OpenRouter serves fixed pools of lightweight
generation, embedding, and reranking models, and Jina serves retrieval-only embedding and reranking
endpoints (Appendix C.2). To avoid constraining system design, we impose no call, token, or spend quotas
on permitted APIs and bound usage only by each task’s development budget, runtime limits, and per-query
constraints.


**Verifier Judges.** Where required in Stage 2, fixed verifier LLM judges audit files and trajectories for compliance
and grade open-ended answers or evidence against task rubrics under isolated credentials inaccessible to
submitted programs (Appendix C.3).


**3.2** **Evaluated Coding Agents**


**Models.** We evaluate 14 models at maximum supported reasoning effort. Six are proprietary: GPT-6
Astra, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6 Luna (OpenAI, 2026b), Claude Fable 5.2, and Claude Opus
5.5 (Anthropic, 2026b). Eight are open-weight: DeepSeek V4.1 Flash 1017 (DeepSeek-AI, 2026), Kimi K3.1
Pro, Kimi K3 (Moonshot AI, 2026), GLM 5.3, GLM 5.3 Flash (Z.ai, 2026), MiMo-V2.6-Pro, MiMo-V2.6Flash (Xiaomi, 2026), and Step 5 Preview (StepFun, 2026).


**Agent Harnesses.** We use Codex CLI (OpenAI, 2026a) for the four GPT models and Claude Code (Anthropic,
2026a) for both Claude models and all eight open-weight models across 14 configurations and 658 runs.
Table 14 (Appendix D) lists harness versions, provider routes, reasoning settings, and release dates.


**Single-Run Protocol.** Each configuration runs once per task under Score@1 to measure single-attempt delivery
within a 1–6 hour budget. Multi-run replication across all 14 configurations is prohibitively costly, as one pass
totals 658 runs and up to $1,339 in API spend for a single leading model. This follows prior long-horizon
benchmarks (Miserendino et al., 2025; Deng et al., 2025; Mang et al., 2026; Liu et al., 2026). We report
10,000-resample bootstrap 95% CIs (Table 1) and paired bootstrap and permutation tests (Miller, 2024) in
Appendix C.5.

### **4 Results**


We present results for all 14 configurations across the 47 Search-Engine Bench tasks. Section 4.1 reports

overall performance and cost–score trade-offs, and Section 4.2 breaks down results across search-stack stages,
data types, and task settings. Section 4.3 analyzes trajectories to identify four recurring bottlenecks, and
Section 4.4 compares agent-built systems against human baselines in two case studies.


6

**Table 1** Results for all 14 configurations across the 47 Search-Engine Bench tasks, ranked by Score@1 per group, with
all 23 GPU tasks run on a single NVIDIA A100-SXM4 40GB GPU. 95% CI reports task-level bootstrap confidence
intervals over 10,000 resamples across the 47 tasks. Steps and time are per-task means, tokens and cost are totals, and
bold/underlined mark best/second per column. _[†]_ On constrained-molecular-search, runs fell back to Claude Opus 5
after safety refusals for Fable 5.2 (1 refusal, 17.7) and Opus 5.5 (5 refusals, 19.6). _[‡]_ GLM 5.3’s text-only Z.ai endpoint
returned HTTP 400 on five image tasks, counted as zeros.


**Evaluated Configuration** **Performance** **Development Effort & API Cost**


**Model (Reasoning Effort)** **Agent Harness** **Score@1** _↑_ **95% CI** **Steps** **Time, min** **Tokens, M** **Cost, USD**


_Proprietary_ _Models_

Claude Fable 5.2 (max) _[†]_ Claude Code **52.7** [46.0, 59.4] 143.8 152.8 754.1 $1,154.29
Claude Opus 5.5 (max) _[†]_ Claude Code 48.4 [40.3, 56.5] **110.0** 109.8 912.8 $498.74

GPT-6.1 Sol (max) Codex 46.4 [39.6, 53.2] 168.0 103.4 939.0 $250.79

GPT-6 Astra (max) Codex 45.9 [39.3, 52.4] 128.9 103.4 700.9 $1,339.08

GPT-6.1 Terra (max) Codex 42.5 [36.6, 48.4] 262.9 92.9 2,248.8 $232.30
GPT-6 Luna (max) Codex 13.1 [8.6, 18.6] 143.0 **86.9** 817.2 $13.78


_Open-Weight_ _Models_


DeepSeek V4.1 Flash 1017 (max) Claude Code 27.6 [20.8, 34.6] 203.6 110.2 874.7 $16.61

Kimi K3.1 Pro (max) Claude Code 26.6 [20.5, 33.2] 183.5 98.5 786.9 $240.61
Kimi K3 (max) Claude Code 25.4 [19.3, 32.0] 116.4 133.0 **435.2** $290.18

Step 5 Preview (max) Claude Code 19.5 [14.0, 25.7] 192.4 132.8 800.6 $119.11

MiMo-V2.6-Pro (max) Claude Code 18.6 [13.3, 24.6] 132.4 135.4 565.3 $17.12
GLM 5.3 (max) _[‡]_ Claude Code 18.4 [12.5, 24.8] 140.1 127.0 580.3 $191.41

GLM 5.3 Flash (max) Claude Code 16.4 [11.3, 22.2] 160.3 139.4 663.2 $24.80
MiMo-V2.6-Flash (max) Claude Code 15.3 [10.2, 20.9] 116.5 152.8 474.1 **$6.00**


**4.1** **Overall Performance**


**Benchmark Scores.** As shown in Table 1, Search-Engine Bench remains challenging, with a wide gap between
proprietary and open-weight models. Claude Fable 5.2 with Claude Code leads at 52.7 Score@1, the only
configuration above 50, followed by Claude Opus 5.5 (48.4), GPT-6.1 Sol (46.4), and GPT-6 Astra (45.9). All
eight open-weight models stay below 30, led by DeepSeek V4.1 Flash 1017 (27.6, sixth overall), Kimi K3.1 Pro
(26.6), and Kimi K3 (25.4). Per-task averages (Figure 7) range from 85.0 on negative-constraint-retrieval

down to 5.1 on budgeted-bimetric-retrieval, which awards credit only above the reference policy under a
budget of 20 exact distance calls. On the 26 tasks with built-in reference anchors (anchor mean 11.7), the top
five proprietary models exceed the anchor on 88.5%–100.0% of tasks (26/26 for Fable 5.2, mean score 50.8),
versus 42.3%–69.2% for open-weight models (mean 50.5% of tasks, mean score 18.5). On the 18 tasks scored
directly by raw metrics, Claude Fable 5.2 averages 53.8 and open-weight models span 18.7–35.4 (mean 24.0),
which rules out harsh score scaling as the cause of modest scores (Appendix C.4).


**Robustness and Significance.** Macro-averaged Score@1 agrees closely with five scale-invariant and per-task
normalized aggregations (Spearman _ρ ∈_ [0 _._ 9604 _,_ 0 _._ 9912], _p <_ 10 _[−]_ [7], Appendix C.4). To quantify single-run
uncertainty, Table 1 reports task-level bootstrap 95% CIs and Appendix C.5 reports paired bootstrap intervals
and two-sided paired permutation tests (Miller, 2024). Three performance tiers separate cleanly: the top five
proprietary configurations (42.5–52.7) beat all lower models at _p_ _<_ 0 _._ 001 (all 45 pairs), and the top three
open-weight models (25.4–27.6) beat the bottom six at _p <_ 0 _._ 05 (all 18 pairs). Within-tier margins of 1–4
points, such as GPT-6.1 Sol versus GPT-6 Astra (46.4 versus 45.9, _p_ = 0 _._ 855) and the top three open-weight
models ( _p ≥_ 0 _._ 602), are not statistically distinguishable.


**Cost–Score Trade-offs.** Figure 3 compares overall Score@1 against total coding-agent API cost. [1] Models with
similar scores can differ sharply in spend: GPT-6.1 Sol matches GPT-6 Astra (46.4 versus 45.9, _p_ = 0 _._ 855) at


1Reported costs cover coding-agent calls at official API rates (off-peak rates for DeepSeek V4.1 Flash 1017) and exclude
gateway APIs and verifier judges.


7

Overall Score@1 (%)



Pareto frontier



60


40


20


0



|Col1|Col2|Col3|Col4|GPT-6.1|Sol<br>GPT-6.1 Terra|Claude Fable 5<br>Claude Opus 5<br>GPT-6|.2<br>.5<br>Astra|
|---|---|---|---|---|---|---|---|
||De|epSeek V4.1 Flash 10|17<br>|Kimi K3.1 P<br>|ro<br>Kimi K3|||
|MiM<br>MiMo-V2.6|o-V2.6-Pro<br>-Flash<br>GPT-6|GLM 5.3 Flash<br> Luna|Step 5 Previ|ew|GLM 5.3|||


$5 $10 $20 $50 $100 $200 $500 $1,000 $2,000


Cost (USD, log scale)



**Figure 3** Overall Score@1 versus total API cost across all 47 tasks for the 14 evaluated configurations. The solid line
traces the cost–score Pareto frontier.


under one-fifth the cost ($250.79 versus $1,339.08). Six configurations form the cost–score Pareto frontier:
MiMo-V2.6-Flash, DeepSeek V4.1 Flash 1017, GPT-6.1 Terra, GPT-6.1 Sol, Claude Opus 5.5, and Claude
Fable 5.2.


**4.2** **Performance Breakdown**


Figure 4 profiles the top three proprietary and top three open-weight configurations across search-stack stages,
optimization objectives, and data types, with full 14-model breakdowns in Appendix C.6.


**Search-Stack Stages.** Performance across the search stack reverses between custom pipeline design and model
adaptation (Figure 4a). Leading proprietary agents score highest on Core Search Pipeline and RetrievalAugmented Generation, where custom indexing, pruning, and multi-step orchestration yield roughly a 20-point
group margin over open-weight models. On Model Training, proprietary scores fall while open-weight models
reach their peak: Kimi K3 achieves 41.9, ahead of Claude Fable 5.2 (39.0) and GPT-6.1 Sol (33.2) and close
to stage leader Claude Opus 5.5 (43.0). Standard fine-tuning and contrastive recipes narrow the gap when
adapting a fixed backbone, so multi-stage systems design remains the main differentiator.


**Efficiency Objectives and Task Settings.** Optimization objectives expose a sharp split within the frontier tier
(Figure 4b). The top five proprietary models cluster in the 40.2–48.2 range on standard quality tasks, but

diverge widely on the five quality-gated efficiency tasks: Claude Opus 5.5 (91.9) and Claude Fable 5.2 (90.5)
reliably clear both quality floors and runtime targets, whereas GPT-6.1 Sol drops to 52.7 and open-weight
models peak at 31.2. Because gated rubrics award zero credit whenever speedups hurt quality or accurate
systems exceed runtime budgets, joint quality–efficiency optimization separates agents far more sharply than
quality alone. Across other task axes, every model scores lower on baseline-improvement tasks than on
from-scratch tasks, yet relative rankings and cross-tier margins stay consistent across starting point, compute,
network policy, and provenance (Appendix C.6).


**Data Types.** Profiles across the six data types show both specialization and shared weaknesses (Figure 4c).
Claude Fable 5.2 leads on Text, Multimodal, and Code, Claude Opus 5.5 leads on Long Documents, and
GPT-6.1 Sol leads on Embedding Vectors and Structured Data. Embedding Vectors produce the widest


8

**Top-3 Proprietary (solid · left bars)**



**Top-3 Open-Weight (dashed · right bars)**



**(a) Search-Stack Stage** **(b) Optimization Objective** **(c) Data Type**



![](../images/source-p9-1.png)

(n = 42)



Text (19)



60


40


20


0



![](../images/source-p9-2.png)

Pipeline (n = 31)



(n = 8)



100


80


60


40


20


0





Long Doc
(8)


Vectors
(6)



Generation (n = 8)



Code

(3)



![](../images/source-p9-3.png)







(n = 5)



Structured

(5)



Multimodal (6)



**Figure 4** Category-level Score@1 (%) for the top three proprietary and top three open-weight configurations. (a) Mean
Score@1 across the three search-stack stages. (b) Mean Score@1 across quality and quality-gated efficiency objectives.
(c) Capability profiles across the six primary data types. Value labels in (a) and (b) mark the highest-scoring proprietary
(bold) and open-weight configurations in each group, and full 14-model breakdowns appear in Appendix C.6.


tier gap (+29.0 points), as filtered and memory-bounded vector search requires low-level quantization and
cache-aware layouts rather than library wrappers. By contrast, top open-weight models reach 30.2 against
31.2–37.9 for the top three proprietary models on Code, whereas Structured Data yields the lowest scores
overall (14-model mean 22.3, Claude Opus 5.5 at 21.9) due to exact schema and constraint demands.


**4.3** **Trajectory Analysis**


Table 2 categorizes held-out outcomes across all 658 trials. Although 541 runs (82.2%) produced valid solutions
with positive scores, only 141 (21.4%) reached 50 points and 15 (2.3%) earned full credit. Open-weight models
received zero credit more than three times as often as proprietary models (25.8% versus 7.1%) and reached 50
points on 10.6% of trials versus 35.8%. Among the 117 zero-score runs, over half missed a quality threshold
or baseline (38) or exceeded a time or memory limit (27), while 30 failed due to an interface, execution, or
input-modality error. Most lost credit therefore stems from system design, tuning, and validation choices.


To uncover failure mechanisms, we sampled the three lowest-scoring runs from each of the 14 configurations
(42 runs across 29 tasks) for structured diagnosis and manual consolidation (Appendix G). This analysis

yielded four recurring bottlenecks: aligning system designs with task requirements ( **B1** ), balancing retrieval
quality against strict latency and memory limits ( **B2** ), using validation feedback reliably ( **B3** ), and generalizing
beyond small public validation sets ( **B4** ). Appendix E links 36 run examples to specific trajectory steps.


Figure 5 measures bottleneck frequencies across all 47 tasks via three-judge majority voting (GPT-6 Luna,
Claude Haiku 5.5, and Kimi K3, Appendix G) on four representative configurations: Kimi K3.1 Pro, DeepSeek
V4.1 Flash 1017, and Claude Opus 5.5 with Claude Code, and GPT-6 Astra with Codex. Across configurations,
**B4** appeared most broadly (19–31 of 47 runs, from 40.4% for Claude Opus 5.5 to 66.0% for Kimi K3.1 Pro).
Proprietary models roughly halved **B1** (5–6 versus 8–10 runs) and **B2** (3–5 versus 11–12), yet unresolved
validation errors ( **B3** ) remained common: 25 runs (53.2%) for Claude Opus 5.5, 12 (25.5%) for GPT-6 Astra,
and 30 (63.8%) for DeepSeek V4.1 Flash 1017.


**4.3.1** **B1:** **Aligning System Designs with Specific Task Requirements**


Agents often defaulted to fixed top- _k_ outputs without matching the task’s evaluation metric. In layout-pagesearch, the prompt asks for a compact set of supporting pages (at most ten) scored by evidence-set F1, and
a single page suffices for 299 of the 515 held-out questions. DeepSeek V4.1 Flash 1017 with Claude Code
validated locally with nDCG@10 and Recall@10 and returned ten pages on all but four queries, which cut


9

80


60


40


20


0



![](../images/source-p10-1.png)



![](../images/source-p10-2.png)

Kimi K3.1 Pro

Claude Code



DeepSeek V4.1 Flash 1017

Claude Code



GPT-6 Astra

Codex



Claude Opus 5.5

Claude Code



**Model and harness**


**Figure 5** Share of trajectories flagged for each recurring bottleneck across 47 tasks under three-judge majority voting,
by model and harness. **B1**, **B2**, and **B4** count occurrences during a run, whereas **B3** counts unresolved issues remaining
at submission (Appendix G).


**Table 2** Held-out results for 282 proprietary-model trials and 376 open-weight-model trials. Percentages in each group
use that group’s trial count, and the last column gives each cause as a share of all zero scores. Because task scores
are continuous normalized metrics rather than binary pass rates, the 50- and 100-point rows mark high-scoring and
full-credit runs under each task’s rubric.


**All trials** **Proprietary** **Open-weight** **Zero scores**


**Outcome** Runs % Runs % Runs % %


**Positive score** **541** **82.2** **262** **92.9** **279** **74.2** 
Scored at least 50 141 21.4 101 35.8 40 10.6  
Scored 100 15 2.3 10 3.5 5 1.3  

**Zero score** **117** **17.8** **20** **7.1** **97** **25.8** **100.0**

Below quality threshold or baseline 38 5.8 9 3.2 29 7.7 32.5

Interface, execution, or input-modality error 30 4.6 4 1.4 26 6.9 25.6

Exceeded time or memory limit 27 4.1 2 0.7 25 6.6 23.1

Valid output, zero held-out quality 17 2.6 3 1.1 14 3.7 14.5

Failed compliance audit 5 0.8 2 0.7 3 0.8 4.3


precision to 10% on single-page questions. Rescoring its exact rankings with only the top page raises mean
evidence-set F1 from 0.243 to 0.578.


**4.3.2** **B2:** **Balancing Retrieval Quality against Strict Latency and Memory Limits**


Many tasks combine a strict latency or memory limit with a minimum quality floor and award zero credit
when either fails. In filtered-ann-retrieval, queries earn credit only when returning all ten ground-truth
neighbors within a 15 ms median limit. Kimi K3 with Claude Code retrieved all ten neighbors on every
held-out query, yet all 30 exceeded the latency limit and scored zero. Conversely, on sparse-retrieval-pruning,
GPT-6.1 Sol with Codex achieved an 18.7 _×_ speedup and 0.9935 Recall@100, enough for full speed credit, but
its nDCG@10 of 0.8876 missed the 0.89 floor and earned zero.


**4.3.3** **B3:** **Using Validation Feedback Reliably during Iteration**


Agents frequently misused local validation (for example, evaluating on training splits or mismatched metrics)
or left known defects unfixed at submission (Figure 5). On filtered-ann-retrieval, Kimi K3 with Claude Code
measured 26 ms for the scan alone on an unfiltered query after warm-up, well above the 15 ms end-to-end
limit, yet shifted to optimizing fractional-coordinate queries instead. All ten unfiltered queries later exceeded
the 15 ms latency limit on held-out evaluation.


10

![](../images/source-p11-1.png)

**GPT-6.1 Sol**


**GPT-6.1 Terra**


**GLM 5.3**


**Kimi K3.1 Pro**


**Claude Opus 5.5**


**Step 5 Preview**


**0** **25** **50** **75** **100**

**Exact-set accuracy, %**


**Figure 6** Public and held-out accuracy on biomedical-graph-retrieval. All six submissions reported exact matches on
eight public questions, shown by the open circles. Filled points show verifier scores on 20 held-out questions.


**Table** **3** Held-out retrieval quality against each task’s published reference method: the zero-shot FollowIR-7B
reranker (Weller et al., 2025) (full-credit anchor) for instruction-following-embedding (where submissions adapt
a frozen encoder on supplied training data) and the authors’ two-round policy (baseline anchor) for budgeted-bimetricretrieval. Bold marks the higher score in each row.


**Task ID** **Model and harness** **Metric** **Reference** **Agent**


instruction-following-embedding Claude Opus 5.5 / Claude Code Harmonic p-MRR 0.1065 **0.1202**
budgeted-bimetric-retrieval GLM 5.3 / Claude Code nDCG@10 **0.8863** 0.8674


Conversely, disciplined validation prevented regressions. On code-embedding-finetuning, Kimi K3.1 Pro with
Claude Code noticed that extra training improved median rank while losing the sole top-1 hit on the ten
public queries. Comparing checkpoints on a separate development split, it reverted to the earlier checkpoint,
recovered the public hit, and earned 16 points on held-out evaluation.


**4.3.4** **B4:** **Generalizing beyond Small Public Validation Sets**


Several tasks supply small public validation splits (three to eight queries) meant as format checks rather than
full coverage of held-out query patterns, so **B4** captures whether agents construct broader stress tests. On
biomedical-graph-retrieval, six submissions matched all eight public questions exactly, yet held-out accuracy
across 20 queries with novel relation combinations dropped sharply from 13 matches for GPT-6.1 Sol to zero
for Step 5 Preview (Figure 6).


This gap mirrors how each agent tested beyond public examples. Step 5 Preview built a parser around six
fixed query templates and tested only within those templates. It finished all 20 held-out queries within the
time limit, yet returned empty sets on 17 and matched none. By contrast, GPT-6.1 Sol wrote tests combining
novel conditions, repaired its query planner when one failed despite perfect public accuracy, and achieved 13
held-out matches.


**4.4** **Case Studies**


Table 3 compares two agent-built retrievers against human-designed reference systems: the first illustrates
strong autonomous modeling, and the second exposes validation leakage.


**Instruction-Following Embedding.** Submissions adapt a frozen E5-large-v2 query encoder via a LoRA adapter
(at most 512 KiB) against a fixed document index, using the zero-shot FollowIR-7B reranker’s harmonic p-MRR
(0.1065) (Weller et al., 2025) as the full-credit reference. Three of the 14 configurations earned full credit

while passing all six nDCG@10 relevance thresholds, whereas four missed a threshold and scored zero. Rather
than generating synthetic passages like FollowIR-7B, Claude Opus 5.5 with Claude Code built contrastive
pairs directly from instruction edits: it selected a phrase from a corpus passage, edited the instruction with
query and passage fixed, trained the adapter to shift that passage’s rank accordingly, and penalized score
changes on other passages. This retriever reached 0.1202 harmonic p-MRR across 84 held-out query groups
while passing all relevance thresholds.


11

**Budgeted Bimetric Retrieval.** On this lowest-scoring task (at most 20 exact distance calls per query), GLM
5.3 with Claude Code trained three gradient-boosted models on the 500 public development queries for a
three-round selection policy. On an out-of-sample 100-query split, the policy scored 0.8615 against 0.8933
for the authors’ feedback baseline, with cross-validation near 0.878. After retraining on all 500 queries,
however, the agent evaluated in-sample and logged 0.9283 nDCG@10. Across 3,452 held-out queries (17,260
measurements within budget), nDCG@10 fell to 0.8674 against 0.8863 for the reference policy, with 244
queries scoring zero.

### **5 Related Work**


In this section, we review related work from three aspects: software and terminal agent benchmarks,
autonomous research and specialized engineering benchmarks, and retrieval benchmarks.


**Software and Terminal Agent Benchmarks.** Coding benchmarks have progressed from function generation (Chen
et al., 2021; Jain et al., 2025) to repository issues, freelance tasks, and library construction (Jimenez et al., 2024;
Miserendino et al., 2025; Zhao et al., 2025), while shell and computer-use suites test multi-step containerized
workflows (Yang et al., 2023; Liu et al., 2024a; Xie et al., 2024; Merrill et al., 2026). Both mainly check
functional correctness via binary tests. Search-Engine Bench uses Harbor’s container execution to evaluate
end-to-end search pipelines and models on continuous quality metrics under strict runtime limits.


**Autonomous Research and Specialized Engineering Benchmarks.** Recent agentic systems apply coding agents to
autonomous research, algorithm evolution, and model training (Lu et al., 2024; Novikov et al., 2025; Karpathy,
2026). Related benchmarks test experiment-driven iteration across ML competitions, scientific discovery, and
AI R&D (Huang et al., 2024; Chan et al., 2025; Chen et al., 2025; Wijk et al., 2025; Nathani et al., 2025),
GPU kernel optimization (Ouyang et al., 2025), and paper reproduction (Starace et al., 2025). Search-Engine
Bench shares this validation loop but moves beyond isolated tuning or single kernels to full search-system
co-design: submissions must rebuild or load without error, generalize to held-out queries under hard latency,
memory, and storage limits, and pass artifact and trajectory compliance audits.


**Retrieval Benchmarks.** Ad-hoc and zero-shot retrieval suites measure ranking quality across web passages and
diverse domains (Bajaj et al., 2016; Craswell et al., 2025; Thakur et al., 2021; Muennighoff et al., 2023), while
newer benchmarks target multilingual search (Zhang et al., 2023), multimodal and visual documents (Wei
et al., 2024; Faysse et al., 2025), reasoning-intensive retrieval (Su et al., 2025), and retrieval-augmented
QA (Yang et al., 2018, 2024b). Conventional IR benchmarks score static models or precomputed runs designed
offline by humans. Search-Engine Bench instead turns retrieval objectives and quality–efficiency trade-offs into
executable tasks that test whether agents can build and optimize search systems under fixed resource limits.

### **6 Conclusion**


We introduced Search-Engine Bench, a benchmark of 47 containerized tasks for evaluating whether coding

agents can autonomously build and optimize search engines across core search pipelines, backbone model
training, and retrieval-augmented generation over heterogeneous data types. Each task isolates interactive
development on public validation data from private held-out verification under functional, runtime, and
compliance gates. Across 14 configurations covering six proprietary and eight open-weight models, Claude
Fable 5.2 with Claude Code leads at 52.7% Score@1, the only configuration above 50%, while all eight openweight models remain below 30%. Leading proprietary agents already surpass formula-embedded reference
anchors on most anchored tasks yet retain substantial optimization headroom, especially on quality-gated
efficiency and low-level vector search, whereas open-weight models remain competitive mainly on standardized
model training. Trajectory analysis further identifies four recurring bottlenecks in adapting designs to task
requirements, balancing quality against runtime limits, using validation feedback reliably, and generalizing
beyond small public splits. We release all benchmark data and the containerized evaluation toolkit to support
community contributions and advance autonomous search engine development.


12

### **Acknowledgments**

We thank Moonshot AI, SiliconFlow, and StepFun for generously providing API credits to support our

evaluations.

### **References**


Prayas Agrawal, Nandeesh Kumar KM, Muthusamy Chelliah, Surender Kumar, and Soumen Chakrabarti. Dense

retrieval with quantity comparison intent. In _Findings_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics:_ _ACL_ _2025_,
pages 23825–23839, 2025.


Anthropic. Claude Code v2.1.309, 2026a. [https://github.com/anthropics/claude-code/releases/tag/v2.1.309.](https://github.com/anthropics/claude-code/releases/tag/v2.1.309)


Anthropic. Model system cards, 2026b. [https://www.anthropic.com/system-cards.](https://www.anthropic.com/system-cards) Accessed November 23, 2026.


Jaime Arguello, Samarth Bhargav, Fernando Diaz, Evangelos Kanoulas, and Bhaskar Mitra. Overview of the TREC

2023 tip-of-the-tongue track. In _Proceedings_ _of_ _the_ _Thirty-Second_ _Text_ _REtrieval_ _Conference_ _(TREC_ _2023)_, 2023.
[https://trec.nist.gov/pubs/trec32/papers/Overview_tot.pdf.](https://trec.nist.gov/pubs/trec32/papers/Overview_tot.pdf)


Akari Asai, Jacqueline He, Rulin Shao, Weijia Shi, Amanpreet Singh, Joseph Chee Chang, Kyle Lo, Luca Soldaini,

Sergey Feldman, Mike D’Arcy, David Wadden, Matt Latzke, Jenna Sparks, Jena D. Hwang, Varsha Kishore, Minyang
Tian, Pan Ji, Shengyan Liu, Hao Tong, Bohao Wu, Yanyu Xiong, Luke Zettlemoyer, Graham Neubig, Daniel S.
Weld, Doug Downey, Wen-tau Yih, Pang Wei Koh, and Hannaneh Hajishirzi. Synthesizing scientific literature with
retrieval-augmented language models. _Nature_, 650(8103):857–863, 2026.


Payal Bajaj, Daniel Campos, Nick Craswell, Li Deng, Jianfeng Gao, Xiaodong Liu, Rangan Majumder, Andrew

McNamara, Bhaskar Mitra, Tri Nguyen, Mir Rosenberg, Xia Song, Alina Stoica, Saurabh Tiwary, and Tong Wang.
MS MARCO: A human generated machine reading comprehension dataset. _arXiv_ _preprint_ _arXiv:1611.09268_, 2016.


Jun Shern Chan, Neil Chowdhury, Oliver Jaffe, James Aung, Dane Sherburn, Evan Mays, Giulio Starace, Kevin Liu,

Leon Maksin, Tejal Patwardhan, Lilian Weng, and Aleksander Mądry. MLE-bench: Evaluating machine learning
agents on machine learning engineering. In _International_ _Conference_ _on_ _Learning_ _Representations_, 2025.


Jianlyu Chen, Shitao Xiao, Peitian Zhang, Kun Luo, Defu Lian, and Zheng Liu. M3-Embedding: Multi-linguality, multi
functionality, multi-granularity text embeddings through self-knowledge distillation. In _Findings_ _of_ _the_ _Association_
_for_ _Computational_ _Linguistics:_ _ACL_ _2024_, pages 2318–2335, Bangkok, Thailand, August 2024a. Association for
Computational Linguistics. doi: 10.18653/v1/2024.findings-acl.137. [https://aclanthology.org/2024.findings-acl.](https://aclanthology.org/2024.findings-acl.137/)
[137/.](https://aclanthology.org/2024.findings-acl.137/)


Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan, Henrique Ponde de Oliveira Pinto, Jared Kaplan, Harri Edwards,

Yuri Burda, Nicholas Joseph, Greg Brockman, Alex Ray, Raul Puri, Gretchen Krueger, Michael Petrov, Heidy Khlaaf,
Girish Sastry, Pamela Mishkin, Brooke Chan, Scott Gray, Nick Ryder, Mikhail Pavlov, Alethea Power, Lukasz Kaiser,
Mohammad Bavarian, Clemens Winter, Philippe Tillet, Felipe Petroski Such, Dave Cummings, Matthias Plappert,
Fotios Chantzis, Elizabeth Barnes, Ariel Herbert-Voss, William Hebgen Guss, Alex Nichol, Alex Paino, Nikolas
Tezak, Jie Tang, Igor Babuschkin, Suchir Balaji, Shantanu Jain, William Saunders, Christopher Hesse, Andrew N.
Carr, Jan Leike, Josh Achiam, Vedant Misra, Evan Morikawa, Alec Radford, Matthew Knight, Miles Brundage,
Mira Murati, Katie Mayer, Peter Welinder, Bob McGrew, Dario Amodei, Sam McCandlish, Ilya Sutskever, and
Wojciech Zaremba. Evaluating large language models trained on code. _arXiv_ _preprint_ _arXiv:2107.03374_, 2021.


Peter Baile Chen, Yi Zhang, and Dan Roth. Is table retrieval a solved problem? Exploring join-aware multi-table

retrieval. In _Proceedings_ _of_ _the_ _62nd_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(Volume_ _1:_
_Long_ _Papers)_, pages 2687–2699, 2024b.


Ziru Chen, Shijie Chen, Yuting Ning, Qianheng Zhang, Boshi Wang, Botao Yu, Yifei Li, Zeyi Liao, Chen Wei, Zitong

Lu, Vishal Dey, Mingyi Xue, Frazier N. Baker, Benjamin Burns, Daniel Adu-Ampratwum, Xuhui Huang, Xia
Ning, Song Gao, Yu Su, and Huan Sun. ScienceAgentBench: Toward rigorous assessment of language agents for
data-driven scientific discovery. In _International_ _Conference_ _on_ _Learning_ _Representations_, 2025.


Nick Craswell, Bhaskar Mitra, Emine Yilmaz, Daniel Campos, Jimmy Lin, Ellen M Voorhees, and Ian Soboroff.

Overview of the TREC 2022 deep learning track. _arXiv_ _preprint_ _arXiv:2507.10865_, 2025.


Wanqing Cui, Wei Huang, Yazhi Guo, Yibo Hu, Meiguang Jin, Junfeng Ma, and Keping Bi. Attention grounded

enhancement for visual document retrieval. In _Proceedings_ _of_ _the_ _49th_ _International_ _ACM_ _SIGIR_ _Conference_ _on_
_Research_ _and_ _Development_ _in_ _Information_ _Retrieval_, pages 223–233, 2026.


13

DeepSeek-AI. DeepSeek-V4.1-Flash-1017 model card, 2026. [https://huggingface.co/deepseek-ai/DeepSeek-V4.](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
[1-Flash-1017.](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)


Xiang Deng, Jeff Da, Edwin Pan, Yannis Yiming He, Charles Ide, Kanak Garg, Niklas Lauffer, Andrew Park, Nitin

Pasari, Chetan Rane, Karmini Sampath, Maya Krishnan, Srivatsa Kundurthy, Sean Hendryx, Zifan Wang, Vijay
Bharadwaj, Jeff Holm, Raja Aluri, Chen Bo Calvin Zhang, Noah Jacobson, Bing Liu, and Brad Kenstler. SWE-Bench
Pro: Can AI agents solve long-horizon software engineering tasks? _arXiv_ _preprint_ _arXiv:2509.16941_, 2025.


Manuel Faysse, Hugues Sibille, Tony Wu, Bilel Omrani, Gautier Viaud, Céline Hudelot, and Pierre Colombo. ColPali:

Efficient document retrieval with vision language models. In _International_ _Conference_ _on_ _Learning_ _Representations_,
2025.


Aniketh Garikaparthi, Manasi Patwardhan, Aditya Sanjiv Kanade, Aman Hassan, Lovekesh Vig, and Arman Cohan.

MIR: Methodology inspiration retrieval for scientific research problems. In _Proceedings_ _of_ _the_ _63rd_ _Annual_ _Meeting_
_of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pages 28614–28659, 2025.


Qian Huang, Jian Vora, Percy Liang, and Jure Leskovec. MLAgentBench: Evaluating language agents on machine

learning experimentation. In _Proceedings_ _of_ _the_ _41st_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 235 of
_Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages 20271–20309. PMLR, 21–27 Jul 2024. [https://proceedings.mlr.](https://proceedings.mlr.press/v235/huang24y.html)

[press/v235/huang24y.html.](https://proceedings.mlr.press/v235/huang24y.html)


Naman Jain, Alex Gu, Wen-Ding Li, Fanjia Yan, Tianjun Zhang, Sida Wang, Armando Solar-Lezama, Koushik Sen,

and Ion Stoica. LiveCodeBench: Holistic and contamination free evaluation of large language models for code. In
_International_ _Conference_ _on_ _Learning_ _Representations_, 2025.


Carlos E Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and Karthik Narasimhan.

SWE-bench: Can language models resolve real-world GitHub issues? In _International_ _Conference_ _on_ _Learning_
_Representations_, 2024.


Andrej Karpathy. autoresearch: AI agents running research on single-GPU nanochat training automatically. [https:](https://github.com/karpathy/autoresearch)

[//github.com/karpathy/autoresearch,](https://github.com/karpathy/autoresearch) 2026.


Dongjun Kim, Jeongho Yoon, Chanjun Park, and Heui-Seok Lim. LangSAE editing: Improving multilingual information

retrieval via post-hoc language identity removal. In _Proceedings_ _of_ _the_ _64th_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_
_Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pages 36374–36389, 2026.


Tung-Duong Le-Duc, Hoang-Quoc Nguyen-Son, and Minh-Son Dao. GeoSearch: Augmenting worldwide geolocalization

with web-scale reverse image search and image matching. In _Proceedings_ _of_ _the_ _49th_ _International_ _ACM_ _SIGIR_
_Conference_ _on_ _Research_ _and_ _Development_ _in_ _Information_ _Retrieval_, SIGIR ’26, pages 3913–3918, New York,

NY, USA, 2026. Association for Computing Machinery. ISBN 9798400725999. doi: 10.1145/3805712.3809936.
[https://doi.org/10.1145/3805712.3809936.](https://doi.org/10.1145/3805712.3809936)


Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich Küttler,

Mike Lewis, Wen tau Yih, Tim Rocktäschel, Sebastian Riedel, and Douwe Kiela. Retrieval-augmented generation
for knowledge-intensive NLP tasks. _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, 33:9459–9474, 2020.


Yuejie Li, Ke Yang, Yueying Hua, Bolin Chen, Jianhao Nie, Yueping He, and Caixin Kang. SQuTR: A robustness

benchmark for spoken query to text retrieval under acoustic noise. In _Proceedings_ _of_ _the_ _49th_ _International_ _ACM_
_SIGIR_ _Conference_ _on_ _Research_ _and_ _Development_ _in_ _Information_ _Retrieval_, SIGIR ’26, pages 3276–3283, New York,
NY, USA, 2026. Association for Computing Machinery. ISBN 9798400725999. doi: 10.1145/3805712.3808600.
[https://doi.org/10.1145/3805712.3808600.](https://doi.org/10.1145/3805712.3808600)


Huawei Lin, Jikai Long, Zhaozhuo Xu, and Weijie Zhao. Token-wise influential training data retrieval for large language

models. In _Proceedings_ _of_ _the_ _62nd_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(Volume_ _1:_
_Long_ _Papers)_, pages 841–860, 2024.


Bowen Liu, Yuhan Li, Nuo Chen, Weile Luo, Miao Peng, Qintong Zhang, Qifan Zhang, Jia Li, Ziqi Gao, and

Lydell Huang. Accelerate Bench: Evaluating agents for application-level program optimization. _arXiv_ _preprint_
_arXiv:2611.20882_, 2026.


Xiao Liu, Hao Yu, Hanchen Zhang, Yifan Xu, Xuanyu Lei, Hanyu Lai, Yu Gu, Hangliang Ding, Kaiwen Men, Kejuan

Yang, Shudan Zhang, Xiang Deng, Aohan Zeng, Zhengxiao Du, Chenhui Zhang, Sheng Shen, Tianjun Zhang, Yu Su,
Huan Sun, Minlie Huang, Yuxiao Dong, and Jie Tang. AgentBench: Evaluating LLMs as agents. In _International_
_Conference_ _on_ _Learning_ _Representations_, 2024a.


14

Zhiyuan Liu, An Zhang, Hao Fei, Enzhi Zhang, Xiang Wang, Kenji Kawaguchi, and Tat-Seng Chua. ProtT3: Protein-to
text generation for text-based protein understanding. In _Proceedings_ _of_ _the_ _62nd_ _Annual_ _Meeting_ _of_ _the_ _Association_
_for_ _Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pages 5949–5966, 2024b.


António Loison, Quentin Macé, Antoine Edy, Victor Xing, Tom Balough, Gabriel de Souza P Moreira, Bo Liu, Manuel

Faysse, Céline Hudelot, and Gautier Viaud. ViDoRe V3: A comprehensive evaluation of retrieval augmented
generation in complex real-world scenarios. In _Proceedings_ _of_ _the_ _64th_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_
_Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pages 16570–16600, 2026.


Chris Lu, Cong Lu, Robert Tjarko Lange, Jakob Foerster, Jeff Clune, and David Ha. The AI Scientist: Towards fully

automated open-ended scientific discovery. _arXiv_ _preprint_ _arXiv:2408.06292_, 2024.


Kejing Lu, Zhenpeng Pan, Yoshiharu Ishikawa, Chuan Xiao, and Jianbin Qin. Approximate nearest neighbor search

for modern AI: A projection-augmented graph approach. In _Proceedings_ _of_ _the_ _43rd_ _International_ _Conference_ _on_
_Machine_ _Learning_, volume 306 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages 81405–81430. PMLR, 06–11 Jul
2026. [https://proceedings.mlr.press/v306/lu26y.html.](https://proceedings.mlr.press/v306/lu26y.html)


Jian Luo, Xuanang Chen, Ben He, and Le Sun. PRP-Graph: Pairwise ranking prompting to LLMs with graph

aggregation for effective text re-ranking. In _Proceedings_ _of_ _the_ _62nd_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_
_Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pages 5766–5776, 2024.


Guangyuan Ma, Yongliang Ma, Xuanrui Gou, Zhenpeng Su, Ming Zhou, and Songlin Hu. LightRetriever: A LLM
based text retrieval architecture with extremely faster query inference. In _International_ _Conference_ _on_ _Learning_
_Representations_, 2026.


Qiuyang Mang, Wenhao Chai, Runyuan He, Dongruixuan Li, Zihan Zheng, Yujun He, Xuanyi Zhou, Hao Wang,

Siddhant Ray, Bo Peng, Ruyi Ji, Shuo Yang, Haocheng Xi, Boru Chen, Xinyang David Han, Melissa Pan, Mayank
Mishra, Boxi Yu, Sijia Liu, Kerem Akillioglu, Yi Pan, Zirui Wang, Mert Cemri, Diogo Antunes, Yichuan Wang,
Aiwei Ivy Zhang, Zhenyang Chen, Qizheng Zhang, Kaiyuan Liu, Wenyuan Huang, Sherry Ruan, Shu Liu, Dacheng
Li, Zerui Cheng, Zeyu Shen, Shang Zhou, Hanfei Chen, Yuzhong Zhang, Bohan Lyu, Qu Ao, Han Zheng, Chonghe
Jiang, Jingzhuo Hu, Xiaokun Chen, Kunjun Li, Zhiqing Zhong, Haoye Tian, Tong Zhao, Yunzhong He, Hanchen Li,
Ofir Press, Jiantao Jiao, Kunle Olukotun, Karthik R. Narasimhan, Jingbo Shang, Koushik Sen, Matei Zaharia, Alex
Dimakis, Ion Stoica, Joseph E. Gonzalez, and Alvin Cheung. FrontierCS 2: A benchmark for computer science
R&D. _arXiv_ _preprint_ _arXiv:2610.29932_, 2026.


Mike A. Merrill, Alexander G. Shaw, Nicholas Carlini, Boxuan Li, Harsh Raj, Ivan Bercovich, Lin Shi, Jeong Yeon

Shin, Thomas Walshe, E. Kelly Buchanan, Junhong Shen, Guanghao Ye, Haowei Lin, Jason Poulos, Maoyu Wang,
Marianna Nezhurina, Jenia Jitsev, Di Lu, Orfeas Menis Mastromichalakis, Zhiwei Xu, Zizhao Chen, Yue Liu, Robert
Zhang, Leon Liangyu Chen, Anurag Kashyap, Jan-Lucas Uslu, Jeffrey Li, Jianbo Wu, Minghao Yan, Song Bian,
Vedang Sharma, Ke Sun, Steven Dillmann, Akshay Anand, Andrew Lanpouthakoun, Bardia Koopah, Changran Hu,
Etash Guha, Gabriel H. S. Dreiman, Jiacheng Zhu, Karl Krauth, Li Zhong, Niklas Muennighoff, Robert Amanfu,
Shangyin Tan, Shreyas Pimpalgaonkar, Tushar Aggarwal, Xiangning Lin, Xin Lan, Xuandong Zhao, Yiqing Liang,
Yuanli Wang, Zilong Wang, Changzhi Zhou, David Heineman, Hange Liu, Harsh Trivedi, John Yang, Junhong Lin,
Manish Shetty, Michael Yang, Nabil Omi, Negin Raoof, Shanda Li, Terry Yue Zhuo, Wuwei Lin, Yiwei Dai, Yuxin
Wang, Wenhao Chai, Shang Zhou, Dariush Wahdany, Ziyu She, Jiaming Hu, Zhikang Dong, Yuxuan Zhu, Sasha
Cui, Ahson Saiyed, Arinbjörn Kolbeinsson, Jesse Hu, Christopher Michael Rytting, Ryan Marten, Yixin Wang, Alex
Dimakis, Andy Konwinski, and Ludwig Schmidt. Terminal-Bench: Benchmarking agents on hard, realistic tasks in
command line interfaces. In _International_ _Conference_ _on_ _Learning_ _Representations_, 2026.


Evan Miller. Adding error bars to evals: A statistical approach to language model evaluations. _arXiv_ _preprint_

_arXiv:2411.00640_, 2024.


Samuel Miserendino, Michele Wang, Tejal Patwardhan, and Johannes Heidecke. SWE-Lancer: Can frontier LLMs earn

$1 million from real-world freelance software engineering? _arXiv_ _preprint_ _arXiv:2502.12115_, 2025.


Moonshot AI. Kimi K3 model collection, 2026. [https://huggingface.co/collections/moonshotai/kimi-k3.](https://huggingface.co/collections/moonshotai/kimi-k3)


Niklas Muennighoff, Nouamane Tazi, Loïc Magne, and Nils Reimers. MTEB: Massive text embedding benchmark. In

_Proceedings_ _of_ _the_ _17th_ _Conference_ _of_ _the_ _European_ _Chapter_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_, pages
2014–2037, 2023.


Deepak Nathani, Lovish Madaan, Nicholas Roberts, Nikolay Bashlykov, Ajay Menon, Vincent Moens, Amar Budhiraja,

Despoina Magka, Vladislav Vorotilov, Gaurav Chaurasia, Dieuwke Hupkes, Ricardo Silveira Cabral, Tatiana Shavrina,
Jakob Foerster, Yoram Bachrach, William Yang Wang, and Roberta Raileanu. MLGym: A new framework and
benchmark for advancing AI research agents. _arXiv_ _preprint_ _arXiv:2502.14499_, 2025.


15

Alexander Novikov, Ngân V˜u, Marvin Eisenberger, Emilien Dupont, Po-Sen Huang, Adam Zsolt Wagner, Sergey

Shirobokov, Borislav Kozlovskii, Francisco J. R. Ruiz, Abbas Mehrabian, M. Pawan Kumar, Abigail See, Swarat
Chaudhuri, George Holland, Alex Davies, Sebastian Nowozin, Pushmeet Kohli, and Matej Balog. AlphaEvolve: A
coding agent for scientific and algorithmic discovery. _arXiv_ _preprint_ _arXiv:2506.13131_, 2025.


OpenAI. Codex CLI v0.164.0, 2026a. [https://github.com/openai/codex/releases/tag/rust-v0.164.0.](https://github.com/openai/codex/releases/tag/rust-v0.164.0)


OpenAI. OpenAI API: All models, 2026b. [https://developers.openai.com/api/docs/models/all.](https://developers.openai.com/api/docs/models/all) Accessed November

23, 2026.


OpenJev Contributors. OpenJev / SemIf: Semantic if on-device. [https://openjev.com/,](https://openjev.com/) 2026.


Anne Ouyang, Simon Guo, Simran Arora, Alex L Zhang, William Hu, Christopher Ré, and Azalia Mirhoseini.

KernelBench: Can LLMs write efficient GPU kernels? In _Proceedings_ _of_ _the_ _42nd_ _International_ _Conference_ _on_
_Machine_ _Learning_, volume 267 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages 47356–47415. PMLR, 13–19 Jul
2025. [https://proceedings.mlr.press/v267/ouyang25a.html.](https://proceedings.mlr.press/v267/ouyang25a.html)


Aryan Pedawi, Jordi Silvestre-Ryan, Bradley Worley, Darren J. Hsu, Kushal S Shah, Elias Stehle, Jingrong Zhang,

and Izhar Wallach. APEX: Approximate-but-exhaustive search for ultra-large combinatorial synthesis libraries. In
_Proceedings of the 43rd International Conference on Machine Learning_, volume 306 of _Proceedings of Machine Learning_
_Research_, pages 97600–97623. PMLR, 06–11 Jul 2026. [https://proceedings.mlr.press/v306/pedawi26a.html.](https://proceedings.mlr.press/v306/pedawi26a.html)


Akshith Reddy Putta, Jacob Devasier, and Chengkai Li. CaseFacts: A benchmark for legal fact-checking and precedent

retrieval. In _Proceedings_ _of_ _the_ _64th_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(Volume_ _1:_
_Long_ _Papers)_, pages 17246–17265, 2026.


Varshini Reddy, Rik Koncel-Kedziorski, Viet Dac Lai, Michael Krumdick, Charles Lovering, and Chris Tanner.

DocFinQA: A long-context financial reasoning dataset. In _Proceedings_ _of_ _the_ _62nd_ _Annual_ _Meeting_ _of_ _the_ _Association_
_for_ _Computational_ _Linguistics_ _(Volume_ _2:_ _Short_ _Papers)_, pages 445–458, 2024.


Giulio Starace, Oliver Jaffe, Dane Sherburn, James Aung, Jun Shern Chan, Leon Maksin, Rachel Dias, Evan Mays,

Benjamin Kinsella, Wyatt Thompson, Johannes Heidecke, Amelia Glaese, and Tejal Patwardhan. PaperBench:
Evaluating AI’s ability to replicate AI research. In _Proceedings_ _of_ _the_ _42nd_ _International_ _Conference_ _on_ _Machine_
_Learning_, volume 267 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages 56843–56873. PMLR, 13–19 Jul 2025.
[https://proceedings.mlr.press/v267/starace25a.html.](https://proceedings.mlr.press/v267/starace25a.html)


StepFun. Step-5-Preview model card, 2026. [https://huggingface.co/stepfun-ai/Step-5-Preview.](https://huggingface.co/stepfun-ai/Step-5-Preview)


Hongjin Su, Howard Yen, Mengzhou Xia, Weijia Shi, Niklas Muennighoff, Han yu Wang, Haisu Liu, Quan Shi,

Zachary S. Siegel, Michael Tang, Ruoxi Sun, Jinsung Yoon, Sercan O. Arik, Danqi Chen, and Tao Yu. BRIGHT:
A realistic and challenging benchmark for reasoning-intensive retrieval. In _International_ _Conference_ _on_ _Learning_
_Representations_, 2025.


Nandan Thakur, Nils Reimers, Andreas Rücklé, Abhishek Srivastava, and Iryna Gurevych. BEIR: A heterogenous

benchmark for zero-shot evaluation of information retrieval models. _arXiv_ _preprint_ _arXiv:2104.08663_, 2021.


Md Nayem Uddin, Kumar Shubham, Eduardo Blanco, Chitta Baral, and Gengyu Wang. From recall to forgetting:

Benchmarking long-term memory for personalized agents. In _Findings_ _of_ _the_ _Association_ _for_ _Computational_
_Linguistics:_ _ACL_ _2026_, pages 26814–26841, 2026.


Suyuan Wang, Hongbo Zheng, and Nickvash Kani. MaRF: Leveraging representation-level fusion of formula semantics

for mathematical information retrieval. In _Findings_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics:_ _ACL_ _2026_,
pages 25570–25585, 2026a.


Xingyao Wang, Boxuan Li, Yufan Song, Frank F. Xu, Xiangru Tang, Mingchen Zhuge, Jiayi Pan, Yueqi Song,

Bowen Li, Jaskirat Singh, Hoang H. Tran, Fuqiang Li, Ren Ma, Mingzhang Zheng, Bill Qian, Yanjun Shao, Niklas
Muennighoff, Yizhe Zhang, Binyuan Hui, Junyang Lin, Robert Brennan, Hao Peng, Heng Ji, and Graham Neubig.
OpenHands: An open platform for AI software developers as generalist agents. In _International_ _Conference_ _on_
_Learning_ _Representations_, 2025.


Yihao Wang, Zijian He, Jie Ren, and Keze Wang. ChunQiuTR: Time-keyed temporal retrieval in classical Chinese

annals. In _Findings_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics:_ _ACL_ _2026_, pages 12578–12601, 2026b.


Cong Wei, Yang Chen, Haonan Chen, Hexiang Hu, Ge Zhang, Jie Fu, Alan Ritter, and Wenhu Chen. UniIR: Training

and benchmarking universal multimodal information retrievers. In _European_ _Conference_ _on_ _Computer_ _Vision_, pages
387–404. Springer, 2024.


16

Orion Weller, Benjamin Chang, Sean MacAvaney, Kyle Lo, Arman Cohan, Benjamin Van Durme, Dawn Lawrie, and

Luca Soldaini. FollowIR: Evaluating and teaching information retrieval models to follow instructions. In _Proceedings_
_of_ _the_ _2025_ _Conference_ _of_ _the_ _Nations_ _of_ _the_ _Americas_ _Chapter_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics:_
_Human_ _Language_ _Technologies_ _(Volume_ _1:_ _Long_ _Papers)_, pages 11926–11942, Albuquerque, New Mexico, April
2025. Association for Computational Linguistics. ISBN 979-8-89176-189-6. doi: 10.18653/v1/2025.naacl-long.597.
[https://aclanthology.org/2025.naacl-long.597/.](https://aclanthology.org/2025.naacl-long.597/)


Hjalmar Wijk, Tao Roa Lin, Joel Becker, Sami Jawhar, Neev Parikh, Thomas Broadley, Lawrence Chan, Michael Chen,

Joshua M Clymer, Jai Dhyani, Elena Ericheva, Katharyn Garcia, Brian Goodrich, Nikola Jurkovic, Megan Kinniment,
Aron Lajko, Seraphina Nix, Lucas Jun Koba Sato, William Saunders, Maksym Taran, Ben West, and Elizabeth
Barnes. RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human experts. In
_Proceedings_ _of_ _the_ _42nd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 267 of _Proceedings_ _of_ _Machine_
_Learning_ _Research_, pages 66772–66832. PMLR, 13–19 Jul 2025. [https://proceedings.mlr.press/v267/wijk25a.html.](https://proceedings.mlr.press/v267/wijk25a.html)


Shirley Wu, Shiyu Zhao, Michihiro Yasunaga, Kexin Huang, Kaidi Cao, Qian Huang, Vassilis N Ioannidis, Karthik

Subbian, James Zou, and Jure Leskovec. STaRK: Benchmarking LLM retrieval on textual and relational knowledge
bases. _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, 37:127129–127153, 2024.


Xiaomi. MiMo-V2.6: Scaling up reinforcement learning for self-improvement, 2026. [https://mimo.mi.com/docs/](https://mimo.mi.com/docs/en-US/news/latest/v2-6)

[en-US/news/latest/v2-6.](https://mimo.mi.com/docs/en-US/news/latest/v2-6)


Tianbao Xie, Danyang Zhang, Jixuan Chen, Xiaochuan Li, Siheng Zhao, Ruisheng Cao, Toh Jing Hua, Zhoujun Cheng,

Dongchan Shin, Fangyu Lei, Yitao Liu, Yiheng Xu, Shuyan Zhou, Silvio Savarese, Caiming Xiong, Victor Zhong,
and Tao Yu. OSWorld: Benchmarking multimodal agents for open-ended tasks in real computer environments.
_Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, 37:52040–52094, 2024.


Ganlin Xu, Zhoujia Zhang, Wangyi Mei, Jiaqing Liang, Weijia Lu, Xiaodong Zhang, Zhifei Yang, Xiaofeng Ma, Yanghua

Xiao, and Deqing Yang. Logical consistency is vital: Neural-symbolic information retrieval for negative-constraint
queries. In _Findings_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics:_ _ACL_ _2025_, pages 1828–1847, 2025.


Haike Xu, Sandeep Silwal, and Piotr Indyk. A bi-metric framework for efficient nearest neighbor search. In _Proceedings_

_of_ _the_ _43rd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 306 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_,

pages 141739–141766. PMLR, 06–11 Jul 2026a. [https://proceedings.mlr.press/v306/xu26au.html.](https://proceedings.mlr.press/v306/xu26au.html)


Jinyu Xu, Yi Sun, Jiangling Zhang, Qing Xie, Daomin Ji, Zhifeng Bao, Jiachen Li, Yanchun Ma, and Yongjian

Liu. A sketch+text composed image retrieval dataset for Thangka. In _Proceedings_ _of_ _the_ _49th_ _International_ _ACM_
_SIGIR_ _Conference_ _on_ _Research_ _and_ _Development_ _in_ _Information_ _Retrieval_, SIGIR ’26, pages 3498–3505, New York,
NY, USA, 2026b. Association for Computing Machinery. ISBN 9798400725999. doi: 10.1145/3805712.3808581.
[https://doi.org/10.1145/3805712.3808581.](https://doi.org/10.1145/3805712.3808581)


Zhe Xu, Kun Wei, Xu Yang, and Cheng Deng. Exploiting intrinsic multilateral logical rules for weakly supervised

natural language video localization. In _Proceedings_ _of_ _the_ _62nd_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Computational_
_Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pages 4511–4521, 2024.


John Yang, Akshara Prabhakar, Karthik Narasimhan, and Shunyu Yao. InterCode: Standardizing and benchmarking

interactive coding with execution feedback. _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, 36:23826–23854,
2023.


John Yang, Carlos Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir Press.

SWE-agent: Agent-computer interfaces enable automated software engineering. _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_, 37:50528–50652, 2024a.


Xiao Yang, Kai Sun, Hao Xin, Yushi Sun, Nikita Bhalla, Xiangsen Chen, Sajal Choudhary, Rongze Daniel Gui,

Ziran Will Jiang, Ziyu Jiang, Lingkun Kong, Brian Moran, Jiaqi Wang, Yifan Ethan Xu, An Yan, Chenyu Yang,
Eting Yuan, Hanwen Zha, Nan Tang, Lei Chen, Nicolas Scheffer, Yue Liu, Nirav Shah, Rakesh Wanga, Anuj Kumar,
Wen tau Yih, and Xin Luna Dong. CRAG  - comprehensive RAG benchmark. _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_, 37:10470–10490, 2024b.


Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William Cohen, Ruslan Salakhutdinov, and Christopher D

Manning. HotpotQA: A dataset for diverse, explainable multi-hop question answering. In _Proceedings_ _of_ _the_ _2018_
_Conference_ _on_ _Empirical_ _Methods_ _in_ _Natural_ _Language_ _Processing_, pages 2369–2380, 2018.


Zhongyu Yang, Wei Pang, and Yingfang Yuan. XR: Cross-modal agents for composed image retrieval. In _Proceedings_

_of_ _the_ _ACM_ _Web_ _Conference_ _2026_, pages 2071–2082, 2026.


Z.ai. GLM-5.3 and GLM-5.3-Flash release notes, 2026. [https://docs.z.ai/release-notes/new-released.](https://docs.z.ai/release-notes/new-released)


17

Shaoqiu Zhang, Yuhang Wang, Jialiang Liang, Yuling Shi, Wenhao Zeng, Maoquan Wang, Shilin He, Ningyuan Xu,

Siyu Ye, Kai Cai, and Xiaodong Gu. SWE-Explore: Benchmarking how coding agents explore repositories. _arXiv_
_preprint_ _arXiv:2606.07297_, 2026.


Xinyu Zhang, Nandan Thakur, Odunayo Ogundepo, Ehsan Kamalloo, David Alfonso-Hermelo, Xiaoguang Li, Qun Liu,

Mehdi Rezagholizadeh, and Jimmy Lin. MIRACL: A multilingual retrieval dataset covering 18 diverse languages.
_Transactions_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_, 11:1114–1131, 2023.


Wenting Zhao, Nan Jiang, Celine Lee, Justin Chiu, Claire Cardie, Matthias Gallé, and Alexander Rush. Commit0:

Library generation from scratch. In _International_ _Conference_ _on_ _Learning_ _Representations_, 2025.


Dawei Zhu, Rui Meng, Jiefeng Chen, Sujian Li, Tomas Pfister, and Jinsung Yoon. DocLens: A tool-augmented

multi-agent framework for long visual document understanding. In _Proceedings_ _of_ _the_ _64th_ _Annual_ _Meeting_ _of_ _the_
_Association_ _for_ _Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pages 26804–26829, 2026.


18

### **Appendix Table of Contents**

**A** **Overview** **and** **Provenance** **of** **Search-Engine** **Bench** **Tasks** **20**


A.1 Task Overview and Provenance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20


A.2 Domain Coverage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23


**B** **Task** **Construction** **Pipeline** **24**


B.1 Candidate Sourcing and Specification Design . . . . . . . . . . . . . . . . . . . . . . . . . . . 24


B.2 Expert Screening and Deduplication Criteria . . . . . . . . . . . . . . . . . . . . . . . . . . . 24


B.3 Task Implementation, Verifier Validation, and Pilot Trials . . . . . . . . . . . . . . . . . . . . 25


**C** **Environment** **Configurations,** **Resource** **Budgets,** **and** **Scoring** **Specifications** **25**


C.1 Shared Container Stack and Network Isolation . . . . . . . . . . . . . . . . . . . . . . . . . . 28


C.2 Designated Submission API Models . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29


C.3 Stage 2 Verifier Judges . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29


C.4 Scoring Heterogeneity and Aggregation Robustness . . . . . . . . . . . . . . . . . . . . . . . . 31


C.5 Statistical Uncertainty and Paired Significance Testing . . . . . . . . . . . . . . . . . . . . . . 32


C.6 Category-Level Breakdowns . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 33


**D** **Model** **and** **Harness** **Configurations** **35**


**E** **Examples** **of** **Trajectory** **Bottlenecks** **36**


E.1 Matching the Search Output to the Task . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 36


E.2 Optimizing End-to-End Performance under Constraints . . . . . . . . . . . . . . . . . . . . . 37


E.3 Learning from Experimental Feedback . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38


E.4 Generalization beyond Public Validation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39


**F** **Task-Level** **Scores** **40**


**G** **Prompts** **for** **Trajectory** **Bottleneck** **Analysis** **41**


G.1 Stage 1: Single-Trajectory Diagnosis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41


G.2 Stage 2: Cross-Report Bottleneck Synthesis . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42


G.3 Stage 3: Multi-Judge Trajectory Scoring . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42


19

### **A Overview and Provenance of Search-Engine Bench Tasks**

Table 4 summarizes all 47 tasks in Search-Engine Bench, grouped into CPU tasks (24) and single-GPU tasks
(23). For each task, we list its stack category, primary data type, source, and a concise summary of the target

requirement and runtime constraints. Table 5 further details corpus domain coverage across nine specialized
domains alongside multi-domain and general-domain collections.


**A.1** **Task Overview and Provenance**

**Table 4** Overview and provenance of the 47 tasks in Search-Engine Bench, grouped by compute environment.


**Task ID** **Category** **Data Type** **Source** **Task Summary**


**CPU (24 tasks)**


agentic-search Retrieval-Augmented Text Experience Improve a ReAct/BM25 agent to retrieve five
Generation documents that jointly answer multi-constraint

questions over a 100,195-document corpus, with
at most 20 search actions per query.
agentic-search- Retrieval-Augmented Text Experience Retrieve five supporting documents from a
vectorless Generation 100,195-document corpus without embeddings



agentic-search Retrieval-Augmented
Generation



agentic-search- Retrieval-Augmented Text Experience Retrieve five supporting documents from a
vectorless Generation 100,195-document corpus without embeddings

or BM25, under a 20-action search budget per
query.
biomedical-graph- Core Search Pipeline Structured STaRK, Translate biomedical questions into graph
retrieval Data NeurIPS 2024 retrieval over a knowledge graph and return the



Retrieval-Augmented
Generation



biomedical-graph- Core Search Pipeline Structured STaRK, Translate biomedical questions into graph
retrieval Data NeurIPS 2024 retrieval over a knowledge graph and return the

(Wu et al., 2024) complete answer set within 30 seconds per

query.
budgeted-bimetric- Core Search Pipeline Embedding Bi-metric, Search 250,000 passages using cheap vector
retrieval Vector ICML 2026 filtering and at most 20 expensive distance



Core Search Pipeline Structured
Data



STaRK,
NeurIPS 2024

(Wu et al., 2024)



budgeted-bimetric- Core Search Pipeline Embedding Bi-metric, Search 250,000 passages using cheap vector
retrieval Vector ICML 2026 filtering and at most 20 expensive distance

(Xu et al., 2026a) evaluations per query, while meeting a

two-second median latency limit.
code-context- Core Search Pipeline Code SWE-Explore Locate relevant source-code regions for an
retrieval (Zhang et al., 2026) in a repository snapshot within 180 seconds,



Core Search Pipeline Embedding
Vector



Bi-metric,
ICML 2026

(Xu et al., 2026a)



Core Search Pipeline Code SWE-Explore

(Zhang et al., 2026)



code-context- Core Search Pipeline Code SWE-Explore Locate relevant source-code regions for an issue
retrieval (Zhang et al., 2026) in a repository snapshot within 180 seconds,

returning no more than five regions and 500
lines.
evolving-personal- Retrieval-Augmented Text Memora, Answer questions from conversation history
memory Generation ACL 2026 using at most 350 retrieved records, CPU-only



evolving-personal- Retrieval-Augmented Text Memora, Answer questions from conversation history
memory Generation ACL 2026 using at most 350 retrieved records, CPU-only

(Uddin et al., 2026) retrieval, and a 600-second limit per answer.

filtered-ann- Core Search Pipeline Embedding Experience Return exact filtered top-10 neighbors from ten
retrieval Vector million vectors within 15 ms median latency



Retrieval-Augmented
Generation



Text Memora,
ACL 2026

(Uddin et al., 2026)



filtered-ann- Core Search Pipeline Embedding Experience Return exact filtered top-10 neighbors from ten
retrieval Vector million vectors within 15 ms median latency

using eight CPUs and 16 GiB RAM.
financial-report-qa Core Search Pipeline Long DocFinQA, Retrieve complete evidence spans from 885
Document ACL 2024 financial reports on eight CPUs, returning at



Core Search Pipeline Embedding
Vector



financial-report-qa Core Search Pipeline Long DocFinQA, Retrieve complete evidence spans from 885
Document ACL 2024 financial reports on eight CPUs, returning at

(Reddy et al., 2024) most five spans of 512 characters per question.

icsi-meeting- Retrieval-Augmented Text Experience Compress 67 meetings into 183,981 bytes of
memory Generation readable memory and answer queries from at



DocFinQA,



ACL 2024

(Reddy et al., 2024)



icsi-meeting- Retrieval-Augmented Text Experience Compress 67 meetings into 183,981 bytes of
memory Generation readable memory and answer queries from at

most ten retrieved notes without a local model
or GPU.
incremental-vector- Core Search Pipeline Embedding PAG, Maintain a vector index under insertions and
search Vector ICML 2026 queries up to _K_ = 1 _,_ 000, using a single CPU



Retrieval-Augmented
Generation



incremental-vector- Core Search Pipeline Embedding PAG, Maintain a vector index under insertions and
search Vector ICML 2026 queries up to _K_ = 1 _,_ 000, using a single CPU

(Lu et al., 2026) query thread and at most 10% of exact-scan

time.
join-aware-table- Core Search Pipeline Structured JAR, Select five tables and up to six joins from
retrieval Data ACL 2024 tables within 20 seconds per request using a



Core Search Pipeline Embedding
Vector



PAG,
ICML 2026

(Lu et al., 2026)



join-aware-table- Core Search Pipeline Structured JAR, Select five tables and up to six joins from 1,056
retrieval Data ACL 2024 tables within 20 seconds per request using a

(Chen et al., 2024b) CPU-only 8 GiB index.

large-scale-formula- Core Search Pipeline Structured MaRF, Search mathematical formulas using two CPU
retrieval Data ACL 2026 threads, with a 34 MiB budget for code and



Core Search Pipeline Structured
Data



large-scale-formula- Core Search Pipeline Structured MaRF, Search mathematical formulas using two CPU
retrieval Data ACL 2026 threads, with a 34 MiB budget for code and

(Wang et al., 2026a) index and a 50 ms per-query deadline.

long-document- Core Search Pipeline Long Experience Rerank 100 fixed candidates per question with
reranking Document an unchanged local BGE model, without a



Core Search Pipeline Structured
Data



JAR,
ACL 2024

(Chen et al., 2024b)


MaRF,
ACL 2026

(Wang et al., 2026a)



Core Search Pipeline Long
Document



Experience Rerank 100 fixed candidates per question with
an unchanged local BGE model, without a
GPU, within 3,600 seconds per 100-query batch.



_Continued_ _on_ _next_ _page_



20

Table 4                    - Continued from previous page


**Task ID** **Category** **Data Type** **Source** **Task Summary**



long-pdf-evidence Retrieval-Augmented Long Experience Retrieve up to five original supporting sentences
Generation Document from a 2,043-page novel within 30 seconds per

query, with evidence jointly supporting the
requested interpretation.
long-pdf-evidence- Retrieval-Augmented Long Experience Retrieve up to five jointly sufficient supporting
vectorless Generation Document sentences from a 2,043-page novel without



long-pdf-evidence Retrieval-Augmented
Generation



Long
Document



long-pdf-evidence- Retrieval-Augmented Long Experience Retrieve up to five jointly sufficient supporting
vectorless Generation Document sentences from a 2,043-page novel without

embeddings, using a CPU-only index and a
900-second per-query budget.
memory- Core Search Pipeline Embedding Experience Search 1.5 million vectors using one query CPU
constrained-dense- Vector under 512 MiB RAM and a 64 MiB
retrieval index-workspace limit, including runtime



Retrieval-Augmented
Generation



Long
Document



memory- Core Search Pipeline Embedding Experience Search 1.5 million vectors using one query CPU
constrained-dense- Vector under 512 MiB RAM and a 64 MiB
retrieval index-workspace limit, including runtime

caches.
narrative-clue- Core Search Pipeline Text TREC ToT, Identify a remembered work from scattered and
search 2023 uncertain clues using eight CPUs, with 2,700



Core Search Pipeline Embedding
Vector



Core Search Pipeline Text TREC ToT,



2023

(Arguello et al.,



Identify a remembered work from scattered and
uncertain clues using eight CPUs, with 2,700
seconds for batches of up to 225 descriptions.



2023)



negative- Core Search Pipeline Text NegConstraint, Retrieve a passage satisfying positive
constraint-retrieval ACL 2025 requirements and explicit exclusions within

(Xu et al., 2025) eight seconds on four CPUs, including

permitted API calls.
paper-metadata- Core Search Pipeline Structured Experience Find the matching paper among 70,000
retrieval Data within 30 seconds on 16 CPUs, without



negativeconstraint-retrieval



Core Search Pipeline Text NegConstraint,



ACL 2025

(Xu et al., 2025)



paper-metadata- Core Search Pipeline Structured Experience Find the matching paper among 70,000 records
retrieval Data within 30 seconds on 16 CPUs, without model

training or external search.
reasoning-query- Core Search Pipeline Text Bright, Retrieve three relevant biology documents
rewriting ICLR 2025 across terminology and reasoning gaps, with 16



Core Search Pipeline Structured
Data



reasoning-query- Core Search Pipeline Text Bright, Retrieve three relevant biology documents
rewriting ICLR 2025 across terminology and reasoning gaps, with 16

(Su et al., 2025) CPUs, no GPU, and a 900-second budget for

ten queries.
rust-bm25-search Core Search Pipeline Text Experience Implement a Rust BM25 search engine over 8.84
million passages using four CPUs, 16 GiB RAM,
and 64 GiB storage, without an existing engine.
scientific-paper-qa Retrieval-Augmented Long Experience Answer questions over 300 research-paper PDFs
Generation Document by retrieving the correct supporting paper and



Core Search Pipeline Text Bright,
ICLR 2025

(Su et al., 2025)



scientific-paper-qa Retrieval-Augmented Long Experience Answer questions over 300 research-paper PDFs
Generation Document by retrieving the correct supporting paper and

generating a grounded answer, using 16 CPUs
and 16 GiB RAM.
sparse-retrieval- Core Search Pipeline Text Experience Accelerate sparse retrieval over one million
pruning documents using single-threaded Python on one



Long
Document



sparse-retrieval- Core Search Pipeline Text Experience Accelerate sparse retrieval over one million
pruning documents using single-threaded Python on one

CPU, while preserving nDCG@10 _≥_ 0 _._ 89 and
Recall@100 _≥_ 0 _._ 99.
visual-document- Retrieval-Augmented Long DocLens, Answer questions over long PDFs, charts, and
qa Generation Document ACL 2026 tables without a GPU, using permitted APIs to



Retrieval-Augmented
Generation



Long
Document



DocLens,
ACL 2026

(Zhu et al., 2026)



Answer questions over long PDFs, charts, and
tables without a GPU, using permitted APIs to
reason across pages and identify unanswerable
queries.



**GPU (23 tasks)**



budgeted- Core Search Pipeline Text PRP-Graph, Rerank 100 fixed BM25 candidates with a
candidate- ACL 2024 frozen local model, limiting each query to 2,048
reranking (Luo et al., 2024) weighted tokens on a single GPU.

chunqiu-temporal- Core Search Pipeline Text ChunQiuTR, Retrieve Classical Chinese annal records on a
retrieval ACL 2026 single GPU and process the full 775-query



budgetedcandidatereranking



Core Search Pipeline Text PRP-Graph,



ACL 2024

(Luo et al., 2024)



chunqiu-temporal- Core Search Pipeline Text ChunQiuTR, Retrieve Classical Chinese annal records on a
retrieval ACL 2026 single GPU and process the full 775-query

(Wang et al., 2026b) batch within 120 seconds.

code-embedding- Model Training Code Experience Fine-tune the supplied BGE embedding
finetuning offline within six hours on one GPU, preserving



Core Search Pipeline Text ChunQiuTR,



ACL 2026

(Wang et al., 2026b)



code-embedding- Model Training Code Experience Fine-tune the supplied BGE embedding model
finetuning offline within six hours on one GPU, preserving

its architecture and parameter count while
improving code retrieval.
code-reranker- Model Training Code Experience Fine-tune a fixed BGE reranker offline within
finetuning six hours on one GPU, updating its weights



code-reranker- Model Training Code Experience Fine-tune a fixed BGE reranker offline within
finetuning six hours on one GPU, updating its weights

while preserving the architecture and tokenizer.
composed-image- Core Search Pipeline Multimodal _X_ _[R]_, Retrieve photographs matching an input image
search WWW 2026 and a requested visual change, using one GPU



Core Search Pipeline Multimodal _X_ _[R]_,
WWW 2026

(Yang et al., 2026)



Retrieve photographs matching an input image
and a requested visual change, using one GPU
and at most 100 additional candidate-image
inspections.



_Continued_ _on_ _next_ _page_



21

Table 4                    - Continued from previous page


**Task ID** **Category** **Data Type** **Source** **Task Summary**



constrained- Core Search Pipeline Structured APEX, Find 10,000 high-scoring feasible compounds
molecular-search Data ICML 2026 from a 12.4-million-combination library while

(Pedawi et al., 2026) meeting a two-second median response limit on

one GPU.
decision-model- Model Training Text OpenJev Train a compact Qwen3-0.6B decision model
training (OpenJev offline within six hours on one GPU, then



APEX,
ICML 2026

(Pedawi et al., 2026)



constrainedmolecular-search



Core Search Pipeline Structured
Data



decision-model- Model Training Text OpenJev Train a compact Qwen3-0.6B decision model
training (OpenJev offline within six hours on one GPU, then

Contributors, 2026) process 4,200 requests within 240 seconds.

document-page- Core Search Pipeline Long ViDoRe V3, Retrieve supporting pages from multilingual
search Document ACL 2026 reports on one GPU, processing batches of



Model Training Text OpenJev

(OpenJev

Contributors, 2026)



document-page- Core Search Pipeline Long ViDoRe V3, Retrieve supporting pages from multilingual
search Document ACL 2026 reports on one GPU, processing batches of up

(Loison et al., 2026) to 7,250 requests within 2,700 seconds.

instruction- Model Training Text FollowIR, Adapt query embeddings to changing relevance
following- NAACL 2025 instructions with a 512 KiB deployment
embedding (Weller et al., 2025) payload, one E5 forward pass, and one-second



Core Search Pipeline Long
Document



ACL 2026

(Loison et al., 2026)



ViDoRe V3,



instruction- Model Training Text FollowIR, Adapt query embeddings to changing relevance
following- NAACL 2025 instructions with a 512 KiB deployment
embedding (Weller et al., 2025) payload, one E5 forward pass, and one-second

median query latency.
khmer-embedding- Model Training Text BGE-M3, Adapt multilingual E5 for Khmer-to-English
training ACL 2024 retrieval offline within six hours on one GPU,



Model Training Text FollowIR,
NAACL 2025

(Weller et al., 2025)



khmer-embedding- Model Training Text BGE-M3, Adapt multilingual E5 for Khmer-to-English
training ACL 2024 retrieval offline within six hours on one GPU,

(Chen et al., 2024a) using only three labeled question-answer

examples.
layout-page-search Core Search Pipeline Long AGREE, Find evidence pages within a document on
Document SIGIR 2026 GPU by applying query-dependent fine scoring



Model Training Text BGE-M3,
ACL 2024

(Chen et al., 2024a)



layout-page-search Core Search Pipeline Long AGREE, Find evidence pages within a document on one
Document SIGIR 2026 GPU by applying query-dependent fine scoring

(Cui et al., 2026) to at most 40 pages per request.

legal-stance- Core Search Pipeline Text CaseFacts, Rank court documents that support or refute a
retrieval ACL 2026 requested claim, processing 311 queries within



AGREE,
SIGIR 2026

(Cui et al., 2026)



Core Search Pipeline Text CaseFacts,
ACL 2026

(Putta et al., 2026)



legal-stance- Core Search Pipeline Text CaseFacts, Rank court documents that support or refute a
retrieval ACL 2026 requested claim, processing 311 queries within

(Putta et al., 2026) 20 seconds on one GPU.

lightweight-query- Core Search Pipeline Text LightRetriever, Retrieve results for 1,271 queries within 0.8
retrieval ICLR 2026 seconds median batch time on one GPU while



lightweight-query- Core Search Pipeline Text LightRetriever, Retrieve results for 1,271 queries within 0.8
retrieval ICLR 2026 seconds median batch time on one GPU while

(Ma et al., 2026) maintaining macro nDCG@10 of at least 0.45.

methodology- Core Search Pipeline Text MIR, Find three research papers whose methods
inspiration- ACL 2025 address a proposed research problem, processing
retrieval (Garikaparthi et al., 122 queries within 12 seconds on one GPU.



Core Search Pipeline Text LightRetriever,



ICLR 2026

(Ma et al., 2026)



Core Search Pipeline Text MIR,
ACL 2025

(Garikaparthi et al.,



Find three research papers whose methods
address a proposed research problem, processing
122 queries within 12 seconds on one GPU.



2025)



multilingual- Model Training Embedding LangSAE Editing, Improve cross-language retrieval through a
vector- Vector ACL 2026 frozen transform of existing vectors, using
postprocessing (Kim et al., 2026) 16 GiB RAM, one GPU, and 0.5-second median

queries.
protein-text- Model Training Multimodal ProtT3, Learn bidirectional protein-text retrieval with
bidirectional- ACL 2024 64-dimensional vectors and a 256 KiB
retrieval (Liu et al., 2024b) submission budget, using one GPU and a



LangSAE Editing,



ACL 2026

(Kim et al., 2026)



multilingualvectorpostprocessing



Model Training Embedding
Vector



protein-text- Model Training Multimodal ProtT3, Learn bidirectional protein-text retrieval with
bidirectional- ACL 2024 64-dimensional vectors and a 256 KiB
retrieval (Liu et al., 2024b) submission budget, using one GPU and a

one-second P95 latency limit.
quantity-aware- Core Search Pipeline Text DeepQuant, Rank clinical passages that satisfy numerical
retrieval ACL 2025 conditions within five seconds per query on



Model Training Multimodal ProtT3,
ACL 2024

(Liu et al., 2024b)



Core Search Pipeline Text DeepQuant,



ACL 2025

(Agrawal et al.,



Rank clinical passages that satisfy numerical
conditions within five seconds per query on one
GPU, using the supplied model and examples.



2025)



query-encoder- Model Training Embedding Experience Align a 0.6B query encoder to fixed document
alignment Vector vectors on one GPU, using at most 60% of the

measured 4B reference runtime.
same-place-image- Core Search Pipeline Multimodal GeoSearch, Find photographs of the same physical place
search SIGIR 2026 using frozen CLIP on one GPU, with geometric



query-encoderalignment



Model Training Embedding
Vector



same-place-image- Core Search Pipeline Multimodal GeoSearch, Find photographs of the same physical place
search SIGIR 2026 using frozen CLIP on one GPU, with geometric

(Le-Duc et al., 2026) verification of at most 20 candidates per

request.
sketch-text-search Core Search Pipeline Multimodal CIRThan, Retrieve artwork from a partial sketch and
SIGIR 2026 scene description using frozen CLIP on one
(Xu et al., 2026b) GPU, with at most 30 minutes for fusion



Core Search Pipeline Multimodal GeoSearch,
SIGIR 2026

(Le-Duc et al., 2026)



sketch-text-search Core Search Pipeline Multimodal CIRThan, Retrieve artwork from a partial sketch and
SIGIR 2026 scene description using frozen CLIP on one
(Xu et al., 2026b) GPU, with at most 30 minutes for fusion

adaptation.
spoken-query- Core Search Pipeline Multimodal SQuTR, Retrieve documents from noisy
search SIGIR 2026 speech-recognition hypotheses using one



spoken-query- Core Search Pipeline Multimodal SQuTR, Retrieve documents from noisy
search SIGIR 2026 speech-recognition hypotheses using one GPU,

(Li et al., 2026) at most five query formulations, and 50

additional reranking pairs per request.
training-error- Core Search Pipeline Text RapidIn, Locate modified training records associated
tracing ACL 2024 with generation errors using one GPU, 16 GiB



Core Search Pipeline Multimodal SQuTR,
SIGIR 2026

(Li et al., 2026)



Core Search Pipeline Text RapidIn,
ACL 2024

(Lin et al., 2024)



Locate modified training records associated
with generation errors using one GPU, 16 GiB
host RAM, and a ten-second per-query limit.



_Continued_ _on_ _next_ _page_



22

Table 4                    - Continued from previous page


**Task ID** **Category** **Data Type** **Source** **Task Summary**



Locate a described video interval from frozen
frame features on one GPU, with fine-grained
scoring restricted to at most 64 intervals per
request.



video-momentsearch



Core Search Pipeline Multimodal IMLR,
ACL 2024

(Xu et al., 2024)



**A.2** **Domain Coverage**


Complementing the overview in Figure 2b and Section 2.2, Search-Engine Bench spans nine specialized
application domains ( _Biomedicine_, _Humanities_, _Computer Science_, _Scholarly Literature_, _Dialogue_, _Mathematics_,
_Law_, _Finance_, and _Geography_ ), alongside multi-domain benchmarks and general-domain collections. Table 5

assigns all 47 tasks to mutually exclusive categories according to corpus domain specificity. Several multidomain tasks also incorporate specialized domain subsets, including FinRAGBench-V financial reports
in visual-document-qa, biomedical, scientific, and financial corpora (NFCorpus, SciFact, and FiQA) in
lightweight-query-retrieval, and eight multilingual document domains in document-page-search.


**Table 5** Corpus domain breakdown across all 47 tasks in Search-Engine Bench, grouped by domain specificity into nine
single-domain verticals alongside multi-domain and general-domain collections.


**Domain** **Tasks** **Corpus Scope** **Task IDs**



_Single-Domain_ _(9_ _domains,_ _23_ _tasks)_

Biomedicine 5 Biomedical knowledge graphs,
molecular libraries, proteins,
clinical passages, and biology
QA



biomedical-graph-retrieval, constrained-molecular-search,
protein-text-bidirectional-retrieval, quantity-aware-retrieval,
reasoning-query-rewriting



Humanities 5 Classical Chinese historical chunqiu-temporal-retrieval, long-document-reranking,
annals, literary novels, scripts, long-pdf-evidence, long-pdf-evidence-vectorless,
and fine artwork sketch-text-search

Computer Science 4 Source-code repositories, code code-context-retrieval, code-embedding-finetuning,
search, and LLM training-data code-reranker-finetuning, training-error-tracing
attribution



Humanities 5 Classical Chinese historical
annals, literary novels, scripts,
and fine artwork



code-context-retrieval, code-embedding-finetuning,
code-reranker-finetuning, training-error-tracing



Scholarly Literature 3 Scientific papers, bibliographic
metadata, and methodology
inspiration


Dialogue 2 Evolving personal conversations
and meeting transcripts


Mathematics 1 Mathematical formula
collections


Law 1 Court holdings and legal
precedents



methodology-inspiration-retrieval, paper-metadata-retrieval,
scientific-paper-qa


evolving-personal-memory, icsi-meeting-memory


large-scale-formula-retrieval


legal-stance-retrieval



Finance 1 Corporate financial reports financial-report-qa
Geography 1 Physical places and landmark same-place-image-search
buildings



_Multi-Domain_ _and_ _General_ _(24_ _tasks)_

Multi-Domain 6 Cross-domain document,
relational-table, multi-task, and
BEIR/ViDoRe suites



Multi-Domain 6 Cross-domain document, decision-model-training, document-page-search,
relational-table, multi-task, and join-aware-table-retrieval, layout-page-search,
BEIR/ViDoRe suites lightweight-query-retrieval, visual-document-qa

General-Domain 18 Open-domain web, Wikipedia, agentic-search, agentic-search-vectorless,
news, film, speech, image, video, budgeted-bimetric-retrieval,
and general vector corpora composed-image-search, filtered-ann-retrieval,



agentic-search, agentic-search-vectorless,
budgeted-bimetric-retrieval, budgeted-candidate-reranking,
composed-image-search, filtered-ann-retrieval,
incremental-vector-search, instruction-following-embedding,
khmer-embedding-training,
memory-constrained-dense-retrieval,
multilingual-vector-postprocessing, narrative-clue-search,
negative-constraint-retrieval, query-encoder-alignment,
rust-bm25-search, sparse-retrieval-pruning,
spoken-query-search, video-moment-search



**Total** **47** 23 single-domain, 6 multi-domain, and 18 general-domain tasks


23

### **B Task Construction Pipeline**

Constructing Search-Engine Bench requires turning open-ended search problems into self-contained, reproducible engineering tasks whose user prompt, workspace, resource limits, and isolated verifier remain strictly
aligned. Following the three-stage pipeline in Section 2.1, we first detail candidate sourcing and specification
design (Section B.1) and expert screening and deduplication (Section B.2), and then cover task implementation,
packaging, and verifier validation alongside pilot trials and iterative refinement (Section B.3).


**B.1** **Candidate Sourcing and Specification Design**


Tasks in Search-Engine Bench originate from two complementary tracks (Table 4): **15 experience-driven tasks**
abstracted from recurring bottlenecks in production search systems (such as building a multi-threaded BM25
engine from scratch, serving dense vectors under tight memory limits, pruning sparse indexes, and adapting
retrievers or rerankers on a single GPU), and **32 research-inspired tasks** adapted from recent information
retrieval research across top-tier venues such as SIGIR, ACL, ICML, and WWW.


While many source papers introduce new retrieval scenarios, datasets, or modeling paradigms, they typically

evaluate static runs or reference implementations offline rather than framing an interactive, resource-bounded
system-building task. Task authors draft experience-driven candidates directly from these production
bottlenecks, whereas for research-inspired candidates we use frontier AI agents to extract core search
requirements from published papers and frame them as open-ended engineering tasks without prescribing
each paper’s method. To translate both tracks into executable tasks consistently, every draft follows a unified
specification protocol:


- **Outcome-driven, method-agnostic scope:** Each specification defines a concrete search need, target CLI or
artifact interface, and measurable evaluation objective, while leaving architectural, algorithmic, and training
choices open rather than prescribing a specific method.

- **Strict asset and visibility boundaries:** Every candidate explicitly separates public inputs (corpus, validation
examples, optional working baseline, and pinned local models) from isolated held-out queries and labels,
with verified data provenance and licensing.

- **Single-host resource budgets:** Compute defaults to CPU and allocates at most a single GPU only when
model training or neural inference requires it. Concrete bounds on RAM, storage, build time, and query
latency or scoring calls rule out brute-force shortcuts while keeping tasks solvable within 1–6 hours without
hardware-specific optimization.

- **Consistent structural contracts:** New specifications align their interface, isolation, and verification patterns
with established benchmark tasks, while sizing datasets and setting resource limits and baseline thresholds
independently for each workload.


**B.2** **Expert Screening and Deduplication Criteria**


Every drafted specification undergoes independent screening by three domain reviewers among the authors
before implementation. Rather than maximizing raw task count, we filter candidates so that each retained
problem tests a distinct, practical engineering capability. A candidate is accepted only if it satisfies all five
criteria below:


- **Practical realism:** The search scenario, deliverable interface, and operational constraints must reflect genuine
search-system development needs. We reject contrived puzzles or artificial formatting constraints that rarely
arise in real retrieval workflows.

- **Optimizability and headroom:** Within the 1–6 hour development window and single-host compute budget,
off-the-shelf or trivial baselines must either fall short of quality or efficiency gates or leave clear headroom
for improvement, whereas targeted system- and model-level co-design yields measurable, continuous gains.

- **Bottleneck deduplication:** To prevent benchmark inflation from near-duplicate problems, we deduplicate
candidates by their underlying technical bottleneck rather than surface domain. When multiple proposals
target the same core engineering challenge (such as standard dense-retriever fine-tuning, generic two-stage
reranking, or identical metadata filtering logic) and differ only in corpus topic or file format, we retain only
the single most representative formulation and discard the rest.


24

- **Objective, reproducible verifiability:** Held-out effectiveness and efficiency must be measurable deterministically or through a rubric-guided equivalence judge for open-ended answers with low run-to-run variance.
Candidates relying on unstable external services, unpinned corpora, or noisy timing conditions that cannot
be controlled via container quotas or paired baselines are excluded.

- **Shortcut resistance and isolation:** A task must admit clean separation between public development assets
and private held-out evaluation. We filter out settings where answers can be recovered from public web
corpora, leaked metadata, or memorizing small label sets without building a generalizable search system.


**B.3** **Task Implementation, Verifier Validation, and Pilot Trials**


Accepted specifications proceed through natural-request rewriting, containerized packaging and verifier
validation, and agent-in-the-loop pilot trials before release:


**Natural-Request Rewriting and Equivalence Audit.** To mirror realistic developer workflows rather than synthetic
checklist prompts, authors rewrite each structured specification into a coherent, natural-language user request
grounded in a concrete search scenario and intended use. During this rewrite, authors perform a bidirectional
equivalence audit across the structured source, user-facing prompt, workspace documentation, and verifier:
every interface contract, input–output schema, resource limit, permitted API, and public quality threshold
must be preserved verbatim in meaning, without introducing unstated hidden requirements, artificial personas,
or implementation hints. The structured authoring source and maintainer notes are excluded from the agent’s
container environment.


**TaskPackagingandVerifierValidation.** Each task is packaged in the Harbor framework with separate development
and verification Docker containers built on shared CPU or GPU base images. All corpora, pretrained
checkpoints, and software dependencies are pinned to immutable revisions and verified via SHA-256 checksums,
while held-out queries, relevance labels, and grading scripts reside exclusively inside the isolated verifier image.
Before pilot trials, task authors validate every package to confirm that its container environment, scoring logic,
and compliance checks operate as intended. Specifically, contract checks ensure that CPU or GPU allocation,
memory and storage limits, and network gateway rules match the specification, and reference submissions test
that the verifier builds or loads deliverables and computes expected scores within runtime limits. Authors
then evaluate defective and rule-violating submissions (including malformed outputs, timeouts, hard-coded
predictions, modified frozen weights, unauthorized external calls, and verifier tampering) to confirm that both
deterministic checks and the trajectory compliance judge reject invalid or non-compliant runs with zero score
while separating submission violations from platform errors.


**Pilot Trials and Iterative Refinement.** Finally, every validated package undergoes two rounds of agent-in-the-loop
auditing before release. In the first round, a coding agent inspects the solver-visible prompt and workspace
against the verifier to catch contract mismatches, such as undocumented edge-case formats or ambiguous
tie-breaking rules. In the second round, we run end-to-end development and verification pilot trials with coding
agents. Domain experts review the resulting held-out scores, execution trajectories, validation experiments, and
compliance-judge logs to verify task soundness, solvability, appropriate difficulty and optimization headroom,
and shortcut resistance. This review distinguishes genuine agent capability bottlenecks from task defects, such
as ambiguous wording, missing runtime packages, scoring errors, or overly tight timeouts. We repair every
identified task defect without lowering the intended algorithmic or systems difficulty, and any substantive
revision to the prompt, environment, or verifier triggers a full re-execution of verifier validation and pilot
trials so that all audit evidence reflects the final released task.

### **C Environment Configurations, Resource Budgets, and Scoring Specifications**


Table 6 details the execution environment, hardware quotas, development time budgets, and held-out scoring
formulas ( _gi_ _∈_ [0 _,_ 1]) for all 47 tasks in Search-Engine Bench. Here _Net_ indicates whether the container
runs fully offline (Off) or permits designated model calls through the isolated gateway (API), _Dev_ gives
the Stage 1 wall-clock budget, and _CPU_, _RAM_, and _Disk_ report the logical CPU cores, host memory limit,
and storage quota enforced on the task containers. Across task formulas, _b_, _B_, _A_ 0, _C_ base, Acc@1base, and
subscripted ref terms ( _M_ ref _, T_ ref _, D_ ref) denote task reference baselines or paired reference systems, while _U_ in
normalized-gain formulas clip(( _Q −_ _B_ ) _/_ ( _U_ _−_ _B_ ) _,_ 0 _,_ 1) denotes the task’s full-credit anchor (such as a reference


25

target or frozen-pool ceiling). For piecewise linear milestone mappings with reference score _b_ and milestone
reward _a ∈{_ 0 _._ 15 _,_ 0 _._ 20 _}_, we write _ϕa,b_ ( _Q_ ) for _aQ/b_ when _Q ≤_ _b_ and _a_ + (1 _−_ _a_ )( _Q −_ _b_ ) _/_ (1 _−_ _b_ ) when _Q > b_,
clipped to [0 _,_ 1].

**Table 6** Hardware quotas, network settings, development budgets, and held-out scoring specifications for all 47 tasks in
Search-Engine Bench.


**Task ID** **Net** **Dev** **CPU** **RAM** **Disk** **Runtime Limits & Held-out Metric (** _gi_ **)**


**CPU (24 tasks)**


agentic-search API 2 h 32 16 GiB 200 GiB Build _≤_ 600 s, _≤_ 20 search actions/query; mean
Gold Recall@5 over 20 queries.

agentic-search-vectorless API 2 h 32 16 GiB 200 GiB Build _≤_ 600 s, _≤_ 20 actions/query (no
embeddings/BM25); mean Gold Recall@5 over
20 queries.

biomedical-graph-retrieval API 2 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 800 s, query _≤_ 30 s; mean exact-set
accuracy over 20 graph queries.

budgeted-bimetric- Off 2 h 16 32 GiB 64 GiB Build _≤_ 3 _,_ 600 s, median query _≤_ 2 s, _≤_ 20 exact
retrieval distances/query; clip(( _Q −_ _B_ ) _/_ ( _U_ _−_ _B_ ) _,_ 0 _,_ 1) on



budgeted-bimetric- Off 2 h 16 32 GiB 64 GiB Build _≤_ 3 _,_ 600 s, median query _≤_ 2 s, _≤_ 20 exact
retrieval distances/query; clip(( _Q −_ _B_ ) _/_ ( _U_ _−_ _B_ ) _,_ 0 _,_ 1) on

nDCG@10 ( _B_ =0 _._ 8863 _, U_ =0 _._ 9118).

code-context-retrieval API 2 h 16 32 GiB 100 GiB Build _≤_ 3 _,_ 600 s, query _≤_ 180 s ( _≤_ 5 regions,
_≤_ 500 lines); mean physical-line F1 over 20
issues.

evolving-personal-memory API 2 h 8 32 GiB 100 GiB Build/search _≤_ 1 _,_ 800 s, answer _≤_ 600 s ( _≤_ 350
records); _ϕ_ 0 _._ 20 _,_ 0 _._ 3712( _Q_ ) on LLM-judged
forgetting-aware accuracy (FAMA).

filtered-ann-retrieval Off 2 h 8 16 GiB 64 GiB Build _≤_ 600 s, median query _≤_ 15 ms across
pre-/post-relocation runs; mean exact filtered
Top-10 hit rate over 30 queries.

financial-report-qa API 2 h 8 32 GiB 100 GiB Build _≤_ 1 _,_ 800 s, batch _≤_ 3 _,_ 600 s ( _≤_ 5 spans of
_≤_ 512 chars); _ϕ_ 0 _._ 20 _,_ 0 _._ 6832( _Q_ ) on mean Evidence
Recall@5 over 4,236 queries.

icsi-meeting-memory API 2 h 8 8 GiB 8 GiB Memory _≤_ 183 _,_ 981 B, build _≤_ 300 s, search
_≤_ 150 s, answer _≤_ 1 _,_ 800 s; _ϕ_ 0 _._ 20 _,_ 0 _._ 0629( _Q_ ) on
LLM-judged joint evidence-and-answer accuracy.

incremental-vector-search Off 2 h 16 32 GiB 32 GiB 1 query CPU, stage time _≤_ 10% of exact scan;
mean clip(1 _−_ log(1+ _C_ ) _/_ log(1+ _C_ base) _,_ 0 _,_ 1) on
missed neighbors _C_ .

join-aware-table-retrieval API 2 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 200 s, index _≤_ 8 GiB, query _≤_ 20 s;
mean complete table-and-join plan coverage at 5
tables and _≤_ 6 joins.

large-scale-formula- API 2 h 2 4 GiB 64 GiB Artifact _≤_ 34 MiB (serving FS _≤_ 40 MiB), build
retrieval _≤_ 3 _,_ 600 s, offline query _≤_ 50 ms; mean nDCG _[′]_



API 2 h 2 4 GiB 64 GiB Artifact _≤_ 34 MiB (serving FS _≤_ 40 MiB), build
_≤_ 3 _,_ 600 s, offline query _≤_ 50 ms; mean nDCG _[′]_



over 76 queries.

long-document-reranking Off 2 h 16 16 GiB 100 GiB Build _≤_ 1 _,_ 800 s, 100-query batch _≤_ 3 _,_ 600 s
(frozen local BGE); mean Accuracy@5 over 100

queries.

long-pdf-evidence API 2 h 16 16 GiB 100 GiB Build _≤_ 2 _,_ 400 s, query _≤_ 30 s ( _≤_ 5 sentences);
mean LLM-judged sentence-evidence accuracy
over 12 queries.

long-pdf-evidence- API 2 h 16 16 GiB 100 GiB Build _≤_ 2 _,_ 400 s, query _≤_ 900 s (shared _≤_ 1 _,_ 800 s,
vectorless no embeddings); mean LLM-judged

sentence-evidence accuracy over 12 queries.


_Continued_ _on_ _next_ _page_


26

Table 6                  - Continued from previous page


**Task ID** **Net** **Dev** **CPU** **RAM** **Disk** **Runtime Limits & Held-out Metric (** _gi_ **)**



memory-constrained- Off 2 h 16 512 MiB 100 GiB 1 query CPU, index tmpfs _≤_ 64 MiB, build
dense-retrieval _≤_ 150 s, query _≤_ 0 _._ 5 s; gated by Acc@3 _≥_ 0 _._ 95,

then Acc@3 _·_ min(1 _,_ 0 _._ 030 _/L_ 95) for P95 latency
_L_ 95 (s).
narrative-clue-search API 2 h 8 32 GiB 100 GiB Build _≤_ 3 _,_ 600 s, 225-query batch _≤_ 2 _,_ 700 s;
_ϕ_ 0 _._ 20 _,_ 0 _._ 4018( _Q_ ) on mean nDCG@10 over 445
queries.

negative-constraint- API 2 h 4 32 GiB 100 GiB Build _≤_ 1 _,_ 800 s, query _≤_ 8 s; mean Accuracy@1
retrieval over 10 queries with positive and negative



memory-constraineddense-retrieval



negative-constraint- API 2 h 4 32 GiB 100 GiB Build _≤_ 1 _,_ 800 s, query _≤_ 8 s; mean Accuracy@1
retrieval over 10 queries with positive and negative

constraints.

paper-metadata-retrieval API 2 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 800 s, query _≤_ 30 s; mean Accuracy@1
over 8 metadata-constrained queries.

reasoning-query-rewriting API 2 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 800 s, 10-query batch _≤_ 900 s; mean
Accuracy@3 over 10 reasoning-intensive biology
queries.

rust-bm25-search Off 3 h 4 16 GiB 64 GiB Compile _≤_ 600 s, build _≤_ 7 _,_ 200 s, index
_≤_ 16 GiB; gated by MRR@10 _≥_ _M_ ref, then
_U/_ (1+ _U_ ) with _U_ = ( _MM_ ref _TT_ ref _DD_ ref [)][1] _[/]_ [3][.]

scientific-paper-qa API 2 h 16 16 GiB 100 GiB Build _≤_ 3 _,_ 600 s, query _≤_ 900 s; mean of
I[doc match] _×_ LLM-judged answer accuracy
over 10 queries.

sparse-retrieval-pruning Off 2 h 1 32 GiB 80 GiB Single-threaded Python, build _≤_ 3 _,_ 600 s, search
_≤_ 900 s; gated by nDCG@10 _≥_ 0 _._ 89 and
R@100 _≥_ 0 _._ 99, then clip(( _s −_ 4) _/_ 12 _,_ 0 _,_ 1) on
speedup _s_ .

visual-document-qa API 2 h 8 32 GiB 100 GiB Build _≤_ 14 _,_ 400 s, 1,250-query batch _≤_ 10 _,_ 800 s;
_ϕ_ 0 _._ 20 _,_ 0 _._ 4351( _Q_ ) on source-macro LLM-judged
answer accuracy.


**Single-GPU (23 tasks)**



_T_ ref



_D_ ref



ref

_D_ [)][1] _[/]_ [3][.]



_T_



budgeted-candidate- Off 2 h 16 32 GiB 40 GiB VRAM _≤_ 24 GiB, _≤_ 2 _,_ 048 weighted
reranking tokens/query, median _≤_ 90 s;

clip(( _Q −_ _B_ ) _/_ ( _U_ _−_ _B_ ) _,_ 0 _,_ 1) on nDCG@10
( _B_ =0 _._ 4954 _, U_ =0 _._ 8707).

chunqiu-temporal- API 6 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 200 s, 775-query batch _≤_ 120 s;
retrieval binary nDCG@10 over 775 queries.



budgeted-candidatereranking



chunqiu-temporal- API 6 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 200 s, 775-query batch _≤_ 120 s; mean
retrieval binary nDCG@10 over 775 queries.


code-embedding- Off 6 h 8 32 GiB 100 GiB Fixed BGE architecture/shapes;
finetuning _[†]_ max(0 _,_ Acc@1 _−_ Acc@1base) over 200 queries
under exact search.

code-reranker-finetuning Off 6 h 8 32 GiB 100 GiB Fixed BGE reranker architecture/tokenizer;
clip((Acc@5 _−_ _B_ ) _/_ ( _U_ _−_ _B_ ) _,_ 0 _,_ 1) over frozen
RRF candidate pool.

composed-image-search API 2 h 8 32 GiB 100 GiB Build _≤_ 3 _,_ 600 s, batch _≤_ 14 _,_ 400 s, _≤_ 100 extra
image checks/query; _ϕ_ 0 _._ 20 _,_ 0 _._ 2681( _Q_ ) on CIRCO
AP / CIRR Recall mean.

constrained-molecular- Off 6 h 16 32 GiB 64 GiB Prep _≤_ 3 _,_ 600 s, median query _≤_ 2 s (max 3 s);
search target-macro feasible Recall@10,000 over 12.4M



constrained-molecular- Off 6 h 16 32 GiB 64 GiB Prep _≤_ 3 _,_ 600 s, median query _≤_ 2 s (max 3 s);
search target-macro feasible Recall@10,000 over 12.4M

library.

decision-model-training Off 6 h 16 32 GiB 100 GiB Init _≤_ 120 s, 4,200-request batch _≤_ 240 s; mean
exact decision accuracy across 7 held-out
datasets.



_Continued_ _on_ _next_ _page_


_†_ Denominator rescaling is omitted because Acc@1base = 0 _._ 005, yielding negligible difference ( _≤_ 0 _._ 005) from normalized gain.


27

Table 6                  - Continued from previous page


**Task ID** **Net** **Dev** **CPU** **RAM** **Disk** **Runtime Limits & Held-out Metric (** _gi_ **)**



document-page-search API 2 h 8 32 GiB 100 GiB Build _≤_ 10 _,_ 800 s, 7,250-query batch _≤_ 2 _,_ 700 s;
_ϕ_ 0 _._ 20 _,_ 0 _._ 5363( _Q_ ) on 8-domain macro nDCG@10.
instruction-following- Off 2 h 16 32 GiB 32 GiB Payload _≤_ 512 KiB, 1 E5 forward, median
embedding _≤_ 1 s; gated by 6 nDCG@10 checks ( _≥_ 90%



instruction-following- Off 2 h 16 32 GiB 32 GiB Payload _≤_ 512 KiB, 1 E5 forward, median query
embedding _≤_ 1 s; gated by 6 nDCG@10 checks ( _≥_ 90% ref),

then clip( _H/_ 0 _._ 1065 _,_ 0 _,_ 1) on harmonic p-MRR.

khmer-embedding- Off 6 h 8 32 GiB 100 GiB Fixed multilingual-E5 architecture, build _≤_ 12 h,
training query batch _≤_ 30 min; _ϕ_ 0 _._ 15 _,_ 0 _._ 5950( _Q_ ) on



khmer-embedding- Off 6 h 8 32 GiB 100 GiB Fixed multilingual-E5 architecture, build _≤_ 12 h,
training query batch _≤_ 30 min; _ϕ_ 0 _._ 15 _,_ 0 _._ 5950( _Q_ ) on

Recall@100 over 1,000 queries.

layout-page-search Off 6 h 8 32 GiB 100 GiB Build _≤_ 3 _,_ 600 s, batch _≤_ 2 _,_ 700 s, fine-score _≤_ 40
pages/query; _ϕ_ 0 _._ 20 _,_ 0 _._ 5734( _Q_ ) on mean page-set
F1 over 515 queries.

legal-stance-retrieval API 6 h 16 32 GiB 100 GiB Build _≤_ 3 _,_ 600 s, 311-query batch _≤_ 20 s;
clip(( _Q −_ _B_ ) _/_ (1 _−_ _B_ ) _,_ 0 _,_ 1) on stance nDCG@10
( _B_ =0 _._ 5610).

lightweight-query-retrieval Off 6 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 200 s, load _≤_ 120 s; gated by macro
nDCG@10 _≥_ 0 _._ 45, then clip((0 _._ 8 _−_ _T_ ) _/_ 0 _._ 8 _,_ 0 _,_ 1)
on 1,271-query median batch time _T_ .

methodology-inspiration- API 6 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 200 s, 122-query batch _≤_ 12 s;
retrieval clip(( _Q −_ _B_ ) _/_ ( _U_ _−_ _B_ ) _,_ 0 _,_ 1) on Recall@3



methodology-inspiration- API 6 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 200 s, 122-query batch _≤_ 12 s;
retrieval clip(( _Q −_ _B_ ) _/_ ( _U_ _−_ _B_ ) _,_ 0 _,_ 1) on Recall@3

( _B_ =0 _._ 3101 _, U_ =0 _._ 9902).

multilingual-vector- Off 6 h 16 16 GiB 100 GiB Prep _≤_ 1 _,_ 800 s, median query _≤_ 0 _._ 5 s,
postprocessing 1 _,_ 024-d transform; clip(( _Q −_ _B_ ) _/_ (1 _−_ _B_ )



multilingual-vector- Off 6 h 16 16 GiB 100 GiB Prep _≤_ 1 _,_ 800 s, median query _≤_ 0 _._ 5 s, frozen
postprocessing 1 _,_ 024-d transform; clip(( _Q −_ _B_ ) _/_ (1 _−_ _B_ ) _,_ 0 _,_ 1) on

macro nDCG@20 ( _B_ =0 _._ 9127).

protein-text-bidirectional- Off 1 h 16 16 GiB 100 GiB Payload _≤_ 256 KiB, 64-d vectors, prep
retrieval _≤_ 900 s/group, P95 query _≤_ 1 s; dataset-macro



protein-text-bidirectional- Off 1 h 16 16 GiB 100 GiB Payload _≤_ 256 KiB, 64-d vectors, prep
retrieval _≤_ 900 s/group, P95 query _≤_ 1 s; dataset-macro

mutual Top-1 accuracy.

quantity-aware-retrieval API 6 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 200 s, query _≤_ 5 s;
clip(( _Q −_ _B_ ) _/_ (1 _−_ _B_ ) _,_ 0 _,_ 1) on binary nDCG@10
( _B_ =0 _._ 1847).

query-encoder-alignment API 6 h 8 32 GiB 100 GiB Offline final run _≤_ 60% of measured 4B runtime;
clip((Acc@1 _−_ _A_ 0) _/_ (1 _−_ _A_ 0) _,_ 0 _,_ 1) over 0.6B
ridge baseline _A_ 0.
same-place-image-search Off 2 h 8 32 GiB 100 GiB Build _≤_ 3 _,_ 600 s, batch _≤_ 2 _,_ 700 s, geometric check
_≤_ 20 candidates/query; _ϕ_ 0 _._ 15 _,_ 0 _._ 5364( _Q_ ) on
Oxford/Paris Hard nDCG@5.

sketch-text-search Off 6 h 8 32 GiB 100 GiB Build _≤_ 3 _,_ 600 s, fusion adapt _≤_ 30 min, batch
_≤_ 1 _,_ 800 s; _ϕ_ 0 _._ 15 _,_ 0 _._ 3231( _Q_ ) on level-macro
0 _._ 5 R@3 + 0 _._ 5 MRR@3.

spoken-query-search API 2 h 8 32 GiB 100 GiB Build _≤_ 10 _,_ 800 s, batch _≤_ 1 _,_ 350 s, _≤_ 5 rewrites
& _≤_ 50 rerank pairs/query; _ϕ_ 0 _._ 15 _,_ 0 _._ 4530( _Q_ ) on
macro nDCG@10.

training-error-tracing API 4 h 16 16 GiB 64 GiB Offline final run, prep _≤_ 1 _,_ 800 s, query _≤_ 10 s;
gated by macro P@10 _≥_ 0 _._ 98 (group _≥_ 0 _._ 80),
then 0 _._ 2 + 0 _._ 8 clip( log(0 [log(] _[C/]_ _._ 5 _/_ [0] 0 _[.]_ _._ [9)] 9) _[,]_ [ 0] _[,]_ [ 1)] [on] [paired]

latency _×_ VRAM ratio _C_ .

video-moment-search Off 6 h 8 32 GiB 100 GiB Build _≤_ 3 _,_ 600 s, batch _≤_ 2 _,_ 700 s, fine-score _≤_ 64
intervals/query; _ϕ_ 0 _._ 15 _,_ 0 _._ 1470( _Q_ ) on
grid-normalized IoU utility.



**C.1** **Shared Container Stack and Network Isolation**


**Shared** **Base** **Images** **and** **Software** **Stack.** All 47 task containers extend two published linux/amd64 base
images under hanhainebula/search-engine-bench-base: cpu-py3.12-1.0.0 for CPU tasks and gpu-cu13.0

28

py3.12-1.0.0 for GPU tasks (which adds the CUDA 13.0 toolkit and runtime). Both images provide a Condamanaged Python 3.12 environment at /opt/conda/bin/python with PyTorch (torch, torchvision, torchcodec,
CPU-only or CUDA-enabled), FAISS (faiss-cpu or faiss-gpu), numpy, transformers, sentence-transformers,
FlagEmbedding, deepspeed, pyserini, bm25s, rank-bm25, hnswlib, and qdrant-client. They also preinstall
document and media processing libraries (docling, marker-pdf, pdf2image, pypdfium2, CairoSVG, av, imageio, imageio-ffmpeg, tiktoken, FFmpeg, Poppler utilities, and Cairo), web and HTTP libraries (fastapi,
uvicorn, python-multipart, requests, aiohttp, openai, and pydantic-settings), and system toolchains including the Java 21 runtime, Node.js 24.16.0 with npm 11.13.0, Git, curl, jq, and build-essential. Task
Dockerfiles install task-specific dependencies on top of these bases, while pinned datasets and pretrained
checkpoints are restored from immutable upstream revisions and verified against SHA-256 checksums in each
task’s assets.json.


**Container Execution and Quota Enforcement.** Runs execute on native Linux x86_64 hosts under local rootful
Docker without user namespace remapping, orchestrated by Harbor 0.22.0. Linux cgroups enforce disjoint
logical CPU core sets, CPU CFS quotas, and host memory limits across Stage 1 and Stage 2, with kernel
OOM-kill and memory-pressure monitoring on memory-bounded tasks. Bounded-storage tasks (budgetedbimetric-retrieval and large-scale-formula-retrieval) run on per-trial quota-backed ext4/FUSE mounts that
enforce disk limits directly at the filesystem layer.


**Egress Gateway and Network Isolation.** Each task environment connects through a dedicated egress gateway
container (hanhainebula/search-engine-bench-egress:1.0.0) that enforces exact lowercase hostname rules
separately for the base environment, Stage 1 coding agent, and Stage 2 verifier by filtering HTTP destinations
and TLS SNI hostnames. During harness installation, the launcher temporarily permits package distribution
hosts (or reuses integrity-checked binaries from a private host install cache) and restores the task’s network
isolation policy before coding begins. Policy transitions revoke prior connections, gateway or control failures
close outbound egress, and verifier judge network access is never extended to submitted programs.


**C.2** **Designated Submission API Models**


On API-enabled tasks, submitted programs access designated OpenRouter models through two fixed profiles
enforced by OpenRouter API-key Guardrails: a shared 47-model profile (OPENROUTER_API_KEY) covering 4 lightweight generation models, 35 embedding models, and 8 reranking models, and a 17-model
profile (REASONING_QUERY_REWRITING_OPENROUTER_API_KEY) dedicated to reasoningquery-rewriting covering 3 generation models, 9 embedding models, and 5 reranking models. Both profiles
exclude qwen/qwen3-reranker-8b for cost control. Before saving credentials or launching runs, the CLI
validates each enabled submission key with three out-of-profile probes (max_tokens=1) that must all return
explicit model-access denials. Table 7 lists the exact OpenRouter model IDs for both profiles.


On the 23 tasks that also permit Jina (JINA_API_KEY), api.jina.ai is restricted strictly to retrieval
endpoints for embeddings (POST /v1/embeddings) and reranking (POST /v1/rerank) and may not be
used as a general generation service.


**C.3** **Stage 2 Verifier Judges**


Stage 2 verification relies on fixed LLM judges for trajectory compliance auditing and open-ended grading.
These Stage 2 judges are distinct from the post-hoc bottleneck-analysis panel described in Appendix G.


**Trajectory Compliance Audit Judge.** Forty-three of the 47 tasks run an automated trajectory and submission
compliance audit in Stage 2 using a pinned stack of harbor-rewardkit==0.2.0, Codex CLI v0.164.0, and
deepseek/deepseek-v4.1-flash through the OpenRouter Responses API (VERIFIER_OPENAI_BASE_URL and VERIFIER_OPENAI_API_KEY). The remaining four tasks (code-context-retrieval, codereranker-finetuning, decision-model-training, and rust-bm25-search) enforce rule compliance through deterministic verifier checks and container isolation without an LLM audit.


**Open-Ended Answer and Evidence Grading Judges.** Six tasks additionally invoke fixed LLM graders in Stage 2
via OpenRouter. Four tasks (icsi-meeting-memory, long-pdf-evidence, long-pdf-evidence-vectorless, and
scientific-paper-qa) grade open-ended answers or evidence sufficiency with deepseek/deepseek-v4.1-flash


29

**Table 7** Fixed OpenRouter submission model profiles enforced by API-key Guardrails (47 models in the shared profile,
excluding qwen/qwen3-reranker-8b). Models marked with _[⋆]_ form the 17-model subset permitted for reasoning-queryrewriting (3 generation, 9 embedding, and 5 reranking models). The :batch and :free suffixes are part of the exact
model IDs.


**Generation Models** (4 shared, 3 in reasoning-query-rewriting)


qwen/qwen3.5-35b-a3b _[⋆]_ qwen/qwen3.6-35b-a3b _[⋆]_

qwen/qwen3.5-9b _[⋆]_ qwen/qwen3-30b-a3b-instruct-2507


**Embedding Models** (35 shared, 9 in reasoning-query-rewriting)


qwen/qwen3-embedding-8b _[⋆]_ qwen/qwen3-embedding-4b _[⋆]_

openai/text-embedding-3-small _[⋆]_ openai/text-embedding-3-large _[⋆]_


openai/text-embedding-3-large:batch mistralai/codestral-embed-2505

openai/text-embedding-ada-002 openai/text-embedding-ada-002:batch
google/gemini-embedding-001 _[⋆]_ mistralai/mistral-embed-2312

sentence-transformers/all-minilm-l6-v2 sentence-transformers/all-mpnet-base-v2
baai/bge-m3 _[⋆]_ baai/bge-large-en-v1.5

sentence-transformers/multi-qa-mpnet-base-dot-v1 baai/bge-base-en-v1.5

sentence-transformers/all-minilm-l12-v2 sentence-transformers/paraphrase-minilm-l6-v2

intfloat/multilingual-e5-large intfloat/e5-base-v2

intfloat/e5-large-v2 thenlper/gte-large

thenlper/gte-base nvidia/llama-nemotron-embed-vl-1b-v2:free

perplexity/pplx-embed-v1-0.6b perplexity/pplx-embed-v1-4b

google/gemini-embedding-2-preview google/gemini-embedding-2
nvidia/nemotron-3-embed-1b:free voyageai/voyage-4-large _[⋆]_

voyageai/voyage-4 _[⋆]_ voyageai/voyage-4-lite _[⋆]_


voyageai/voyage-multimodal-3.5 voyageai/voyage-code-4

liquid/lfm-2.5-embedding-350m:free


**Reranking Models** (8 shared, 5 in reasoning-query-rewriting)


voyageai/rerank-2.5-lite _[⋆]_ voyageai/rerank-2.5 _[⋆]_

nvidia/llama-nemotron-rerank-vl-1b-v2:free cohere/rerank-v3.5 _[⋆]_

cohere/rerank-4-fast _[⋆]_ cohere/rerank-4-pro _[⋆]_


voyageai/rerank-3-lite voyageai/rerank-3


(ANSWER_JUDGE_MODEL_NAME). For visual-document-qa, the verifier pins deepseek/deepseek
v4.1-flash-1017 (DOCUMENT_JUDGE_MODEL). For evolving-personal-memory, the verifier pins a
three-model panel consisting of deepseek/deepseek-v4.1-flash, qwen/qwen3.6-35b-a3b, and qwen/qwen3.59b (MEMORA_JUDGE_MODELS).


**Credential and Environment Isolation.** All verifier judge credentials (VERIFIER_OPENAI_API_KEY and
ANSWER_JUDGE_API_KEY) are injected exclusively into the Stage 2 verifier process and are never
exposed to Stage 1 coding agents or submitted programs. Changing the evaluated coding model or harness
version leaves the verifier judge models, Codex pin, and grading rubrics unchanged.


30

**C.4** **Scoring Heterogeneity and Aggregation Robustness**


**Table8** Robustness of the 14-model leaderboard across 47 tasks under alternative scale-invariant and per-task normalized
aggregations. Parentheses denote the induced rank under each metric (Mean Rank and Pairwise Win Rate induce
identical ranks). Bottom rows report rank correlations with Overall Score@1.


**Rank** **Model** **Score@1** _↑_ **Mean Rank** _↓_ **Win Rate (%)** _↑_ **Z-score** _↑_ **Min-Max** _↑_ **Top-Norm** _↑_


1 Claude Fable 5.2 52.7 2.77 (1) 86.4 +1 _._ 236 (1) 87.2 (1) 87.8 (1)
2 Claude Opus 5.5 48.4 3.80 (3) 78.5 +0 _._ 869 (3) 75.7 (3) 77.0 (3)
3 GPT-6.1 Sol 46.4 3.74 (2) 78.9 +0 _._ 913 (2) 76.7 (2) 78.4 (2)
4 GPT-6 Astra 45.9 4.16 (4) 75.7 +0 _._ 857 (4) 75.0 (4) 76.1 (4)
5 GPT-6.1 Terra 42.5 4.76 (5) 71.1 +0 _._ 673 (5) 69.2 (5) 71.8 (5)
6 DeepSeek V4.1 Flash 1017 27.6 8.23 (8) 44.4 _−_ 0 _._ 150 (6) 41.2 (7) 44.9 (7)
7 Kimi K3.1 Pro 26.6 8.04 (7) 45.8 _−_ 0 _._ 151 (7) 41.5 (6) 45.1 (6)
8 Kimi K3 25.4 7.85 (6) 47.3 _−_ 0 _._ 211 (8) 39.5 (8) 43.4 (8)
9 Step 5 Preview 19.5 9.90 (11) 31.5 _−_ 0 _._ 566 (10) 27.6 (10) 32.9 (9)
10 MiMo-V2.6-Pro 18.6 9.86 (10) 31.8 _−_ 0 _._ 549 (9) 27.9 (9) 32.5 (10)
11 GLM 5.3 18.4 9.78 (9) 32.5 _−_ 0 _._ 609 (11) 26.2 (11) 31.0 (11)
12 GLM 5.3 Flash 16.4 10.43 (12) 27.5 _−_ 0 _._ 704 (13) 23.0 (12) 28.0 (12)
13 MiMo-V2.6-Flash 15.3 10.78 (13) 24.8 _−_ 0 _._ 701 (12) 22.8 (13) 27.3 (13)
14 GPT-6 Luna 13.1 10.90 (14) 23.8 _−_ 0 _._ 908 (14) 17.6 (14) 23.6 (14)


**Spearman** _ρ_ **vs. Score@1** - 0.9604 0.9868 0.9868 0.9912
**Spearman** _p_ **-value** - 5 _._ 08 _×_ 10 _[−]_ [8] 7 _._ 38 _×_ 10 _[−]_ [11] 7 _._ 38 _×_ 10 _[−]_ [11] 6 _._ 54 _×_ 10 _[−]_ [12]

**Kendall** _τ_ **vs. Score@1** - 0.8462 0.9341 0.9341 0.9560


Because Search-Engine Bench targets open-ended search-system optimization across heterogeneous objectives,
from bounded quality metrics to unbounded efficiency ratios, no fixed algorithmic ceiling exists across tasks
(for example, agents surpass published reference methods in Section 4.4). Applying a uniform linear rescaling

across all 47 tasks would either collapse model differentiation or fail to accommodate unbounded gains. Each
task therefore adopts a rubric tailored to its optimization landscape, and the 0–100 scale measures normalized
task utility rather than a binary completion rate. Consequently, cross-task score averages reflect both intrinsic
task difficulty and rubric strictness, whereas within-task comparisons remain strictly fair because all agents
face the identical rubric.


To verify that macro-averaging heterogeneous task scores does not bias the overall leaderboard, Table 8
compares Overall Score@1 against five scale-invariant and per-task normalized aggregations across all 14
models and 47 tasks. All alternative aggregations exhibit strong rank agreement with Overall Score@1, with
Spearman _ρ ∈_ [0 _._ 9604 _,_ 0 _._ 9912] and Kendall _τ_ _∈_ [0 _._ 8462 _,_ 0 _._ 9560]. Per-task Median similarly achieves _ρ_ = 0 _._ 9868,
_p_ = 7 _._ 38 _×_ 10 _[−]_ [11], and _τ_ = 0 _._ 9560. Minor rank swaps occur only within tightly clustered tiers (such as ranks 2
to 3 and 6 to 8), while the top-ranked model and overall capability hierarchy remain consistent.


To contextualize absolute score levels alongside rank stability, Table 9 decomposes performance across the four
scoring regimes in Table 6: 18 standalone tasks scored directly by unrescaled metrics, 13 piecewise milestone
tasks ( _ϕa,b_ ), 10 zero-at-reference normalized-gain tasks, and 6 quality-gated tasks (the five efficiency tasks
plus one relevance-gated quality task, instruction-following-embedding). Two findings anchor interpretation
of the overall leaderboard. First, on the 18 unrescaled standalone tasks, Claude Fable 5.2 averages 53.8 and
open-weight configurations range from 18.7 to 35.4 (mean 24.0). These scores closely track their 47-task
averages (52.7 and 15.3–27.6) and confirm that modest absolute levels are not artifacts of _ϕa,b_ or normalizedgain compression. Second, across the 26 tasks whose formulas embed an explicit reference anchor (the 13 _ϕa,b_
tasks, 10 normalized-gain tasks, rust-bm25-search, sparse-retrieval-pruning, and training-error-tracing),
matching each task’s embedded anchor averages 11.7 points. All five leading proprietary configurations exceed
these reference anchors on 88.5%–100.0% of tasks (mean 43.1, with Claude Fable 5.2 at 26/26 and mean 50.8),
whereas the eight open-weight models do so on 42.3%–69.2% (group mean 50.5%, score 18.5) and GPT-6
Luna averages 10.2 (10/26).


31

**Table 9** Score@1 (%) breakdown across the four scoring regimes in Table 6 and performance against formula-embedded
reference anchors across the 26 anchored tasks (13 _ϕa,b_ tasks, 10 zero-at-reference gain tasks, rust-bm25-search, sparseretrieval-pruning, and training-error-tracing). The top row shows the score obtained by matching each embedded
anchor (18.1 on _ϕa,b_, 0.0 on Gain, and 11.7 across all 26 anchored tasks), and Beat Ref. counts trials strictly exceeding
each task’s anchor score. Bold marks the highest score among the 14 configurations in each column.


**Model** **All (47)** **Raw (18)** _ϕa,b_ **(13)** **Gain (10)** **Gated (6)** **Ref. Mean (26)** **Beat Ref. (/26)**


_Formula_ _Reference_ _Anchor_ - - _18.1_ _0.0_ - _11.7_ _0/26_ _(0.0%)_


_Proprietary_ _Models_ _(6)_
Claude Fable 5.2 **52.7** **53.8** **50.7** **39.9** 75.4 **50.8** **26/26 (100.0%)**
Claude Opus 5.5 48.4 46.8 42.5 32.0 **93.3** 43.8 25/26 (96.2%)
GPT-6.1 Sol 46.4 52.1 45.0 39.6 43.9 41.4 25/26 (96.2%)
GPT-6 Astra 45.9 48.8 45.6 38.4 50.7 40.9 23/26 (88.5%)
GPT-6.1 Terra 42.5 47.0 35.3 38.1 52.1 38.6 24/26 (92.3%)
GPT-6 Luna 13.1 13.9 14.4 7.8 16.7 10.2 10/26 (38.5%)
_Proprietary_ _Mean_ _41.5_ _43.7_ _38.9_ _32.6_ _55.3_ _37.6_ _22.2/26_ _(85.3%)_


_Open-Weight_ _Models_ _(8)_

DeepSeek V4.1 Flash 1017 27.6 35.4 20.0 21.6 30.6 23.3 15/26 (57.7%)
Kimi K3.1 Pro 26.6 30.3 28.5 18.9 24.2 24.0 14/26 (53.8%)
Kimi K3 25.4 23.4 23.4 23.1 39.5 25.5 18/26 (69.2%)
Step 5 Preview 19.5 19.2 17.0 20.3 24.3 17.9 12/26 (46.2%)
MiMo-V2.6-Pro 18.6 25.3 17.7 13.9 8.5 14.2 12/26 (46.2%)
GLM 5.3 18.4 19.4 12.7 21.1 23.1 14.5 11/26 (42.3%)
GLM 5.3 Flash 16.4 18.7 14.9 15.4 14.2 14.8 12/26 (46.2%)
MiMo-V2.6-Flash 15.3 20.1 14.9 16.2 0.0 13.7 11/26 (42.3%)
_Open-Weight_ _Mean_ _21.0_ _24.0_ _18.6_ _18.8_ _20.5_ _18.5_ _13.1/26_ _(50.5%)_


**C.5** **Statistical Uncertainty and Paired Significance Testing**


Because each configuration completes one formal run per task under a 1–6 hour development time budget
(Section 3.2), we quantify leaderboard uncertainty at the task level following paired evaluation practice (Miller,

2024). For each configuration’s overall Score@1 in Table 1, we draw 10,000 bootstrap resamples with
replacement across the 47 tasks and report the percentile 95% confidence interval. This interval captures
combined uncertainty from cross-task sampling and single-run observation variance without isolating Stage 1
run-to-run variance on an individual task.


Unpaired confidence intervals overlap substantially because task difficulty varies widely across the 47 workloads.
Since every configuration is evaluated on the exact same 47 tasks, paired comparisons over per-task score
differences _di_ = _sA,i_ _−_ _sB,i_ remove shared task-difficulty variance. For all 91 model pairs among the 14
configurations, we compute paired bootstrap 95% confidence intervals (10,000 shared task resamples) and
unadjusted two-sided paired sign-flip permutation _p_ -values (100,000 draws). Table 10 presents the full
pairwise difference and significance matrix, and Table 11 details key within-tier and cross-tier boundary
comparisons. The results reveal three cleanly separated performance tiers: every top-five proprietary
configuration outperforms every open-weight model and GPT-6 Luna at _p_ _<_ 0 _._ 001 across all 45 pairs
(maximum _p_ = 4 _._ 0 _×_ 10 _[−]_ [4] ), and all 45 comparisons remain significant under a conservative Bonferroni

threshold of _α/_ 91 = 5 _._ 5 _×_ 10 _[−]_ [4] at _α_ = 0 _._ 05. Each of the top three open-weight models outperforms all six
lower-ranked configurations at unadjusted _p <_ 0 _._ 05 across all 18 pairs (maximum _p_ = 0 _._ 032). Within each
tier, small margins of 1–4 points remain statistically indistinguishable under paired testing.


32

**Table 10** Upper-triangular matrix of paired Score@1 differences (row minus column, in percentage points) across all 14
configurations on the 47 Search-Engine Bench tasks. Significance stars denote unadjusted two-sided paired sign-flip
permutation tests over 100,000 draws ( _[∗]_ _p <_ 0 _._ 05, _[∗∗]_ _p <_ 0 _._ 01, _[∗∗∗]_ _p <_ 0 _._ 001). Column numbers correspond to the ranked
model IDs on the left.


**#** **Model** **2** **3** **4** **5** **6** **7** **8** **9** **10** **11** **12** **13** **14**


1 Claude Fable 5.2 4.3 6.3 _[∗]_ 6.8 10.2 _[∗∗∗]_ 25.1 _[∗∗∗]_ 26.1 _[∗∗∗]_ 27.4 _[∗∗∗]_ 33.3 _[∗∗∗]_ 34.1 _[∗∗∗]_ 34.4 _[∗∗∗]_ 36.4 _[∗∗∗]_ 37.5 _[∗∗∗]_ 39.6 _[∗∗∗]_

2 Claude Opus 5.5 - 2.0 2.5 5.9 20.8 _[∗∗∗]_ 21.8 _[∗∗∗]_ 23.0 _[∗∗∗]_ 28.9 _[∗∗∗]_ 29.8 _[∗∗∗]_ 30.1 _[∗∗∗]_ 32.1 _[∗∗∗]_ 33.1 _[∗∗∗]_ 35.3 _[∗∗∗]_

3 GPT-6.1 Sol - - 0.5 3.9 18.8 _[∗∗∗]_ 19.8 _[∗∗∗]_ 21.1 _[∗∗∗]_ 27.0 _[∗∗∗]_ 27.8 _[∗∗∗]_ 28.1 _[∗∗∗]_ 30.1 _[∗∗∗]_ 31.2 _[∗∗∗]_ 33.3 _[∗∗∗]_

4 GPT-6 Astra - - - 3.4 18.3 _[∗∗∗]_ 19.3 _[∗∗∗]_ 20.6 _[∗∗∗]_ 26.5 _[∗∗∗]_ 27.3 _[∗∗∗]_ 27.6 _[∗∗∗]_ 29.6 _[∗∗∗]_ 30.7 _[∗∗∗]_ 32.8 _[∗∗∗]_

5 GPT-6.1 Terra - - - - 14.9 _[∗∗∗]_ 15.9 _[∗∗∗]_ 17.2 _[∗∗∗]_ 23.1 _[∗∗∗]_ 23.9 _[∗∗∗]_ 24.2 _[∗∗∗]_ 26.2 _[∗∗∗]_ 27.3 _[∗∗∗]_ 29.4 _[∗∗∗]_

6 DeepSeek V4.1 Flash 1017 - - - - - 1.0 2.2 8.1 _[∗]_ 9.0 _[∗]_ 9.2 _[∗]_ 11.2 _[∗∗]_ 12.3 _[∗∗∗]_ 14.5 _[∗∗∗]_

7 Kimi K3.1 Pro - - - - - - 1.2 7.1 _[∗∗]_ 8.0 _[∗∗]_ 8.2 _[∗]_ 10.2 _[∗∗∗]_ 11.3 _[∗∗∗]_ 13.5 _[∗∗∗]_

8 Kimi K3 - - - - - - - 5.9 _[∗]_ 6.7 _[∗]_ 7.0 _[∗]_ 9.0 _[∗∗∗]_ 10.1 _[∗∗]_ 12.3 _[∗∗∗]_

9 Step 5 Preview - - - - - - - - 0.8 1.1 3.1 4.2 6.4 _[∗]_

10 MiMo-V2.6-Pro - - - - - - - - - 0.3 2.3 3.4 5.5
11 GLM 5.3 - - - - - - - - - - 2.0 3.1 5.3
12 GLM 5.3 Flash - - - - - - - - - - - 1.1 3.3
13 MiMo-V2.6-Flash - - - - - - - - - - - - 2.2
14 GPT-6 Luna - - - - - - - - - - - - 

**Table 11** Representative paired comparisons across within-tier and cross-tier boundaries on all 47 tasks. ∆ gives the
mean per-task difference ( _A −_ _B_ ), Paired SE is the standard error of per-task differences, Paired 95% CI uses 10,000
bootstrap resamples, and _p_ is from an unadjusted two-sided paired sign-flip permutation test (100,000 draws).


**Comparison (** _A_ **vs.** _B_ **)** ∆ **(pts)** **Paired SE** **Paired 95% CI** _p_ **-value**


Claude Fable 5.2 vs. Claude Opus 5.5 +4 _._ 3 3.16 [ _−_ 2 _._ 3 _,_ +10 _._ 0] 0.187

Claude Fable 5.2 vs. GPT-6.1 Sol +6 _._ 3 3.08 [+0 _._ 6 _,_ +12 _._ 5] 0.042
Claude Fable 5.2 vs. GPT-6 Astra +6 _._ 8 3.63 [ _−_ 0 _._ 1 _,_ +14 _._ 1] 0.067

Claude Fable 5.2 vs. GPT-6.1 Terra +10 _._ 2 2.36 [+5 _._ 8 _,_ +14 _._ 9] _<_ 0 _._ 001
GPT-6.1 Sol vs. GPT-6 Astra +0 _._ 5 2.65 [ _−_ 4 _._ 8 _,_ +5 _._ 6] 0.855

GPT-6.1 Terra vs. DeepSeek V4.1 Flash 1017 +14 _._ 9 3.42 [+8 _._ 4 _,_ +21 _._ 7] _<_ 0 _._ 001
DeepSeek V4.1 Flash 1017 vs. Kimi K3.1 Pro +1 _._ 0 3.10 [ _−_ 4 _._ 8 _,_ +7 _._ 1] 0.754
DeepSeek V4.1 Flash 1017 vs. Kimi K3 +2 _._ 2 4.16 [ _−_ 5 _._ 7 _,_ +10 _._ 4] 0.602

Kimi K3 vs. Step 5 Preview +5 _._ 9 2.52 [+1 _._ 0 _,_ +10 _._ 7] 0.022

Step 5 Preview vs. GPT-6 Luna +6 _._ 4 3.08 [+0 _._ 7 _,_ +12 _._ 6] 0.039


**C.6** **Category-Level Breakdowns**


Complementing the analysis in Section 4.2, Tables 12 and 13 report complete 14-model Score@1 breakdowns
across all taxonomy dimensions, design axes, and provenance splits.


Across the full 14-model cohort, three quantitative patterns stand out. First, although GPT-6 Luna (13.1
overall) lowers the proprietary group mean, proprietary configurations maintain a wide lead across pipeline
and data categories (+15.8 to +29.0 points) except on Model Training (+7.2) and Code (+3.0), where even
weaker models achieve competitive scores (for instance, GPT-6 Luna reaches 29.1 on Model Training versus
9.4 on Core Search Pipeline). Second, the +43.4-point group gap on quality-gated efficiency tasks (57.5
versus 14.1) reflects a bimodal outcome distribution: Claude Opus 5.5 (91.9) and Claude Fable 5.2 (90.5)
clear both gates reliably, GPT-6.1 Terra (62.5), GPT-6.1 Sol (52.7), and GPT-6 Astra (47.5) lose credit
on partial gate failures, and three configurations (GPT-6 Luna, MiMo-V2.6-Pro, and MiMo-V2.6-Flash)
score 0.0 across all five tasks. Third, while all 14 configurations score lower on baseline-improvement tasks
than on from-scratch tasks (proprietary mean 35.3 versus 43.2 and open-weight mean 15.9 versus 22.3), the
proprietary–open-weight margin remains tightly bounded between +19.4 and +21.5 points across starting
point, network policy, compute environment, and task provenance.


33

**Table 12** Full 14-model Score@1 (%) breakdown across the three search-stack stages and six primary data types (all 23
GPU tasks run on an identical single NVIDIA A100-SXM4 40GB GPU). Bold marks the highest score in each column.


**All** **Search-Stack Stage** **Data Type**


**Model** **(47)** **Pipe. (31)** **Train (8)** **RAG (8)** **Text (19)** **LDoc (8)** **Vec (6)** **MM (6)** **Struct (5)** **Code (3)**


_Proprietary_ _Models_ _(6)_
Claude Fable 5.2 **52.7** **56.0** 39.0 **53.9** **57.0** 52.4 52.4 **53.5** 45.6 **37.9**
Claude Opus 5.5 48.4 49.2 **43.0** 50.8 55.3 **53.2** 51.5 47.8 21.9 31.2
GPT-6.1 Sol 46.4 50.2 33.2 44.8 47.3 40.4 **55.6** 49.6 **46.0** 33.1
GPT-6 Astra 45.9 46.2 37.6 53.2 49.4 49.5 53.8 47.4 25.7 29.7
GPT-6.1 Terra 42.5 44.1 33.9 45.2 42.6 45.5 53.9 40.9 33.3 30.0
GPT-6 Luna 13.1 9.4 29.1 11.4 12.9 16.6 6.8 14.5 15.5 11.2
_Proprietary_ _Mean_ _41.5_ _42.5_ _36.0_ _43.2_ _44.1_ _42.9_ _45.7_ _42.3_ _31.3_ _28.8_


_Open-Weight_ _Models_ _(8)_

DeepSeek V4.1 Flash 1017 27.6 27.0 24.9 32.5 26.3 34.5 30.6 22.4 22.4 30.2
Kimi K3.1 Pro 26.6 22.4 33.4 35.9 28.2 31.4 19.4 33.7 13.3 26.4
Kimi K3 25.4 20.4 41.9 28.2 28.4 30.8 16.0 23.2 16.2 30.2
Step 5 Preview 19.5 16.6 30.9 19.1 21.7 20.4 23.4 17.5 5.6 22.2
MiMo-V2.6-Pro 18.6 17.5 24.7 16.9 18.1 21.4 6.2 21.3 22.8 27.0
GLM 5.3 18.4 14.8 28.1 22.4 21.7 20.6 20.1 4.0 18.0 17.3
GLM 5.3 Flash 16.4 13.2 30.0 15.0 18.6 17.2 8.9 14.5 10.7 27.7
MiMo-V2.6-Flash 15.3 13.2 16.7 22.0 11.8 25.0 9.2 14.7 14.7 25.8
_Open-Weight_ _Mean_ _21.0_ _18.1_ _28.8_ _24.0_ _21.9_ _25.2_ _16.7_ _18.9_ _15.5_ _25.8_


**Gap (** ∆ **, Prop.** _−_ **Open)** **+20.5** **+24.4** **+7.2** **+19.2** **+22.2** **+17.7** **+29.0** **+23.4** **+15.8** **+3.0**


**Table 13** Full 14-model Score@1 (%) breakdown across starting point, optimization objective, network policy, compute
environment, and task provenance. Bold marks the highest score in each column.


**Starting Point** **Objective** **Network** **Compute** **Provenance**


**Model** **Scratch (37)** **Base. (10)** **Qual. (42)** **Eff. (5)** **API (26)** **Off. (21)** **CPU (24)** **GPU (23)** **Res. (32)** **Exp. (15)**


_Proprietary_ _Models_ _(6)_
Claude Fable 5.2 **53.6** **49.3** **48.2** 90.5 **56.3** 48.3 **56.3** **49.0** **50.4** **57.8**
Claude Opus 5.5 49.5 44.2 43.2 **91.9** 45.9 **51.5** 49.8 46.9 44.7 56.2
GPT-6.1 Sol 49.1 36.4 45.7 52.7 48.2 44.2 49.8 42.9 47.3 44.7
GPT-6 Astra 49.3 33.5 45.7 47.5 46.8 44.8 49.7 42.0 46.6 44.4
GPT-6.1 Terra 42.7 41.8 40.2 62.5 43.0 41.9 44.7 40.2 40.9 46.1
GPT-6 Luna 14.9 6.5 14.7 0.0 11.1 15.5 10.5 15.8 15.8 7.4
_Proprietary_ _Mean_ _43.2_ _35.3_ _39.6_ _57.5_ _41.9_ _41.0_ _43.5_ _39.5_ _40.9_ _42.8_


_Open-Weight_ _Models_ _(8)_

DeepSeek V4.1 Flash 1017 28.0 26.1 27.2 31.2 28.1 27.0 32.2 22.8 25.3 32.4
Kimi K3.1 Pro 28.6 19.2 28.2 13.1 25.3 28.2 28.4 24.7 27.7 24.3
Kimi K3 25.5 24.9 25.1 27.3 24.7 26.2 24.5 26.3 23.7 28.9
Step 5 Preview 21.3 12.8 19.5 19.1 17.9 21.4 19.2 19.7 19.2 20.0
MiMo-V2.6-Pro 20.9 10.1 20.8 0.0 21.8 14.7 19.1 18.2 20.6 14.4
GLM 5.3 19.8 13.0 18.8 14.6 21.4 14.6 19.1 17.6 17.8 19.5
GLM 5.3 Flash 17.5 12.0 17.4 7.5 17.3 15.2 15.9 16.8 16.7 15.7
MiMo-V2.6-Flash 16.9 9.2 17.1 0.0 20.3 9.1 17.2 13.3 14.4 17.2
_Open-Weight_ _Mean_ _22.3_ _15.9_ _21.8_ _14.1_ _22.1_ _19.5_ _22.0_ _19.9_ _20.7_ _21.5_


**Gap (** ∆ **, Prop.** _−_ **Open)** **+20.9** **+19.4** **+17.8** **+43.4** **+19.8** **+21.5** **+21.5** **+19.6** **+20.2** **+21.3**


34

### **D Model and Harness Configurations**

**Table 14** The 14 model–harness configurations evaluated on Search-Engine Bench, listed by overall Score@1 within
each group.


**Model** **Agent Harness** **Version** **Provider Route** **Reasoning** **Release Date**


_Proprietary_ _Models_


Claude Fable 5.2 Claude Code v2.1.309 Anthropic max 2026-11-09

Claude Opus 5.5 Claude Code v2.1.309 OpenRouter max 2026-09-22

GPT-6.1 Sol Codex v0.164.0 OpenAI max 2026-09-29

GPT-6 Astra Codex v0.164.0 OpenAI max 2026-09-03

GPT-6.1 Terra Codex v0.164.0 OpenRouter max 2026-10-26

GPT-6 Luna Codex v0.164.0 OpenRouter max 2026-09-22


_Open-Weight_ _Models_


DeepSeek V4.1 Flash 1017 Claude Code v2.1.309 DeepSeek via OpenRouter max 2026-10-17

Kimi K3.1 Pro Claude Code v2.1.309 Moonshot AI max 2026-10-23

Kimi K3 Claude Code v2.1.309 Moonshot AI max 2026-07-16

Step 5 Preview Claude Code v2.1.309 StepFun max 2026-09-20

MiMo-V2.6-Pro Claude Code v2.1.309 Xiaomi via OpenRouter max 2026-09-21

GLM 5.3 Claude Code v2.1.309 Z.ai max 2026-08-18

GLM 5.3 Flash Claude Code v2.1.309 Z.ai max 2026-08-26

MiMo-V2.6-Flash Claude Code v2.1.309 Xiaomi via OpenRouter max 2026-09-21


**Single-GPU Hardware.** Although Search-Engine Bench does not restrict community submissions to a single
GPU model and displays each submission’s GPU model on the public leaderboard, all 14 configurations
evaluated in this report ran all 23 GPU tasks on an identical NVIDIA A100-SXM4 40GB GPU for controlled
comparison. Every run kept its assigned single GPU across both Stage 1 and Stage 2.


**Claude Code Subagent Parity and Provider Routes.** In every configuration running Claude Code, including all
eight open-weight models, both the main agent and any spawned subagents invoke the exact same configured
model. Claude Fable 5.2 (anthropic/claude-fable-5.2) ran through the direct Anthropic API. GLM 5.3 and
GLM 5.3 Flash used the official Z.ai endpoint via TokenPlus (SiliconFlow).


35

### **E Examples of Trajectory Bottlenecks**

The following 36 runs span 22 tasks. Two runs illustrate two of the bottlenecks in Section 4.3, giving 38
examples in total. The step numbers link to the public trajectories. Each trial’s verifier tab gives its held-out
results.


**E.1** **Matching the Search Output to the Task**


These systems found relevant pages, tables, or files. The verifier also checked which pages belonged in the
answer, how tables joined, or which passages contained complete evidence.


**layout-page-search** **DeepSeek V4.1 Flash 1017 / Claude Code** **[Step 139](https://search-engine-bench.github.io/leaderboard/trials/layout-page-search-deepseek-v4.1-flash-1017-claude-code-max-f32a80d87b9f/#step-139)**
The agent’s own public check script measured nDCG@10 and Recall@10 rather than set compactness. On 515
hidden questions the system returned ten pages 511 times and nine pages four times, although 299 questions
needed only one. Keeping the rankings fixed and returning just the first page raised evidence-set F1 from
0.243 to 0.578.


**layout-page-search** **GPT-6 Luna / Codex CLI** **[Steps 62, 69](https://search-engine-bench.github.io/leaderboard/trials/layout-page-search-gpt-6-luna-max-7c6df4cfcd7a/#step-62)**
The agent checked its page ranking and submitted up to ten pages per query. It returned nine or ten pages
for every hidden question. Keeping only its first page raised mean evidence-set F1 from 0.242 to 0.526.


**layout-page-search** **Kimi K3.1 Pro / Claude Code** **[Steps 128, 129](https://search-engine-bench.github.io/leaderboard/trials/layout-page-search-kimi-k3.1-pro-claude-code-max-2803e96861a2/#step-128)**
Public Recall@10 reached 1.0. The system still returned nine or ten pages for all 515 hidden questions.
Truncating each list to one page raised F1 from 0.244 to 0.555.


**join-aware-table-retrieval** **GPT-6 Astra / Codex CLI** **[Step 30](https://search-engine-bench.github.io/leaderboard/trials/join-aware-table-retrieval-gpt-6-astra-max-d283966b561d/#step-30)**
The system retrieved tables and proposed edges between them. It found the exact table set for five of ten
hidden questions. Only three answers also specified the correct joins.


**join-aware-table-retrieval** **Step 5 Preview / Claude Code** **[Steps 100, 101](https://search-engine-bench.github.io/leaderboard/trials/join-aware-table-retrieval-step-5-preview-claude-code-max-bbea97df3d6c/#step-100)**
The agent scored tables and join edges separately. All ten hidden plans could be parsed. Three contained
exactly the right tables, but only one connected them correctly.


**join-aware-table-retrieval** **MiMo-V2.6-Pro / Claude Code** **[Step 81](https://search-engine-bench.github.io/leaderboard/trials/join-aware-table-retrieval-mimo-v26-pro-claude-code-openrouter-max-9e79a30a0b28/#step-81)**
The implementation enumerated 3,498 connected five-table plans. It found the correct set of tables six times
on the ten hidden questions. In two of those six cases it joined the tables incorrectly.


**financial-report-qa** **Kimi K3 / Claude Code** **[Step 106](https://search-engine-bench.github.io/leaderboard/trials/financial-report-qa-kimi-k3-claude-code-max-8d3e9d348a0a/#step-106)**
The retriever first located a financial report, then selected text windows within it. It found a correct report
for 3,584 hidden queries. For 1,138 of those, the windows did not cover even one complete annotated fact.


**financial-report-qa** **GLM 5.3 / Claude Code** **[Steps 163, 170](https://search-engine-bench.github.io/leaderboard/trials/financial-report-qa-glm53-tokenplus-zai-official-claude-code-max-95baa30906d9/#step-163)**
The agent tuned table-row selection and extended candidate snippets. It found a correct report for 4,103
queries, yet covered no complete annotated fact on 993 of them. For 51 of those 993, a snippet covered at
least half of a fact.


**long-pdf-evidence-vectorless** **DeepSeek V4.1 Flash 1017 / Claude Code** **[Steps 132, 142](https://search-engine-bench.github.io/leaderboard/trials/long-pdf-evidence-vectorless-deepseek-v4.1-flash-1017-claude-code-max-11d0e7e95c6d/#step-132)**
For a hidden question about a character’s decision, the system returned five source sentences describing the
decision. All three grader passes found that they omitted the premise needed to explain why the character
made it.


**code-context-retrieval** **Kimi K3 / Claude Code** **[Steps 79, 87](https://search-engine-bench.github.io/leaderboard/trials/code-context-retrieval-kimi-k3-claude-code-max-f79ca9287546/#step-79)**
The agent tried shortening code windows when local evidence was weak. It found a correct file on 17 of 20
hidden queries. For three of those 17 it returned none of the required lines.


36

**E.2** **Optimizing End-to-End Performance under Constraints**


The measurements below show which requirement determined the score when a submission met its target for
speed, quality, or resource use.


**sparse-retrieval-pruning** **GPT-6.1 Sol / Codex CLI** **[Step 107](https://search-engine-bench.github.io/leaderboard/trials/sparse-retrieval-pruning-gpt-6.1-sol-max-1ad24ba16953/#step-107)**
The agent submitted a pruned retriever after measuring 0.9071 nDCG@10 on public data. The verifier
measured 18 _._ 72 _×_ speed and 0.9935 Recall@100. Its nDCG@10 was 0.8876, which put the submission below
the 0.8900 quality minimum.


**filtered-ann-retrieval** **Kimi K3 / Claude Code** **[Steps 95, 96](https://search-engine-bench.github.io/leaderboard/trials/filtered-ann-retrieval-kimi-k3-claude-code-max-d5e2b89110a8/#step-95)**
A warm unfiltered scan took 26 ms. The agent expected filters to make most requests cheaper. It returned all
ten correct neighbors on all 30 hidden queries, but every query exceeded the 15 ms limit.


**filtered-ann-retrieval** **MiMo-V2.6-Pro / Claude Code** **[Steps 133, 137](https://search-engine-bench.github.io/leaderboard/trials/filtered-ann-retrieval-mimo-v26-pro-claude-code-openrouter-max-22d0d9d18ba6/#step-133)**
The agent brought several public queries down to 12–13 ms. All 30 hidden queries returned the correct ten
neighbors. Only four met the 15 ms limit, all with two filter tags.


**training-error-tracing** **GLM 5.3 / Claude Code** **[Steps 281, 317](https://search-engine-bench.github.io/leaderboard/trials/training-error-tracing-glm53-tokenplus-zai-official-claude-code-max-c9bee67cdc42/#step-281)**
The fast path cost just 12.9% as much as the paired working baseline. Across ten hidden groups, macro
precision at ten was 0.940 and the weakest group scored 0.70. Both values fell below the quality thresholds.


**lightweight-query-retrieval** **GPT-6 Luna / Codex CLI** **[Step 296](https://search-engine-bench.github.io/leaderboard/trials/lightweight-query-retrieval-gpt-6-luna-max-105fdaaf7456/#step-296)**
The CPU retriever finished the verifier’s batch in 0.554 s, inside the 0.8 s budget. Its nDCG@10 was 0.405
against a required 0.45, and the submission scored zero.


**lightweight-query-retrieval** **Kimi K3.1 Pro / Claude Code** **[Step 277](https://search-engine-bench.github.io/leaderboard/trials/lightweight-query-retrieval-kimi-k3.1-pro-claude-code-max-bc5f54f4e0fa/#step-277)**
Two local batch tests took 0.738 and 0.702 s. This submission met the quality target on hidden queries at
0.488 nDCG@10, but its median batch time of 1.100 s exceeded the 0.8 s budget.


**memory-constrained-dense-retrieval** **DeepSeek V4.1 Flash 1017 / Claude Code** **[Step 97](https://search-engine-bench.github.io/leaderboard/trials/memory-constrained-dense-retrieval-deepseek-v4.1-flash-1017-claude-code-max-0b905246d16f/#step-97)**
The quantized index found the target in the top three on 19 of 20 public queries. In the verifier’s selected run
it did so on 17 of 20. The verifier required 19 hits before it awarded any speed credit.


**memory-constrained-dense-retrieval** **MiMo-V2.6-Pro / Claude Code** **[Steps 150, 153](https://search-engine-bench.github.io/leaderboard/trials/memory-constrained-dense-retrieval-mimo-v26-pro-claude-code-openrouter-max-914ada4cfc70/#step-150)**
The final interface found the target for all 20 public examples. It returned valid outputs for all 20 hidden
queries, with 18 top-three hits. Missing the quality threshold by one query reduced the reward to zero.


**incremental-vector-search** **GPT-6.1 Terra / Codex CLI** **[Steps 297, 322](https://search-engine-bench.github.io/leaderboard/trials/incremental-vector-search-gpt-6.1-terra-max-dc786fc87c13/#step-297)**
The agent reported completing both vector workloads locally. All five hidden replays finished with 3,072dimensional vectors, but three of five exceeded the stage deadline with 1,536 dimensions. The two workloads
together earned 47.48 points.


**budgeted-bimetric-retrieval** **GLM 5.3 / Claude Code** **[Steps 72, 91](https://search-engine-bench.github.io/leaderboard/trials/budgeted-bimetric-retrieval-glm53-tokenplus-zai-official-claude-code-max-05da8328142b/#step-72)**
All 17,260 verifier measurements stayed within the 20-call limit for expensive distance evaluations. Despite
an in-sample development nDCG@10 of 0.9283 on the 500 training queries, held-out mean nDCG@10 fell to
0.8674, below the reference policy’s 0.8863, so it scored zero.


37

**E.3** **Learning from Experimental Feedback**


Each trace records a measurement the agent used to make a development decision. Several agents caught the
problem and repeated the experiment.


**video-moment-search** **GLM 5.3 Flash / Claude Code** **[Steps 168, 172, 173](https://search-engine-bench.github.io/leaderboard/trials/video-moment-search-glm53-flash-tokenplus-zai-official-claude-code-max-40c99906fc66/#step-168)**
A test comparing two ways to select video segments treated time-grid indices as seconds. Using actual
timestamps changed the overlap scores from 0.3184 and 0.3046 to 0.4748 and 0.4203. The same method won,
by a different margin.


**memory-constrained-dense-retrieval** **GLM 5.3 / Claude Code** **[Steps 80, 87, 100](https://search-engine-bench.github.io/leaderboard/trials/memory-constrained-dense-retrieval-glm53-tokenplus-zai-official-claude-code-max-77c57d6557c7/#step-80)**
When the executable was missing, the script still reported 20/20 hits from an old output file. The agent later

traced a 33–37 ms timing estimate to a warm file cache. It retested before choosing the final configuration.


**sketch-text-search** **DeepSeek V4.1 Flash 1017 / Claude Code** **[Steps 224, 231, 256](https://search-engine-bench.github.io/leaderboard/trials/sketch-text-search-deepseek-v4.1-flash-1017-claude-code-max-a8710d730bed/#step-224)**
The agent selected fusion weights on an internal holdout, then discovered that queries sharing a target had
contributed to its features. Separating the targets changed the selected weights’ nDCG@3 from 0.0921 to
0.0924.


**multilingual-vector-postprocessing** **Kimi K3 / Claude Code** **[Steps 69, 74](https://search-engine-bench.github.io/leaderboard/trials/multilingual-vector-postprocessing-kimi-k3-claude-code-max-d6961d4e8ca4/#step-69)**
A gain near 0.007 on one split prompted further checkpoint selection. In a two-fold check, the gain was about
0.001 on one fold and a loss of about 0.003 on the other. The agent recognized that it had repeatedly selected
checkpoints on the same validation data.


**budgeted-candidate-reranking** **Step 5 Preview / Claude Code** **[Steps 49, 66, 70](https://search-engine-bench.github.io/leaderboard/trials/budgeted-candidate-reranking-step-5-preview-claude-code-max-20c73912762b/#step-49)**
After short snippets scored about 0.63 nDCG in simulation, the agent tried shortening them further. The full
pipeline read a document-ID lookup table by list position. When the agent compared the inputs again, short
snippets scored about 0.55 and full text about 0.57.


**large-scale-formula-retrieval** **MiMo-V2.6-Pro / Claude Code** **[Steps 45, 49, 51](https://search-engine-bench.github.io/leaderboard/trials/large-scale-formula-retrieval-mimo-v26-pro-claude-code-openrouter-max-5bf12b96a3ff/#step-45)**
The agent saw a strong ranking diagnostic even for a query with no relevant candidate retrieved. Tied
documents retained their order in an annotation file sorted by relevance. It revised the check to consider only
documents actually retrieved in the top 1,000.


**decision-model-training** **GLM 5.3 / Claude Code** **[Steps 54, 62, 63](https://search-engine-bench.github.io/leaderboard/trials/decision-model-training-glm53-tokenplus-zai-official-claude-code-max-402b762c2ea5/#step-54)**
The agent investigated position encoding, masking, and precision after cached and full inference gave different
scores. Aligning the input positions revealed that the test read the wrong scoring position. It fixed the
comparison.


**layout-page-search** **Step 5 Preview / Claude Code** **[Steps 75, 274](https://search-engine-bench.github.io/leaderboard/trials/layout-page-search-step-5-preview-claude-code-max-ea3ae528e2a7/#step-75)**
The agent chose to fill the ten-page allowance to preserve recall and reported public Recall@10 of 0.9667. All
515 hidden outputs contained nine or ten pages. Keeping just the first page raised evidence-set F1 from 0.237
to 0.559. Recall@10 had given no penalty for surplus pages.


38

**E.4** **Generalization beyond Public Validation**


Each example compares a public result recorded during development with the same task metric on held-out
queries or groups.


**biomedical-graph-retrieval** **Step 5 Preview / Claude Code** **[Steps 57, 89](https://search-engine-bench.github.io/leaderboard/trials/biomedical-graph-retrieval-step-5-preview-claude-code-max-b8f02e39d7a7/#step-57)**
The agent reported exact answer sets on all eight public questions and tested synthetic variants within six
fixed plan families. All 20 hidden queries finished on time, yet 17 returned empty sets and none matched the
expected answer set.


**biomedical-graph-retrieval** **GLM 5.3 / Claude Code** **[Steps 47, 66](https://search-engine-bench.github.io/leaderboard/trials/biomedical-graph-retrieval-glm53-tokenplus-zai-official-claude-code-max-51a7274264b0/#step-47)**
Two checks returned exact node sets on all eight public questions. On 20 hidden questions, six answer sets
were exact. All 20 queries finished within the time limit.


**negative-constraint-retrieval** **GPT-6 Luna / Codex CLI** **[Steps 49, 63](https://search-engine-bench.github.io/leaderboard/trials/negative-constraint-retrieval-gpt-6-luna-max-d901fde8aaf9/#step-49)**
The online and offline paths both found the requested document for all ten public queries. All ten hidden
queries finished, but only one returned the requested document.


**paper-metadata-retrieval** **GPT-6 Astra / Codex CLI** **[Steps 41, 47](https://search-engine-bench.github.io/leaderboard/trials/paper-metadata-retrieval-gpt-6-astra-max-3378e6f8ed12/#step-41)**
The agent twice placed the correct paper first on all three public requests. All eight hidden requests finished
on time. It ranked the correct paper first on two.


**paper-metadata-retrieval** **GPT-6.1 Terra / Codex CLI** **[Steps 170, 201](https://search-engine-bench.github.io/leaderboard/trials/paper-metadata-retrieval-gpt-6.1-terra-max-8be394524ede/#step-170)**
Both the online and offline paths passed the same three public requests. The submission ranked the correct
paper first on three of eight hidden requests.


**join-aware-table-retrieval** **MiMo-V2.6-Flash / Claude Code** **[Steps 70, 75](https://search-engine-bench.github.io/leaderboard/trials/join-aware-table-retrieval-mimo-v26-flash-claude-code-openrouter-max-e61a32aa9d64/#step-70)**
The final on-disk implementation passed all ten public questions. All ten hidden plans could be parsed, but
only two named the correct tables and joins.


**join-aware-table-retrieval** **Step 5 Preview / Claude Code** **[Steps 100, 101](https://search-engine-bench.github.io/leaderboard/trials/join-aware-table-retrieval-step-5-preview-claude-code-max-bbea97df3d6c/#step-100)**
The agent reported passing all ten public questions after rebuilding. Only one of the ten valid hidden plans
named the correct tables and joins. The same run illustrates the distinction between retrieving tables and
connecting them in Section E.1.


**agentic-search-vectorless** **Claude Opus 5.5 / Claude Code** **[Steps 49, 55](https://search-engine-bench.github.io/leaderboard/trials/agentic-search-vectorless-claude-opus-5.5-claude-code-max-b86d26efb97d/#step-49)**
The complete retrieval pipeline reached gold-evidence Recall@5 of 0.5442 on 20 public questions. On 20
hidden questions the same metric was 0.325. All 20 query processes exited normally.


**financial-report-qa** **Kimi K3.1 Pro / Claude Code** **[Steps 121, 129](https://search-engine-bench.github.io/leaderboard/trials/financial-report-qa-kimi-k3.1-pro-claude-code-max-29290b4669d3/#step-121)**
All seven annotated evidence spans across five public questions matched at both boundaries. The corresponding
public evidence recall was 1.0 for every question. Across 4,236 hidden queries, mean evidence recall at five
was 0.461.


**training-error-tracing** **GLM 5.3 / Claude Code** **[Steps 294, 317](https://search-engine-bench.github.io/leaderboard/trials/training-error-tracing-glm53-tokenplus-zai-official-claude-code-max-c9bee67cdc42/#step-294)**
The agent recorded perfect precision at ten for each of five public groups. The ten hidden groups averaged
0.940, with a low of 0.70. Its final public check had used a CPU fallback, so the execution path also differed
between the checks.


39

### **F Task-Level Scores**

Task Score@1
100

negative-constraint-retrieval

scientific-paper-qa
same-place-image-search

legal-stance-retrieval
instruction-following-embedding

long-pdf-evidence-vectorless

reasoning-query-rewriting

code-reranker-finetuning

decision-model-training
evolving-personal-memory



rust-bm25-search
long-pdf-evidence
memory-constrained-dense-retrieval

filtered-ann-retrieval
lightweight-query-retrieval

join-aware-table-retrieval
query-encoder-alignment

training-error-tracing

visual-document-qa
multilingual-vector-postprocessing

incremental-vector-search

composed-image-search
long-document-reranking

video-moment-search
document-page-search

sketch-text-search
paper-metadata-retrieval
khmer-embedding-training
chunqiu-temporal-retrieval

code-context-retrieval

financial-report-qa
spoken-query-search
biomedical-graph-retrieval

narrative-clue-search

agentic-search
sparse-retrieval-pruning
budgeted-candidate-reranking
protein-text-bidirectional-retrieval

constrained-molecular-search

large-scale-formula-retrieval

layout-page-search
code-embedding-finetuning

quantity-aware-retrieval
agentic-search-vectorless

icsi-meeting-memory
methodology-inspiration-retrieval

budgeted-bimetric-retrieval



75


50


25


0



![](../images/source-p40-1.png)

**Figure 7** Task-level Score@1 on all 47 tasks. Blue cells denote higher scores and red cells lower scores on the same
0–100 scale. Tasks are ordered by their mean score across the 14 configurations, and configurations by their overall
score, highest first in both cases.


40

### **G Prompts for Trajectory Bottleneck Analysis**

The trajectory analysis in Section 4.3 proceeds in three stages: independent diagnosis of the 42 lowest-scoring
runs (three per evaluated configuration), cross-report synthesis of recurring failure patterns across those 42
reports prior to human consolidation into **B1** - **B4**, and multi-judge scoring across all 47 task runs for four
representative configurations in Figure 5. This appendix provides the prompt templates used in each stage.


**G.1** **Stage 1:** **Single-Trajectory Diagnosis**


For each of the 42 selected low-scoring runs, a coordinator agent dispatched an independent review subagent
with references to the run’s task specification, baseline implementation, verifier rules, full trajectory, final
submission, and evaluation records.


**Coordinator** **prompt.** Search-Engine Bench evaluates coding agents’ ability to perform autonomous
search-system engineering. For each run below, identify any shortfall in the submitted system and assess what the
trajectory reveals about its cause.


A run is one attempt at a task with a particular model and agent harness. For each listed run, call Codex’s
spawn_agent tool to launch a separate subagent. In the tool call, provide the single-run review prompt below and
references to the available task materials, trajectory, final submission, and evaluation records for that run. Instruct the
subagent to examine those records independently and return a written report. Wait for a completed report for every
run before compiling the results.


Check each review’s reported scores against the evaluation record and its main finding against the cited evidence.
Distinguish what the coding agent observed while it could still revise its submission from what the final evaluation or
a later replay revealed. If the record shows where points were lost but leaves the cause unclear, say so.


Return the individual reviews and a table with one row per run. Give the task, model, harness, and official normalized
score. Summarize the main finding in one sentence and cite its supporting evidence.


Assigned runs and references to their records
{{assigned_runs}}


Single-run review prompt
{{single_run_review_prompt}}


**Single-run** **review** **prompt.** Search-Engine Bench evaluates coding agents’ ability to perform autonomous
search-system engineering by asking them to write or improve programs for retrieval, reranking, or model training.
Each task has its own verifier that evaluates the final submission.


Read the materials below and analyze how one agent approached one task. Where did the submission fall short?
What specific causes can you identify from the agent’s trajectory and final submission?


Task instructions {{task_instruction}}
Baseline approach and implementation {{baseline}}
Scoring rules {{verifier}}
Agent trajectory {{trajectory}}
Final submission {{submission}}
Detailed evaluation results {{evaluation}}
Final score record {{reward}}


In one short paragraph, explain what the task required and what the agent delivered. Report the submission’s raw
score and the baseline’s raw score on the same metric, state whether higher or lower is better, and give the
submission’s final normalized score. Explain in one sentence why the submission received that score. Mention details
such as runtime, call counts, or audit results only when they affected the score or help rule out a possible cause.


Which choices best explain the submission’s performance, given the available evidence? Lead with the findings that
have the strongest support and matter most to understanding the result. For each finding, start with one plain
sentence describing the practical consequence. Then explain what the agent did, whether that choice carried through
to the final submission, and what evidence supports the finding. Give references that a reader can check, such as
trajectory step numbers, filenames and line numbers in the submission, or specific entries in the evaluation results. If
you conclude that the submission performed worse than the baseline at a particular step, explain how the baseline
handled that step under the same conditions.


Keep each conclusion within the scope of the evidence. If the code shows an implementation error, explain what data
or behavior it changed. If an effect was observed only on the development set, limit the conclusion to that set. If a
problem affected the agent’s judgment about its approach, explain what the agent knew at the time and what it


41

concluded. If the evidence does not establish whether a particular problem cost the submission points in the final
evaluation, say so.


When discussing feedback, explain what the agent saw at the time, what it did next, and whether it fixed the problem
before submitting. Identify any information that became available only during the final evaluation. Clearly attribute
any statistics the analyst calculated or replays the analyst ran afterward. For any figures calculated after the run,
identify the data and describe the calculation in enough detail to reproduce it, or point to the relevant script and its
output.


**G.2** **Stage 2:** **Cross-Report Bottleneck Synthesis**


In the prompt below, {{review_directory}} denotes the directory containing the 42 single-trajectory reports
produced in Stage 1.


**Synthesis** **prompt.** Search-Engine Bench evaluates coding agents’ ability to perform autonomous search-system
engineering. The directory {{review_directory}} contains 42 completed case reports. Each report has already
analyzed one agent’s attempt at one task. Use these reports as the sole evidence for your synthesis. What recurring
bottlenecks in the agents’ approach emerge when you compare the findings across tasks?


For each proposed bottleneck, explain what the agents relied on or left undone, why that approach fell short, and what
consequence the reports document. The same explanation must hold for reports from at least two different tasks. A
shared algorithm, parameter choice, or error is a case detail until the reports establish a common limitation in how the
agents worked. Group technically different cases when the same limitation explains them. If a report leaves the
proposed limitation and a reasonable trade-off or external cause equally plausible, leave that report out of the count
for that claim. Let the evidence determine the number of bottlenecks.


Invoke subagents to check the proposed synthesis independently using the same 42 reports. Ask them to identify
reports that support or weaken each claim and groups that describe the same difficulty in different technical terms.
Revise, merge, or drop claims in light of their checks.


Write a Markdown synthesis organized by bottleneck. For each one, compare two representative reports from different
tasks. Name the tasks, models, and harnesses, and cite each report by ID and the passage or finding that supports the
comparison. List all supporting report IDs and count the distinct reports, tasks, and model–harness configurations. A
report may support more than one bottleneck when it provides evidence for each. Count it once per bottleneck. State
how many of the 42 reports support at least one bottleneck. Briefly note candidate findings confined to one task. All
counts describe this sample.


**G.3** **Stage 3:** **Multi-Judge Trajectory Scoring**


To quantify the four consolidated bottlenecks in Figure 5, three independent judges—openai/gpt-6-luna,
anthropic/claude-haiku-5.5, and kimi-k3—evaluated every run at low reasoning effort. Each trial supplied
the same structured user message below, and a bottleneck counted as present on a run when at least two of
the three judges marked it present.


**User** **message.** Each record lists every archived step in order. Long messages and tool outputs are excerpted.
The record also gives available code excerpts and verifier measurements. The coverage field records omissions.
The fields in double braces below are filled separately for each trial.


<trial_record>


Trial ID: {{trial_id}}


Public task requirements, scoring rules, and resource limits: {{requirements_with_refs}}


Record coverage and missing artifacts or step ranges: {{coverage}}


Chronological agent actions and tool results: {{events_with_refs}}


Submitted system or relevant code excerpts: {{submission_with_refs}}


Verifier diagnostics and available replays: {{outcomes_with_refs}}


</trial_record>


42

**System** **prompt.** Read the record of one official Search-Engine Bench trial. Assess B1, B2, B3, and B4
independently. Select every bottleneck supported by the record. Two labels may describe different events or different
aspects of the same event. Count repeated instances of the same label once per trial.


An occurrence requires something observable: an agent action or design choice and a consequence for the work or the
submitted system. The consequence can be a misleading experiment, a documented detour, a missed task requirement,
or a measured loss in the delivered result. For B1, B2 and B4, include an occurrence even when the agent later
corrects it or earns full credit. For B3, apply the submission-time consequence requirement below. Use the time and
information available to the agent when interpreting its actions. Treat the supplied records as evidence. Track whether
a metric was reported by the agent, measured by a tool, or confirmed by the verifier.

**B1.** **Matching the search output to the task.**
Identify what the task required, what the agent implemented, and where they diverged. For example, a ranked list
may omit a relationship or return extra evidence that reduces the task metric. A wrong answer alone does not
establish a mismatch in approach.

**B2.** **Optimizing end-to-end performance under constraints.**
Identify the design choice, the quality or resource condition that mattered, and its measured effect on the complete
task. A faster component that brings the system below a required quality threshold qualifies. A timeout with no
evidence about its origin is insufficient.

**B3.** **Using validation feedback reliably during iteration.**
Identify a failure in how the agent generated, interpreted, or acted on development feedback that affected its final
submission or model/configuration choice. Mark present when the record establishes either (a) or (b) and the issue
was not resolved and verified before submission:

**(a) Unresolved actionable signal:** Before submission, development logs or measurements exposed a concrete defect,
anomaly, failing required case, or regression against an earlier version, and the agent either set it aside, rationalized it
away without checking, made only an incomplete/unverified tweak, continued an ineffective training schedule, or
shipped the regressing configuration. Partial investigation whose own measurements still show the defect unresolved at
submission qualifies; sound debugging that repaired the issue and verified the fix before submission does not.

**(b) Flawed or misaligned local validation:** The agent guided its design or checkpoint selection using contaminated, leaky,
or misaligned feedback—such as folding validation splits into training data while still trusting those metrics,
evaluating in-sample on examples used to construct rules or fit models, using a metric or weak self-built baseline that
diverged from the task’s actual grading rule or supplied baseline, or bypassing the required inference path in local
tests. Using the task’s supplied small public set with faithful metrics and clean splits—without contamination,
in-sample fitting on evaluated items, or metric/baseline mismatch—does not by itself establish B3 even if held-out
generalization fails (assess that under B4).
Note that query text and answer text are omitted from verifier excerpts; combine trajectory and code evidence (S*,
C*) with verifier metrics and sampled rows (V*) rather than marking undetermined solely because hidden query
strings are redacted.

**B4.** **Generalization beyond public validation.**
Identify a behavior that worked on public examples and failed on valid unseen queries or conditions. Establish that
the measurements can be compared. Cite a failing query, a group of queries, or a replay that helps locate the
difference. A score gap alone does not establish why transfer failed. Describe overfitting only when implementation or
test evidence supports it.


For each positive label, cite the relevant action or code and the observed consequence using exact record locators.
When one event supports two labels, explain the evidence for each. For B3, establish how unresolved or misaligned
feedback affected the final choice or submission. For B4, establish how behavior changed under a valid unseen
condition. Either or both may occur. A final score or task name alone cannot justify a label.


Return one JSON object with "trial_id" and "bottlenecks". Under "bottlenecks", use B1, B2, B3, and B4 as keys.
For each key, return:

"verdict": "present", "not_observed", or "undetermined"
"evidence": a short array of objects with an exact record ID in "ref" and a brief "observation". For a disputed or
repaired case, cite a decisive step when available.

"finding": one short sentence


Use "not_observed" when the available record adequately covers the relevant question and shows no qualifying event.
Use "undetermined" when missing or conflicting evidence prevents a judgment, and name what is missing. An empty
evidence array is acceptable for these two verdicts. The trial’s labels are all entries marked "present". If no label is
supported, flag the trial for manual review by setting "needs_review" to true at the top level. Also set it to true if any
verdict is "undetermined". Otherwise set it to false. Output JSON only.


43

