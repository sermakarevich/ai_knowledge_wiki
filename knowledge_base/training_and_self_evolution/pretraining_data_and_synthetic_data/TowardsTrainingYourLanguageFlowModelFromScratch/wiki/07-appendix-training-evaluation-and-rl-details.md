> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Sum Over Blocks, Preference Optimization, RL and Qualitative Examples
**In one sentence:** The chunk sums the flow-model energy over blocks conditioned on clean preceding blocks, then uses that block-summed energy for DPO preference optimization and GRPO reinforcement learning with stated data, hyperparameters and RL environments, illustrated by FLUNG 8B qualitative examples.
## Key points
- Energy is summed over blocks with each block conditioned on its clean preceding blocks and the prompt, drawing `t ≥ t_min` to stay above the decodability boundary where the noisy state alone would determine each token and the energy would carry no signal.
- The one-draw margin of Equation 26 is `M̂(t, ε) = [-Ê_ref − Ê_θ](y_w; t, ε) − [-Ê_ref − Ê_θ](y_l; t, ε)`, giving the preference term of Equation 13 under `E_{(y_w,y_l)∼D} E_{t,ε} [-ℓ_β]`.
- Preference pairs use at most one pair per prompt from a distilled model with 32 steps per block: code selects `y_w` passing all unit tests in a sandbox and `y_l` as the failing sample with highest test-pass fraction; math requires `y_l` to reach a parsed but incorrect final answer; chat uses Qwen3.5-122B-A10B with `y_w ≥ 7/10` and `y_l ≤ 4/10`, judge-verified corrupted edit, or rule-flagged degeneration.
- Implementation splits completion `y` into blocks `{y_i}_{i=1}^{[B]}` and computes Equation 27 in a single parallel pass with backtracked node `s_{kb} = 1 − a_{kb}(1 − t_{kb})`, `t_{kb} ≥ t_min`, taking expectations over `(y_w,y_l)∼D` and per-block draws `(k_b, ε_b)`.
- DPO trains two models from and regularized toward their own frozen flow-map students and averages weights uniformly: general model over all categories with batch size 1,024 and `λ = 0.3`, chat-focused model with batch size 128 and `λ = 0.15`, both with AdamW learning rate `10^{−6}`, `β = 1`, `t_min = 0.4` on a 64-step linear grid, updating all parameters except token embeddings.
- GRPO uses REINFORCE with `−E_θ` in place of `log π_θ`, importance ratio `ρ_i = exp[-E_{θ_old}(y_i) − E_θ(y_i)]`; because rollouts use `θ_old` with one optimizer step per rollout batch, `θ = θ_old` and `ρ_i = 1`, clipping is inactive, the KL penalty uses the k3 estimator on energy drift `d_i = E_θ(y_i) − E_ref(y_i)`, and correct or premise-correcting factual rollouts with positive advantage add a cross-entropy anchor `λ_a E_θ(y_i)` with `λ_a = 0.2`.
- RL trains for 1,000 steps with AdamW learning rate `2 × 10^{−6}`, 512 prompts per step across environments, `G = 8` rollouts per prompt with the 32-step-per-block sampler of Table 6, 64-step energy grid with environment-specific floor `t_{kb} ≥ t^{min}_e`, `(k_b, ε_b)` shared across the 8 rollouts and between `θ` and ref, frozen token embeddings, policy and reference both initialized from the DPO model, reporting the last checkpoint without selection.
- Qualitative examples are conversations with the final post-trained FLUNG 8B sampled with 64 steps per block and early stopping, including a √2 irrationality proof, a false-premise Freiburg-king rejection, a multi-turn quadratic-roots discussion, and short math/code/poetry cases with a 215-minute train-trip calculation.

---
**Covers:** Appendix E.2–E.3 and F, Algorithm 1 and Table 10; plan covers “Appendix training/evaluation setup, semi-AR block training, distillation trajectories and RL environments.”

## Block-summed energy and one-draw margin
**Covers:** chunk opening through Equation 26 and Equation 13 objective

Verbatim lead:

> “and sum over blocks, conditioning each on its clean preceding blocks and the prompt. In fact, we draw _t_ _≥_ _t_ min to stay above the decodability boundary below which the noisy state alone determines each token and the energy carries no signal.”

