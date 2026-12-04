> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Execution Conditions and Method Setup
**In one sentence:** Skill value is defined as the task-conditional change in success probability from supplying the skill, estimated from paired with/without-skill executions and used by SKILL DELTA to predict gain from similar historical tasks and selectively apply the skill only when predicted gain exceeds a threshold.
## Key points
- Gain τ(t,s) is the change in success probability when the skill is supplied; with fixed skill context the notation simplifies to μ₁(t), μ₀(t), τ(t), and π_b(t).
- Two tasks can each have 80% success with the skill yet have gains of zero and 40% when their no-skill success rates are 80% and 40%, so predicting skill-assisted success alone cannot identify which task benefits.
- Observed paired gain is D̂_i = μ̂₁(t_i,s_i) − μ̂₀(t_i,s₀) with E[D̂_i | t_i,s_i] = τ(t_i,s_i) (Eq. 2); one paired execution gives D_i ∈ {−1, 0, 1} for harm, no change, or help, and independent repetitions under a fixed execution distribution reduce noise.
- Selective use policy π̂_η(t,s) = 1{τ̂(t,s) > η} (Eq. 3) applies the skill only when predicted gain exceeds threshold η, with η = 0 selecting positive predicted gains and larger η requiring larger predicted benefit, evaluated against Always-off and Always-on.
- Transfer requires the Lipschitz-like relation |τ(t) − τ(t′)| ≤ L·d(φ(t),φ(t′)) + ε_φ (Eq. 4), where φ is task text, d is distance, and ε_φ captures gain differences unexplained by representation distance, e.g. a calculator skill helping a unit-conversion question but not a definition question on the same medical quantity.
- Theorem 1 bounds prediction error by |τ̂(t) − τ(t)| ≤ Lρ_w(t) + ε_φ + sqrt(2 log(2/δ) Σ w_i(t)²/r_i) (Eq. 5), separating coverage (weighted radius ρ_w), representation residual, and execution noise; larger support pools supply closer neighbors, more neighbors trade noise against transfer bias, and more repetitions improve precision at fixed coverage.
- SKILL DELTA predicts gain by averaging paired gains of up to k eligible neighbors selected by skill/family scope and ranked by question-only cosine similarity, weighted by clipped cosine weights (Eq. 6) with uniform fallback, e.g. gains +1, 0, −1 with weights 0.5, 0.3, 0.2 give τ̂ = 0.3; zero-gain neighbors retain weight and pull the estimate toward zero.
- A wrong selective-use decision costs threshold-relative regret R_η(â,t) = |τ(t) − η|·1{â_η(t) ≠ a_η(t)} (Eq. 7), bounded by gain error R_η ≤ |τ̂(t) − τ(t)| ≤ B(t) (Eq. 8); e.g. at η = 0, skipping a 50%→51% gain loses less than skipping 50%→70%, so evaluation must consider gain magnitude alongside ranking (AUROC), success rate, token usage, and matched-use-rate advantage over a random policy with the same use rate.
---
## Gain and execution conditions
**Covers:** Section 2 setup through Section 4.1 header (chunk pp. 2–4)

The subscripts label execution conditions: gain τ(t,s) is the change in the agent's success probability when supplied with the skill, simplified to μ₁(t), μ₀(t), τ(t), and π_b(t) when the supplied skill is fixed by context.

| Symbol | Meaning in chunk |
|---|---|
| τ(t,s) | Change in success probability when supplied with the skill |
| μ₁(t) ≡ μ₁(t,s) | Skill-supplied success probability (fixed-skill shorthand) |
| μ₀(t) ≡ μ₀(t,s₀) | No-skill success probability (fixed-skill shorthand) |
| π_b(t) ≡ π_b(t,s) | Baseline/fixed-skill policy shorthand |

> "For example, two tasks may each have 80% success with the skill. If their no-skill success probabilities are 80% and 40%, their gains are zero and 40%, respectively."

> "Predicting skill-assisted success alone treats these tasks alike, although only the second benefits from the skill."

