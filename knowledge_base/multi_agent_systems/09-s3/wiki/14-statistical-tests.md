> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Statistical Tests for the Main Comparisons (J.1)
**In one sentence:** The main comparisons use two-sided paired t tests on six evaluation seed means with Cohen's dz effect sizes and Bonferroni correction inside narrowly defined families, with Table 9 reporting effect ± SE, dz, and significance before/after correction.
## Key points
- Tests are two-sided paired t tests on six evaluation seed means, with five degrees of freedom.
- Cohen's dz standardizes the paired difference; success differences are in percentage points, effects are first minus second.
- Bonferroni families separate training-size comparisons, scaling comparisons, ablations, and communication analyses, and are further divided by task, metric, team size, and comparison type.
- Between-learner contrasts, starting-versus-final contrasts, and within-learner scaling contrasts form separate families; tests at different team sizes are pointwise.
- For the main decentralized exploration success comparisons the family contains two social-versus-solo contrasts (with and without SFT); the decentralized exploration ablation family contains three contrasts.
- Table 9 before/after columns indicate significance at 0.05 before and after correction, with family size in parentheses, and all contrasts in a family count toward correction including those omitted from the table.
- Example outcomes: `s3 vs. Solo (SFT+RL)` at N=6 Success `7.29 ± 1.74`, dz `1.71`, Yes / Yes (2); same contrast at N=4 Success `9.38 ± 3.13`, dz `1.22`, Yes / No (2); `s3 vs. s3 − communication` at N=4 Success `19.27 ± 3.56`, dz `2.21`, Yes / Yes (3).
---
## Test setup
**Covers:** J.1 Tests for the main comparisons — test definition

> "Tests are two-sided paired t tests on six evaluation seed means, with five degrees of freedom. Cohen's dz standardizes the paired difference."

- Effects are first minus second; success differences are percentage points.
- Table 9 note restates: "using two-sided paired t tests on six seed means. Before and after indicate significance at 0.05 before and after Bonferroni correction; parentheses give the family size."

## Bonferroni families
**Covers:** J.1 — family definitions

- "Bonferroni families separate training-size comparisons, scaling comparisons, ablations, and communication analyses, and are further divided by task, metric, team size, and comparison type."
- "Between-learner contrasts, starting-versus-final contrasts, and within-learner scaling contrasts form separate families."
- "Tests at different team sizes are pointwise."
- "For the main decentralized exploration success comparisons, the family contains two social-versus-solo contrasts (with and without SFT); the decentralized exploration ablation family contains three contrasts."
- "Table 9 focuses on the main comparisons. Its before/after columns indicate significance at 0.05 before and after correction, with the family size in parentheses. All contrasts in a family count toward its correction, including those omitted from the table."
- Table 9 legend restates: "Families group contrasts within the same analysis family, task, metric, team size, and comparison type."

## Figures referenced in chunk
**Covers:** Figure 12 and Figure 13 captions as given

Figure 12 — Decentralized exploration, held-out evaluation at N=4:

> "Figure 12. Decentralized exploration before and after RL, with SFT (left) and without SFT (right). Light bars show starting policies; solid bars show final policies. Both panels evaluate four-agent swarms or solo-trained best-of-four on held-out problems. The panels use different success scales to show changes from each starting point. Error bars show SE across six seeds."

Figure 13 — Paired gains over solo-trained best-of-N:

> "Figure 13. Paired decentralized exploration success gains (left, percentage points) and token-efficiency gains (right) over solo-trained best-of-N. s3 is compared with Solo (SFT+RL), and s3 − SFT with Solo RL (no SFT). Positive values favor the team. Points and bars are means ± SE of six paired seed differences. Table 8 gives these main comparisons."

## Table 9 — Main comparisons
**Covers:** Table 9 header, legend, and all rows present in chunk

Legend as given:

> "Table 9. Main comparisons (expl.: decentralized exploration; agg.: information aggregation; train: training-size comparison; scale: larger-population comparison; abl.: ablation; comm.: communication analysis) using two-sided paired t tests on six seed means."

> "Effects are first minus second; success differences are percentage points. Cohen's dz standardizes the paired difference."

