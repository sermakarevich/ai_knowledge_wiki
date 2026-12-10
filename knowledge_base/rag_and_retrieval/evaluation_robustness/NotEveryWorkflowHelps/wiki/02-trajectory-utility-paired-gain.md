[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Trajectory Utility and Paired Gain
**In one sentence:** The paper defines trajectory utility as accuracy minus weighted cost, U(τ) = Acc(τ) − λC(τ), and defines expected workflow gain at evidence state e as the paired utility difference against the no-intervention control, G(w | e) = E[U(τ[w]) − U(τ[∅]) | e].
## Key points
- Trace utility is defined as `U(τ) = Acc(τ) − λC(τ)`, where `Acc(τ)` is token-level F1, `C(τ)` is normalized generation plus retrieval cost, both lie in `[0, 1]`, and `λ` weights cost.
- Expected workflow gain at evidence state `e` is `G(w | e) = E[U(τ[w]) − U(τ[∅]) | e]`, where `τ[w]` and `τ[∅]` are matched workflow and control runs and the expectation is over questions and stochastic continuations conditional on `e`.
- The initial evidence state is `e0 = State(q, D0) = (SNR0, Cov0, Con0, Conf0)`; SNR measures retrieval relevance, Cov and Con estimate evidence coverage and contradiction, Conf measures closed-book confidence, and all scores lie in `[0, 1]` without reference answers.
- A candidate workflow `w` provides guidance and specifies permitted operations while leaving their order to the executor; `∅` runs the bare protocol with default instructions, eight operations, and no workflow guidance or masking.
- Gain is estimated from paired runs: for each tree-growing question `i`, `wi` is sampled uniformly from `W` and `N_roll` paired continuations are run from the same initial passages, with certification on a disjoint question set.
- A shallow policy tree `T` partitions questions by evidence scores to maximize sample-weighted positive regional gain, each leaf provisionally selects its highest-gain workflow when the mean is positive or `∅` otherwise, and certification uses `LCB_l = G_cert_l − 2.49 s_l`, with leaves with fewer than 120 paired questions returning `∅` and certification never reselecting workflows.
- The measured evidence state `e = (SNR, Cov, Con, Conf)` is distinguished from the executor-signal vector `u` of answer confidence, predictive entropy, verbalized confidence, sufficiency self-report, and hidden-state score; deficiency labels serve analysis only, not pointwise workflow selection.
---
## Setup and evidence state
**Covers:** §4–§4.1 Setup and overview

To turn past RAG executions into useful guidance for new questions, REMEDY-RAG learns when a workflow improves on running without intervention. The initial retrieval may return missing, conflicting, or already sufficient evidence, and these conditions call for different responses, so a workflow is admitted only after its benefit has been tested under the corresponding evidence conditions.

Given a question `q`, the executor `πθ` first retrieves passages `D0`. The fixed function `State` represents the question and retrieved passages as a four-dimensional evidence state:

![Evidence-state equation](images/source-p5-1.png)

> `e0 = State(q, D0) = (SNR0, Cov0, Con0, Conf0)` — Eq. (1)

- SNR measures retrieval relevance; Cov and Con estimate evidence coverage and contradiction; Conf measures closed-book confidence.
- Scores lie in `[0, 1]` without reference answers.

Control definitions from the chunk:

> "A workflow _w_ supplies guidance and restricts available actions; ∅ uses default instructions with all eight actions."

> "Let _W_ denote the candidate workflow set. Each workflow _w_ provides guidance and specifies permitted operations (e.g., retrieval, rewriting, or verification), while leaving their order to the executor. ∅ runs the bare protocol: default instructions, eight operations, no workflow guidance or masking."

The vector `u` comprises answer confidence, predictive entropy, verbalized confidence, sufficiency self-report, and a hidden-state score. The measured evidence state is `e = (SNR, Cov, Con, Conf)`. Labels serve analysis only, not pointwise workflow selection.

Algorithm 1 framing from the chunk:

> "**Algorithm 1** REMEDY-RAG"
> "**Require:** past traces _D_hist_; disjoint tree-growing and certification question sets _Q_grow_ and _Q_cert_; frozen executor _πθ_; continuations per arm _N_roll_."

`i` indexes questions; `D0,i` is initial evidence; `ei` its state; `wi` the sampled workflow. PAIREDGAIN computes mean paired utility difference. `T`: policy tree; `l`: leaf. `G_l(w)` estimates growing-fold gain, with `G_l(∅) = 0` and ties favoring `∅`. CERTIFY jointly checks frozen choices; `LCB_l` is the simultaneous lower bound, set to 0 for skipped or insufficiently supported leaves. ASSEMBLE stores retained leaf choices in `M`.

![REMEDY-RAG algorithm](images/source-p5-2.png)

Assemble stores assignments with certified positive gains in `M` for deployment without executor retraining. Optional post-training optimizes the executor under the fixed map.

## Measuring workflow gain: U(τ) and G(w | e)
**Covers:** §4.3 Verify — Measuring workflow gain

Verify pairs each candidate with `∅` using the same frozen Qwen3-8B executor, question, initial passages, retriever, operations, decoding, and budget. The workflow arm uses its guidance and selected operations; the control uses the bare instructions and full registry.

Verbatim definition:

> "We define trace utility as _U_(_τ_) = Acc(_τ_) − _λC_(_τ_), where Acc(_τ_), C(_τ_) _∈_ [0, 1] denote token-level F1 and normalized generation and retrieval cost, and _λ_ weights cost."

The expected workflow gain at evidence state `e` is:

![Paired-gain equation](images/source-p6-1.png)

> `_G_(_w_ | _e_) = E[U(τ_[w_]) − U(τ_[∅_]) | e]` — Eq. (2)

Here, `τ_[w]` and `τ_[∅]` denote matched workflow and control runs; the expectation is over questions and stochastic continuations conditional on `e`.

## Estimating gain, grouping states, and checking choices
**Covers:** §4.3 Verify — Estimating gain, grouping states, checking choices

**Estimating gain from paired runs.** For each tree-growing question `i`, `wi` is sampled uniformly from `W` and `N_roll` paired continuations are run from the same initial passages. The mean paired utility difference estimates growing-fold gain for tree construction; certification uses a disjoint question set.

**Grouping states with similar gains.** A shallow policy tree `T` partitions questions by evidence scores to maximize sample-weighted positive regional gain:

> `_N_l max(0, max_{w∈W} G¯_l(w))` summed over `l ∈ Leaves(T)` — Eq. (3)

Each leaf `l` has `N_l` growing questions and estimated workflow gain `G¯_l(w)`. A maximum depth and minimum leaf size are enforced. Each leaf provisionally selects its highest-gain workflow `w_l` if the mean is positive, or `∅` otherwise.

**Checking choices on unused questions.** The tree and provisional choices are frozen, then each selected workflow is compared with `∅` on certification questions routed to its leaf. Within each leaf, paired continuation differences are averaged within questions before computing the certification mean `G_cert_l` and question-level standard error `s_l`:

> `LCB_l = G_cert_l − 2.49 s_l` — Eq. (4)

For eight frozen assignments. The one-sided Šidák critical value gives approximate simultaneous 95% coverage under independent, normally approximated leaf estimates. Leaves with fewer than 120 paired questions return `∅`; certification never reselects workflows.
