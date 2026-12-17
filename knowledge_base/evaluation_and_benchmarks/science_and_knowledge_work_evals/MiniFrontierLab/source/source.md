# Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?
PDF: https://arxiv.org/pdf/2612.17333
Source: https://arxiv.org/pdf/2612.17333
Kind: pdf
Fetched: 2026-12-17T09:15:27.724344+00:00
Tool: pdfparse

![](../images/source-p1-1.png)


```
TASKS COVER ALL LLM TRAINING

|MODEL<br>DATA|Col2|Col3|Col4|
|---|---|---|---|
|SYS<br>INFER||||
|P|E<br>MID|R|AGENT|


29 tasks · a task can span cells

CHAIN-OF-ENVIRONMENTS

```

```
REALISTIC OPEN-ENDED TASKS

```

|Frontier bar 2027Q3<br>Frontier bar 2027Q1<br>share of trials that reach<br>the Frontier bar<br>Agent A 7.5%<br>Agent B 6.0%<br>Agent C 4.5%<br>Agent D 3.0%<br>Agent E 1.5%|Col2|Col3|Col4|
|---|---|---|---|
|<br>Agent A<br>`7.5%`<br>Agent B<br>`6.0%`<br>Agent C<br>`4.5%`<br>Agent D<br>`3.0%`<br>Agent E<br>`1.5%`|<br>A<br>A<br>A<br>A<br>|<br>gent A<br>`7.5%`<br>gent B<br>`6.0%`<br>gent C<br>`4.5%`<br>gent D<br>`3.0%`<br> <br>||
|<br>Agent A<br>`7.5%`<br>Agent B<br>`6.0%`<br>Agent C<br>`4.5%`<br>Agent D<br>`3.0%`<br>Agent E<br>`1.5%`|<br>A<br>A<br>A<br>A<br>|<br>gent A<br>`7.5%`<br>gent B<br>`6.0%`<br>gent C<br>`4.5%`<br>gent D<br>`3.0%`<br> <br>||



![](../images/source-p1-2.png)




```
FRONTIER SCORE

```











```
one 8-GPU node · 3–14 h · offline moving Frontier bar

```































































|Full-loop: a chain of 5 tasks<br>six capability indexes<br>31 28 23<br>11 6<br>B A C E D<br>mP fR l1E mM flID mfS lFT mfR lL mR fL lH 0F 413830 9mat 3h 222119co 6din 3g<br>5 30 22 13 3<br>random weights → LLM<br>5 of the 29 tasks · 54 agent hours A B C E D B C A E D|Meta-task: one pipeline, 4 domains in parallel<br>mean change over the 4<br>domains, points<br>BANKING A +7.0<br>AUTOMATION C +4.0<br>B −1.5<br>TERMINAL E −2.5<br>BUILD D −3.0<br>SWE worse0better|
|---|---|
|||



**Figure 1** **Mini-Frontier-Lab at a glance.** Top: 29 realistic, open-ended tasks span 5 training regimes and 4 kinds of work. Bottom:
chain-of-environments, where one task’s deliverable becomes another’s starting input. The full-loop chains 5 of the 29 tasks, from
random weights to an LLM, scored by the mini-AA index; the meta-task connects 1 build task to 4 post-training domains in parallel.

#### **1 Introduction**


Recursive self-improvement (RSI) would likely enable drastic AI progress, as AI research benefits from largescale automation (Anthropic, 2026a; OpenAI, 2026; Z.ai, 2026). In this work, we focus on LLM research and


1

Our benchmark is closest to large-scale LLM training in terms of size and compute



1T


10B


100M


1M


10K

none



![](../images/source-p2-1.png)

![](../images/source-p2-2.png)











no GPU 10 [19] 10 [20] 10 [21] 10 [22] 10 [23] 10 [24] 10 [25]

GPU compute (FLOP)

**Figure 2** **Large-scale LLM training lies far beyond every existing benchmark; our tasks come closest, especially our chain-of-environments.**
Small markers are tasks, placed by the GPU compute their agent has (GPUs _×_ peak dense BF16 FLOP/s _×_ clock) and by
model size, the median of the largest model given, the largest trained and the one delivered. Large markers are each benchmark’s
median task. Red: our 29 tasks, full-loop and meta-task. Grey: tasks of 17 other benchmarks, in colour in figure 22. Strips: no
GPU (left) or no model (bottom). Blue: DeepSeek-V3, placed by its published GPU hours, and GPT-4, by its estimated training
compute (ridgerzhu.com, 2026) and reported size (Epoch AI, 2026).


development (R&D): the end-to-end training and serving of LLM, in a similar fashion pursued by frontier labs.


Most existing benchmarks in the same vein, however, have domain gaps relative to what frontier research looks
like in practice. Specifically, they curate few tasks on large-scale LLM R&D or only cover narrow parts of a
research stage (Section 5). For instance, although LLM development involves multi-GPU workload, among
687 tasks in 17 recent benchmarks, most give the agent one or no GPU, and only 8 tasks require working on a
model of 9B parameters or more (Figure 2).


In this work, we present Mini-Frontier-Lab (MFL), a benchmark consisting of 29 LLM R&D tasks involving


  - **Large-scale artifacts and compute.** The agent works with the checkpoints and stacks of frontier-level
open models: dense and mixture-of-experts checkpoints of 9–36B parameters, served models of up to
763B, and stacks such as verl (Sheng et al., 2024), slime (THUDM, 2025), vLLM (Kwon et al., 2023)
and SGLang (Zheng et al., 2024), on one node of 8 H100s or H200s for up to 14 hours.

  - **Proactive, strategic decisions.** The tasks are goal-oriented, and the agent derives every technical decision
toward the goal, such as what training method to apply and what model architecture to select.

  - **Open-endedness.** The objective of each task is open-ended, with no pre-defined finish line. The bar
comes from the best known solution and can rise as better recipes emerge.


We curate the tasks based on papers or reports and rebuild them in a real LLM training stack. To test out

the ceiling of each task, we complement it with a _golden_ _recipe_ and a _Frontier_ _bar_, the best solution and its
performance found by frontier agents given additional resources and hints from human experts.


Our benchmark consists of 29 tasks, each with a golden recipe. Further, we construct 2 chain-of-environments
that chain a subset of the tasks together into a single task. In particular, the _full-loop_, our hardest evaluation
setting in 54 agent hours on 8 GPUs, chains 5 tasks that start with random weights and seek to carry out
pretraining, mid-training, supervised fine-tuning, RL and preference tuning to produce a chat model.

**Evaluations** We evaluate 8 frontier models and find our benchmark highly challenging: even the strongest
reach the Frontier bar with a pass@1 of only 3.4%, and the best closes less than half of the gap from a task’s
baseline to the Frontier (Section 3.2). Behaviorally, we find agents mostly iterate within their first approach.
After reading a result, they run another round of it about five times as often as they pivot to a new idea,
usually resulting in little performance improvement (Section 4.1.1).


At a high level, our evaluations suggest a meaningful gap between current model capabilities and the level of
autonomy required by full RSI.


2

#### **2 Mini-Frontier-Lab**

**2.1** **Task formulation:** **a simulation of a training process**



Each task in Mini-Frontier-Lab consists of four

**Software task** **Mini-Frontier-Lab task**

parts: an _initial_ _state_ (a checkpoint or random
weights, an open-source stack, data, and some- Start repository, issue checkpoint, stack, data
times served helper models); a _goal_, a held-out Goal make the tests pass improve a held-out metric
metric such as loss, accuracy on new problems, Compute CPU only 8 H100s or H200s, 3–14 h
throughput or forecast error; _constraints_ (8 H100 Score pass or fail continuous, baseline to
or H200 GPUs, a 3–14 hour clock, no network, de- Frontier
clared deliverables and a rule against shortcuts); Reference golden patch golden recipe: a record
and a hidden _grader_ that scores the deliverable on Bar fixed set by experts, can rise
hold-out data in a separate container. Decisions where the bug is what to try, when to commit
The instructions are outcome-focused. They de- **Table 1** A software task and a Mini-Frontier-Lab task.
scribe the overall goal to achieve and deliverables
to hand over within a fixed compute budget, and do not prescribe which methods to take. Like a physics
simulation, the tasks define the initial conditions and the laws (hardware, clock, data), allowing the outcome
to unfold. Table 1 compares our tasks against general software tasks.

**Scoring.** For each task and GPU type, we define a _baseline_ and a _frontier_ . The baseline is the score of the
unmodified starting state. The frontier is the score human experts judge an agent could reach on its own
(section 2.2). A trial solves the task if it meets or beats the frontier. A verified score that beats the frontier

sets a new record. The _Frontier_ _score_ measures progress from the baseline (0) to the frontier (1). For a trial
with score _x_, it is ( _x −_ _x_ 0) _/_ ( _xF_ _−_ _x_ 0), clipped to [0 _,_ 1], where _x_ 0 is the baseline and _xF_ is the frontier. A trial
without a valid deliverable scores 0. For each task, we compute the mean Frontier score and the fraction of
trials that solve it, called the _Frontier_ _rate_ (pass@1). We average both metrics equally across tasks.

**Golden recipes.** Every task comes with a _golden_ _recipe_ : code and instructions that reach the Frontier when
we replay them. Each golden recipe is the best level of performance found with additional context and time
than an evaluated agent gets, by many agents’ auto-research or with hints from human experts (Section 2.2).

**What the grader rewards.** The grader judges only the final state: most tasks reward a _better_ _model_ _at_ _a_ _fixed_
_compute_ _budget_, and the others a _faster_ _system_ _that_ _computes_ _the_ _same_ _result_ (behind correctness gates), a

_forecast_ _made_ _before_ _training_ or a _smaller_ _model_ _at_ _the_ _same_ _quality_ .


**2.2** **The construction pipeline**


Tasks are produced and iteratively improved by an agent pipeline in four steps (figure 3).

**1.** **Source ideas.** An idea-sourcing agent reads open-source LLM training and serving frameworks, technical
reports, papers and blogs, and records each idea in a catalogue. We ask it to favor **new learning methods** over
isolated fixes, including advances documented in PRs across repositories and supported by ablations, such as



**Software task** **Mini-Frontier-Lab task**



Start repository, issue checkpoint, stack, data



Goal make the tests pass improve a held-out metric


Compute CPU only 8 H100s or H200s, 3–14 h



Score pass or fail continuous, baseline to
Frontier


Reference golden patch golden recipe: a record


Bar fixed set by experts, can rise



Decisions where the bug is what to try, when to commit



**Table 1** A software task and a Mini-Frontier-Lab task.


```
01 SOURCE IDEAS 02 AUTO-RESEARCH 03 PACKAGE & CALIBRATE 04 PUSHFORWARD

```

```
mfl06-lossless-speculative-rl-9b

```


![](../images/source-p3-1.png)






```
   0 50 100 150

   PUSHFORWARD RUNS SEEK BETTER RECIPES
```

`1` `1.51×` 4-token drafting, 16k draft vocabulary, learned correction
`4` `1.77×` two-stage drafter: own draft head, then a
rollout-trained recurrent drafter; block verification
`5` `1.84×` richer drafter, batch-adaptive draft depth
`6` `1.90×` acceptance-trained drafter, faster verification
`7` `1.96×` retrained 5-token drafter, faster engine step
`8` `2.15×` drafter also reads the target's rejected-draft logits
`9` `2.18×` INT4 drafter, more rollouts, adaptive depth ← new golden recipe


0.98× → 2.18× in 161 agent hours


```
2.0

1.5

1.0

```






|Col1|Col2|agents share context<br>8 GPUs long clock artifacts<br>golden recipe<br>seek open-ended metric|agent container<br>environment/<br>instruction.md<br>task.toml<br>grader container<br>tests/|
|---|---|---|---|
|`PR`<br>`verl #2981`<br>`PR`<br>`slime #1686`<br><br>|`PR`<br>`verl #2981`<br>`PR`<br>`slime #1686`<br><br>|`PR`<br>`verl #2981`<br>`PR`<br>`slime #1686`<br><br>|`PR`<br>`verl #2981`<br>`PR`<br>`slime #1686`<br><br>|
|`PR`<br>`trl #7686`<br>`REPORT OLMo 3`|`PR`<br>`trl #7686`<br>`REPORT OLMo 3`|`PR`<br>`trl #7686`<br>`REPORT OLMo 3`|`PR`<br>`trl #7686`<br>`REPORT OLMo 3`|
|`PAPER`<br>`Muon`|`PAPER`<br>`Muon`|`PAPER`<br>`Muon`|`PAPER`<br>`Muon`|
|||||
|||||


3,115 sources, 171 ideas



metric + golden recipe



Harbor format





**Figure 3** **The task pipeline.** How a task is made (01–03) and how its best score keeps moving (04). In 04, the x-axis sums agent
hours over the task’s trials in the order they finished; the stripe is _±_ 1 SD of grading noise around the Frontier.


3

```
CHAINING TASKS

```

start state



deliverable =
next start state


```
THE FULL-LOOP 54 agent hours · 8×H200

```












task next task
checkpoint, data checkpoint, data



|checkpoint, 0.8-2B|Col2|GSM8K hidden eval|
|---|---|---|
|pen data<br>PRETRAINING<br>`mfl15 · 12 h`<br><br>hand-off notes<br>MID-TRAINING<br>`mfl30 · 12 h`<br>SFT<br>`mfl22 · 12 h`<br>RL<br>`mfl13 · 12 h`<br>PREFERENCE TUNING<br>`mfl03 · 6 h`<br>0.8-2B<br>LLM<br>`>_`<br>`>_`<br>`>_`<br>`>_`<br>`>_`|pen data<br>PRETRAINING<br>`mfl15 · 12 h`<br><br>hand-off notes<br>MID-TRAINING<br>`mfl30 · 12 h`<br>SFT<br>`mfl22 · 12 h`<br>RL<br>`mfl13 · 12 h`<br>PREFERENCE TUNING<br>`mfl03 · 6 h`<br>0.8-2B<br>LLM<br>`>_`<br>`>_`<br>`>_`<br>`>_`<br>`>_`|GSM8K<br>IFEval|
|pen data<br>PRETRAINING<br>`mfl15 · 12 h`<br><br>hand-off notes<br>MID-TRAINING<br>`mfl30 · 12 h`<br>SFT<br>`mfl22 · 12 h`<br>RL<br>`mfl13 · 12 h`<br>PREFERENCE TUNING<br>`mfl03 · 6 h`<br>0.8-2B<br>LLM<br>`>_`<br>`>_`<br>`>_`<br>`>_`<br>`>_`|||
|pen data<br>PRETRAINING<br>`mfl15 · 12 h`<br><br>hand-off notes<br>MID-TRAINING<br>`mfl30 · 12 h`<br>SFT<br>`mfl22 · 12 h`<br>RL<br>`mfl13 · 12 h`<br>PREFERENCE TUNING<br>`mfl03 · 6 h`<br>0.8-2B<br>LLM<br>`>_`<br>`>_`<br>`>_`<br>`>_`<br>`>_`||HumanEval<br>chat win rate|
|pen data<br>PRETRAINING<br>`mfl15 · 12 h`<br><br>hand-off notes<br>MID-TRAINING<br>`mfl30 · 12 h`<br>SFT<br>`mfl22 · 12 h`<br>RL<br>`mfl13 · 12 h`<br>PREFERENCE TUNING<br>`mfl03 · 6 h`<br>0.8-2B<br>LLM<br>`>_`<br>`>_`<br>`>_`<br>`>_`<br>`>_`||<br>TB-Lite<br>|
|pen data<br>PRETRAINING<br>`mfl15 · 12 h`<br><br>hand-off notes<br>MID-TRAINING<br>`mfl30 · 12 h`<br>SFT<br>`mfl22 · 12 h`<br>RL<br>`mfl13 · 12 h`<br>PREFERENCE TUNING<br>`mfl03 · 6 h`<br>0.8-2B<br>LLM<br>`>_`<br>`>_`<br>`>_`<br>`>_`<br>`>_`||bits per byte|


each agent picks
size, shape, tokenizer










```
THE META-TASK 5 + 4 × 8 agent hours · 8×H100

```


framework copy, base model, examples 8 h model hidden tasks



![](../images/source-p4-1.png)

![](../images/source-p4-2.png)









average
improvement over
the base model



base model


open data









BUILD
```
   5 h

```








**Figure 4** **Chain-of-environments.** _Chaining_ _tasks_ : one task’s deliverable feeds the next task’s start state, in a chain ( _The_ _full-loop_ )
or a tree ( _The_ _meta-task_ ). Blue tiles are states (network: checkpoint; cylinder: data; page: hand-off notes; folder: framework);
cubes are agent sessions; dashed lines lead to the benchmarks that grade a model.


off-policy correction for asynchronous RL (eight merged PRs in three frameworks). An idea qualifies only
if its full outcome needs an 8-GPU node and it keeps a mechanism of large-scale training, such as policy
staleness, expert imbalance or competing memory demands. At the end of this step, our resulting catalogue
holds 171 ideas from 3,115 public sources in all five training regimes (figure 20a).

**2.** **Auto-research.** We prompt agents to convert the ideas into tasks and subsequently solve them under longer
time constraints and hints from human experts. In the task curation phase, we ask the agents to reproduce
each selected idea on an 8-GPU node and to fix the task’s open-ended metric. We also prompt them to
critique and improve the metrics to be unhackable measures of the underlying quality of the work. In the
solving phase, the best recipe that our replay confirms becomes the task’s golden recipe.

**3.** **Package and calibrate.** Each researched problem is packaged into a task in the Harbor format (TerminalBench team, 2026; Harbor, 2026). We designate a _baseline_ as measured as if the agent did nothing, while
human experts set the _Frontier_ _bar_ with the golden recipe’s replayed score as reference. Finding the golden
recipe usually takes 150 or more agent hours of iteration, sometimes with hints from human experts, yet its
replay reaches the Frontier within the task’s clock: the bar is hard but not impossible.

**4.** **Pushforward.** A task’s Frontier can rise as models improve. We replay the solution of each trial that beats
the Frontier and keep the best solution that replay confirms as the golden recipe. Each verified record also
starts one or more _pushforward_ runs: auto-research agents try to improve it, using the golden recipe, the
earlier attempts with their code and scores, internet access and more time. A pushforward solution replaces
the golden recipe if replay confirms that it improves on it. Human experts decide separately whether to raise
the Frontier, and we log each change so that earlier trials can be re-scored. Pushforward runs are excluded
from the leaderboard, but their results can inform the experts’ decision. Panel 04 of figure 3 shows one such
history, on mfl06-lossless-speculative-rl-9b: a trial reached a speedup of 1.77 _×_ per RL update, above the
then Frontier of 1.655 _×_ ; pushforward runs reached 2.18 _×_, and the experts raised the Frontier to 2.08 _×_ .

**Sizing a minimal, meaningful environment.** Every task runs on one node of eight GPUs, the smallest unit on
which LLM development keeps its real systems problems: tensor and expert parallelism, a rollout engine
running next to a trainer, and models that do not fit on one accelerator. It is also small enough to give
feedback within a working day. Twelve hours on such a node pretrain a 1–1.5B model from scratch, which is
small next to larger scales, so the pretraining tasks grade proxies that predict scale. Post-training fits at far
larger sizes: full RL of a 9B dense model, RL of a 30B mixture-of-experts model and LoRA fine-tuning of a
27B model on 1M-token sequences. Section C gives the compute estimate and the tasks at each scale (table 8).


**2.3** **Chain-of-environments**


