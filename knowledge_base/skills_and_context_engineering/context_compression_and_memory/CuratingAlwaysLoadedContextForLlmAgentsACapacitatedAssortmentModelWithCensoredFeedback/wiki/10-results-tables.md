[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Results — Size Sweep and Tables 2–4
**In one sentence:** At N=3200 gross value peaks at b=200 (5.0 Haiku, 23.8 Sonnet) then collapses to near zero for the whole pool, optimal size does not grow with pool size, and per-item compliance falls monotonically with file size.
## Key points
- At the top step b = 1600 → 3200, marginal compliance MC is −0.007 [−0.013, −0.002] for Haiku and −0.037 [−0.052, −0.023] for Sonnet.
- At N = 3200 gross value peaks at b = 200 (5.0 followed instructions for Haiku, 23.8 for Sonnet) and falls to 0.6 [0.0, 1.3] and 4.0 [0.5, 9.5] for the whole pool.
- Without chance correction the top-step MC is 0.029 [0.022, 0.035] for Haiku and −0.013 [−0.028, 0.001] for Sonnet.
- At ρexp = 0.1 the measured optimum is 10, 5, 10 for Haiku and 40, 20, 40 for Sonnet across the three pools: it does not grow with the pool.
- From N = 800 to N = 3200 accretion loss grows from 76.2 to 316.7 for Haiku and 75.9 to 320.4 for Sonnet, a factor 4.2 for each; Sonnet follows ~5× as many instructions before capacity binds and its optimal file is 4× as large.
- Per-item compliance of the b = 40 file's relevant items falls through larger files: at N = 3200 from 0.27 to 0.05 (Haiku) and 0.91 to 0.05 (Sonnet); screened items are followed less often in-file than alone in 23/24 cells (Haiku) and 22/24 (Sonnet), by 0.07–0.66.
- Order matters inside large files: at b = 800 of the largest pool the first fifth is followed about twice as often as the rest (0.05 vs 0.02 Haiku, 0.14 vs 0.06 Sonnet); loaded items of another genre are followed at 0.02–0.05 and replies fall inside the word range in 76% of runs for both models.
---
## Top-step marginal compliance and value peak
**Covers:** Results reported in Tables 2 and 3

Tables 2 and 3 give the cells and Table 4 the measured optima. At the top step, "b = 1600 → 3200, MC is −0.007 [−0.013, −0.002] for Haiku and −0.037 [−0.052, −0.023] for Sonnet."

At N = 3200 "gross value peaks at b = 200, at 5.0 followed instructions for Haiku and 23.8 for Sonnet, and falls to 0.6 [0.0, 1.3] and 4.0 [0.5, 9.5] for the whole pool (Figure 1)." "Without the chance correction the top-step MC is 0.029 [0.022, 0.035] for Haiku and −0.013 [−0.028, 0.001] for Sonnet."

For Sonnet at N = 800 "gross value is 28.4 at b = 400 and 3.7 for the whole pool, a step of −0.46 [−0.56, −0.36]." "Loaded items of another genre are followed at 0.02–0.05." "Replies fall inside the word range in 76% of runs for both models."

## Optima, accretion loss, and value curves
**Covers:** Results reported in Tables 2 and 3

"Over the three pools the optimum at ρexp = 0.1 is 10, 5, 10 for Haiku and 40, 20, 40 for Sonnet: it does not grow with the pool." "From N = 800 to N = 3200 the accretion loss grows from 76.2 to 316.7 for Haiku and from 75.9 to 320.4 for Sonnet, a factor 4.2 for each." "Sonnet follows about five times as many instructions as Haiku before capacity binds, and its optimal file is four times as large."

"The curves are not smooth, because unranked files differ in the difficulty of their items." "Figure 3 shows the value curves at ρexp = 0.1 and Figure 4 the marginal compliance against the load." "Figures 5 and 6 show the value curves at the other prices: the optimum moves left as ρexp rises, and it sits at b = N only for Sonnet at N = 200 and ρexp = 0.05."

Figure 3: "Size sweep: value Rρexp (Sb) at price ρexp = 0.1 against file size b for both models, one panel per pool size N. Points are means over the 60 tasks; bars are ±1.96 Newey–West standard errors over the task sequence. The stars mark the measured optima n⋆ (N)."

Figure 4: "Size sweep: marginal relevant compliance MC(b) against relevant load at N = 3200 for both models, with 95% task-cluster bootstrap bars."

## Monotone dilution, item by item
**Covers:** Results reported in Tables 2 and 3

"Assumption 1 is a statement about each instruction: its compliance does not rise when the file grows." "Files are nested in b within a pool, so every relevant item of Sb is in every larger file, and the per-item labels test the assumption directly." "For each pool we follow the relevant items of the b = 40 file, 12 to 16 per task, through the larger files (Figures 7 and 8)."

"At N = 3200 their compliance falls from 0.27 to 0.05 for Haiku and from 0.91 to 0.05 for Sonnet." "At N = 800 it falls from 0.29 to 0.04 and from 0.47 to 0.07, and at N = 200 from 0.25 to 0.11 and from 0.55 to 0.31." "These are raw rates, with the chance rate of 0.02–0.05 as their floor."

"Order matters inside large files, which the set-level model does not represent: at b = 800 of the largest pool the first fifth of the file is followed about twice as often as the rest by both models (0.05 against 0.02 for Haiku, 0.14 against 0.06 for Sonnet)."

"Against their singleton rates, the screened items are followed less often in a file than alone in 23 of the 24 cells for Haiku and 22 for Sonnet, by 0.07 to 0.66." "In the other three cells, all files of at most 40 items, they are followed as often or more often, by at most 0.14."

## Table 2: Haiku size-sweep cells
**Covers:** Results reported in Tables 2 and 3

"Table 2: Size-sweep cells for Claude Haiku 4.5: gross value R0 (Sb) (followed relevant instructions per task, net of chance), the raw count, the singleton-weighted relevant load ℓ(Sb), and the marginal compliance MC of the step ending at b with its 95% task-cluster bootstrap interval."

| N | b | R0 (Sb) | raw | ℓ(Sb) | MC (step to b) |
|---|---|---|---|---|---|
| 200 | 5 | 0.53 | 0.60 | 1.33 | — |
| 200 | 10 | 1.19 | 1.34 | 1.58 | 2.67 [1.91, 3.88] |
| 200 | 20 | 2.05 | 2.35 | 3.39 | 0.48 [0.37, 0.57] |
| 200 | 40 | 3.18 | 3.89 | 8.69 | 0.21 [0.13, 0.28] |
| 200 | 80 | 5.11 | 6.49 | 14.00 | 0.36 [0.23, 0.50] |
| 200 | 200 | 3.84 | 6.25 | 25.06 | −0.11 [−0.22, −0.01] |
| 800 | 5 | 1.37 | 1.43 | 2.00 | — |
| 800 | 10 | 1.01 | 1.10 | 2.53 | −0.68 [−1.49, −0.14] |
| 800 | 20 | 2.16 | 2.30 | 3.53 | 1.16 [0.92, 1.41] |
| 800 | 40 | 3.33 | 3.62 | 7.03 | 0.33 [0.21, 0.44] |
| 800 | 80 | 3.65 | 4.18 | 13.53 | 0.05 [−0.03, 0.14] |
| 800 | 200 | 3.41 | 4.92 | 32.50 | −0.01 [−0.06, 0.05] |
| 800 | 400 | 4.05 | 7.19 | 62.93 | 0.02 [−0.01, 0.05] |
| 800 | 800 | 2.65 | 7.69 | 98.36 | −0.04 [−0.07, −0.01] |
| 3200 | 5 | 1.55 | 1.57 | 1.56 | — |
| 3200 | 10 | 2.11 | 2.17 | 3.39 | 0.30 [0.21, 0.40] |
| 3200 | 20 | 2.76 | 2.88 | 4.28 | 0.73 [0.33, 1.07] |
| 3200 | 40 | 3.65 | 3.88 | 6.56 | 0.39 [0.22, 0.56] |
| 3200 | 80 | 4.49 | 4.95 | 13.19 | 0.13 [0.03, 0.23] |
| 3200 | 200 | 5.04 | 6.12 | 30.86 | 0.03 [−0.04, 0.10] |
| 3200 | 400 | 4.50 | 6.63 | 59.47 | −0.02 [−0.06, 0.03] |
| 3200 | 800 | 3.24 | 7.51 | 121.98 | −0.02 [−0.04, 0.00] |
| 3200 | 1600 | 1.67 | 10.16 | 240.79 | −0.01 [−0.02, 0.00] |
| 3200 | 3200 | 0.63 | 14.33 | 385.89 | −0.01 [−0.01, 0.00] |

## Table 3: Sonnet size-sweep cells
**Covers:** Results reported in Tables 2 and 3

"Table 3: Size-sweep cells for Claude Sonnet 5.5, as in Table 2."

| N | b | R0 (Sb) | raw | ℓ(Sb) | MC (step to b) |
|---|---|---|---|---|---|
| 200 | 5 | 0.97 | 1.04 | 1.56 | — |
| 200 | 10 | 2.25 | 2.39 | 3.19 | 0.78 [0.67, 0.88] |
| 200 | 20 | 2.27 | 2.56 | 5.28 | 0.01 [−0.09, 0.12] |
| 200 | 40 | 8.07 | 8.74 | 11.28 | 0.97 [0.83, 1.11] |
| 200 | 80 | 10.24 | 11.55 | 19.00 | 0.28 [0.05, 0.51] |
| 200 | 200 | 17.21 | 19.45 | 35.22 | 0.43 [0.25, 0.60] |
| 800 | 5 | 1.02 | 1.08 | 2.28 | — |
| 800 | 10 | 1.29 | 1.39 | 2.78 | 0.53 [−0.09, 1.00] |
| 800 | 20 | 3.71 | 3.87 | 4.42 | 1.48 [1.31, 1.66] |
| 800 | 40 | 5.58 | 5.91 | 10.61 | 0.30 [0.13, 0.47] |
| 800 | 80 | 7.07 | 7.66 | 18.42 | 0.19 [0.02, 0.38] |
| 800 | 200 | 11.18 | 12.85 | 46.44 | 0.15 [0.07, 0.23] |
| 800 | 400 | 28.40 | 31.86 | 93.65 | 0.36 [0.26, 0.48] |
| 800 | 800 | 3.72 | 9.27 | 147.59 | −0.46 [−0.56, −0.36] |
| 3200 | 5 | 1.60 | 1.62 | 1.50 | — |
| 3200 | 10 | 3.31 | 3.38 | 3.89 | 0.71 [0.65, 0.78] |
| 3200 | 20 | 5.05 | 5.17 | 6.00 | 0.82 [0.63, 0.99] |
| 3200 | 40 | 12.72 | 12.95 | 11.03 | 1.53 [1.42, 1.63] |
| 3200 | 80 | 13.48 | 13.96 | 21.92 | 0.07 [−0.15, 0.28] |
| 3200 | 200 | 23.82 | 24.94 | 49.42 | 0.38 [0.20, 0.56] |
| 3200 | 400 | 15.88 | 18.07 | 94.43 | −0.18 [−0.29, −0.06] |
| 3200 | 800 | 15.90 | 20.28 | 186.93 | 0.00 [−0.04, 0.04] |
| 3200 | 1600 | 12.32 | 21.05 | 369.21 | −0.02 [−0.04, 0.00] |
| 3200 | 3200 | 4.01 | 18.09 | 591.98 | −0.04 [−0.05, −0.02] |

## Table 4: Measured optima and accretion loss
**Covers:** Results reported in Tables 2 and 3

"Table 4: Size sweep: measured optimum n⋆ (N) and accretion loss Rρexp (Sn⋆) − Rρexp (SN) with 95% task-cluster bootstrap interval, per model, pool size and price ρexp."

| Model | N | ρexp=0.05 | ρexp=0.1 | ρexp=0.2 | ρexp=0.4 |
|---|---|---|---|---|---|
| Haiku | 200 | 40; 6.9 [5.9, 8.0] | 10; 15.8 [14.6, 16.8] | 5; 34.5 [33.3, 35.5] | 5; 72.3 [71.1, 73.3] |
| Haiku | 800 | 40; 37.5 [36.4, 38.7] | 5; 76.2 [74.9, 77.3] | 5; 153.7 [152.4, 154.8] | 5; 308.7 [307.4, 309.8] |
| Haiku | 3200 | 20; 159.1 [158.4, 159.9] | 10; 316.7 [316.0, 317.4] | 5; 632.2 [631.5, 632.9] | 5; 1263.5 [1262.8, 1264.1] |
| Sonnet | 200 | 200; 0.0 [0.0, 1.3] | 40; 6.0 [3.7, 8.3] | 10; 21.9 [19.3, 24.5] | 5; 59.3 [56.7, 62.0] |
| Sonnet | 800 | 400; 41.9 [37.9, 47.6] | 20; 75.9 [73.1, 78.4] | 5; 152.3 [149.5, 154.6] | 5; 307.3 [304.4, 309.6] |
| Sonnet | 3200 | 200; 166.9 [161.3, 173.0] | 40; 320.4 [315.1, 324.2] | 40; 632.1 [626.7, 635.9] | 5; 1260.2 [1254.7, 1263.7] |
