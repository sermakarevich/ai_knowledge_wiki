> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Balancing coverage and noise for fixed δ, and evaluating frozen and cross-fitted policies
**In one sentence:** For fixed δ, balancing the (k/n)^{1/ν} coverage term against the (kr)^{-1/2} noise term gives an order (nr)^{-1/(ν+2)} error radius when the optimizing k is feasible, while frozen and leave-one-task-out policy values are unbiased under action–outcome independence and the appendix fixes the k = 6 empirical protocol with exact inventory and baseline numbers.
## Key points
- For fixed δ, balancing (k/n)^{1/ν} and (kr)^{-1/2} gives order (nr)^{-1/(ν+2)} for the coverage and noise terms in the error radius when the optimizing k is feasible, with representation error remaining.
- The rate requires source mass near target tasks as in Equation (18) and does not follow from a within-inventory audit alone.
- Proposition 8 (Frozen finite-panel value, Eq. 20) states the estimator V̂(π̂) = (1/m) Σ [π̂(tj)Yj1 + (1 − π̂(tj))Yj0] is unbiased for mean success on the fixed target inventory when the policy is fixed independently of execution outcomes, with no smoothness or coverage assumptions.
- Leave-one-task-out evaluation gives the marginal identity E[ajYj1 + (1 − aj)Yj0 | t1:m] = E[aj | t1:m]μ1(tj) + (1 − E[aj | t1:m])μ0(tj) when aj is fitted from other tasks only; configuration selection still requires separate validation.
- Main inventories each contain 4,825 evaluable tasks: Qwen-Turbo and GLM-5.3-Flash each have 12,690 condition records, DeepSeek has 28,950 condition records over the same 4,825 tasks, all using shared 1,536-dimensional question vectors for the main analysis.
- Main results use same-family, cosine-weighted k = 6 neighbors with the zero-threshold signed-gain rule; keeping the same protocol with k = 3 yields 61.83% mean success, 4.63% matched-rate advantage, and 26.87% execution-token savings versus 63.12%, 4.33%, and 20.83% for k = 6, averaged with all 15 panels weighted equally.
- SKILL DELTA beats the self-judge baseline in balanced accuracy on 14 of 15 agent–benchmark cells (exception: DeepSeek BigCodeBench −0.03% [−3.36, 3.21]), with the largest gains on ToolQA and MedCalc-Bench (e.g. Qwen-Turbo ToolQA +30.41% [27.99, 32.75]).
---
## Rate balance for fixed δ
**Covers:** end of theory appendix before A.6.

> "For fixed δ, balancing (k/n)1/ν and (kr)−1/2 gives order (nr)−1/(ν+2) for the coverage and noise terms in the error radius when the optimizing k is feasible. Representation error remains. The rate requires source mass near target tasks as in Equation (18); it does not follow from a within-inventory audit alone."

## A.6 Evaluating frozen and cross-fitted policies
**Covers:** Section A.6, Proposition 8 / Eq. (20), leave-one-task-out paragraph.

> "Action–outcome independence gives an unbiased estimate of policy success on a fixed set of target tasks. This calculation uses no smoothness or coverage assumptions."

Proposition 8 (Frozen finite-panel value): condition on target tasks t1, …, tm and on a policy π̂ fixed independently of their execution outcomes. Then:

V̂(π̂) = (1/m) Σ_{j=1}^{m} π̂(tj)Yj1 + (1 − π̂(tj))Yj0  (20)

is unbiased for the policy's mean success on that finite target inventory. Here Yja is the observed success, or its repeat mean, in condition a. The analogous estimator for tokens in the selected condition is unbiased under the same independence condition and integrable token costs.

Proof sketch given in chunk: conditioning on tasks and frozen actions aj = π̂(tj), independence gives E[Yja | t1:m, a1:m] = μa(tj) for a ∈ {0, 1}; substituting into Eq. (20) and applying linearity proves the claim, and the same argument applies to any integrable condition-specific cost.

Leave-one-task-out evaluation:

- Full predictor configuration is fixed independently of evaluation outcomes, and task executions are independent conditional on task identities.
- An action aj fitted using only other tasks' outcomes is then independent of (Yj0, Yj1), giving the marginal identity E[aj Yj1 + (1 − aj)Yj0 | t1:m] = E[aj | t1:m]μ1(tj) + (1 − E[aj | t1:m])μ0(tj).
- Summing gives the expected value of the fitted rules; because actions share training outcomes, this marginal identity differs from conditioning on the entire action vector in Theorem 8.
- Configuration selection still requires separate validation.
- Fixed-prediction bootstrap summaries measure resampling variability of the fitted results; full-procedure uncertainty also includes refitting and configuration selection.

## B Empirical protocols and supplementary results
**Covers:** Section B intro.

- "The main results use within-inventory, leave-one-task-out k = 6 prediction."
- "RQ3 varies the evidence against fixed three-repeat targets; Ridge uses grouped train/validation/test splits."
- "The prospective panels in Section D retain their historical frozen configurations."

## B.1 Execution records and evaluation inventory
**Covers:** Section B.1.

- Each agent has separate outcome and token ledgers.
- Transport failures and incomplete attempts are excluded; completed empty outputs remain failures under the benchmark policy.
- Retained evidence comprises paired responses, predictions, embeddings, evaluator outputs, protocol manifests, and integrity hashes.
- Qwen-Turbo and GLM-5.3-Flash main inventories each contain 4,825 evaluable tasks and 12,690 condition records.
- They share 1,536-dimensional question vectors and the offline gate definition, with stack-specific execution limits recorded separately, including GLM's ToolQA step cap and low-effort LogicBench budget.
- DeepSeek contributes 28,950 condition records over the same 4,825 tasks and uses the shared 1,536-dimensional vectors for the main analysis.
- Its separate Ridge controls retain their archived 1,024-dimensional Qwen3-Embedding-0.6B vectors.
- Its SpreadsheetBench evaluation retains original and corrected flags for 18 corrected records and excludes task 42930 because its test case is absent.
- Task–skill incidence and bundle definitions appear in Section C.

## B.2 Prediction and baseline controls
**Covers:** Section B.2, Tables 3–4.

Score support and thresholds:

- All main results use same-family, cosine-weighted k = 6 neighbors and the zero-threshold signed-gain rule.
- Negative cosine weights are clipped to zero; if all selected weights vanish, the neighbors receive equal weights.
- Empty support yields score zero and Skip skill.
- Each target is excluded from its support.
- The with-skill-only and paired scores share exactly the same neighbors and weights, averaging skill-enabled outcomes or paired gains, respectively.
- Repetition counts are specified in Section 4.

Configuration provenance:

- "The common k = 6 rule harmonizes the earlier benchmark-specific analyses retrospectively, after trajectory collection."
- "Leave-one-task-out exclusion prevents direct use of a target's outcomes for its score; configuration selection is outside this evaluation."
- Keeping the same protocol with k = 3 yields 61.83% mean success, a 4.63% matched-rate advantage, and 26.87% execution-token savings; k = 6 yields 63.12%, 4.33%, and 20.83%, respectively.
- These averages weight all 15 panels equally.
- "Both rules have positive matched-rate point estimates throughout: k = 6 has higher mean success, whereas k = 3 saves more tokens."

Table 3 — No-history baseline controls (BA gain is absolute balanced-accuracy advantage of SKILL DELTA over self-judge):