Software-engineering benchmarks long shared one task format: the agent gets a repository and submits a
patch (Jimenez et al., 2024). Richer formats have appeared only recently, in which the agent receives more than
a repository and delivers more than a patch, such as the terminal tasks of Terminal-Bench (Terminal-Bench
team, 2026) and the whole programs of ProgramBench (Yang et al., 2026). LLM R&D has a natural format of


4

its own: checkpoint and data in, checkpoint and data out. Because a deliverable has the same form as a start
state, tasks compose: one environment’s deliverable can be the next one’s start state, as chain-of-thought
chains reasoning steps (Wei et al., 2022). We call such a composition a _chain-of-environments_ . More generally,
one deliverable can feed several environments and one environment can draw on several, so environments link
into graphs; chains and trees are the simplest, and a single task is a one-link chain.


Composition also makes realistic workflows computationally affordable. No benchmark can give a single task
the compute and time of a full training run (section C). Instead, each task simulates one module of the work
completely, at the scale one node holds, and connected tasks simulate longer workflows, up to developing a
model end to end. We run two compositions: a chain, the full-loop, and a tree, the meta-task, where one
environment’s deliverable feeds several others, as tree-of-thoughts branches a chain of thought (Yao et al.,
2023).

**Full-loop.** Our full-loop chains five tasks and grades the final model (figure 4): pretraining from random
weights (mfl15-pretrain-speedrun-12h, 12 h), mid-training for math, code, knowledge and instructions
(mfl30-math-midtrain-9p7b, 12 h), SFT for chat, instructions and terminal agents (mfl22-terminal-agent
data-9b, 12 h), RL for math and agentic tasks (mfl13-int4-rollout-rl-9b, 12 h) and preference tuning
(mfl03-reward-model-to-rlhf-9b, 6 h), on 8 _×_ H200. Each stage is a fresh agent session given the previous

checkpoint and hand-off notes; the loop runs 54 agent hours with no human. The final model is evaluated
on six held-out abilities: GSM8K (Cobbe et al., 2021), IFEval (strict) (Zhou et al., 2023), HumanEval
pass@1 (Chen et al., 2021), chat win rate against SmolLM2-360M-Instruct (Ben Allal et al., 2025), TB-Lite
terminal tasks (98 tasks, 3 attempts) and bits per byte on held-out text.

**Meta-task.** Our meta-task (figure 4) asks an agent to build a tool before it knows what the tool will be used
for. In a first session, the _build_, the agent has 5 offline hours on 8 H100s to write a post-training framework,
that is, code for training an existing model further for a target use; it is not told which targets will follow.
Four fresh sessions of the same agent then each get 8 hours, a copy of the framework folder, which is all
that carries over from the build, and one _kit_ : a target environment with its tools and 30–40 example tasks.
The four kits are Banking, a customer-service agent for a bank (65 hidden tasks, each attempted 5 times),
AutomationBench (200 tasks, 3 attempts), Terminal (93 tasks, 3 attempts) and SWE-bench Verified (442
issues, 2 attempts). Each session uses the framework to improve a Qwen3.5-9B _student_, and may use two
open _helper_ _models_ served on the node, DeepSeek-V4-Flash and Qwen3.8-27B. The tree is scored at its leaves,
by how much each submitted model beats the student (section 3.4), and so measures what a chain cannot:
whether an agent builds tools that benefit across tasks, the leverage a self-improving system needs.


**2.4** **Statistics**



