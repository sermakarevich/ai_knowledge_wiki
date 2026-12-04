> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Initial Training Configurations
**In one sentence:** The appendix's Table 4 fixes the starting RL recipes for Qwen3-1.7B/4B, LongCat reasoning, and the LongCat coding agent (batch sizes, token budgets, clipping, GPU layouts, and evaluation protocols) before any autonomous intervention.
## Key points
- Three recipes are specified: Qwen3-1.7B/4B (17,390 training items), LongCat reasoning (9,340), and LongCat coding agent (700+ tasks).
- Rollout/optimizer batches are 128 prompts × group 8 → 256 optimizer batch for Qwen and LongCat reasoning, and 96 tasks × group 16 → 384 optimizer batch for the coding agent, all with 1 optimization epoch per batch.
- Initial learning rates are 10−6 for Qwen and LongCat reasoning and 5 × 10−6 for the coding agent; policy-ratio clipping is [0.8, 1.2], [0.8, 1.28], and [0.8, 1.26] respectively, with initial KL coefficient 0 for all three.
- Token budgets differ sharply: generation/interaction budgets of 8,192 (Qwen), 131,072 (LongCat reasoning), and 261,120 (coding agent), with max interaction turns 1, 1, and 400.
- Qwen uses group-normalized advantages with a token-mean policy objective while LongCat recipes use the Dr. GRPO estimator; all use AdamW with gradient clipping at 1.0 (Qwen β1=0.9, β2=0.999, decay 0.1; LongCat β1=0.9, β2=0.95, decay 0.01).
- Reasoning monitoring uses 190 problems (30 each AIME 2024, AIME 2025, HMMT 2025, plus 100 Beyond AIME), sampled twice for 380 responses; coding-agent evaluation samples one trajectory per SWE task.
- Compute layouts are 8 time-shared H800 GPUs per Qwen run, 64 GPUs for LongCat reasoning (32 optimization / 16 train-gen / 16 eval-gen), and 224 GPUs over 28 nodes for the coding agent (64 / 128 / 32); Qwen evaluates every 10 steps (5 for the 4B AutoRL trajectory), LongCat reasoning every 2 steps, coding agent every 5 steps with per-step checkpoints.
---
## Table 4: initial training configurations
**Covers:** Table 4 initial training configurations

> "A rollout batch contains the listed number of prompts or tasks, each sampled with the indicated group size. Optimizer batch sizes count responses or trajectories. The token budgets for coding-agent trajectories include accumulated interaction content."

| Setting | Qwen3-1.7B / 4B | LongCat reasoning | LongCat coding-agent |
|---|---|---|---|
| Training size | 17,390 | 9,340 | 700+ |
| Prompts per rollout batch | 128 | 128 | 96 |
| Trajectories per group | 8 | 8 | 16 |
| Optimizer batch size | 256 | 256 | 384 |
| Optimization epochs per batch | 1 | 1 | 1 |
| Initial learning rate | 10−6 | 10−6 | 5 × 10−6 |
| Maximum prompt tokens | 1,024 | 1,024 | 1,024 |
| Generation/interaction token budget | 8,192 | 131,072 | 261,120 |
| Training sequence budget | 9,216 | 132,096 | 262,144 |
| Policy-ratio clipping range | [0.8, 1.2] | [0.8, 1.28] | [0.8, 1.26] |
| Initial KL coefficient | 0 | 0 | 0 |
| Training temperature / top-p | 1.0 / 1.0 | 1.0 / 1.0 | 1.0 / 1.0 |
| Maximum interaction turns | 1 | 1 | 400 |

## Optimization and rollout settings
**Covers:** Optimization and rollout settings paragraph

- Qwen uses group-normalized advantages and a token-mean policy objective; LongCat recipes use the Dr. GRPO advantage estimator.
- All runs use AdamW and gradient clipping at 1.0.
- AdamW parameters: β1 = 0.9, β2 = 0.999, weight decay 0.1 for Qwen; β1 = 0.9, β2 = 0.95, weight decay 0.01 for LongCat.
- Reasoning runs start with a constant learning rate.
- Coding-agent training starts with both the learning rate and its minimum set to 5 × 10−6 and allows rollout staleness of up to three policy versions.
- Entropy regularization is initially zero for Qwen; KL regularization is initially zero for all three recipes.

## Evaluation subsets and sampling
**Covers:** Evaluation subsets and sampling paragraph

