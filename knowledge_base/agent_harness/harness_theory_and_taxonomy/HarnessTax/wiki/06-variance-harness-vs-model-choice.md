> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Success Rates Vary About One-Ninth as Much Across Harnesses as Across Models
**In one sentence:** Success rates vary about one-ninth as much across harnesses for a fixed model as they do across models in a fixed harness, while cost spread across harnesses is about one-third (0.34–0.38) of the spread across models.
## Key points
- Pooled across SWE-bench Lite, TB2, and TB4, noise-corrected success-rate SD is 1.8% across harnesses versus 15.9% across models (ratio 0.11), and 2.1% versus 16.2% (ratio 0.13) when dropping floor/ceiling comparisons.
- The harness-to-model success-rate variation ratio is smaller on short tasks (SWE-bench Lite and TB2 pooled: 0.04) than on long tasks (TB4: 0.16; TB-Science: 0.13), and dropping comparisons at the floor or ceiling changes it little.
- Cost spread across harnesses is 0.34–0.38 of the spread across models (SD of log cost) on short tasks, long tasks, and the three benchmarks pooled.
- Similarity intervals are wide: the median 90% interval spans ±4.4% on SWE-bench Lite, ±6.1% on TB2, and ±7.9% on TB4, so at a ±5% margin only 9 of 72 comparisons are similar while 61 of 72 are inconclusive — yet median harness tax stays 1.30×–1.41× versus 1.33× at ±10%.
- Under native API formats with no translation (13 similar-success comparisons), median harness tax is 1.32× (range 1.00–2.60×), well above the same-pair null (median 1.08×, 95th percentile 1.26×; scaled to three runs: 1.05× and 1.14×), with 8 of 13 ratios above 1.26× and 10 above 1.14×.
- Pi stays on the cost–success Pareto frontier under task resampling: Pi with Luna, the cheapest pair, is on the frontier in almost every draw, and some other Pi pair is on the frontier in 73% and 72% of draws on SWE-bench Lite and TB2 and in over 99% on TB4 and TB-Science.
- Task-level harness differences on TB2 are 16% larger than run-to-run noise (p = 0.045) but rest on one task, pypi-server — without it the excess is only 0.9% (p = 0.50); on SWE-bench Lite the 29% excess (p = 0.011) rests on scikit-learn13241.
---
## Variation across harnesses vs across models
**Covers:** opening paragraph + Table 15 (noise-corrected SDs, ratios)

> "Success rates vary about one-ninth as much across harnesses for a fixed model as they do across models in a fixed harness (Table 15). This ratio is smaller on short tasks (SWE-bench Lite and TB2, 0.04) than on long tasks (TB4, 0.16), and dropping comparisons at the floor or ceiling changes it little. Model effects span Haiku 4.5 through Fable 5."

> "Cost spread across harnesses is 0.34–0.38 of the spread across models on short tasks, long tasks, and the three benchmarks pooled (SD of log cost)."

Table 15 — noise-corrected SDs with 95% bootstrap intervals; cost in natural-log units (e[0][.]40 = 1.49); ratio = harness SD / model SD; pooled = SWE-bench Lite, TB2, TB4; floor/ceiling drops comparisons where both pairs are below 10% or both above 90%:

| Benchmark | Success SD across harnesses | Success SD across models | Ratio | Cost SD across harnesses | Cost SD across models | Ratio |
|---|---|---|---|---|---|---|
| SWE-bench Lite | 0.0 [0.0, 3.3] | 15.5 [8.4, 21.7] | 0.00 | 0.45 [0.42, 0.49] | 0.97 [0.93, 1.01] | 0.46 |
| TB2 | 0.8 [0.0, 4.9] | 11.7 [6.6, 16.3] | 0.07 | 0.25 [0.19, 0.34] | 0.97 [0.94, 1.02] | 0.26 |
| SWE-bench Lite and TB2 | 0.5 [0.0, 3.6] | 13.7 [9.2, 17.9] | 0.04 | 0.37 [0.34, 0.41] | 0.97 [0.94, 1.00] | 0.38 |
| …off the floor and ceiling | 0.7 [0.0, 3.8] | 13.8 [9.3, 18.1] | 0.05 | 0.37 [0.34, 0.42] | 0.97 [0.94, 1.00] | 0.38 |
| TB4 | 3.0 [0.0, 5.7] | 19.5 [15.9, 23.1] | 0.16 | 0.49 [0.41, 0.58] | 1.44 [1.33, 1.54] | 0.34 |
| …off the floor and ceiling | 3.7 [0.0, 6.8] | 20.4 [16.6, 24.1] | 0.18 | 0.55 [0.45, 0.66] | 1.43 [1.32, 1.53] | 0.38 |
| Pooled | 1.8 [0.0, 3.8] | 15.9 [13.0, 18.7] | 0.11 | 0.40 [0.37, 0.44] | 1.11 [1.07, 1.15] | 0.36 |
| …off the floor and ceiling | 2.1 [0.0, 4.2] | 16.2 [13.3, 19.1] | 0.13 | 0.42 [0.38, 0.47] | 1.10 [1.06, 1.14] | 0.38 |
| TB-Science | 2.8 [0.0, 5.7] | 20.6 [17.2, 23.9] | 0.13 | 0.54 [0.46, 0.60] | 1.34 [1.26, 1.42] | 0.40 |

