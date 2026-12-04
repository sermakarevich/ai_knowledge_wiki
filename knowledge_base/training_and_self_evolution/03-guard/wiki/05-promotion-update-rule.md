[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Promotion Update Rule
**In one sentence:** GUARD scores M parallel candidates with replicated rollouts and hurt-penalized fitness, evolves the best/worst prompts contrastively, carries them forward as a split next-round population, and only promotes the winner when its mean gain beats its Soft-HURT penalty.
## Key points
- Next-round population follows Eq. (10): `P_{t+1,g} = {s_{t+1}^+} floor(M/2) ∪ {s_{t+1}^-} M - floor(M/2)`, i.e. copies of the evolved winner and loser prompts split by floor(M/2).
- Round 1 starts uniform per Eq. (6): `P_{1,g} = {s_{1,1} ... s_{1,M}}` with `s_{1,1} = ... = s_{1,M} = s_0`, where `s_0` is the domain-agnostic SHARED_SEED_PROMPT (Appendix B.4), and diversity comes from sampling `W^e_{1,g}(m) = Distill(s_0, B_{1,g}, W_{0,g})` without operator priors.
- Task scores average `N_rep >= 1` replicates: `S_q(W) = (1/N_rep) sum S(tau_{q,r})` and strict variant `S_q^{strict}(W)`, with helped/hurt sets `Q^{+-}(W^e, W) = {q in Q_g: +- S_q(W^e) - S_q(W) > delta_noise}` per Eq. (7), using `delta_noise >= 0`.
- Candidate fitness penalizes hurts more than it rewards helps: `R_m = Perf_m - beta|Q_m^-| + gamma|Q_m^+|` with `beta > gamma >= 0`, standardized as `A_hat_m = (R_m - mu_R) / sigma_R`, and `m* = arg max_m A_hat_m = arg max_m R_m` selects `W^e_t`; with M=2, `A_hat_m ≈ +-1` whenever `R_1 != R_2`.
- Contrastive pair is best vs worst per Eq. (9): `m^+ = arg max R_m`, `m^- = arg min R_m`, with ties broken by `S-bar, |Q_m^-|, candidate index` and mirroring MaxMC spread [15].
- Soft-HURT gate (Eqs. 11-12) promotes only when net mean gain exceeds mean hurt: `Hurt(W^e,W) = (1/|Q_g|) sum_{q in Q^-(W^e,W)} S_q(W) - S_q(W^e)` and `Promote(W^e,W_{t-1}) iff S-bar(W^e) - S-bar(W_{t-1}) > Hurt(W^e,W_{t-1})`, plus budget/margin form Eq. (13) with `h_max >= 0`, `mu_min >= 0` and at most one in-round scope-guard repair when `1 <= |Q^-| <= h_rep`.
- Deployment is 1x cost: `P_{t,g}`, self-reviewer and `L_g` are discarded and frozen `W_{T,g}` runs a single rollout per task (pass@1 on all primary benchmarks); adaptation costs `O(TMQ)` rollouts with `O(TQ)` parallel depth (or `O(TQ)` online under critic scoring), while bounded playbooks, ledger window `L_max`, and capped bundles keep proposer/test context `O(1)` in T.
---
## Population update (Eq. 10)
**Covers:** harness population carry-forward rule

Verbatim rule from the chunk:

> `P_{t+1,g} = {s_{t+1}^+} floor(M/2) ∪ {s_{t+1}^-} M - floor(M/2). (10)`

## Uniform initialization and scoring (Eqs. 6-8)
**Covers:** Round-1 uniform start, replicated scoring, helped/hurt sets, fitness

- Round 1 initialization (Eq. 6):

> `P_{1,g} = {s_{1,1}, ..., s_{1,M}}, s_{1,1} = ... = s_{1,M} = s_0, (6)`

with `s_0` the same domain-agnostic prompt (SHARED_SEED_PROMPT, Appendix B.4).
- Diversity is drawn without operator priors from sampling `W^e_{1,g}(m) = Distill(s_0, B_{1,g}, W_{0,g})`.
- `N_rep >= 1` replicates `{tau_{q,r}}` and noise floor `delta_noise >= 0`; task scores and helped/hurt sets use means `S-bar(W)`, `S-bar^{strict}(W)` supplied by execution scoring (`M` group rollouts/round) or critic scoring (one joint pass over accumulated trajectories on stateful suites).
- Scoring definitions:

> `S_q(W) = (1/N_rep) sum_{r=1}^{N_rep} S(tau_{q,r})`

> `S_q^{strict}(W) = (1/N_rep) sum_{r=1}^{N_rep} S^{strict}(tau_{q,r})`

> `Q^{+-}(W^e, W) = {q in Q_g: +- S_q(W^e) - S_q(W) > delta_noise}, (7)`

- With `Perf_m = S-bar^{strict}(W^e_t(m)) + ...` and `Q_m^{+-} = Q^{+-}(W^e(m), W_{t-1})`, scalar and standardized fitness are:

> `R_m = Perf_m - beta|Q_m^-| + gamma|Q_m^+|, beta > gamma >= 0,`

> `A_hat_m = (R_m - mu_R) / sigma_R, (8)`

> `sigma_R = sqrt((1/M) sum_{m=1}^M (R_m - mu_R)^2 + 10^{-6}), (mu_R = (1/M) sum_m R_m)`

where `beta > gamma` penalizes hurts over helps.

## Contrastive prompt evolution, deployment, and complexity (Eq. 9)
**Covers:** best/worst selection, test-time use, rollout/complexity costs

- Selecting distinct best and worst candidates in the group:

> `m^+ = arg max_{m in {1,...,M}} R_m, m^- = arg min_{m != m^+} R_m (9)`

ties broken by `S-bar, |Q_m^-|, candidate index`; mirroring MaxMC spread [15].
- Verbatim deployment note:

> `At test time, P_{t,g}, the self-reviewer, and L_g are discarded: deployment runs a single (1x) rollout per task (pass@1 on all primary benchmarks) under frozen W_{T,g}.`

- Verbatim adaptation/complexity note:

> `During adaptation, parallel M-candidate pooling isolates credit on identical (W_{t-1,g}, B_{t,g}, Q_g), bootstraps Round-1 contrasts, and reduces single-sample gate rejections (§6.4, Appendix C.4).`

> `Execution scoring costs O(TMQ) rollouts with O(TQ) parallel rollout depth (or O(TQ) online rollouts under critic scoring), while bounded playbooks B_W, ledger window L_max, and capped bundles B_B keep proposer and test context O(1) in T (Table B.1, Appendix B.5).`

## Soft-HURT Promotion Gate and Rejection Ledger (Gate Stage) (Eqs. 11-13)
**Covers:** §4.4 gate stage, Hurt definition, promotion rule, budgets and repair

- Group-averaged regression penalty beyond `delta_noise` is:

> `Hurt(W^e, W) = (1/|Q_g|) sum_{q in Q^-(W^e,W)} S_q(W) - S_q(W^e), (11)`

- Soft-HURT rule promotes a candidate over `W_{t-1}` only when net gain exceeds induced hurt:

> `Promote(W^e, W_{t-1}) <=> S-bar(W^e) - S-bar(W_{t-1}) > Hurt(W^e, W_{t-1}). (12)`

- Parameterized by single-task noise floor `delta_noise >= 0`, hurt-task budget `h_max >= 0`, and trade-off margin `mu_min >= 0`, Soft-HURT admits `W^e_t` when `|Q^-(W^e_t, W_{t-1})| <= h_max`, `|Q^+(W^e_t, W_{t-1})| >= I[|Q^-(W^e_t, W_{t-1})| > 0]`, and `S-bar(W^e_t) - S-bar(W_{t-1}) > max(Hurt(W^e_t, W_{t-1}), mu_min I[|Q^-(W^e_t, W_{t-1})| > 0]). (13)`
- Repair clause as given in the chunk: when `W^e_t` fails solely due to isolated regressions (`1 <= |Q^-(W^e_t, W_{t-1})| <= h_rep`), GUARD triggers at most one in-round [iff] scope-guard repair `W^{rep}_{e_t}` if its re-scored trajectories satisfy the same Soft-HURT rule (`mu_min = 0` ... [chunk truncates here]).

**Covers:** promotion/update rule for the harness population (chunk slug 05-p-1-1, Eqs. 6-13, §4.4 gate stage)
