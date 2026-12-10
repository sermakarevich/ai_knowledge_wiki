# **Terminal-Bench-Science: A Task-Level** **Analysis**

# **Terminal-Bench-Science: A Task-Level** **Analysis**

**Contributors** **Jiahao Zhao** **[*]** **, Fengwei Teng** **[*]** **, Haoran Zhang** **[*]** **, Jinyi Bai** **[*]** **, Chenwei He, Quan Shi,**
**Qipeng Wang, Chunxuan Xia, Shaoxuan Xu, Jun Xu** **[+]** **, Zhongxiang Sun** **[*+]**

**Domain Experts** **Jiajun Liu, Jiashen Wei, Jiahao Kong, Haoran Zhang, Jinyi Bai, Yi Duan**

- Core contributors + Advisors

**知彼知己，百战不殆。**

**—《孙子兵法·谋攻篇》**

Terminal-Bench-Science can show us where to improve models’ scientific capabilities. To use
it for that purpose, we first need to understand how each task is designed and what makes it
difficult for a model to solve.

**TL;DR**

**1.** **Data provenance matters.** Many TBS tasks feed agents purely synthetic inputs or heavily
modified versions of real experimental data.

**2.** **Domain** **knowledge** **need** **not** **be** **the** **main** **difficulty.** Some tasks require scientific domain knowledge, yet their central challenge can be formulated as a difficult Kaggle-style
modeling and optimization problem.

**3.** **Coverage** **of** **specialized** **workflows** **is** **equally** **critical.** Parsing domain-specific data formats, operating scientific software, and mastering subfield-specific techniques are essential
capabilities for solving these tasks.

#### **Abstract**

