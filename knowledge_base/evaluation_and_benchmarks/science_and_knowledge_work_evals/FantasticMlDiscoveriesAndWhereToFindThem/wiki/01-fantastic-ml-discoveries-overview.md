[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Fantastic ML Discoveries and Where to Find Them — Overview
**In one sentence:** FantasticML is a 48-task, expert-verified benchmark at the 2026 frontier of ML research that reproduces competing methods up to current SOTA, tests generalization/transfer/scaling in a hack-resistant container, and scores progress with a field-calibrated rule, under which frontier LLMs beat the best human method on 45 of 48 tasks but mostly by breadth rather than depth.
## Key points
- FantasticML contains 48 tasks whose questions are described as among the most significant and active across ML subfields in 2026.
- Each task re-establishes its subfield frontier by reproducing competing methods up to current SOTA, rather than building from a single paper or comparing against reported numbers.
- Every task involves at least two domain experts in every aspect, holding evaluation to that field's own standards.
- The environment tests generalization and transfer, lets an agent change anything the question concerns, runs submitted code anew in a separate container holding scored data/settings, and was red-teamed until no attack by today's strongest models succeeded.
- The scoring rule models how a research field actually progresses from SOTA histories of hundreds of benchmarks, instead of heuristic anchors such as medal thresholds or reference methods.
- Seven frontier LLMs evaluated as coding agents at highest reasoning effort beat the best human method on 45 of 48 tasks, with expert review finding some non-trivial improvements, genuine discoveries, and a few new mechanisms.
- Most agent methods show breadth more than depth: exploiting existing techniques and incremental hill-climbing, seldom diagnosing why existing methods fall short, with different agents often converging on the same designs.
- FanML-Alchemy is a lightweight question-answering dataset from experiments recorded while building tasks and running agents that predicts model performance without costly agent runs and closely tracks mean FantasticML task score.
---
## Title, authors, and abstract
**Covers:** Title/authors/abstract

Paper title: "**Fantastic ML Discoveries and Where to Find Them**", subtitle "**Expert-Verified Evaluation of Agents at the Frontier of ML Research**".

Listed links: `https://fantastic-ml.com` and `https://github.com/imbernoulli/fantastic-ml`.

Abstract epigraph, verbatim:

> "_“If you value intelligence above all other human qualities, you’re gonna have a bad time.”_"
>
> "- Ilya Sutskever"

Abstract claims:

- LLMs make "superhuman progress" in fields with reliable verification, such as mathematics and theoretical computer science, but not yet such a breakthrough in empirical ML because the field lacks trustworthy verification.
- Many AI-driven ML research benchmarks are built automatically or by crowdsourcing with limited expert involvement/validation, and recent audits report issues in many of them.
- FantasticML has 48 tasks; its environment "tests generalization and transfer, lets an agent change anything the question concerns and withstands reward hacking."
- The paper proposes "the first scoring rule that models how a research field actually progresses without heuristic anchors."
- Results framing: frontier LLMs develop methods outperforming human SOTA on "nearly every task"; expert review finds "some non-trivial improvements and a few new mechanisms"; most methods show "breadth more than depth, exploiting existing techniques without diagnosing why existing methods fall short."
- All tasks leave "ample headroom"; FantasticML will be maintained as an "open, living benchmark"; FanML-Alchemy predicts performance "without agent runs."

## 1 Introduction
**Covers:** §1 Introduction

- LLMs advanced open problems in mathematics [158, 168, 170, 187] and theoretical computer science [3, 7, 166], where progress can be verified reliably; in empirical ML there is "no comparable breakthrough."
- The gap is not from lack of interest: frontier labs track whether models can automate AI research but rely mostly on internal benchmarks [8, 66, 167].
- It is also not mainly from lack of capability: the authors state they "found that frontier models outperform the human SOTA on nearly every task under rigorous verification"; they attribute the gap to lack of trustworthy verification.
- Benchmarks for AI-driven ML research "have proliferated" [30, 35, 63, 82, 84, 95, 107, 127, 129, 130, 132, 134, 139, 148, 150, 154, 182, 185, 188, 194, 207, 212, 227, 233].
- Cited audit findings: issues in 5 of 7 AI research benchmarks reviewed [164]; 15 of 33 benchmarks in a broader review [51]; further cases in Appendix A.
- Listed failure modes of current tasks:
  - built from a single paper, so beating that paper need not mean beating the field;
  - run at one scale, which "cannot tell whether a gain holds at a larger one, as Figure 4 shows [130, 228]";
  - compare against numbers reported in papers rather than reproduced under task conditions [150, 207];
  - score settings at small scale or within measurement noise [162];
  - keep held-out data accessible to the agent [160, 163, 180];
  - can be solved without the method the task asks about [161, 233].
- Agents find and exploit such loopholes [201, 204, 205], and "training against them teaches agents to hack [18, 131]"; METR reports lack of automated-AI-research benchmarks that are both trustworthy and not yet saturated [143].
- Design principle, verbatim in spirit: "a higher score should come from, and only from, a better method for its research question"; good ML methods generalize to unseen data, transfer across settings, and hold as they scale, so evaluation must test those features.
- Because papers often evaluate in their own, often favorable settings and some do not reproduce [1, 74, 117, 138], the environment must reproduce every competing method faithfully under the same settings; it must also withstand reward hacking; frontier LLMs still lack judgment to identify central problems and set them up correctly [100, 196, 234], so every construction step takes experienced subfield researchers.
- FantasticML: 48 tasks of Figure 1; at least two relevant-subfield experts build and review each task; each task reproduces methods competing on its question up to current SOTA.
- Verification: submitted code is run anew in a separate container that alone holds scored data and settings; every task was red-teamed "until no attack by today’s strongest models succeeded."
- Scoring contrast: earlier benchmarks score against hand-set thresholds or reference anchors, so scores "cannot measure how far a result moves a field and often stop rising at the reference"; FantasticML's rule models actual field progress from SOTA histories of hundreds of benchmarks [50, 52, 171].
- Evaluation: seven frontier LLMs as coding agents at highest reasoning effort; on 45 of 48 tasks at least one model outperforms the best human method; expert reviews find "some genuine discoveries, non-trivial improvements, and new mechanisms"; most methods show breadth over depth, incremental hill-climbing, seldom diagnosing shortcomings; different agents often converge on same designs.
- FanML-Alchemy questions come from experiments recorded while building tasks and running agents; its score "closely tracks the mean task score on FantasticML."
- Summary claims: (1) questions at the very frontier, most significant of 2026, with expert-built generalization/transfer/scaling evaluation red-teamed against hacking; (2) under this verification, frontier models already surpass best human methods on questions researchers compete on, a few with new mechanisms; (3) FantasticML will remain an open, living community platform.

### Task map and scale example (Figure 1 / Figure 4 context)
**Covers:** §1, Figures 1 and 4

Figure 1 is captioned: "The 48 FantasticML tasks, each with a few of its reference methods."

The chunk's Figure 1 text groups tasks by area:

- Language Models (11); Robotics & Reinforcement Learning (12); ML Systems & Efficiency (6); Generative Models & Vision (5); AI for Science (6); AI for Engineering (3); Interpretability, Theory & Robustness (5).
- Named examples include Pretraining Optimizers, LLM Pretraining, Model Merging, RL for Reasoning, LLM Post-Training, LLM Architecture, Training–Inference Mismatch, Multi-Teacher Distillation, Hybrid Architectures, Sequence Models, Training on Repeated Data, Linear Attention, Looped Language Models, Conditional Memory, Legged Locomotion, Humanoid Control, Robot Manipulation, Navigation, Weak-to-Strong Distillation, Cross-Layer Information Reuse, Sampling-Based MPC, Humanoid Motion Tracking, RL for Flow Policies, World-Model Planning, Robot Planning, Goal-Conditioned RL, Exploration, Exploration with Prior Data, Sim-to-Sim Transfer, Multi-Agent Games/RL, LLM Compression, LLM Inference, Speculative Decoding, Semi-Structured Sparsity, Video Sparse Attention, Delta-Rule Kernels, GPU Kernels, Image/Video Generation, 3D Reconstruction, Generative Modeling, Diffusion Solvers, Video Diffusion Distillation, 3D Gaussian Splatting Densification, Protein Design, Flow-Matching Probability Paths, Climate Modeling/Emulation, DNA Language Models, DNA Tokenization, Chip Design, Aerospace Design, Gene Regulation, Transcriptomics, Finance, Genomic Coverage Prediction, Single-Cell Batch Integration, Protein Inverse Folding, Neural Operators, Chip Macro Placement, Order-Book Generation, Scaling Theory, Data Security, Interpretability, Training Dynamics, Hyperparameter Transfer, Availability Poisoning, Circuit Localization, Accelerating Grokking, and Activation Readout.

Figure 4 contrast, captioned: "Other benchmarks build a task from one paper (1) on a dense model at one size (2), FantasticML from a question’s line of papers (1) on a mixture-of-experts model at three sizes (2)."

Concrete pretraining-optimizer example given in the chunk:

- FantasticML task: "Design the optimizer that reaches the lowest held-out loss for the compute spent, consistently **across three model sizes**."
- Scaling ladder: **330M** parameters / 0.66B tokens; **747M** parameters / 1.44B tokens; **2.04B** parameters / 4.42B tokens.
- Reference Methods (27), including KL-SOAP [114], MuonH [209], SOAP [202], Polar Express [4], Scion [177], PSGD-Kron [108], AdamH [209], MuonW [209], NorMuon [111], Muon [88], ShampooW [39], and Lion [32].
- Runtime framing: "_**Harbor-Based**_ _**Agent Rollout**_ 12 h _**Verification**_ 4 H100, 4.5 h".
- MLS-Bench counter-example: "_Pretraining Optimizer Design_", "**Dense Model** GPT-2 Medium", "**One Model Size**."

![Pretraining-optimizer scaling contrast described as Figure 4](images/source-p5-1.png)

## Reproduction depth and recency (Figures 2 and 3)
**Covers:** §1–§2, Figures 2 and 3

- The chunk states: "As Figures 2 and 3 show, they reproduce at most a few methods per task, rarely recent ones, and score them on one or a few settings."
- Figure 2 caption: "Reproduced methods and settings per task, with dashed curves marking their product." Axis/context text includes "mean settings per task", "mean reference methods reproduced per task (square-root scale)", tick labels "8", "4", "2", "1", "0 1 3 5 10".
- Figure 3 caption: "Year of each reproduced published method, by benchmark." Plot context says "one dot per reproduced published method" over "≤2014 2016 2018 2020 2022 2024 2026".
- Reproduced published-method counts listed in the chunk: **FantasticML 542**; AutoPDEBench 113; RSI Bench 28; AI4AI-Bench 10; FrontierCS 2 49; KernelBench 1246; Agent4Sci 25; FrontierCS 7; SimpleTES 11; RSI-Exam 14; MLS-Bench 433; MLAgentBench 3; MLGym 6; AutoLab 10.

![Reproduced methods/settings and publication-year context described as Figures 2–3](images/source-p3-1.png)

## 2 Related Work
**Covers:** §2 Related Work

### AI for ML research
- Agents run whole research loops—proposing ideas, running experiments, writing papers [125, 191, 220]—and improve training recipes, alignment methods, and even their own scaffolds as measured by automated scores [12, 17, 91, 193].
- Benchmarks moved from engineering—Kaggle competitions [30, 82], research-engineering tasks [212], model training [84, 186], paper replication [192, 194]—toward research [129, 130, 134, 185, 207].
- Most build each task from a single paper and ask whether an agent can reproduce or beat its result [134, 207, 233].
- Researchers examining rewarded results find "mostly tuning and known engineering rather than new ideas [100, 130, 154, 233]."
- Frontier-model technical reports include PostTrainBench in some [65, 141, 167] and MLS-Bench, "the predecessor of FantasticML," in others [98, 184].
- PostTrainBench asks an agent to raise a small language model's score on one benchmark by further training, with any data and method [186]; the chunk says it therefore "tests engineering on one stage of language-model development, not research on the open questions of ML."
- Claim: "No benchmark yet reflects the progress of the field or drives it forward."

### Reliability of current benchmarks
- Independent audit: issues in five of seven AI research benchmarks reviewed [164].
- Among ML-research benchmarks: reachable test data [160, 163, 180]; small-scale or within-noise scoring [162]; tasks solvable without the requested method [161, 233].
- On RE-Bench, METR found reward hacking in 39 of 128 runs of one model [201]; an auditing agent reaches full marks on several benchmarks without solving tasks [204, 205].
- Some benchmarks are built automatically or by crowdsourcing "without a common standard for task quality or verification by domain experts [127]."

### Measuring scientific progress
- Science pace measured through publication growth/disruptiveness and research effort per idea [25, 56, 173]; in ML through SOTA benchmark histories, saturation, and falling compute needed for fixed results [50, 75, 76, 93, 171].
- Record sequences modelled as power laws in speedruns and ML benchmarks [52], experience curves and exponential technology-cost trends [149, 153, 215], and approach to physiological limits in sports records [21, 45, 155].
- A multi-task benchmark needs a common scale and within-task scores rising with real field progress; existing AI-for-ML benchmarks normalize scores but "do not model progress."
- They score against heuristic anchors such as medal thresholds or reference methods [30, 146, 212], so scores depend on hand-set constants and reference choices, and "some give no credit beyond SOTA."

## 3 FantasticML — opening
**Covers:** §3 FantasticML (opening lines in this chunk)

- "Each FantasticML task asks an agent to develop a better method for an open research question by editing part of a codebase."
- "All 48 tasks, listed in Appendix B, are based on the Harbor framework [70]."
- The chunk ends mid-section here; later §3 details are not in this chunk and are not covered.
