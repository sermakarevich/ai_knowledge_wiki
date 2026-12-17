# Figure 2 places 716 tasks of

Figure 2 places 716 tasks of 18 benchmarks: the 29 of our evaluation set and every task of the 17 others, read
from each benchmark’s public task files in November and December 2026 (FrontierRSI’s from its site’s task
data; for RSI Bench, the 45 tasks of its leaderboard; PreTrainBench’s agent chooses its model’s size, so its one
task takes the median final model of its 24 leaderboard runs, 1.6B; RSI-Inference Bench serves frozen models
of up to 1.6T, which count only as given). For each task we record the GPUs in the agent’s environment,
their type, the agent’s clock and three model sizes:

  - **given** : the largest model in the start state, in any role (trained, served, frozen or teacher);

  - **trained** : the largest model whose weights the agent’s own runs update, a LoRA at its base model’s size
and a model trained from scratch at its own size;

  - **delivered** : the model the scored artifact is, or becomes when the grader trains it; data the grader trains
on counts at the trained model’s size, and code that only runs a frozen model counts as none.

Sizes are total parameters, the Hugging Face safetensors total where the model is public (for a 4-bit checkpoint,
its unquantized release’s), so that a model counts the same in every benchmark; models used only by a hidden
grader or reached only through an API are left out. GPU compute is a budget, not usage: the number of
GPUs times the vendor’s peak dense BF16 FLOP/s (989 TFLOP/s for an H100 or H200, 312 for an A100, 148
for an H20, 500 for an RTX PRO 6000, 2,250 for a B200 and 2,500 for a GB300) times the agent’s clock. The
combined size is the median of the three sizes, the size that at least two of them reach, with a missing model
below every size; the rule has no tunable parameter, and a model that is only given, frozen or served, cannot
lift a task alone. The benchmarks’ order by median size does not hang on it: the trained size alone gives the
same order, and a geometric mean of the three sizes (a missing model counted as 1 or as 100 parameters)
moves no benchmark more than three places and keeps ours first. Table 7 lists each benchmark’s median task,
and figure 21 shows the three sizes separately and one panel per benchmark. Three readings favour the other
benchmarks: FrontierRSI’s harness tasks give a 30.5B model that no agent trains (the trained and combined
sizes leave it out), Singularity-Bench’s cluster task drives 16 GPUs from a container without one, which we
count as 16 GPUs, and FantasticML’s tasks that cap a model at their largest reference method count at that
cap. Some MLS-Bench, FantasticML and RSI Bench sizes are estimated from model configurations, and the
Vals RSI Index’s two tasks that train from scratch sit at their published reference sizes.

**Large-scale training runs.** Figure 2 also places DeepSeek-V3, a large-scale training run whose GPU hours are
published (2.788M H800 hours; 671B parameters, 37B of them active for each token). Its GPU compute is
GPU hours times 989 TFLOP/s, the H800’s dense BF16 peak, and its size is total parameters, as for the tasks.
GPT-4’s GPU hours are not published: it sits at the training compute estimated from OpenAI’s published
loss chart, 1 _._ 235 _×_ 10 [25] FLOP (ridgerzhu.com, 2026), and at the 1.8T parameters reported for it (Epoch AI,
2026), neither confirmed by OpenAI. Training compute counts the FLOP a run used, only part of its GPU
compute, so GPT-4’s true point lies further right. Figure 22 redraws figure 2 with every benchmark named,
and with the 47 tasks whose GPU compute lies left of its axis and the 2 whose model lies below it.

20

(b) trained by the agent

(c) delivered: the scored model

1T

10B

100M

1M

10K

(a) given: largest model at the start

![](../images/source-p21-1.png)

![](../images/source-p21-2.png)

![](../images/source-p21-3.png)

no GPU 10 [18] 10 [20]

no GPU 10 [18] 10 [20]

no GPU 10 [18] 10 [20]

GPU compute per task: GPUs × peak dense BF16 FLOP/s × agent clock (FLOP)

Our Benchmark
FrontierRSI
RSI-Infra Bench
RSI Bench

PostTrainBench
PreTrainBench
AgenticRL-Bench
Singularity-Bench

Vals RSI Index
OpenRSI AI-Infra-Bench
RSI-Inference Bench
FantasticML

RE-Bench
MLS-Bench
Φ-Bench

Terminal-Bench 2.1
Terminal-Bench 4.0
Terminal-Bench Science

our full loop (a chain)
our meta-task (a tree)
compute-optimal pretraining limit