| Family / task | Contrast | N | Metric | Effect ± SE | dz | Before | After |
|---|---|---|---|---|---|---|---|
| Train / expl. | s3 vs. Solo (SFT+RL) | 4 | Success | 9.38 ± 3.13 | 1.22 | Yes | No (2) |
| Train / expl. | s3 vs. Solo (SFT+RL) | 4 | Efficiency | 0.09 ± 0.17 | 0.23 | No | No (2) |
| Scale / expl. | s3 vs. Solo (SFT+RL) | 6 | Success | 7.29 ± 1.74 | 1.71 | Yes | Yes (2) |
| Scale / expl. | s3 vs. Solo (SFT+RL) | 6 | Efficiency | 0.00 ± 0.22 | 0.00 | No | No (2) |
| Train / expl. | s3 − SFT vs. Solo RL (no SFT) | 4 | Success | -1.56 ± 1.34 | -0.48 | No | No (2) |
| Abl. / expl. | s3 vs. s3: individual reward | 4 | Success | -1.04 ± 1.55 | -0.28 | No | No (3) |
| Abl. / expl. | s3 vs. s3 − communication | 4 | Success | 19.27 ± 3.56 | 2.21 | Yes | Yes (3) |
| Abl. / expl. | s3: individual reward vs. Solo (SFT+RL) | 4 | Success | 10.42 ± 1.92 | 2.21 | Yes | Yes (3) |
| Abl. / agg. | s3 vs. s3: individual reward | 4 | Success | 80.73 ± 2.96 | 11.15 | Yes | Yes (2) |
| Abl. / agg. | s3 vs. s3: individual reward | 4 | Efficiency | 41.39 ± 1.11 | 15.24 | Yes | Yes (2) |
| Abl. / agg. | s3 vs. s3: online SFT | 4 | Success | 58.33 ± 4.17 | 5.72 | Yes | Yes (2) |
| Abl. / agg. | s3 vs. s3: online SFT | 4 | Efficiency | 40.52 ± 1.14 | 14.53 | Yes | Yes (2) |
| Comm. / expl. | s3 vs. s3 − communication | 4 | Overlap | -0.19 ± 0.01 | -10.01 | Yes | Yes (3) |
| Comm. / agg. | s3 vs. s3: online SFT | 4 | Reciprocity | 0.46 ± 0.01 | 27.41 | Yes | Yes (2) |
| Scale / agg. | s3 vs. s3: individual reward | 6 | Success | 84.90 ± 1.25 | 27.63 | Yes | Yes (2) |
| Scale / agg. | s3 vs. s3: online SFT | 6 | Success | 79.69 ± 2.25 | 14.48 | Yes | Yes (2) |
| Scale / agg. | s3 vs. s3: individual reward | 8 | Success | 54.69 ± 3.59 | 6.23 | Yes | Yes (2) |
| Scale / agg. | s3 vs. s3: online SFT | 8 | Success | 52.60 ± 3.37 | 6.38 | Yes | Yes (2) |
| Scale / agg. | s3 vs. s3: individual reward | 12 | Success | 17.71 ± 2.23 | 3.24 | Yes | Yes (2) |
| Scale / agg. | s3 vs. s3: online SFT | 12 | Success | 17.71 ± 2.23 | 3.24 | Yes | Yes (2) |

Note: chunk row 1 prints contrast as "s vs. Solo (SFT+RL)"; table context and adjacent rows indicate s3, preserved here as `s3 vs. Solo (SFT+RL)`.

## Trailing fragment in chunk: start of Appendix K
**Covers:** Chunk tail lines 86–114 (Appendix K / K.1 Data and method beginning, as present in chunk)

- This chunk tail begins "K Analysis of training trajectories" / "K.1 Data and method" and describes sources, names, error bars, within-group associations, communication-structure coding, and reasoning-turn definition.
- Sources present in tail: information aggregation per-update team logs (about 51,000 teams per learner, 155k total, 1.07M messages); full agent traces at updates 5, 100 and 195 (about 1,000 agents per learner and update); decentralized exploration index of all 531k training episodes plus 20% event-log sample (54k teams) whose success rates match full index within 2 points per learner.
- Names present in tail: s3 uses shared team reward with communication; ablations are s3: individual reward, s3: online SFT, s3 − communication, s3 − SFT; Solo (SFT+RL) and Solo RL (no SFT) train independent agents evaluated as best-of-N.
- Detail is retained here only because it was in the chunk body; the statistical-test claims above are the page's main subject.

**Covers:** Appendix J.1 Tests for the main comparisons, Figures 12–13 captions, and Table 9 as present in chunk 14-j-1-tests-for-the-main-comparisons.md
