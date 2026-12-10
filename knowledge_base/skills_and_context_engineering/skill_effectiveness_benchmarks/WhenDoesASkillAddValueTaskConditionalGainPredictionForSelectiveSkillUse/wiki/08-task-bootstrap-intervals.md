> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Task-Bootstrap Intervals for Main Results (Table 5)
**In one sentence:** Task-bootstrap 95% intervals confirm positive success gains almost everywhere except Qwen-Turbo SpreadsheetBench, and decompose the 4.33% selection advantage into 0.61% within-group selection plus 3.72% between-group allocation, with Ridge policy controls and sweep/archive settings fixing the uncertainty accounting.
## Key points
- Table 5 reports 10,000 task resamples with scores and actions fixed: gains are absolute success-rate differences from Always-off, with point estimates in Figure 2 and Table 2.
- The only success-gain interval including zero is Qwen-Turbo SpreadsheetBench at [-0.8, 5.5]; all other 14 stack-benchmark success-gain intervals are entirely positive.
- AUROC intervals are weakest on BigCodeBench (e.g. Qwen-Turbo [0.478, 0.577]) and strongest on ToolQA/MedCalc-Bench (e.g. Qwen-Turbo ToolQA [0.849, 0.907], MedCalc-Bench [0.751, 0.810]).
- Selection value at matched skill-use rate (Figure 6, 5,000 task or whole-family resamples) gives an equal-weight mean absolute advantage over random activation of 4.33%, with all point estimates positive but some intervals including zero.
- Advantage over global matched-rate random activation decomposes exactly (Eq. 21) into within-group selection plus between-group allocation, using recorded groups: skill families (ToolQA, MedCalc-Bench, LogicBench), focal groups (BigCodeBench), task types (SpreadsheetBench).
- Across 15 panels, the equal-weight within-group mean is 0.61% [0.37, 0.93] and between-group mean is 3.72% [3.47, 3.91], summing to 4.33%, from 5,000 within-group task bootstraps preserving group sizes; only ToolQA shows reliable within-group selection (three-agent mean 4.41%, every agent interval excludes zero).
- Single- and dual-Ridge policy controls (Table 6) use identical grouped partitions, shared signed-gain head plus incremental-token head for Dual Ridge, and validation selecting least-token policy with success no lower than Always-on; Dual Ridge adds savings (e.g. Qwen MedCalc-Bench 19.55% save, GLM MedCalc-Bench 62.44% save) with intervals conditioning on fixed test policies.
---
## Table 5: Task-bootstrap intervals for the main results
**Covers:** Section 18 / Table 5 + Figures 6–7 + Sections B.4–B.6

> "Table 5: Task-bootstrap intervals for the main results. Gains are absolute success-rate differences from Always-off. Point estimates appear in Figure 2 and Table 2. Scores and actions are fixed across 10,000 task resamples."

| Stack | Benchmark | AUROC: 95% CI | Success gain (%): 95% CI |
|---|---|---|---|
| Qwen-Turbo | ToolQA | [0.849, 0.907] | [13.9, 18.0] |
| Qwen-Turbo | MedCalc-Bench | [0.751, 0.810] | [24.5, 30.4] |
| Qwen-Turbo | BigCodeBench | [0.478, 0.577] | [1.8, 5.5] |
| Qwen-Turbo | LogicBench | [0.574, 0.667] | [7.2, 12.2] |
| Qwen-Turbo | SpreadsheetBench | [0.478, 0.681] | [-0.8, 5.5] |
| GLM-5.3-Flash | ToolQA | [0.792, 0.875] | [7.5, 10.7] |
| GLM-5.3-Flash | MedCalc-Bench | [0.819, 0.891] | [7.9, 11.9] |
| GLM-5.3-Flash | BigCodeBench | [0.520, 0.616] | [5.9, 9.7] |
| GLM-5.3-Flash | LogicBench | [0.550, 0.634] | [12.0, 17.4] |
| GLM-5.3-Flash | SpreadsheetBench | [0.638, 0.745] | [21.6, 31.1] |
| DeepSeek-V4-Flash | ToolQA | [0.751, 0.811] | [10.8, 14.1] |
| DeepSeek-V4-Flash | MedCalc-Bench | [0.793, 0.852] | [13.8, 17.8] |
| DeepSeek-V4-Flash | BigCodeBench | [0.526, 0.604] | [6.8, 10.1] |
| DeepSeek-V4-Flash | LogicBench | [0.599, 0.693] | [7.1, 11.4] |
| DeepSeek-V4-Flash | SpreadsheetBench | [0.607, 0.721] | [10.2, 16.5] |

> "The gain interval includes zero for Qwen-Turbo SpreadsheetBench. Percentile intervals condition on the fixed scores and actions; they exclude configuration-selection uncertainty."