Scope note from chunk: TB4 cost rows use the 17 of 24 harness comparisons and 59 of 84 model comparisons whose pairs have recorded cost on every task, while the TB-Science cost row uses all comparisons across the 59 of 70 tasks where every pair has recorded cost.

## Sensitivity to Similarity Criteria (B.1.8)
**Covers:** B.1.8 + Tables 11 and 16

> "Success-rate gap intervals are wide across 30 to 63 tasks per benchmark. The median 90% interval used by the two one-sided tests spans ±4.4% on SWE-bench Lite, ±6.1% on TB2, and ±7.9% on TB4."

Success rates are similar within a margin only if this entire interval fits inside it, putting a ±5% margin out of reach for most comparisons. At ±5%, success rates are similar in 9 of 72 comparisons, while 61 of 72 are inconclusive (Table 11). All but one of these 9 sit at the SWE-bench Lite ceiling or the TB4 floor, with the sole exception of Claude Code vs. Codex with Luna on SWE-bench Lite.

Table 11 — two-harness comparisons by outcome ("All three" pools SWE-bench Lite, TB2, TB4; equivalent = similar within stated margin by two one-sided tests; differ and equivalent can overlap; floor/ceiling = both pairs below 10% or both above 90%):

| Outcome | SWE-bench Lite | TB2 | TB4 | All three | TB-Science |
|---|---|---|---|---|---|
| Comparisons | 24 | 24 | 24 | 72 | 18 |
| Success rates differ | 1 | 0 | 1 | 2 | 1 |
| after Holm correction | 0 | 0 | 0 | 0 | 0 |
| Equivalent within ±10% | 15 | 11 | 10 | 36 | 6 |
| Neither different nor equivalent (±10%) | 8 | 13 | 13 | 34 | 11 |
| Equivalent within ±5% | 5 | 0 | 4 | 9 | 3 |
| Neither different nor equivalent (±5%) | 18 | 24 | 19 | 61 | 14 |
| Off floor and ceiling | 18 | 24 | 17 | 59 | 11 |
| …differ | 1 | 0 | 1 | 2 | 1 |
| …equivalent ±10% | 9 | 11 | 3 | 23 | 1 |
| …equivalent ±5% | 1 | 0 | 0 | 1 | 0 |
| Smallest gap found, 80% power (%) | 8 | 10 | 14 | 11 | 13 |
| …after Holm | 11 | 15 | 20 | – | 17 |
| Costs differ | 16 | 16 | 19 | 51 | 12 |
| …after Holm | 16 | 9 | 12 | 37 | 10 |

> "The median harness tax changes little across rules. Under every rule in Table 16 (including ±5% and Holm correction), the median harness tax stays between 1.30× and 1.41×, compared with 1.33× at ±10%."

Counting every comparison without a statistically detectable success-rate gap yields nearly the same median harness tax (1.36× across 70 comparisons), though it admits gaps whose intervals reach 29%.

Table 16 — harness tax under stricter/looser similarity rules (SWE-bench Lite, TB2, TB4; comparisons overall and per benchmark as Lite/TB2/TB4):

| Rule | Comparisons | Largest gap | Harness tax median | Harness tax largest | Cost detectable |
|---|---|---|---|---|---|
| 90% interval within ±10% (main) | 36 (15/11/10) | 4.4 | 1.33× | 5.09× | 25 |
| 90% interval within ±7.5% | 21 (11/4/6) | 2.2 | 1.34× | 4.30× | 16 |
| 90% interval within ±5% | 9 (5/0/4) | 2.2 | 1.34× | 4.30× | 7 |
| 95% interval within ±10% | 27 (12/8/7) | 4.4 | 1.37× | 4.30× | 21 |
| ±10%, after Holm | 15 (9/0/6) | 2.2 | 1.41× | 4.30× | 12 |
| ±10%, off floor and ceiling | 23 (9/11/3) | 4.4 | 1.30× | 5.09× | 15 |
| Gap not statistically detectable | 70 (23/24/23) | 14.3 | 1.36× | 6.10× | 49 |
| Every comparison with costs | 72 (24/24/24) | 17.5 | 1.37× | 6.10× | 51 |

