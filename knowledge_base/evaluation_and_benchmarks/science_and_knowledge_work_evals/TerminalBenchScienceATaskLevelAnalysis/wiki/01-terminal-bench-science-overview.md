> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Terminal-Bench-Science: A Task-Level Analysis — Overview
**In one sentence:** Terminal-Bench-Science packages 70 frontline-research tasks across five disciplines into verifiable command-line environments, and this paper dissects each task's construction, domain knowledge, and frontier-model failure points so AI researchers can see what the benchmark tests and where models stall.
## Key points
- TBS 0.1 contains 70 tasks drawn from frontline research across five scientific disciplines, each bundled as a standalone command-line environment with data files, software toolchains, and automated grading scripts.
- TBS accounts for 15% of the total weight in the Artificial Analysis Intelligence Index v5.0.2 and ranks highest among its constituent evaluations in per-task output token consumption.
- The paper's premise is that TBS reveals where to improve models' scientific capabilities only if researchers first understand each task's design and what makes it difficult for a model.
- Three TL;DR findings structure the analysis: data provenance matters (many tasks use purely synthetic or heavily modified real data); domain knowledge need not be the main difficulty (some tasks reduce to Kaggle-style modeling/optimization); and specialized-workflow coverage is equally critical (formats, scientific software, subfield techniques).
- Long trajectories — often exceeding a hundred turns — plus deep disciplinary barriers make TBS discriminative but hard for AI researchers with limited domain knowledge to interpret without task-level dissection.
- The authors group task-construction strategies along six focal points: two on data provenance (purely synthetic; modified or raw real materials), three on core solving challenge (law inversion/reasoning, constrained tools/workflows, cross-disciplinary translation), and one on interaction rules, feedback, and budget constraints.
- Frontier-model comparison traces Opus 5.5 from public inputs alone against expert reference solutions, then compares Opus 5.5, Opus 5, DeepSeek V4.1 Flash 1017, and Qwen3.8-Max-0902 on 27 representative tasks: Opus 5.5 leads clearly on synthetic/controllably modified data, its lead narrows on ML modeling tasks, and all four have low pass rates on real multimodal materials requiring expert interpretation.
- For task scaling, starting from 17 mathematics tasks the authors build six nine-level trees; the optimization branch alone expands four original tasks into 172 leaf records, of which 156 are primary candidates for batch task generation.
---
## Framing and TL;DR
**Covers:** Title, epigraph, TL;DR (chunk pp. 1–2)

The chunk opens with the title **Terminal-Bench-Science: A Task-Level Analysis**, contributor and domain-expert lists, and the epigraph:

> **知彼知己，百战不殆。**
> **—《孙子兵法·谋攻篇》**

It states the purpose directly:

> "Terminal-Bench-Science can show us where to improve models' scientific capabilities. To use it for that purpose, we first need to understand how each task is designed and what makes it difficult for a model to solve."

The TL;DR gives three claims, quoted here:

1. "**Data provenance matters.** Many TBS tasks feed agents purely synthetic inputs or heavily modified versions of real experimental data."
2. "**Domain knowledge need not be the main difficulty.** Some tasks require scientific domain knowledge, yet their central challenge can be formulated as a difficult Kaggle-style modeling and optimization problem."
3. "**Coverage of specialized workflows is equally critical.** Parsing domain-specific data formats, operating scientific software, and mastering subfield-specific techniques are essential capabilities for solving these tasks."

## Abstract
**Covers:** Abstract (chunk p. 1)

Verbatim core claims:

- "**AI agents could help researchers design more effective studies and accelerate scientific discovery.**"
- "**Terminal-Bench-Science 0.1 (TBS) provides a common benchmark grounded in research across five disciplines.**"
- "**Its combination of domain expertise and long-horizon reasoning creates an asymmetry for AI researchers seeking to establish the limits of agent capabilities.**"
- "**With limited scientific domain knowledge, they struggle both to identify the knowledge and core capabilities each task requires and to judge whether an agent's reasoning is sound and where it stalls over a long trajectory.**"
- "**For each task, we explain the domain knowledge behind its design and identify which data properties, constraints, or feedback make a particular step difficult and why, so researchers can see what the task tests.**"
- "**We then trace how experts and frontier models use evidence, make judgments, and choose their next steps, comparing the decisions encoded in expert reference solutions with model behavior at the same steps to establish the limits of model capabilities and pinpoint where models fail.**"

The abstract points to "**Full task analyses and updates**" at `https://bubble65.github.io/Terminal-Bench-Science-Analysis/`.

## 1. Introduction — why TBS matters and why it is hard to read
**Covers:** Section 1 (chunk pp. 1–2)

