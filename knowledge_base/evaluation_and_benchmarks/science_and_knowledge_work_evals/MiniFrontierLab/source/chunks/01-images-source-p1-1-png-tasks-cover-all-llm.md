# ![](../images/source-p1-1.png) ``` TASKS COVER ALL LLM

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
