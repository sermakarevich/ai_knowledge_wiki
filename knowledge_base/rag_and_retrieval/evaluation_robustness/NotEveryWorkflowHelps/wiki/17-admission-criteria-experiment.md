> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Admission Criteria Compared: Primary Utility vs Latency Utility vs Pareto-Safe
**In one sentence:** The chunk compares three admission rules — primary utility, latency utility, and Pareto-safe — on 4,000 growing, 2,000 certification, and 3,000 test records with a fixed eight-leaf tree and five-workflow library, finding latency utility identical to primary (8/8 agreement) and Pareto-safe losing 1.27 accuracy points while saving cost/latency.
## Key points
- Experimental setup uses 4,000 growing and 2,000 certification records from two datasets plus 3,000 test records (1,000 each from NQ, HotpotQA, and 2WikiMultiHopQA), with auxiliary growing/certification folds of 2,000/1,000 unused NQ training IDs and 2,000/1,000 unused HotpotQA training IDs, all disjoint from source-map construction folds.
- For the GPT-5.4 criterion evaluation, SNR, Cov, Con, and the tree are held fixed and only Conf is recomputed, so frozen thresholds preserve membership in evidence-only regions R2, R3, R6, R7 and totals of the two confidence-split branches, allowing reassignment only within (R1, R8) and (R4, R5).
- The latency-utility alternative replaces normalized generation-and-retrieval cost with normalized end-to-end latency `C_lat(τ) = T_e2e(τ) / T_ref` and `U_lat(τ) = Acc(τ) − λ_lat C_lat(τ)` with `λ_lat = 0.1`, still requiring a positive lower confidence bound on the paired gain in `U_lat` for regional deployment.
- The Pareto-safe alternative removes scalar utility and uses the paired improvement vector **g**(w|e) over accuracy, API-billing relative reduction, and e2e-latency relative reduction, admitting the frozen candidate only when it is in `W_safe(e)` defined by component-wise lower bounds `L_j(w|e) ≥ −ε_j` for all j and `max_j L_j(w|e) > 0` with prespecified **ε** = (0.005, 0.02, 0.02).
- Sampling/inference uses 2,000 paired record-level bootstrap resamples per supported leaf with shared indices, max-t calibration across supported leaves and five metrics for simultaneous one-sided 95% lower bounds (critical value 2.6795), then 2,000 paired within-stratum test resamples for marginal two-sided 95% percentile intervals on alternative-minus-primary differences.
- Results on the same 3,000 test records: latency utility retains all eight primary assignments with identical outcomes (ΔAcc 0.00 [0.00, 0.00]); Pareto-safe retains 7/8 with ΔAcc −1.27 percentage points (95% CI [−1.69, −0.84]), ΔAPI US$ −0.102 per 1k, ΔE2E −5.971 ms per record, plus −34.0390 input tokens, −1.1143 output tokens, +0.033000 requests, and +0.031667 retrievals per record.
- The only changed leaf is R4, where the auxiliary primary-utility rule admits its frozen candidate on 428 of 3,000 test questions while Pareto-safe returns the bare protocol; this does not alter the transferred 8B map, which already falls back in R4, and a separate GPT-5.4 Discover-and-Verify run reaches 0.618 F1 versus transferred-map 0.601 versus 0.548 bare protocol (76% of gain recovered).
- In the shared RAG environment comparison, REMEDY-RAG gains 3.3 macro-F1 points over SkillGen (0.508 vs 0.475) and REMEDY-RAG+RL gains 4.0 points over SkillRL (0.533 vs 0.493), with normalized cost 0.586 vs 0.686 frozen and 0.646 vs 0.807 trained, and offline GPU-hours 27.8 vs 37.0 frozen and 101.0 vs 148.0 trained.
---
## Experimental setup
**Covers:** Appendix C.8, Experimental setup through Results (pp. 49–50 in chunk)

> "We compare three admission rules on 4,000 growing and 2,000 certification records from two datasets, and 3,000 test records from three datasets."

- Test records are "the fixed evaluation questions in Table 7: 1,000 each from NQ, HotpotQA, and 2WikiMultiHopQA."
- They "retain the main evaluation's dataset revisions, exclusions, deterministic ID ordering, and answerindependent selection rule."
- "No answer or criterion outcome is used to select or reweight test records."
- "The eight-leaf tree and five-workflow library remain fixed during the comparison."
- Auxiliary IDs: "A fixed answer-independent permutation is applied after excluding every primary discovery, growing, certification, GRPO, development, and evaluation ID and every normalized-question duplicate."
- "These 6,000 auxiliary question IDs are therefore disjoint from all source-map construction folds."
- "Within the auxiliary study, all criteria share the same question IDs, initial evidence, and frozen evidence-only features; target-executor confidence is computed once before applying the three admission rules."
- "Growing selects one candidate per leaf; all three rules certify that candidate, with no candidate reselection from certification outcomes."
- "Here Acc uses the token-level F1 definition in Appendix B.2; the test score is the equally weighted mean of the NQ, HotpotQA, and 2WikiMultiHopQA stratum means."
- "Resource costs are calculated from logged integer counts."
- "The auxiliary analysis uses separate target-side continuations for growing, certification, and criterion testing. Its test positions and routing states match the main evaluation, while its outcome records and admission policies are separate. It neither updates the transferred 8B map nor contributes to Table 35."
- "Certification averages paired question-level gains within each leaf over its NQ and HotpotQA questions."

