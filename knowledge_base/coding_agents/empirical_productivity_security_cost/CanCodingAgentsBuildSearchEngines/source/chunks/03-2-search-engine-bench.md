# **2 Search-Engine Bench**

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
