# |checkpoint, 0.8-2B|Col2|GSM8K hidden eval| |---|---|---| |pen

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
