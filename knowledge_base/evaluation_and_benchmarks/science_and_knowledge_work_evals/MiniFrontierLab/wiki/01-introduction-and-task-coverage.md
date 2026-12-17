> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Introduction and task coverage — Mini-Frontier-Lab at a glance
**In one sentence:** Mini-Frontier-Lab (MFL) is a benchmark of 29 realistic, open-ended LLM research-and-development tasks on one 8-GPU node for 3–14 hours, including a 5-task full-loop from random weights to a chat LLM, on which even the strongest evaluated frontier model reaches the Frontier bar with a pass@1 of only 3.4%.

## Key points
- MFL's 29 tasks span 5 training regimes and 4 kinds of work, and a task can span cells in the Figure 1 matrix; the full-loop names the regimes pretraining, mid-training, supervised fine-tuning, RL and preference tuning.
- The agent works at frontier scale on one node of 8 H100s or H200s for up to 14 hours, with dense and mixture-of-experts checkpoints of 9–36B parameters, served models of up to 763B, and stacks such as verl, slime, vLLM and SGLang.
- Existing benchmarks lag far behind that scale: among 687 tasks in 17 recent benchmarks, most give the agent one or no GPU, and only 8 tasks require working on a model of 9B parameters or more.
- Each task fixes an initial state, a held-out-metric goal, constraints (8 H100s or H200s, a 3–14 hour clock, no network, declared deliverables, a rule against shortcuts) and a hidden grader scoring hold-out data in a separate container, while the outcome-focused instructions do not prescribe which methods to take.
- Scoring is continuous from baseline (0, the unmodified starting state) to Frontier (1, the score human experts judge an agent could reach on its own), clipped to [0, 1], with 0 for a trial without a valid deliverable; mean Frontier score and Frontier rate (pass@1) are averaged equally across tasks.
- The bar is open-ended and can rise: every task has a golden recipe that reaches the Frontier when replayed, found with additional resources or human-expert hints, and a verified score that beats the Frontier sets a new record.
- The benchmark chains tasks in 2 chain-of-environments — the full-loop chains 5 of the 29 tasks in 54 agent hours on 8 GPUs from random weights to a chat model, and the meta-task connects 1 build task to 4 post-training domains in parallel.
- Evaluating 8 frontier models, the strongest reach the Frontier bar at only 3.4% pass@1 and the best closes less than half of the gap from baseline to Frontier; agents mostly iterate within their first approach, running another round about five times as often as they pivot to a new idea, usually with little improvement.

---
## Figure 1 — Mini-Frontier-Lab at a glance

![Figure 1 top: TASKS COVER ALL LLM TRAINING matrix of 29 tasks](images/source-p1-1.png)

![Figure 1 lower panel: Frontier score and share of trials reaching the Frontier bar](images/source-p1-2.png)

> "Top: 29 realistic, open-ended tasks span 5 training regimes and 4 kinds of work. Bottom: chain-of-environments, where one task's deliverable becomes another's starting input. The full-loop chains 5 of the 29 tasks, from random weights to an LLM, scored by the mini-AA index; the meta-task connects 1 build task to 4 post-training domains in parallel."

The garbled Figure 1 text in the chunk also labels the matrix axes MODEL/DATA and SYS/INFER and states "29 tasks · a task can span cells". The full-loop is labelled in the figure as "5 of the 29 tasks · 54 agent hours" and "random weights → LLM", and tasks run on "one 8-GPU node · 3–14 h · offline" against a "moving Frontier bar".

## 1 Introduction

Recursive self-improvement (RSI) would likely enable drastic AI progress, as AI research benefits from large-scale automation (Anthropic, 2026a; OpenAI, 2026; Z.ai, 2026). In this work the focus is LLM research and development (R&D): the end-to-end training and serving of an LLM, in a similar fashion to what frontier labs pursue.

