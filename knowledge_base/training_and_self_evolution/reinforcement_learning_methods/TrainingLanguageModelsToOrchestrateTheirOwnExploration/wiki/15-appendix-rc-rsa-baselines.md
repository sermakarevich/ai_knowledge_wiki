> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix F: RC and RSA Baselines
**In one sentence:** Appendix F defines two test-time-compute harnesses that reuse the same language model — Reasoning Cache (RC), which sequentially refines a single solution through a compressed summary cache, and Recursive Self-Aggregation (RSA), which repeatedly aggregates a population of parallel candidates — with exact prompts, equations, training, and evaluation settings.
## Key points
- Like the `LOrE` harness, both RC and RSA repeatedly call the same underlying language model, but RC develops a single solution sequentially via a compressed summary ("cache") whereas RSA maintains a population of parallel solutions and repeatedly combines them.
- RC alternates a reasoning step that produces a complete candidate answer `y_t ~ π_θ(x, s_{t-1}, I_RC,reason)` (Eq. 11) with a summarization step `s_t ~ π_s(x, s_{t-1}, y_t, I_RC,summ)` (Eq. 12), ending with `y_T` as final output with no summary after the last round.
- RC is evaluated with `T = 8` rounds and three independent RC trajectories per problem, using the same model for reasoning and cache construction with role-specific prompts and decoding: 90,000 reasoning / 4,096 summary tokens for both Qwen3.5 models (summary with thinking disabled), and 128,000 reasoning (`high`) / 8,192 summary (`low`) tokens for Inkling and DeepSeek.
- The RC training baseline uses GRPO with gradients to reasoning steps only and myopic rewards (step `y_i` gets `R_i`, not future `R_{>i}`), on the same RL dataset as `LOrE`-9B and the same RL setup described in Section 5.
- RSA first independently samples `N` solutions (Eq. 13), then per round samples a subset of at most `K` valid candidates from the preceding population and synthesizes one improved candidate per slot (Eq. 15), propagating only public text after `</think>`, excluding malformed/truncated responses, aggregating all survivors if fewer than `K` remain, and finishing with one final aggregation over all valid members of `A_T` to yield `y_{T+1}` (Eq. 17).
- For the Table 1 base-model comparisons RSA uses `(N, K, T) = (4, 2, 8)` — four candidates per population, parent subsets of two, eight rounds (initial generation plus seven recursive aggregations) plus a final all-candidate aggregation, giving at most `NT + 1 = 33` model calls per trajectory and one trajectory per problem versus three for RC — with 128k output limits for Qwen3.5 and DeepSeek (`high`) and 262k for Inkling-2-Small (`xhigh`).
- Unlike `LOrE`, neither baseline uses explicit exploration directions: RC relies on the model implicitly improving on prior work from the cache, and RSA relies entirely on sampling stochasticity, which Section 3.2 shows does not yield the direction diversity needed to substantially scale exploration.
---
## Overview
**Covers:** Appendix F introduction (p. 45)

> "We consider two existing harnesses for allocating additional test-time compute: _Reasoning Cache_ (RC) and _Recursive Self-Aggregation_ (RSA). Like the **`LOrE`** harness, both harnesses repeatedly call the same underlying language model, but organize the intermediate computation differently. RC develops a single solution sequentially via a compressed summary, or "cache", whereas RSA maintains a population of parallel solutions and repeatedly combines them."

## F.1 Reasoning Cache
**Covers:** Appendix F.1 (pp. 45–46)

Reasoning Cache alternates between a reasoning step and a summarization step, and does not use parallel compute. Let `x` denote the problem and `s_0 = ∅` be an initially empty cache (empty string). At round `t`, given token budget `H`, the model produces a candidate solution conditioned on the problem and current cache:

> "`y_t ~ π_θ(x, s_{t-1}, I_RC,reason)`." (11)

The reasoning prompt `I_RC,reason`:

> "instructs the model to treat the cache as memory of the work done so far, and to expend additional computation improving upon this work by verifying previous claims, repairing errors, completing unfinished lines of reasoning or exploring new lines of work, for example."

Importantly:

> "every round is asked to produce a complete candidate answer, rather than merely proposing the next reasoning step or a direction to explore."

