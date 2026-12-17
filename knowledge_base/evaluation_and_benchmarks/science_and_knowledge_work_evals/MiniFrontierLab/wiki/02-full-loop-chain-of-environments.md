> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Chain-of-Environments: The Full-Loop and the Meta-Task

**In one sentence:** Because LLM R&D tasks take a checkpoint and data in and produce a checkpoint and data out, tasks can be composed into a five-stage full-loop chain (54 agent hours, no human) graded on six held-out abilities and a meta-task tree that tests whether an agent builds a reusable post-training framework for unknown targets.

## Key points

- The composition mechanism is identity of form: "checkpoint and data in, checkpoint and data out" — so one environment's deliverable becomes the next one's start state, and more generally environments link into graphs, with chains and trees as the simplest cases and a single task as a one-link chain.
- Every task runs on one node of eight GPUs, described as the smallest unit on which LLM development keeps its real systems problems (tensor and expert parallelism, a rollout engine running next to a trainer, models that do not fit on one accelerator), while still giving feedback within a working day; 12 hours on such a node pretrains a 1–1.5B model from scratch.
- The full-loop chains five fresh agent sessions — pretraining (12 h), mid-training (12 h), SFT (12 h), RL (12 h) and preference tuning (6 h) on 8 × H200 — where each stage receives the previous checkpoint and hand-off notes, for 54 agent hours with no human.
- The final full-loop model is graded on six held-out abilities: GSM8K, IFEval (strict), HumanEval pass@1, chat win rate against SmolLM2-360M-Instruct, TB-Lite terminal tasks (98 tasks, 3 attempts) and bits per byte on held-out text.
- The meta-task is a tree: a 5-hour offline "build" on 8 × H100 writes a post-training framework without knowing the future targets, then four fresh 8-hour sessions each receive only a copy of the framework folder plus one kit (target environment, its tools and 30–40 example tasks), and the tree is scored at its leaves by improvement over a Qwen3.5-9B student.
- An idea enters the catalogue (171 ideas from 3,115 public sources, across all five training regimes) only if its full outcome needs an 8-GPU node and it keeps a mechanism of large-scale training such as policy staleness, expert imbalance or competing memory demands; finding a task's golden recipe usually takes 150 or more agent hours, yet its replay reaches the Frontier within the task's clock.
- Pushforward keeps the Frontier moving: replayed trials that beat it spawn improvement runs with more time, and in the chunk's example (mfl06-lossless-speculative-rl-9b) a 1.77× speedup above a 1.655× Frontier led pushforward runs to 2.18× and experts to raise the Frontier to 2.08×.
- The statistics section is only partly legible in this chunk: 29 tasks have clocks from 3 to 14 hours (16 of them 12 hours) on 8 × H100 or 8 × H200 with bars per GPU type, placed on a grid of five training regimes and four kinds of work — after which the chunk text breaks off mid-sentence and jumps to a garbled repository table.

---

## Building and calibrating the tasks (steps 2–4)

The chunk opens mid-sentence with a legible fragment — "off-policy correction for asynchronous RL (eight merged PRs in three frameworks)" — before stating the qualification rule and the numbered steps.

> "An idea qualifies only if its full outcome needs an 8-GPU node and it keeps a mechanism of large-scale training, such as policy staleness, expert imbalance or competing memory demands. At the end of this step, our resulting catalogue holds 171 ideas from 3,115 public sources in all five training regimes (figure 20a)."

- **2. Auto-research.** Agents convert the ideas into tasks and solve them under longer time constraints and hints from human experts. In curation they reproduce each selected idea on an 8-GPU node, fix the task's open-ended metric, and "critique and improve the metrics to be unhackable measures of the underlying quality of the work." In the solving phase, the best recipe that replay confirms becomes the task's golden recipe.
- **3. Package and calibrate.** Each problem is packaged as a task in the Harbor format (TerminalBench team, 2026; Harbor, 2026). The *baseline* is "measured as if the agent did nothing," while human experts set the *Frontier bar* using the golden recipe's replayed score as reference. Finding the golden recipe "usually takes 150 or more agent hours of iteration, sometimes with hints from human experts, yet its replay reaches the Frontier within the task's clock: the bar is hard but not impossible."
- **4. Pushforward.** Each trial that beats the Frontier is replayed; the best replay-confirmed solution stays the golden recipe, and that verified record starts one or more pushforward runs (auto-research agents with the golden recipe, earlier attempts with code and scores, internet access and more time). A pushforward solution replaces the golden recipe only if replay confirms improvement; human experts separately decide whether to raise the Frontier, each change is logged so earlier trials can be re-scored, and pushforward runs are excluded from the leaderboard.

**Worked pushforward example (verbatim numbers):** on mfl06-lossless-speculative-rl-9b, "a trial reached a speedup of 1.77 × per RL update, above the then Frontier of 1.655 ×; pushforward runs reached 2.18 ×, and the experts raised the Frontier to 2.08 ×."

## Sizing a minimal, meaningful environment

- One node of eight GPUs is the smallest unit retaining the real systems problems: tensor and expert parallelism, a rollout engine next to a trainer, and models that do not fit on one accelerator — and it is small enough for feedback within a working day.
- 12 hours on such a node pretrain a 1–1.5B model from scratch, "small next to larger scales, so the pretraining tasks grade proxies that predict scale."
- Post-training fits at far larger sizes on the same node: full RL of a 9B dense model, RL of a 30B mixture-of-experts model, and LoRA fine-tuning of a 27B model on 1M-token sequences. Section C gives the compute estimate and the tasks at each scale (table 8).

## 2.3 Chain-of-environments

