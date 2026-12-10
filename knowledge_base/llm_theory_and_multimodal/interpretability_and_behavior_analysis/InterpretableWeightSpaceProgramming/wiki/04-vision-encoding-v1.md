[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Vision encoding from classical V1 filtering (iWSP)

**In one sentence:** Over 600 search iterations on LAION-fMRI, iWSP recovers a classical V1 front end (multi-scale oriented Gabors plus divisive normalization) and builds it into an 865-line, 14-computation program yielding 9,996 features that generalizes to NSD and held-out subjects.

## Key points

- Across 600 search iterations on LAION-fMRI, performance steadily increases (Fig. 3b), with most gain in the first nine iterations as agents recover multi-scale oriented Gabor filters and divisive normalization on luminance and color-opponent channels.
- The final program is 865 lines producing 9,996 features from 14 explicit computations (Sec. A.2), five shown in Fig. 3d: (1) Gabor energy, (2) color contrast, (3) surface geometry, (4) contour curvature, (5) channel correlations.
- Fresh sessions given only a 185-word summary rebuild models reaching 0.451 pooled correlation (versus 0.488), matching the original's predictions more closely than AlexNet conv2; rebuilds across eight search checkpoints retain 96% of original performance on average (Fig. A5; Sec. A.2).
- On unseen NSD data, iWSP beats all 7 interpretable baselines in all four subjects: early 0.443 versus 0.400 for the best baseline, ventral 0.317 versus 0.256, and beats a single ridge fit jointly to all seven baselines (0.283 in ventral).
- Compared with pretrained AlexNet, iWSP matches black-box accuracy in early visual cortex while trailing in ventral visual cortex (0.391).
- Search repeated on three LAION-fMRI subjects replicates every comparison on the two held-out subjects and hidden images: early 0.518 versus 0.472, ventral 0.409 versus 0.309, with identical accuracy on hidden and visible images in the visible subjects (Sec. A.2).
- Attribution is exact: because ridge regression sums over features, each computation's covariance with the measured response gives its exact percentage share of a voxel's test correlation, summing to 100% in every area (Sec. A.2); shares shift systematically across the hierarchy although search optimizes a single pooled score without anatomical labels.

---

## Search recovers a classical V1 front end

**Covers:** chunk 04-iwsp-builds-from-classical-v1-filtering, search iterations and final program

> "iWSP builds from classical V1 filtering to 14 explicit computations. Across the 600 search iterations on LAION-fMRI, performance steadily increases (Fig. 3b), with most of the gain occuring within the first nine iterations as the agents recover a classical V1 front end of multi-scale oriented Gabor filters and divisive normalization 67 on luminance and color-opponent channels."

- Final artifact: "The final 865-line program produces 9,996 features from 14 explicit computations (Sec. A.2)."

## Five highlighted computations (Fig. 3d)

**Covers:** chunk 04-iwsp-builds-from-classical-v1-filtering, five computations

| # | Computation | Mechanism stated in chunk |
|---|---|---|
| 1 | Gabor energy | Locally normalized filter energy on luminance channels |
| 2 | Color contrast | Locally normalized filter energy on red–green or blue–yellow channels |
| 3 | Surface geometry | Second derivatives of brightness classify local shading into pits, valleys, saddles, ridges, and bumps |
| 4 | Contour curvature | Tracks how fast local orientation changes across space |
| 5 | Channel correlations | Averages pairwise products of feature maps to capture co-occurrence |

Detail lines from the figure OCR in the chunk:

- Gabor energy: filter pair a, b → `√(a² + b²)` → energy → normalize; "oriented contrast at each location".
- Color contrast: red-green / blue-yellow → `√(a² + b²)` → energy → normalize; "red-green and blue-yellow contrast".
- Surface geometry: second derivatives → pit / valley / saddle / ridge / bump; "ridges and bumps of the brightness surface".
- Contour curvature: 8 orientations weighted by energy → average angle → its change in x, y → `√(dx² + dy²)` magnitude; "where contours bend".
- Channel correlations: any two channels → `√(a² + b²)` energy → multiply centered maps → average over the image; "which features occur together".

## Readability check: rebuilds from a short summary

**Covers:** chunk 04-iwsp-builds-from-classical-v1-filtering, readability / rebuild paragraph

> "Confirming that the program is readable, fresh sessions given only a 185-word summary rebuild models that reach 0.451 pooled correlation (versus 0.488) and match the original's predictions more closely than AlexNet conv2, while rebuilds across eight search checkpoints retain 96% of original performance on average (Fig. A5; Sec. A.2)."

## Generalization to unseen dataset and held-out subjects

**Covers:** chunk 04-iwsp-builds-from-classical-v1-filtering, NSD evaluation and 3-subject ablation

- "Evaluating the same iWSP hand-crafted features on NSD (Fig. 3c, left) shows that they transfer across datasets and subjects."
- "In every one of the four NSD subjects, iWSP beats all 7 interpretable baselines in both early (0.443 versus 0.400 for the best baseline) and ventral visual cortex (0.317 versus 0.256), and outperforms a single ridge regression fit jointly to all seven baselines (0.283 in ventral visual cortex)."
- "Compared with pretrained AlexNet, iWSP matches black-box accuracy in early visual cortex while trailing in ventral visual cortex (0.391)."
- "Repeating the search on three LAION-fMRI subjects (Fig. 3c, right) replicates every comparison on the two held-out subjects and hidden images (early 0.518 versus 0.472; ventral 0.409 versus 0.309), with identical accuracy on hidden and visible images in the visible subjects (Sec. A.2)."

Figure 3 panel guide (from chunk caption):

- Fig. 3a: the two fMRI datasets — LAION-fMRI (5 subjects, 25,052 images per OCR) and NSD (4 subjects, 10,000 images each), with example stimuli.
- Fig. 3b: iWSP run on five LAION-fMRI subjects; prediction performance (averaged over early and ventral streams) improves over iterations (x-axis 1, 10, 100, 600; y-axis correlation 0.1–0.5).
- Fig. 3c: final iWSP model on held-out NSD plus rerun on 3 subjects tested on 2 held-out subjects and held-out images; interpretable baselines listed as All 7 combined, Gabor + normalization, Scattering, Gabor, GIST, Texture statistics, Curvature, HMAX; plus AlexNet (black-box).
- Fig. 3d: five computations with filters/operations, response to example image (correlation matrix for channel correlations), and share of each visual area's prediction; error bars in c and d are SEM over subjects, often within the points.

## Computation shares across areas (truncated in chunk)

**Covers:** chunk 04-iwsp-builds-from-classical-v1-filtering, area-share paragraph (cut off mid-sentence)

> "Because the ridge regression sums over features, each computation's covariance with the measured response gives its exact percentage share of a voxel's test correlation, summing to 100% in every area (Sec. A.2). Although search optimizes a single pooled score without anatomical labels, these shares shift systematically across the visual hierarchy (Fig. 3d and Fig. A3)."

- Chunk's last sentence breaks off at: "Early areas rely more on local shading and edge energy: local-mean surface geometry" — no continuation is present in the chunk, so no further claim is recorded here.
- Share numbers visible in the garbled Fig. 3d OCR (columns V1, V2, V3, hV4, FFA, PPA) include: Gabor energy row values 9.6 / 10.2 / 9.1 and 4.7 / 2.4 / 2.6; surface geometry 37.9 / 31.8 / 30.7 / 28.4 and 19.4 / 14.8; color contrast 7.2 / 7.4 / 7.0 / 10.1 / 9.8 / 6.2; contour curvature 3.4 / 4.4 / 4.5 / 5.0 and 14.9 / 11.4; channel correlations 2.6 / 2.6 / 3.2 / 2.7 and 10.9 / 9.8; "The model's 9 other computations: 39 / 44 / 45 / 49 / 44 / 54". Row-to-column alignment is uncertain from the OCR, so these are transcribed as printed without interpretation.
