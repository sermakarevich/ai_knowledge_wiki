[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# The iWSP Model Cascades a V1-like Frontend into Five Mid-Level Modules
**In one sentence:** The iWSP vision model is an 865-line Python program with no learned weights that cascades a shared V1-like filter bank into five explicit mid-level modules and foveated pooling to yield 9,996 features, whose per-area predictions are attributed to 14 computations via correlation shares and unique-variance refits.
## Key points
- The model is 865 lines of Python with no learned weights, mirroring hierarchical biological vision: shared V1-like frontend → five parallel mid-level modules → pooling over a foveated spatial grid.
- The frontend applies power-law compression, splits into 1 luminance + 2 color-opponent channels (red–green, blue–yellow), and convolves each at 3 spatial scales with center–surround and oriented Gabor filters spanning 8 orientations.
- Cortical nonlinearities used are quadrature Gabor pairs combined into phase-invariant complex-cell energy (square root of summed squared responses), half-wave rectification of center–surround into ON/OFF channels, plus local divisive normalization and logarithmic compression.
- Five mid-level feature kinds are computed: (i) texture boundaries via filter–rectify–filter, (ii) contour curvature from orientation-field derivatives, (iii) edge phase from rectified even/odd Gabor signs, (iv) feature co-occurrences via pairwise channel multiplication and spatial averaging, (v) surface geometry classifying brightness into 5 shading primitives (pits, valleys, saddles, ridges, bumps) plus corner strength and isophote curvature.
- Every feature map is summarized by mean and spatial standard deviation over a foveated grid (finer near center of gaze) and normalized per block, yielding 9,996 explicit features; nearly every nonlinearity reduces to five canonical operations: power/log compression, half-wave rectification, quadrature energy, divisive normalization, pairwise channel multiplication.
- Attribution groups the 9,996 features into 14 computations by program stage (mean vs. variability summaries split), fits ridge once with all features, and splits voxel prediction correlation exactly as `corr(ŷ, y) = Σ_c cov(ŷ_c, y) / (σ_ŷ σ_y)`, averaged over area voxels, normalized to 100% shares, then averaged over 5 LAION-fMRI subjects.
- Unique variance is measured by refitting ridge without one computation and reporting drop in squared correlation as % of full-model squared correlation (Table A4); Fig. A3 shares describe what fitted ridge uses, not what it needs, since correlated computations split credit and blocks are scaled differently.
---
## V1-like frontend
**Covers:** iWSP model cascade details starting from V1-like stages

Pixel intensities undergo power-law compression and split into one luminance and two color-opponent channels (red–green and blue–yellow). Each channel is convolved at three spatial scales with center–surround filters and oriented Gabor filters spanning eight orientations.

Responses pass through:

- quadrature Gabor pairs combined into phase-invariant complex-cell energy "131 (the square root of summed squared responses)"
- center–surround responses half-wave rectified into ON and OFF channels
- all channels undergo local divisive normalization followed by logarithmic compression "to encode contrast relative to the surrounding image context"

## Five mid-level modules

From the normalized V1 representation:

1. **Texture boundaries** — second bank of Gabor filters + energy pooling over first-stage energy maps (classical filter–rectify–filter cascade) to detect where oriented-contrast patterns change.
2. **Contour curvature** — spatial derivatives of local orientation field measuring how rapidly edge orientation bends across space and relative to surround.
3. **Edge phase** — even vs. odd Gabor responses rectified by sign to distinguish thin bright ridges, dark creases, and step edges between surfaces.
4. **Feature co-occurrences** — multiply pairs of centered, normalized channels and average spatially to measure which orientations, colors, curvatures, phases co-occur within/across scales, "following classical parametric texture models 69".
5. **Surface geometry** — acts directly on smoothed luminance and color derivatives to classify local brightness surfaces into five 3D shading primitives (pits, valleys, saddles, ridges, bumps) alongside corner strength and isophote curvature.

> "Fig. 3d shows the weights and operations of five of the model's computations."

Aside from analytic tuning curves for the five surface shapes, nearly every nonlinearity reduces to one of five canonical operations from visual neuroscience: power/log compression, half-wave rectification, quadrature energy, divisive normalization, and pairwise channel multiplication.

Final pooling: every map summarized by mean and spatial standard deviation over a foveated grid of image windows (finer near center of gaze) and normalized per block → 9,996 explicit features.

## Attributing each area's prediction to computations

Each of 9,996 output features is written by one program stage; features grouped into 14 computations by stage. Where a stage summarizes by both grid-cell average and within-cell variability, the two summaries count as separate computations. "Fig. A3 lists the 14 computations with their feature counts."

Method (verbatim structure):

> "For one voxel, the prediction on the shared images is a sum over computations, ŷ = ∑_c ŷ_c, where ŷ_c uses only the features and ridge weights of computation c."

> "corr(ŷ, y) = ∑_c cov(ŷ_c, y) / (σ_ŷ σ_y)"

Each term averaged over area voxels, divided by area mean correlation so shares sum to 100%, then averaged over five LAION-fMRI subjects. "A share is negative when a computation's part of the prediction is anticorrelated with the response."

Caveats stated in chunk: correlated computations divide credit; model scales feature blocks differently, so share describes what fitted ridge uses, not what it needs.

Figure details: maps in Fig. 3d use finest image scale; channel-correlation matrix uses half that resolution. Five surface-shape tiles illustrate brightness profiles the code separates, not filter weights. Channel-correlation matrix has 24 × 24 entries, positive in blue, negative in orange.

## Share of prediction by computation (Figure A3)

| Computation | V1 | V2 | V3 | hV4 | FFA | PPA | Features |
|---|---|---|---|---|---|---|---|
| Gabor energy, local mean | 9.6 | 10.2 | 9.1 | 4.7 | 2.4 | 2.6 | 2,128 |
| Surface geometry, local mean | 37.9 | 31.8 | 30.7 | 28.4 | 19.4 | 14.8 | 574 |
| Line versus edge phase | 3.9 | 4.4 | 4.9 | 4.1 | -0.2 | 3.5 | 342 |
| Symmetry and blob count | 2.3 | 2.3 | 2.5 | 2.2 | 2.0 | 1.3 | 126 |
| Blobs and luminance | 1.0 | 0.5 | -0.2 | -1.3 | 0.4 | 1.0 | 382 |
| Surface geometry, local variability | 15.5 | 17.8 | 19.6 | 23.3 | 11.9 | 19.0 | 448 |
| Color contrast | 7.2 | 7.4 | 7.0 | 10.1 | 9.8 | 6.2 | 2,148 |
| Gabor energy, local variability | 5.4 | 6.4 | 6.5 | 7.4 | 5.3 | 7.6 | 640 |
| Geometry correlations | 3.7 | 3.2 | 2.5 | 3.8 | 6.4 | 2.5 | 258 |
| Second-order filtering | 1.6 | 2.6 | 2.7 | 3.5 | 4.7 | 1.9 | 880 |
| Color layout | 3.5 | 3.7 | 4.3 | 3.8 | 3.6 | 8.0 | 80 |
| Contour curvature | 3.4 | 4.4 | 4.5 | 5.0 | 14.9 | 11.4 | 494 |
| Cross-scale relations | 2.4 | 2.8 | 2.6 | 2.2 | 9.6 | 9.5 | 384 |
| Channel correlations | 2.6 | 2.6 | 3.2 | 2.7 | 9.8 | 10.9 | 1,112 |

Caption per chunk: "Cells give the share in percent, averaged over five LAION-fMRI subjects; the shares in a column sum to 100%. Color shows a computation's share in an area relative to its mean share over the six areas, and the one row with a mean share below 1% is left uncolored. Rows are ordered from computations that favor early areas to those that favor FFA and PPA. Bold rows appear in Fig. 3d."

## Unique variance of each computation (Table A4)

Values = drop in squared correlation when ridge refit without one computation, as % of full-model squared correlation (mean ± SE over five LAION-fMRI subjects). Negative = ridge predicts area better without the computation. Last row = variance not unique to any one computation.

| Computation | V1 | V2 | V3 | hV4 | FFA | PPA |
|---|---|---|---|---|---|---|
| Gabor energy, local mean | 2.0 ±0.6 | 1.8 ±0.5 | 1.4 ±0.5 | 0.2 ±0.3 | -1.0 ±0.2 | -0.4 ±0.1 |
| Gabor energy, local variability | 0.2 ±0.1 | 0.4 ±0.1 | 0.5 ±0.1 | 0.7 ±0.2 | 0.4 ±0.2 | 1.1 ±0.2 |
| Blobs and luminance | 0.2 ±0.0 | 0.1 ±0.0 | 0.0 ±0.0 | -0.1 ±0.1 | -0.2 ±0.1 | -0.3 ±0.1 |
| Color contrast | 0.5 ±0.1 | 0.5 ±0.1 | 0.4 ±0.2 | 0.3 ±0.2 | -0.5 ±0.7 | 0.0 ±0.2 |
| Surface geometry, local mean | 1.5 ±0.1 | 1.4 ±0.1 | 1.4 ±0.2 | 1.3 ±0.1 | 1.3 ±0.2 | 0.7 ±0.1 |
| Surface geometry, local variability | -0.3 ±0.1 | -0.1 ±0.2 | 0.3 ±0.2 | 1.0 ±0.1 | 0.8 ±0.3 | -0.8 ±0.5 |
| Contour curvature | 0.0 ±0.1 | -0.1 ±0.0 | -0.2 ±0.1 | -0.3 ±0.1 | 0.8 ±0.5 | 0.6 ±0.2 |
| Line versus edge phase | 0.1 ±0.1 | 0.0 ±0.1 | -0.1 ±0.1 | -0.1 ±0.2 | -0.5 ±0.3 | 0.1 ±0.0 |
| Second-order filtering | -0.1 ±0.0 | -0.1 ±0.0 | 0.0 ±0.0 | 0.1 ±0.1 | 0.2 ±0.1 | -0.1 ±0.1 |
| Channel correlations | -0.1 ±0.1 | -0.1 ±0.1 | 0.0 ±0.1 | 0.7 ±0.2 | 4.9 ±0.6 | 1.2 ±0.2 |
| Cross-scale relations | -0.2 ±0.0 | -0.1 ±0.0 | -0.1 ±0.0 | 0.0 ±0.1 | 0.8 ±0.2 | 0.9 ±0.3 |
| Geometry correlations | 0.0 ±0.1 | 0.0 ±0.1 | 0.1 ±0.1 | 0.6 ±0.2 | 3.0 ±0.3 | 1.7 ±0.3 |
| Color layout | 0.4 ±0.1 | 0.4 ±0.1 | 0.4 ±0.1 | 0.3 ±0.1 | 0.9 ±0.2 | 1.5 ±0.1 |
| Symmetry and blob count | -0.1 ±0.1 | 0.0 ±0.0 | 0.2 ±0.1 | 0.2 ±0.2 | 0.8 ±0.2 | 0.2 ±0.1 |
| Not unique to one computation | 96.0 ±0.3 | 95.9 ±0.1 | 95.6 ±0.1 | 95.2 ±0.3 | 88.2 ±0.7 | 93.5 ±0.5 |

## Search constraints and held-out evaluation (as stated in chunk)

- In every candidate, each filter and weight is set analytically or generated from a fixed random seed.
- Candidates limited to fewer than 10,000 output features so a model cannot succeed merely by handing ridge an overcomplete random basis.
- On NSD: four subjects who completed all scanning sessions; linear readout fit on each subject's unique images, tested on shared images after excluding any stimulus also in LAION-fMRI → 998 test images.
- Seven interpretable baselines: Gabor filters, Gabor filters with divisive normalization, GIST, HMAX, wavelet scattering, Portilla–Simoncelli texture statistics, contour curvature model.
- For AlexNet: per stream the layer scoring best on three search subjects and visible LAION-fMRI images, averaged over subjects and fixed before held-out evaluation: conv3 for early and fc6 for ventral visual cortex; same two layers used for held-out.
