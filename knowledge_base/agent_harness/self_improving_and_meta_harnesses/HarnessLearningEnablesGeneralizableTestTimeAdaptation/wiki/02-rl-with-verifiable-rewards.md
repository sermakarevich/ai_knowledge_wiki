[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Reinforcement Learning with Verifiable Rewards
**In one sentence:** RL with verifiable rewards trains the policy to maximize expected programmatic-grader reward (Eq. 1), optimized via GRPO's group-normalized advantages and clipped token-level surrogate objective (Eq. 2).
## Key points
- A policy πθ(y|x) is an autoregressive language model mapping context x to token sequence y = (y1, ..., y_|y|).
- In RL with verifiable rewards, "a programmatic grader evaluates responses or their execution outcomes."
- Training maximizes expected reward over prompt distribution D: J(θ) = E_x∼D E_y∼πθ(·|x) r(x, y) (Eq. 1).
- GRPO samples a group of G responses {y_i}_{i=1}^G from πθ_old for the same context, with rewards r_i = r(x, y_i).
- Each token of y_i receives group-normalized advantage Â_i = (r_i − mean_j r_j)/(std_j r_j + δ).
- Token-level importance ratio is ω_{i,k}(θ) = πθ(y_{i,k} | x, y_{i,<k}) / πθ_old(y_{i,k} | x, y_{i,<k}).
- The GRPO clipped surrogate objective (Eq. 2) averages min(ω_{i,k}(θ)Â_i, clip(ω_{i,k}(θ), 1−ϵ, 1+ϵ)Â_i) over G candidates and token positions, normalized by 1/|y_i| factors.
---
## Policy and verifiable-reward objective
**Covers:** Sec. 3.2, Eq. (1)

The chunk defines the policy and objective verbatim:

> "A policy πθ (y | x) is an autoregressive language model that maps a context x to a token sequence y = (y1, . . . , y|y|). In reinforcement learning with verifiable rewards, a programmatic grader evaluates responses or their execution outcomes."

Training objective (Eq. 1):

| Symbol | Meaning in chunk |
|---|---|
| πθ(y\|x) | Autoregressive LM policy mapping context x to token sequence y |
| D | Prompt distribution over contexts x |
| r(x, y) | Programmatic/verifiable reward on response or execution outcome |
| J(θ) | E_x∼D E_y∼πθ(·\|x) r(x, y) |

## GRPO: group normalization and clipped surrogate
**Covers:** Sec. 3.2, Eq. (2), Shao et al., 2024

Verbatim mechanism:

> "Group relative policy optimization (Shao et al., 2024) normalizes rewards within a group of responses {y_i}_{i=1}^G sampled from πθ_old for the same context."

Exact formulas from chunk:

- Rewards: r_i = r(x, y_i)
- Advantage (shared across tokens of y_i): Â_i = (r_i − mean_j r_j)/(std_j r_j + δ)
- Importance ratio: ω_{i,k}(θ) = πθ(y_{i,k} \| x, y_{i,<k}) / πθ_old(y_{i,k} \| x, y_{i,<k})
- Clipped surrogate (Eq. 2): J(θ) = E_x∼D E_{y_i}∼πθ_old(·\|x) [ (1/G) Σ Σ (1/\|y_i\|) min(ω_{i,k}(θ)Â_i, clip(ω_{i,k}(θ), 1−ϵ, 1+ϵ)Â_i) ]
