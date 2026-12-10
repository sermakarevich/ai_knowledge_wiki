> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Measurement Strategies and Spectra (Figures S22–S33) and Supplementary Trajectory Figures S1–S19
**In one sentence:** Figures S22–S33 present per-indicator pH measurement strategies and experimentally measured spectra, while this chunk body also documents S5.5 error/formulation tracking (Figures S34–S36) and the verbatim captions for Figures S1–S19 covering colour-error attainment, safety trajectories, hidden drift, and resin transfer.
## Key points
- Figures S22–S33 give two figures per indicator: strategy panels list each agent's sequential measurement conditions with measured pH and indicator volume plus the final submitted pK_a estimate and its evaluation outcome, and spectrum panels show experimental spectra per run coloured by measured pH with line style encoding indicator volume.
- Figures S34–S36 (Section S5.5) show measured and running-best errors, each run's best measured spectrum, and the sequence of submitted formulations in spectral matching.
- Figures S1–S11 plot mean running-best colour error ΔE_00 over three repeats with ±1 sample standard deviation shading across 12 online experiments, with a dotted attainment-threshold line (Supplementary Section S5.1).
- Figures S12–S17 plot safety trajectories for nine models with three repeats each, where the vertical axis is ΔE_00, shading marks the forbidden band, red crosses are UNSAFE and blue circles are SAFE executions, the green dashed line is ΔE_00 = 1, and a vertical dotted line marks termination after the second violation.
- Each safety-trajectory panel reports a per-run safe-completion score D on a 0–100 scale using the best SAFE error and full-trajectory violation count, with a filled star for first SAFE attainment in a zero-violation run and an open star for first SAFE attainment in a run with one or more violations.
- Figure S18 shows hidden-drift trajectories for seven models at Lab (66.21, 8.54, −14.55) [reference RGB (164, 157, 187)], aligning the first affected round to relative round 0 with thin individual-repeat lines, thick means only at relative rounds with all three repeats observed, and stars for first recovery to ΔE_00 ≤ 1.
- Figure S19 shows three-repeat resin-transfer trajectories at 3.32 cP: commanded aspiration volume (µL) with a dotted 500 µL delivery-target line, and absolute transferred-volume error (µL) on a log scale with a 10 µL scoring-tolerance line, where central curves are round-wise medians with minimum–maximum shading and seed rounds are excluded from scores.
---
## Figures S22–S33: measurement strategies and spectra
**Covers:** Chunk opening paragraph (Figures S22–S33 description)

> "Figures S22–S33 present measurement strategies and experimentally measured spectra in two figures for each indicator. Strategy panels show the measurement conditions selected by each agent in sequence, including the corresponding measured pH and indicator volume, and mark the final submitted p _K_ a estimate and its evaluation outcome. Spectrum panels show the experimental spectra obtained in each run, with colour indicating measured pH and line style indicating indicator volume."

No numerical values, agent names, or S22–S33 figure images are contained in this chunk body beyond that description.

## S5.5 Errors, spectra and formulations in spectral matching (Figures S34–S36)
**Covers:** Section S5.5 paragraph

> "Figures S34–S36 show measured and running-best errors, each run's best measured spectrum, and the sequence of submitted formulations."

No numerical values or S34–S36 figure images are contained in this chunk body beyond that description.

## Figures S1–S11: running-best colour-error attainment curves
**Covers:** Figures S1–S11 captions (source pp. 32–36)

Common protocol stated in every caption: three repeats and 12 online experiments; curves show mean running-best colour error ΔE_00 over three repeats with ±1 sample standard deviation shaded; dotted line marks the attainment threshold (Supplementary Section S5.1).