Substituting Equation 25 into Equation 23 yields the one-draw margin:

`M̂(t, ε) = [-Ê_ref − Ê_θ](y_w; t, ε) − [-Ê_ref − Ê_θ](y_l; t, ε), (26)`

giving the preference term of Equation 13, with objective `E_{(y_w,y_l)∼D} E_{t,ε} [-ℓ_β]`.

## E.2 Preference pairs
**Covers:** E.2 “Preference pairs”

- For each prompt, sample multiple completions from a distilled model using 32 steps per block and construct at most one pair `(y_w, y_l)`.
- Code: run against unit tests in a sandbox; `y_w` passes all tests, `y_l` is the failing sample with highest test-pass fraction.
- Math: checked against the reference answer, requiring `y_l` to reach a parsed but incorrect final answer.
- Chat: rated by Qwen3.5-122B-A10B (Qwen Team, 2026); `y_w` rated `≥ 7/10` (falling back to reference answer or judge-verified rewrite), `y_l` rated `≤ 4/10`, a judge-verified corrupted edit, or a rule-flagged degeneration.
- Before training, decontaminate all candidate pairs against downstream and internal evaluation suites using exact and `n`-gram overlap, MinHash, code-assertion matching, and dense semantic retrieval.

## E.2 Implementation — Equation 27
**Covers:** E.2 “Implementation details”

Split completion `y` into blocks and compute the energy as:

`E_θ(y) = −[1 / BC] Σ_{b=1}^{B} Σ_{l=1}^{C} log p^{[l]}_{θ,s_{kb}}[-y_b^{[l]} | x_b], x_b = (1 − s_{kb}) e(y_b) + s_{kb} ε_b, (27)`

evaluated in a single parallel pass across all blocks, with `s_{kb} = 1 − a_{kb}(1 − t_{kb})` the backtracked node from `t_{kb} ≥ t_min` as in the SDE sampler of Equation 21. Taking expectations in Equation 13 over `(y_w, y_l)∼D` and per-block draws `(k_b, ε_b)` gives the training objective.

## E.2 Training — DPO models
**Covers:** E.2 “Training”

- Train two DPO models, each initialized from and regularized toward its own frozen flow-map student, and average their weights uniformly.
- General model: trained across all categories of Table 9 with batch size 1,024 and `λ = 0.3`.
- Chat-focused model: trained on conversational pairs with batch size 128 and weaker anchor `λ = 0.15` to preserve open-ended generation quality.
- Both use AdamW with learning rate `10^{−6}`, `β = 1`, and `t_min = 0.4` on a 64-step linear grid, and update all parameters except the token embeddings.

## E.3 RL objective and Algorithm 1
**Covers:** E.3 “Objective” and Algorithm 1

Optimize Equation 14 using REINFORCE with `−E_θ` in place of `log π_θ` as in Equation 25. The clipped GRPO policy objective reads:

`−[1/N] Σ_{i=1}^{N} min[ρ_i A_i, clip(ρ_i, 1 − c, 1 + c) A_i], ρ_i = exp[-E_{θ_old}(y_i) − E_θ(y_i)]`.

Because `θ_old` generates the rollouts and one optimizer step is taken per rollout batch, `θ = θ_old` and therefore `ρ_i = 1`; clipping becomes inactive and the gradient equals that of the first term of Equation 14. The penalty `k(d_i) = e^{d_i} − d_i − 1` in the second term of Equation 14 is computed on energy drift `d_i = E_θ(y_i) − E_ref(y_i)` and is the k3 KL estimator with `log π ≈ −E`; its weight `η` is set per environment as in Table 10.

Algorithm 1 — one step of GRPO with the one-step log-likelihood proxy:

- Require policy `θ`, frozen reference, environments `e` with prompt pools `D_e`, quotas `n_e`, rewards `R_e`, KL weights `η_e`, and energy noise floors `t^{min}_e`.
- Draw `n_e` prompts from each `D_e` with total 512.
- For each prompt `x` of environment `e`: sample `y_1,…,y_G` with previous-step policy, `G = 8`, 32-step SDE sampler; `r_i ← R_e(x, y_i)` with degenerate answers set to lowest reward; `σ ← …`; `A_i ← (r_i − r̄)/σ` if `σ > 10^{−6}`, else `A_i ← 0`.
- Per block `b`, draw grid index `k_b` (`t_{kb} ≥ t^{min}_e`) and noise `ε_b`, shared within each prompt group.
- `E_i ← E_θ(y_i)` and `E^{ref}_i ← E_ref(y_i)` per Equation 27.
- Take one AdamW step on Equation 14 plus the factual anchor: correct or premise-correcting factual rollouts with positive advantage additionally receive cross-entropy anchor `λ_a E_θ(y_i)` with `λ_a = 0.2`.
- As in DPO, Equation 27 uses the 64-step grid with environment-specific floor; share `(k_b, ε_b)` across the `G = 8` rollouts and between `θ` and ref.

## E.3 RL training setup
**Covers:** E.3 “Training”

- Initialize policy and frozen reference both from the DPO model and keep token embeddings frozen.
- At each step draw a fixed number of prompts per environment for 512 total; Table 10 lists rewards and settings.
- All RL prompt pools undergo the same decontamination as DPO; unanswerable prompts are paired with answerable counterparts to prevent blanket refusal.
- Train for 1,000 steps with AdamW learning rate `2 × 10^{−6}` and sample rollouts per Table 6 with 32 steps per block.
- The reported model is the checkpoint from the last step without checkpoint selection.

## Table 10 — RL environments and settings
**Covers:** Table 10; judge is Qwen3.5-122B-A10B

| Environment | Reward | RL prompts | Max tok. | KL `η_e` | `t^{min}_e` |
|---|---|---:|---:|---:|---:|
| Function completion | fraction of passing unit tests | 64k | 512 | 0.1 | 0.7 |
| Function synthesis | fraction of passing unit tests | 64k | 256 | 0.1 | 0.7 |
| Grade-school math | 1 if the answer is correct, else 0 | 64k | 512 | 0.1 | 0.7 |
| Competition math | 1 if the boxed answer is correct, else 0 | 129k | 1,024 | 0.1 | 0.7 |
| General chat | judge + reward model (Liu et al., 2026a) + length reg. | 72k | 1,024 | 0.15 | 0.4 |
| Factual QA | ±1 for correct / wrong, 0 for abstaining | 13.5k | 1,024 | 1.0 | 0.4 |
| Fictitious entity | +1 abstain, −1 fabricate | 6.7k | 1,024 | 0.5 | 0.4 |
| False premise | +1 correct the premise, 0 abstain, −1 accept | 2.5k | 1,024 | 0.5 | 0.4 |
| Instruction following | 0.7 × satisfied constraints + 0.3 × judge score | 19.6k | 1,024 | 0.5 | 0.4 |

## F. Qualitative examples
**Covers:** Section F and Figures 9–12; final post-trained FLUNG 8B sampled with 64 steps per block and early stopping

- _Figure 9._ **A short proof** of the irrationality of √2: assumes `√2 = a/b` in lowest terms, derives `2b^2 = a^2`, so `a = 2k`, then `b^2 = 2k^2`, so `b` is even, contradicting lowest terms.
- _Figure 10._ **A false-premise question** “Who is the current king of the City of Freiburg, Germany?” — “The current king of the City of Freiburg, Germany, does not exist, as Freiburg is not a city with a royal status.” FLUNG rejects the premise instead of inventing an answer.
- _Figure 11._ **A multi-turn conversation** about roots of a generic second-degree polynomial `ax^2 + bx + c = 0`: quadratic formula, discriminant `b^2 − 4ac` cases (`> 0` two distinct real roots; `= 0` one repeated real root; `< 0` two complex conjugate roots), follow-up “can you make sure the code does not fail for all coefficients?” and “Write a python program that computes these.”

![Multi-turn quadratic-roots conversation, part 1](images/source-p20-1.png)

![Multi-turn quadratic-roots conversation, part 2](images/source-p20-2.png)

- _Figure 12._ **Short conversations** on math, code and creative writing: train leaves at 9:40 and arrives at 13:15 — 9:40 = 580 minutes, 13:15 = 795 minutes, difference `795 − 580 = 215 minutes`; a four-verse poem about the black forest; and “Write a Python function that checks whether a string is a palindrome, ignoring case and punctuation.”

![Short math, code and creative-writing conversations](images/source-p21-1.png)