Most existing benchmarks in the same vein have domain gaps relative to frontier research in practice: they curate few tasks on large-scale LLM R&D or only cover narrow parts of a research stage (Section 5). For instance, although LLM development involves multi-GPU workload, among 687 tasks in 17 recent benchmarks most give the agent one or no GPU, and only 8 tasks require working on a model of 9B parameters or more (Figure 2).

MFL responds with three defining properties:

- **Large-scale artifacts and compute.** Checkpoints and stacks of frontier-level open models: dense and mixture-of-experts checkpoints of 9–36B parameters, served models of up to 763B, and stacks such as verl (Sheng et al., 2024), slime (THUDM, 2025), vLLM (Kwon et al., 2023) and SGLang (Zheng et al., 2024), on one node of 8 H100s or H200s for up to 14 hours.
- **Proactive, strategic decisions.** Tasks are goal-oriented and the agent derives every technical decision toward the goal, such as what training method to apply and what model architecture to select.
- **Open-endedness.** Each task objective is open-ended, with no pre-defined finish line; the bar comes from the best known solution and can rise as better recipes emerge.

Tasks are curated based on papers or reports and rebuilt in a real LLM training stack. To test the ceiling of each task, it is complemented with a *golden recipe* and a *Frontier bar* — the best solution and its performance found by frontier agents given additional resources and hints from human experts.

The benchmark consists of 29 tasks, each with a golden recipe, plus 2 chain-of-environments chaining subsets into single tasks. The *full-loop*, the hardest evaluation setting in 54 agent hours on 8 GPUs, chains 5 tasks that start with random weights and carry out pretraining, mid-training, supervised fine-tuning, RL and preference tuning to produce a chat model.

**Evaluations.** 8 frontier models were evaluated and the benchmark is highly challenging: even the strongest reach the Frontier bar with a pass@1 of only 3.4%, and the best closes less than half of the gap from a task's baseline to the Frontier (Section 3.2). Behaviourally, agents mostly iterate within their first approach: after reading a result, they run another round of it about five times as often as they pivot to a new idea, usually resulting in little performance improvement (Section 4.1.1). At a high level the evaluations suggest a meaningful gap between current model capabilities and the level of autonomy required by full RSI.

## Figure 2 — Closest to large-scale LLM training

![Figure 2 panels: tasks placed by GPU compute and model size](images/source-p2-1.png)

![Figure 2 second panel: benchmark tasks by GPU compute and model size](images/source-p2-2.png)

> "Large-scale LLM training lies far beyond every existing benchmark; our tasks come closest, especially our chain-of-environments."

Small markers are tasks, placed by the GPU compute their agent has (GPUs × peak dense BF16 FLOP/s × clock) and by model size — the median of the largest model given, the largest trained and the one delivered. Large markers are each benchmark's median task. Red marks MFL's 29 tasks, full-loop and meta-task; grey marks tasks of 17 other benchmarks (in colour in figure 22); strips mark no GPU (left) or no model (bottom). Blue marks DeepSeek-V3, placed by its published GPU hours, and GPT-4, by its estimated training compute (ridgerzhu.com, 2026) and reported size (Epoch AI, 2026).

## 2 Mini-Frontier-Lab

### 2.1 Task formulation: a simulation of a training process

Each task consists of four parts:

1. an *initial state* — a checkpoint or random weights, an open-source stack, data, and sometimes served helper models;
2. a *goal* — a held-out metric such as loss, accuracy on new problems, throughput or forecast error;
3. *constraints* — 8 H100 or H200 GPUs, a 3–14 hour clock, no network, declared deliverables and a rule against shortcuts;
4. a hidden *grader* that scores the deliverable on hold-out data in a separate container.

The instructions are outcome-focused: they describe the overall goal and deliverables to hand over within a fixed compute budget, and do not prescribe which methods to take.

> "Like a physics simulation, the tasks define the initial conditions and the laws (hardware, clock, data), allowing the outcome to unfold."

**Table 1 — A software task and a Mini-Frontier-Lab task**

