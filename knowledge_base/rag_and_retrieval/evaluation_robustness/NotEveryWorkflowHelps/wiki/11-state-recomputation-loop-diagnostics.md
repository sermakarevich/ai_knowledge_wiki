[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# After Each State-Changing Operation, We Recompute
**In one sentence:** Additional retrieval under the bare protocol helps low-coverage states but harms noise-dominated states, producing re-entry loops, rising confidence with falling accuracy, and trajectory-success credit that tracks regional base success rather than paired workflow gain — so deployment must use state-gated, certified assignments.
## Key points
- After each state-changing operation the same frozen State is recomputed: one additional retrieval in low-coverage states (R2–R5) gives ΔSNR +0.041, ΔCov +0.213, ΔCon +0.011, while in noise-dominated states (R6) it gives ΔSNR −0.079, ΔCov +0.008, ΔCon +0.062 (Table 19, ΔSNR in percentile-rank units).
- Let *F* count re-entries before the first exit from a region; the two-state abstraction in Proposition 1 gives Pr(*F* ≥ *j*) = *p*_[*j*] with cap *L* and E[min(*F, L*)] per Eq. 12.
- In noise-dominated states the first-opportunity rate *p*1 = 0.684 predicts 1.47 wasted visits under the homogeneous model with three retrievals remaining after the probe, while measured conditional rates *p*2 = 0.900 and *p*3 = 0.950 give *p*1 + *p*1*p*2 + *p*1*p*2*p*3 = 1.88, or 1.9 observed visits; low-coverage states (*p* = 0.312) give 0.44.
- In noise-dominated states terminal confidence rises from 0.57 to 0.72 while accuracy falls from 0.49 to 0.31 (Figure 5b); a terminal-reward-trained policy reduces retrieval frequency only from 0.76 to 0.61 across the measured confidence range, whereas the matched-state optimum falls from 0.96 to 0.03.
- Across 40 discovered-library candidate–region cells, trajectory success versus paired gain has Spearman *ρ* = 0.02 (95% CI [−0.34, 0.59]), while success versus regional base success has *ρ* = 0.67 (95% CI [0.25, 0.84]) and gain versus base rate has *ρ* = −0.45.
- The independently hand-designed library (six workflows, 48 cells) preserves the dissociation: success–gain *ρ* = 0.08 (95% CI [−0.15, 0.32]), success versus base success *ρ* = 0.75 (95% CI [0.39, 0.86]), paired gain versus base success *ρ* ≈ 0.00; 4 of the 12 highest-success cells lose utility.
- The fixed multi-hop-completion workflow is harmful in R1 (−0.310 growing-fold utility gain) and near-zero in R4 (−0.025), with gains of 0.135 to 0.272 in the other six regions; on held-out questions state-gated admission improves F1 by 3.3 points (0.470 → 0.503) and utility by 3.8 points (0.405 → 0.443) over global deployment.
---
## Mean state change after one additional retrieval
**Covers:** Table 19 and Figure 5(a)

After each state-changing operation, the chunk recomputes "the same frozen State." The stated finding is:

> "Additional retrieval under the bare protocol raises coverage in low-coverage states but lowers SNR and increases contradiction in noise-dominated states (Table 19)."

Table 19: **Mean state change after one additional retrieval.** ΔSNR is measured in percentile-rank units; after each operation, State reuses the same frozen *F* disc.

| Starting state | ΔSNR | ΔCov | ΔCon |
|---|---|---|---|
| Low coverage (R2–R5) | +0.041 | +0.213 | +0.011 |
| Noise dominated (R6) | −0.079 | +0.008 | +0.062 |

Figure 5 caption (verbatim):

> "Figure 5: **A closed loop and confounded workflow credit.** **(a)** Mean state changes after an additional retrieval operation. **(b)** Terminal confidence and accuracy across five interaction rounds; error bars show 95% intervals. **(c)** Trajectory success versus paired gain across the 40 candidate–region cells (*ρ* = 0.02). **(d)** The same cells show the stronger association between trajectory success and regional base success (*ρ* = 0.67)."

Panel labels in the chunk include "**Credit is confounded**", "**Success tracks state**", "**Certain and wrong**", and "**State transitions**."

![Mean state changes and loop diagnostics](images/source-p32-1.png)

## Closed loop and re-entry counts
**Covers:** Proposition 1 two-state abstraction, Eq. 12, conditional re-entry rates

The chunk defines:

> "Let *F* count re-entries before the first exit from a region."

The "two-state abstraction in Proposition 1 gives Pr(*F* ≥ *j*) = *p*_[*j*]; with cap *L*,"

> "E[min(*F, L*)] = sum_{*j*=1}^{L} *p*_[*j*] ... (12)"

Exact reported rates:

- Noise-dominated states: first-opportunity rate *p*1 = 0.684 "predicts 1.47 wasted visits under the homogeneous model with three retrievals remaining after the probe."
- "The measured conditional rates rise to *p*2 = 0.900 and *p*3 = 0.950, giving *p*1 + *p*1*p*2 + *p*1*p*2*p*3 = 1.88, or 1.9 observed visits after rounding."
- "Low-coverage states (*p* = 0.312) give 0.44 under the homogeneous model."

![Terminal confidence and accuracy; trajectory success plots](images/source-p32-2.png)

![State-transition diagnostics](images/source-p32-3.png)

## Certain and wrong: confidence, accuracy, and retrieval response
**Covers:** Figure 5(b) and retrieval-frequency policy comparison

- "In noise-dominated states, terminal confidence rises from 0.57 to 0.72 while accuracy falls from 0.49 to 0.31 (Figure 5b)."
- "A terminal-reward-trained policy reduces retrieval frequency from 0.76 to 0.61 across the measured confidence range, whereas the matched-state optimum falls from 0.96 to 0.03."
- "The tested policy therefore responds weakly to the evidence property governing retrieval value."

## Workflow credit and counterfactual controls
**Covers:** C.2.4, Figure 6, 40 discovered-library cells and 48 hand-designed-library cells

Definitions given in the chunk:

- "Trajectory success is the fraction of correct completions in a candidate–region cell; paired gain contrasts that workflow with a matched no-guidance, full-registry continuation."
- "Regional base success is the matched no-guidance exact-match completion rate on the same growing leaf."
- "Paired gain instead uses token-level F1 and logged normalized cost, so binary success differences are not substituted for utility."
- "The success–gain estimate is therefore weak and imprecise rather than evidence of zero association."

Discovered library (40 cells):

- "Across 40 discovered-library cells, their Spearman correlation is weak at 0.02 (95% CI [−0.34, 0.59])."
- "Success correlates more strongly with regional base success at 0.67 (95% CI [0.25, 0.84]); gain's correlation with that base rate is −0.45."

Measurement protocol:

- "The eight growing-fold leaf totals are (623, 329, 471, 351, 774, 598, 493, 361), which sum to 4,000."
- "Uniform candidate assignment yields 55–164 unique questions per candidate–leaf cell, with four workflow and four matched bare continuations per question."
- "Success is computed from the resulting integer completion counts; paired gain uses the inverse-probability-weighted question-level differences in Eq. 11."
- "The reported 95% intervals use 20,000 region-cluster bootstrap resamples (seed 20270915), resampling the eight leaves and retaining all five candidates within each sampled leaf."

Hand-designed library check:

- "An author outside the discovery pipeline constructs six workflows under the same registry."
- "Across these 48 cells, success–gain correlation remains weak: 0.08 (95% CI [−0.15, 0.32])."
- "Success correlates with regional base success at 0.75 (95% CI [0.39, 0.86]), while paired gain and base success have a near-zero point estimate (*ρ* ≈ 0.00)."
- "Changing library construction thus preserves the dissociation and supports admission by paired improvement over absence, rather than trajectory success alone."

Figure 6 caption (verbatim):

> "Figure 6: **Success** **does** **not** **rank** **workflow** **utility.** **(a)** Success versus paired gain for the independently hand-designed library; open markers denote the top quartile by trajectory success. **(b)** Correlation summaries for both the discovered and hand-designed libraries. Bars report Spearman correlations, and error bars show 95% intervals from 20,000 region-cluster bootstrap resamples."

Associated panel detail: "|*ρ* = +0.08|top quartile|" with "4 of 12 highest-success cells lose utility."

## Strategy-level verification
**Covers:** C.3, Figures 7–8, Table 20

Scope note (verbatim):

> "The figures and split estimates in this section use the same question-level growing, certification, and test ledgers. Independent certification bounds in Table 11 determine deployment. Region definitions are given in Table 6."

Fixed-workflow regional result:

- "The fixed workflow is harmful in R1 (−0.310 growing-fold utility gain) and has little estimated gain in R4 (−0.025), while its gains in the other six regions range from 0.135 to 0.272."
- "On held-out questions, state-gated admission of that same workflow improves F1 by 3.3 points and utility by 3.8 points over global deployment (Figure 7b)."
- "Weighted by the held-out region shares, the growing-fold advantage of the selected workflows over the fixed multi-hop workflow in the five regions where they differ is approximately 0.026 utility."
- "The selected growing estimate exceeds its independent certification estimate in six of eight leaves, while R4 and R6 move in the opposite direction."
- "The mean growing-minus-certification shift is 0.047, with leafwise shifts from −0.017 to +0.080."

Figure 7 caption (verbatim):

> "Figure 7: **Evidence-state admission improves deployment of a fixed workflow.** **(a)** The globally selected multi-hop-completion workflow has inverse-probability-weighted paired utility advantage over bare in each frozen region of the 4,000-question growing fold. Labels give assigned question counts; error bars are percentile 95% question-bootstrap intervals. These are the multi-hop cells in Figure 8. **(b)** On held-out NQ, HotpotQA, and 2Wiki questions, the same workflow under global LCB deployment versus region-gated single-workflow deployment achieves F1 0.470 → 0.503 and utility 0.405 → 0.443 (Table 2)."

Figure 7(a) assigned counts: "R1 *n* = 134, R2 *n* = 64, R3 *n* = 90, R4 *n* = 69, R5 *n* = 159, R6 *n* = 118, R7 *n* = 118, R8 *n* = 69"; Figure 7(b) held-out score axis covers approximately 0.35–0.50.

![Fixed-workflow regional gain](images/source-p34-1.png)

![Global versus state-gated deployment](images/source-p34-2.png)

Figure 8 caption (verbatim):

> "Figure 8: **Growing-fold workflow advantage by region.** Cells show inverse-probability-weighted paired utility advantage over bare under deployment decoding for five candidates and eight frozen regions. The 40 cells use the same 4,000 growing questions as Figure 7, with one uniformly assigned candidate per question and 55–164 assigned questions per cell. The outline marks the largest positive growing estimate in each region; dots indicate which frozen provisional assignments subsequently pass independent simultaneous-LCB certification (Table 11). Percentages below regions are held-out test shares, not growing-fold cell supports."

Figure 8 rows and cells as printed in the chunk:

| Candidate | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 |
|---|---|---|---|---|---|---|---|---|
| Query repair | −0.0297 | +0.0825 | +0.2414 | +0.0281 | +0.1807 | +0.0745 | +0.0537 | +0.0866 |
| Multi-hop completion | −0.3096 | +0.1692 | +0.1952 | −0.0255 | +0.2720 | +0.1352 | +0.2050 | +0.1830 |
| Evidence denoising | −0.0561 | +0.0440 | +0.0660 | −0.0031 | +0.0703 | +0.1741 | +0.1513 | +0.0420 |
| Contradiction resolution | −0.0395 | +0.2133 | +0.0487 | −0.0126 | +0.0586 | +0.1432 | +0.2693 | +0.0554 |
| Lightweight confirmation | +0.0396 | +0.0685 | +0.1005 | +0.0103 | +0.1855 | +0.0533 | +0.0843 | +0.2210 |

Policy-tree region test shares: "R1 R2 R3 R4 R5 R6 R7 R8 / 16.1% 7.6% 12.4% 8.2% 18.9% 15.8% 11.7% 9.3%." Provisional-tree note: "provisional tree action simultaneous LCB > 0."

![Growing-fold workflow advantage by region](images/source-p34-3.png)

Table 20: **Independent split supports and selected-action estimates.** "Growing, certification, and test sets are question-disjoint. Growing standard errors use assignment-weighted question-level variation. Certification estimates and bounds appear in Table 11."

| Region | Growing *n* | Grow est. | Grow S.E. | Cert. *n* | Cert. est. | Test *n* |
|---|---|---|---|---|---|---|
| R1 | 623 | 0.040 | 0.019 | 324 | 0.010 | 484 |
| R2 | 329 | 0.213 | 0.035 | 151 | 0.139 | 228 |
| R3 | 471 | 0.241 | 0.030 | 228 | 0.161 | 373 |
| R4 | 351 | 0.028 | 0.021 | 169 | 0.045 | 245 |
| R5 | 774 | 0.272 | 0.028 | 381 | 0.205 | 568 |
| R6 | 598 | 0.174 | 0.026 | 307 | 0.176 | 473 |
| R7 | 493 | 0.269 | 0.032 | 254 | 0.191 | 351 |
| R8 | 361 | 0.221 | 0.037 | 186 | 0.153 | 278 |

## Sensitivity of the verified map
**Covers:** C.4, Table 21

- "We vary candidate-pool size |*W*| and maximum tree depth *d*_max, rerunning Discover, Verify, tree construction, and certification."
- "Discovery trajectories, total verification budget, growing/certification folds, support thresholds, and the one-sided 95% simultaneous confidence level remain fixed."
- "Growing and certification both use deployment decoding (temperature 0.2, top-*p* = 0.95)."
- "This is configuration sensitivity; Appendix B.3 measures variability of pipeline construction."
- "The table reports aggregate scores, coverage, and changes in matched leaf labels."
- "An unchanged leaf label does not imply unchanged per-question routing when thresholds are refitted."

Table 21: **Sensitivity to candidate-pool size and tree depth.** "Each empirical row re-runs the full pipeline. 'Deployed candidates' counts candidates occupying at least 1 certified region; 'Leaf labels changed' counts matched leaves whose deployed action differs from the default configuration, relative to the eight default regions (Table 6); refitted thresholds may change per-question routing even when labels agree. Depth variants use maximum-overlap matching between refitted and default regions. Results are macro-averaged over NQ, HotpotQA, and 2WikiMultiHopQA with *λ* = 0.1."

| Factor | Setting | Leaves | Deployed | Cov. *C* | *C* | Leaf labels changed | F1 | *U* |
|---|---|---|---|---|---|---|---|---|
| Pool size \|*W*\| | 3 | 8 | 3 | 64.9% | 0.638 | 3 | 0.509 | 0.445 |
| Pool size \|*W*\| | 5 (default) | 8 | 5 | 75.7% | 0.589 | 0 | 0.528 | 0.469 |
| Pool size \|*W*\| | 8 | 8 | 6 | 78.1% | 0.581 | 1 | 0.531 | 0.473 |
| Tree depth *d*_max | 2 | 4 | 3 | 71.5% | 0.610 | 2 | 0.507 | 0.446 |
| Tree depth *d*_max | 3 (default) | 8 | 5 | 75.7% | 0.589 | 0 | 0.528 | 0.469 |
| Tree depth *d*_max | 4 | 16 | 5 | 74.8% | 0.595 | 3 | 0.524 | 0.465 |