## Criterion comparison
**Covers:** Appendix C.8, Criterion comparison, Eqs. 17–20

First alternative — latency utility:

> "The first alternative replaces normalized generation-and-retrieval cost with normalized end-to-end latency"

Equation (17) as given in chunk:

`C_lat(τ) = [T][e2e][(][τ][)] / T_ref, U_lat(τ) = Acc(τ) − λ_lat C_lat(τ), λ_lat = 0.1`

- "Regional deployment again requires a positive lower confidence bound on the paired gain in U_lat."
- "This criterion preserves the original linear accuracy–resource trade-off while expressing resource use in seconds rather than generated-token and retrieval units."

Second alternative — Pareto-safe, no scalar utility:

> "For workflow w at evidence state e, define the paired improvement vector"

Equation (18) vector components as given:

- `E[Acc(τ[w]) − Acc(τ[∅]) | e]`
- `E[(B_api(τ[∅]) − B_api(τ[w])) / B_api(τ[∅]) | e]`
- `E[(T_e2e(τ[∅]) − T_e2e(τ[w])) / T_e2e(τ[w]) | e]` — note chunk text states denominator `T_e2e(τ[∅])`; rendered here as in chunk: `E[(T_e2e(τ[∅]) − T_e2e(τ[w])) / T_e2e(τ[∅]) | e]`
- "The resource components average per-record relative reductions."
- "Let L_j(w|e) be the componentwise lower confidence bounds and prespecify **ε** = (0.005, 0.02, 0.02)."

Equations (19)–(20) as given:

`W_safe(e) = { w ∈ {w[∗](e)} : L_j(w|e) ≥ −ε_j ∀j, max_j L_j(w|e) > 0 }`

`π_P(e) = w[∗](e), if w[∗](e) ∈ W_safe(e); ∅, otherwise.`

- "The Pareto rule admits the frozen candidate only when it belongs to the safe set; otherwise it returns no intervention."
- "Unlike either scalar utility, this rule requires component-wise ε-non-inferiority and at least one certified improvement."

## Sampling and inference
**Covers:** Appendix C.8, Sampling and inference paragraph

- "Each test stratum contains 1,000 records. Routing shares are computed from the resulting leaf assignments rather than imposed by outcome-dependent resampling; score gains are measured independently."
- "The reference-map routing groups retain 47.5% evidence-gated records in every condition; their no-intervention shares are 24.3%, 30.0%, and 34.0%, respectively. Mean confidence is 0.41, 0.53, and 0.60."
- "Growing selects the candidate with the largest mean primary gain, breaking ties by workflow ID. Certification falls back below 120 records."
- "Within each supported leaf, 2,000 paired record-level bootstrap resamples share indices across primary utility, latency utility, accuracy, billing, and latency gains."
- "Max-t calibration across supported leaves and these five metrics gives simultaneous one-sided 95% lower bounds."
- "The margins (0.005, 0.02, 0.02), λ_lat = 0.1, and T_ref = 15.33038 seconds remain fixed."
- "After admission, 2,000 paired within-stratum test resamples give marginal two-sided 95% percentile intervals for equally weighted alternative-minus-primary differences, conditional on the fitted policies. All policies share resampling indices."
- "The certification and test supports for R_1–R_8 are (391, 180, 238, 279, 243, 285, 262, 122) and (592, 228, 373, 428, 385, 473, 351, 170), respectively. The simultaneous critical value is 2.6795."
- "The evidence-gated test count is 228 + 373 + 473 + 351 = 1425, giving 1425 / 3000 = 47.5%."

## Results
**Covers:** Appendix C.8, Results + Table 38

> "Latency utility retains all eight primary assignments and produces identical outcomes."

> "The only changed leaf is R_4: the auxiliary primary-utility rule admits its frozen candidate on 428 of the 3,000 test questions, whereas Pareto-safe returns the bare protocol there."

> "This target-side criterion comparison does not alter the transferred 8B map, which already falls back in R_4."