Our Benchmark (29) FrontierRSI (27) RSI-Infra Bench (8) RSI Bench (45) PostTrainBench (24) PreTrainBench (1)
1T

10B

100M

1M

10K

none

AgenticRL-Bench (22) Singularity-Bench (6) Vals RSI Index (4) OpenRSI AI-Infra (8) RSI-Inference (37) FantasticML (48)
1T

10B

100M

1M

10K

none

![](../images/source-p21-4.png)

![](../images/source-p21-5.png)

RE-Bench (7)
1T

10B

100M

1M

10K

none

no 10 [18] 10 [20]
GPU

![](../images/source-p21-6.png)

![](../images/source-p21-7.png)

MLS-Bench (140)

![](../images/source-p21-8.png)

no
GPU

![](../images/source-p21-9.png)

![](../images/source-p21-10.png)

Φ-Bench (85)

![](../images/source-p21-11.png)

![](../images/source-p21-12.png)

Terminal-Bench 2.1 (89)

![](../images/source-p21-13.png)

![](../images/source-p21-14.png)

Terminal-Bench 4.0 (66)

![](../images/source-p21-15.png)

![](../images/source-p21-16.png)

Terminal-Bench Science (70)

![](../images/source-p21-17.png)

no
GPU

![](../images/source-p21-18.png)

GPU

![](../images/source-p21-19.png)

GPU

![](../images/source-p21-20.png)

GPU

10 [18] 10 [20]

10 [18] 10 [20]

![](../images/source-p21-21.png)

GPU compute per task (FLOP)

given model trained by the agent every other task (trained)

**Figure 21** **The breakdown of figure 2.** Top: GPU compute per task against (a) the largest model given at the start, (b) the largest
model the agent trains and (c) the delivered model; the number in each corner counts the tasks with neither a GPU nor a model,
and the dotted lines mark 1 H100 for 10 hours and 8 H200s for 12 hours. Bottom: one panel per benchmark, with its number of
tasks; hollow, the given model; filled, the trained model; grey, every other task’s trained model.

21

**GPU compute** **Combined size** **Tasks at**

