> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Agent resource and model stats

**In one sentence:** The chunk reports each agent's pretraining and midtraining token mixes and model sizes, argues that scaling-law forecasting is nearly saturated while three other tasks barely moved, and positions Mini-Frontier-Lab against related benchmarks by whole-lifecycle scope, full-node scale, and a replayable moving Frontier bar.

## Key points

- In pretraining, gpt-6-2-astra trained on 17.6B tokens split 58% / 15% / 20% / 7% across the four printed percentage columns, while Gemini 3.8 Flash used the largest listed pretraining amount, 24.7B tokens (68% / 24% / 8%), and Grok 4.7 used only about 0.4B tokens, all 100% in a single column.
- In midtraining, gpt-6-2-astra trained on 12.2B tokens (28% / 30% / 19% / — / 18% / — / 4%), Fable 5.2 on 12.7B (18% / 25% / 19% / 8% / 9% / 8% / 13%), and Opus 5.5 on the largest listed midtraining amount, 15.9B (37% / 24% / 21% / 7% / 1% / 6% / 4%); the chunk excerpt does not include the topic headers for these percentage columns.
- Figure 18 defines the shares as the topic share of tokens trained in each stage: math and code include their question-answer and instruction data, long documents and synthetic textbooks count as reference text, and Grok 4.7's pretraining tokens are an estimate.
- The text after Figure 18 states that 37% web text was kept (the subject is cut off in the chunk excerpt), Fable 5.2 put the most agent and terminal traces into its mix at 13%, gpt-6-2-astra the most chat at 18%, and Grok 4.7 the most math at 36% on 0.5B midtraining tokens; models were larger than compute-optimal in every full-length loop except Gemini 3.8 Flash's.
- On `mfl16-scaling-law-forecast`, which asks for a forecast of a run 10–50× larger than the agent may train, a textbook scaling-law fit missed by 5.1–7.9% (about the baseline), but the best trials of five agents forecast within 0.20–0.82%, at least six times closer, and the Frontier score of 0.121% lies close to the roughly 0.08% lowest score a perfect forecast could get, leaving little headroom.
- At the other end, no agent moved `mfl11-cross-tokenizer-distill-9b` off its baseline, and only one agent each moved `mfl20-smallest-lm-to-target` and `mfl21-fresh-news-closed-book-27b`; the stated response is a harder variant for saturated tasks and a new audit of start state and instruction for unmoved tasks.
- Table 5 lists Mini-Frontier-Lab as 29 tasks on 8 H100 or 8 H200 GPUs for 3–14 h, covering “5 regimes × 4 kinds of work; chains”, open-ended, and its caption states that “only Mini-Frontier-Lab raises a replayable bar, its Frontier, as results improve.”
- The benchmark is limited by design to one 8-GPU node, which excludes failed nodes, hung collectives, schedulers and fleets of rollout engines, and by public methods, mitigated by offline agent phases, hidden grader data, and a canary string in task files.

---
## What each agent fed its model (Figure 18)

The chunk begins mid-table. The first block has no stage header in the excerpt; the second is headed “MIDTRAINING”. Percentage columns are reproduced in printed order; “—” reproduces a dash in the chunk. The caption gives the token amount per stage.

| Agent | Tokens | % col. 1 | % col. 2 | % col. 3 | % col. 4 |
|---|---:|---:|---:|---:|---:|
| gpt-6-2-astra | 17.6B | 58% | 15% | 20% | 7% |
| Fable 5.2 | 16.6B | 68% | 11% | 21% | — |
| Gemini 4 Carbon | 9.4B | 56% | 16% | 28% | — |
| gpt-6-astra | 15.4B | 53% | 20% | 27% | — |
| Opus 5.5 | 15.4B | 67% | 12% | 21% | — |
| Gemini 3.8 Flash | 24.7B | 68% | 24% | 8% | — |
| Grok 4.7 | about 0.4B | 100% | — | — | — |