Except after the final round, a second model call summarizes the latest candidate and previous cache into a new cache:

> "`s_t ~ π_s(x, s_{t-1}, y_t, I_RC,summ)`." (12)

> "The cache is intended to preserve useful facts, promising approaches, intermediate results etc. It is not required to reproduce the full preceding solution, as partial solutions may be summarized and used in future steps. The final output is the candidate solution from the last reasoning round, `y_T`; no additional summary is required after this round."

Motivation and contrast:

> "The motivation for RC is to enable sequential exploration. The cache maintains a compressed state from prior explorations, and subsequent reasoning calls can learn from this state to direct their own, improved reasoning. Unlike **`LOrE`**, RC does not make use of parallel exploration, and does not direct exploration via explicit exploration directions, relying instead on the model to implicitly improve upon prior work."

Evaluation settings in the paper:

- `T = 8` rounds; three independent RC trajectories per problem for evaluation.
- Same model for reasoning and cache construction, with role-specific prompts and decoding settings.
- Both Qwen3.5 models: maximum 90,000 tokens for reasoning, 4,096 for summarization performed with thinking disabled.
- Inkling and DeepSeek: maximum 128,000 tokens (reasoning effort `high`) for reasoning, 8,192 for summarization performed with reasoning effort `low`.

## RC training baseline
**Covers:** Appendix F.1, "RC Training" paragraph

> "In the original RC paper, the authors train the reasoning model to better exploit the RC harness using RL. This is done using GRPO, with gradients propagating to the reasoning steps only. Rewards are assigned myopically, with reasoning step `y_i` assigned reward `R_i` rather than some future reward `R_{>i}`. We implement this training approach in our RC training baseline experiment in Section 5, using the same RL dataset that we use to train **`LOrE`**-9B, and using the same RL setup described in Section 5."

## F.2 Recursive Self-Aggregation
**Covers:** Appendix F.2 (pp. 46–47)

> "The Recursive Self-Aggregation (RSA) harness instead maintains a population of candidate solutions that is repeatedly aggregated over rounds. In the first round, the model independently samples `N` solutions to the original problem:"

> "`y_1^{[j]} ~ π_θ(x, I_RSA,reason), j ∈ {1, ..., N}`." (13)

The resulting population `A_1` (Eq. 14 in the source) is garbled in extraction and is not reproduced here beyond the definition above.

For each subsequent round `t > 1` and population slot `j`, the harness samples a subset `S_t^{[j]}` of at most `K` valid candidates from the preceding population `A_{t-1}`, then asks the model to synthesize their useful ideas into one improved candidate:

> "`y_t^{[j]} ~ π_θ(x, S_t^{[j]}, I_RSA,agg), j ∈ {1, ..., N}`." (15)

The population at round `t` (Eq. 16) is likewise garbled in extraction; in words the chunk states the population at round `t` is the set of the `N` aggregated candidates.

Aggregation prompt and filtering:

> "The aggregation prompt `I_RSA,agg` explicitly warns that the supplied solutions may be incomplete or incorrect. The model is instructed to resolve disagreements, retain useful components, and attempt a different strategy when none of the candidates is adequate."

> "When a model response separates the reasoning CoT from the final answer via, for example, `</think>`, we propagate only the public text to subsequent aggregation rounds. Malformed or truncated responses without `</think>` are excluded. If fewer than `K` valid candidates remain, RSA aggregates all surviving candidates; the trajectory terminates early only if none survive."

Final aggregation:

> "After `T` population rounds, we perform one final aggregation over all valid members of `A_T`: `y_{T+1} ~ π_θ(x, A_T^{valid}, I_RSA,agg)` (17), yielding a single answer, `y_{T+1}$. This is the final answer we provide for evaluation."

Premise and contrast:

> "The core premise behind RSA is to augment sequential improvement and refinement with parallel exploration. The idea is to exploit the underlying stochasticity of LLM inference to generate a diverse population of answers, which can be aggregated into a higher-quality final answer. This is similar to simpler, non-sequential parallel exploration methods like majority vote or universal self-consistency. Unlike **`LOrE`**, RSA does not require the model to generate explicit directions for exploration, and relies entirely on the underlying stochasticity of sampling for exploration. As we show in Section 3.2, parallel sampling through RSA, even at a high temperature, does not yield the diversity of directions required to substantially scale exploration."

