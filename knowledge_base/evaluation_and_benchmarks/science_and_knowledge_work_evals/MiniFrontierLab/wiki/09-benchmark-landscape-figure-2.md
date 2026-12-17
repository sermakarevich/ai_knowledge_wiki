> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Benchmark landscape (Figure 2): 716 tasks across 18 benchmarks
**In one sentence:** Figure 2 places 716 tasks from 18 benchmarks by GPU-compute budget and a combined model size (the median of the given, trained and delivered sizes), and on that measure Mini-Frontier-Lab's median task ties RSI-Infra Bench for the largest median model at 9.65B, with only Singularity-Bench's and PreTrainBench's median tasks having more GPU compute.

## Key points
- Figure 2 covers 716 tasks: the 29 of Mini-Frontier-Lab's evaluation set and every task of the other 17 benchmarks, read from each benchmark's public task files in November and December 2026, with FrontierRSI's tasks taken from its site's task data and RSI Bench represented by the 45 tasks of its leaderboard.
- PreTrainBench's single task takes the median final model of its 24 leaderboard runs, 1.6B, because its agent chooses its model's size, and RSI-Inference Bench's frozen models of up to 1.6T count only as given.
- Each task records three total-parameter sizes — given (largest model in the start state), trained (largest model whose weights the agent's own runs update) and delivered (the model the scored artifact is, or becomes when the grader trains it) — and the combined size plotted is their median, so a model that is only given, frozen or served cannot lift a task alone.
- GPU compute per task is a budget, not usage: the number of GPUs times the vendor's peak dense BF16 FLOP/s (989 TFLOP/s for an H100 or H200, 312 for an A100, 148 for an H20, 500 for an RTX PRO 6000, 2,250 for a B200 and 2,500 for a GB300) times the agent's clock.
- The median-size ordering does not depend on the median rule: the trained size alone gives the same order of benchmarks, and a geometric mean of the three sizes (a missing model counted as 1 or as 100 parameters) moves no benchmark more than three places and keeps Mini-Frontier-Lab first.
- Three readings favour the other benchmarks rather than Mini-Frontier-Lab: FrontierRSI's harness tasks give a 30.5B model that no agent trains, Singularity-Bench's cluster task drives 16 GPUs from a container without one and is counted as 16 GPUs, and FantasticML tasks that cap a model at their largest reference method count at that cap.
- In Table 7, Our Benchmark's median task has median GPU compute 3.4×10^20 FLOP, median combined size 9.65B and largest combined size 763B, with 22 of its 29 tasks at ≥1B and 19 at ≥9B, while the 17 others together (687 tasks) have median GPU compute 3.2×10^18 FLOP, no median combined size, and a largest combined size of 36B.
- Every task runs on one node of eight GPUs — described as the smallest unit on which LLM development keeps its real systems problems — in sealed containers with an offline agent phase, and every finished trial is read by an automatic auditor that flags rule violations for human review.

---
## Figure 2: 716 tasks, three model sizes per task

Figure 2 places 716 tasks of 18 benchmarks: the 29 of our evaluation set and every task of the 17 others. For each task the authors record the GPUs in the agent's environment, their type, the agent's clock and three model sizes:

- **given**: "the largest model in the start state, in any role (trained, served, frozen or teacher)"
- **trained**: "the largest model whose weights the agent's own runs update, a LoRA at its base model's size and a model trained from scratch at its own size"
- **delivered**: "the model the scored artifact is, or becomes when the grader trains it; data the grader trains on counts at the trained model's size, and code that only runs a frozen model counts as none"

Sizes are total parameters, the Hugging Face safetensors total where the model is public (for a 4-bit checkpoint, its unquantized release's), "so that a model counts the same in every benchmark"; models used only by a hidden grader or reached only through an API are left out.

![Figure 2 (a) given: largest model at the start](images/source-p21-1.png)

![Figure 2 (b) trained by the agent](images/source-p21-2.png)

![Figure 2 (c) delivered: the scored model](images/source-p21-3.png)

The combined size is the median of the three sizes: "the size that at least two of them reach, with a missing model below every size; the rule has no tunable parameter, and a model that is only given, frozen or served, cannot lift a task alone."

## Size and compute counting rules, and robustness

GPU compute is a budget, not usage: number of GPUs × vendor's peak dense BF16 FLOP/s × agent's clock. The peaks used are:

| GPU | Peak dense BF16 (TFLOP/s) |
|---|---|
| H100 or H200 | 989 |
| A100 | 312 |
| H20 | 148 |
| RTX PRO 6000 | 500 |
| B200 | 2,250 |
| GB300 | 2,500 |

Robustness of the ordering: "The benchmarks' order by median size does not hang on it: the trained size alone gives the same order, and a geometric mean of the three sizes (a missing model counted as 1 or as 100 parameters) moves no benchmark more than three places and keeps ours first."

Readings that favour the other benchmarks:

- FrontierRSI's harness tasks give a 30.5B model that no agent trains (the trained and combined sizes leave it out).
- Singularity-Bench's cluster task drives 16 GPUs from a container without one, "which we count as 16 GPUs".
- FantasticML's tasks that cap a model at their largest reference method count at that cap.

Caveats on provenance: some MLS-Bench, FantasticML and RSI Bench sizes are estimated from model configurations, and the Vals RSI Index's two tasks that train from scratch sit at their published reference sizes. Table 7 lists each benchmark's median task, and figure 21 shows the three sizes separately and one panel per benchmark.

## Large-scale training runs

Figure 2 also places DeepSeek-V3, whose GPU hours are published: 2.788M H800 hours; 671B parameters, 37B of them active for each token. Its GPU compute is GPU hours times 989 TFLOP/s, the H800's dense BF16 peak, and its size is total parameters, as for the tasks.

GPT-4's GPU hours are not published: it sits at the training compute estimated from OpenAI's published loss chart, 1.235×10^25 FLOP (ridgerzhu.com, 2026), and at the 1.8T parameters reported for it (Epoch AI, 2026), "neither confirmed by OpenAI". Training compute counts the FLOP a run used, only part of its GPU compute, "so GPT-4's true point lies further right". Figure 22 redraws figure 2 with every benchmark named, and with the 47 tasks whose GPU compute lies left of its axis and the 2 whose model lies below it.

## Figure 21 breakdown and Table 7: each benchmark's median task

Figure 21 caption: "Top: GPU compute per task against (a) the largest model given at the start, (b) the largest model the agent trains and (c) the delivered model; the number in each corner counts the tasks with neither a GPU nor a model, and the dotted lines mark 1 H100 for 10 hours and 8 H200s for 12 hours. Bottom: one panel per benchmark, with its number of tasks; hollow, the given model; filled, the trained model; grey, every other task's trained model."

| Benchmark | Tasks | GPU compute median (FLOP) | Combined size median | Combined size at largest | Tasks at ≥1B / ≥9B |
|---|---|---|---|---|---|
| **Our Benchmark** | **29** | 3.4×10^20 | **9.65B** | **763B** | **22 / 19** |
| RSI-Infra Bench | 8 | 1.4×10^20 | 9.65B | 14.7B | 6 / 4 |
| PostTrainBench | 24 | 3.6×10^19 | 4.02B | 4.3B | 24 / 0 |
| PreTrainBench | 1 | 1.4×10^21 | 1.6B | 1.6B | 1 / 0 |
| Singularity-Bench | 6 | 4.3×10^20 | 1.24B | 31.2B | 3 / 1 |
| Vals RSI Index | 4 | 8.5×10^19 | 290M | 36B | 1 / 1 |
| RE-Bench | 7 | 5.7×10^19 | 96M | 1.56B | 3 / 0 |
| FantasticML | 48 | 1.3×10^20 | 44M | 9.65B | 12 / 1 |
| RSI Bench | 45 | 2.1×10^19 | 22M | 5.12B | 10 / 0 |
| MLS-Bench | 140 | 3.6×10^19 | 1M | 7.24B | 2 / 0 |
| RSI-Inference Bench | 37 | 2.4×10^20 | none | none | 0 / 0 |
| OpenRSI AI-Infra-Bench | 8 | 8.5×10^19 | none | none | 0 / 0 |
| AgenticRL-Bench | 22 | 2.8×10^19 | none | 31.2B | 9 / 1 |
| FrontierRSI | 27 | 7.1×10^18 | none | 4.02B | 5 / 0 |
| Φ-Bench | 85 | 8.0×10^17 | none | 494M | 0 / 0 |
| Terminal-Bench 2.1 | 89 | no GPU | none | 15M | 0 / 0 |
| Terminal-Bench 4.0 | 66 | no GPU | none | 360M | 0 / 0 |
| Terminal-Bench Science | 70 | no GPU | none | 29K | 0 / 0 |
| The 17 others together | 687 | 3.2×10^18 | none | 36B | 76 / 8 |

Table 7 note: "Each benchmark's median task, sorted by median combined size, then by median compute. A median is a task's value; for an even number of tasks, the upper of the two middle tasks. Terminal-Bench 4.0 gives 3 of its 66 tasks one H100 for 8 hours."

Figure 22 caption: "**Our median task has the largest model of the 18 benchmarks, level with RSI-Infra Bench, and only Singularity-Bench's and PreTrainBench's median tasks have more GPU compute.** The tasks and medians of figure 2, with each benchmark in its own colour and marker and its median task named. The axes stop at the tasks' own range; the large-scale training runs of figure 2 lie beyond the right edge, near 10^25 FLOP. Dotted lines mark 1 H100 for 10 hours and 8 H200s for 12 hours. Outlined: Terminal-Bench 4.0's 3 tasks with one H100."

![Figure 22: tasks and medians of figure 2, each benchmark named](images/source-p22-1.png)

## C What one 8-GPU node holds

**Why eight GPUs.** "Every task runs on one node of eight GPUs. It is the smallest unit on which LLM development keeps its real systems problems: tensor and expert parallelism, a rollout engine running next to a trainer, weight synchronization between them, long sequences that must be split across devices, and models that do not fit on one accelerator. It is also small enough to give feedback within a working day."

| Regime | Scale on one node | Example task |
|---|---|---|
| Pretraining from scratch, ~10^20 FLOP | ladders of ≤10^18 FLOP runs; a scarce language in a 50B-token pool | mfl15-pretrain-speedrun-12h; mfl16-scaling-law-forecast; mfl17-scarce-language-repetition |
| Mid-training & SFT | 9–35B models, 1M-token sequences | mfl02-long-context-training-27b |
| RL | 9B dense, 30–35B MoE | mf08-competition-math-rl-moe-30b |
| Agents | 9B agent, served 27–30B teachers | mfl11-cross-tokenizer-distill-9b |
| Alignment & Serving | 9–30B models; a 763B MoE | mfl38-attack-robust-unlearning-27b; mfl42-near-lossless-serving-763b |

Table 8 note: "What one 8-GPU node holds, by training regime, with an example task for each scale. SFT is supervised fine-tuning, RL reinforcement learning and MoE mixture of experts."

**Compute.** Eight H100s deliver about 7.9 PFLOP/s of dense BF16 at peak, or about 1.4×10^20 FLOP in 12 hours at 40% utilization. By the usual 6ND estimate of the compute to train N parameters on D tokens (Hoffmann et al., 2022), that pretrains a model of 1–1.5B parameters on 15–25B tokens. This is the scale of the speedrun and nanochat recipes (Jordan et al., 2024; Karpathy, 2025) and of the models the agents built in the full-loop (0.97–2.14B parameters, section 3.3).

**Pretraining.** That scale is small next to larger runs: SmolLM3's pretraining used 384 H100s. Our pretraining tasks therefore grade proxies that predict scale: forecasts from small ladders (mfl16-scaling-law-forecast), wins that must survive 40× more compute (mfl33-wins-that-survive-40x), and recipes at three sizes (mfl31moe-recipe-three-sizes).

**Post-training.** Here one node reaches much larger models. It holds full RL of a 9B dense model (Qwen3.5 9B, seven tasks), RL of a 30B mixture-of-experts (MoE) model (mfl08-competition-math-rl-moe-30b), mid-training of Marin's 9.7B base (mfl30-math-midtrain-9p7b) (Marin team, 2025), editing a 27B model (mfl21-fresh-news-closed-book-27b) and LoRA fine-tuning of a 27B model on 1,048,576-token sequences (mfl02-long-context-training-27b).

**Serving.** One task (mfl42-near-lossless-serving-763b) serves a 763B MoE model on one node and may change its numerics, by lower precision or pruning, as long as answer quality holds; stock vLLM reaches 8,484 output tokens per second on 8× H200 with the vendor's recipe.

## D Reliability

**Containment.** A trial runs on a fresh 8-GPU machine, in sealed containers, with an offline agent phase. Its deliverables are sealed and passed to the task's hidden grader, which lives with its hidden data in a separate container and scores only what the agent delivers. Every finished trial is also read by an automatic auditor that flags rule violations for human review (section 3).

**Measuring the capability.** Frontier reliability frameworks treat AI that automates AI research as a capability that calls for stronger safeguards (OpenAI, 2025; Anthropic, 2026b; Google DeepMind, 2026). Inside these containers one can measure how fast agents advance LLM R&D, the capability those frameworks track.

**Covers:** Figure 2 placing 716 tasks of 18 benchmarks by GPU compute and model size, with Figures 21–22 and Table 7; Appendix C "What one 8-GPU node holds" (Table 8) and Appendix D "Reliability" (pp. 20–22)