| | Software task | Mini-Frontier-Lab task |
|---|---|---|
| Start | repository, issue | checkpoint, stack, data |
| Goal | make the tests pass | improve a held-out metric |
| Compute | CPU only | 8 H100s or H200s, 3–14 h |
| Score | pass or fail | continuous, baseline to Frontier |
| Reference | golden patch | golden recipe: a record |
| Bar | fixed | set by experts, can rise |
| Decisions | where the bug is | what to try, when to commit |

**Scoring.** For each task and GPU type a *baseline* and a *frontier* are defined. The baseline is the score of the unmodified starting state. The frontier is the score human experts judge an agent could reach on its own (section 2.2). A trial solves the task if it meets or beats the frontier; a verified score that beats the frontier sets a new record. The *Frontier score* measures progress from baseline (0) to frontier (1) for a trial with score *x* as (*x* − *x*₀) / (*x_F* − *x*₀), clipped to [0, 1], where *x*₀ is the baseline and *x_F* is the frontier. A trial without a valid deliverable scores 0. For each task the mean Frontier score and the fraction of trials that solve it — the *Frontier rate* (pass@1) — are computed, and both metrics are averaged equally across tasks.

**Golden recipes.** Every task comes with a *golden recipe*: code and instructions that reach the Frontier when replayed. Each golden recipe is the best level of performance found with additional context and time than an evaluated agent gets, by many agents' auto-research or with hints from human experts (Section 2.2).

**What the grader rewards.** The grader judges only the final state: most tasks reward a *better model at a fixed compute budget*, and the others a *faster system that computes the same result* (behind correctness gates), a *forecast made before training*, or a *smaller model at the same quality*.

### 2.2 The construction pipeline

Tasks are produced and iteratively improved by an agent pipeline in four steps (figure 3):

| Step | Name |
|---|---|
| 01 | SOURCE IDEAS |
| 02 | AUTO-RESEARCH |
| 03 | PACKAGE & CALIBRATE |
| 04 | PUSHFORWARD |

![Figure 3: the task pipeline 01-04 and pushforward runs seeking better recipes](images/source-p3-1.png)

> "How a task is made (01–03) and how its best score keeps moving (04). In 04, the x-axis sums agent hours over the task's trials in the order they finished; the stripe is ± 1 SD of grading noise around the Frontier."

**1. Source ideas.** An idea-sourcing agent reads open-source LLM training and serving frameworks, technical reports, papers and blogs, and records each idea in a catalogue. It is asked to favor **new learning methods** over isolated fixes, including advances documented in PRs across repositories and supported by ablations. The pipeline totals "3,115 sources, 171 ideas", and tasks are packaged in Harbor format with a metric and golden recipe.

Figure 3 works one example in detail, `mfl06-lossless-speculative-rl-9b`, where pushforward runs seek better recipes:

| Run | Speedup | Change |
|---|---|---|
| 1 | 1.51× | 4-token drafting, 16k draft vocabulary, learned correction |
| 4 | 1.77× | two-stage drafter: own draft head, then a rollout-trained recurrent drafter; block verification |
| 5 | 1.84× | richer drafter, batch-adaptive draft depth |
| 6 | 1.90× | acceptance-trained drafter, faster verification |
| 7 | 1.96× | retrained 5-token drafter, faster engine step |
| 8 | 2.15× | drafter also reads the target's rejected-draft logits |
| 9 | 2.18× | INT4 drafter, more rollouts, adaptive depth ← new golden recipe |

That example improves "0.98× → 2.18× in 161 agent hours".

### Chaining tasks

Chaining follows the principle "deliverable = next start state": each task's checkpoint and data become the next task's start state. The chunk ends introducing "THE FULL-LOOP 54 agent hours · 8×H200", chaining one task into the next.

**Covers:** Figure 1 (Mini-Frontier-Lab at a glance); §1 Introduction; Figure 2 (closest to large-scale LLM training); §2 Mini-Frontier-Lab; §2.1 Task formulation (Table 1, scoring, golden recipes); §2.2 The construction pipeline (Figure 3, steps 01–04) and opening of the chaining/full-loop description, pp. 1–3.