Base-model comparison settings (Table 1):

- `(N, K, T) = (4, 2, 8)`: four candidates per population, parent subsets of two, and eight rounds (the initial generation followed by seven recursive aggregation rounds).
- One final all-candidate aggregation, giving at most `NT + 1 = 33` model calls per trajectory.
- One RSA trajectory per problem; RC uses three independent trajectories per problem.
- Maximum output token limit 128k for Qwen3.5 and DeepSeek (with `high` reasoning effort for the latter) and 262k for Inkling-2-Small (with `xhigh` reasoning effort).
- Same inference settings as the `LOrE` experiments in Section 3.

## In-chunk preview of Appendix G — compute-matched harness comparisons
**Covers:** Appendix G / G.1 opening present in this chunk (pp. 47–48); full Appendix G belongs to a later page

This chunk continues past Appendix F into the opening of Appendix G. Only the text present in the chunk is summarized here:

> "We conduct additional experiments to investigate whether **`LOrE`**'s performance improvements arise primarily from increased test-time compute or from more effective allocation of computation. We compare **`LOrE`**-RL-9B against alternative reasoning harnesses. In all experiments, we report performance as a function of the mean number of generated tokens per trajectory, allowing comparisons at comparable inference compute budgets."

G.1 setup present in the chunk:

> "Figure 18 compares **`LOrE`**-RL-9B against RSA and RC across several test-time compute settings. We evaluate RSA under different configurations of parallelism and aggregation (`N = 4, K = 2;` and `N = 8, K = 2`), including a parallel-sampling-only variant (RSA with `T = 1`, where we scale compute only in parallel), and RC with sequential reasoning and context compaction. For each baseline, we experiment with both the base Qwen3.5-9B model and its standard RL-trained variant."

G.1 finding present in the chunk:

> "We find that **`LOrE`**-RL-9B generally achieves higher performance at almost all inference compute budgets, particularly on TCSBench and IMO ProofBench, where the gains remain substantial even at large token budgets. On ArxivMath, several baselines are competitive at smaller budgets, but **`LOrE`** achieves higher performance as additional compute becomes available. These results indicate that **`LOrE`**'s improvements cannot be attributed solely to greater inference computation, and demonstrate the benefits of explicitly learning to orchestrate exploration over alternative methods of allocating test-time compute."

Figure 18 caption present in the chunk:

> "Figure 18: _Compute-matched comparison of **`LOrE`** against alternative reasoning harnesses._ Performance on TCSBench, ArxivMath, and IMO-ProofBench as a function of mean generated tokens per trajectory. We compare **`LOrE`**-RL-9B (`K = 5`) against Recursive Self-Aggregation (RSA) with several parallelism and aggregation configurations, and Reasoning Cache (RC), using both base Qwen3.5-9B and its standard RL-trained counterpart. The RSA `T = 1` configuration scales the number of parallel reasoning trajectories at fixed depth, resembling parallel sampling with a final aggregation step that synthesizes the outputs into a final answer or proof. **`LOrE`**-RL-9B generally outperforms the baselines at comparable compute, particularly on TCSBench and IMO-ProofBench."

The chunk references twelve Figure 18 panel files; they are embedded here as results plots for the G.1 preview:

![Figure 18 panel 1](images/source-p48-1.png)
![Figure 18 panel 2](images/source-p48-2.png)
![Figure 18 panel 3](images/source-p48-3.png)
![Figure 18 panel 4](images/source-p48-4.png)
![Figure 18 panel 5](images/source-p48-5.png)
![Figure 18 panel 6](images/source-p48-6.png)
![Figure 18 panel 7](images/source-p48-7.png)
![Figure 18 panel 8](images/source-p48-8.png)
![Figure 18 panel 9](images/source-p48-9.png)
![Figure 18 panel 10](images/source-p48-10.png)
![Figure 18 panel 11](images/source-p48-11.png)
![Figure 18 panel 12](images/source-p48-12.png)