| Benchmark | Success (%) | Saved tokens (%) | Use (%) | Router tokens/task | BA gain (%) [95% CI] |
|---|---|---|---|---|---|
| Qwen-Turbo ToolQA | 36.99 | 3.07 | 94.2 | 1164 | +30.41 [27.99, 32.75] |
| Qwen-Turbo MedCalc-Bench | 60.00 | 25.31 | 98.1 | 1583 | +19.65 [17.11, 22.21] |
| Qwen-Turbo BigCodeBench | 50.18 | 46.76 | 99.5 | 4976 | +1.77 [-2.49, 6.09] |
| Qwen-Turbo LogicBench | 83.03 | 35.69 | 98.3 | 1314 | +8.55 [4.78, 12.27] |
| Qwen-Turbo SpreadsheetBench | 18.30 | 35.53 | 93.7 | 2955 | +8.01 [-2.35, 18.68] |
| GLM-5.3-Flash ToolQA | 40.84 | 11.17 | 99.4 | 1322 | +29.86 [26.69, 32.87] |
| GLM-5.3-Flash MedCalc-Bench | 83.55 | 37.92 | 99.8 | 1691 | +27.19 [23.76, 30.48] |
| GLM-5.3-Flash BigCodeBench | 61.71 | 25.99 | 98.9 | 5231 | +6.63 [2.60, 10.55] |
| GLM-5.3-Flash LogicBench | 74.25 | 21.49 | 96.3 | 2224 | +6.60 [3.14, 10.01] |
| GLM-5.3-Flash SpreadsheetBench | 57.89 | 16.51 | 91.2 | 3264 | +16.19 [11.23, 21.07] |
| DeepSeek-V4-Flash ToolQA | 30.96 | -0.66 | 96.4 | 1396 | +21.54 [19.11, 23.99] |
| DeepSeek-V4-Flash MedCalc-Bench | 81.48 | 10.80 | 97.8 | 1680 | +26.75 [24.08, 29.40] |
| DeepSeek-V4-Flash BigCodeBench | 59.54 | 39.02 | 96.0 | 5514 | -0.03 [-3.36, 3.21] |
| DeepSeek-V4-Flash LogicBench | 80.61 | 24.88 | 91.3 | 1821 | +11.50 [7.02, 15.95] |
| DeepSeek-V4-Flash SpreadsheetBench | 51.38 | 20.43 | 44.4 | 3346 | +13.49 [6.57, 20.36] |

Notes from chunk: the relevance gate uses task–skill TF–IDF cosine and an inventory-median threshold; DeepSeek retains its published relevance scores; BA intervals use 10,000 paired task resamples with decisions fixed; self-judge success and total token costs appear in Table 2.

Table 4 — Paired-evidence estimator controls on the complete Qwen-Turbo inventories:

| Benchmark | Estimator | AUROC | Success (%) | Tokens saved (%) |
|---|---|---|---|---|
| ToolQA | SKILL DELTA | 0.879 | 44.55 | 10.37 |
| ToolQA | TF–IDF kNN | 0.877 | 44.27 | 10.28 |
| ToolQA | Family mean | 0.786 | 45.38 | 7.55 |
| MedCalc-Bench | SKILL DELTA | 0.781 | 70.64 | 14.82 |
| MedCalc-Bench | TF–IDF kNN | 0.789 | 70.55 | 13.33 |
| MedCalc-Bench | Family mean | 0.785 | 71.55 | 7.71 |
| BigCodeBench | SKILL DELTA | 0.527 | 47.36 | 49.41 |
| BigCodeBench | TF–IDF kNN | 0.582 | 48.94 | 48.11 |
| BigCodeBench | Family mean | 0.474 | 49.56 | 19.25 |
| LogicBench | SKILL DELTA | 0.621 | 85.22 | 29.05 |
| LogicBench | TF–IDF kNN | 0.546 | 85.09 | 27.67 |
| LogicBench | Family mean | 0.622 | 87.46 | 16.02 |
| SpreadsheetBench | SKILL DELTA | 0.580 | 17.79 | 36.16 |
| SpreadsheetBench | TF–IDF kNN | 0.582 | 17.04 | 40.33 |
| SpreadsheetBench | Family mean | 0.322 | 19.80 | 0.00 |

Notes from chunk: all methods use the same paired cells and zero threshold; TF–IDF kNN replaces the representation while retaining same-family, nonnegative-cosine k = 6 aggregation, with word unigram/bigram vocabulary using only inventory text; family mean averages all other tasks in the group; savings are relative to Always-on. Table 3 collects outcome-free relevance and self-judge diagnostics; Table 4 compares estimators given the same paired history on Qwen-Turbo.

## B.3 Policy value and uncertainty
**Covers:** Section B.3 header paragraph.

- "Table 5 reports uncertainty for the main metrics; Figure 6 compares matched-rate selection value across agents and benchmarks."
- "Predictions and actions are held fixed during resampling; Section A.6 distinguishes this analysis from uncertainty for the full fitting procedure."

**Covers:** Rate-balance paragraph + Sections A.6, B–B.3 (Tables 3–4, Eq. 20) of chunk 07-for-fixed-balancing-k-n-1-and.
