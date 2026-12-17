> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 2 Search-Engine Bench
**In one sentence:** Search-Engine Bench evaluates autonomous search-system engineering through 47 containerized tasks that leave system design open while holding corpora, resource limits, and held-out evaluation fixed.

> "leave system design open while holding corpora, resource limits, and held-out evaluation fixed."

## Key points
- Search-Engine Bench contains 47 verified containerized tasks spanning core search pipelines, backbone model training, and retrieval-augmented generation across heterogeneous data types and compute environments.
- Each task is built on the Harbor framework as an outcome-driven problem exposing four agent-facing components: a requirement, an initial workspace, a pinned stack, and budgets and integrity rules, paired with a private held-out evaluation objective and an expected executable deliverable.
- Tasks pass a three-stage pipeline of candidate sourcing and expert curation, task implementation and packaging, and pilot trials and iterative refinement, with defects repaired without lowering intended difficulty.
- The 47 tasks divide by search-stack stage into 31 Core Search Pipeline, 8 Model Training, and 8 Retrieval-Augmented Generation tasks.
- The benchmark spans six data types, including unstructured text, long documents, multimodal data, structured data, source code, and raw embedding vectors, with domains such as biomedicine, law, and finance and multilingual retrieval such as Khmer and Classical Chinese.
- Across the 47 tasks, 37 require building a system from scratch and 10 start from a working baseline, while 42 optimize search quality under fixed resource limits and 5 adopt quality-gated efficiency objectives.
- Evaluation uses two-stage isolated execution and gated scoring, Score@1_i = I[valid_i] · I[compliant_i] · g_i, with LLM-judged items averaged over three independent judgments and latency-sensitive tasks taking the median of five timing runs.

---
## 2.1 Task Construction

Each Search-Engine Bench task is built on the Harbor framework (Merrill et al., 2026) as a containerized, outcome-driven engineering problem that specifies target objectives and constraints while leaving implementation choices open.

A task package exposes four agent-facing components:

1. a *requirement* specifying the search need and target interface,
2. an *initial workspace* containing the corpus, public validation split, and optional working baseline,
3. a *pinned stack* of libraries, local model weights, and optional gateway APIs, and
4. *budgets and integrity rules* covering development budgets, runtime limits, and prohibited shortcuts.

Alongside these public inputs, each task pairs a private held-out evaluation objective with an expected executable deliverable, such as a standalone search program, an optimized pipeline component, or a trained model. Figure 2 provides an overview of Search-Engine Bench across its task construction pipeline (Section 2.1), benchmark composition (Section 2.2), and evaluation protocol (Section 2.3).

### Candidate Sourcing and Expert Curation

Candidate problems are drafted from two complementary sources: 1) production search workflows and 2) recent top-tier research papers. Task authors design experience-driven problems around recurring bottlenecks in practical search systems. For research-inspired problems, frontier AI agents extract core search requirements from published papers and frame them as open-ended engineering tasks without prescribing each paper's method.

Each problem draft specifies the task requirements, data sources, resource constraints, and scoring criteria. Three domain reviewers among the authors independently evaluate every candidate and retain a problem only if it:

- reflects a realistic search-system need,
- admits objective and isolated held-out scoring, and
- offers clear optimization headroom.

Candidates targeting the same underlying technical bottleneck are deduplicated.

### Task Implementation and Packaging

For each accepted candidate, task authors expand the draft into a structured specification defining its input–output interfaces, resource limits, scoring logic, and integrity rules. To mirror realistic developer workflows, this specification is rewritten into a natural-language user request, while the Harbor container and private verifier are built to enforce the same constraints.

All corpora, dependencies, and model weights are pinned to fixed versions for reproducibility, and held-out queries and labels remain isolated inside the verifier to prevent leakage. Once packaged, task authors validate each verifier against reference, defective, and rule-violating submissions to confirm that the container environment, scoring logic, and compliance checks operate as intended.

### Pilot Trials and Iterative Refinement

Each validated package undergoes two rounds of agent-in-the-loop auditing before release. First, a coding agent inspects the prompt, workspace, and verifier for inconsistencies, such as undocumented output formats. Next, end-to-end pilot trials are run with coding agents, and domain experts review the resulting scores and full trajectories to confirm task soundness, solvability, appropriate difficulty, and shortcut resistance.

This review distinguishes genuine agent limitations from task defects, such as ambiguous wording or scoring errors. Identified defects are repaired without lowering the intended difficulty, and any substantive revision triggers a full re-execution of verifier validation and pilot trials so that all audit evidence reflects the final released task.

## 2.2 Benchmark Composition

The initial release of Search-Engine Bench contains 47 verified tasks that are diverse across three dimensions (Figure 2b): 1) search-stack stages, 2) data types, domains, and languages, and 3) task settings and execution environments. The full task list and provenance are provided in Appendix A.

### Search-Stack Stages

