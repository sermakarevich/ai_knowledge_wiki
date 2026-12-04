[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Dilution and Regret Experiments (Numeric Figure Fragment)
**In one sentence:** The chunk reports the D.2 dilution experiment showing compliance q(n) is nonincreasing with M(500)/500 in [0.067, 0.689] across 24 configurations, and defines the D.3 regret verification of the Theorem 2/Theorem 3 (N/m)L order on 60 exact cells.
## Key points
- Assumption 1 (monotone dilution: compliance with one instruction does not increase as the file grows) is tested via compliance curve q(n) on 24 model configurations with no new model calls.
- Data are IFScale generations (Jaroslawicz et al., 2025): 5,993 reports from 24 configurations with n in {10, ..., 500} keyword instructions and 5 seeds; raw generations stay local (repository has no license, paper is CC BY-NC-SA 4.0) and only aggregates are reported.
- Design re-scores every generation with own labels, drops 52 generations that paste the keyword list, fits M(n) = n q(n), and reports M(500)/500 with capacity-class cutoffs weak K < 100, mid 100–350, strong K > 350.
- Results: compliance at n = 10 is 0.92–1.00 in every configuration, while M(500)/500 lies in [0.067, 0.689] and is below 1 in 24 of 24 configurations, with q(n) nonincreasing for every class.
- Deviations from preregistration: fitted K gives 6 weak / 5 mid / 13 strong versus planned 4 / 8 / 12; slope ratio below 0.1 in 2 of 6 weak configurations; hyperbola AIC-best in 4 of 6 weak and none of the others; llama-4-scout at 0.067 falls just below the planned 0.07 floor.
- D.3 regret experiment is a theorem verification (not an empirical test) running ETC-m on Theorem 3 instances over N in {16, 32, 64, 128, 256}, m in {2, 4, 8, 16}, L in {10, 20, 40} (60 cells) with N identical items, a = 0.02, theta_g(a) = 0.9, p = 0.3, c = 1, kappa = 0.004, B = 10, r1 = 1, noiseless gains, g(x) = 1/(1+x).
- Regret preregistered call: cap-term to lower-bound ratio in [1, 4(Delta_max/Delta)(1 + m(1 + n_B/s)/(2N))] in every cell with N >= 4m, and log-log slope of cap term on N/m of 1.0 +/- 0.1 at each L; observed slope is 1.058 [1.029, 1.088] with R2 = 0.997 and ratio 4.08–5.38 over 51 cells with N >= 4m.
---
## Figure 8 fragment
**Covers:** Figure 8 caption and garbled numeric figure panel (lines 1–18)

> "Figure 8: Monotone dilution, item by item, Claude Sonnet 5.5, as in Figure 7."

The preceding numeric panel contains only axis/file-size fragments ("file size b") without extractable claims.

## D.2 Dilution
**Covers:** Appendix D.2 Purpose through Results, Figure 9, Table 5

Purpose. Verbatim:

> "Assumption 1 says that compliance with one instruction does not increase as the file grows. The dilution experiment measures the compliance curve q(n) of 24 model configurations on a published instruction-density benchmark, with no model calls of our own."

Data. Verbatim:

> "The IFScale generations (Jaroslawicz et al., 2025): 5,993 reports from 24 model configurations with n in {10, . . . , 500} keyword instructions and 5 seeds. The repository has no license and the paper is CC BY-NC-SA 4.0, so the raw generations stay local and only aggregates are reported."

Design. Verbatim:

> "Every generation is re-scored with our labels; 52 generations that paste the keyword list are dropped. Per configuration we fit M (n) = n q(n), the number of followed instructions, and report M (500)/500, the compliance at n = 500. The fitted capacity K of the corrected curve fit sets the class: weak K < 100, mid 100–350, strong K > 350."

Preregistered call. Verbatim:

> "Descriptive only: M (500)/500 is expected between 0.07 and 0.69 in all 24 configurations, with the late/early slope ratio of M (n) below 0.1 in the four weak configurations and the hyperbola g(x) = 1/(1 + x) the AIC-best form only in the weak class."

Deviations. Verbatim:

> "The fitted K places 6 configurations in the weak class, 5 in the mid class and 13 in the strong class; the plan projected 4, 8 and 12. The slope ratio is below 0.1 in 2 of the 6 weak configurations, and the hyperbola is AIC-best in 4 of the 6 weak configurations and in none of the others. One configuration, llama-4-scout, falls just below the planned 0.07 floor at 0.067."

Results. Verbatim:

> "Compliance at n = 10 is 0.92–1.00 in every configuration. M (500)/500 lies in [0.067, 0.689] and is below 1 in 24 of 24 configurations (Table 5): no configuration follows its instructions in proportion to their number at n = 500, and the strongest configuration follows fewer than 0.7 of them. The curve q(n) is nonincreasing for every class (Figure 9). The hyperbola of the logit case fits only the weak configurations; the monotone dilution Assumption 1 needs no particular curve and holds throughout."

Figure 9. Verbatim caption:

> "Figure 9: Dilution: q(n) = M (n)/n against n for the lowest-, median- and highest-K configuration of each class (three left panels), and the 24 late/early slope ratios sorted, with 95% seed-bootstrap bars and the 0.1 reference line (right)."

Named examples in figure panels: weak llama-4-scout (K=34), gpt-4o (K=81), gpt-4.1-nano (K=99); mid qwen3-235b-a22b (K=161), deepseek-r1-0528 (K=229), grok-3-mini-beta (K=329); strong gpt-4.5-preview (K=376), claude-3.7-sonnet (K=613), o3-high-reasoning (K=1607).

Table 5: Dilution — fitted capacity K, class, AIC-best curve form and compliance M(500)/500 at n = 500, per configuration:

| configuration | K | class | best form | M(500)/500 |
|---|---|---|---|---|
| llama-4-scout | 34 | weak | power | 0.067 |
| claude-3.5-haiku | 52 | weak | hyperbola | 0.085 |
| gpt-4o-mini | 61 | weak | hyperbola | 0.104 |
| gpt-4o | 81 | weak | hyperbola | 0.154 |
| llama-4-maverick | 87 | weak | power | 0.096 |
| gpt-4.1-nano | 99 | weak | hyperbola | 0.162 |
| qwen3-235b-a22b | 161 | mid | exponential | 0.209 |
| gpt-4.1-mini | 202 | mid | exponential | 0.272 |
| deepseek-r1-0528 | 229 | mid | exponential | 0.309 |
| gemini-2.5-flash-preview | 281 | mid | exponential | 0.342 |
| grok-3-mini-beta | 329 | mid | exponential | 0.364 |
| gpt-4.5-preview | 376 | strong | exponential | 0.430 |
| claude-opus-4 | 428 | strong | linear | 0.446 |
| claude-sonnet-4 | 504 | strong | linear | 0.429 |
| gpt-4.1 | 526 | strong | linear | 0.489 |
| claude-opus-4 (high reasoning) | 602 | strong | exponential | 0.521 |
| o4-mini | 611 | strong | logistic | 0.344 |
| claude-3.7-sonnet | 613 | strong | linear | 0.527 |
| claude-sonnet-4 (high reasoning) | 648 | strong | logistic | 0.399 |
| o3 | 845 | strong | logistic | 0.516 |
| grok-3-beta | 1012 | strong | linear | 0.619 |
| gemini-2.5-pro-preview | 1274 | strong | linear | 0.666 |
| gemini-2.5-pro-preview (high reasoning) | 1333 | strong | linear | 0.689 |
| o3 (high reasoning) | 1607 | strong | logistic | 0.628 |

## D.3 Regret
**Covers:** Appendix D.3 Purpose, Design, Preregistered call, Deviations start, Results start

Purpose. Verbatim:

> "Theorem 2 bounds the edit-cap term of ETC-m from above and Theorem 3 bounds every policy from below, both of order (N/m)L. The regret experiment runs ETC-m on the instances of Theorem 3 and checks both bounds and the order. It is a verification of the theorems, not an empirical test; no dataset has an edit cap. No data and no model calls."

Design. Verbatim:

> "The instances are those of Theorem 3: N identical items, a = 0.02, theta_g(a) = 0.9, p = 0.3, c = 1, kappa = 0.004, B = 10, r1 = 1, noiseless gains, with g(x) = 1/(1 + x) of Appendix B; S star = {1} and every cell is exact. Grid: N in {16, 32, 64, 128, 256}, m in {2, 4, 8, 16}, L in {10, 20, 40}, 60 cells. ETC-m is Algorithm 1 with the estimator of Appendix C.5, under tied loads theta_i = lambda a_i. Regret is exact wherever the schedule fixes the file, so the only random element is the committed file. The cap term is the regret of the first epoch of every exploration batch plus the transition; the learning term is the later exploration epochs plus the commit phase. n0 = ceil(8 ln(6N T)/pmin) and T = L(2J + ceil((s + n_B)/m)) + 4n0 J are solved as a fixed point. The lower bound is (Delta L/2)(n_m - 1) with n_m = floor(N/m) and Delta = R(S star)."

Preregistered call. Verbatim:

> "The ratio of the cap term to the lower bound lies in [1, 4(Delta_max/Delta)(1 + m(1 + n_B/s)/(2N))] in every cell with N >= 4m, and the log-log slope of the cap term on N/m is 1.0 +/- 0.1 at each L. A ratio below 1 refutes the bound or the simulator; a slope outside the band refutes the order N/m."

Deviations. Verbatim:

> "None. Gains are observed without noise and eta = 1; the pool has no spurious candidates, so epsilon is unused."

Results (as present in this chunk). Verbatim:

> "Both calls pass. Over the 51 cells with N >= 4m the ratio to the lower bound is 4.08–5.38, inside the interval in every cell (Table 6); the cap term is under the upper bound in all 60 cells, and ETC-m committed to S star in every cell. The log-log slope of the cap term on N/m is 1.058 [1.029, 1.088] with R2 = 0.997 at each L, over a span of a factor 192 in the cap term (Figure 2). The ratio does not depend on L and falls toward 4 as N grows, the constant of Theorem 2."
> "The three parameters move the cap term as the bounds predict. More candidates increase the cost, because the policy must test more instructions. A larger edit cap decreases the cost. Longer epochs increase the time that the policy must keep each test batch."

**Covers:** Appendix D.2–D.3; Figure 8 caption, Figure 9, Table 5 dilution results, and D.3 regret design/preregistered call plus opening results; numeric figure fragment per plan 12-0-0-0-0-0-0-40-80-0.