| Fact | Value in chunk |
|---|---|
| Benchmark | TBS (Terminal-Bench-Science Team, 2026), 70 tasks from frontline research across five scientific disciplines |
| Task container | Standalone command-line environments with data files, software toolchains, automated grading scripts, following the Terminal-Bench paradigm (Merrill et al., 2026) |
| External weight | 15% of total weight in Artificial Analysis Intelligence Index v5.0.2 (Artificial Analysis, 2026) |
| Cost signal | Highest among that index's constituent evaluations in per-task output token consumption |
| Task character | Open-ended, long-horizon, no pre-scripted solution path; rarely a unique solution; some approach active research frontiers |
| Agent demands | Inspect raw materials over many turns, invoke or modify specialized scientific software, revise hypotheses from intermediate observations, deliver research artifacts passing deterministic verification |

Interpretive difficulties named in the chunk:

- Trajectories often exceed a hundred turns, and large pretrained models already command domain terminology and routine numerical procedures unfamiliar to AI researchers.
- Some expert reference solutions rely on privileged information unavailable to the evaluated model: they may read expert annotations directly or encode the underlying model structure and decision thresholds known to the task author.
- A frontier model may instead solve the same task by rewriting a simulator or generating data at scale.
- Researchers must therefore examine each trajectory alongside the reference implementation to locate the bottleneck in data distribution and raw-material interpretation, scientific modeling and domain methodology, or interaction budgets and evaluation rules.

Stated contributions:

- **Deconstructing task-construction mechanisms:** group tasks by authorial emphasis — data construction and raw-material interpretation; inferring underlying laws; constrained tools; cross-discipline method translation; decision planning under interaction limits, budgets, and black-box evaluation — and reconstruct how research workflows become automatically gradable tasks.
- **Behavioral comparison:** identify extra information used to build expert references and what they access at run time; trace Opus 5.5 (Anthropic, 2026) from public inputs alone, where it bridges gaps and where it stalls; note strengths in closed-loop verification and engineering workarounds versus limits in raw-material interpretation, distribution shift to hidden tests, reasoning without external ground truth and under constrained interaction, and working without specialized domain infrastructure.
- **Systematic task scaling:** build a domain-knowledge hierarchy/tree one solution condition at a time, discover task types bottom-up, derive executable references top-down, and screen difficulty via model runs — six nine-level trees from 17 mathematics seed tasks.

## 2. How TBS Turns Scientific Work into Evaluable Tasks — organizing frame
**Covers:** Section 2 opening (chunk pp. 2–3)

The chunk states that what a task tests and why it is hard comes from how the author transforms raw research materials, scientific models, or experimental workflows into an automatically verifiable benchmark task. It organizes design strategies along six focal points:

| Focal group | Focus |
|---|---|
| First two | Data provenance: purely synthetic data; modified or raw real scientific materials |
| Middle three | Core solving challenge: scientific law inversion and reasoning; constrained tools and workflows; cross-disciplinary translation into general computational methods |
| Final one | Difficulty embedded in interaction rules, multi-round feedback, and budget constraints |

Each section is said to open with one or more detailed case studies followed by shorter cross-disciplinary variants.

## 2.1 Purely Synthetic Data — opening and TBS-002 setup
**Covers:** Section 2.1 opening through TBS-002 setup, truncated mid-sentence (chunk p. 3)

In purely synthetic tasks, "**the author first specifies generative rules to build a controlled experimental world**, defining how the underlying system evolves and how observations are produced," then exports public inputs and hidden ground truth from the same simulation. Two recurring patterns:

- Mix intrinsic system dynamics with background contamination or instrument artifacts while leaving a noisy auxiliary readout for disentanglement.
- Make multiple candidate hypotheses fit training data equally well, then change test conditions or restrict model capacity to identify which hypothesis truly generalizes.

Case study introduced: **Single-Cell Ambient RNA Contamination Correction [TBS-002]** — remove ambient RNA contamination from droplet-based single-cell RNA sequencing data. The dataset is entirely simulated:

| TBS-002 property | Number in chunk |
|---|---|
| Batches | 3 |
| Cell-containing droplets | 4,200 |
| Empty droplets | 660 |
| Genes per droplet (RNA counts) | 3,000 |

The input matrix identifies cell-containing versus empty droplets and batch suffixes, but leaves cluster identities, rare cells, doublets, transitional states, and low-count status unlabeled; the same cell cluster can exhibit genuine batch-specific shifts in endogenous expression. The chunk breaks off mid-sentence at: "The solver must estimate and subtract cell-free" — continuation is not in this chunk.