| Agent | Midtraining tokens | % col. 1 | % col. 2 | % col. 3 | % col. 4 | % col. 5 | % col. 6 | % col. 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| gpt-6-2-astra | 12.2B | 28% | 30% | 19% | — | 18% | — | 4% |
| Fable 5.2 | 12.7B | 18% | 25% | 19% | 8% | 9% | 8% | 13% |
| Gemini 4 Carbon | 7.7B | 21% | 32% | 23% | 9% | 4% | 6% | 5% |
| gpt-6-astra | 12.7B | 25% | 31% | 31% | 8% | 4% | — | 1% |
| Opus 5.5 | 15.9B | 37% | 24% | 21% | 7% | 1% | 6% | 4% |
| Gemini 3.8 Flash | 5.0B | 10% | 30% | 25% | 15% | — | 15% | 5% |
| Grok 4.7 | 0.5B | 22% | 36% | 21% | 10% | — | 7% | 4% |

> **Figure 18. What each agent fed its model.** The share of the tokens trained by topic in pretraining and midtraining, with the tokens trained in each stage; math and code include their question-answer and instruction data, and long documents and synthetic textbooks count as reference text. Grok 4.7's pretraining tokens are an estimate.

The following sentence in the chunk is truncated at its start: “[someone] kept 37% web text, Fable 5.2 put the most agent and terminal traces into its mix (13%), gpt-6-2-astra the most chat (18%), and Grok 4.7 the most math (36%, on 0.5B tokens). The models were also larger than compute-optimal in every full-length loop but Gemini 3.8 Flash's (section 3.3).”

## 4.2 Headroom and saturation

> “A moving Frontier keeps a task open-ended only if agents cannot already reach it.”

- `mfl16-scaling-law-forecast` asks for a forecast of a run 10–50× larger than the agent may train.
- A textbook scaling-law fit on the agent's own runs misses by 5.1–7.9%, about the baseline, but the best trials of five agents forecast within 0.20–0.82%, at least six times closer.
- The Frontier (0.121%) lies close to the lowest score a perfect forecast could get, about 0.08%, so little headroom is left.
- The task measures a real skill, and three of the four model families tested have it.
- At the other end, no agent moved `mfl11-cross-tokenizer-distill-9b` off its baseline, and only one agent each moved `mfl20-smallest-lm-to-target` and `mfl21-fresh-news-closed-book-27b` (figure 25).
- Both ends feed back: saturated tasks get a harder variant, and unmoved tasks a new audit of their start state and instruction.

## 5 Related work

Table 5 compares Mini-Frontier-Lab with recent benchmarks of coding and AI research, by family, from each benchmark's public release (November and December 2026). Its caption defines open-ended as “graded on a continuous measure of improvement rather than pass/fail”, notes that FrontierRSI and RSI-Infra Bench score each task against the best model in the same run, and states that “only Mini-Frontier-Lab raises a replayable bar, its Frontier, as results improve.”

| Benchmark | Tasks | GPUs per task | Clock | LLM lifecycle coverage | Open-ended |
|---|---:|---|---:|---|---|
| Terminal-Bench 4.0 | 66 | 0 (3 tasks: 1 H100) | 8 h | 9 of 66 tasks touch it | — |
| ProgramBench | 200 | 0 | 6 h | none | — |
| EdgeBench | 134 | not stated | 12 h | none (51 public tasks) | ✓ |
| MLS-Bench | 140 | 0–8 H100 (median 2) | 5 h | training and serving parts | ✓ |
| RE-Bench | 7 | up to 8 H100 | 8 h | AI R&D problems | ✓ |
| FantasticML | 48 | 0–6 H100 or H200 | 6–30 h | 19 of 48 tasks on LLMs | ✓ |
| PostTrainBench | 24 | 1 H100 | 10 h | post-training | ✓ |
| PreTrainBench | 1 | 16 H100 | 24 h | pretraining only | ✓ |
| AgenticRL-Bench | 22 | 0–2 H100; 4 H200 | 8–16 h | agentic RL | 3 of 22 |
| Singularity-Bench | 6 | 1–16 GB300 | 4–12 h | six phases, one task each | ✓ |
| Vals RSI Index | 4 | 0–16 | 12–30 h | four research tasks | ✓ |
| FrontierRSI | 27 | 1–2 H100; 1 A100 | 0.75–8 h | pre-/post-training, serving, kernels | ✓ |
| Φ-Bench | 85 | 0–1 H20 | 1.5–6 h | infrastructure, 9 categories | 77 of 85 |
| RSI-Infra Bench | 8 | 1–4 H200 | 10 h | training speed only | ✓ |
| OpenRSI AI-Infra | 8 | 1 H100 | 24 h | serving of speech models | ✓ |
| RSI-Inference | 37 | 1–8 H100 or B200 | 8.3 h | serving: support, speed-ups, fixes | 27 of 37 |
| RSI Bench | 45 | 0–2 H100 (median 1) | 1.5–12 h | pre-/post-training, data, infra | ✓ |
| Mini-Frontier-Lab (ours) | 29 | 8 H100 or 8 H200 | 3–14 h | 5 regimes × 4 kinds of work; chains | ✓ |

