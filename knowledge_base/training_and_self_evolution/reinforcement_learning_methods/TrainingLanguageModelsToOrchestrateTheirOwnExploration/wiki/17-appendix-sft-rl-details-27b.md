[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix M/N: SFT and RL Details (27B)
**In one sentence:** The 27B SFT runs 6 epochs at 5×10⁻⁶ peak learning rate with 65,536-token context, the 27B RL runs 200 CISPO steps with fully asynchronous orchestrator/executor rollouts, and a PARL baseline with matched realized tokens still scores far below LOrE-RL-9B, showing that available compute alone does not produce coordinated exploration.
## Key points
- 27B SFT uses 6 epochs, AdamW, 5 × 10⁻⁶ peak learning rate with cosine decay, 3% warmup, 0.01 weight decay, global batch size 128, and 65,536-token maximum sequence length with TP/DP distribution in the `miles` framework.
- 27B RL follows CISPO settings with BF16 mixed precision but FP32 for the rollout LM head, FP32-accumulated trainer logits, and π_old = π_rollout = π_SGLang rather than recomputing logprobs with an actor forward.
- RL optimization is CISPO with `clip_ratio_low` 10, `clip_ratio_high` 4, constant 10⁻⁶ learning rate, no warmup, no KL loss, no entropy bonus, 48 prompts per step, 8 trajectories per prompt, and 200 training steps.
- Rollout infrastructure is fully asynchronous with parameter synchronization every 2 optimizer steps and max weight staleness of 6 steps: Megatron trainer (TP=4, DP=4, 2 nodes), SGLang orchestrator rollouts (TP=1, DP=16, 2 nodes), and SGLang executor rollouts (TP=4, DP=24, 12 nodes).
- Sampling uses temperature 1.0, top-p 1.0, max 8 layers, and output caps of 24,576 tokens (orchestrator), 65,536 tokens (executor), and 49,152 tokens (final answer).
- The PARL baseline starts from Qwen3.5-9B without orchestration midtraining, allows up to 20 subagents per trajectory but invokes only 8.3 on average, so increasing the nominal budget does not induce sustained exploration.
- At approximately matched realized tokens, LOrE-RL-9B scores 62.2% / 1.01M (IMO-ProofBench), 40.6% / 1.46M (ArxivMath), and 34.2% / 1.34M (TCSBench), substantially above PARL width-8 scores of 29.5% / 1.45M, 25.0% / 1.43M, and 19.3% / 822k.
---
## M. SFT Details (27B)
**Covers:** Appendix M, SFT hyperparameter table

| Parameter | Value |
|---|---|
| Epochs | 6 |
| Optimizer | AdamW |
| Peak learning rate | 5 × 10⁻⁶ |
| Learning-rate schedule | Cosine decay |
| Warmup fraction | 3% |
| Weight decay | 0.01 |
| Global batch size | 128 |
| Maximum sequence length | 65,536 tokens |
| Distributed training | TP, DP |
| Framework | `miles` |

## N. RL Details (27B)
**Covers:** Appendix N, optimization / infrastructure / sampling tables

> "We largely follow the CISPO settings described in Khatri et al. [16]. We use BF16 mixed precision training but use FP32 for the rollout LM head, and accumulate trainer logits in FP32, and use π_old = π_rollout = π_SGLang rather than recomputing logprobs with an actor forward."

| Parameter | Value |
|---|---|
| *Optimization* |  |
| Loss | CISPO |
| `clip_ratio_low` | 10 |
| `clip_ratio_high` | 4 |
| Optimizer | AdamW |
| Learning rate | 10⁻⁶ (constant) |
| Warmup | None |
| Weight decay | 0.01 |
| KL loss | None |
| Entropy bonus | None |
| Prompts per step | 48 |
| Traj. per prompt (_N_) | 8 |
| Training steps | 200 |

| Parameter | Value |
|---|---|
| *Training and rollout infrastructure* |  |
| Trainer | Megatron; TP = 4, DP = 4; 2 nodes |
| Rollouts (orchestrator) | SGLang; TP = 1, DP = 16; 2 nodes |
| Rollouts (executors) | SGLang; TP = 4, DP = 24; 12 nodes |
| Asynchronous mode | Fully asynchronous |
| Parameter synchronization | Every 2 optimizer steps |
| Max weight staleness | 6 optimizer steps |
| Framework | `miles` [39] |

| Parameter | Value |
|---|---|
| *Sampling and token budgets* |  |
| Temperature | 1.0 |
| Top-_p_ | 1.0 |
| Max layers | 8 |
| Orchestrator max output tokens | 24,576 tokens |
| Executor max output tokens | 65,536 tokens |
| Final answer max output tokens | 49,152 tokens |

## N.1 PARL baseline setup
**Covers:** Appendix N.1, PARL realized-compute matching and Table 12

> "Our PARL-style multi-agent RL baseline starts from Qwen3.5-9B without orchestration midtraining and is evaluated on TCSBench, ArxivMath, and IMO-ProofBench (Table 5). At inference, the model may spawn up to 20 subagents per trajectory. Despite this allowance, it invokes only 8.3 subagents on average."

> "Thus, increasing the available budget does not by itself induce sustained exploration. This premature termination also makes matching realized inference compute difficult: a nominal budget specifies how much computation a policy may use, rather than how much it actually uses."

**Matching realized inference compute through parallel sampling:** the chunk states that to compare at similar generated-token budgets, PARL computation is scaled externally by sampling multiple independent PARL trajectories, each retaining the 20-subagent limit, and aggregating their outputs into a final answer or proof; the number of parallel trajectories is termed the _width_, with realized generated tokens per problem reported.

Table 12 — PARL versus `LOrE` at comparable realized inference compute (score (%) / mean generated tokens per problem; TCSBench and IMO-ProofBench use normalized rubric scores; ArxivMath uses accuracy; dashes indicate unavailable results):

| Configuration | IMO-ProofBench | ArxivMath | TCSBench |
|---|---|---|---|
| PARL width 2 | 28.6 / 364k | 10.4 / 389k | 18.3 / 217k |
| PARL width 4 | 33.8 / 715k | 25.0 / 733k | 17.4 / 419k |
| PARL width 8 | 29.5 / 1.45M | 25.0 / 1.43M | 19.3 / 822k |
| PARL width 12 | - | - | 20.1 / 1.24M |
| `LOrE`-RL-9B | 62.2 / 1.01M | 40.6 / 1.46M | 34.2 / 1.34M |

> "PARL remains substantially below `LOrE` even when its realized inference compute approaches or exceeds that of `LOrE` (Table 12). Independent parallel sampling increases token consumption but does not recover the benefits of coordinated, iterative exploration."

> "These results suggest that the limitation is not simply a lack of available compute: effective test-time scaling also requires learning how to allocate that compute toward productive exploration."

## O. Evaluation configuration (included in chunk)
**Covers:** Section O, Table 13

Table 13 is described as: "Evaluation configuration across benchmarks. Custom judge prompts extract the model's final answer and compare it against the reference."

| Benchmark | Judge (effort) | Scoring | Prompt |
|---|---|---|---|
| TCSBench | GPT-5.6-Luna (high) | Rubric (0–7) | TCSBench eval prompt |
| IMO ProofBench | Gemini-3.1-Pro (high) | Rubric (0 / 1 / 6 / 7) | Original paper |
| ArxivMath-0626 | GPT-5.6-Luna (medium) | Final answer | Custom |
| FrontierScience Olympiad | GPT-5.6-Luna (medium) | Final answer | Original paper |
| HLE | GPT-5.6-Luna (medium) | Final answer | Custom |
