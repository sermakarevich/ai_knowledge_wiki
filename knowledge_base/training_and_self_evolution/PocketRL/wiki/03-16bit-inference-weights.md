[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Standard Training vs PocketRL 16-bit Inference Weights
**In one sentence:** PocketRL cuts 7B training memory from 113 GiB to 18 GiB by sharing 14.19 GiB 16-bit inference weights, replacing the 28.37 GiB FP32 master weights with a 3.04 GiB rounding remainder and shrinking optimizer state from 56.74 GiB to 0.61 GiB, enabling 100 RL steps for $1.40 on one RTX 5090 with no accuracy loss.
## Key points
- Standard training totals 113 GiB vs PocketRL 18 GiB, driven by optimizer state falling from 56.74 GiB to 0.61 GiB.
- Both setups hold 14.19 GiB inference weights (16-bit) and 14.19 GiB training weights (16-bit); the inference weights are marked "shared" in the chunk table.
- Standard training keeps 28.37 GiB FP32 master weights while PocketRL keeps none, instead storing a 3.04 GiB rounding remainder.
- On Qwen2.5-Math-7B, PocketRL trains on 1× RTX 5090 (22.5 GiB/GPU peak, 2.2 h, $1.40 per 100 steps) while other codebases need 2–4 GPUs, with TRL needing 12.1 h and $15.67.
- On Qwen3.8-27B, PocketRL trains on 4× RTX 5090 (27.6 GiB/GPU, 9.1 h, $23.59 per 100 steps) while Oat, verl, OpenRLHF, and LoGRA show "OOM on 8" on RTX 5090.
- At 7B, ActGRA (PocketRL) finishes at 43.0% (± 0.2) six-set mean vs 41.8% (± 0.3) for LoGRA and 40.1% (± 0.7) for Dense, showing no observed performance loss from compression.
- At rank 128, ActGRA retains 45.5% of squared gradient norm vs 7.3% for LoGRA's random projection (7.35% predicted by Proposition 1); removing the 4-bit remainder drops MATH-500 avg@8 from 69.05% to 60.9% at step 500.
---
## Memory breakdown: standard training vs PocketRL
**Covers:** standard training vs PocketRL 16-bit inference weights and memory savings.

| Component | Standard Training | PocketRL |
|---|---|---|
| Inference weights (16-bit) | 14.19 GiB, shared | — (shared, per row label) |
| Training weights (16-bit) | 14.19 GiB | 14.19 GiB |
| Master weights (32-bit) | 28.37 GiB | — |
| Rounding remainder | — | 3.04 GiB |
| Optimizer state | 56.74 GiB | 0.61 GiB |
| Total | 113 GiB | 18 GiB |

Verbatim row labels from chunk:
> "Inference weights (16-bit)              14.19 GiB        shared"
> "Training weights (16-bit)               14.19 GiB     14.19 GiB"
> "Master weights (32-bit)                 28.37 GiB              -"
> "Rounding remainder                               -     3.04 GiB"
> "Optimizer state                         56.74 GiB      0.61 GiB"
> "Total                                     113 GiB        18 GiB"

## Experiments: memory and cost
Workload per chunk: "same RL step with 16 prompts and eight sampled answers per prompt (Table 2)."

- Verbatim claim: "Due to the significant memory reduction, PocketRL is able to train the 7B model on one RTX 5090 and the 27B model on four, without CPU offloading."
- Verbatim claim: "The other codebases require at least two RTX 5090s at 7B or four H100s at 27B."
- At 7B on a single H100, "PocketRL completes 100 RL updates in 1.8 hours, 61% less time than the 4.6 hours required by TRL, the next-fastest codebase."
- At 27B, "PocketRL takes 4.3 hours on four H100s, 9% more time than LoGRA takes on eight H100s (3.9 hours)."
- "Switching to RTX 5090s, which have less memory and a lower price, further reduces the cost of PocketRL by 72% at 7B and 51% at 27B."
- "This brings the cost of 100 steps to $1.40 at 7B and $23.59 at 27B."
- "These costs are 78% and 77% below the next cheapest configurations, Oat at $6.42 for 7B and LoGRA at $102.82 for 27B."

Table 2 values present in chunk (100 RL steps, smallest GPU count up to eight):

RTX 5090 PocketRL: 1.5B 1 GPU / 14.3 GiB / 1.8 h / $1.17; 7B 1 GPU / 22.5 GiB / 2.2 h / $1.40; 27B 4 GPUs / 27.6 GiB / 9.1 h / $23.59. RTX 5090 others at 7B need 2–4 GPUs with † CPU offloading (e.g., Oat 2 GPUs / 31.3† / 5.0 h / $6.42; TRL 2 GPUs / 31.4† / 12.1 h / $15.67) and all four listed others show "OOM on 8" at 27B.

## Experiments: performance
- Setup: "We train on 8,552 level 3–5 problems from MATH [20] after excluding our held-out problems" using "Dr. GRPO [3] as the base RL algorithm for all main runs, each with three seeds."
- Compares "ActGRA (with the optimizer in Section 2.1), LoGRA (with its proposed RowAdam optimizer), and Dense (uncompressed gradients with standard Adam)."
- "All 1.5B and 7B runs use one RTX 5090, except Dense at 7B, which requires more memory and uses two H100s."
- Metric: "We report avg@8, the fraction of correct answers across eight samples per question at temperature 1, on six mathematics test sets."
- Final-step results: "At 1.5B, ActGRA finishes at 32.9% (± 0.2), compared with 32.5% (± 0.2) for LoGRA and 30.3% (± 0.2) for Dense. At 7B, ActGRA finishes at 43.0% (± 0.2), compared with 41.8% (± 0.3) for LoGRA and 40.1% (± 0.7) for Dense."
- Verbatim: "Surprisingly, we observe at both 1.5B and 7B that Dense performs worse than ActGRA."
- Hypothesis verbatim: "restricting each update to a low-rank subspace reduces fitting to noise in the sampled rewards and helps generalization".
- Conclusion verbatim: "these results suggest that ActGRA compresses gradients with no observed performance loss compared with dense training."
- Released-model comparison: "PocketRL-1.5B scores 32.9%, compared with the released 1.5B mean of 33.2%, and PocketRL-7B scores 43.0%, compared with the released 7B mean of 42.1%."
- Cost: "training the 1.5B model with PocketRL costs $5.31 and the 7B model $4.71, while the next cheapest released models cost 18.7× and 11.5× as much."
- 27B scaling: "27B ActGRA improves on the base model by 13.5 percentage points on MATH-500, from 80.85% to 94.3% (± 0.4), and by 16.9 points across the six mathematics test sets, from 47.87% to 64.7% (± 0.3)."

## Analysis: gradient retention and quantized rounding remainder
- "At rank 128, LoGRA's random projection retains 7.3%, close to the 7.35% predicted by Proposition 1. In contrast, ActGRA retains 45.5%."
- "LoGRA requires rank 512 to achieve a similar retention ratio to ActGRA at rank 32."
- Basis-swap test: "At update 500, MATH-500 avg@8 accuracy falls from 68.2% to 55.4% on the 1.5B model" when replacing only ActGRA's basis Q with LoGRA's random projection.
- Remainder test (four matched runs: BF16 + 8-bit remainder, BF16 + 4-bit remainder, plain BF16, FP32 master): "Removing the four-bit remainder reduces MATH-500 avg@8 accuracy from 69.05% to 60.9% at step 500, showing its importance for accumulating small updates."
- "BF16 weights with a four-bit remainder, BF16 weights with an eight-bit remainder, and FP32 master weights all perform similarly, suggesting that a four-bit remainder is sufficient to compensate for the lost precision."