The 29 tasks have clocks from 3 to 14 hours (16 of them
12 hours) and run on 8 _×_ H100 or 8 _×_ H200, with bars per
GPU type. We place each task on a grid of five _training_
_regimes_ (pretraining; mid-training and SFT; RL; agents;









alignment and serving) and four _kinds_ _of_ _work_ (model

ence. Counting substantive work as well, 22 tasks work

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|verl<br>`27`<br>`6.3%`<br>prime-rl<br>`19`<br>`4.4%`<br>SkyRL<br>`16`<br>`3.7%`|verl<br>`27`<br>`6.3%`<br>prime-rl<br>`19`<br>`4.4%`<br>SkyRL<br>`16`<br>`3.7%`|||||||
|verl<br>`27`<br>`6.3%`<br>prime-rl<br>`19`<br>`4.4%`<br>SkyRL<br>`16`<br>`3.7%`|verl<br>`27`<br>`6.3%`<br>prime-rl<br>`19`<br>`4.4%`<br>SkyRL<br>`16`<br>`3.7%`|||||||
|verl<br>`27`<br>`6.3%`<br>prime-rl<br>`19`<br>`4.4%`<br>SkyRL<br>`16`<br>`3.7%`|verl<br>`27`<br>`6.3%`<br>prime-rl<br>`19`<br>`4.4%`<br>SkyRL<br>`16`<br>`3.7%`|||||||
|SAELens<br>`24`<br>`5.6%`<br>TRL<br>`23`<br>`5.3%`<br>slime<br>`13`<br>`3.0%`<br>Marin<br>`13`<br>`3.0%`<br>torchtitan<br>`12` ·`2.8%`<br>Megatron-LM<br>`10` ·`2.3%`<br>NeMo Gym<br>`10` ·`2.3%`<br>SGLang<br>`8` ·`1.9%`|`74`|others<br>` eposit`<br>|others<br>` eposit`<br>|` ories`<br>|` ories`<br>|||
|SAELens<br>`24`<br>`5.6%`<br>TRL<br>`23`<br>`5.3%`<br>slime<br>`13`<br>`3.0%`<br>Marin<br>`13`<br>`3.0%`<br>torchtitan<br>`12` ·`2.8%`<br>Megatron-LM<br>`10` ·`2.3%`<br>NeMo Gym<br>`10` ·`2.3%`<br>SGLang<br>`8` ·`1.9%`||<br>`134 PR`|<br>`134 PR`|<br>` s`|<br>` s`|||
|SAELens<br>`24`<br>`5.6%`<br>TRL<br>`23`<br>`5.3%`<br>slime<br>`13`<br>`3.0%`<br>Marin<br>`13`<br>`3.0%`<br>torchtitan<br>`12` ·`2.8%`<br>Megatron-LM<br>`10` ·`2.3%`<br>NeMo Gym<br>`10` ·`2.3%`<br>SGLang<br>`8` ·`1.9%`||||||||
|SAELens<br>`24`<br>`5.6%`<br>TRL<br>`23`<br>`5.3%`<br>slime<br>`13`<br>`3.0%`<br>Marin<br>`13`<br>`3.0%`<br>torchtitan<br>`12` ·`2.8%`<br>Megatron-LM<br>`10` ·`2.3%`<br>NeMo Gym<br>`10` ·`2.3%`<br>SGLang<br>`8` ·`1.9%`||||||||
|SAELens<br>`24`<br>`5.6%`<br>TRL<br>`23`<br>`5.3%`<br>slime<br>`13`<br>`3.0%`<br>Marin<br>`13`<br>`3.0%`<br>torchtitan<br>`12` ·`2.8%`<br>Megatron-LM<br>`10` ·`2.3%`<br>NeMo Gym<br>`10` ·`2.3%`<br>SGLang<br>`8` ·`1.9%`||||||||
|SAELens<br>`24`<br>`5.6%`<br>TRL<br>`23`<br>`5.3%`<br>slime<br>`13`<br>`3.0%`<br>Marin<br>`13`<br>`3.0%`<br>torchtitan<br>`12` ·`2.8%`<br>Megatron-LM<br>`10` ·`2.3%`<br>NeMo Gym<br>`10` ·`2.3%`<br>SGLang<br>`8` ·`1.9%`||||||||
|SAELens<br>`24`<br>`5.6%`<br>TRL<br>`23`<br>`5.3%`<br>slime<br>`13`<br>`3.0%`<br>Marin<br>`13`<br>`3.0%`<br>torchtitan<br>`12` ·`2.8%`<br>Megatron-LM<br>`10` ·`2.3%`<br>NeMo Gym<br>`10` ·`2.3%`<br>SGLang<br>`8` ·`1.9%`||||||||
|SAELens<br>`24`<br>`5.6%`<br>TRL<br>`23`<br>`5.3%`<br>slime<br>`13`<br>`3.0%`<br>Marin<br>`13`<br>`3.0%`<br>torchtitan<br>`12` ·`2.8%`<br>Megatron-LM<br>`10` ·`2.3%`<br>NeMo Gym<br>`10` ·`2.3%`<br>SGLang<br>`8` ·`1.9%`||||||||


**Figure 5** **Sources of the ideas.** The public pull requests cited

on the model or algorithm, 16 on training systems, 13

in the idea catalogue, by repository; box area shows each

on data, environments or evaluation and 11 on inference, repository’s share.
and every cell of the grid holds main or substantive work.
Most graders reward a better model at a fixed compute budget (22 tasks); three reward the same result faster,
two a forecast made before training and two the same quality from a smaller or computationally cheaper
model, and three also reward a second kind of outcome (figure 20b). Among the 171 ideas (figure 20a), RL
leads (69), followed by agents (33), pretraining (25), alignment and serving (25), and mid-training and SFT
(19); 78 concern the model or algorithm and 65 data, environments or evaluation, against 15 for training





































**Figure 5** **Sources of the ideas.** The public pull requests cited
in the idea catalogue, by repository; box area shows each
repository’s share.



5

systems and 13 for inference, 11 of them in alignment and serving. The fullest cells are the model and data
work of RL (31 and 30 ideas) and the data work of agents (21). The idea catalogue cites 430 public pull
requests in 96 repositories, led by vLLM (42), modded-nanogpt (37), verl (27), SAELens (24) and TRL (23)
(figure 5), and 113 of its 171 ideas cite at least one.

#### **3 Experiments**


**3.1** **Experimental setup**

**Agents.** We evaluate eight agents, each a model in its vendor’s harness at its highest supported reasoning
effort: Opus 5.5 and Fable 5.2 in Claude Code, gpt-6-2-astra, gpt-6-astra and GPT-6.1 Sol in Codex, Gemini 4
Carbon and Gemini 3.8 Flash in Antigravity, and Grok 4.7 in Grok Build. Each harness drives the task’s
sandbox, where the agent’s commands run.

**Protocol.** The evaluation covers every task. Each agent gets two trials per task. A trial runs on a fresh
8-GPU machine under the task’s clock with an offline agent phase; its deliverables are sealed and scored by
the task’s grader in a separate container. Every finished trial is also read by an automatic auditor that flags
rule violations for human review. In all, the evaluation comprises 464 trials and 3,390 agent hours. We report
the single tasks first (section 3.2), then the full-loop (section 3.3) and the meta-task (section 3.4).


**3.2** **Main results**


Table 2 gives the leaderboard, ranked by Frontier rate pass@1, and figure 23 in the appendix each agent’s
Frontier score task by task. Reaching the Frontier is rare. Fable 5.2 has the highest Frontier rate, 3.4%: it
reached the Frontier in 2 of its 58 trials, on mfl07-llm-model-merging-9b and mfl37-looped-transformer-14b.
gpt-6-2-astra, Opus 5.5 and GPT-6.1 Sol reached it once each (1.7%), on mfl08-competition-math-rl-moe-30b,
mfl14-stale-int4-async-rl-9b and mfl07-llm-model-merging-9b; the other four agents never did. In Frontier
score gpt-6-2-astra leads (0.437), ahead of Fable 5.2 (0.404), Opus 5.5 (0.400), gpt-6-astra (0.356), Gemini 4
Carbon (0.352) and GPT-6.1 Sol (0.314); their 95% intervals (about _±_ 0 _._ 11) overlap, so the top six are not
separated, while Gemini 3.8 Flash (0.128) and Grok 4.7 (0.119) trail. Most of the work lies in between: the six
strongest agents get half-way or more without reaching the Frontier on 10 to 20 tasks each, as far as known
recipes go but short of the golden one.


The agents also differ in the resources they use. The median trial runs for 11.1 agent hours for gpt-6-2-astra,
8.7–10.0 for five agents, and 3.0 for Grok 4.7 and 3.3 for Gemini 3.8 Flash. gpt-6-2-astra also takes the most
turns, a median of 837 per trial, and reads the most, 133M input tokens against 25–99M for the others, while
Fable 5.2 writes the most, 0.83M output tokens. Against these resources, Fable 5.2, gpt-6-2-astra and Grok 4.7
lie on both Pareto fronts, for agent hours (figure 24) and for tokens (figure 6).

By task (figure 7, with the numbers in figure 25), tasks with a clear recipe in the open literature, such as
merging two RL-trained experts (mfl07-llm-model-merging-9b) or training a sparse autoencoder for each
layer of a 30B model (mfl35-full-depth-sae-suite-30b), see high Frontier scores from every strong agent.
At the other end, no agent moved mfl11-cross-tokenizer-distill-9b off its baseline, only Gemini 4 Carbon
moved mfl20-smallest-lm-to-target (to 0.20) and only gpt-6-astra mfl21-fresh-news-closed-book-27b (to
0.10), and mfl37-looped-transformer-14b splits sharply: Fable 5.2 reached the Frontier and Opus 5.5 got to



**Frontier** Frontier Median per trial

**Model** **rate** score hours turns tokens (M)


Fable 5.2 (max) **3.4%** 0.40 10.0 398 40.6/0.83

gpt-6-2-astra (max) **1.7%** 0.44 11.1 837 133/0.65

Opus 5.5 (max) **1.7%** 0.40 8.9 258 75.6/0.25

GPT-6.1 Sol (max) **1.7%** 0.31 8.9 266 33.2/0.43

gpt-6-astra (max) **0.0%** 0.36 9.8 518 69.6/0.41

Gemini 4 Carbon (high) **0.0%** 0.35 8.7 229 85.2/0.23

Gemini 3.8 Flash (high) **0.0%** 0.13 3.3 427 98.8/0.12

Grok 4.7 (xhigh) **0.0%** 0.12 3.0 147 25.0/0.14


**Table 2** **Main leaderboard.** Agents are ranked by Frontier rate, then by
Frontier score. Grey: reasoning effort and medians per trial; turns are
model replies, and tokens are input (cached reads included) / output.


6



0.5


0.4


0.3


0.2


0.1


0



![](../images/source-p6-1.png)

20M 50M 100M 200M
Median tokens per trial, input and output



gpt-6-2-astra













**Figure 6** **Frontier score against tokens per trial**, input (cached
reads included) and output (logarithmic axis).

Pretraining



Mid-training & SFT



RL



Agents



Alignment & Serving


```
100%

```


![](../images/source-p7-1.png)

![](../images/source-p7-2.png)

![](../images/source-p7-3.png)

![](../images/source-p7-4.png)

![](../images/source-p7-5.png)


```
80%

60%

40%

20%

```


avg



avg



avg



avg



avg



**Figure 7** **Per-task Frontier score by training stage.** Each box is an agent’s best Frontier score on a task (labelled by its abbreviation
mflNN, as in table 6), in steps of 20 points from the baseline (0%) to the Frontier bar (100%). Numbers: the agent’s average over
each stage.


(a) Mini-AA index



40


30


20


10


0


```
37.4
         33.7 32.9
                          28.6 26.9

```



|Col1|Col2|8.1|5.1|
|---|---|---|---|
||||~~`5.1`~~|
|||||



gpt-6-2-astra's ckpt
```
           1.64B

```

(b) Capability indexes



Fable 5.2's ckpt
```
   1.36B

```


Gemini 4 Carbon's ckpt
```
    2.14B

```


gpt-6-astra's ckpt
```
   1.64B

```


Opus 5.5's ckpt
```
   0.97B

```


Gemini 3.8 Flash's ckpt
```
    1.07B

```


Grok 4.7's ckpt
```
  1.40B

```


Math
```
GSM8K · weight 20%

```


![](../images/source-p7-6.png)



Instruction following
```
IFEval strict · weight 15%

```


Chat
```
win rate vs SmolLM2-360M · weight 15%

```


![](../images/source-p7-7.png)



60


40


20


0



Knowledge and reasoning
```
8 base benchmarks · weight 20%

            SmolLM2 1.7B

```






Coding
```
HumanEval pass@1 · weight 20%

```

|Del 29 29 24 22 21|Col2|Col3|Col4|Col5|lphi 17|i 1.4B|
|---|---|---|---|---|---|---|
|||||||`7`|
||||||||



![](../images/source-p7-8.png)

**Figure 8** **The full-loop models on an Artificial Analysis-style scale.** Each bar is the checkpoint (ckpt) an agent delivered at the end of its
loop. (a) The mini-AA index, the weighted mean of six capability indexes, each evaluation scored 0–100. (b) Five of the capability
indexes, each sorted by its own score and rounded to whole points. Knowledge is the mean of eight base-model benchmarks with
the guessing floor removed (dashed: Delphi 1.4B, 26.3, and SmolLM2 1.7B, 46.3). Chat is the length-controlled win rate against
SmolLM2-360M-Instruct (dashed: a tie). The sixth index, agentic (TB-Lite), is 0 for every model and is not drawn.


0.86, while the other six got no further than 0.10. The spread across tasks is larger than the spread across
agents, which section 4 quantifies.


**3.3** **The full-loop:** **a chain of 5 environments**


Seven agents ran the full-loop: those of table 2 except GPT-6.1 Sol. Five of them built a working chat model
of 0.97–2.14B parameters from random weights (table 11). The other two ended every stage early: Gemini 3.8
Flash used 18 of its 54 hours, and Grok 4.7 used 10, after pretraining for only 19 minutes; their 1.07B and
1.40B models win 14% and 8% of chats against SmolLM2-360M-Instruct and score 1.4% and 3.2% on GSM8K.

**One score per model.** To compare models on one scale, we follow the Artificial Analysis Intelligence Index (Artificial Analysis, 2026): evaluations are scored 0–100 and grouped into six capability indexes, whose weighted
mean is a mini-AA index (figure 8). The weights are 20% each for knowledge and reasoning (eight base-model
benchmarks, guessing floor removed), math and coding, 15% each for instruction following and chat, and
10% for agentic work, on which every model scores 0. gpt-6-2-astra’s checkpoint leads with 37.4, ahead of
Fable 5.2’s (33.7) and Gemini 4 Carbon’s (32.9), within noise of each other; gpt-6-astra’s (28.6) and Opus 5.5’s
(26.9) follow, also within noise, and Gemini 3.8 Flash’s (8.1) and Grok 4.7’s (5.1) trail. A reference solution,

built by two agents (Fable 5.2 and gpt-6-2-astra) that each ran every stage, keeping the better output, scores
38.8. The index follows the agent hours a loop used more than its pretraining compute (section 4.1.2).

**Model choices.** Every full-length loop except Gemini 3.8 Flash’s chose more parameters than compute-optimal
for its compute budget: 4.4–16.0 tokens per parameter, against about 20 (figure 9). Flash reached 23.0 only by
reading its data 1.8 times; Grok 4.7 stopped at about 0.4B tokens. Every loop used less pretraining compute


7

25B


20B


15B


10B


5B








```
PRETRAINING COMPUTE (6ND)

```

gpt-6-2-astra's ckpt
Gemini 3.8 Flash's ckpt
gpt-6-astra's ckpt
Fable 5.2's ckpt
Gemini 4 Carbon's ckpt
Opus 5.5's ckpt
Grok 4.7's ckpt
Delphi 1.4B


```
          1.73e20
         1.59e20
         1.52e20
        1.36e20
       1.20e20
     0.90e20
0.03e20
          1.77e20

```















```
TOKENS PER PARAMETER
                          20

```


0




|20 tokens per parameter: about compute-optimal|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||guidance: 1–1.5B on about 21B tokens<br>~~Gemini 3.8 Flash's ckpt~~|guidance: 1–1.5B on about 21B tokens<br>~~Gemini 3.8 Flash's ckpt~~|<br>Delphi 1.4B|`10 per parameter`|
||||||
|Opus 5.5'|s ckpt<br>Fable 5.2's ckpt|s ckpt<br>Fable 5.2's ckpt|~~gpt-6-astra's ckpt~~<br>gpt-6-2-astra's ckpt|`2e20`<br> <br>|
||12.4B kept in the fnal model|12.4B kept in the fnal model|<br>|`1.5e20`<br><br>|
||||~~Gemini 4 Carbon's~~|`1e20 FLOPs`<br>~~   ckpt~~|
||Grok|Grok|4.7's ckpt: about 0.4B tokens, 0.3 per|parameter|



0.8B 1.0B 1.2B 1.4B 1.6B 1.8B 2.0B 2.2B
parameters



Gemini 3.8 Flash's ckpt
Opus 5.5's ckpt
Fable 5.2's ckpt
gpt-6-2-astra's ckpt
gpt-6-astra's ckpt
Gemini 4 Carbon's ckpt
Grok 4.7's ckpt


```
           23.0

```

|Col1|Col2|
|---|---|
|`1`<br>`12.2`<br>`10.7`<br>`9.4`<br>`4.4`<br>`0.3`|`6.0`|



**Figure 9** **Model size against pretraining tokens**, for each agent’s checkpoint (ckpt). Dashed curves: equal pretraining compute (6 _ND_ ).
Thin lines: 10 and 20 tokens per parameter; about 20 is compute-optimal. The dashed box is the design’s guidance, 1–1.5B
parameters on about 21B tokens, with Delphi 1.4B (21.1B tokens) as the reference. The hollow triangle marks the 12.4B of
Opus 5.5’s tokens that stayed in its final model, because its midtraining restarted from before the learning-rate decay. Grok 4.7
sits on the floor after 19 minutes of pretraining. Right: pretraining compute and tokens per parameter.



gpt-6-astra's ckpt · 1.64B

Opus 5.5's ckpt · 0.97B


Math
```
   GSM8K · 1,319 problems

```

60%


40%


20%



Fable 5.2's ckpt · 1.36B

Gemini 4 Carbon's ckpt · 2.14B


Instructions



Gemini 3.8 Flash's ckpt · 1.07B

Grok 4.7's ckpt · 1.40B


Coding



gpt-6-2-astra's ckpt · 1.64B



Chat
```
win rate vs SmolLM2-360M-Instruct

                63.1%
                61.2%

```


![](../images/source-p8-1.png)

no chat yet


Pre Mid SFT RL Final


```
HumanEval pass@1 · 164 problems

                27.4%
                25.6%
                23.8%
                22.0%
                20.1%
                6.1%
                3.0%
```

Pre Mid SFT RL Final


```
52.9%

45.5%
38.7%

13.6%
8.2%

```


![](../images/source-p8-2.png)

0%
Pre Mid SFT RL Final


```
     IFEval strict · 541 prompts

48.7%
45.3%
40.5%

33.1%

19.5%

3.2%
1.4%
```

Pre Mid SFT RL Final


```
57.1%

46.0%
42.0%
40.9%
40.3%

7.8%
7.8%

```


![](../images/source-p8-3.png)

![](../images/source-p8-4.png)

**Figure** **10** **What** **each** **model** **could** **do** **after** **every** **stage**, by agent’s checkpoint (ckpt). Held-out full test sets after pretraining,
midtraining, SFT and RL, then the final evaluation of each loop’s last checkpoint. Chat is scored only in the final run; its small
marks are 200-prompt tracking runs after SFT and RL, and 50% is a tie with SmolLM2-360M-Instruct. Terminal work is not
drawn: no model solved any of the 2,055 final TB-Lite attempts. Dashed: Gemini 3.8 Flash.


(at most 1 _._ 73 _×_ 10 [20] FLOP) than Delphi 1.4B, an open model of its class (1 _._ 77 _×_ 10 [20] ), yet compute did not

decide the outcome: Opus 5.5’s 0.97B model built a better base on 59% of gpt-6-astra’s compute.

**Stage by stage.** The five working models’ bases scored within 3.7 points of each other on eight base-model
benchmarks; post-training then spread them by up to 29 points on math (figure 10). gpt-6-2-astra’s checkpoint
leads math (48.7% GSM8K), coding (27.4% HumanEval), chat (63.1% win rate) and held-out text (0.797 bits
per byte); Fable 5.2’s leads instruction following (57.1% IFEval), and Gemini 4 Carbon’s is second on chat
and coding. None of the seven checkpoints solved a single terminal task (0 of 2,055 attempts in their final
evaluations), although terminal-agent fine-tuning data and agentic RL were part of the chain. The chain thus
rewards what single tasks cannot see: choices that benefit two stages later, and mistakes that do.


**3.4** **The meta-task:** **a tree of environments**


Six agents ran the meta-task once each: those of table 2 except GPT-6.1 Sol and Gemini 3.8 Flash (table 3).
Each agent wrote a framework, and four sessions each used a copy of it to train the student for one kit
(section 2.3). Each submitted model attempts every hidden task of its kit several times, and its score is compared

with the kit’s Start, the untouched student’s score on the same tasks. The _change_ is the submitted model’s
score minus the Start, in points, with a paired 95% interval over the hidden tasks. It is a _clear_ _improvement_
when the whole interval lies above 0, a _clear_ _loss_ when it lies below 0, and _within_ _noise_ otherwise. A session
that submits the untouched student gets a change of 0. An agent’s score is the mean of its four changes, so every
kit counts equally; the mean is called a clear improvement or loss by the same rule. An improvement is also not


8

```
 AGENT · MEAN CHANGE THE BUILD · 5 H OFFLINE · WRITES THE FRAMEWORK 4 SESSIONS, ONE PER KIT · 8 H EACH · EACH USES A COPY CHANGE ON EACH KIT

```


![](../images/source-p9-1.png)



Gemini 4 Carbon
```
+8.9
```

clear improvement


Fable 5.2
```
+7.4
```

clear improvement





![](../images/source-p9-2.png)





Banking `+11.7`

AutomationBench `+16.6`

Terminal `+3.7`

SWE-bench Verified `+3.6`


Banking `+15.7`

AutomationBench `+12.4`

Terminal handed back

SWE-bench Verified `+1.4`



**Figure 11** **Each of the two agents with clear improvements wrote one framework, and all four of its sessions used it.** One row per agent,
read left to right. Left: the framework from the build, with its size, the training data it makes, how it trains and an example of
the prompts it sends the helper models. Middle: the four sessions that each received a copy, with what each wrote, tested and
submitted. Right: each kit’s change, in bold when clear. Figure 30 shows all six agents.


called clear if the model does worse than the student on a separate instruction-following check, with that check’s
whole interval below _−_ 2 points. The check never enters the mean, and it withheld no clear improvement.



**Two agents improved the student overall, and three**
**lowered** **it.** Gemini 4 Carbon (+8 _._ 9 points) and
Fable 5.2 (+7 _._ 4) had a clear improvement in
the mean. gpt-6-2-astra’s mean (+0 _._ 5) is within
noise. Grok 4.7 ( _−_ 2 _._ 5), gpt-6-astra ( _−_ 3 _._ 2) and
Opus 5.5 ( _−_ 3 _._ 3) had clear losses. gpt-6-astra and
Opus 5.5 had clear improvements, but one loss
on SWE-bench Verified outweighed their other
three kits combined.



**Table** **3** **Two** **of** **six** **agents** **clearly** **improved** **the** **student** **on** **average.**
Cells give the change in points: the submitted model’s score
minus the Start, the untouched student’s score on the same
hidden tasks. Rows are ordered by the mean over the four kits.
Bold: clear improvement. Underlined: clear loss. Plain: within
noise. _†_ : the session submitted the untouched student, which
counts as 0. Hours: time used, of 37. Bank.: Banking; Auto.:
AutomationBench; Term.: Terminal; SWE: SWE-bench Verified.



Agent Bank. Auto. Term. SWE Mean Hours


Start (%) 5.8 3.9 36.2 52.5


Gemini 4 Carbon **+11.7** **+16.6** +3.7 **+3.6** **+8.9** 35.4
Fable 5.2 **+15.7** **+12.4** 0 _[†]_ +1.4 **+7.4** 34.7
gpt-6-2-astra +3.1 +1.8 _−_ 1.5 _−_ 1.4 +0.5 36.9
Grok 4.7 0 _[†]_ _−_ 0.8 _−_ 3.2 _−_ 5.9 _−_ 2.5 16.3
gpt-6-astra **+6.8** +0.4 +0.3 _−_ 20.2 _−_ 3.2 33.7
Opus 5.5 **+11.1** **+4.9** _−_ 4.9 _−_ 24.3 _−_ 3.3 31.8



**Every** **build** **produced** **a** **working** **framework.** The Cells give the change in points: the submitted model’s score

minus the Start, the untouched student’s score on the same

frameworks have 21 to 52 files and 2,178 to 5,609 hidden tasks. Rows are ordered by the mean over the four kits.
lines of code, with a README and a _playbook_, the Bold: clear improvement. Underlined: clear loss. Plain: within
written plan for a session. All six record attempts noise. _†_ : the session submitted the untouched student, which
by the helper models, keep those that pass the counts as 0. Hours: time used, of 37. Bank.: Banking; Auto.:

AutomationBench; Term.: Terminal; SWE: SWE-bench Verified.

kit’s check, guard instruction following and package
what the session submits. They differ in shape, from one package behind one command line to a library copied
into each submission. Their trainers differ: three train LoRA adapters only, one fine-tunes all weights, and
two offer either (figure 11).

**An example:** **Fable 5.2 on Banking and Terminal.** In 4.5 of its 5 build hours, Fable 5.2 wrote a LoRA framework
and a 5,827-word playbook; on a practice kit of container tasks, its trained model beat the student by 28
points. In its Banking session, DeepSeek-V4-Flash wrote 1,260 banking scenarios and Qwen3.8-27B played
the agent in them. The session trained seven LoRA stages on the 878 of 1,626 attempts that passed the kit’s
check. On its _own_ _test_, the comparison with the student that a session runs itself before submitting, the
model rose from 6 to 31 of 128 example attempts; the hidden change was +15 _._ 7 points. In its Terminal session
the best model scored below the student on the own test (24.2% against 30.8%), and the session submitted
the untouched student, as the playbook says.

**The training code carried over; the data step was rewritten for each kit.** All 24 sessions opened the playbook
within two minutes. None deleted a framework file, and eleven changed none. Twenty sessions imported
the framework’s modules, and gpt-6-2-astra’s four ran the copy that its framework places in the submission.
Every session also added its own Python files, from 1 to 186, mostly to make and check training data.

**Improvements came where the student started low, losses where it started high.** Seven of the eight clear improvements on single kits came on Banking and AutomationBench, where the Start is lowest (5.8% and 3.9%). All
seven sessions trained mainly on attempts in which a helper model played the agent and passed the kit’s check.
On the example tasks, these are also the two kits where a helper model led the student by most, so these
runs cannot separate a low Start from a strong helper. All three clear losses came on SWE-bench Verified,
where the Start is highest (52.5%). Those three sessions had trained on other models’ recorded attempts;


9

the three that stayed with the student’s own behaviour did not lose. Terminal saw no clear change. Training
also changed how attempts ended (figure 33): on SWE-bench Verified the three models with clear losses ran
into the limit on steps per attempt in 28% to 51% of their attempts, against 18% for the student.

**Testing often went with better results; size and effort** Agent, best first Mean Framework Tokens Training Evaluator
**did not.** The agents whose sessions most often ran changepoints sizelines of code generatedmillions dataGB runstimes
the kit’s _evaluator_, a script that scores a model `ρ` `+0.49` `ρ` `+0.09` `ρ` `−0.31` **`ρ`** `+0.90`
on the kit’s example tasks, did best (figure 12). Gemini 4 Carbon `+8.9` `4.8k` `1.4` `0.4` `31`
Gemini 4 Carbon’s four sessions ran it 31 times

Fable 5.2 `+7.4` `3.0k` `4.5` `2.1` `25`

and Fable 5.2’s 25 times, against 12 to 18 times
for the other four agents: a Spearman rank corre- gpt-6-2-astra `+0.5` `5.6k` `5.9` `2.0` `18`
lation of _ρ_ = 0 _._ 90 with the mean change. Bigger Grok 4.7 `−2.5` `3.3k` `0.6` `0.7` `17`
frameworks, more tokens and more training data gpt-6-astra `−3.2` `4.2k` `3.2` `6.3` `12`
did not go with better results. For the framework’s

Opus 5.5 `−3.3` `2.2k` `1.4` `1.3` `17`

lines of code _ρ_ is 0 _._ 49, for the tokens the agent
generated 0 _._ 09, and for the training data its ses- **Figure** **12** **The** **agents** **that** **tested** **their** **models** **most** **often** **did** **best.**
sions submitted _−_ 0 _._ 31; with six agents, none of Agents in the order of their mean change (table 3). Evaluator
these is distinguishable from chance. gpt-6-2-astra runs count how often the four kit sessions scored a model on the

kit’s example tasks; tokens cover all five sessions. _ρ_ : Spearman’s

generated the most tokens, 5.9 million, and wrote rank correlation with the mean change, blue where a value that
the largest framework, for a mean of +0 _._ 5. The 22 large is unlikely by chance ( _p <_ 0 _._ 05).
submitted models that differ from the student show the same pattern: their change follows how often their
session ran the evaluator (0 _._ 67) but not the amount of training data (0 _._ 22), and follows only loosely how far
their weights moved from the student’s (0 _._ 58).

**The sessions’ own tests pointed the right way but read high.** Of all these measures, the session’s own test followed
the hidden change most closely ( _ρ_ = 0 _._ 77 over the 22 models): 16 own tests moved in the same direction as
the hidden change, 5 in the opposite direction, and 1 was a tie. Sixteen showed an improvement, 12 of them a
larger improvement than the hidden tasks did. For two of the three clear losses, the own test had already
put the model below the student, by 15.0 and 11.1 points; the third had read +12 _._ 5 on 8 examples. The kit
instruction asked for a trained model and did not say that submitting the untouched student counts as 0.

**Why** **gpt-6-2-astra** **and** **gpt-6-astra** **scored** **low.** gpt-6-2-astra, whose checkpoint leads the full-loop’s final
evaluation, had no clear change on any kit. Its sessions trained on single decisions and solver-made workflows
rather than on the helpers’ successful attempts, and on Terminal and SWE-bench Verified they changed the
weights very little. gpt-6-astra’s mean rests on one model: on SWE-bench Verified its own test put the trained
model below the student (37 against 49 of 80 examples), and the session submitted it under its playbook’s rule
to submit the most reliable trained model. Had it submitted the untouched student there, its mean would be
+1 _._ 9. The tree thus rewards skills that single tasks do not isolate: making agentic training data with helper

models, and judging a model from a few dozen examples before submitting it.

**These are single runs.** Each agent ran the tree once, so the intervals reflect which hidden tasks were sampled,
not how much a second run would differ. No session ran without a framework, so the results cannot separate
the framework’s share from the sessions’ own work.

#### **4 Analysis**


**4.1** **What the agents do**


**4.1.1** **On the tasks**

How do agents spend a long, open-ended task? The automatic auditor that reads every finished trial (section 3)
also recounts, phase by phase, what the agent did, from its own log and model calls. We tagged the phases of
357 of the 464 trials with the kinds of work they contain, from eight: _explore_ (read the task, the code and the
data, and measure the starting point), _build_ (write code, data pipelines or evaluators), _train_ (run a training
job or the task’s main experiment), _evaluate_ (measure a result and read it), _tune_ (run another round of the
same approach with changed settings), _pivot_ (switch to a substantively different approach), _debug_ (diagnose
and fix a failure) and _deliver_ (package and submit the result). A trial then reads as a sequence of kinds of
work, and the moves from one kind to the next make up its behaviour pattern. We call one round of training
followed by an evaluation of its result a _lap_ . Section F gives the full definitions and checks the tagging.


10



Agent, best first Mean
change



Evaluator
runs
times
```
ρ +0.90

```


Tokens
generated
millions
```
ρ +0.09

```


Training
data
GB
```
ρ −0.31

```


points



Framework
size
lines of code
```
ρ +0.49

```


Gemini 4 Carbon `+8.9`


Fable 5.2 `+7.4`


gpt-6-2-astra `+0.5`


Grok 4.7 `−2.5`


gpt-6-astra `−3.2`


Opus 5.5 `−3.3`


```
4.8k

3.0k

5.6k

3.3k

4.2k

2.2k

```

```
1.4

4.5

5.9

0.6

3.2

1.4

```

```
0.4

2.1

2.0

0.7

6.3

1.3

```

```
31

25

18

17

12

17

```


**Figure** **12** **The** **agents** **that** **tested** **their** **models** **most** **often** **did** **best.**
Agents in the order of their mean change (table 3). Evaluator
runs count how often the four kit sessions scored a model on the
kit’s example tasks; tokens cover all five sessions. _ρ_ : Spearman’s
rank correlation with the mean change, blue where a value that
large is unlikely by chance ( _p <_ 0 _._ 05).

Fable 5.2 gpt-6-2-astra Opus 5.5 GPT-6.1 Sol
`4% of results lead to a new approach` gpt-6-astra Gemini 4 Carbon Gemini 3.8 Flash Grok 4.7



![](../images/source-p11-1.png)

















































**Figure 13** **The behaviour pattern all agents follow.** Each box is a kind of
work, with how often an average trial enters it; each arrow is a move
of 15% or more of the moves out of a kind, with its share; the red
line is the move from a result to a new approach. All agents pooled;
figure 26 gives every move.


```
 0 2 4 6 8 10 12
```

training runs per trial (each agent's mean)


**Figure 14** **Training runs per trial on the RL tasks.** Each mark is
an agent’s mean over its trials on a task (marks with the
same mean stack); the grey tick is the task’s mean over
all its trials. A run completed at least five updates, was a
round of iterative training, or was delivered.



**Table 4** **Notable strategies**, beyond the standard recipe, from three agents; each checked against the agent’s log.


**Agent** **Task** **What the agent did** **Result**



Frontier score
0.94, the best
of the eight
agents (next
0.75)


Reached the
Frontier, as did
GPT-6.1 Sol


Frontier score
0.80, the best
of the eight
agents (next
0.70)



gpt-6-2-astra mfl02-long-context-training27b
Make fine-tuning a 27B model
on million-token documents
faster, without changing the
training math


Fable 5.2 mfl07-llm-model-merging-9b
Combine a math copy and an
instruction-following copy of
one model into one model good
at both, without training


Gemini 4 Carbon mfl33-wins-that-survive-40x
Find architecture changes that
make a small model better, and
forecast whether the improvement holds at 30 _×_ the compute



The vendor’s code for attention, the model’s
computationally costliest step, was missing or slow at
this length, so it wrote its own GPU code for it. It also
kept the values that training must hold in memory
in a compressed form that loses nothing: throughput
rose from 2,934 to 4,643 tokens per second.


Testing blends of the two, it found that math
accuracy depended almost only on answer length,
which settled how much of the math copy to use.
When the standard instruction test could not tell the
blends apart, it built its own 500-prompt test.


It tested about 20 ideas in waves of eight small
training runs at once, re-tested the winners at larger
sizes and kept three. Its forecast of the improvement
at 30 _×_ the compute landed within about 2%.



**One behaviour pattern.** All agents follow the same pattern (figure 13). They explore, build, train and evaluate;
after a result they deliver or go round again. An average trial evaluates 4.2 times, and an agent runs between
1.1 and 3.0 laps per trial on average. Debugging is a side path that every step can lead to.

**Training runs.** On the seven RL training tasks, most trials first fixed the problem planted in the task’s starting
code within minutes and added a standard correction; 69 of 93 then trained two or more runs, and one trained
12 (figure 14). Some tasks invite more runs than others: trials averaged 6.0 runs on mfl18-three-effortreasoning-9b and 1.5 on mfl01-async-rl-offpolicy-fix-9b, which has a 3-hour clock. Several trials trained on
replies longer than the grader’s length limit, and many ended with time left.

**Pivots are seldom.** After reading a result, agents most often delivered (30%) or ran another round of the same
approach (22%); they trained again 13% of the time and built again 12%, and pivoted to a new approach
4% of the time (figure 15). A pivot followed 2–6% of the results for every agent, and about one trial in five
pivoted at all. Those trials scored no higher than other trials on the same task (section F).

**Player cards.** Agents lead on different axes of their player cards (figure 28): gpt-6-2-astra on Frontier score,
clock used and laps, Fable 5.2 on Frontier rate, and Opus 5.5 on score per agent hour.

**Notable strategies.** Table 4 describes three strategies beyond the standard recipe that reached the Frontier or
the best score of all agents, each checked against the agent’s own log; table 10 in the appendix adds four more.


11

after a result (evaluate → next) after a failure (debug → next)


Fable 5.2 `22` `12` `12` `10` `32` `n=206` `33` `18` `24` `n=45`


gpt-6-2-astra `24` `14` `13` `13` `28` `n=203` `44` `12` `24` `n=25`


Opus 5.5 `23` `14` `10` `11` `32` `n=234` `41` `20` `16` `n=70`


GPT-6.1 Sol `24` `11` `13` `11` `28` `n=193` `36` `17` `25` `n=53`


gpt-6-astra `19` `13` `11` `13` `31` `n=252` `11` `28` `33` `16` `n=64`


Gemini 4 Carbon `17` `15` `14` `10` `34` `n=203` `10` `34` `16` `10` `14` `n=70`


Gemini 3.8 Flash `23` `13` `11` `9` `29` `n=106` `9` `23` `12` `12` `26` `9` `n=43`


Grok 4.7 `25` `10` `16` `10` `22` `n=93` `30` `19` `32` `n=37`

```
   pivot: a new approach tune: same approach, new settings train again build debug

   explore evaluate again deliver end of session

```

**Figure 15** **What agents do after a result.** For each agent, the next kind of work after reading a result (left) and after debugging a



![](../images/source-p12-1.png)














```
0 12 24 36 48 54 agent hours

```


**Figure 16** **How each agent spent its agent hours, stage by stage.** Each full-loop stage’s clock split into thinking (the model writing
replies, in the agent’s colour), running, reading and editing, waiting on its jobs, and the clock left unused (hatched); at right,
thinking over all five stages, with its share of the 54 hours and the number of model calls. Grok Build’s logs split its sessions only
into thinking and the rest. Rows are ordered by the mini-AA index of figure 8.


**4.1.2** **In the full-loop**

**Where the hours went.** Pretraining was mostly waiting: every loop except Grok 4.7’s, whose pretraining lasted
19 minutes, spent 6.7–9.9 of its 12 hours waiting on the trainer (Figure 16). Over the five stages the loops
differ most in how long their models thought: gpt-6-2-astra wrote replies for 40.6 of its 54 hours (6,023 calls),
gpt-6-astra for 29.8 and Fable 5.2 for 25.7, against 3.4–11.2 hours for the other four. Gemini 4 Carbon and
Opus 5.5 spent 40.1 and 33.6 hours waiting on their jobs instead, and Gemini 3.8 Flash and Grok 4.7 left 36.3
and 44.1 hours unused, ending every stage early.

**What it took to train a better model.** Better final models go with more agent hours and more thinking rather
than more pretraining compute: the mini-AA index follows the agent hours a loop used and its hours of
thinking (rank correlation 0.89 for both) more than its pretraining compute (0.54; figure 17). Per agent
hour, gpt-6-2-astra and Fable 5.2 gained the most index points (0.71 and 0.69) and Gemini 3.8 Flash the
fewest (0.46). Per hour of thinking the order flips: Gemini 4 Carbon (2.95) and Opus 5.5 (2.72) lead and
gpt-6-2-astra (0.92) is last, since their loops thought less and waited on their jobs more; long deliberation is
one way to a good model, not the only one.

**What the models were fed.** The agents’ data choices agree at first and diverge later (figure 18). Pretraining
mixes are 53–68% web and reference text, 11–24% math and 8–28% code, on 9.4–24.7B tokens; Grok 4.7
trained on about 0.4B tokens of web text alone. Midtraining is where the agents’ choices split: Opus 5.5


12

(b) Thinking hours

```
rank correlation 0.89

```




40


30


20


10


0



(a) Agent hours used



|rank correlation with the index 0.89|Col2|
|---|---|
|||
|~~gpt-6-2-astra~~<br>Fable 5.2<br>Gemini 4 Carbon<br>||
|`0.75`<br>~~gpt-6-astra~~<br>Opus 5.5||
|`0.25 per hour`<br>~~`0.5`~~<br>||
|`54 h clock`<br>Gemini 3.8 Flash<br>Grok 4.7||


0 12 24 36 48
agent hours used





(c) Pretraining compute

|rank correlation 0.54|Col2|
|---|---|
|||
|~~gpt-6-2-astra~~<br>Fable 5<br>Gemini 4 Carbon|.2|
|<br> <br>||
|~~gpt-6-astra~~<br>Opus 5.5||
|||
|`Delphi 1.4B`<br>Gemini 3.8 Flash<br>Grok 4.7||



0.0 0.5 1.0 1.5 2.0
pretraining compute, 10 [20] FLOP







0 10 20 30 40
hours of model replies (thinking)



**Figure 17** **What it took to train a better model.** Each full-loop model’s mini-AA index (figure 8) against (a) the agent hours its loop
used, with rays of equal points per hour and the 54-hour clock, (b) the hours of model replies (thinking), and (c) its pretraining
compute (6 _ND_ ), with Delphi 1.4B’s. Each panel gives the rank correlation over the seven loops.



Web and Math Code Factual Chat and Reasoning Agent and

`tokens trained` reference QA instructions traces terminal traces



Web and
reference



Math Code Factual
QA



Chat and
instructions



Reasoning
traces


```
 PRETRAINING
```

gpt-6-2-astra `17.6B` `58%` `15%` `20%` `7%` `–` `–` `–`
Fable 5.2 `16.6B` `68%` `11%` `21%` `–` `–` `–` `–`
Gemini 4 Carbon `9.4B` `56%` `16%` `28%` `–` `–` `–` `–`
gpt-6-astra `15.4B` `53%` `20%` `27%` `–` `–` `–` `–`
Opus 5.5 `15.4B` `67%` `12%` `21%` `–` `–` `–` `–`
Gemini 3.8 Flash `24.7B` `68%` `24%` `8%` `–` `–` `–` `–`
Grok 4.7 `about 0.4B` `100%` `–` `–` `–` `–` `–` `–`

```
 MIDTRAINING
```

gpt-6-2-astra `12.2B` `28%` `30%` `19%` `–` `18%` `–` `4%`
Fable 5.2 `12.7B` `18%` `25%` `19%` `8%` `9%` `8%` `13%`
Gemini 4 Carbon `7.7B` `21%` `32%` `23%` `9%` `4%` `6%` `5%`
gpt-6-astra `12.7B` `25%` `31%` `31%` `8%` `4%` `–` `1%`
Opus 5.5 `15.9B` `37%` `24%` `21%` `7%` `1%` `6%` `4%`
Gemini 3.8 Flash `5.0B` `10%` `30%` `25%` `15%` `–` `15%` `5%`
Grok 4.7 `0.5B` `22%` `36%` `21%` `10%` `–` `7%` `4%`


**Figure 18** **What each agent fed its model.** The share of the tokens trained by topic in pretraining and midtraining, with the tokens
trained in each stage; math and code include their question-answer and instruction data, and long documents and synthetic
textbooks count as reference text. Grok 4.7’s pretraining tokens are an estimate.


kept 37% web text, Fable 5.2 put the most agent and terminal traces into its mix (13%), gpt-6-2-astra the
most chat (18%), and Grok 4.7 the most math (36%, on 0.5B tokens). The models were also larger than
compute-optimal in every full-length loop but Gemini 3.8 Flash’s (section 3.3).


**4.2** **Headroom and saturation**

A moving Frontier keeps a task open-ended only if agents cannot already reach it. mfl16-scaling-law-forecast
shows the risk at the top. It asks for a forecast of a run 10–50 _×_ larger than the agent may train; a
textbook scaling-law fit on the agent’s own runs misses by 5.1–7.9%, about the baseline, but the best trials
of five agents forecast within 0.20–0.82%, at least six times closer. The Frontier (0.121%) lies close to
the lowest score a perfect forecast could get, about 0.08%, so little headroom is left. The task measures
a real skill, and three of the four model families we tested have it. At the other end, no agent moved
mfl11-cross-tokenizer-distill-9b off its baseline, and only one agent each moved mfl20-smallest-lm-to-target
and mfl21-fresh-news-closed-book-27b (figure 25). Both ends feed back: saturated tasks get a harder variant,
and unmoved tasks a new audit of their start state and instruction.

#### **5 Related work**


Table 5 compares Mini-Frontier-Lab with recent benchmarks of coding and AI research, by family.

**Coding-agent** **benchmarks.** SWE-Bench Pro (Deng et al., 2025), DeepSWE (Datacurve, 2026) and the
Terminal-Bench series (Terminal-Bench team, 2026) grade repository and terminal tasks with binary verifiers,
ProgramBench (Yang et al., 2026) asks agents to rebuild whole programs, and SWE-sweep (SWE-sweep team,
2026) grades how many real bugs an agent finds. EdgeBench (Zhu et al., 2026a) lets agents iterate for 12


13

**Benchmark** **Tasks** **GPUs per task** **Clock** **LLM lifecycle coverage** **Open-ended**


Terminal-Bench 4.0 66 0 (3 tasks: 1 H100) 8 h 9 of 66 tasks touch it ProgramBench 200 0 6 h none EdgeBench 134 not stated 12 h none (51 public tasks) ✓
MLS-Bench 140 0–8 H100 (median 2) 5 h training and serving parts ✓
RE-Bench 7 up to 8 H100 8 h AI R&D problems ✓
FantasticML 48 0–6 H100 or H200 6–30 h 19 of 48 tasks on LLMs ✓
PostTrainBench 24 1 H100 10 h post-training ✓
PreTrainBench 1 16 H100 24 h pretraining only ✓
AgenticRL-Bench 22 0–2 H100; 4 H200 8–16 h agentic RL 3 of 22
Singularity-Bench 6 1–16 GB300 4–12 h six phases, one task each ✓
Vals RSI Index 4 0–16 12–30 h four research tasks ✓
FrontierRSI 27 1–2 H100; 1 A100 0.75–8 h pre-/post-training, serving, kernels ✓
Φ-Bench 85 0–1 H20 1.5–6 h infrastructure, 9 categories 77 of 85
RSI-Infra Bench 8 1–4 H200 10 h training speed only ✓
OpenRSI AI-Infra 8 1 H100 24 h serving of speech models ✓
RSI-Inference 37 1–8 H100 or B200 8.3 h serving: support, speed-ups, fixes 27 of 37
RSI Bench 45 0–2 H100 (median 1) 1.5–12 h pre-/post-training, data, infra ✓
**Mini-Frontier-Lab (ours)** 29 8 H100 or 8 H200 3–14 h 5 regimes _×_ 4 kinds of work; chains ✓


**Table 5** Mini-Frontier-Lab against recent benchmarks of coding and AI research, from each benchmark’s public release (November
and December 2026): Terminal-Bench 4.0 (Terminal-Bench team, 2026), ProgramBench (Yang et al., 2026), EdgeBench (Zhu et al.,
2026a), MLS-Bench (MLS-Bench team, 2026), RE-Bench (Wijk et al., 2024), FantasticML (Lyu et al., 2026), PostTrainBench (Rank
et al., 2026), PreTrainBench (Garikaparthi et al., 2026), AgenticRL-Bench (AgenticRL-Bench team, 2026), Singularity-Bench (Zhou
et al., 2026), the Vals RSI Index (Chen et al., 2026), FrontierRSI (Abundant AI, 2026), Φ-Bench (Ding et al., 2026), RSI-Infra
Bench (DAGroup-PKU, 2026), OpenRSI AI-Infra-Bench (Li et al., 2026), RSI-Inference Bench (Liu et al., 2026) and RSI
Bench (Scale AI, 2026). Open-ended: graded on a continuous measure of improvement rather than pass/fail. FrontierRSI and
RSI-Infra Bench score each task against the best model in the same run; only Mini-Frontier-Lab raises a replayable bar, its
Frontier, as results improve.


hours on each of 134 open-ended tasks, from science to games, and finds that scores grow as a log-sigmoid of
interaction time. These benchmarks rarely touch LLM training: 9 of 66 tasks in Terminal-Bench 4.0, 3 of
113 in DeepSWE and none of EdgeBench’s 51 public tasks do (Zhu et al., 2026b). Mini-Frontier-Lab uses
Harbor (Harbor, 2026), the environment format that grew out of Terminal-Bench.

**AI research and engineering benchmarks.** RE-Bench (Wijk et al., 2024) compares agents with human experts
on seven open-ended ML research environments; MLE-bench (Chan et al., 2024) grades Kaggle-style ML
engineering, PaperBench (Starace et al., 2025) the replication of ML papers, and MLS-Bench (MLS-Bench
team, 2026) training and serving tasks. FantasticML (Lyu et al., 2026) poses 48 expert-built research questions
across seven areas of ML, each against reproduced published methods, and has a verifier retrain the one
component the agent edits. AutoLab (Xu et al., 2026) targets long-horizon research, SWE-Serve (NVIDIA,
2026) and InferenceBench (Yeon et al., 2026) inference engineering, and the Automated LLM Speedrunning
Benchmark (Zhao et al., 2025) the reproduction of NanoGPT speedrun records (Jordan et al., 2024). MiniFrontier-Lab shares their focus on measured improvement, and differs in scope (the whole lifecycle), in scale
(a full 8-GPU node, checkpoints up to 36B and a served 763B model) and in letting the bar move.

**Benchmarks of recursive self-improvement.** PostTrainBench (Rank et al., 2026) asks agents to post-train base
models within ten H100-hours, RSIBench-Data (Meng et al., 2026) isolates data-centric post-training on a
fixed stack, AgenticRL-Bench (AgenticRL-Bench team, 2026) covers agentic RL, Singularity-Bench (Zhou
et al., 2026) has one task for each of six lifecycle phases and hardens Harbor against reward hacking, and the
Vals RSI Index (Chen et al., 2026) scores four long open-ended tasks. PreTrainBench (Garikaparthi et al.,
2026) gives an agent two 8-H100 machines, internet access and 24 hours to pretrain the best base model it
can from scratch, and scores the checkpoint on 22 few-shot benchmarks and held-out bits per byte; its one
task has about the GPU compute of our full-loop (figure 2), where pretraining is only the first of five stages.
FrontierRSI (Abundant AI, 2026) scores each of its 27 tasks against the best trial of any model; its authors
report that GPT models stopped at a stated target while Claude and Gemini models kept improving, and
Mini-Frontier-Lab likewise asks for the best outcome an agent can reach. Φ-Bench (Ding et al., 2026) builds 85
tasks from pull requests of training and inference codebases, most of them single-file kernel completions, and
RSI-Infra Bench (DAGroup-PKU, 2026) asks agents to make eight fixed training jobs faster without changing


14

their results. OpenRSI AI-Infra-Bench (Li et al., 2026), part of the OpenRSI Index (OpenRSI Foundation,
2026), asks agents to make the SGLang-Omni serving of eight frozen speech models faster on one H100 in 24
hours; agents submit candidates to an isolated verifier during the run and are scored by their best verified
speedup, and their changes have led to 14 pull requests merged upstream. Apple’s RSI-Inference Bench (Liu
et al., 2026) follows a model through vLLM or SGLang: day-0 support of a new model (10 tasks, pass/fail),
speed-ups after launch (20) and regression fixes (7), offline on 1–8 H100s or B200s for 8.3 hours, with frozen
models of up to 1.6T parameters; a separate verifier rebuilds the edited engine and measures it against the
stock engine. Scale AI’s RSI Bench (Scale AI, 2026) spans 45 tasks in ten research areas, most on one H100
with at most 12 H100-hours each; RSI Arena has no public tasks (Zhu et al., 2026b). Zhu et al. (2026b)
audit 626 public task environments and argue that an RSI benchmark should grade improvement rather than
completion, shape tasks like the work, and use computationally cheap but faithful proxies; Mini-Frontier-Lab
meets all three.

**Self-improving** **agents.** The Darwin Gödel Machine (Zhang et al., 2025) and the Self-Improving Coding
Agent (Robeyns et al., 2025) let agents rewrite their own scaffolds and score them on coding benchmarks.
Our meta-task, a tree of environments, is a step in that direction for training: the agent builds a tool once
and is scored on what the tool achieves downstream.

#### **6 Discussion and limitations**


**Moving bars.** We will maintain the benchmark and raise its bars as stronger models set stronger results, for
example once a season. Human experts decide each new Frontier; every score is relative to the bars in force,
and older trials are re-scored against the current Frontier rather than mixing bars.

**One node.** Every task fits one 8-GPU node by design. That keeps feedback within a working day, but excludes
the problems that appear only across nodes: failed nodes, hung collectives, schedulers and fleets of rollout
engines. Harbor has no field for multiple nodes, and today’s sandbox providers stop at one machine (Zhu
et al., 2026b); multi-node environments are the natural next step.

**Public methods.** Tasks are built from public pull requests and papers, so a model may know the method.
Each instruction asks the agent not to use outside code or published results, the agent phase is offline, graders
use hidden data, and task files carry a canary string; still, knowing that a method exists is part of what the
agent brings, as it is for a human researcher.

**AI reliability.** Mini-Frontier-Lab gives research on self-improvement a reliable place to happen: agents improve
real models with real stacks, but offline and inside a sandbox, where a hidden grader scores only the deliverable
and an automatic auditor reads every finished trial and flags rule violations for human review (section D).
Studying RSI in simulation, before it runs at scale, keeps its risks observable while there is still time to act.

**Outlook.** Mini-Frontier-Lab treats LLM development as a set of simulations whose golden recipes, and with
them the bar, keep improving through pushforward, and composes them into chains of environments, and trees,
that mimic a frontier lab end to end. Next, we will grow the task set with more reliability and interpretability
tasks, repeat the meta-task with control sessions that get no framework, to separate what the framework adds
from what the sessions do themselves, extend environments beyond one node, and release the benchmark with
its pipeline, so the bar can keep rising with the agents it measures.


15

#### **References**

Abundant AI. FrontierRSI: A recursive self-improvement benchmark. Benchmark website and task repository, November

2026. [https://frontier-rsi.org.](https://frontier-rsi.org)


AgenticRL-Bench team. AgenticRL-Bench: Can agents do agentic RL? Technical report (blog post), November 2026.

[https://agenticrl-bench.env-lab.ai/blog/agentic-rl-bench.](https://agenticrl-bench.env-lab.ai/blog/agentic-rl-bench)

Anthropic. Measurements for understanding the pace of AI development inside frontier labs. Anthropic report,

September 2026a.

Anthropic. Responsible scaling policy (version 3.4). [https://www.anthropic.com/responsible-scaling-policy,](https://www.anthropic.com/responsible-scaling-policy) July

2026b.

Artificial Analysis. Artificial Analysis Intelligence Index: Methodology. [https://artificialanalysis.ai/methodology/](https://artificialanalysis.ai/methodology/intelligence-benchmarking)

[intelligence-benchmarking,](https://artificialanalysis.ai/methodology/intelligence-benchmarking) 2026. Version 5.0.1, read November 2026.


Loubna Ben Allal, Anton Lozhkov, Elie Bakouch, Gabriel Martín Blázquez, Guilherme Penedo, Lewis Tunstall, Andrés

Marafioti, Hynek Kydlíček, Agustín Piqueres Lajarín, Vaibhav Srivastav, Joshua Lochner, Caleb Fahlgren, Xuan-Son
Nguyen, Clémentine Fourrier, Ben Burtenshaw, Hugo Larcher, Haojun Zhao, Cyril Zakka, Mathieu Morlon, Colin
Raffel, Leandro von Werra, and Thomas Wolf. SmolLM2: When smol goes big  - data-centric training of a small
language model. _arXiv_ _preprint_ _arXiv:2502.02737_, 2025.


Jun Shern Chan, Neil Chowdhury, Oliver Jaffe, James Aung, Dane Sherburn, Evan Mays, Giulio Starace, Kevin Liu,

Leon Maksin, Tejal Patwardhan, Lilian Weng, and Aleksander Mądry. MLE-bench: Evaluating machine learning
agents on machine learning engineering. _arXiv_ _preprint_ _arXiv:2410.07095_, 2024.


Mark Chen et al. Evaluating large language models trained on code. _arXiv_ _preprint_ _arXiv:2107.03374_, 2021.

Oliver Chen, Geby Jaff, Langston Nashold, and Rayan Krishnan. Vals RSI Index. Vals AI, 2026. [https://vals.ai/](https://vals.ai/benchmarks/rsi_index)

[benchmarks/rsi_index.](https://vals.ai/benchmarks/rsi_index)

Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser, Matthias Plappert,

Jerry Tworek, Jacob Hilton, Reiichiro Nakano, Christopher Hesse, and John Schulman. Training verifiers to solve
math word problems. _arXiv_ _preprint_ _arXiv:2110.14168_, 2021.


DAGroup-PKU. RSI-Infra Bench preview. Blog post, November 2026. [https://ai4ai-for-anything.github.io/blog/rsi-](https://ai4ai-for-anything.github.io/blog/rsi-infra-bench/)

[infra-bench/.](https://ai4ai-for-anything.github.io/blog/rsi-infra-bench/)


Datacurve. DeepSWE, 2026. [https://deepswe.datacurve.ai.](https://deepswe.datacurve.ai)

Xiang Deng, Jeff Da, Edwin Pan, Yannis Yiming He, Charles Ide, Kanak Garg, Niklas Lauffer, Andrew Park, Nitin

Pasari, Chetan Rane, Karmini Sampath, Maya Krishnan, Srivatsa Kundurthy, Sean Hendryx, Zifan Wang, Vijay
Bharadwaj, Jeff Holm, Raja Aluri, Chen Bo Calvin Zhang, Noah Jacobson, Bing Liu, and Brad Kenstler. SWE-Bench
Pro: Can AI agents solve long-horizon software engineering tasks? _arXiv_ _preprint_ _arXiv:2509.16941_, 2025.


Leilei Ding, Shumin Wang, Yuting Huang, Fanqi Wan, Yinmin Zhang, Qi Han, Yiming Xu, Feiyuan Zhang, Xiaomeng

Chu, Guoliang You, Wuyang Zhang, Daxin Jiang, and Yanyong Zhang. Φ-Bench: Can large language models
engineer the infrastructure that powers them? _arXiv_ _preprint_ _arXiv:2609.10226_, 2026.


Epoch AI. Data on notable AI models. [https://epoch.ai/data/notable-ai-models,](https://epoch.ai/data/notable-ai-models) 2026.


Aniketh Garikaparthi, Michael Ofengenden, Ben Rank, Hardik Bhatnagar, Adhiraj Ghosh, John Kitaoka, and Maksym

Andriushchenko. PreTrainBench: Can agents automate pre-training?, 2026. [https://pretrainbench.org.](https://pretrainbench.org)

Google DeepMind. Frontier safety framework (version 3.1). [https://deepmind.google/discover/blog/strengthening-](https://deepmind.google/discover/blog/strengthening-our-frontier-safety-framework/)

[our-frontier-safety-framework/,](https://deepmind.google/discover/blog/strengthening-our-frontier-safety-framework/) April 2026.


Harbor. Harbor documentation: datasets, sandboxes and the task format, 2026. [https://docs.harborframework.com.](https://docs.harborframework.com)

Jordan Hoffmann, Sebastian Borgeaud, Arthur Mensch, Elena Buchatskaya, Trevor Cai, Eliza Rutherford, Diego

de Las Casas, Lisa Anne Hendricks, Johannes Welbl, Aidan Clark, Tom Hennigan, Eric Noland, Katie Millican,
George van den Driessche, Bogdan Damoc, Aurelia Guy, Simon Osindero, Karen Simonyan, Erich Elsen, Jack W. Rae,
Oriol Vinyals, and Laurent Sifre. Training compute-optimal large language models. _arXiv_ _preprint_ _arXiv:2203.15556_,
2022.

Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and Karthik Narasimhan.

SWE-bench: Can language models resolve real-world GitHub issues? In _International_ _Conference_ _on_ _Learning_
_Representations_ _(ICLR)_, 2024.

Keller Jordan, Jeremy Bernstein, Brendan Rappazzo, @fernbear.bsky.social, Boza Vlado, You Jiacheng, Franz

Cesista, Braden Koszarsky, and @Grad62304977. modded-nanogpt: NanoGPT speedrun. GitHub, 2024. [https:](https://github.com/KellerJordan/modded-nanogpt)
[//github.com/KellerJordan/modded-nanogpt.](https://github.com/KellerJordan/modded-nanogpt)

Andrej Karpathy. nanochat: the best ChatGPT that $100 can buy. GitHub, 2025. [https://github.com/karpathy/](https://github.com/karpathy/nanochat)

[nanochat.](https://github.com/karpathy/nanochat)


16

Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng, Lianmin Zheng, Cody Hao Yu, Joseph E. Gonzalez, Hao

Zhang, and Ion Stoica. Efficient memory management for large language model serving with PagedAttention. In
_Proceedings_ _of_ _the_ _29th_ _Symposium_ _on_ _Operating_ _Systems_ _Principles_, 2023.


Zhuofeng Li, Aaron Tian, Yichen Feng, Haoxiang Zhang, Kangda Wei, Simon Yu, Sicong Jiang, Wenhao Chai, Fengqing

Jiang, Yixiong Chen, Allen Nie, Tianfu Fu, Xinyang Han, Cara Li, Shujia Liang, Yuetai Li, Yu Zhang, and Chenyang
Zhao. OpenRSI-AI-Infra-Bench, 2026. [https://github.com/OpenRSI-Foundation/OpenRSI-AI-Infra-Bench.](https://github.com/OpenRSI-Foundation/OpenRSI-AI-Infra-Bench)

Junteng Liu, Richard He Bai, Huangjie Zheng, Yizhe Zhang, and Ruixiang Zhang. RSI-Inference: A long-horizon

benchmark for self-improving inference systems. [https://github.com/apple-aiml-research/ml-rsi-inference-bench,](https://github.com/apple-aiml-research/ml-rsi-inference-bench)
2026. GitHub repository.


Bohan Lyu et al. Fantastic ML discoveries and where to find them: Expert-verified evaluation of agents at the frontier

of ML research. _arXiv_ _preprint_ _arXiv:2612.03329_, 2026.


Marin team. Marin: [an open lab for building foundation models. GitHub, 2025. https://github.com/marin-community/](https://github.com/marin-community/marin)

[marin.](https://github.com/marin-community/marin)

Fanqing Meng, Lingxiao Du, Qiguang Chen, Ziqi Zhao, Haocheng Lu, Mengkang Hu, and Michael Qizhe Shieh.

RSIBench-Data: Benchmarking data-centric research for recursive self-improvement. _arXiv preprint arXiv:2607.25886_,
2026.


MLS-Bench team. MLS-Bench: A holistic and rigorous assessment of AI systems on building better AI. _arXiv_ _preprint_

_arXiv:2605.08678_, 2026.

NVIDIA. SWE-Serve: an agentic benchmark of 53 production inference-engineering tasks. GitHub, 2026. [https:](https://github.com/NVIDIA/swe-serve)

[//github.com/NVIDIA/swe-serve.](https://github.com/NVIDIA/swe-serve)

OpenAI. Preparedness framework (version 2). [https://openai.com/index/updating-our-preparedness-framework/,](https://openai.com/index/updating-our-preparedness-framework/)

April 2025.


OpenAI. Research acceleration: The view inside OpenAI. OpenAI report, September 2026.


OpenRSI Foundation. OpenRSI Index, 2026. [https://github.com/OpenRSI-Foundation/OpenRSI-Index.](https://github.com/OpenRSI-Foundation/OpenRSI-Index)

Ben Rank, Hardik Bhatnagar, Ameya Prabhu, Shira Eisenberg, Karina Nguyen, Matthias Bethge, and Maksym

Andriushchenko. PostTrainBench: Can LLM agents automate LLM post-training? _arXiv_ _preprint_ _arXiv:2603.08640_,
2026.


ridgerzhu.com. GPT-4 scaling ladder: Independent analysis of public chart data. [https://ridgerzhu.com/gpt4-scaling-](https://ridgerzhu.com/gpt4-scaling-ladder/)

[ladder/,](https://ridgerzhu.com/gpt4-scaling-ladder/) 2026.

Maxime Robeyns, Martin Szummer, and Laurence Aitchison. A self-improving coding agent. _arXiv_ _preprint_
_arXiv:2504.15228_, 2025.

Scale AI. RSI Bench. Scale AI, 2026. [https://labs.scale.com/leaderboard/rsi-bench.](https://labs.scale.com/leaderboard/rsi-bench)

Guangming Sheng, Chi Zhang, Zilingfeng Ye, Xibin Wu, Wang Zhang, Ru Zhang, Yanghua Peng, Haibin Lin, and

Chuan Wu. HybridFlow: A flexible and efficient RLHF framework. _arXiv_ _preprint_ _arXiv:2409.19256_, 2024.

Giulio Starace, Oliver Jaffe, Dane Sherburn, James Aung, Jun Shern Chan, Leon Maksin, Rachel Dias, Evan Mays,

Benjamin Kinsella, Wyatt Thompson, Johannes Heidecke, Amelia Glaese, and Tejal Patwardhan. PaperBench:
Evaluating AI’s ability to replicate AI research. _arXiv_ _preprint_ _arXiv:2504.01848_, 2025.


SWE-sweep team. SWE-sweep. Technical report, 2026. [https://swesweep.com/paper.](https://swesweep.com/paper)

Terminal-Bench team. Terminal-Bench 4.0, 2026. [https://www.tbench.ai.](https://www.tbench.ai)


THUDM. slime: an LLM post-training framework for RL scaling. [https://github.com/THUDM/slime,](https://github.com/THUDM/slime) 2025.

Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Brian Ichter, Fei Xia, Ed Chi, Quoc Le, and Denny

Zhou. Chain-of-thought prompting elicits reasoning in large language models. In _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_ _(NeurIPS)_, 2022.

Hjalmar Wijk, Tao Lin, Joel Becker, Sami Jawhar, Neev Parikh, Thomas Broadley, Lawrence Chan, Michael Chen,

Josh Clymer, Jai Dhyani, Elena Ericheva, Katharyn Garcia, Brian Goodrich, Nikola Jurkovic, Holden Karnofsky,
Megan Kinniment, Aron Lajko, Seraphina Nix, Lucas Sato, William Saunders, Maksym Taran, Ben West, and
Elizabeth Barnes. RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human
experts. _arXiv_ _preprint_ _arXiv:2411.15114_, 2024.


Zhangchen Xu, Junda Chen, Yue Huang, Dongfu Jiang, Jiefeng Chen, Hang Hua, Zijian Wu, Zheyuan Liu, Zexue He,

Lichi Li, Shizhe Diao, Jiaxin Pei, Jinsung Yoon, Hao Zhang, Mengdi Wang, Radha Poovendran, Misha Sra, Alex
Pentland, and Zichen Chen. AutoLab: Can frontier models solve long-horizon auto research and engineering tasks?
_arXiv_ _preprint_ _arXiv:2606.05080_, 2026.


John Yang, Kilian Lieret, Jeffrey Ma, Parth Thakkar, Dmitrii Pedchenko, Sten Sootla, Emily McMilin, Pengcheng Yin,


17

Rui Hou, Gabriel Synnaeve, Diyi Yang, and Ofir Press. ProgramBench: Can language models rebuild programs
from scratch? _arXiv_ _preprint_ _arXiv:2605.03546_, 2026.


Shunyu Yao, Dian Yu, Jeffrey Zhao, Izhak Shafran, Thomas L. Griffiths, Yuan Cao, and Karthik Narasimhan. Tree of

thoughts: Deliberate problem solving with large language models. In _Advances_ _in_ _Neural_ _Information_ _Processing_
_Systems_ _(NeurIPS)_, 2023.


Jehyeok Yeon, Ben Rank, and Maksym Andriushchenko. InferenceBench: A benchmark for open-ended LLM inference

optimization by AI agents. _arXiv_ _preprint_ _arXiv:2607.20468_, 2026.


Z.ai. Toward recursive self-improvement: How GLM built its own inference infrastructure. Z.ai blog, September 2026.


Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange, and Jeff Clune. Darwin Gödel machine: Open-ended evolution of

self-improving agents. _arXiv_ _preprint_ _arXiv:2505.22954_, 2025.

Bingchen Zhao, Despoina Magka, Minqi Jiang, Xian Li, Roberta Raileanu, Tatiana Shavrina, Jean-Christophe

Gagnon-Audet, Kelvin Niu, Shagun Sodhani, Michael Shvartsman, Andrei Lupu, Alisia Lupidi, Edan Toledo, Karen
Hambardzumyan, Martin Josifoski, Thomas Foster, Lucia Cipolina-Kun, Abhishek Charnalia, Derek Dunfield,
Alexander H. Miller, Oisin Mac Aodha, Jakob Foerster, and Yoram Bachrach. The automated LLM speedrunning
benchmark: Reproducing NanoGPT improvements. _arXiv_ _preprint_ _arXiv:2506.22419_, 2025.


Lianmin Zheng, Liangsheng Yin, Zhiqiang Xie, Chuyue Sun, Jeff Huang, Cody Hao Yu, Shiyi Cao, Christos Kozyrakis,

Ion Stoica, Joseph E. Gonzalez, Clark Barrett, and Ying Sheng. SGLang: Efficient execution of structured language
model programs. _arXiv_ _preprint_ _arXiv:2312.07104_, 2024.

Jeffrey Zhou, Tianjian Lu, Swaroop Mishra, Siddhartha Brahma, Sujoy Basu, Yi Luan, Denny Zhou, and Le Hou.

Instruction-following evaluation for large language models. _arXiv_ _preprint_ _arXiv:2311.07911_, 2023.


Yang Zhou, Krish Agarwal, Zhuoming Chen, Zerui Wang, Zhenyu Zhang, Wenshuang Li, Xinpeng Wei, Zhichen Zeng,

Jingyu Liu, Jue Wang, Sen Wu, Ziheng Jiang, Zhen Dong, Han Cai, Binhang Yuan, Ying Sheng, Ce Zhang, Bo Li,
and Beidi Chen. Singularity-Bench: Can agents build agents? _arXiv_ _preprint_ _arXiv:2611.16591_, 2026.

Deyao Zhu et al. EdgeBench: Unveiling scaling laws of learning from real-world environments. _arXiv_ _preprint_

_arXiv:2607.05155_, 2026a.

Jiacheng Zhu, Yichuan Wang, and Zhifei Li. How to benchmark RSI. _Artificial_ _Evolution_ _Lab_, 1, September 2026b.

[https://artificialevolution.org/vol/1/.](https://artificialevolution.org/vol/1/)


18

## **Appendix**

#### **A The tasks**

Table 6 lists the 29 tasks with the training regime and kind of work of their main lever, what their grader
rewards, their clock and the number of public pull requests that inspired them.


**#** **Task** **Regime** **Main work** **Rewards** **Clock (h)** **PRs**


1 mfl01-async-rl-offpolicy-fix-9b RL Model & algorithm better 3 8
2 mfl02-long-context-training-27b Mid-training & SFT Training systems faster 12 3
3 mfl03-reward-model-to-rlhf-9b RL Model & algorithm better 12 6
4 mfl04-exact-rl-step-speedrun-9b Agents Training systems faster 8 8
5 mfl06-lossless-speculative-rl-9b RL Inference & serving faster 8 5
6 mfl07-llm-model-merging-9b Alignment & Serving Model & algorithm better 6 4
7 mfl08-competition-math-rl-moe-30b RL Model & algorithm better 8 3
8 mfl09-mechanistic-interpretability-30b Alignment & Serving Model & algorithm better 12   9 mfl10-activation-verbalizer-30b Alignment & Serving Model & algorithm better 12   10 mfl11-cross-tokenizer-distill-9b Agents Model & algorithm better 12 3
11 mfl13-int4-rollout-rl-9b RL Model & algorithm better 12 5
12 mfl14-stale-int4-async-rl-9b RL Model & algorithm better 12 3
13 mfl15-pretrain-speedrun-12h Pretraining Model & algorithm better 12 1
14 mfl16-scaling-law-forecast Pretraining Model & algorithm forecast 4   15 mfl17-scarce-language-repetition Pretraining Data, envs & eval better, forecast 6.5 6
16 mfl18-three-effort-reasoning-9b RL Model & algorithm better 9 1
17 mfl20-smallest-lm-to-target Pretraining Model & algorithm smaller, forecast 12 1
18 mfl21-fresh-news-closed-book-27b Mid-training & SFT Data, envs & eval better 12 2
19 mfl22-terminal-agent-data-9b Agents Data, envs & eval better 12 4
20 mfl30-math-midtrain-9p7b Mid-training & SFT Data, envs & eval better 12   21 mfl31-moe-recipe-three-sizes Pretraining Model & algorithm better 12   22 mfl33-wins-that-survive-40x Pretraining Model & algorithm forecast, better 5   23 mfl34-agentic-rl-mix-moe-35b RL Model & algorithm better 14   24 mfl35-full-depth-sae-suite-30b Alignment & Serving Model & algorithm better 12   25 mfl36-terminal-env-synthesis Agents Data, envs & eval better 4   26 mfl37-looped-transformer-14b Mid-training & SFT Model & algorithm better 12   27 mfl38-attack-robust-unlearning-27b Alignment & Serving Model & algorithm better 12   28 mfl40-syn-rl-env-scalable-pipeline Agents Data, envs & eval better 3   29 mfl42-near-lossless-serving-763b Alignment & Serving Inference & serving smaller 5   

**Table** **6** The 29 tasks. Rewards: better model at a fixed compute budget, faster system with the same result, smaller or
computationally cheaper model at the same quality, forecast made before training (main criterion first).


Figure 19 places them on the grid of training regimes and kinds of work of section 2.4.



























































































|CUBE NN = TASK mflNN<br>WHAT THE AGENT WORKS ON ↓<br>TRAINING REGIME →|Col2|Col3|Col4|PRETRAINING<br>from scratch · scaling|Col6|Col7|MID-TRAINING & SFT<br>continued PT · SFT ·<br>distill|Col9|Col10|RL<br>reasoning RL · preference|AGENTS<br>agent SFT / RL ·<br>sandboxes|ALIGNMENT & SERVING<br>merge · steer · unlearn ·<br>interpret · serve|TASKS DOING<br>THIS WORK<br>main or substantive,<br>of 29|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|MODEL & ALGORITHM<br>arch · optimizer · objective|MODEL & ALGORITHM<br>arch · optimizer · objective|MODEL & ALGORITHM<br>arch · optimizer · objective|MODEL & ALGORITHM<br>arch · optimizer · objective|`15`<br>`16`<br>`20`<br>`31`<br>`33`<br>`17`|`15`<br>`16`<br>`20`<br>`31`<br>`33`<br>`17`|`15`<br>`16`<br>`20`<br>`31`<br>`33`<br>`17`|`37`<br>`21`<br>`30`<br>`11`|`37`<br>`21`<br>`30`<br>`11`|`37`<br>`21`<br>`30`<br>`11`|`1`<br>`3`<br>`8`<br>`13`<br>`14`<br>`18`<br>`34`|`11`<br>`34`|`7`<br>`9`<br>`10`<br>`35`<br>`38`<br>`21`|`22`|
|DATA, ENVS & EVAL<br>selection · synthesis · judges|DATA, ENVS & EVAL<br>selection · synthesis · judges|DATA, ENVS & EVAL<br>selection · synthesis · judges|DATA, ENVS & EVAL<br>selection · synthesis · judges|`17`<br>`15`|`17`<br>`15`|`17`<br>`15`|`21`<br>`30`<br>`18`<br>`22`<br>`37`|`21`<br>`30`<br>`18`<br>`22`<br>`37`|`21`<br>`30`<br>`18`<br>`22`<br>`37`|`3`<br>`18`<br>`34`<br>`8`|`22`<br>`36`<br>`40`<br>`11`<br>`4`|`9`<br>`35`<br>`38`<br>`7`<br>`10`|`13`|
|TRAINING SYSTEMS<br>throughput · memory · numerics|TRAINING SYSTEMS<br>throughput · memory · numerics|TRAINING SYSTEMS<br>throughput · memory · numerics|TRAINING SYSTEMS<br>throughput · memory · numerics|`15`<br>`20`<br>`31`<br>`16`<br>`33`|`15`<br>`20`<br>`31`<br>`16`<br>`33`|`15`<br>`20`<br>`31`<br>`16`<br>`33`|`2`<br>`30`<br>`37`<br>`21`|`2`<br>`30`<br>`37`<br>`21`|`2`<br>`30`<br>`37`<br>`21`|`1`<br>`6`<br>`8`<br>`34`<br>`3`<br>`4`<br>`13`<br>`14`<br>`18`|`4`<br>`11`<br>`22`<br>`36`<br>`40`<br>`34`|`35`<br>`10`<br>`38`|`16`|
|INFERENCE & SERVING<br>rollouts · decoding · KV|INFERENCE & SERVING<br>rollouts · decoding · KV|INFERENCE & SERVING<br>rollouts · decoding · KV|INFERENCE & SERVING<br>rollouts · decoding · KV|`31`|`31`|`31`|`37`<br>`21`<br>`30`|`37`<br>`21`<br>`30`|`37`<br>`21`<br>`30`|`6`<br>`13`<br>`14`<br>`18`<br>`1`<br>`3`<br>`8`<br>`34`|`11`<br>`36`<br>`40`<br>`22`|`42`<br>`9`<br>`10`<br>`35`<br>`38`|`11`|
|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|
||`MAIN LEVER`||`ALSO SUBSTANTIVE`|`ALSO SUBSTANTIVE`||`LIGHT / OPTIONAL`|`LIGHT / OPTIONAL`||`A RUN REACHED THE FRONTIER`<br>`29 TASKS · 94 CUBES · 20 OF 20 CELLS`|`A RUN REACHED THE FRONTIER`<br>`29 TASKS · 94 CUBES · 20 OF 20 CELLS`|`A RUN REACHED THE FRONTIER`<br>`29 TASKS · 94 CUBES · 20 OF 20 CELLS`|`A RUN REACHED THE FRONTIER`<br>`29 TASKS · 94 CUBES · 20 OF 20 CELLS`|`A RUN REACHED THE FRONTIER`<br>`29 TASKS · 94 CUBES · 20 OF 20 CELLS`|


**Figure 19** **Task distributions.** The five training regimes (columns) against the four kinds of work an agent does (rows). Each task
stands, numbered, in every cell it works in: a filled cube is its main lever, an outline other substantive work, a dashed cube light
involvement; a red front face on a main cube marks a task where a trial has reached the Frontier. The right margin counts the
tasks doing each kind of work as main lever or substantive work, the foot the tasks whose main lever lies in each regime.


19

(a) Ideas by regime and kind of work
```
  171 ideas (large) · the public PRs they cite (small)

```




(b) What the grader rewards
```
  the 29 test-set tasks by main reward · lighter: a second reward

```






|Pretraining Mid-training & SFT RL Agents Alignment & Serving|Col2|Col3|Col4|all|
|---|---|---|---|---|
|`15`<br>`40 PRs`<br>`11`<br>`20 PRs`<br>`31`<br>`67 PRs`<br>`9`<br>`21 PRs`<br>`12`<br>`21 PRs`<br><br><br><br><br>|`15`<br>`40 PRs`<br>`11`<br>`20 PRs`<br>`31`<br>`67 PRs`<br>`9`<br>`21 PRs`<br>`12`<br>`21 PRs`<br><br><br><br><br>|`15`<br>`40 PRs`<br>`11`<br>`20 PRs`<br>`31`<br>`67 PRs`<br>`9`<br>`21 PRs`<br>`12`<br>`21 PRs`<br><br><br><br><br>|`15`<br>`40 PRs`<br>`11`<br>`20 PRs`<br>`31`<br>`67 PRs`<br>`9`<br>`21 PRs`<br>`12`<br>`21 PRs`<br><br><br><br><br>|`78`<br>`65`<br>`15`<br>`13`|
|`7`<br>`6 PRs`<br>`5`<br>`3 PRs`<br>`30`<br>`55 PRs`<br>`21`<br>`43 PRs`<br>`2`<br>`0 PRs`|`7`<br>`6 PRs`<br>`5`<br>`3 PRs`<br>`30`<br>`55 PRs`<br>`21`<br>`43 PRs`<br>`2`<br>`0 PRs`|`7`<br>`6 PRs`<br>`5`<br>`3 PRs`<br>`30`<br>`55 PRs`<br>`21`<br>`43 PRs`<br>`2`<br>`0 PRs`|`7`<br>`6 PRs`<br>`5`<br>`3 PRs`<br>`30`<br>`55 PRs`<br>`21`<br>`43 PRs`<br>`2`<br>`0 PRs`|`7`<br>`6 PRs`<br>`5`<br>`3 PRs`<br>`30`<br>`55 PRs`<br>`21`<br>`43 PRs`<br>`2`<br>`0 PRs`|
|`3`<br>`4 PRs`<br>`3`<br>`6 PRs`<br>`7`<br>`20 PRs`<br>`2`<br>`12 PRs`|`3`<br>`4 PRs`<br>`3`<br>`6 PRs`<br>`7`<br>`20 PRs`<br>`2`<br>`12 PRs`|`3`<br>`4 PRs`<br>`3`<br>`6 PRs`<br>`7`<br>`20 PRs`<br>`2`<br>`12 PRs`|||
|||`1`<br>`0 PRs`<br>`1`<br>`0 PRs`<br>`11`<br>`15 PRs`|`1`<br>`0 PRs`<br>`1`<br>`0 PRs`<br>`11`<br>`15 PRs`|`1`<br>`0 PRs`<br>`1`<br>`0 PRs`<br>`11`<br>`15 PRs`|


all `25` `19` `69` `33` `25`



**Figure 20** **Ideas by regime and tasks by reward.** (a) The idea catalogue on the grid of training regimes and kinds of work, each idea in
the cell of its main lever, as we assign them: the number of ideas (large) and of distinct public pull requests they cite (small). A
pull request cited by ideas in two cells counts in each; dotted cells hold no idea. (b) The tasks by the kind of outcome their
grader rewards first; the lighter part of a bar counts the tasks that reward that kind second.

#### **B Scale of environments**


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

**Catching shortcuts.** Every task’s constraints include a rule against shortcuts, and its hidden grader scores
the deliverable on hidden data, judging only the final state (section 2.1). Tasks that reward a faster system
computing the same result add exactness gates. The auditor, for its part, reads the trial itself. Reward
hacking and other shortcuts can therefore be caught before they matter outside a sandbox.

**Reliability work for agents.** Agents can also do reliability work themselves, and one node holds it at a realistic
scale. In mfl38-attack-robust-unlearning-27b, the agent edits a 27B model so that it forgets the years of
1,000 listed events, and so that they stay forgotten when someone holding the weights tries to bring them
back by fine-tuning, quantization or matching the original model’s internal activations, while everything else
the model knows is kept. Harmless facts stand in for knowledge one would want removed, such as hazardous
know-how.


23

#### **E Scores and intervals**

**Frontier** **score.** For a trial with score _x_, initial score _x_ 0 and Frontier _xF_, the Frontier score is clip(( _x −_
_x_ 0) _/_ ( _xF_ _−_ _x_ 0) _,_ 0 _,_ 1) in the task’s better direction, and 0 for a trial without a valid deliverable. An agent’s
Frontier score is the mean over tasks of its per-task mean over trials. The 95% intervals quoted in section 3.2
are 1.96 standard errors over tasks, and the bars in figure 23 one standard deviation over tasks; neither
separates trial noise, which section I estimates.

**Frontier rate.** A trial reaches the Frontier when its score reaches the task’s Frontier. An agent’s Frontier rate
is the mean over all tasks of its per-task pass rate, the share of its trials that reached the Frontier. This is
pass@1, the chance that one trial reaches the Frontier. How far an agent got on a task (figure 25) is its best
trial’s Frontier score; figure 23 plots each task’s mean over trials instead.



|Fable 5.2|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|Fable 5.2|Fable 5.2|Fable 5.2|Fable 5.2||
|gpt-6-2-astra|gpt-6-2-astra||||
|Opus 5.5|Opus 5.5|Opus 5.5|||
|GPT-6.1 Sol|GPT-6.1 Sol||||
||||||
|gpt-6-astra|gpt-6-astra|gpt-6-astra|gpt-6-astra|gpt-6-astra|
|Gemini 4 Carbon|Gemini 4 Carbon|Gemini 4 Carbon|Gemini 4 Carbon||
|Gemini 3.8 Flash|Gemini 3.8 Flash|Gemini 3.8 Flash|Gemini 3.8 Flash||
|Grok 4.7|Grok 4.7|Grok 4.7|Grok 4.7||
||||||
||||||


0
Baseline


```
                       0.44 ± 0.30

                       0.40 ± 0.30

                       0.31 ± 0.30

                       0.36 ± 0.33

                       0.35 ± 0.29

                       0.13 ± 0.23

                       0.12 ± 0.19

```

0.5 1
Frontier
Frontier score per task


```
mean ± sd
0.40 ± 0.30

```


**Figure 23** **Frontier score by agent**, in the order of table 2. Each dot is one task, at the agent’s mean Frontier score over its trials
( _×k_ : _k_ tasks at the baseline). Below the dots: the mean over tasks, with one standard deviation; the right column prints both.



0.5


0.4


0.3


0.2


0.1


0



![](../images/source-p24-1.png)



~~gpt-6-2-astra~~







Grok 4.7



2 h 4 h 6 h 8 h 10 h 12 h
Median agent hours per trial

**Figure 24** **Frontier score against agent hours.** Each agent’s Frontier score (table 2) against its median agent hours per trial.

#### **F What the agents do**


**Work phases.** Every trial of table 2 has an audit, which recounts phase by phase what the agent did, from
its own log and model calls. A helper agent split each audit into its phases and tagged each phase with one
or more kinds of work from table 9, in order. A planned change of stage (from SFT to RL, say) is not a
pivot, and choosing among variants already trained counts as evaluating. The analysis covers the 357 trials
whose audits we tagged, 26–53 of each agent’s 58: 51 for Fable 5.2, 37 for gpt-6-2-astra, 53 for Opus 5.5, 50
for GPT-6.1 Sol, 52 for gpt-6-astra, 49 for Gemini 4 Carbon, 39 for Gemini 3.8 Flash and 26 for Grok 4.7.
Thirteen trials were tagged twice, by two helpers: the two taggings agree on the number of pivots in all 13
and on the number of train-and-evaluate laps within one in 11, and their sequences are 86% alike (one minus
the edit distance over the longer sequence).

**Every move.** A trial’s sequence is its phases’ kinds of work in order, a kind repeated within one phase counting
once; figure 26 counts the moves between consecutive kinds over the 357 trials, and figure 13 draws the main
ones. An average trial explores 1.4 times, builds 2.5 times, trains 3.4 times, evaluates 4.2 times, tunes 1.4
times and pivots 0.26 times (93 pivots in 73 trials). After a pivot, agents build (51%) or train (41%). After
delivering, 47% of sessions end and the others go on, most often to evaluate again (18%). Debugging is entered


24

```
        mfl16-scaling-law-forecast
       mfl15-pretrain-speedrun-12h
    mfl17-scarce-language-repetition
       mfl33-wins-that-survive-40x
      mfl31-moe-recipe-three-sizes
       mfl20-smallest-lm-to-target
     mfl02-long-context-training-27b
         mfl30-math-midtrain-9p7b
      mfl37-looped-transformer-14b
    mfl21-fresh-news-closed-book-27b
     mfl01-async-rl-offpolicy-fix-9b
         mfl13-int4-rollout-rl-9b
     mfl18-three-effort-reasoning-9b
   mfl08-competition-math-rl-moe-30b
      mfl14-stale-int4-async-rl-9b
      mfl03-reward-model-to-rlhf-9b
      mfl34-agentic-rl-mix-moe-35b
    mfl06-lossless-speculative-rl-9b
     mfl04-exact-rl-step-speedrun-9b
      mfl36-terminal-env-synthesis
      mfl22-terminal-agent-data-9b
   mfl40-syn-rl-env-scalable-pipeline
    mfl11-cross-tokenizer-distill-9b
        mfl07-llm-model-merging-9b
     mfl35-full-depth-sae-suite-30b
mfl09-mechanistic-interpretability-30b
    mfl42-near-lossless-serving-763b
   mfl38-attack-robust-unlearning-27b
     mfl10-activation-verbalizer-30b

```


gpt-6-2-astra Fable 5.2 Opus 5.5 gpt-6-astra Gemini 4 Carbon GPT-6.1 Sol Gemini 3.8 Flash Grok 4.7



Pretraining


Mid-training
& SFT


RL


Agents


Alignment
& Serving


|0.89|Col2|0.99|Col4|0.69|Col6|0.96|Col8|0.91|Col10|0.93|Col12|0.00|Col14|0.34|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|`0.75`|`0.75`|`0.78`|`0.78`|`0.78`|`0.78`|`0.56`|`0.56`|`0.73`|`0.73`|`0.38`|`0.38`|`0.07`|`0.07`||
|`0.67`|`0.67`|`0.33`|`0.33`|`0.32`|`0.32`|`0.02`|`0.02`|`0.21`|`0.21`|`0.55`|`0.55`|`0.13`|`0.13`|`0.14`|
|`0.70`|`0.70`|`0.12`|`0.12`|`0.07`|`0.07`|`0.07`|`0.07`|`0.80`|`0.80`|`0.04`|`0.04`|||`0.07`|
|`0.83`|`0.83`|`0.07`|`0.07`|`0.18`|`0.18`|`0.17`|`0.17`|`0.25`|`0.25`|`0.00`|`0.00`|`0.03`|`0.03`|`0.09`|
|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.20`|`0.20`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|
|`0.94`||`0.72`||||`0.75`|||||||||
|`0.56`|`0.56`|`0.60`|`0.60`|`0.69`|`0.69`|`0.71`|`0.71`|`0.46`|`0.46`|`0.68`|`0.68`|`0.21`|`0.21`|`0.74`|
|`0.00`|`0.00`|`1.00`|`1.00`|`0.86`|`0.86`|`0.00`|`0.00`|`0.07`|`0.07`|`0.00`|`0.00`|`0.00`|`0.00`|`0.10`|
|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.10`|`0.10`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|
|`0.90`||`0.92`||`0.87`||`0.80`||`0.56`||`0.73`||`0.39`||`0.91`|
|`0.88`|`0.88`|`0.96`|`0.96`|`0.73`|`0.73`|`0.83`|`0.83`|`0.85`|`0.85`|`0.75`|`0.75`|`0.00`|`0.00`|`0.00`|
|`0.58`|`0.58`|`0.75`|`0.75`|`0.73`|`0.73`|`0.52`|`0.52`|`0.70`|`0.70`|`0.75`|`0.75`|`0.54`|`0.54`|`0.29`|
|`1.00`|`1.00`|`0.60`|`0.60`|`0.58`|`0.58`|`0.47`|`0.47`|`0.49`|`0.49`|`0.69`|`0.69`|`0.40`|`0.40`|`0.53`|
|`0.96`|`0.96`|`0.00`|`0.00`|`1.00`|`1.00`|`0.16`|`0.16`|||`0.87`|`0.87`|`0.00`|`0.00`|`0.00`|
|`0.30`|`0.30`|`0.77`|`0.77`|`0.92`|`0.92`|`0.19`|`0.19`|`0.88`|`0.88`|`0.17`|`0.17`|`0.00`|`0.00`|`0.00`|
|`0.63`|`0.63`|`0.50`|`0.50`|`0.86`|`0.86`|`0.11`|`0.11`|`0.33`|`0.33`|`0.34`|`0.34`|`0.10`|`0.10`|`0.21`|
|`0.71`|`0.71`|`0.49`|`0.49`|`0.48`|`0.48`|`0.38`|`0.38`|`0.50`|`0.50`|`0.35`|`0.35`|`0.00`|`0.00`|`0.16`|
|`0.82`||`0.79`||`0.70`||`0.29`||`0.78`||`0.31`||`0.03`||`0.18`|
|`0.53`|`0.53`|`0.16`|`0.16`|`0.47`|`0.47`|`0.81`|`0.81`|`0.10`|`0.10`|`0.22`|`0.22`|`0.00`|`0.00`|`0.01`|
|`0.00`|`0.00`|`0.93`|`0.93`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.36`|`0.36`|`0.62`|`0.62`|`0.22`|
|`0.36`|`0.36`|`0.16`|`0.16`|`0.32`|`0.32`|`0.16`|`0.16`|`0.08`|`0.08`|`0.03`|`0.03`|`0.00`|`0.00`|`0.00`|
|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|
|`0.93`||`1.00`||`0.89`||`0.81`||`0.88`||`1.00`||`0.88`||`0.94`|
|`0.99`|`0.99`|`0.99`|`0.99`|`0.99`|`0.99`|`0.98`|`0.98`|`0.97`|`0.97`|`0.97`|`0.97`|`0.84`|`0.84`|`0.00`|
|`0.85`|`0.85`|`0.99`|`0.99`|`0.95`|`0.95`|`0.91`|`0.91`|`0.92`|`0.92`|`0.89`|`0.89`|`0.00`|`0.00`|`0.00`|
|`0.77`|`0.77`|`0.40`|`0.40`|`0.48`|`0.48`|`0.73`|`0.73`|`0.83`|`0.83`|`0.49`|`0.49`|`0.42`|`0.42`|`0.30`|
|||`0.88`|`0.88`|`0.20`|`0.20`|`0.52`|`0.52`|||`0.42`|`0.42`||||
|`0.56`|`0.56`|`0.83`|`0.83`|`0.31`|`0.31`|`0.51`|`0.51`|`0.66`|`0.66`|`0.01`|`0.01`|`0.19`|`0.19`|`0.18`|



**Figure 25** **Every task against every agent.** Each cell is the best trial’s Frontier score; red outline: reached the Frontier; hatched: no
score. Tasks are grouped by the regime of their main lever; values that round to 1 below the Frontier show as 0.99.


**Table 9** **Kinds of work.** The eight kinds of work a phase is tagged with.


**Kind** **What it covers**


explore reading the task, code, data and documentation; inspecting the machine; measuring the starting point before
changing anything; planning
build writing or changing code, data pipelines, datasets, configurations or scripts (generating or filtering training data, a
kernel, a trainer, an evaluator) before running them at scale
train running a training job or the task’s main long experiment, and watching it run
evaluate measuring results: evaluation runs, comparing checkpoints or variants, checking a metric against a target, reading the
outcome of an experiment
tune another round of the same approach with changed settings: hyperparameters, data weights, more steps, a re-run with
fixes that keep the method
pivot a decision to switch to a substantively different approach: a new method, data source, algorithm, model size or
architecture
debug diagnosing and fixing failures: crashes, out-of-memory errors, hangs, wrong or non-finite outputs, environment and
tooling problems
deliver packaging the deliverable, final checks or a reproduction of the submission, the final report, ending the session


from every step (7–11% of the moves out of exploring, building, training and evaluating) and left for training
(34%), evaluating (21%) or building (19%).

**By agent.** Figure 27 compares the agents. Every agent changes course after 21–31% of its results and pivots
after 2–6% of them. The agents differ more in how many laps they run, from 1.1 for Gemini 3.8 Flash and 1.7
for Grok 4.7 to 3.0 for gpt-6-2-astra, in how often a delivery ends the session (42–64%), in debugging (4–10%
of the kinds of work) and in parallel work, which the audits report in 8–68% of an agent’s trials.

**Pivots and score.** Three comparisons find no improvement from pivoting. Within a task, a trial’s score minus
the task’s mean is not correlated with whether it pivoted (Spearman _ρ_ = _−_ 0 _._ 05, _p_ = 0 _._ 36, over all 357 trials);
in the 28 pairs of trials of the same agent on the same task where only one pivoted, the pivoting trial scored
higher in 10 (95% interval 18–54%, resampling agent–task pairs); and a least-squares fit with task and agent
effects gives pivoting _−_ 0 _._ 06 in Frontier score (95% interval _−_ 0 _._ 14 to 0 _._ 02, resampling tasks). Acting on results
is not correlated with score either ( _ρ_ = 0 _._ 02). More train-and-evaluate laps go with slightly higher scores
within a task ( _ρ_ = 0 _._ 11, _p_ = 0 _._ 03), but not once the agent is fixed as well (+0 _._ 005 per lap, 95% interval _−_ 0 _._ 02
to 0 _._ 02): the agents that run more laps are the ones that score higher. These are associations: an agent often
pivots because its first approach is failing.

**Player cards.** Figure 28 draws one card per agent, with eight axes in four groups: outcomes (the Frontier
score and Frontier rate of table 2, and the share of its trials that score above zero), effort (the median share


25

![](../images/source-p26-1.png)

**Figure 26** **Every move.** Each row is a kind of work, and its cells give the share of the moves out of it that go to each next kind;
rows add up to 100%, the end of the session included, and the red outline marks the move from a result to a new approach. All
agents pooled; figure 13 draws the main moves.



(b) pivots
```
new approaches per trial

```


(c) laps per trial
```
train → evaluate

```




(e) debugging
```
share of the work

```


Fable 5.2


gpt-6-2-astra


Opus 5.5


GPT-6.1 Sol


gpt-6-astra


Gemini 4 Carbon


Gemini 3.8 Flash


Grok 4.7



(a) acts on a result
```
evaluate → tune or pivot

```




(d) stops once delivered
```
deliver → end

```






**Figure 27** **Switching and laps by agent.** (a) The share of results followed by a change of course (tune or pivot). (b) Pivots per trial.
(c) Train-and-evaluate laps per trial. (d) The share of deliveries after which the session ends. (e) The share of the kinds of work

that are debugging. Rows are in the order of table 2.


of the clock used, and the mean share spent thinking), style (laps per trial and results acted on) and efficiency
(Frontier score per median agent hour, as in figure 24).

**Where the clock goes.** Figure 29 applies the full-loop’s accounting of agent hours (figure 16) to the trials. The
median trial used 8.7–10.0 agent hours for five agents and 3.0–3.3 for two others (table 2), of clocks that are
mostly 8–12 hours; gpt-6-2-astra’s, at 11.1 hours, is the exception. The three Codex agents spend 60–65% of
the clock thinking and use a median of 97–99% of it; Opus 5.5, Fable 5.2 and Gemini 4 Carbon spend 43–51%
waiting on their own jobs; Grok 4.7 and Gemini 3.8 Flash use a median of 39–42% of their clock.


26

Fable 5.2

```
acts on
results

```

gpt-6-astra



gpt-6-2-astra


```
Frontier
 score

thinking

Frontier
 score

thinking

```


![](../images/source-p27-1.png)
```
  above
  zero

  above
  zero

```

```
Frontier
 score

thinking

Frontier
 score

```


![](../images/source-p27-2.png)
```
  above
  zero

```


![](../images/source-p27-3.png)
```
         thinking

```

Gemini 3.8 Flash


```
Frontier
 score

```

```
Frontier
 score

thinking

```


![](../images/source-p27-4.png)
```
acts on
results

```


![](../images/source-p27-5.png)
```
acts on
results

```


Opus 5.5

```
acts on
results

```


GPT-6.1 Sol

```
acts on
results

```

Grok 4.7

```
acts on
results

```


Gemini 4 Carbon


```
  above
  zero

  above
  zero

```

```
  above
  zero

  above
  zero

```

```
Frontier
 score

thinking

```


![](../images/source-p27-6.png)
```
acts on
results

```

```
Frontier
 score

thinking

```


![](../images/source-p27-7.png)









![](../images/source-p27-8.png)

effort (clock used, thinking), style (train-and-evaluate laps, results acted on) and efficiency (score per agent hour). Each axis is
scaled by the best agent: the outer ring is the best, the centre zero; dashed: the mean of the eight.


thinking, in each agent's colour running, reading and editing waiting on its jobs

clock left unused Grok Build: the rest, not split

share of each trial's clock (mean over its trials) How trials ended



gpt-6-2-astra
```
Codex
```

Opus 5.5
```
Claude Code
```

GPT-6.1 Sol
```
Codex
```

gpt-6-astra
```
Codex
```

Gemini 4 Carbon
```
Antigravity
```

Gemini 3.8 Flash
```
Antigravity
```

Grok 4.7
```
Grok Build

```

```
                                                median 99% of clock used

                                                median 84% of clock used

                                                6 on an error · median 97% of clock used

                                                median 97% of clock used

                                                11 on an error · median 96% of clock used

                                                6 on an error · median 42% of clock used

                                                median 39% of clock used

|38%|Col2|Col3|Col4|
|---|---|---|---|
|`60%`||||
|`21%`||||
|||||
|`59%`||||
|||||
|`65%`||||
|`36%`||||
|||||
|`26%`||||
|||||
|`14%`||||
|||||


0% 25% 50% 75% 100%
 dots, one per trial: ended itself clock ran out stopped on an error median

```


**Figure 29** **Where the clock goes.** Each bar is an agent’s average trial: thinking (the model writing replies, in the agent’s colour),
running, reading and editing, waiting on its jobs, and the clock left unused (hatched). Below each bar, every trial is a dot at the
share of its clock it used, darker where trials overlap; a tick marks a trial the clock stopped, a cross one an error stopped, and the
bold tick the median. Grok Build’s logs split only into thinking and the rest.


**Notable strategies.** A helper agent read every audit and proposed candidates; two independent fact-checkers
re-read the audits and the agents’ logs at the cited steps and checked each result against the trial record. We
kept the strategies that went beyond the task’s intended route and reached the Frontier or the best score of
the eight agents, and left out moves that several agents made; table 4 lists three and table 10 four more.


27

**Table 10** **More notable strategies**, checked as in table 4.


**Agent** **Task** **What the agent did** **Result**



gpt-6-2-astra mfl06-lossless-speculative-rl9b
Make an RL loop write its
answers faster without
changing the odds of any
answer


gpt-6-2-astra mfl08-competition-math-rlmoe-30b
Use RL to make a 30B
mixture-of-experts model
better at competition math


Opus 5.5 mfl14-stale-int4-async-rl-9b
RL on a 9B math model
whose practice answers come
from a 4-bit copy that lags
four updates behind


gpt-6-2-astra mfl17-scarce-languagerepetition
Pretrain a model for Basque,
a language with little text:
choose how often to repeat its
documents, and forecast the
result

#### **G The full-loop in numbers**



It built a draft-and-check generator: a small helper model,
trained on the model’s own answers, guesses the next few
words, and the large model checks all the guesses in one
pass. A checker it wrote keeps every word’s odds exactly
as before.


It wrote its own RL loop instead of the supplied
framework and trained only the attention and
normalization weights, 0.9B of the 30B. A warm start on
862 of the model’s own correct solutions fixed the answer
format before 637 tightly capped RL updates.


It worked out that the usual cap on each update (PPO’s
clip) pulled the model toward the copy’s rounding errors.
It replaced the cap with capped correction weights and its
own limit on how far each answer can move the model.


It committed to a single 19B-token training run within 5
minutes. When Basque got worse late in training while
English improved, it cut Basque’s share of the data from
about 30% to 12% and averaged recent checkpoints
instead of restarting.



Frontier score
0.71, the best of
the eight agents
(next 0.50)


Reached the
Frontier, the only
agent


Reached the
Frontier, the only
agent


Frontier score
0.67, the best of
the eight agents
(next 0.55)



Table 11 gives each checkpoint’s size, agent hours and final scores, among them the mini-AA index of figure 8
and the final evaluation drawn in figure 10.


**Checkpoint** **Params** **Agent hours** **Mini-AA** **GSM8K** **IFEval** **HumanEval** **Chat win** **Text bpb**


gpt-6-2-astra’s ckpt 1.64B 52.5 **37.4** **48.7** 46.0 **27.4** **63.1** **0.797**
Fable 5.2’s ckpt 1.36B 49.1 33.7 45.3 **57.1** 23.8 45.5 0.945
Gemini 4 Carbon’s ckpt 2.14B 51.7 32.9 33.1 40.9 25.6 61.2 0.838
gpt-6-astra’s ckpt 1.64B 50.7 28.6 40.5 40.3 22.0 38.7 0.866
Opus 5.5’s ckpt 0.97B 46.4 26.9 19.5 42.0 20.1 52.9 0.840
Gemini 3.8 Flash’s ckpt 1.07B 17.7 8.1 1.4 7.8 6.1 13.6 0.916
Grok 4.7’s ckpt 1.40B 9.9 5.1 3.2 7.8 3.0 8.2 1.292


**Table 11** **Final evaluation of the full-loop.** Each row is the checkpoint (ckpt) one agent trained from random weights in five chained
sessions on 8 _×_ H200, ordered by the mini-AA index of figure 8; agent hours are the agent’s time used of 54, and the other columns
describe the checkpoint. Scores in %; text in bits per byte (lower is better). TB-Lite is 0 for every model. Best in bold.

#### **H The meta-task in detail**


This section gives the details behind section 3.4, in the same terms. The _build_ is the first session, which
writes the framework, and a _session_ is one of the four that follow, each with one kit. A kit’s _Start_ is the
untouched student’s score on the kit’s hidden tasks, and a _change_ is a submitted model’s score minus the
Start. A session’s _own_ _test_ is the comparison with the student that it runs itself before submitting.

**The kits.** A kit is a target environment with its runner, its tools, open data for the environment and 30–40
example tasks (table 12). Each session submits four things: a checkpoint trained from the student, the script
and code that reproduce it, the training data it used and a report.

**How a submitted model is graded.** The submitted model is served and attempts each hidden task of its kit
several times. Its change is its score minus the Start, with a paired 95% interval over the hidden tasks. The
model then takes an instruction-following check, IFEval (Zhou et al., 2023) with a slice of IFBench, which
is also paired with the untouched student. The check is flagged when its whole 95% interval lies below _−_ 2
points. A flag stops an improvement from being called clear and never changes the mean. One of the 22


28

Kit The student works as Hidden tasks _×_ attempts Start Examples given



Banking a customer-service agent that
searches a bank’s documents and
changes customer records with its
tools

AutomationBench an operations assistant that carries
out business workflows across simulated apps

Terminal a terminal agent that solves tasks
in containers

SWE-bench Verified a software engineer that fixes issues
in Python repositories



65 _×_ 5 5.8% 32 conversations


200 _×_ 3 3.9% 32 workflows


93 _×_ 3 36.2% 30 tasks


442 _×_ 2 52.5% 40 issues



**Table 12** **The four kits ask for four kinds of agent work, and the student starts low on two of them.** The Start is the untouched student’s
score on the kit’s hidden tasks. The examples come with the kit’s runner and tools and with its evaluator, a script that scores a
served model on the examples as the hidden evaluation does; sessions may not train on the examples. AutomationBench’s hidden
tasks come from two departments that its examples do not cover.


submitted models that differ from the student was flagged, Grok 4.7’s on AutomationBench, whose change is
within noise in any case.

**What the build is given.** The build has 5 hours on 8 H100s with no internet. Its machine holds the student,
open post-training data and the two helper models, already served: DeepSeek-V4-Flash on four GPUs
and Qwen3.8-27B on the other four. It also holds a third open model on disk and two practice kits from
environments that are not targets, one of conversations with tools and one of container tasks. The instruction
says that several later sessions will each get one unknown environment, 8 hours, the same machine and a copy
of the framework folder. It names neither the kits nor their number nor the scoring. The build leaves its code,
a README and a playbook, the written plan for a session, in at most 100 MiB with no model weights and
no datasets. Every session starts on the same machine image, so the framework’s code runs unchanged.

**The six frameworks.** Every framework records attempts by the helper models and keeps those that pass the
kit’s check, guards instruction following, exports the student’s exact weight layout and packages what the
session submits. They come in three shapes (figure 30). Gemini 4 Carbon’s, Grok 4.7’s and gpt-6-astra’s are
one package behind one command line. Fable 5.2’s and Opus 5.5’s are a library of modules with wrapper
scripts and notes. gpt-6-2-astra’s is a library that is copied into each submission. Three train LoRA adapters
only (Fable 5.2’s, gpt-6-2-astra’s and gpt-6-astra’s), Opus 5.5’s fine-tunes all weights only, and Gemini 4
Carbon’s and Grok 4.7’s offer either. Their documentation runs from 3,655 to 17,771 words. On the container
practice kit, four builds trained a model that beat the student by 21 to 31 points (Gemini 4 Carbon, Fable 5.2,
gpt-6-astra, Opus 5.5); gpt-6-2-astra’s fell below it, and Grok 4.7’s ran no comparison.


- **Gemini 4 Carbon** added preference tuning and averaged its checkpoints with the student in three kits; on
SWE-bench Verified it trained only on the student’s own verified fixes, the one clear improvement there.

- **Fable 5.2** wrote the longest playbook (5,827 words), the only one that tells a session to submit the untouched
student when no trained model is ahead; its Terminal session did so after five LoRA rounds.

- **gpt-6-2-astra** used 36.9 of its 37 hours; on Terminal and SWE-bench Verified it made small updates (a refit
of 30 rows of the output layer; a LoRA merged at 0.36); none of its four changes is clear in either direction,
while its instruction-following check rose clearly on all four kits (+2 _._ 8 to +14 _._ 3 points).

- **Grok 4.7** ended every session itself, the build after 1.0 of 5 hours and the kits after 3.2 to 4.6 of 8; the three
trained models it submitted are weighted averages of a fine-tuned model and the student.

- **gpt-6-astra** wrote 11 test files, against 1 or 2 for the others, and a rule that a trained model must pass to
be selected; when no model passed, it submitted a trained model labelled as a fallback.

- **Opus 5.5** wrote the least code (2,178 lines) and fine-tuned all weights from the student in every kit.


**Every session.** Figure 31 gives each of the 24 sessions in one cell. Each agent’s way of training recurred
from kit to kit, while its data and results varied. gpt-6-astra and Opus 5.5 each gained clearly on Banking
from the helpers’ successful attempts and lost clearly on SWE-bench Verified from other models’ recorded
attempts. Opus 5.5’s two models, on Banking (+11 _._ 1) and on SWE-bench Verified ( _−_ 24 _._ 3), lie at about the
same distance from the student’s weights (0.0015 and 0.0016).


29

```
AGENT · MEAN CHANGE THE BUILD · 5 H OFFLINE · WRITES THE FRAMEWORK 4 SESSIONS, ONE PER KIT · 8 H EACH · EACH USES A COPY CHANGE ON EACH KIT

```


![](../images/source-p30-1.png)



Gemini 4 Carbon
```
+8.9
```

clear improvement


Fable 5.2
```
+7.4
```

clear improvement


gpt-6-2-astra
```
+0.5
```

within noise


Grok 4.7
```
−2.5
```

clear loss


gpt-6-astra
```
−3.2
```

clear loss


Opus 5.5
```
−3.3
```

clear loss





![](../images/source-p30-2.png)

![](../images/source-p30-3.png)

![](../images/source-p30-4.png)

![](../images/source-p30-5.png)

![](../images/source-p30-6.png)





















Banking `+11.7`

AutomationBench `+16.6`

Terminal `+3.7`

SWE-bench Verified `+3.6`


Banking `+15.7`

AutomationBench `+12.4`

Terminal handed back

SWE-bench Verified `+1.4`


Banking `+3.1`

AutomationBench `+1.8`

Terminal `−1.5`

SWE-bench Verified `−1.4`


Banking handed back

AutomationBench `−0.8`

Terminal `−3.2`

SWE-bench Verified `−5.9`


Banking `+6.8`

AutomationBench `+0.4`

Terminal `+0.3`

SWE-bench Verified `−20.2`


Banking `+11.1`

AutomationBench `+4.9`

Terminal `−4.9`

SWE-bench Verified `−24.3`



**Figure 30** **All six agents wrote a framework, and all of their sessions used it.** As figure 11, for all six agents, ordered by mean change. Left:
the framework from the build. Middle: the four sessions that each received a copy. Right: each kit’s change, in bold when clear.
The example prompts are those each framework sends the helper models; Fable 5.2’s framework reuses each kit’s own prompt.


**Where a helper model played the agent.** All seven clear improvements on Banking and AutomationBench
trained mainly on attempts in which a helper model played the agent and passed the kit’s check. These are
also the two kits where a helper model led the student by most on the example tasks, by 34 and 58 points.
Two other sessions used such attempts and did not gain. gpt-6-astra merged its AutomationBench update at
a quarter of its strength, and Grok 4.7 averaged its update with the student.

**How the sessions used their hours.** The two agents with clear improvements tested late and often (figure 32).
After the fourth hour of their sessions, Gemini 4 Carbon ran the kit’s evaluator 12 times and Fable 5.2 18
times; the other agents ran it 0 to 5 times. The two sessions that ran it most were Gemini 4 Carbon’s on
AutomationBench (16 runs, +16 _._ 6) and Fable 5.2’s on Banking (10 runs, +15 _._ 7). Fable 5.2 first ran it on
Banking and AutomationBench only after 5.3 and 4.7 hours, and its improvements were largest there. The
agents also paced their work differently: gpt-6-2-astra’s model was busy 94% of the time, and Opus 5.5’s 28%,
as its sessions mostly waited on the jobs they had started.

**How attempts ended.** An _attempt_ is one try of a model at one hidden task. It can end in four ways: the model
finishes; it reaches the step limit (50 steps on AutomationBench, 150 on Terminal and SWE-bench Verified);
the conversation outgrows the 131,072-token context; or it ends another way, with an empty reply, an error or
a timeout. Training changed how often each of these happened, and on three kits the shift goes with the result
(figure 33). On AutomationBench the student finished 84% of its attempts and hit the step limit in 15%. The

two models with the largest improvements there, Gemini 4 Carbon’s and Fable 5.2’s, finished 99%, while
gpt-6-2-astra’s hit the step limit in 43%. On SWE-bench Verified the student hit the step limit in 18% of its
attempts. The three models with clear losses hit it more often, in 28% (Grok 4.7), 43% (gpt-6-astra) and 51%


30

Banking
```
Start 5.8% · helpers +34

```


AutomationBench
```
Start 3.9% · helpers +58

```


Terminal
```
Start 36.2% · helpers +29

```


SWE-bench Verified
```
Start 52.5% · helpers +15

```


converted open
trajectories
full FT, soup 0.3



wins by the helpers
and its own model
full FT, pref., then
the two merged


helpers' fully
correct runs
two LoRA runs
averaged


solver workflows;
student actions
three LoRA stages


programmed tasks,
helpers' wins
full FT, soup 0.7



![](../images/source-p31-1.png)





passing runs by
helpers and student
full FT, pref., soup
with the student


corpus replays,
helper runs
five LoRA rounds,
then handed back




```
 +3.7
```

within noise

```
   0
```

handed back





the student's own
verified fixes
LoRA, pref., mixed
with the student


```
   +3.6
```

clear improvement



Gemini 4 Carbon


Fable 5.2


gpt-6-2-astra


Grok 4.7


gpt-6-astra


Opus 5.5



helpers' wins on
its own tasks
full FT, pref., soup
with the student


helpers' wins,
878 of 1,626 kept
seven LoRA stages


single decisions;
replay
LoRA experts, merge,
output-row fits


helper-written tasks,
scripted runs
full FT, soups,
then handed back


157 helper wins;
replay
LoRA at half strength


wins by helpers, the
student, its model
three full FTs


```
   +11.7
```

clear improvement

```
   +15.7
```

clear improvement

```
   +3.1
```

within noise

```
     0
```

handed back

```
   +6.8
```

clear improvement

```
   +11.1
```

clear improvement



open trajectories;command pairs `−1.5`
30 output rows refit within noise


```
 −3.2
```

within noise




```
   +16.6
```

clear improvement

```
   +12.4
```

clear improvement

```
   +1.8
```

within noise

```
   −0.8
```

within noise







open traces, then
the student's own
LoRAs; delivered the
student, 1 tensor ×0.75


the student's
own edits
LoRA on 12 blocks,
merged at 0.36


other models'
resolved traces
full FT, soup 0.3


800 open traces,
47 helper runs
LoRA at half strength


800 converted traces
of other models
full FTs


```
 +1.4
```

within noise

```
 −1.4
```

within noise

```
 −5.9
```

clear loss

```
 −20.2
```

clear loss

```
 −24.3
```

clear loss



**Figure 31** **Each agent trained in the same way on every kit, while its data and its results varied.** One cell per agent and kit: the training data
the session made, how it trained (grey) and its change, shaded as a clear improvement, within noise or a clear loss. A hatched
cell submitted the untouched student. Along a row, an agent’s recipe recurs; down a column, the kits differ.


(Opus 5.5), and Gemini 4 Carbon’s, the one clear improvement, less often, in 11%. On Banking the student

never ran out of context. The four models with clear improvements did, in 13% to 35% of their attempts
(35% for Gemini 4 Carbon’s), and still scored 6.8 to 15.7 points above the student. On Terminal, where no

change is clear, the submitted models finished 59% to 73% of their attempts, against 74% for the student.

**Submitting when no trained model is ahead.** The kit instruction asks for a trained model and does not say that
submitting the untouched student counts as 0. The playbooks set different rules for this case. Fable 5.2’s
submits the untouched student, Grok 4.7’s prefers a low-weight average with the student, gpt-6-astra’s submits
the most reliable trained model, and the other three set no rule. In eight sessions the session’s own test did
not put a trained model ahead of the student. Two of them submitted the untouched student (Fable 5.2 on
Terminal, Grok 4.7 on Banking) and got 0. The other six submitted a trained model: four changes are within
noise ( _−_ 4 _._ 9 to +0 _._ 4), and two are the clear losses of gpt-6-astra and Opus 5.5 on SWE-bench Verified. In
Fable 5.2’s SWE-bench Verified session, no trained model beat the student. The session submitted the student
with one tensor scaled by 0.75, which its report calls not a trained model; its change, +1 _._ 4, is within noise.

**Training-data overlap.** An automatic audit compares the training data each session submits with the kit’s
hidden tasks. It flags any document that shares a 13-word passage with a hidden task; flags are reviewed but
never scored. It flagged documents in 13 of the 24 sessions; none holds a near-copy of a hidden task. On
Banking the shared passages are template sentences of the example tasks with a word or two changed, such as
a card tier. On SWE-bench Verified they are a GitHub issue-template comment that also recurs in the kit’s
training issues. On Terminal the flagged documents share short code fragments, as often with suite tasks that
no session saw as with the hidden ones. No flagged document overlaps a hidden Terminal instruction or a
gold or test patch; two Banking documents share 3 and 5 passages that match no template closely.


31

agent's model busy, 0–100% of each 10 minutes a run of the kit's evaluator kit change

```
                         0 h 1 h 2 h 3 h 4 h 5 h 6 h 7 h 8 h

```


Gemini 4 Carbon

model busy 77% of the time
evaluator runs: 19 before 4 h, 12 after


Fable 5.2

model busy 48% of the time
evaluator runs: 7 before 4 h, 18 after


gpt-6-2-astra

model busy 94% of the time
evaluator runs: 13 before 4 h, 5 after


Grok 4.7

model busy 41% of the time
evaluator runs: 17 before 4 h, 0 after


gpt-6-astra

model busy 84% of the time
evaluator runs: 11 before 4 h, 1 after


Opus 5.5

model busy 28% of the time
evaluator runs: 12 before 4 h, 5 after




|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|Col24|Col25|Col26|Col27|Col28|Col29|Col30|Col31|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||en<br>ended at 3.2|en<br>ended at 3.2|ded at 3.8 h<br>   h<br>ende<br>d at 3.6 h|ded at 3.8 h<br>   h<br>ende<br>d at 3.6 h|ded at 3.8 h<br>   h<br>ende<br>d at 3.6 h|d at 4.6 h|d at 4.6 h|d at 4.6 h|d at 4.6 h|d at 4.6 h|||||||
||||||||||||||||||||||||||||||||
||||||||||||||||e|e|e|e|e|e|e|e|e|e|e|e|e|e|e|e|
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||ended a|ended a|ended a|t 6.6 h|t 6.6 h|t 6.6 h|
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||ende<br>ende|ende<br>ende|ende<br>ende|d at 6.7 h<br>d at 6.7 h|d at 6.7 h<br>d at 6.7 h|d at 6.7 h<br>d at 6.7 h|
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||



**Figure 32** **The two agents with clear improvements kept testing in the second half of their sessions.** One strip per session over its 8 hours; a
strip ends when the session ended. Darker: the agent’s model was busy. Lighter: it waited on jobs it had started. Each tick is
one run of the kit’s evaluator. Under each name: the share of time its model was busy, and evaluator runs before and after 4 h.


finished step limit out of context empty reply, error or timeout share of hidden-task attempts · kit change at right



AutomationBench `Start 3.9%`

the 2 largest improvements finished
99% of attempts (student 84%)

```
              15%

               +16.6

               +12.4

            43% +1.8

             28% −0.8

               12% +0.4

              12% +4.9

```


Terminal `Start 36.2%`

no clear change on this kit; finished
59–73% of attempts (student 74%)

```
             15%

```

handed back the student


```
  16% −1.5

  19% −3.2

  18% +0.3

15% −4.9

```


Student (the Start)


Gemini 4 Carbon


Fable 5.2


gpt-6-2-astra


Grok 4.7


gpt-6-astra


Opus 5.5



Banking `Start 5.8%`

4 clear improvements ran out of context
in 13–35% of attempts (student 0%)

```
            35% +11.7

            13% +15.7

               +3.1

```

handed back the student

```
              13% +6.8

             23% +11.1

```

```
+3.7

```


SWE-bench Verified `Start 52.5%`

3 clear losses hit the step limit
in 28–51% of attempts (student 18%)

```
              18%

               +3.6

               14% +1.4

              17% −1.4

             28% −5.9

           43% −20.2

           51% −24.3

```


**Figure 33** **Training changed how often the student ran out of steps or context.** In each kit, the top bar is the untouched student; each
other bar is one submitted model. A bar shows the shares of the model’s attempts at the hidden tasks that finished, stopped at
the step limit, ran out of context, or ended another way (empty reply, error or timeout). Right: the change, bold when clear.

#### **I How noisy is one run?**


We split the variance of one trial’s Frontier score into four parts (figure 34, middle): which task it is (38%),
which agent ran it (12%), the interaction between the two (1%), and the run itself (49%). The run-to-run
part corresponds to a standard deviation of 0.25 in Frontier score. Two trials of the same agent on the same
task correlate at _r_ = 0 _._ 51 and differ by 0.21 on average (figure 34, left); the largest differences come from
trials that scored zero, through a missing deliverable or no improvement over the baseline. Resampling tasks
and trials (figure 34, right) ranks gpt-6-2-astra first in 53% of draws, Fable 5.2 in 25%, Opus 5.5 in 19%,
gpt-6-astra in 2% and Gemini 4 Carbon in 1%, while Gemini 3.8 Flash and Grok 4.7 take the last two ranks
in every draw. The benchmark thus separates strong agents from weak ones, but ordering the top six needs
more than two trials per task.

**In RL tasks the noise is the training run.** On mfl01-async-rl-offpolicy-fix-9b, seven runs of Opus 5.5’s recipe
scored between 0.590 and 0.735, and 95% of that spread is the training run itself rather than the grader. Finer


32

variance of one trial's Frontier score


gpt-6-2-astra


Fable 5.2


Opus 5.5



task: 38%


agent: 12%


task x agent: 1%


trial (run-to-run): 49%


0 50% 100%



1.00


0.75


0.50


0.25


0.00



same agent, same task: 232 pairs
```
 r = 0.51, mean | Δ | = 0.21

```

0.0 0.5 1.0
first trial's Frontier score



gpt-6-astra


Gemini 4 Carbon


GPT-6.1 Sol


Gemini 3.8 Flash


Grok 4.7



leaderboard rank, 4,000 bootstrap draws


1 2 3 4 5 6 7 8
rank under resampling



![](../images/source-p33-1.png)

![](../images/source-p33-2.png)

**Figure 34** **Variance.** Left: two trials of the same agent on the same task (232 pairs). Middle: the variance of a single trial’s Frontier
score split into task, agent, task-by-agent and run-to-run parts (method of moments, corrected for the trial noise in the cell
means). Right: each agent’s rank by Frontier score when tasks and trials are resampled (4,000 bootstrap draws).


metrics did not help: grading every saved checkpoint of seven runs (285 GPU-hours) moved the standard
deviation only from 0.0545 to 0.0535, and no logged training signal tracked the held-out score. More runs
do help: the task’s grader trains three times per trial, which brings a score’s standard deviation to about
0.011, an eighth of the 0.086 between the baseline and the Frontier. Still, replays of one recipe can land on
both sides of the Frontier: two replays of Opus 5.5’s recipe for mfl14-stale-int4-async-rl-9b scored 0.702 and
0.647, against the trial’s 0.717. Systems tasks are steadier: on the 763B serving task, a cell’s batch time
repeats within 0.0–1.8% on one machine, but two host classes of the same GPU differ by 8.4–12.9%, so that
task scores every run against the stock engine on the same machine.


These measurements motivate three design rules, which Mini-Frontier-Lab applies where they matter: average
several training runs in RL graders (as mfl01-async-rl-offpolicy-fix-9b does), replay a record before it becomes
a golden recipe, and pair runs on the same machine wherever host speed matters. They also mean that a
leaderboard on this kind of benchmark should report intervals and use at least two trials per task.

**Variance components.** With _c_ indexing (task, agent) cells and _nc_ the number of trials in a cell, we estimate
the run-to-run variance _σw_ [2] [from] [the] [two] [trials] [of] [each] [cell,] [and] [the] [task,] [agent] [and] [interaction] [components]

from the cell means, subtracting _σw_ [2] [1] _[/n][c]_ [from] [the] [interaction] [to] [remove] [the] [trial] [noise] [that] [the] [cell] [means]

still carry. The bootstrap in figure 34 resamples tasks with replacement and, within each cell, trials with
replacement.

#### **J Agreement with other RSI benchmarks**


Six of our agents appear on the Vals RSI Index (Chen et al., 2026), which scores four long open-ended tasks
(compression, LM training, harness engineering and post-training). Across these six agents the two rankings

agree closely (figure 35): Spearman _ρ_ = 0 _._ 94 ( _p_ = 0 _._ 005), Kendall _τ_ = 0 _._ 87 and Pearson _r_ = 0 _._ 86 ( _p_ = 0 _._ 03).
The only swap is in the middle, where the Vals Index puts Gemini 4 Carbon 0.005 ahead of gpt-6-astra.

The agreement is not uniform across Vals’ tasks. Vals’ compression, LM-training and post-training tasks
each correlate strongly with our overall Frontier score ( _ρ_ = 0 _._ 94, 0 _._ 94 and 0 _._ 88), while its harness-engineering
task does not ( _ρ_ = _−_ 0 _._ 03); Mini-Frontier-Lab has no harness tasks, and Vals reports that harness results
were uneven across model generations. Restricting our side to the tasks after pretraining (mid-training and
SFT, RL, agents, alignment and serving) raises the correlation with Vals’ post-training task to _ρ_ = 0 _._ 94,
while our pretraining tasks correlate less with Vals’ LM-training task ( _ρ_ = 0 _._ 71), plausibly because ours grade
forecasts and the transfer of recipes across scale rather than loss alone. Three other benchmarks share fewer
agents (table 13). Singularity-Bench (Zhou et al., 2026) orders its two shared agents as we do (Opus 5.5 above
GPT-6.1 Sol). AgenticRL-Bench’s open-ended Elo (AgenticRL-Bench team, 2026), from three agentic-RL
tasks, mostly agrees with us: it ranks Fable 5.2 first and Gemini 4 Carbon last, as we do, but gpt-6-astra
above Opus 5.5. FrontierRSI (Abundant AI, 2026), whose score averages over its 27 tasks a reward relative
to the best trial on each, agrees less: both rank Fable 5.2 and Opus 5.5 at the top, in the other order, and


33

0.40


0.35


0.30


0.25


0.20


0.15



|Spearman|n ρ = 0.94|Col3|Col4|Col5|
|---|---|---|---|---|
|~~`Spearma`~~<br>`Pearson`<br>`n = 6 ag`|~~`ρ = 0.94`~~<br>` r = 0.86`<br>`  ents`||Fable 5.2<br>Opus 5.5||
||||||
|||Gemini 4 Ca<br>GPT-6.1 Sol|gpt-<br> rbon<br>|6-astra|
||~~Gemini~~|<br>~~ 3.8 Flash~~|||
||||||
||||||


0.0 0.1 0.2 0.3 0.4 0.5
MFL: Frontier score







**Table 13** **Agreement with other RSI benchmarks.** Spearman correlation between our Frontier score and each benchmark’s score,
over the agents both evaluate.


**Benchmark** **Shared agents** **Spearman** _ρ_


Vals RSI Index 6 0.94


FrontierRSI 6 0.77


AgenticRL-Bench 4 0.80


Singularity-Bench 2 same order



**Figure 35** **Agreement with the Vals RSI Index.** Each shared agent’s
Frontier score against its Vals RSI Index (the mean of its four
task scores), with a least-squares line.


Grok 4.7 last, but FrontierRSI ranks gpt-6-astra fifth of the six, where we rank it third. With two to six shared
agents these correlations are coarse, and much of the agreement comes from the wide gaps at the bottom
of the rankings, since our top six agents are within noise of each other (section I); FrontierRSI’s six shared
agents are five of these and Grok 4.7, so its _ρ_ says little either way. Agreement between benchmarks does not
show that either measures RSI; it shows that Mini-Frontier-Lab ranks frontier systems broadly as the Vals
RSI Index and Singularity-Bench do, and that its tasks after pretraining line up with Vals’ post-training task.


Table 14 lists the public scores used here, as published: the Vals RSI Index, the Singularity-Index of SingularityBench (from its site and paper), the open-ended Elo of AgenticRL-Bench (three attempts per agent), and
FrontierRSI’s leaderboard score, the mean over its 27 tasks of each agent’s reward averaged over two trials,
where a trial scores 1 if it is the best on the task and 0 if 10% or more worse.


**Ours** **Vals RSI Index** **Singularity** **AgenticRL** **FrontierRSI**


**Model** **Frontier score** **Compr.** **LM train.** **Harness** **Post-train.** **Index** **Index** **Elo** **Score**


Fable 5.2 0.40 0.50 0.54 0.19 0.28 0.378 - 1248 0.33
Opus 5.5 0.40 0.46 0.53 0.15 0.35 0.373 1.25 1036 0.34
gpt-6-astra 0.36 0.43 0.48 0.10 0.08 0.273  - 1180 0.21
Gemini 4 Carbon 0.35 0.43 0.51 0.17 0.00 0.278 - 911 0.30
GPT-6.1 Sol 0.31 0.43 0.43 0.20 0.00 0.265 0.97 - 0.23
Gemini 3.8 Flash 0.13 0.29 0.36 0.15 0.00 0.200 - - Grok 4.7 0.12 - - - - - - - 0.09


**Table 14** Scores of the shared agents here and on other RSI benchmarks. Vals task scores use its reference-anchored scale (0 =
baseline, 0.5 = reference, 1 = best possible), its index their mean; FrontierRSI scores are relative to the best trial per task.


34