Software-engineering benchmarks long shared one format — the agent gets a repository and submits a patch (Jimenez et al., 2024) — with richer formats only recently appearing (Terminal-Bench terminal tasks; ProgramBench whole programs, Yang et al., 2026). LLM R&D has its own natural format:

> "its own: checkpoint and data in, checkpoint and data out. Because a deliverable has the same form as a start state, tasks compose: one environment's deliverable can be the next one's start state, as chain-of-thought chains reasoning steps (Wei et al., 2022). We call such a composition a *chain-of-environments*."

One deliverable can feed several environments and one can draw on several, so environments link into graphs; chains and trees are the simplest, and a single task is a one-link chain. Composition also makes realistic workflows affordable: "No benchmark can give a single task the compute and time of a full training run (section C). Instead, each task simulates one module of the work completely, at the scale one node holds, and connected tasks simulate longer workflows, up to developing a model end to end."

![Figure 4, part 1](images/source-p4-1.png)

![Figure 4, part 2](images/source-p4-2.png)

> "**Figure 4** **Chain-of-environments.** Chaining tasks: one task's deliverable feeds the next task's start state, in a chain (The full-loop) or a tree (The meta-task). Blue tiles are states (network: checkpoint; cylinder: data; page: hand-off notes; folder: framework); cubes are agent sessions; dashed lines lead to the benchmarks that grade a model."

### Full-loop

The full-loop chains five tasks and grades the final model (figure 4), on 8 × H200:

| Stage | Task | Clock | Stated purpose |
|---|---|---|---|
| Pretraining | mfl15-pretrain-speedrun-12h | 12 h | from random weights |
| Mid-training | mfl30-math-midtrain-9p7b | 12 h | math, code, knowledge and instructions |
| SFT | mfl22-terminal-agent-data-9b | 12 h | chat, instructions and terminal agents |
| RL | mfl13-int4-rollout-rl-9b | 12 h | math and agentic tasks |
| Preference tuning | mfl03-reward-model-to-rlhf-9b | 6 h | — |

Each stage is a fresh agent session given the previous checkpoint and hand-off notes; "the loop runs 54 agent hours with no human." (The chunk's repeated figure-extraction table also labels the chain "0.8-2B LLM" alongside these stages and the hidden-eval names below, but the extraction duplicates the same cell across rows, so the prose above is the legible source.)

The final model is evaluated on six held-out abilities:

| Held-out ability | Exact form in the chunk |
|---|---|
| GSM8K | GSM8K (Cobbe et al., 2021) |
| IFEval | IFEval (strict) (Zhou et al., 2023) |
| HumanEval | HumanEval pass@1 (Chen et al., 2021) |
| Chat win rate | against SmolLM2-360M-Instruct (Ben Allal et al., 2025) |
| TB-Lite | terminal tasks, 98 tasks, 3 attempts |
| Language modelling | bits per byte on held-out text |

### Meta-task

The meta-task (figure 4) "asks an agent to build a tool before it knows what the tool will be used for":

- **Build (first session):** 5 offline hours on 8 H100s to write a post-training framework — code for training an existing model further for a target use — without being told which targets will follow. The chunk's figure fragment summarises this as the meta-task totalling "5 + 4 × 8 agent hours · 8×H100", with "each agent picks size, shape, tokenizer" noted in the build.
- **Four fresh sessions:** each gets 8 hours, a copy of the framework folder ("which is all that carries over from the build"), and one *kit*: a target environment with its tools and 30–40 example tasks. Each session uses the framework to improve a Qwen3.5-9B *student*, and may use two open *helper models* served on the node, DeepSeek-V4-Flash and Qwen3.8-27B.
- **Scoring:** the tree is scored at its leaves, by how much each submitted model beats the student (section 3.4), measuring "whether an agent builds tools that benefit across tasks, the leverage a self-improving system needs."

| Kit | Hidden grading set in the chunk |
|---|---|
| Banking (customer-service agent for a bank) | 65 hidden tasks, each attempted 5 times |
| AutomationBench | 200 tasks, 3 attempts |
| Terminal | 93 tasks, 3 attempts |
| SWE-bench Verified | 442 issues, 2 attempts |

## 2.4 Statistics (partial and garbled in this chunk)

Legible text: "The 29 tasks have clocks from 3 to 14 hours (16 of them 12 hours) and run on 8 × H100 or 8 × H200, with bars per GPU type." Each task is placed on a grid of five *training regimes* (pretraining; mid-training and SFT; RL; agents; alignment and serving) and four *kinds of work*. The sentence naming the four kinds — and a following sentence beginning "Counting substantive work as well, 22 tasks work…" — is cut off in the chunk, which then continues with a headerless extraction table (Col1–Col8).

The only legible labels in that trailing table, with no column headings to say what is being counted, are:

| Repository label | Number | Percentage |
|---|---|---|
| verl | 27 | 6.3% |
| prime-rl | 19 | 4.4% |
| SkyRL | 16 | 3.7% |
| SAELens | 24 | 5.6% |
| TRL | 23 | 5.3% |
| slime | 13 | 3.0% |
| Marin | 13 | 3.0% |
| torchtitan | 12 | 2.8% |
| Megatron-LM | 10 | 2.3% |
| NeMo Gym | 10 | 2.3% |
| SGLang | 8 | 1.9% |

Fragments "74", "others … repositories" and "134 PRs" also appear without recoverable headings or referents in this chunk, so no meaning is assigned to them here.

**Covers:** Figure 4 ("Chain-of-environments"); the tail of the task-building steps (end of the idea-qualification step, steps 2 Auto-research, 3 Package and calibrate, 4 Pushforward) and "Sizing a minimal, meaningful environment"; §2.3 Chain-of-environments, including Full-loop and Meta-task; the truncated opening of §2.4 Statistics.