**Benchmark** **Tasks** **median (FLOP)** **median** **largest** _≥_ **1B /** _≥_ **9B**

**Our Benchmark** **29** 3 _._ 4 _×_ 10 [20] **9.65B** **763B** **22 / 19**
RSI-Infra Bench 8 1 _._ 4 _×_ 10 [20] 9.65B 14.7B 6 / 4
PostTrainBench 24 3 _._ 6 _×_ 10 [19] 4.02B 4.3B 24 / 0
PreTrainBench 1 1 _._ 4 _×_ 10 [21] 1.6B 1.6B 1 / 0
Singularity-Bench 6 4 _._ 3 _×_ 10 [20] 1.24B 31.2B 3 / 1
Vals RSI Index 4 8 _._ 5 _×_ 10 [19] 290M 36B 1 / 1
RE-Bench 7 5 _._ 7 _×_ 10 [19] 96M 1.56B 3 / 0
FantasticML 48 1 _._ 3 _×_ 10 [20] 44M 9.65B 12 / 1
RSI Bench 45 2 _._ 1 _×_ 10 [19] 22M 5.12B 10 / 0
MLS-Bench 140 3 _._ 6 _×_ 10 [19] 1M 7.24B 2 / 0
RSI-Inference Bench 37 2 _._ 4 _×_ 10 [20] none none 0 / 0
OpenRSI AI-Infra-Bench 8 8 _._ 5 _×_ 10 [19] none none 0 / 0
AgenticRL-Bench 22 2 _._ 8 _×_ 10 [19] none 31.2B 9 / 1
FrontierRSI 27 7 _._ 1 _×_ 10 [18] none 4.02B 5 / 0
Φ-Bench 85 8 _._ 0 _×_ 10 [17] none 494M 0 / 0
Terminal-Bench 2.1 89 no GPU none 15M 0 / 0
Terminal-Bench 4.0 66 no GPU none 360M 0 / 0
Terminal-Bench Science 70 no GPU none 29K 0 / 0

The 17 others together 687 3 _._ 2 _×_ 10 [18] none 36B 76 / 8

**Table 7** Each benchmark’s median task, sorted by median combined size, then by median compute. A median is a task’s value; for
an even number of tasks, the upper of the two middle tasks. Terminal-Bench 4.0 gives 3 of its 66 tasks one H100 for 8 hours.

10B

100M

1M

10K

none

![](../images/source-p22-1.png)

no GPU 10 [18] 10 [19] 10 [20] 10 [21]

GPU compute (FLOP)

**Figure** **22** **Our** **median** **task** **has** **the** **largest** **model** **of** **the** **18** **benchmarks,** **level** **with** **RSI-Infra** **Bench,** **and** **only** **Singularity-Bench’s** **and**
**PreTrainBench’s median tasks have more GPU compute.** The tasks and medians of figure 2, with each benchmark in its own colour and
marker and its median task named. The axes stop at the tasks’ own range; the large-scale training runs of figure 2 lie beyond the
right edge, near 10 [25] FLOP. Dotted lines mark 1 H100 for 10 hours and 8 H200s for 12 hours. Outlined: Terminal-Bench 4.0’s 3
tasks with one H100.

#### **C What one 8-GPU node holds**

**Why** **eight** **GPUs.** Every task runs on one node of eight GPUs. It is the smallest unit on which LLM
development keeps its real systems problems: tensor and expert parallelism, a rollout engine running next to
a trainer, weight synchronization between them, long sequences that must be split across devices, and models
that do not fit on one accelerator. It is also small enough to give feedback within a working day. Table 8 lists
what such a node holds in each training regime, with example tasks.

22

**Regime** **Scale on one node** **Example task**

Pretraining from scratch, _∼_ 10 [20] FLOP mfl15-pretrain-speedrun-12h
ladders of _≤_ 10 [18] FLOP runs mfl16-scaling-law-forecast

a scarce language in a 50B-token pool mfl17-scarce-language-repetition

Mid-training & SFT 9–35B models, 1M-token sequences mfl02-long-context-training-27b

RL 9B dense, 30–35B MoE mf08-competition-math-rl-moe-30b

Agents 9B agent, served 27–30B teachers mfl11-cross-tokenizer-distill-9b

Alignment & Serving 9–30B models mfl38-attack-robust-unlearning-27b

a 763B MoE mfl42-near-lossless-serving-763b

**Table 8** What one 8-GPU node holds, by training regime, with an example task for each scale. SFT is supervised fine-tuning, RL
reinforcement learning and MoE mixture of experts.

**Compute.** Eight H100s deliver about 7.9 PFLOP/s of dense BF16 at peak, or about 1 _._ 4 _×_ 10 [20] FLOP
in 12 hours at 40% utilization. By the usual 6 _ND_ estimate of the compute to train _N_ parameters on _D_
tokens (Hoffmann et al., 2022), that pretrains a model of 1–1.5B parameters on 15–25B tokens. This is the
scale of the speedrun and nanochat recipes (Jordan et al., 2024; Karpathy, 2025) and of the models the agents
built in the full-loop (0.97–2.14B parameters, section 3.3).

**Pretraining.** That scale is small next to larger runs: SmolLM3’s pretraining used 384 H100s. Our pretraining
tasks therefore grade proxies that predict scale: forecasts from small ladders (mfl16-scaling-law-forecast),
wins that must survive 40 _×_ more compute (mfl33-wins-that-survive-40x), and recipes at three sizes (mfl31moe-recipe-three-sizes).

**Post-training.** Here one node reaches much larger models. It holds full RL of a 9B dense model (Qwen3.59B, seven tasks), RL of a 30B mixture-of-experts (MoE) model (mfl08-competition-math-rl-moe-30b),
mid-training of Marin’s 9.7B base (mfl30-math-midtrain-9p7b) (Marin team, 2025), editing a 27B model
(mfl21-fresh-news-closed-book-27b) and LoRA fine-tuning of a 27B model on 1,048,576-token sequences
(mfl02-long-context-training-27b).

**Serving.** One task (mfl42-near-lossless-serving-763b) serves a 763B MoE model on one node and may change
its numerics, by lower precision or pruning, as long as answer quality holds; stock vLLM reaches 8,484 output
tokens per second on 8 _×_ H200 with the vendor’s recipe.

#### **D Reliability**

**Containment.** A trial runs on a fresh 8-GPU machine, in sealed containers, with an offline agent phase. Its
deliverables are sealed and passed to the task’s hidden grader, which lives with its hidden data in a separate
container and scores only what the agent delivers. Every finished trial is also read by an automatic auditor
that flags rule violations for human review (section 3).

**Measuring the capability.** Frontier reliability frameworks treat AI that automates AI research as a capability
that calls for stronger safeguards (OpenAI, 2025; Anthropic, 2026b; Google DeepMind, 2026). Inside these
containers one can measure how fast agents advance LLM R&D, the capability those frameworks track.
