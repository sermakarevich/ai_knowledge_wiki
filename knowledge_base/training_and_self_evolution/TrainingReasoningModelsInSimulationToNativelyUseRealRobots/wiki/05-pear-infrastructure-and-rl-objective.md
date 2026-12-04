[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# PEAR Infrastructure and RL Objective
**In one sentence:** Training maximizes a binary simulator-success reward with GRPO group-normalized episode advantages, async rollouts corrected by score-centering, and long-horizon efficiency via LMCache prefix caching plus FSDP with sequence parallelism and gradient checkpointing.
## Key points
- History is `ht = (p, o1, y1, ..., ot)`, where `p` is the system prompt.
- Reward `R(τ)` is 1 if the simulator reports success by the end of the episode and 0 otherwise, and training maximizes its expectation over the training tasks.
- GRPO samples groups of `G` episodes `τ1, ..., τG` that share a task and an initial state, with advantage `Âi = (R(τi) − mean_j R(τj)) / (std_j R(τj) + ϵ)`.
- Every generated token of an episode receives that episode's advantage, whether it belongs to reasoning or to an action and whichever round it is in, with the gradient averaged over the `N` generated tokens of a batch.
- The update is a REINFORCE estimator with the group mean as baseline used without PPO clipping, plus only the score-centering correction (Marek & Ryabinin, 2026) for the rollout-policy lag, without truncated importance sampling; rollouts and updates run fully asynchronously so `µ` lags one or two versions behind the policy being trained.
- As in DAPO (Yu et al., 2025), groups in which every episode succeeds or every episode fails are discarded and replaced because their advantages are zero.
- Efficient rollouts use LMCache to offload the prefix KV cache to CPU memory and limit the number of concurrent episodes to keep the prefix cache hit rate high; each whole episode forms one training sequence fit in memory by combining FSDP (Zhao et al., 2023) with sequence parallelism (Jacobs et al., 2024) and gradient checkpointing (Chen et al., 2016), with per-GPU-type configuration in Section A.
---
## Reward and history
**Covers:** chunk 05-ht-p-o1-y1, RL objective setup (history through binary reward)

| Item | Exact statement in chunk |
|------|--------------------------|
| History | `ht = (p, o1, y1, ..., ot)`, where `p` is the system prompt. |
| Reward | "The reward `R(τ)` is 1 if the simulator reports success by the end of the episode and 0 otherwise, and training maximizes its expectation over the training tasks." |

## GRPO group-normalized advantage
**Covers:** chunk 05-ht-p-o1-y1, Equation (1)

> "We use the group-normalized advantages of GRPO (Shao et al., 2024): we sample groups of G episodes τ1, ..., τG that share a task and an initial state"

$$Â_i = \frac{R(τ_i) − mean_j R(τ_j)}{std_j R(τ_j) + ϵ}$$

where `ϵ` is a small constant.

> "Every generated token of an episode receives the advantage of that episode, whether it belongs to the reasoning or to an action and whichever round it is in, and the gradient estimate averages over the N generated tokens of a batch"

## Policy gradient estimate
**Covers:** chunk 05-ht-p-o1-y1, Equation (2)

Chunk text (garbled layout preserved in meaning):

> "where `y^k_{i,t}` is the k-th token of the response in round t of episode i, `c^k_{i,t} = (h_{i,t}, y^{<k}_{i,t})` is its context, and `µ` is the policy that generated the episode. The first term is the REINFORCE estimator (Williams, 1992) with the group mean as a baseline, used without PPO clipping (Schulman et al., 2017)."

Key properties stated in chunk:
- Rollouts and updates run fully asynchronously, so `µ` lags one or two versions behind the policy being trained.
- "The second term is the score-centering correction (Marek & Ryabinin, 2026) for this mismatch. We use this correction alone, without truncated importance sampling."
- "As in DAPO (Yu et al., 2025), groups in which every episode succeeds or every episode fails are discarded and replaced because their advantages are zero."

## Efficient long-horizon infrastructure
**Covers:** chunk 05-ht-p-o1-y1, rollout and update efficiency setup

> "Training is long-horizon, multi-round agentic RL, so a high prefix-cache hit rate is important for efficient rollouts."

| Mechanism | Exact claim in chunk |
|-----------|----------------------|
| Prefix cache | "We therefore use LMCache to offload the prefix KV cache to CPU memory and limit the number of concurrent episodes to keep the prefix cache hit rate high." |
| Policy update sequence | "For the policy update, a whole episode forms one training sequence, which we fit in memory by combining FSDP (Zhao et al., 2023) with sequence parallelism (Jacobs et al., 2024) and gradient checkpointing (Chen et al., 2016)." |
| GPU configs | "Section A gives the configuration for each type of GPU." |