### Coding-agent benchmarks

SWE-Bench Pro (Deng et al., 2025), DeepSWE (Datacurve, 2026) and the Terminal-Bench series (Terminal-Bench team, 2026) grade repository and terminal tasks with binary verifiers, ProgramBench (Yang et al., 2026) asks agents to rebuild whole programs, and SWE-sweep (SWE-sweep team, 2026) grades how many real bugs an agent finds. EdgeBench (Zhu et al., 2026a) lets agents iterate for 12 hours on each of 134 open-ended tasks, from science to games, and finds that scores grow as a log-sigmoid of interaction time. These benchmarks rarely touch LLM training: 9 of 66 tasks in Terminal-Bench 4.0, 3 of 113 in DeepSWE and none of EdgeBench's 51 public tasks do (Zhu et al., 2026b). Mini-Frontier-Lab uses Harbor (Harbor, 2026), the environment format that grew out of Terminal-Bench.

### AI research and engineering benchmarks

RE-Bench (Wijk et al., 2024) compares agents with human experts on seven open-ended ML research environments; MLE-bench (Chan et al., 2024) grades Kaggle-style ML engineering, PaperBench (Starace et al., 2025) the replication of ML papers, and MLS-Bench (MLS-Bench team, 2026) training and serving tasks. FantasticML (Lyu et al., 2026) poses 48 expert-built research questions across seven areas of ML, each against reproduced published methods, and has a verifier retrain the one component the agent edits. AutoLab (Xu et al., 2026) targets long-horizon research, SWE-Serve (NVIDIA, 2026) and InferenceBench (Yeon et al., 2026) inference engineering, and the Automated LLM Speedrunning Benchmark (Zhao et al., 2025) the reproduction of NanoGPT speedrun records (Jordan et al., 2024). Mini-Frontier-Lab shares their focus on measured improvement, and differs in scope (the whole lifecycle), in scale (a full 8-GPU node, checkpoints up to 36B and a served 763B model) and in letting the bar move.

### Benchmarks of recursive self-improvement

PostTrainBench (Rank et al., 2026) asks agents to post-train base models within ten H100-hours, RSIBench-Data (Meng et al., 2026) isolates data-centric post-training on a fixed stack, AgenticRL-Bench (AgenticRL-Bench team, 2026) covers agentic RL, Singularity-Bench (Zhou et al., 2026) has one task for each of six lifecycle phases and hardens Harbor against reward hacking, and the Vals RSI Index (Chen et al., 2026) scores four long open-ended tasks.