## Selection value at matched use rate (Figure 6)
> "Figure 6: Selection value at the same expected skill-use rate. Points show the absolute success-rate advantage over random activation. Bars are 95% intervals from 5,000 task or whole-family resamples, keeping actions fixed and recomputing the matching rate. All estimates are positive; some intervals include zero."

- Equal-weight mean: 4.33%; thin bars are task CIs, pale bars are family CIs; x-axis is absolute success-rate advantage (%).

## Within-group vs between-group decomposition (Eq. 21, Figure 7)
> "The advantage over global matched-rate random activation decomposes exactly as" (Eq. 21) into "(ai − p)" total, "(ai − pg(i))" within-group selection, and "(pg(i) − p)" between-group allocation terms.

- Groups follow recorded task structure: skill families for ToolQA, MedCalc-Bench, LogicBench; focal groups for BigCodeBench; task types for SpreadsheetBench; they "need not identify identical skill bundles."
- Figure 7 keeps every main-table action and outcome unchanged: "Across the 15 panels, the equal-weight within-group mean is 0.61% [0.37, 0.93], and the between-group mean is 3.72% [3.47, 3.91], summing to the 4.33% advantage."
- Intervals use "5,000 bootstrap draws of tasks within groups, preserving group sizes and sharing task draws across agents within each benchmark"; matching rates recomputed each draw; conditions on observed groups and fixed actions, excluding predictor refitting and new execution noise.
- "ToolQA provides the strongest evidence for within-group selection: its three-agent mean is 4.41%, and every agent's interval excludes zero. Only five of the 15 within-group point estimates are positive."
- "BigCodeBench ranges from −1.67% to −0.25%; the Qwen-Turbo interval is entirely negative, while the other two include zero. All remaining within-group intervals include zero."
- "The positive aggregate advantage thus combines reliable local selection on ToolQA with substantial allocation value across groups."

## Single- and dual-Ridge policy controls (B.4, Table 6)
> "Table 6: Ridge policy controls on identical fixed test tasks across three agents. Acc. and Save are percentages; saving is relative to Always-on. ∆ is the absolute accuracy difference. Single Ridge uses the same validation search as Dual Ridge with λ = 0."

- Controls use identical grouped train/validation/test partitions with separate outcome ledger each; both share signed-gain head, Dual Ridge adds independent incremental-token head; five-fold grouped CV selects Ridge penalties on training data; validation selects least-token policy with success no lower than Always-on.
- On DeepSeek SpreadsheetBench, matched-rule single and Dual Ridge select identical test actions, so saving comes from shared policy search; Table 6 intervals describe fixed test policies and exclude refitting and policy-selection uncertainty.
- Selected rows: Qwen-Turbo ToolQA (N=286, On Acc. 44.76, Single 43.71/9.09 save, Dual 43.71/11.27 save, ∆ −1.05 [-3.51,+1.40]); MedCalc-Bench (N=220, On 75.91, ∆ −2.27 [-5.07,+0.46]); SpreadsheetBench (N=80, On 18.75, 0.00 save, ∆ +0.00 [+0.00,+0.00]); GLM MedCalc-Bench (N=220, On 87.27, Dual 78.64/62.44 save, ∆ −8.64 [-14.55,-2.70]); GLM LogicBench (∆ −1.32 [-2.83,-0.22]); DeepSeek MedCalc-Bench (N=220, On 90.76, Dual 92.12/10.11 save, ∆ +1.36 [-0.61,+3.67]).
- Both heads include unpenalized intercept, penalties minimize training OOF MSE; Dual Ridge uses g − λc > η with incremental cost in thousands of tokens; 95% intervals use 5,000 task-group bootstraps with policy fixed; Qwen/GLM use canonical outcomes and shared 1,536-d question vectors, DeepSeek uses three-repeat means and archived 1,024-d vectors.

## RQ3 sweep settings and archives (B.5–B.6)
- All Figure 4 sweeps use fixed three-repeat target gains, shared question vectors, same-family support, nonnegative cosine weights, signed-gain aggregation; nested pools averaged over five orderings with k = min(n, 3); pool/neighborhood sweeps stop at 99, 19, 39 supports for ToolQA, MedCalc-Bench, LogicBench, retaining every target at every point.
- Repetition sweep fixes k = 3, samples one to three executions without replacement from each support task's two arms (50 draws when fewer than three retained); three-repeat diagnostic targets distinct from single-execution Qwen/GLM ToolQA and MedCalc headline outcomes.
- Reproduction guide recomputes main predictions, policy metrics, intervals, RQ3 curves from retained outcomes and embeddings; Figure 3 enumerates every threshold-induced policy including zero and both constants; package records hashes, seeds, commands; archived catalog-policy comparisons use separate calibration regime with 3% margin, separate from canonical estimates.