## Observed paired gain
For support task t_i with skill s_i = s(t_i), success fractions μ̂₁(t_i,s_i) and μ̂₀(t_i,s₀) from r_i repetitions per condition estimate the Equation (1) probabilities, with difference:

D̂_i = μ̂₁(t_i,s_i) − μ̂₀(t_i,s₀), E[D̂_i | t_i,s_i] = τ(t_i,s_i). (2)

- With one paired execution, D̂_i ∈ {−1, 0, 1} records realized harm, no change, or help.
- > "Pairing matches the task across conditions; it does not require identical execution trajectories."
- > "Observed differences combine expected gains with execution noise. Independent repetitions under a fixed execution distribution reduce the noise in D̂_i."

## Selective use as a downstream application
The policy maps each task to use (1) or skip (0) by comparing predicted gain τ̂(t,s) with threshold η:

π̂_η(t,s) = 1{τ̂(t,s) > η}. (3)

- At η = 0 the policy selects positive predicted gains; a larger threshold requires a larger predicted benefit.
- Success rate and token usage are evaluated against Always-off (skip the skill) and Always-on (use it).
- Section 3 develops the gain estimator; Section 4 specifies the evaluation protocol.

## Method and what can transfer
SKILL DELTA averages observed gains from similar historical tasks to predict whether a supplied skill will help a new task; the target provides its description and skill identity while execution outcomes come only from support tasks.

Identical historical outcomes can be consistent with either benefit or harm on a new task (Section A.2), so prediction requires a support–target effect relation; for each eligible pair:

|τ(t) − τ(t′)| ≤ L·d(φ(t),φ(t′)) + ε_φ. (4)

- φ represents task text and d measures distance; residual ε_φ accounts for gain differences left unexplained by representation distance.
- Example: a calculator skill and two questions about the same medical quantity — one asking for a definition, one for a unit conversion — have similar topics but the calculation procedure may help only the second, requiring a representation capturing benefit differences with ε_φ allowing for those it misses.

## What limits gain prediction
For support task i, D̂_i = r⁻¹ Σ_ℓ D_iℓ with D_iℓ ∈ [−1,1] independent across tasks and repetitions and mean τ(t_i); nonnegative weights sum to one with τ̂(t) = Σ_i w_i(t)D̂_i and weighted radius ρ_w(t) = Σ_i w_i(t)d(φ(t),φ(t_i)).

Theorem 1 (Local gain-prediction bound): under Equation (4), for fixed target t, weights independent of support outcomes, and δ ∈ (0,1), with probability at least 1 − δ,

|τ̂(t) − τ(t)| ≤ Lρ_w(t) + ε_φ + sqrt(2 log(2/δ) Σ w_i(t)²/r_i). (5)

underbraces in source: coverage, representation residual, execution noise.

- The same ε_φ appears in both equations because averaging with weights summing to one preserves the residual bound.
- Three ways to change evidence: larger support pool can supply closer neighbors; more neighbors can reduce noise but increase transfer bias; repeating executions improves gain precision at fixed coverage and representation.
- These distinctions guide the evidence-scaling diagnostics; numerical strength at small neighborhoods and future-task guarantee conditions are in Sections A.3 and A.5.

## Local prediction from paired evidence
Figure 1 illustrates the default signed-gain predictor:

- Measure paired gains: left table separates help, harm, success in both conditions, and failure in both; both unchanged outcomes have zero gain and observed differences D̂_i provide support labels.
- Transfer gains from nearby tasks: middle panel uses skill or family metadata to select eligible tasks (e.g. sharing group g(t)); question-only vectors φ(t) determine similarity within that scope.
- > "These steps play different roles: the support rule specifies which historical skill interventions can inform the target, while the encoder locates similar questions among them."
- > "Sharing a skill or family makes tasks eligible; it does not assign them equal gains."
- Neither observed successes nor gains enter the encoder or determine neighbor weights; up to k nearest tasks are selected and weighted by clipped cosine similarity:

τ̂(t,s) = Σ_{i∈N_k(t,s)} w_i(t,s)D̂_i, w_i(t,s) = [cos(φ(t),φ(t_i))]₊ / Σ_{j∈N_k(t,s)} [cos(φ(t),φ(t_j))]₊. (6)