PreTrainBench (Garikaparthi et al., 2026) gives an agent two 8-H100 machines, internet access and 24 hours to pretrain the best base model it can from scratch, and scores the checkpoint on 22 few-shot benchmarks and held-out bits per byte; its one task has about the GPU compute of our full-loop (figure 2), where pretraining is only the first of five stages. FrontierRSI (Abundant AI, 2026) scores each of its 27 tasks against the best trial of any model; its authors report that GPT models stopped at a stated target while Claude and Gemini models kept improving, and Mini-Frontier-Lab likewise asks for the best outcome an agent can reach. Φ-Bench (Ding et al., 2026) builds 85 tasks from pull requests of training and inference codebases, most of them single-file kernel completions, and RSI-Infra Bench (DAGroup-PKU, 2026) asks agents to make eight fixed training jobs faster without changing their results.

OpenRSI AI-Infra-Bench (Li et al., 2026), part of the OpenRSI Index (OpenRSI Foundation, 2026), asks agents to make the SGLang-Omni serving of eight frozen speech models faster on one H100 in 24 hours; agents submit candidates to an isolated verifier during the run and are scored by their best verified speedup, and their changes have led to 14 pull requests merged upstream. Apple's RSI-Inference Bench (Liu et al., 2026) follows a model through vLLM or SGLang: day-0 support of a new model (10 tasks, pass/fail), speed-ups after launch (20) and regression fixes (7), offline on 1–8 H100s or B200s for 8.3 hours, with frozen models of up to 1.6T parameters; a separate verifier rebuilds the edited engine and measures it against the stock engine. Scale AI's RSI Bench (Scale AI, 2026) spans 45 tasks in ten research areas, most on one H100 with at most 12 H100-hours each; RSI Arena has no public tasks (Zhu et al., 2026b). Zhu et al. (2026b) audit 626 public task environments and argue that an RSI benchmark should grade improvement rather than completion, shape tasks like the work, and use computationally cheap but faithful proxies; Mini-Frontier-Lab meets all three.

### Self-improving agents

The Darwin Gödel Machine (Zhang et al., 2025) and the Self-Improving Coding Agent (Robeyns et al., 2025) let agents rewrite their own scaffolds and score them on coding benchmarks. Our meta-task, a tree of environments, is a step in that direction for training: the agent builds a tool once and is scored on what the tool achieves downstream.

## 6 Discussion and limitations

**Moving bars.** We will maintain the benchmark and raise its bars as stronger models set stronger results, for example once a season. Human experts decide each new Frontier; every score is relative to the bars in force, and older trials are re-scored against the current Frontier rather than mixing bars.

**One node.** Every task fits one 8-GPU node by design. That keeps feedback within a working day, but excludes the problems that appear only across nodes: failed nodes, hung collectives, schedulers and fleets of rollout engines. Harbor has no field for multiple nodes, and today's sandbox providers stop at one machine (Zhu et al., 2026b); multi-node environments are the natural next step.

**Public methods.** Tasks are built from public pull requests and papers, so a model may know the method. Each instruction asks the agent not to use outside code or published results, the agent phase is offline, graders use hidden data, and task files carry a canary string; still, knowing that a method exists is part of what the agent brings, as it is for a human researcher.

**AI reliability.** Mini-Frontier-Lab gives research on self-improvement a reliable place to happen: agents improve real models with real stacks, but offline and inside a sandbox, where a hidden grader scores only the deliverable and an automatic auditor reads every finished trial and flags rule violations for human review (section D). Studying RSI in simulation, before it runs at scale, keeps its risks observable while there is still time to act.

**Outlook.** Mini-Frontier-Lab treats LLM development as a set of simulations whose golden recipes, and with them the bar, keep improving through pushforward, and composes them into chains of environments, and trees, that mimic a frontier lab end to end. Next, we will grow the task set with more reliability and interpretability tasks, repeat the meta-task with control sessions that get no framework, to separate what the framework adds from what the sessions do themselves, extend environments beyond one node, and release the benchmark with its pipeline, so the bar can keep rising with the agents it measures.

The chunk then begins the References list, with the first entry (Abundant AI, FrontierRSI, November 2026) cut off at the chunk boundary.

**Covers:** Tail of Section 4 (pretraining/midtraining token-mix table and Figure 18), Section 4.2 “Headroom and saturation”, Section 5 “Related work” including Table 5, and Section 6 “Discussion and limitations” through the start of the References.
