[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# LAION-fMRI and NSD baselines, area readouts, and text rebuild
**In one sentence:** The chunk reports the combined-baseline construction and per-subject iWSP gains on NSD and held-out LAION-fMRI subjects, area-mean readouts and gradient-synthesized images for hV4/FFA/PPA, and a test of rebuilding the visual-cortex model from a 185-word text description.
## Key points
- The combined baseline concatenates the features of seven baselines (18,386 features total) and fits the same ridge regression with one penalty per voxel.
- Before concatenation each baseline's features are centered and divided by their root mean squared norm over training images so the seven baselines enter with equal weight; without rescaling the combined baseline scores lower in ventral visual cortex on both datasets.
- Across individual NSD subjects the iWSP model exceeds the strongest single baseline by 0.035 to 0.054 in early visual cortex and by 0.057 to 0.064 in ventral visual cortex.
- On two held-out LAION-fMRI subjects the best model of the three-subject ablation search reaches 0.466 pooled correlation: 0.518 vs 0.472 for Gabor filters with divisive normalization in early visual cortex (+0.044 to +0.047 per subject) and 0.409 vs 0.309 in ventral visual cortex (+0.096 to +0.105 per subject).
- On the three search subjects the model scores identically on held-out and visible shared images (0.536 vs 0.536 pooled correlation), so lower absolute correlation on held-out subjects reflects subject differences also affecting baselines (Gabor with divisive normalization falls from 0.451 to 0.395).
- Area-mean readouts (ridge per voxel, averaged within area then over five LAION-fMRI subjects, shared images held out) predict measured area-mean response to shared images at 0.82 in hV4, 0.53 in FFA, and 0.70 in PPA; top-20 images per area evoke measured responses 1.3 to 1.7 standard deviations above the area mean.
- Synthesized images from gradient ascent reach predicted responses 6.5 (hV4), 9.6 (FFA), and 10.3 (PPA) standard deviations above the mean prediction for shared images, vs ~2.5 for the highest natural image, so they are extrapolations showing favored statistics, not tested responses.
- Four independent rebuilds from only a 185-word Claude Opus 5.5 description score 0.451 mean pooled correlation vs 0.488 original and 0.430 normalized Gabor, recovering 37% of the gain; their predictions correlate with the original at 0.86–0.88 (0.64–0.69 after regressing out normalized Gabor) vs 0.81 (0.50) for AlexNet conv2.
---
## Combined baseline
**Covers:** chunk §1 (combined baseline construction)

- Concatenates features of the seven baselines: 18,386 features in total, then fits "the same ridge regression, with one penalty per voxel."
- Preprocessing before concatenation: "we center each baseline's features and divide them by their root mean squared norm over the training images, so that the seven baselines enter the regression with equal weight".
- Ablation note: "without this rescaling, the combined baseline scores lower in ventral visual cortex on both datasets."

## Held-out subjects and per-subject gains
**Covers:** chunk §1 (NSD subjects; LAION-fMRI held-out subjects)

- NSD per-subject margin over strongest single baseline: "exceeds the strongest single baseline in every NSD subject by 0.035 to 0.054 in early visual cortex and by 0.057 to 0.064 in ventral visual cortex."
- LAION-fMRI held-out: "the best model of the three-subject ablation search reaches 0.466 pooled correlation (0.518 versus 0.472 for Gabor filters with divisive normalization in early visual cortex, higher by 0.044 to 0.047 per subject; 0.409 versus 0.309 for Gabor filters with divisive normalization in ventral visual cortex, higher by 0.096 to 0.105 per subject)."
- Generalization check: "the model scores identically on held-out and visible shared images (0.536 versus 0.536 pooled correlation), showing that the lower absolute correlation on the two held-out subjects reflects subject differences that affect baselines as well (Gabor filters with divisive normalization fall from 0.451 on the search subjects to 0.395 on the held-out subjects)."

## Area readouts and synthesized images
**Covers:** chunk §2 + Fig. A4 (hV4, FFA, PPA)

- Method: "we fit the ridge readout for every voxel of an area as in the search, average the voxel weight vectors within the area, and then average over the five LAION-fMRI subjects"; "The resulting area readout predicts the area-mean response, and the shared images are held out of every readout fit."
- Area-mean prediction correlations on shared images: 0.82 in hV4, 0.53 in FFA, 0.70 in PPA.
- Highest-predicted natural images: "dense, multicolored objects for hV4, faces and people for FFA, and buildings and other rectilinear scenes for PPA"; "the 20 highest-ranked images of each area evoke measured responses 1.3 to 1.7 standard deviations above the area's mean."
- Synthesis method: "we start from noise and run gradient ascent on the area readout, with the image parametrized in the Fourier domain and shifted by up to 6 pixels at random on each step"; "We fix the image mean at 0.5 and the pixel standard deviation at 0.2, because without this constraint the optimum is a blank image"; "Two blocks of global image statistics (82 features) have no usable gradient and are held constant."
- Synthesis magnitudes: "reach predicted responses 6.5 (hV4), 9.6 (FFA), and 10.3 (PPA) standard deviations above the mean prediction for the shared images, where the highest natural image reaches about 2.5, so they show the direction the readout favors rather than a response the model has been tested on."
- Synthesized content: "fine multicolored texture for hV4, a central skin-toned blob for FFA, and a lattice of horizontal and vertical lines for PPA"; caveat: "These images show which image statistics the model associates with each area; they do not show that the model represents faces or scenes as categories."
- Fig. A4 caption (verbatim): "Images that drive the model's predictions for hV4, FFA and PPA. For each area, the four of the 1,492 shared LAION-fMRI images with the highest predicted response are shown next to an image synthesized from noise to maximize the predicted response. Synthesized images have a fixed contrast and reach predictions beyond those for any natural image, so they are extrapolations."

## Rebuilding the visual cortex model from text
**Covers:** chunk §3 + Table A5 + Fig. A5a–d (partial, description truncated)

- Protocol: "Claude Opus 5.5 reads the model's code and summarizes it in 185 words (Fig. A5d)"; "We give only that description and the task to four independent rebuilding sessions"; "Each rebuilt feature extractor receives a newly fitted ridge readout under the original five-subject LAION-fMRI protocol."
- Accuracy: "Mean pooled correlation is 0.451 for the rebuilds and 0.488 for the original"; "in each of six visual areas every rebuild scores below the original and above normalized Gabor features (Fig. A5a, b)"; "The rebuilds recover 37% of the original's correlation gain over normalized Gabor features (correlation 0.430), indicating partial reconstruction of the improvement beyond this baseline."
- Prediction agreement per voxel on 1,492 shared images: "The rebuilds' predictions correlate with the original's at 0.86 to 0.88, compared with 0.81 for pretrained AlexNet conv2, a model of similar accuracy (correlation 0.461), and 0.80 for normalized Gabor features."
- After regressing each prediction on normalized Gabor prediction voxel by voxel: "the rebuilds correlate with the original at 0.64 to 0.69, against 0.50 for AlexNet conv2, and every rebuild exceeds AlexNet conv2 in each of the five subjects."
- Best-predicted voxels: "Over each subject's 10% of voxels best predicted by the original, the original correlates with the rebuilds at 0.94 (0.74 to 0.76 after the regression) and with AlexNet conv2 at 0.91 (0.57 after the regression)."
- Interpretation: "The description therefore carries computations specific to the original, but only in part: the rebuilds agree more with one another (0.77 to 0.83) than with the original, so they share a reading of the text that differs from the code."
- Non-favoring comparisons: "the gain of each model over normalized Gabor features correlates with the original's gain at 0.61 to 0.73 for the rebuilds and at 0.73 for AlexNet conv2"; "The pattern of per-voxel accuracy correlates at 0.96 or above for every pair of models, including both references, so it does not distinguish them"; "Linear centered kernel alignment between original and rebuilt features ranges from 0.71 to 0.76 on 1,000 test images."
- Size (Table A5; lines count non-blank, non-comment; original file has 865 lines; constants exclude 0 and 1):

| Model | Lines of code | Numeric constants | Output features | Pooled r |
|---|---|---|---|---|
| Original | 742 | 1,004 | 9,996 | 0.488 |
| Rebuild 1 | 355 | 297 | 9,206 | 0.447 |
| Rebuild 2 | 292 | 311 | 9,398 | 0.452 |
| Rebuild 3 | 358 | 317 | 9,165 | 0.454 |
| Rebuild 4 | 347 | 343 | 9,530 | 0.452 |
| Rebuild average | 338 | 317 | 9,325 | 0.451 |

- Chunk ends mid-figure: Fig. A5 panels a–c axis/matrix text and the 185-word description panel (d) are truncated/garbled in the source; only the values transcribed above are used.
