[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Baseline comparisons against AlexNet conv-layer features
**In one sentence:** Rebuilds of search models from ≤200-word text descriptions keep 96% of performance on average and agree with their own originals (0.895) more than with AlexNet conv2/conv3/fc6 and other baselines (0.679), while AlexNet conv2 scores .78/.83/.76/.76 among the listed baselines.
## Key points
- AlexNet conv2 row in the chunk table reads .78, .83, .76, .76, .78, .74, .75 across the seven reported columns.
- The chunk's comparison table also lists AlexNet conv3 (.75/.79/.75/.74/.77/.72/.73), Gabor (.69/.76/.70/.69/.72/.69/.66), Scattering (.67/.77/.70/.68/.72/.68/.65), GIST (.67/.74/.69/.68/.71/.67/.63), Curvature (.63/.70/.64/.64/.68/.62/.59), AlexNet fc6 (.62/.66/.62/.61/.65/.59/.62), Texture statistics (.60/.67/.63/.60/.65/.61/.60), and HMAX (.52/.54/.52/.52/.53/.50/.50).
- The final visual-cortex model is described in 185 words (Claude Opus 5.5, reproduced word for word), covering gamma (offset 0.04, power 0.45), orthonormal luminance/red-green/blue-yellow channels, foveal warp (0.58u + 0.42u³), three-octave 7×7 quadrature Gabors (8 orientations, 2 frequencies) plus two DoGs, divisive normalization (local 3×3 plus half global mean) with log1p, cortical/retinal pooling grids, and ~10,000 output dimensions.
- Across eight evenly spaced iterations (1, 87, 172, 258, 343, 429, 514, 600), two independent rebuilds per model from ≤200-word descriptions (188–200 words used) keep 96% of original performance on average, 92% (iteration 514) to 98% (iteration 87) for the seven later models, with iteration-1 random-pixel-projection model and both rebuilds at 0.148.
- No rebuild reaches its original: originals improve from 0.467 at iteration 87 to 0.488 at iteration 600 while rebuilds stay between 0.445 and 0.470, and every rebuild beats normalized Gabor features (0.430); program grows from 373 to 865 lines over the same iterations.
- Each original correlates with its own rebuilds at 0.895 on average versus 0.753 across all 112 off-diagonal pairs (p = 4.7 × 10−7 over 98,017,920 pairings); baselines average 0.679 with rebuilds, from 0.520 (HMAX) to 0.773 (normalized Gabor and AlexNet conv2), and every rebuilt checkpoint agrees more with all seven search originals than with any baseline.
- Within the seven search checkpoints alone, off-diagonal agreement is 0.877 (p = 0.009 over 5,040 pairings); from iteration 258 onward originals agree almost equally with each rebuild set, and an original agrees most with its own rebuilds for 3 of 7 models.
---
## Baseline score table (as printed in chunk)
**Covers:** Figure A5 header/table rows including AlexNet conv2 .78 .83 .76 .76

| Model | Col1 | Col2 | Col3 | Col4 | Col5 | Col6 | Col7 |
|---|---|---|---|---|---|---|---|
| AlexNet conv2 | .78 | .83 | .76 | .76 | .78 | .74 | .75 |
| AlexNet conv3 | .75 | .79 | .75 | .74 | .77 | .72 | .73 |
| Gabor | .69 | .76 | .70 | .69 | .72 | .69 | .66 |
| Scattering | .67 | .77 | .70 | .68 | .72 | .68 | .65 |
| GIST | .67 | .74 | .69 | .68 | .71 | .67 | .63 |
| Curvature | .63 | .70 | .64 | .64 | .68 | .62 | .59 |
| AlexNet fc6 | .62 | .66 | .62 | .61 | .65 | .59 | .62 |
| Texture statistics | .60 | .67 | .63 | .60 | .65 | .61 | .60 |
| HMAX | .52 | .54 | .52 | .52 | .53 | .50 | .50 |

## Final-model 185-word description (verbatim)
**Covers:** Figure A5d — 185-word description written by Claude Opus 5.5 from the model's code

> "A fixed, parameter-free pipeline for square RGB images in 0–1. Apply a compressive gamma (offset 0.04, power 0.45), then convert to orthonormal luminance, red-green and blue-yellow channels. Also make a foveally magnified "cortical" copy, warping each axis by 0.58u plus 0.42u cubed."
> "Three octaves: 7×7 quadrature Gabors (8 orientations, 2 frequencies) plus two difference-of-Gaussians give energies and rectified DoG responses; chromatic channels use coarse Gabors. Each pathway is divisively normalized by local 3×3 plus half global mean energy, then log1p-compressed. Means pool on cortical grids (9, 6, 4 per side); standard deviations plus peaks on retinal grids."
> "Derived maps: orientation harmonics, curvature, surround pop-out; phase congruency, bar-versus-edge polarity; second-order modulation; off-diagonal channel correlations, global and per-quadrant; cross-octave persistence and differences; foveal-versus-peripheral contrast; mirror correlations."
> "Most heavily weighted: five-octave surface geometry. This includes Hessian shape-index bins weighted by normalized curvedness, structure-tensor eigenvalues and coherence, isophote curvature, and chromatic corner strength. It is pooled on shrinking grids with weights 1.5 down to 0.35, plus cross-octave correlations."
> "Extras: coarse color grids, anchor-distance path maps, local-extremum counts. Every block is separately L2-normalized and weighted; output totals roughly 10,000 dimensions."

## Text bottleneck along the search
**Covers:** Figure A5a–b protocol and rebuild scores at iterations 1, 87, 172, 258, 343, 429, 514, 600

- Each score averages voxelwise Pearson correlations within a region and then across five LAION-fMRI subjects; readouts fit on each subject's unique images and evaluated on shared visible images (not held-out-subject evaluations).
- One of 16 rebuilds (iteration 429) fails when run on the GPU and is left out; the model at iteration 1 and both rebuilds score 0.148, below the axis range.
- Rebuilds keep 96% of original performance on average; 92% (iteration 514) to 98% (iteration 87) for later models; every rebuild beats normalized Gabor features (0.430).
- Originals: 0.467 at iteration 87 to 0.488 at iteration 600; rebuilds: 0.445–0.470; program grows 373 → 865 lines; two rebuilds of the final model from a new description reach 0.456 and 0.470, in line with four rebuilds above (0.447–0.454).

## Prediction-similarity check vs baselines including AlexNet layers
**Covers:** Figure A5c — predicted-response correlations to 1,492 shared images

- Reference set has 17 rows: seven later originals, seven classical baselines, and AlexNet conv2, conv3, fc6; no additional rebuilding runs required.
- Each original vs its own rebuilds: 0.895 average vs 0.753 across 112 off-diagonal pairs (p = 4.7 × 10−7, exact permutation test over 98,017,920 pairings).
- Baselines vs rebuilds: 0.679 average, from 0.520 (HMAX) to 0.773 (normalized Gabor and AlexNet conv2); every rebuilt checkpoint agrees more with all seven search originals than with any baseline.
- Search-checkpoint off-diagonal agreement: 0.877 (p = 0.009 over 5,040 pairings); from iteration 258 onward originals agree almost equally with each rebuild set; own-rebuild best match holds for 3 of 7 models.

## Story-listening control present in chunk (Figure A6)
**Covers:** Figure A6a–d as printed in chunk (scan edges removed, hand-written lexicon)

- With 30 TRs removed from each end of every scan, a separate Claude Opus 4.7 search over 3,949 iterations reaches 0.0851 vs 0.0826 for GPT-2 XL, with no jump.
- Best model is a hand-written lexicon: 43 semantic categories per word, attention pooling over each 10-word window at four time-scales; largest hand-tuned weights on animals (62), intensifiers (60), perception (57), nature (56), qualities (51), emotion (48), plus 10 pairs and 23 triples of categories.
- Lexicon beats GPT-2 XL in IPS, EBA and RSC but trails in auditory cortex and speech regions sPMv and Broca's area.

**Covers:** chunk 15-alexnet-conv2-78-83-76-76 (Figure A5 table rows, 185-word final-model description, text-bottleneck and prediction-similarity results; Figure A6 story-listening block as printed)