## Harness Tax Under Native API Formats (B.1.9)
**Covers:** B.1.9 + Table 17

> "The harness tax persists, though smaller, when both harnesses call the model in its provider's native API format with no translation between formats."

Table 17 lists all 26 such comparisons: seven each on SWE-bench Lite, TB2, and TB4, plus five on TB-Science (Claude Code vs. Pi with Claude models, and Codex vs. Pi with GPT-5.6; no Kimi K3 comparison qualifies). Across the 13 comparisons with similar success rates, the harness tax has a median of 1.32× (range 1.00–2.60×), compared with 1.30× across the 12 comparisons on SWE-bench Lite, TB2, and TB4 reported in Section 4. Both harnesses also share the same access method (API gateway or subscription login; Table 40) in all 13 comparisons.

Native-format cost ratios (more expensive / cheaper mean cost per run; success = more expensive / cheaper success rates; equivalent = similar within ±10%):

| Benchmark | Model | More expensive / cheaper | Success (%) | Equivalent | Cost ratio [95%] |
|---|---|---|---|---|---|
| SWE-bench Lite | Fable 5 | Claude Code / Pi | 97.8 / 96.7 | yes | 2.00× [1.76, 2.33] |
| SWE-bench Lite | Opus 5.5 | Claude Code / Pi | 94.4 / 94.4 | yes | 1.63× [1.48, 1.84] |
| SWE-bench Lite | Opus 4.8 | Claude Code / Pi | 86.7 / 82.2 | yes | 2.06× [1.53, 3.05] |
| SWE-bench Lite | Sonnet 4.6 | Pi / Claude Code | 64.4 / 66.7 | yes | 1.02× [0.85, 1.16] |
| SWE-bench Lite | Haiku 4.5 | Claude Code / Pi | 52.2 / 60.0 | no | 1.14× [0.94, 1.36] |
| SWE-bench Lite | Sol | Codex / Pi | 73.3 / 74.4 | yes | 1.27× [1.16, 1.41] |
| SWE-bench Lite | Luna | Codex / Pi | 55.6 / 53.3 | yes | 1.18× [1.05, 1.31] |
| TB2 | Fable 5 | Claude Code / Pi | 75.6 / 71.1 | no | 1.63× [1.22, 2.19] |
| TB2 | Opus 5.5 | Claude Code / Pi | 78.9 / 78.9 | yes | 1.32× [1.21, 1.48] |
| TB2 | Opus 4.8 | Claude Code / Pi | 68.9 / 72.2 | no | 1.33× [1.07, 1.88] |
| TB2 | Sonnet 4.6 | Claude Code / Pi | 62.2 / 65.6 | yes | 1.20× [1.03, 1.44] |
| TB2 | Haiku 4.5 | Claude Code / Pi | 41.1 / 47.8 | no | 1.14× [0.96, 1.39] |
| TB2 | Sol | Codex / Pi | 78.9 / 83.3 | no | 1.76× [1.45, 2.17] |
| TB2 | Luna | Codex / Pi | 72.2 / 76.7 | no | 1.39× [1.07, 1.99] |
| TB4 | Fable 5 | Claude Code / Pi | 28.6 / 33.3 | no | 2.14× [1.38, 3.43] |
| TB4 | Opus 5.5 | Pi / Claude Code | 57.1 / 57.1 | yes | 1.00× [0.80, 1.25] |
| TB4 | Opus 4.8 | Claude Code / Pi | 20.6 / 11.1 | no | 1.31× [1.01, 1.77] |
| TB4 | Sonnet 4.6 | Pi / Claude Code | 3.2 / 3.2 | yes | 1.72× [1.06, 2.72] |
| TB4 | Haiku 4.5 | Pi / Claude Code | 0.0 / 0.0 | yes | 1.07× [0.85, 1.36] |
| TB4 | Sol | Codex / Pi | 38.1 / 41.3 | no | 1.58× [1.24, 1.95] |
| TB4 | Luna | Codex / Pi | 9.5 / 7.9 | yes | 1.55× [1.18, 1.97] |
| TB-Science | Fable 5 | Claude Code / Pi | 14.3 / 25.7 | no | 1.04× [0.87, 1.25] |
| TB-Science | Opus 5.5 | Claude Code / Pi | 64.3 / 54.3 | no | 1.03× [0.84, 1.28] |
| TB-Science | Opus 4.8 | Pi / Claude Code | 10.0 / 5.7 | no | 1.44× [1.11, 1.84] |
| TB-Science | Sol | Codex / Pi | 17.1 / 20.0 | no | 2.43× [1.65, 3.41] |
| TB-Science | Luna | Codex / Pi | 4.3 / 4.3 | yes | 2.60× [1.83, 3.53] |

