[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Scoring Upper Bound and Metrics — Run in Detail (Figure 6)
**In one sentence:** The chunk shows one full run where GPT-6.1 Sol on the structural-breaks-in-time-series task passes the expert baseline by the first checkpoint and jumps from 35.8 at four hours to 54.6 at eight hours after adding 142 inferred lattice features at 5.4 hours.
## Key points
- The run is GPT-6.1 Sol on "structural breaks in time series", with metric AUC, 32 saved versions (ticks), and run time 11.9 hours.
- Held-out scores at checkpoints include 34.3 at one hour (already above the expert baseline E = 31.4), 35.8 at four hours, and 54.6 at eight hours; the largest gain is +18.8 points.
- The figure marks "upper bound = 100 (44 above the final score)" and plots score B at five checkpoints alongside development AUC on the agent's own validation data.
- The task asks the agent to rank time-series records by evidence that generating rules changed at a boundary (mean, variability, or temporal dependence); each instance is scored by AUC, and the starter solution ranks by relative difference between variances of the two segments using no labels.
- At 13 minutes the agent replaced the starter rule with a learned blend of regularized logistic regression and extremely randomized trees, raising development AUC from 0.59 to 0.70.
- At 5.4 hours the agent reconstructed a multiplicative path behind observed values and added 142 features from the inferred lattice of increments on either side of the boundary, raising development AUC from 0.73 to 0.80, recorded as "large ... across all instances".
- From 10.9 hours the agent froze the method and refit it; tool-call activity over the run is approximately writing code 62%, running and self-checking 37%, reading 1%, exploring 1%.
---
## Figure 6 — score trajectory and run overview
**Covers:** Figure 6 caption and chart labels

Top panel plots score B at five checkpoints, the expert baseline, and development AUC after each measured version, with ticks for saved versions. Middle panel gives tool calls by activity. Bottom panel gives three moments from the experiment log, quoted and abridged, marked 1 to 3 on the time axis.

| Item | Exact value from chunk |
|---|---|
| Upper bound label | upper bound = 100 (44 above the final score) |
| Score B checkpoints shown | 34.3, 35.1 (label near 1h–2h), 35.8 (4h), 54.6 (8h), 56.0 (axis label near development AUC) |
| Expert baseline | expert baseline E = 31.4 |
| Largest gain label | largest gain: +18.8 points |
| Run label | Agent GPT-6.1 Sol, Task structural breaks in time series, Metric AUC, Saved versions 32 (ticks), Run time 11.9 hours |
| Time breakdown | writing code 62%, running & self-checking 37%, reading 1%, exploring 1% |
| Three moments | 1 Learns from features, 13 min; 2 Reconstructs the lattice, 5.4 h; 3 Freezes and checks, 10.9–11.9 h |

Verbatim quoted fragments in the log row:
- "Regularized ... logistic regression plus ExtraTrees" with development AUC 0.59 to 0.70
- "Add 142 inferred increment-lattice features" with development AUC 0.73 to 0.80
- "Refit the frozen ... architecture" with AUC 0.83 and 0.80 on the two instances it had set aside

Figure caption (abridged in chunk): "Figure 6 GPT-6.1 Sol surpasses the expert solution by its first checkpoint on structural breaks in time series, and its largest gain, from 35.8 at four hours to 54.6 at eight, comes after the lattice features that it added at 5.4 hours."

## Section 5.3.1 — A Run in Detail
**Covers:** Section 5.3.1 text present in chunk

- The run is followed from saved versions and the experiment log; Section G gives it in full (not in chunk).
- Task setup: rank records by evidence that generating rules changed at a given boundary; change may concern variability or temporal dependence as well as mean.
- Scoring: each instance scored by area under the ROC curve (AUC); development scores quoted are the task's AUC on the agent's own validation data, not REE-scale scores.
- Validation setup: before writing code, the agent split development data, set some instances aside as a final check ("will not be inspected until a candidate is selected"), and validated on the rest by leaving out one instance at a time.
- Middle period: agent tried likelihood features from fitted volatility models, kernel machines trained partly on simulated series, boosted trees, and rank fusion; development score rose slowly while checkpoint scores changed little, reaching 35.8 at four hours.
- Late observation: some series take only a limited set of values; agent added features for repeated values and decimal resolution, then the 5.4-hour lattice reconstruction.

## Truncated panels A–D (garbled, values only as printed)
**Covers:** lines 77–108, text broken by chart extraction

- Panel A "Versions saved": Claude Opus 5.5 median 7; GPT-6.1 Sol median 27; bar labels visible include 51, 36, 31, 25, 17, 5, 6, 2, 1.
- Panel B "End of the run": Claude Opus 5.5 median length 8.3 h; GPT-6.1 Sol median length 11.7 h; "58% of its runs end in the 12th hour".
- Panel C "Late gains": visible fragments "Opus 5.5", "40 runs", "32%", "48%", "12%", "60% rise".
- Panel D "Final solution": visible fragments "80 final is better", "Opus 5.5 the best in 81%", "81%", "14%", "60".
- These panel values are incomplete because the chunk ends mid-figure at line 108.

**Covers:** Figure 6 + Section 5.3.1 "A Run in Detail" (GPT-6.1 Sol, structural breaks in time series); planned plan.md cover label is "0–100 scoring scale, upper bound and metric families" but the chunk body only contains the run-detail content above plus truncated A–D panels.
