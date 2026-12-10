[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Exploration Environment Details
**In one sentence:** A search-tree episode succeeds only when an agent's move reaches the exit (text claims are never graded), and the chunk fixes the exploration task sizes, data splits, and budget-matched training setup used to compare swarm and solo learners.
## Key points
- Success rule is physical only: an episode succeeds only when an agent's move reaches the exit; claims in text are never graded.
- All search trees use branching b = 3, corridor length c = 10, and no loops.
- Depth-2 trees have 121 rooms, 9 dead ends (exit candidates), 20 moves on the shortest path, and 240 moves for full depth-first search; depth-3 trees have 391 rooms, 27 dead ends, 30 shortest-path moves, and 780 full-DFS moves.
- Each depth uses 1,024 / 32 / 32 training / development / evaluation search trees, generated from different seeds and fixed before any training, with evaluation outcomes not used to choose settings.
- Information-aggregation training uses Qwen3-0.6B (thinking on, base model start), 200 RL updates, 256 teams per update (32 problems × 8 attempts), team size 4, token cost λ = 0.25, and max policy lag 4 updates.
- Decentralized-exploration training uses Qwen3-1.7B (thinking on, all reasoning retained), starts from 50 SFT updates on demonstrations, runs 200 RL updates, 128 teams per update (16 problems × 8 attempts), team size 4, token cost λ = 0.25, and max policy lag 4 updates.
- Per update each swarm learner sees 16 problems, 128 teams of 4 (512 trajectories); the matched solo update uses 512 single-agent episodes (16 problems), and in-flight queue bounds are 196 teams / 784 solo episodes, not batch sizes.
- In information aggregation, s3 falls to 4.19 broadcasts and 0.03 direct messages per team over updates 181–200 (about one broadcast per agent), where one broadcast counts as one message call regardless of recipients, and solo/communication-disabled learners send no messages.
---
## Success criterion
**Covers:** chunk lines 1–3

> "A search tree episode succeeds only when an agent's move reaches the exit; claims in text are never graded."

## Exploration task settings (Table 3)
**Covers:** Table 3 — exploration task settings

All search trees have branching b = 3, corridor length c = 10, and no loops.

| Depth d | 2 | 3 |
|---|---|---|
| Rooms | 121 | 391 |
| Dead ends (exit candidates) | 9 | 27 |
| Moves on the shortest path | 20 | 30 |
| Moves for a full depth-first search | 240 | 780 |
| Training / development / evaluation search trees | 1,024 / 32 / 32 | 1,024 / 32 / 32 |

SFT on demonstrations uses depth 2; RL and evaluation use depth 3.

## Splits
**Covers:** Splits paragraph

- Training, development, and held-out evaluation sets are generated from different seeds and fixed before any training.
- Development sets are used to monitor training.
- The prespecified checkpoint and final evaluations use the fixed evaluation sets; evaluation outcomes are not used to choose settings.

## Training details and budget matching (Tables 4–5)
**Covers:** Section I, Tables 4–5, asynchronous training

Table 4. Training settings.

| Setting | Information aggregation | Decentralized exploration |
|---|---|---|
| Model | Qwen3-0.6B, thinking on | Qwen3-1.7B, thinking on, all reasoning retained |
| Initial policy | Base model | 50 SFT updates on demonstrations (Appendix L) |
| RL updates | 200 | 200 |
| Teams per update | 256 (32 problems × 8 attempts) | 128 (16 problems × 8 attempts) |
| Team size in training | 4 | 4 |
| Per-agent allowance | 8,192 work + 1,024 final | 8,192 (+1 unused final token) |
| Generation request size | 1,024 tokens | 1,024 tokens |
| Context length | 40,960 | 32,768 |
| Sampling | temperature 1.0, no top-p/top-k | temperature 1.0, no top-p/top-k |
| Token cost λ | 0.25 | 0.25 |
| Concurrent episodes | 256 | 196 teams / 784 solo episodes |
| Maximum policy lag | 4 updates | 4 updates |
| Optimizer | AdamW, β = (0.9, 0.999), ϵ = 10−8 | same |
| Learning rate | 5 × 10−7, constant, no warm-up | 2.5 × 10−7, constant |
| Weight decay / gradient clipping | 0 / norm 1.0 | same |
| Policy-gradient correction | Probability mask and KL penalty | IcePop and MC32 score centering |
| Score-centering samples K | — | 32 per generated-token context |
| Precision | BF16 inference, FP32 optimizer and gradient reduction | FP8 weights and KV cache, BF16 activations; FP32 optimizer and reduction |
| Checkpoints | every update; retain evaluation checkpoints | same |
| GPUs per run | 2 trainer + 2 inference | 2 trainer + 6 inference |

Table 5. What each learner sees per update in decentralized exploration (allowances per agent).

| Learner | Problems | Episodes | Trajectories | Adv. group | Loss unit |
|---|---|---|---|---|---|
| s3 | 16 | 128 teams of 4 | 512 | 8 teams | team |
| s3 − communication | 16 | 128 teams of 4 | 512 | 8 teams | team |
| s3 : individual reward | 16 | 128 teams of 4 | 512 | 32 agents | team |
| Solo learner | 16 | 512 single agents | 512 | 32 agents | agent |

Asynchronous training: rollouts and training run at the same time; the inference server keeps generating new episodes while the trainer updates, and new weights load as available. For decentralized exploration the maximum accepted policy lag is four updates and stale rollouts are discarded. The 196 teams / 784 solo episodes are queue bounds, not batch sizes: each team update uses 128 teams and each matched solo update uses 512 single-agent episodes. Generation uses chunks of up to 1,024 tokens, with message notifications delivered as tool results. Decentralized exploration training uses two H200 GPUs for training and six for inference; social and solo runs fine-tuned on demonstrations use one trainer and seven inference GPUs for their first six and five optimizer updates, respectively.

## Training trajectories and communication (I.1, Figures 7–9)
**Covers:** Section I.1, Table 6 header, Figures 7–9 captions

- Table 6 reports reward, success, and token efficiency at start and end of training for every learner; the chunk contains only its header row (Reward / Success (%) / Efficiency with Start, End, Start, End ∆ (pp), Start, End) and no data rows.
- Figure 7 (information aggregation training): reward, solve rate, and token efficiency; dashed curves show individual updates, solid curves show trailing five-update means; higher is better.
- Figure 8 (decentralized exploration with SFT): swarm learners above, solo below; columns show reward, success, token efficiency with per-panel vertical ranges; success is per swarm for swarm learners and per single-agent episode for solo learners; dashed = individual updates, solid = trailing five-update means.
- Figure 9 (decentralized exploration without SFT): same layout and curve convention as Figure 8, comparing s3 − SFT vs Solo RL (no SFT).
- Figure 10 separates direct messages from broadcasts. In information aggregation, s3 initially sends repeated broadcasts, then falls to 4.19 broadcasts and 0.03 direct messages per team over updates 181–200, close to one broadcast per agent. A broadcast counts as one message call irrespective of recipient count; solo and communication-disabled learners send no messages.

**Covers:** search-tree episode mechanics: rooms, doors, exit, success criteria; Tables 3–5, Splits, Section I / I.1, Figures 7–9 (Table 6 header only, no data rows in chunk).