| Stage | Tasks | What it examines | Examples |
|---|---|---|---|
| Core Search Pipeline | 31 | How agents design and optimize core indexing, retrieval, and ranking pipelines, balancing retrieval quality against strict latency, memory, and storage limits | `rust-bm25-search`, `filtered-ann-retrieval`, `long-document-reranking` |
| Model Training | 8 | Whether agents can train, adapt, and generalize key search models, covering data construction, training objectives, and checkpoint selection under limited supervision or tight deployment constraints | `instruction-following-embedding`, `code-reranker-finetuning` |
| Retrieval-Augmented Generation | 8 | How agents build and coordinate search pipelines for multi-step evidence retrieval and grounded question answering, under strict action or memory budgets | `agentic-search`, `evolving-personal-memory` |

### Data Types, Domains, and Languages

The benchmark spans six data types: unstructured text, long documents, multimodal data, structured data, source code, and raw embedding vectors. Multimodal tasks involve images, video, speech, and proteins, while structured tasks operate over tables, knowledge graphs, and molecular libraries. Across these collections, corpora cover diverse domains such as biomedicine, law, and finance, with the full domain breakdown provided in Appendix A. The benchmark also includes multilingual and cross-lingual retrieval, such as Khmer and Classical Chinese.

### Task Settings and Execution Environments

| Dimension | Split |
|---|---|
| Starting point | 37 build a system from scratch; 10 start from a working baseline |
| Objective | 42 optimize search quality under fixed resource limits; 5 adopt quality-gated efficiency objectives (Section 2.3) |
| Compute | 24 CPU tasks; 23 single-GPU tasks |
| Network | 21 offline tasks; 26 gateway-restricted API tasks |
| Development budget | 1–6 hour development budgets |
| Runtime memory | 512 MiB–32 GiB runtime memory limits |

Compute and network settings are balanced (Appendix C). Restricting GPU tasks to a single device without mandating a fixed GPU model keeps Search-Engine Bench focused on end-to-end search-system design rather than distributed scaling.

## 2.3 Evaluation Protocol

To measure trade-offs between search quality and deployment constraints fairly while preventing shortcuts, Search-Engine Bench standardizes evaluation across three components (Figure 2c): 1) two-stage isolated execution, 2) task metrics and variance control, and 3) gated scoring and aggregation.

### Two-Stage Execution

Each coding agent attempts every task once across two isolated stages (Section 3.1).

- **Stage 1 (Development):** the agent operates inside a network-restricted container within its development time budget to explore the workspace, build or train candidate solutions, and iterate on local validation. When Stage 1 ends, only the declared deliverable is exported for execution, so submissions must be self-contained or reproducibly built from the supplied inputs. The full agent trajectory is archived separately for auditing.
- **Stage 2 (Verification):** a fresh verifier container rebuilds or loads the deliverable, evaluates it on private held-out queries under strict runtime limits, and audits both the submitted artifacts and the recorded trajectory for rule compliance.

### Task Metrics and Variance Control

Each task *i* defines a held-out metric *g_i ∈ [0, 1]* under one of three scoring regimes (Appendix C):

| Scoring regime | Mechanism |
|---|---|
| Standalone quality | Scores retrieval or answer quality using metrics such as nDCG@10, Accuracy@*k*, or evidence-set F1 |
| Quality-improvement | Rescales performance relative to a provided baseline, frozen backbone, or reference engine into [0, 1], either assigning 0 at or below that reference (normalized gain) or awarding partial milestone credit at the reference via a piecewise linear mapping (*ϕ_{a,b}*) |
| Quality-gated efficiency | Enforces a minimum quality threshold before rewarding reductions in latency, memory, or index size against fixed targets or a paired reference baseline in the same container |

Deterministic scripts score ranked lists and structured outputs, while open-ended QA and evidence tasks use an LLM judge with task-specific rubrics. To control verification variance in Stage 2, the verifier averages three independent judgments per item on LLM-judged tasks and takes the median of five timing runs on latency-sensitive tasks.

### Gated Scoring and Aggregation

Given the held-out metric *g_i*, Search-Engine Bench assigns a continuous score in [0, 1] on task *i* only when the submission passes both validity and compliance gates:

**Score@1_i = I[valid_i] · I[compliant_i] · g_i**, (1)

where I[·] ∈ {0, 1} is the indicator function. A submission achieves I[valid_i] = 1 when it builds or loads without error, exposes the required interface, produces well-formed outputs, and satisfies all task runtime limits (Section 3.1). Achieving I[compliant_i] = 1 requires passing deterministic checks and LLM-assisted audits of submitted files and trajectories for shortcuts such as hard-coded labels, unauthorized API calls, altered frozen weights, or verifier tampering. Separating the Stage 1 *development budget* from Stage 2 *runtime limits* decouples iterative exploration from deployment cost.

Overall performance is reported as the unweighted mean across all *N* = 47 tasks on a 0–100 scale:

**Overall Score@1 = (100/N) · Σ_{i=1}^{N} Score@1_i**. (2)

Invalid or non-compliant submissions (I[valid_i] = 0 or I[compliant_i] = 0) receive 0 and remain in the average, whereas verifier infrastructure or judge failures invalidate the run and trigger a fresh re-execution. Because open-ended search optimization admits no fixed algorithmic ceiling, the 0–100 scale measures normalized task utility rather than a completion rate, with reference-anchor comparisons detailed in Appendix C.4.

**Covers:** Section 2 Search-Engine Bench — §2.1 Task Construction, §2.2 Benchmark Composition (47 tasks), and §2.3 Evaluation Protocol