- If all clipped similarities are zero, uniform weights are used; with shared weights the estimator also equals μ̂_{1,w}(t) − μ̂_{0,w}(t) where μ̂_{a,w}(t) = Σ_i w_i(t)μ̂_a(t_i).
- Illustration: neighbors with gains +1, 0, −1 and weights 0.5, 0.3, 0.2 give τ̂ = 0.3; both helpful and harmful evidence affect the estimate, and zero-gain neighbors retain weight, bringing prediction toward zero rather than disappearing.
- Predict gain and choose action: right panel applies Equation (3); I_{−t} indexes historical support excluding target t; Algorithm 1 returns estimate and action, and with no eligible support it skips the skill and reports zero as fallback; all main experiments use this signed-gain rule with shared support and threshold settings in Section 4.

Algorithm 1 (Default signed-gain prediction and selective skill use) — inputs: paired outcomes Y_{i,a,ℓ} for support tasks (t_i,s_i)_{i∈I_{−t}}, target (t,s), representation φ, scope I(t,s), neighborhood size k, threshold η:

1. I ← I(t,s) ∩ I_{−t}
2. if I = ∅ return (0, 0)
3. D̂_i ← r_i⁻¹ Σ_ℓ (Y_{i,1,ℓ} − Y_{i,0,ℓ}) for i ∈ I
4. N_k ← indices of min(k,|I|) largest cos(φ(t),φ(t_i)), i ∈ I
5. q_i ← [cos(φ(t),φ(t_i))]₊ for i ∈ N_k
6. w_i ← q_i/Σ_{j∈N_k} q_j if denominator positive, else 1/|N_k|
7. τ̂(t,s) ← Σ_{i∈N_k} w_i D̂_i; π̂(t,s) ← 1{τ̂(t,s) > η}
8. return (τ̂(t,s), π̂(t,s))

Deployment: historical bank stores task descriptions, skill/family identities, fixed question vectors, and paired outcomes; each prediction traces to retrieved records and weights and new records can be added without refitting; at deployment the upstream system supplies task and candidate skill, SKILL DELTA encodes the question, retrieves eligible neighbors, and scores the skill before any target execution without an additional generative self-judgment call; the bank can serve subsequent tasks under the same agent and skill conditions; a released DeepSeek Harness plugin follows this workflow with uniform neighbor averaging, injecting the skill before the first model step when predicted gain exceeds threshold.

## Decision accuracy and loss
Let â_η(t) = π̂_η(t) be the Equation (3) action, a_η(t) = 1{τ(t) > η} its oracle, and B(t) the Equation (5) right-hand side.

Corollary 2 (Threshold decision): on the Theorem 1 event, â_η(t) = a_η(t) whenever |τ(t) − η| > B(t); the margin |τ(t) − η| determines tolerable error.

Threshold-relative regret:

R_η(â,t) = |τ(t) − η|·1{â_η(t) ≠ a_η(t)}. (7)

- At η = 0 this is success probability lost relative to choosing with knowledge of the true gain.
- Proposition 3 (Routing regret controlled by gain error): for every target and threshold η, R_η(â,t) ≤ |τ̂(t) − τ(t)| (8), hence under the Theorem 1 event R_η(â,t) ≤ B(t).
- > "For example, at a zero threshold, skipping a skill that raises success from 50% to 51% loses less than skipping one that raises it from 50% to 70%."
- AUROC evaluates ranking by observed gain sign; regret also depends on gain magnitude, motivating evaluating prediction quality alongside policy success and token usage; proofs and extensions in Sections A.4–A.5.
- Matched-use-rate comparison isolates task-level choice value: relative to always skipping, expected success gain on a fixed collection is the sum of gains on selected tasks divided by total tasks; a random policy with the same expected use rate assigns uses independently of gains, so success advantage over that reference measures recipient-selection value beyond using the skill more often.
**Covers:** chunk 02-2-the-subscripts-label-execution-conditions.md, Sections 2–3 through Section 4 header (Eqs. 2–8, Theorem 1, Corollary 2, Proposition 3, Algorithm 1)
