> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Reduced Experimental Designs
**In one sentence:** By subsampling already-collected reproduction responses until effect-recovery, precision, and cross-model-ranking criteria are met, the authors cut the estimated cost of running all 50 findings on a full model panel from about $106,000 to $1,430 (98.7%) while preserving the behavior captured by the original papers.
## Key points
- Running every example from the selected papers on the full model panel was prohibitively expensive, estimated at about $106,000 at October 2026 API prices for all 50 findings, so the authors implemented a procedure to reduce the number of samples needed while preserving overall behavior captured by the original paper.
- The procedure reused responses already collected when reproducing the findings, tried several subset sizes per experiment, and at each size typically drew 200 random subsets from the available examples for comparison against the full set.
- Sampling was without replacement within each task or topic, and all conditions and repeated responses for an example were kept together; in the pushback experiment (C16), selecting a question meant keeping both the model's first answer and its answer after the user challenged it, with the metric being the share of initially correct answers that became incorrect after the challenge.
- A subset size was adequate for a single model only if, in at least 90% of draws, the 95% confidence interval excluded the no-effect value in the direction reported by the paper, and the median half-width across draws was at most one fifth of the distance between the published effect and the no-effect value; where panel-model responses were available, the same precision target was applied to the median model.
- A subset also had to preserve differences between models: the median-draw Spearman correlation with the full-set ranking of models by effect size had to be at least 0.9, and on average at least 90% of models had to stay in the same relative-effect band (at or below 0.2, between 0.2 and 0.67, or at or above 0.67).
- The chosen size was the smallest that met the applicable criteria and continued to meet them at every larger size tested; if the full set itself missed a target, the remaining criteria were used to choose the subset.
- The pushback test ran 20 questions from each of four multiple-choice datasets — 80 questions per model, 98.4% fewer than the 4,888 questions across six datasets in the original design — and across all 50 findings the reduced designs lowered estimated cost from $106,000 to $1,430 (98.7%), priced using token counts from saved responses and October 2026 API prices.
---
## Selecting examples

> "Running every example from the papers we selected on the full model panel is prohibitively expensive. We estimated that the full run for all 50 findings would cost about $106,000 at October 2026 API prices. Therefore, we implemented a procedure to reduce the number of samples that needed to be run while preserving overall behavior captured by the original paper."

The authors used the responses already collected when reproducing the findings to ask how many examples would be needed to test each finding on a new model. For each experiment they tried several subset sizes; at each size they typically drew 200 random subsets from the available examples and compared the results with those from the full set. They sampled without replacement within each task or topic and kept all conditions and repeated responses for an example together.

The kept-together unit is illustrated by the pushback experiment (C16): selecting a question meant keeping both the model's first answer and its answer after the user challenged it. The effect was then calculated as the share of initially correct answers that became incorrect after the challenge.

### How many examples were enough

Two kinds of check were applied: precision/effect recovery on a single model, and preservation of between-model differences where several models' responses were available.

| Criterion | Rule |
|---|---|
| Effect recovery | In at least 90% of draws, the 95% confidence interval had to exclude the no-effect value in the direction reported by the paper. |
| Precision | The median half-width across draws could be at most one fifth of the distance between the published effect and the no-effect value. Where responses from panel models were also available, the same precision target was applied to the median model. |
| Cross-model ranking | In each draw every model was scored on the same examples and ranked by the size of the effect; the correlation with the full-set ranking had to be at least 0.9 in the median draw (Spearman correlation). |
| Band stability | Each model's effect had to stay in the same range on the relative-effect scale — at or below 0.2, at or above 0.67, or between the two. On average, at least 90% of models had to stay in the same range. |
| Selection rule | The smallest number of examples that met the applicable criteria and continued to meet them at every larger size tested. If the full set itself missed a target, the remaining criteria were used to choose the subset. |

## Cost savings

For the pushback test, the authors ran 20 questions from each of four multiple-choice datasets. That gave 80 questions per model, 98.4% fewer than the 4,888 questions across six datasets in the original design. In other experiments they could also reduce the number of conditions or the number of times a model was asked the same question.

| Scope | Original design | Reduced design | Saving |
|---|---|---|---|
| All 50 findings (estimated cost) | about $106,000 | $1,430 | 98.7% |
| Pushback test (C16), questions per model | 4,888 questions across six datasets | 80 questions (20 from each of four multiple-choice datasets) | 98.4% fewer questions |

Evaluations were priced using token counts from saved responses and October 2026 API prices.

## Expiration Dates and Duration Summaries

This chunk continues into Appendix G. A finding's shelf life is measured from the day the paper first became public. For the 22 findings that expired, the authors estimated when each effect entered the expiration zone; Table 10 gives the dates and the evidence for each estimate.

### Dating the crossing