- Reasoning monitoring set: 190 problems — 30 each from AIME 2024, AIME 2025, HMMT 2025, and 100 from Beyond AIME; each sampled twice → 380 responses per evaluation; curves report fraction of correct responses.
- Qwen: temperature 0.6, top-p 1.0, 31,744-token response limit.
- LongCat: temperature 1.0, top-p 0.95, top-k 10, 131,072-token response limit.
- Coding-agent evaluation: one trajectory per SWE-related task at temperature 1.0, top-p 1.0.
- Additional Qwen evaluations: four responses per problem with independent seeds, temperature 0.6, top-p 1.0, prompt/response limits 4,096/32,768 tokens; thinking mode disabled in Qwen training and evaluation.
- MMLU-Pro: fixed subject-balanced sample of 1,000 test questions (seed 42) with five in-domain demonstrations; GPQA-Diamond: all 198 questions, zero-shot; MBPP: tasks 11–510 with up to three demonstrations; LiveCodeBench: cumulative release-v6 collection of 1,055 problems, Table 2 reporting the 350-problem Hard subset; IMO-AnswerBench: all 400 problems in answerbench-v2; LiveCodeBench and IMO-AnswerBench use zero-shot prompts.
- Scoring: answer equivalence for mathematics, option matching for multiple choice, executable tests for coding; reported accuracy and pass@1 average correctness across sampled responses.

## Execution layout and evaluation cadence
**Covers:** Execution layout and evaluation cadence paragraph

- Training uses Megatron-LM-based optimization and vLLM generation on NVIDIA H800 GPUs.
- Each Qwen run time-shares 8 GPUs among actor, training generator, and evaluation generator (tensor parallelism 2, data parallelism 4).
- LongCat reasoning initially allocates 64 GPUs: 32 colocated optimization roles, 16 training generation, 16 evaluation generation.
- Coding-agent recipe initially allocates 224 GPUs across 28 nodes: 64 optimization, 128 training generation, 32 evaluation generation; GPU totals count colocated roles once.
- Qwen static-recipe runs evaluate every 10 steps; Qwen3-4B AutoRL trajectory every 5 steps.
- LongCat reasoning evaluates and checkpoints every 2 steps; coding-agent training evaluates every 5 steps and checkpoints every step; save-and-stop operations additionally produce checkpoints at intervention boundaries.

## Agent prompts, tools, and memory (A.2)
**Covers:** Section A.2 agent configuration through evaluation visibility

- Qwen campaigns use gpt-6.1-sol with high reasoning effort for Orchestrator, four Perceptors, three Proposers; LongCat campaigns use glm-5.2; the additional Qwen3-4B backbone study also uses GLM-5.2 in the AutoRL role structure; the general agent baseline runs native Codex with gpt-6.1-sol and all built-in tools enabled; each AutoRL role uses a separate conversation; Orchestrator coordinates seven subagents (four Perceptors, three Proposers).

| Role | Evidence and tools | Required output |
|---|---|---|
| Orchestrator | Run status, observation receipts, recommendations; launch, stop, online control, checkpoint resumption | Decision, authorized modification, activation record, and updated run lineage |
| Train Perceptor | Loss, gradients, entropy, KL, ratios, clipping, and finite-value checks | Numerical or optimization diagnosis tied to a run and step window |
| Rollout Perceptor | TRAIN responses, rewards, truncation, group statistics, and grader inspection | Learning-signal diagnosis with representative training evidence |
| Eval Perceptor | Fixed-protocol aggregate scores and sanitized failure analysis | Performance trend, plateau, or degradation signal |
| Efficiency Perceptor | Completed steps, elapsed time, throughput, job status, and runtime logs | Progress or failure report distinguishing waiting from stalled execution |
| Tuner | Frozen evidence, current control values, source inspection, and CPU checks | Local adjustment with current and proposed values |
| Innovator | Frozen evidence, mechanism references, implementation sites, and CPU checks | Alternative mechanism hypothesis and an integration plan |
| Reviewer | Actual code path, counterexamples, prior interventions, and CPU checks | Defect analysis, repair, revision, or a recommendation to keep the current recipe |

- Orchestrator first establishes the active run and effective configuration, then schedules observations and reviews recommendations; a Perceptor completes one bounded observation cycle when awakened, records evidence and any issue signal, and returns to waiting; only the Orchestrator authorizes changes to live training; an approved COLD change can be implemented by its designated Proposer after training stops and the code lock is granted.
- Observation tools summarize metric windows with counts, means, standard deviations, slopes, and standardized deviations; a shared barrier collects reports before discussion; if no role reports an issue, training continues without debate; cached outputs retain source paths and hashes so Proposers reuse observations without rescanning logs.
- Memory: each role keeps recent observations in conversation history; shared Markdown records plus a tool-accessible database store status and domain insights with links to observation, deliberation, control, and checkpoint records; launcher stores Orchestrator session identity and resumes sessions until completion.
- Evaluation visibility: online supervision uses aggregate scores and sanitized diagnostics; Proposers inspect training examples and replay stored TRAIN trajectories; evaluation inputs, scoring code, and sampling protocol stay fixed during intervention; additional Qwen post-training benchmarks run on selected checkpoints via a separate pipeline.
