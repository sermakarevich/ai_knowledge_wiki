[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Ablation: performance jump due to scan-timing features
**In one sentence:** Table A6 shows the visible-set performance jump at iteration 239 persists on hidden stories but shrinks when the 30 edge TRs of each scan are removed, showing it comes largely from scan-timing (edge) signal rather than language content.
## Key points
- Ridge regression is always fit on the search's 8 stories; visible is search-logged performance and hidden is mean voxel correlation on 10 other randomly drawn stories.
- Hidden performance is lower than visible for every model including GPT-2 XL (0.079 visible vs 0.046 hidden), because visible responses are averaged over repeated presentations while each hidden story was presented once.
- Pre-jump model 238 (WordNetMorphLingMultiTau) scores 0.067 visible / 0.032 hidden / 0.030 hidden-edges-removed; post-jump model 239 (WordNetMorphLingStoryArc) scores 0.104 / 0.043 / 0.023.
- Final model 242 (WordNetMorphLingNovelty) scores 0.114 visible / 0.048 hidden / 0.026 hidden-edges-removed, so removing edges cuts its hidden score nearly in half.
- Earlier models show almost no edge effect (e.g. GPT-2 XL 0.046 vs 0.047; iteration 192 DenseSemXX-N20 0.026 vs 0.027), unlike the post-jump models.
- Figure A7's example "mental"/"speech" feature upweights rare words (x36 for "thought", x12 for "talked"), averages tags over a 10-word window (shares 0.08 mental, 0.10 speech), and passes them through one ReLU neuron (weights +1, bias -0.05, output 0.13 here).
- Figure A8 shows the scan-timing signal in all three subjects: first five TRs above zero in at least 83 scans and last five below zero in at least 83 scans per subject, with average curves correlating at 0.98 or higher between subjects.
---
## Table A6: scan-timing jump generalizes to the hidden set
**Covers:** Table A6 caption and table (visible vs hidden vs hidden-edges-removed)

> "Table A6. The performance jump due to the scan-timing features generalizes to the hidden set. We evaluate GPT-2 XL and several models from the search on all TRs: the best model so far at roughly evenly spaced iterations, the last model before the jump, the first after it and the final model. Ridge regression is always fit on the search's 8 stories. The visible column gives the performance logged during the search, and the hidden column gives the mean voxel correlation on 10 other stories drawn at random. The last column repeats the hidden measurement without the 30 TRs at each end of every scan, with no refitting. Hidden performance is lower than visible performance for every model, including GPT-2 XL, because visible responses are averaged over repeated presentations of a story while each hidden story was presented once, not simply because of poor generalization."

| Iteration | Model | Visible | Hidden | Hidden, edges removed |
|---|---|---:|---:|---:|
| — | GPT-2 XL | 0.079 | 0.046 | 0.047 |
| 1 | BoCharMean-d256 | 0.031 | 0.016 | 0.017 |
| 40 | MultiScaleSubword+FuncWordTags | 0.040 | 0.020 | 0.021 |
| 76 | AllNewFeats-Words15 | 0.044 | 0.022 | 0.023 |
| 152 | ExpDec-R4.0 | 0.044 | 0.022 | 0.023 |
| 192 | DenseSemXX-N20 | 0.056 | 0.026 | 0.027 |
| 238 (before jump) | WordNetMorphLingMultiTau | 0.067 | 0.032 | 0.030 |
| 239 (after jump) | WordNetMorphLingStoryArc | 0.104 | 0.043 | 0.023 |
| 242 (final) | WordNetMorphLingNovelty | 0.114 | 0.048 | 0.026 |

## Figure A7: one "mental"/"speech" feature and its cortical weights
**Covers:** Figure A7 caption and panels a–b

> "Figure A7. One feature of a written language fMRI model and its ridge regression weights. The feature comes from an earlier model of the iWSP search with the start and end of each scan removed (Fig. A6; visible performance 0.081) and encodes words related to mental processing or speech."

- Input text example "we talked and i thought": each word tagged from iWSP-written word lists; rarer content words upweighted (x36 for "thought", x12 for "talked").
- Weighted attention averages each tag over the 10-word window with earlier words weighted more: shares of 0.08 for mental and 0.10 for speech words.
- A single ReLU neuron adds the two shares with weights +1 and bias -0.05, so it outputs zero unless their sum passes 0.05; it outputs 0.13 here, and 0 for speech alone in "she said it was over" (share 0.049).
- Ridge weights shown for subject UTS03, summed over four delays and normalized per voxel; weight is positive in 61% of the 10% best-predicted voxels (voxels with visible correlation above 0.1).
- Listed regions: auditory cortex (AC), Broca's area (Broca), superior premotor ventral (sPMv), extrastriate body area (EBA) and intraparietal sulcus (IPS).

## Figure A8: scan-timing signal in all three subjects
**Covers:** Figure A8 caption and plot description

> "Figure A8. The scan-timing signal appears in all three subjects. We plot the mean response across all voxels, averaged over each subject's 84 story scans and aligned to the start and end of each scan, with the 30 TRs nearest each end shaded."

- In every subject, the first five TRs are above zero in at least 83 scans and the last five are below zero in at least 83 scans.
- The average curves correlate at 0.98 or higher between subjects.
- Y-axis: whole-brain mean response (SD); x-axes: TRs after scan start and TRs before scan end.

## Figure A9 fragment: rebuilds and position signal (partial, truncated in chunk)
**Covers:** Figure A9 panels a–e (garbled/truncated OCR text only)

- Chunk text is garbled figure-OCR fragments mentioning "Rebuilt from description", "Before the jump" / "After the jump", iterations 1, 192, 238–242, and parameters (1 to 1M).
- Only legible quantitative claims: "Hidden correlation 0.043 for the original, 0.041 for the rebuilds (187 words)" for iteration 239, and "Most of the signal comes from story position: position alone scores about 0.090; the full model 0.104 on UTS03."
- Prediction-correlation fragment lists values 1, .96, 40, .55, .71 without enough surrounding text to interpret reliably.