Null comparison: because the harness tax divides the higher mean cost by the lower, it is at least 1 even between two sets of runs from the same pair. The same-pair null across the 144 same-pair splits of SWE-bench Lite and TB2 pairs with complete costs (Appendix G.3) has a median of 1.08× and a 95th percentile of 1.26×. Each half of a split averages one run per task, matching TB4 and TB-Science comparisons. For the eight SWE-bench Lite and TB2 comparisons averaging three runs per task, scaling the null by √3 (dividing log ratios by 3) yields a median of 1.05× and a 95th percentile of 1.14×. Eight of the 13 harness-tax ratios exceed 1.26× and ten exceed 1.14×. In 100,000 resamples of 13 ratios from the unscaled null, the median never reaches 1.32× (a descriptive check rather than a calibrated p-value).

## Pareto Frontier Stability Under Task Resampling (B.1.10)
**Covers:** B.1.10 + Table 18 (10,000 bootstrap draws)

> "Pi stays on the cost–success Pareto frontier when tasks are resampled with replacement. We redraw the tasks 10,000 times (sharing each draw across every pair on a benchmark), recompute each pair's success rate and mean cost per run, and record whether the pair lies on the frontier (Table 18)."

Pi with Luna, the cheapest pair, lies on the frontier in almost every draw (>99% on SWE-bench Lite, TB2, TB4; 100% on TB-Science). Some Pi pair other than Pi with Luna lies on the frontier in 73% and 72% of draws on SWE-bench Lite and TB2, and in over 99% of draws on TB4 and TB-Science.

Selected Table 18 values (% of 10,000 draws; bold = on the observed frontier in Figure 2):

- Fable 5: SWE-bench Lite Claude Code 33, Codex 38, Pi 34; TB-Science all 0.
- Opus 5.5: SWE-bench Lite Codex 92, Pi 57; TB2 Codex 87, Pi 46; TB4 Claude Code 74, Codex 54, Pi 72; TB-Science Claude Code 97, Pi 62.
- Sol: TB4 Pi >99; TB-Science Codex 18, Pi >99.
- Luna: SWE-bench Lite Codex 78, Pi >99; TB2 Pi >99; TB4 Claude Code 63, Codex 56, Pi >99; TB-Science Pi 100.
- Any non-Luna pair on frontier: SWE-bench Lite — Claude Code 33, Codex 95, Pi 73; TB2 — Claude Code 1, Codex 87, Pi 72; TB4 — Claude Code 76, Codex 66, Pi >99; TB-Science — Claude Code 97, Codex 40, Pi >99.
- Mean pairs on frontier: SWE-bench Lite 0.6/2.1/1.9; TB2 0.2/1.0/1.7; TB4 1.5/1.4/2.8; TB-Science 1.2/0.8/2.6 (grouped by harness as in chunk).

## Comparison with Published Leaderboard Scores (B.1.11)
**Covers:** B.1.11 + Table 19 (as present in chunk)

Our success rates agree with the TB-Science leaderboard and are mostly below the TB4 leaderboard (Table 19). On TB-Science, every leaderboard value lies inside our 95% interval for the same pair (Table 6). On TB4, our score in the leaderboard's harness is lower for four of our five listed models (all except Sol), though our 95% interval excludes the leaderboard value only for Fable 5.

Confounds noted in chunk: refusals by Opus 5.5 end 9 of its 63 runs in Claude Code, 7 in Codex, and 8 in Pi, and the verifier fails all 24 of these runs; in 3 more Codex runs, Codex retries a refused request and the run passes (Appendix G.1). The leaderboard does not state how it scores refusals. TB2 runs use TB2.0 while TB2.1 changed 28 of 89 tasks, 11 in the sample; on those 11 tasks pairs succeed in 47.1% of runs versus 82.7% on the other 19. The two models with published TB2.0 results in Claude Code succeed more often in these runs: Sonnet 4.6 62.2% vs. 51.9%, Haiku 4.5 41.1% vs. 27.5%. SWE-bench Lite has no published result for any of the models. Provider launch posts are not compared because they report each model's best configuration (e.g., Opus 5.5 at best effort with fallback models).

## Task-Level Success Differences Across Harnesses (B.1.12)
**Covers:** B.1.12