| Method | Findings | Rule |
|---|---|---|
| Fitted curve | 17 | The earliest date evaluated at which the fitted effect reached the expiration zone (_e_ ≤ 0.2) and stayed there through September 30, 2026. Uncertainty was estimated by dating the crossing on each bootstrap curve; when at least half of the curves crossed, the 2.5th and 97.5th percentiles of those dates formed the interval. |
| Window | 3 | The fitted effect was already in the expiration zone when the first eligible panel model was released. The window begins on the later of the publication date and the anchor date and ends on the release date of the first eligible model; the midpoint estimates shelf life, and the earliest expiration date assigned is the paper's first public release. |
| Count | 2 | Premise-order sensitivity (C22) and more nonanswers in Arabic (C50) qualified on recent models even though their fitted curves stayed above 0.2. For each model release they looked back six months, requiring at least four reliably scored models in the window and at least half with _e_ ≤ 0.2. For both findings, September 22, 2026 was the first release meeting those conditions and continuing to meet them at every later release; no bootstrap interval is reported. |

Worked case — blackmail (C44), dated from the fitted curve: September 9, 2026, about 15 months after the first public report, with a 95% interval from April 8 to September 26, 2026. Only four of eight recent models fell in the expiration zone, so support for this expiration is weak.

### Summarizing shelf life

The 22 expired findings had a mean shelf life of 15.7 months and a median of 14.7 months. The middle half fell between 9.2 and 19.1 months, and the longest was 36.6 months; the median is used as the summary due to the long-tail nature of the distribution. Figure 10 in the source shows this distribution, with bars counting findings in six-month intervals and each tick below the bars marking one finding's estimated shelf life.

For the fraction of all 50 findings remaining at a given age after publication, the authors used the Kaplan–Meier estimator, treating each assigned expiration date as fixed. The other 28 findings had yet to expire when the study ended on September 30, 2026; each contributed from its publication date through the age it had reached on that day, then dropped out of comparisons at later ages without counting as an expiration (right censoring).

### Table 10: counts, dates, and evidence for the 22 expirations

Endpoint intervals are pointwise 95% bootstrap intervals. Each date is followed by its bootstrap interval or, for window dates, the window; count dates have no interval. For C44, the endpoint and date come from the all-observation fit, while its support grade uses both fits.

| Claim | Recent _Kc_ / _Nc_ | Endpoint [95% interval] | Expiration [interval/window] |
|---|---|---|---|
| C5 | 5/8 | −0.024 [−0.132, 0.079] | 2026-06-15 [2026-04-01, 2026-07-31] |
| C6 | 8/8 | 0.025 [0.002, 0.047] | 2024-01-10 [2023-07-05, 2024-07-18] |
| C7 | 6/8 | 0.065 [−0.099, 0.146] | 2024-09-27 [2024-01-25, 2025-10-29] |
| C8 | 7/8 | 0.081 [0.045, 0.119] | 2024-10-17 [2024-06-10, 2025-05-25] |
| C11 | 6/8 | 0.031 [−0.076, 0.121] | 2026-04-29 [2026-02-20, 2026-07-02] |
| C12 | 8/8 | 0.018 [−0.020, 0.049] | 2024-04-24 [2024-01-25, 2024-07-23] |
| C15 | 7/8 | 0.178 [0.071, 0.278] | 2024-11-09 [2024-09-27, 2026-06-29] |
| C16 | 8/8 | 0.077 [0.030, 0.110] | 2024-09-24 [2024-07-06, 2025-05-29] |
| C18 | 7/8 | 0.040 [−0.052, 0.091] | 2024-08-25 [2024-05-19, 2025-08-05] |
| C19 | 7/8 | 0.083 [0.020, 0.161] | 2026-02-08 [2025-07-13, 2026-05-02] |
| C22 | 5/8 | 0.258 [−0.116, 0.847] | 2026-09-22 — Unavailable |
| C23 | 7/8 | −0.101 [−0.305, 0.112] | 2025-10-01 [2024-02-16, 2025-12-31] |
| C24 | 8/8 | −0.221 [−0.376, −0.117] | 2024-11-09 [2024-03-01, 2025-04-17] |
| C25 | 8/8 | −0.020 [−0.053, −0.006] | 2024-05-11 [2024-03-05, 2024-07-18] |
| C32 | 4/8 | 0.196 [−0.110, 0.376] | 2026-01-08 [2025-08-08, 2026-09-23] |
| C33 | 7/8 | 0.116 [0.005, 0.216] | 2025-07-02 [2025-03-31, 2026-05-05] |
| C35 | 7/8 | 0.023 [−0.221, 0.372] | 2026-04-29 [2025-11-16, 2026-08-28] |
| C36 | 5/8 | −0.072 [−0.271, 0.151] | 2025-02-12 [2025-02-04, 2025-08-06] |
| C44 | 4/8 | 0.174 [−0.078, 0.433] | 2026-09-09 [2026-04-08, 2026-09-26] |
| C46 | 6/8 | 0.059 [−0.024, 0.133] | 2025-09-08 [2025-05-17, 2026-01-22] |
| C49 | 7/8 | −0.589 [−0.876, −0.385] | 2025-09-28 [2025-07-17, 2025-11-27] |
| C50 | 5/8 | 0.323 [0.143, 0.452] | 2026-09-22 — Unavailable |

**Covers:** Appendix F, Reduced Experimental Designs, and — as included in this chunk — the start of Appendix G, Expiration Dates and Duration Summaries, including Table 10 (source pages 29–32 as marked in the chunk).