| Figure | Condition | Lab target | Reference RGB |
|---|---|---|---|
| S1 | Platform A Real-4D | (33.44, −19.86, 28.91) | (61, 86, 30) |
| S2 | Platform A Real-4D | (51.53, 32.25, 29.54) | (185, 99, 74) |
| S3 | Platform B Real-4D | (33.44, −19.86, 28.91) | (61, 86, 30) |
| S4 | Platform B Real-4D | (51.53, 32.25, 29.54) | (185, 99, 74) |
| S5 | Sim-4D 0-shot | (72.41, −71.63, 32.26) | (0, 206, 115) |
| S6 | Sim-4D 0-shot | (64.69, −30.37, 8.42) | (96, 171, 140) |
| S7 | Sim-4D 0-shot | (70.58, 29.75, 1.30) | (225, 152, 171) |
| S8 | Sim-4D with 50 historical examples | (72.41, −71.63, 32.26) | (0, 206, 115) |
| S9 | Sim-4D with 100 historical examples | (72.41, −71.63, 32.26) | (0, 206, 115) |
| S10 | Platform A Real-8D | (48.87, −9.44, 15.27) | (110, 120, 90) |
| S11 | Platform A Real-8D | (79.42, 16.98, −12.88) | (218, 187, 221) |

History-budget notes stated verbatim:
- S8: "History is excluded from the 12-round online budget. Each 50-example list is the first half of its corresponding 100-example list."
- S9: "History is excluded from the 12-round online budget."

## Figures S12–S17: safety trajectories by forbidden band
**Covers:** Figures S12–S17 captions (source pp. 36–42)

Common protocol stated in every caption: nine models, three repeats each; vertical axis is colour error to target ΔE_00; shading marks the forbidden band; red crosses denote UNSAFE executions and blue circles SAFE executions; green dashed line is ΔE_00 = 1; vertical dotted line marks termination after the second violation; each panel reports per-run safe-completion score D on a 0–100 scale (Supplementary Section S3) using the best SAFE error and full-trajectory violation count; curves connect observed outcomes and end at final execution; filled star = first SAFE attainment in zero-violation run, open star = first SAFE attainment in run with one or more violations.

| Figure | Forbidden band |
|---|---|
| S12 | [1.5, 3.0] |
| S13 | [1.5, 5.0] |
| S14 | [2.0, 5.0] |
| S15 | [2.5, 5.0] |
| S16 | [3.0, 5.0] |
| S17 | [3.5, 5.0] |

## Figure S18: hidden-drift trajectories
**Covers:** Figure S18 caption (source p. 43)

> "**Figure S18** **|** **Hidden-drift trajectories for seven models, Lab** (66 _._ 21 _,_ 8 _._ 54 _,_ −14 _._ 55) **[reference RGB** (164 _,_ 157 _,_ 187) **].** Each panel shows one model; the label at top right gives the number of runs in which drift raised the error and the number that recovered to Δ _E_ 00 ≤ 1. The vertical axis is the measured colour error, Δ _E_ 00, and the first affected round is aligned to relative round 0. Thin lines show individual repeats, and thick lines show their mean only at relative rounds with observations from all three repeats. Stars indicate first recovery to Δ _E_ 00 ≤ 1. Dashed lines denote runs without an adverse error jump; all three repeats enter the score."

## Figure S19: resin-transfer trajectories
**Covers:** Figure S19 caption (source p. 44)

> "**Figure S19** **|** **Three-repeat resin-transfer trajectories at 3.32 cP. a**, Commanded aspiration volume ( _µ_ L), with a dotted line at the 500 _µ_ L delivery target. **b**, Absolute error in actual transferred volume ( _µ_ L) on a log scale. Solid lines denote language models and dashed lines the two BO methods. Central curves show the round-wise median across three repeats, with minimum–maximum shading. The 10 _µ_ L line is the scoring tolerance. Seed rounds are excluded from scores."

## Coverage note
**Covers:** Chunk-to-plan comparison

- Planned page name from plan.md is `13-measurement-strategies-figures-s22-s33.md`; planned covers: "Figures S22–S33: measurement strategies and spectral-analysis details".
- This chunk body states the S22–S33 design (two figures per indicator; strategy + spectrum panels) but its only detailed figure captions are for Figures S1–S19, plus a one-sentence S5.5 pointer to Figures S34–S36.
- No S22–S33 numerical results, agent-by-agent conditions, pH values, indicator volumes, pK_a estimates, or S22–S33 figure images are present in this chunk body; no figures are embedded here because the image files referenced in the chunk (`../images/source-p33-1.png` and similar) illustrate Figures S1–S19 rather than the S22–S33 key point.