**AI** **agents** **could** **help** **researchers** **design** **more** **effective** **studies** **and** **accelerate** **scientific** **discovery.**
**Terminal-Bench-Science** **0.1** **(TBS)** **provides** **a** **common** **benchmark** **grounded** **in** **research** **across** **five**
**disciplines.** **Its** **combination** **of** **domain** **expertise** **and** **long-horizon** **reasoning** **creates** **an** **asymmetry**
**for** **AI** **researchers** **seeking** **to** **establish** **the** **limits** **of** **agent** **capabilities.** **With** **limited** **scientific** **domain**
**knowledge,** **they** **struggle** **both** **to** **identify** **the** **knowledge** **and** **core** **capabilities** **each** **task** **requires** **and**
**to judge whether an agent’s reasoning is sound and where it stalls over a long trajectory.** **For each task,**
**we explain the domain knowledge behind its design and identify which data properties, constraints, or**
**feedback make a particular step difficult and why,** **so researchers can see what the task tests.** **We then**
**trace** **how** **experts** **and** **frontier** **models** **use** **evidence,** **make** **judgments,** **and** **choose** **their** **next** **steps,**
**comparing the decisions encoded in expert reference solutions with model behavior at the same steps**
**to** **establish** **the** **limits** **of** **model** **capabilities** **and** **pinpoint** **where** **models** **fail.** **Full** **task** **analyses** **and**
**updates are available at** [https://bubble65.github.io/Terminal-Bench-Science-Analysis/](https://bubble65.github.io/Terminal-Bench-Science-Analysis/) **.**

Contact emails: [Jiahao Zhao (zhaojiahao2202@ruc.edu.cn), Fengwei Teng (steamedbun2002@outlook.com),](mailto:zhaojiahao2202@ruc.edu.cn)
[Haoran Zhang (2023201840@ruc.edu.cn), Jinyi Bai (baijinyi@ruc.edu.cn),](mailto:2023201840@ruc.edu.cn)
[Jun Xu (junxu@ruc.edu.cn), Zhongxiang Sun (sunzhongxiang@ruc.edu.cn)](mailto:junxu@ruc.edu.cn)

1

Terminal-Bench-Science: A Task-Level Analysis

#### **1. Introduction**

As routine reasoning and coding benchmarks become less effective at exposing capability gaps in
frontier models, open-ended, long-horizon scientific tasks without pre-scripted solution paths are
defining the next capability frontier for AI agents. Such tasks rarely admit a unique solution, and
some approach active research frontiers; they require models to inspect raw materials over many
turns, invoke or modify specialized scientific software, revise hypotheses based on intermediate observations, and deliver research artifacts that pass deterministic verification. As a leading benchmark
in this direction, TBS (Terminal-Bench-Science Team, 2026) packages 70 tasks drawn from frontline
research across five scientific disciplines into standalone command-line environments complete with
data files, software toolchains, and automated grading scripts. It accounts for 15% of the total
weight in the widely used Artificial Analysis Intelligence Index v5.0.2 (Artificial Analysis, 2026) and
ranks highest among its constituent evaluations in per-task output token consumption, making it an
important yardstick for frontier scientific-agent capabilities.

Deep disciplinary barriers and trajectories that often exceed a hundred turns give TBS much of its
power to distinguish models, but also make it difficult for AI researchers to identify the limits of
their capabilities. First, large pretrained models often already command domain terminology and
routine numerical procedures that AI researchers find unfamiliar. Second, some expert reference
solutions rely on privileged information unavailable to the evaluated model. They may read expert
annotations directly or encode the underlying model structure and decision thresholds known to the
task author. A frontier model may solve the same task by rewriting a simulator or generating data
at scale. Consequently, researchers must examine each trajectory alongside the reference implementation to determine whether the bottleneck lies in data distribution and the interpretation of raw
materials, scientific modeling and domain methodology, or interaction budgets and evaluation rules.
Isolating the mechanisms that stall frontier models in long trajectories is essential both to constructing specialized, long-horizon scientific tasks that genuinely expand model capability boundaries and
to developing a systematic way to scale up their construction.

To bridge this gap, we teamed up with researchers across mathematics, physics, biology, and robotics
to dissect the prompts, data construction, reference solutions, grading logic, and frontier-model trajectories across all 70 inaugural TBS tasks. Our main contributions are summarized as follows:

- **Deconstructing** **task-construction** **mechanisms** **in** **scientific** **benchmarks.** We group tasks by
what their authors emphasize. Some focus on data construction and the interpretation of raw
scientific materials, others on inferring underlying laws, working with constrained tools, or translating methods across disciplines, and still others on decision planning under interaction limits,
budget constraints, and black-box evaluation rules. We reconstruct how authors turn research
workflows into automatically gradable tasks and explain the domain knowledge needed to understand each design.

- **Behavioral comparison across a frontier model, expert reference solutions, and open models.**
We identify the extra information used to construct expert reference solutions and the informa
tion those solutions access at run time. We then trace how Opus 5.5 (Anthropic, 2026) works
from public inputs alone, where it can bridge those information gaps, and where it stalls. The trajectories show its strengths in closed-loop verification and engineering workarounds. They also
show its limitations in interpreting raw materials, handling distribution shifts between training
data and hidden tests, reasoning without external ground truth and under constrained interaction, and working without specialized domain infrastructure. We compare Opus 5.5, Opus 5,
DeepSeek V4.1 Flash 1017 (DeepSeek-AI, 2026), and Qwen3.8-Max-0902 (Qwen Team, 2026)
on 27 representative tasks grouped by data construction and core difficulty. Opus 5.5 gains a
clear lead on synthetic and controllably modified data by designing its own experiments and di

2

Terminal-Bench-Science: A Task-Level Analysis

agnosing errors. Its lead narrows on ML modeling tasks, and all four models have low overall
pass rates on tasks requiring expert interpretation of real multimodal scientific materials.

- **Systematic** **task** **scaling** **for** **frontier** **models.** Rewriting a few seed tasks or making individual
steps harder leaves much of the domain knowledge space unexplored. Once we understand
the seed tasks and the limits of frontier models, we can use a structured hierarchy of domain
knowledge to identify unexplored parts of the task space systematically. This matters because
current models can already implement tasks well when given a specific direction. Our method
builds a tree one solution condition at a time, discovers new task types from the bottom up, uses
the relevant domain knowledge to derive executable reference solutions from the top down, and
screens tasks for difficulty through model runs. Starting from 17 mathematics tasks, we build six
nine-level trees. The optimization branch alone expands four original tasks into 172 leaf records,
of which 156 are primary candidates for generating batches of tasks. Tests on instances drawn
from selected subspaces show which new tasks Opus 5.5 can solve and which still challenge it,
illustrating the method’s potential for other disciplines.

#### **2. How TBS Turns Scientific Work into Evaluable Tasks**

Following the Terminal-Bench paradigm (Merrill et al., 2026), TBS encapsulates each task inside an
isolated command-line environment bundling scientific data, specialized software, and automated
grading scripts. What truly determines what a task tests—and why it is hard—is how the author
transforms raw research materials, scientific models, or experimental workflows into an automatically verifiable benchmark task. We organize these design strategies along six focal points: the first
two focus on data provenance, covering purely synthetic data and either modified or raw real scientific materials; the middle three focus on the core solving challenge, spanning scientific law inversion
and reasoning, constrained tools and workflows, and cross-disciplinary translation into general computational methods; the final section examines how authors embed difficulty directly in interaction
rules, multi-round feedback, and budget constraints. Each section opens with one or more detailed
case studies followed by shorter cross-disciplinary variants.

**2.1.** **Purely Synthetic Data**

In purely synthetic tasks, **the** **author** **first** **specifies** **generative** **rules** **to** **build** **a** **controlled** **exper-**
**imental** **world**, defining how the underlying system evolves and how observations are produced,
and then exporting both public inputs and hidden ground truth from the same simulation. Two
patterns recur within this controllable pipeline: mixing intrinsic system dynamics with background
contamination or instrument artifacts while leaving a noisy auxiliary readout for disentanglement;
or making multiple candidate hypotheses fit the training data equally well, then changing test conditions or restricting model capacity to identify which hypothesis truly generalizes. Below, we dissect a
multi-layer synthetic pipeline through single-cell ambient RNA contamination correction [TBS-002],
then survey variants across other disciplines.

**Case Study:** **Single-Cell Ambient RNA Contamination Correction** TBS-002 asks the solver to remove ambient RNA contamination from droplet-based single-cell RNA sequencing data. The dataset
is entirely simulated, comprising three batches, 4,200 cell-containing droplets, and 660 empty
droplets, each recording RNA counts across 3,000 genes. The input matrix identifies cell-containing
versus empty droplets and batch suffixes, but leaves cluster identities, rare cells, doublets, transitional states, and low-count status unlabeled; moreover, the same cell cluster can exhibit genuine
batch-specific shifts in endogenous expression. The solver must estimate and subtract cell-free

3

Terminal-Bench-Science: A Task-Level Analysis