With the same model, harnesses pass partly different tasks on TB2, and one task, pypi-server, accounts for most of these differences. Task-by-task differences between harnesses are 16% larger than run-to-run noise would produce (p = 0.045; Appendix G.3). In 8 cases, a model passes a task across all three runs in one harness and in none in another, compared with about 3.2 expected from noise (Table 20). Without pypi-server, the differences exceed noise by only 0.9% (p = 0.50).

Results by benchmark: on SWE-bench Lite, the excess of 29% (p = 0.011) rests on one task — without scikit-learn13241, it falls to 17.5% (p = 0.089). The test can overstate task differences there: splitting one pair's own three runs into two groups, one of three splits shows a 19% excess (p = 0.003). TB4 and TB-Science have one run per task and pair, so the test does not apply.

Robustness on TB2: the excess remains statistically detectable on the 19 tasks TB2.1 left unchanged (35%, p = 0.005) and when Haiku 4.5, Kimi K3, or Opus 5.5 is left out (p = 0.013–0.039). It is not statistically detectable without runs that ended at the turn cap (14%, p = 0.053), when Fable 5, Opus 4.8, Sonnet 4.6, Sol, or Luna is left out (p = 0.050–0.34), when each model runs only in the two harnesses using the model's native API format (20%, p = 0.11), or for Opus 5.5 alone.

Single-harness control check: unmodified or nearly unmodified Codex evaluates GPT-5.6 Sol and Luna on the same 30 TB2 tasks across four sets of runs — the Section 4 set (the only set with web search, in 171 of 180 runs), the output cap's paired control, and the preview — as given in the chunk's truncated control description.

## End-to-end comparison counts and detectable gaps
**Covers:** Tables 10, 12, 13, 14 (supporting context in this chunk)

Table 10 — two-harness tests per benchmark (differ / after Holm = statistically detectable gaps before/after Holm within benchmark; equivalent = similar within ±10%; smallest gap found = normal-approximation gap detected at 80% power; ratio = pricier / cheaper mean cost per run):

| Benchmark | Comparisons | Differ / after Holm | Equivalent | Smallest gap found | Costs differ (ratio median, range) |
|---|---|---|---|---|---|
| SWE-bench Lite | 24 | 1 / 0 | 15 | 7.9% | 16/16, 1.44 (1.0–5.1) |
| TB2 | 24 | 0 / 0 | 11 | 10.4% | 16/9, 1.33 (1.1–2.6) |
| TB4 | 24 | 1 / 0 | 10 | 14.2% | 19/12, 1.52 (1.0–6.1) |
| TB-Science | 18 | 1 / 0 | 6 | 12.5% | 12/10, 1.41 (1.0–7.9) |

Table 12 — every statistically detectable harness gap for the same model (gap = higher minus lower; p = exact sign-flip, Holm-adjusted within benchmark), plus Opus 5.5 TB-Science comparisons:

| Benchmark | Model | Harnesses | Success rates (%) | Gap [95%] | p after Holm |
|---|---|---|---|---|---|
| SWE-bench Lite | Opus 4.8 | Codex vs. Pi | 88.9 vs. 82.2 | +6.7 [+2.2, +12.2] | 0.75 |
| TB4 | Opus 4.8 | Codex vs. Pi | 28.6 vs. 11.1 | +17.5 [+7.9, +28.6] | 0.08 |
| TB-Science | Opus 5.5 | Claude Code vs. Codex | 64.3 vs. 60.0 | +4.3 [−8.6, +17.1] | 1.00, not detectable |
| TB-Science | Opus 5.5 | Claude Code vs. Pi | 64.3 vs. 54.3 | +10.0 [−1.4, +21.4] | 1.00, not detectable |
| TB-Science | Opus 5.5 | Codex vs. Pi | 60.0 vs. 54.3 | +5.7 [−4.3, +15.7] | 1.00, not detectable |
| TB-Science | Sol | Claude Code vs. Codex | 30.0 vs. 17.1 | +12.9 [+2.9, +22.9] | 0.40 |

Table 14 (pooled tests, Pi minus other harness averaged over models; cost = geometric-mean ratio): no pooled success test is significant after Holm (p after Holm = 0.685–1.000; e.g., TB4 Pi−Codex −3.4 [−6.9, +0.2], p = 0.086; TB2 Pi−Claude Code +2.4 [−0.7, +5.8], p = 0.217), while pooled cost ratios favor Pi everywhere except Claude Code vs. Codex (e.g., SWE-bench Lite Claude Code/Pi 1.97 [1.84, 2.15]; TB4 Codex/Pi 1.28 [1.16, 1.41]; all Pi cost contrasts p < 0.001 after Holm).
