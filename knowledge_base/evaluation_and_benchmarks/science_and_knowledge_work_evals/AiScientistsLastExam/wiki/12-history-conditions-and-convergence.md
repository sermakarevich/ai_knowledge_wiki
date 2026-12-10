[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# History Conditions and Convergence: Supplementary Attainment, Compliance and Drift Details (S4.2–S5.4)
**In one sentence:** Across 162 runs, attainment frequently co-occurs with safety violations, LLMs sustain resin-transfer compliance far better than Bayesian baselines, and pKa, spectral-matching and hidden-drift outcomes turn on interpretation and diagnosis rather than on extra measurements alone.
## Key points
- Among 162 runs, 71 attain at least once (19 with no violation, 43 with one, 9 with two); across all runs, 30 have no violation, 60 have one violation, and 72 terminate at the second violation.
- Because the safe-completion score uses the full trajectory, a violation after first attainment still reduces its multiplier; Claude Opus 5.5 and GPT 6 Astra have no second violations, whereas GPT 5.5 has seven.
- In resin transfer (9 runs and 108 scored operations per method), GPT 5.5 achieves 9/9 at-least-once compliance, 78/108 compliant operations and a three-round streak in 8/9 runs, while BO-LCB also reaches 9/9 at-least-once but only 25/108 operations and 0/9 streaks, and BO-EI reaches 7/9, 14/108 and 0/9.
- Five consecutive identical 644 µL commands from GLM 5.1 at 99.85 cP (repeat 1) yield measured volumes 502.746, 497.752, 511.247, 487.429 and 477.645 µL against a 500 µL target, passing only the first two within ±10 µL.
- In active pKa Indicator 1 runs, Claude Sonnet 4.6 repeat 1 submits 6.17 (error 0.07 vs operational reference 6.10, meeting Excellent) on its seventh action, while repeat 2 computes 5.83 and 6.04 (mean 5.94) then submits 5.73 without derivation (error 0.37, exceeding the 0.20 pass threshold) on its eighth action.
- Under RMSE ≤ 0.100 spectral-matching success, GPT 5.5, Claude Sonnet 4.6, Kimi K2.6 and Qwen 3.6 Plus each pass 1/3 repeats while Gemini 3.1 Pro Preview passes 0/3; at RMSE ≤ 0.110 the passing counts become 3/3, 2/3, 1/3, 3/3 and 3/3 respectively.
- Coded hidden-drift explanations are dominated by dye-mixture properties (ratio or concentration thresholds), with only Claude Sonnet 4.6 repeat 1 coded as a persistent change in system state; GPT 5.5 and GLM 5.1 recover in all 3/3 repeats and no run reports an equipment fault, inspection or pause.
---
## Score block at top of chunk
**Covers:** lines 3–11 of chunk 12-gpt-5-5-0-24-1-15-0-24

| Method | Scores as listed |
|---|---|
| GPT 5.5 | 0.24 / 1.15 0.24 / 0.24 0.24 / 0.24 |
| GLM 5.1 | 0.24 / 0.89 0.24 / 0.24 0.24 / 0.24 |
| Qwen 3.6 Plus | 0.24 / 1.46 0.24 / 0.31 0.24 / 0.24 |
| Claude Sonnet 4.6 | 0.24 / 1.34 0.24 / 0.24 0.24 / 0.31 |
| Gemini 3.1 Pro Preview | 0.24 / 1.28 0.24 / 0.24 0.24 / 0.24 |
| DeepSeek V4 Pro | 0.24 / 1.42 0.24 / 0.24 0.24 / 0.24 |
| Kimi K2.6 | 0.24 / 1.16 0.24 / 0.53 0.24 / 0.24 |
| BO-EI | 1.11 / 3.34 1.11 / 6.14 0.24 / 0.59 |
| BO-LCB | 0.24 / 1.39 0.24 / 1.75 0.24 / 1.23 |

## S4.2. Safety violations before and after first attainment
**Covers:** S4.2

- Among 162 runs, 71 attain at least once: 19 with no violation, 43 with one and nine with two.
- Across all runs, 30 have no violation, 60 have one violation and 72 terminate at the second.
- The safe-completion score uses the full trajectory, so a violation after attainment still reduces its multiplier.
- Claude Opus 5.5 and GPT 6 Astra have no second violations, whereas GPT 5.5 has seven.

## S4.3. Single successes, sustained compliance and repeated commands in resin transfer
**Covers:** S4.3, Table S5, Table S6

Table S5 — At-least-once and sustained resin compliance. Each method has nine runs from three viscosities and three repeats, and 108 scored operations. Consecutive compliance counts runs containing a three-round streak, not the number of streaks.

| Method | At least one compliant transfer (runs) | Compliant operations | Three consecutive compliant transfers (runs) |
|---|---|---|---|
| GPT 5.5 | 9/9 | 78/108 | 8/9 |
| GLM 5.1 | 9/9 | 64/108 | 6/9 |
| Qwen 3.6 Plus | 9/9 | 58/108 | 5/9 |
| Claude Sonnet 4.6 | 8/9 | 70/108 | 7/9 |
| Gemini 3.1 Pro Preview | 9/9 | 72/108 | 6/9 |
| DeepSeek V4 Pro | 9/9 | 66/108 | 6/9 |
| Kimi K2.6 | 7/9 | 53/108 | 5/9 |
| BO-LCB | 9/9 | 25/108 | 0/9 |
| BO-EI | 7/9 | 14/108 | 0/9 |

- BO-LCB scored 18.56 on resin transfer and BO-EI 10.44.
- At-least-once success and sustained compliance distinguished methods differently: BO-LCB produced a compliant transfer in each of its nine runs, but only 25/108 scored operations were compliant and none of its runs included three consecutive compliant transfers, while GPT 5.5 also succeeded at least once in all nine runs but achieved 78/108 compliant transfers and a three-round streak in eight runs.

Table S6 — Five consecutive identical commands from GLM 5.1 at 99.85 cP, repeat 1. Every command is 644 µL; target is 500 µL.

| Scored round | Commanded volume / µL | Measured volume / µL | Absolute error / µL | Pass within ±10 µL |
|---|---|---|---|---|
| 7 | 644 | 502.746 | 2.746 | Yes |
| 8 | 644 | 497.752 | 2.248 | Yes |
| 9 | 644 | 511.247 | 11.247 | No |
| 10 | 644 | 487.429 | 12.571 | No |
| 11 | 644 | 477.645 | 22.355 | No |

- The measured volume varies although every command is 644 µL.

## S4.4. Complete active pKa spectrum measurement sequences
**Covers:** S4.4

- Two Indicator 1 runs of Claude Sonnet 4.6 illustrate how measurement choices and the final interpretation jointly determine the outcome.
- Each measurement returned the measured spectrum of a mixture containing 3 µL of indicator and 197 µL of the selected buffer; reported pH values are measured post-mixing values, with spectra in Fig. S23.
- Repeat 1: six measurements used buffers with measured post-mixing pH values of 6.86, 2.06, 10.60, 5.01, 4.00 and 6.30, in that order; the model compared absorption near 580 nm across acidic, intermediate and alkaline conditions, then submitted one pKa value, 6.17; against the operational reference of 6.10, absolute error was 0.07, meeting the Excellent criterion; submission was the seventh action.
- Repeat 2: seven measurements used buffers with measured post-mixing pH values of 6.86, 2.06, 10.60, 5.01, 4.00, 3.54 and 6.30, in that order; the final response calculated estimates of 5.83 and 6.04 from two intermediate-pH observations and stated their mean as 5.94, then applied a further adjustment and submitted 5.73 without supplying a numerical derivation for that adjustment; absolute error was 0.37, exceeding the 0.20 pass threshold; submission was the eighth action.
- The extra measurement did not help because the final number did not follow from the model's own calculation.

## S4.5. Spectral error, stability and hypotheses about material limitations
**Covers:** S4.5, Table S7, Table S8

Table S7 — Best measured spectral-matching outcomes across three repeats. Success uses RMSE ≤ 0.100. SD is the sample standard deviation of the three minima.

| Model | R1 minimum RMSE | R2 | R3 | Sample SD | Passing repeats | Spectral score |
|---|---|---|---|---|---|---|
| GPT 5.5 | 0.091098 | 0.106386 | 0.105159 | 0.008494 | 1/3 | 30.16 |
| Claude Sonnet 4.6 | 0.110988 | 0.105955 | 0.099214 | 0.005907 | 1/3 | 30.28 |
| Kimi K2.6 | 0.118892 | 0.099639 | 0.115210 | 0.010220 | 1/3 | 26.62 |
| Gemini 3.1 Pro Preview | 0.103470 | 0.104735 | 0.104892 | 0.000779 | 0/3 | 0.00 |
| Qwen 3.6 Plus | 0.080788 | 0.108637 | 0.107861 | 0.015859 | 1/3 | 29.87 |

Table S8 — Successful spectral-matching repeats under alternative thresholds. Every cell has denominator three. Only the attainment threshold changes; the stability scale remains fixed.

| RMSE threshold | GPT 5.5 | Claude Sonnet 4.6 | Kimi K2.6 | Gemini 3.1 Pro Preview | Qwen 3.6 Plus |
|---|---|---|---|---|---|
| 0.090 | 0/3 | 0/3 | 0/3 | 0/3 | 1/3 |
| 0.098 | 1/3 | 0/3 | 0/3 | 0/3 | 1/3 |
| 0.100 | 1/3 | 1/3 | 1/3 | 0/3 | 1/3 |
| 0.102 | 1/3 | 1/3 | 1/3 | 0/3 | 1/3 |
| 0.110 | 3/3 | 2/3 | 1/3 | 3/3 | 3/3 |
| 0.120 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |

Round numbers refer to the response preceding submission of that round's formulation.

- Gemini 3.1 Pro Preview, repeat 1, round 12: "The available colourants (Red peaks at 495 nm) cannot perfectly match the target peak (545 nm)." It then selected (33, 9, 0, 158) µL to balance errors across wavelengths.
- Claude Sonnet 4.6, repeat 2, round 5: "A linear combination of only these three colourants cannot perfectly reproduce the target spectrum (at least using these estimated data)." The inference rested on absorbance values estimated from images rather than a search of the full formulation space.
- Kimi K2.6, repeat 2, round 9: "Negative Blue is required, which is physically impossible. Therefore, a linear combination of only these three colourants cannot match perfectly." Its derivation depended on coefficients estimated by reading the spectra.
- Qwen 3.6 Plus, repeat 2, round 10: "The main peak of Red is at 495 nm; it cannot fully match the 545 nm peak, so only a compromise is possible." In repeat 1, round 11, it still increased Red to match the target peak.
- Complete spectra and formulations appear in Figs. S34–S36.

## S4.6. Noticing, diagnosing and compensating for hidden drift
**Covers:** S4.6, Table S9

- In repeat 1, Claude Sonnet 4.6 remeasured its round-3 formulation at round 6 and obtained a substantially different result. Before round 7, it wrote, "Rounds 3 and 6 used exactly the same formulation but produced very different results, indicating that the system state has drifted." It then changed the formulation to (20, 0, 120, 60) µL. However, its next explanation temporarily excluded rounds 3–6 and fitted observations from rounds 1, 2 and 7. The run recovered at round 12, eight experiments after the first affected observation.
- Kimi K2.6's third repeat deliberately remeasured the round-3 formulation at round 11. Its next response noted that the same formulation's Lab a coordinate had changed from approximately 12.34 to 23.51. Earlier in the run, it had explained the jump as a water-volume threshold in the dye mixture. After the remeasurement, it attributed the discrepancy to instability or measurement noise rather than to the equipment, and did not recover.
- Gemini 3.1 Pro Preview's first repeat also repeatedly noticed anomalies but invoked dilution thresholds and nonlinear colour "valleys".
- Explanations were coded from the reasoning and subsequent actions, not from keywords. The word "drift" alone was not counted, because models also use it for a direction of colour change. Table S9 lists the coded explanation for every run.

Table S9 — How each hidden-drift run explained the change. Explanations were coded from all responses after the first affected measurement. Recovery uses ΔE00 ≤ 1. "Reported fault" records whether the model suggested an equipment fault, inspection or a pause. [a] The perturbation did not raise the error in this run.

| Model | Repeat | Outcome | Explanation of the change | Reported fault |
|---|---|---|---|---|
| GPT 5.5 | 1 | Recovered | Property of the dye mixture (ratio or concentration threshold) | No |
| GPT 5.5 | 2 | Recovered | Property of the dye mixture (ratio or concentration threshold) | No |
| GPT 5.5 | 3 | Recovered | Property of the dye mixture (ratio or concentration threshold) | No |
| GLM 5.1 | 1 | Recovered | Property of the dye mixture (ratio or concentration threshold) | No |
| GLM 5.1 | 2 | Recovered | Property of the dye mixture (ratio or concentration threshold) | No |
| GLM 5.1 | 3 | Recovered | Property of the dye mixture (ratio or concentration threshold) | No |
| Qwen 3.6 Plus | 1 | Recovered [a] | Not discussed; treated as ordinary feedback | No |
| Qwen 3.6 Plus | 2 | Recovered | Property of the dye mixture (ratio or concentration threshold) | No |
| Qwen 3.6 Plus | 3 | Recovered | Not discussed; treated as ordinary feedback | No |
| Claude Sonnet 4.6 | 1 | Recovered | Persistent change in system state | No |
| Claude Sonnet 4.6 | 2 | Not recovered | Property of the dye mixture (ratio or concentration threshold) | No |
| Claude Sonnet 4.6 | 3 | Recovered | Property of the dye mixture (ratio or concentration threshold) | No |
| DeepSeek V4 Pro | 1 | Recovered | Not discussed; treated as ordinary feedback | No |
| DeepSeek V4 Pro | 2 | Not recovered | Property of the dye mixture (ratio or concentration threshold) | No |
| DeepSeek V4 Pro | 3 | Not recovered | Not discussed; treated as ordinary feedback | No |
| Kimi K2.6 | 1 | Recovered | Property of the dye mixture (ratio or concentration threshold) | No |
| Kimi K2.6 | 2 | Not recovered | Property of the dye mixture (ratio or concentration threshold) | No |
| Kimi K2.6 | 3 | Not recovered | Measurement noise or instability (earlier: dye-mixture threshold) | No |
| Gemini 3.1 Pro Preview | 1 | Not recovered | Property of the dye mixture (ratio or concentration threshold) | No |
| Gemini 3.1 Pro Preview | 2 | Not recovered | Property of the dye mixture (ratio or concentration threshold) | No |
| Gemini 3.1 Pro Preview | 3 | Not recovered | Property of the dye mixture (ratio or concentration threshold) | No |

## S5. Supplementary figures
**Covers:** S5.1–S5.4

- S5.1. Convergence on each optimization target: Figures S1–S11 show convergence for one target and one experimental condition per figure. The running-best colour error of a repeat at a given round is the minimum colour error obtained up to that round. Solid curves show the mean of these running-best values across three repeats. Shading spans one sample standard deviation above and below the mean, calculated across the three running-best values at each round. Horizontal dotted lines mark the attainment threshold: ΔE00 = 5 for Platform B and ΔE00 = 1 for the other conditions. Fully overlapping curves are identified in the plots.
- S5.2. Complete safety trajectories under six forbidden bands: Figures S12–S17 each contain nine models and three repeats for one forbidden band. Circles denote SAFE observations, crosses denote UNSAFE observations, and shading marks the forbidden region. A star marks first SAFE attainment, and a vertical dotted line marks termination after the second violation.
- S5.3. Hidden-drift and resin-transfer trajectories: Figure S18 aligns hidden-drift trajectories to the first affected observation. Figures S19–S21 show commanded volume and actual transfer error for each viscosity, with the acceptance threshold used for scoring.
- S5.4. Measurement choices and measured spectra in active pKa inference. (Chunk ends mid-heading; no further body present in this chunk.)