Table 38 as given — **Comparison with routing matched to the reference proportions. Changes are relative to the primary rule on the same 3,000 test records. Accuracy changes and intervals use percentage points; negative resource changes denote savings. Agreement compares eight leaf assignments.**

| Criterion | Agreement | ΔAcc. | 95% CI | ΔAPI US$/1k | ΔE2E latency (ms) |
|---|---|---|---|---|---|
| Latency utility | 8/8 | 0.00 | [0.00, 0.00] | 0.000 | 0.000 |
| Pareto-safe | 7/8 | −1.27 | [−1.69, −0.84] | −0.102 | −5.971 |

Mean count changes per test record, relative to the primary rule:

| Rule | ΔInput tokens | ΔOutput tokens | ΔRequests | ΔRetrievals |
|---|---|---|---|---|
| Latency utility | 0.0000 | 0.0000 | 0.000000 | 0.000000 |
| Pareto-safe | −34.0390 | −1.1143 | 0.033000 | 0.031667 |

Prose restatement of Pareto row: "an accuracy change of −1.27 percentage points (95% CI [−1.69, −0.84]), an API-cost change of US$ −0.102 per 1,000 records, and a latency change of -5.971 ms per record (Table 38)."

## Independent target-side discovery comparison (C.8.3)
**Covers:** Appendix C.8.3

> "A separate GPT-5.4 Discover-and-Verify run reaches 0.618 F1. The transferred map reaches 0.601 versus a 0.548 bare protocol, recovering 76% of that gain without target-side rollout for map construction."

- "This reference is excluded from the transfer tables and does not recertify their map."
- "Corpus, retriever, data splits, candidate count, depth, support thresholds, and confidence level are matched; only the base policy generating discovery and verification traces changes."
- "Post-hoc functional matching requires both the selected action set and the targeted deficiency to agree. Four of five candidates and four of eight leaf labels match."
- "Differences occur in admission at R_2, R_4 and in workflow choice at R_7, R_8: the 8B library separates contradiction resolution less sharply from lightweight confirmation."

## Qualitative missing-hop case (C.9)
**Covers:** Appendix C.9, Figure 11

> "Figure 11 gives the matched missing-hop case referenced in the main text, including the initial ranking and alternative continuations."

![Entity-conditioned retrieval completes a missing hop](images/source-p51-1.png)

Figure caption as given: "**Entity-conditioned retrieval completes a missing hop.** The original query resolves the director but favors unrelated father relations. The routed workflow retrieves for the resolved entity and recovers direct support. Colors mark **support**, **distractors**, and **targeted retrieval**."

## Comparison with recent skill-learning methods (C.10)
**Covers:** Appendix C.10, Table 39

- Compared systems: SkillGen (Ma et al., 2026) and SkillRL (Xia et al., 2026a) "across the five general-domain QA benchmarks."
- "Both baselines construct their own skills from RAG trajectories using the shared eight-operation interface."
- "Both baselines follow their original skill-learning and deployment procedures within the shared eight-operation RAG interface."
- Shared controls: "All systems use Qwen3-8B, the same Wikipedia index, initial top-3 evidence, tool implementations, context capacity, decoding settings, and limits of four retrievals, six interactions, and 1,024 generated tokens."
- "SkillGen-RAG and SkillRL-RAG use Qwen3-32B for offline skill construction; REMEDY-RAG uses its frozen Qwen3-8B executor for Discover and Verify."
- "Frozen methods access the same 8,000 construction questions; trained methods access the same 25,600-question pool, with each method allocating questions across its own learning stages."
- "Configurations and checkpoints are selected on the shared 1,000-question development set by F1 − 0.1 C."
- "Offline GPU-hours include skill construction and all applicable training and skill-update stages."
- "In this comparison, REMEDY-RAG gains 3.3 macro-F1 points over SkillGen, while REMEDY-RAG+RL gains 4.0 points over SkillRL."
- "Normalized generation-and-retrieval cost is 0.686 versus 0.586 in the frozen comparison and 0.807 versus 0.646 in the trained comparison."

Table 39 as given — **Recent skill-learning methods in the shared RAG environment. F1 and EM are macro-averaged over five benchmarks; C follows Eq. 10. REMEDY-RAG entries reproduce Tables 1 and 10.**

| Method | F1 ↑ | EM ↑ | C ↓ | Offline GPU-h ↓ |
|---|---|---|---|---|
| Frozen executor | | | | |
| SkillGen-RAG | 0.475 | 0.430 | 0.686 | 37.0 |
| REMEDY-RAG | **0.508** | **0.463** | **0.586** | **27.8** |
| Trained executor | | | | |
| SkillRL-RAG | 0.493 | 0.441 | 0.807 | 148.0 |
| REMEDY-RAG+RL | **0.533** | **0.486** | **0.646** | **101.0** |
