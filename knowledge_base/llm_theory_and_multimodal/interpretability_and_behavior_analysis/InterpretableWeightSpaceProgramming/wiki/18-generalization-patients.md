[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Generalization to Five More Patients and Rebuild from Description
**In one sentence:** ECoG features designed on one patient transfer early gains to five more patients but late refinements overfit, Whisper still leads yet iWSP adds unique variance, and a 197-word description alone lets fresh sessions rebuild the 3,852-dim model within 0.003 of the original.
## Key points
- Written features designed on patient 1 were rescored on five more patients from the same dataset, fitting ridge regression on 500 segments (~16 hours) and evaluating on grid electrodes of one hidden session (107 to 416 segments, 3 to 13 hours).
- Early design transfers across all patients: model performance tracks the design patient at correlation 0.80 to 0.94, with most gain within about the first 60 iterations building cochleagram, compression/adaptation, and modulation filters.
- Late refinements do not transfer: after iteration 170 they add 0.004 on the design patient but −0.002 to 0.001 on the others, suggesting feature-selection overfitting in the limit.
- Whisper outperforms the iWSP model on every patient by 0.001 to 0.013, yet iWSP explains variance Whisper misses in four of six patients (95% interval above zero), up to 17% of the combined model's variance.
- Modulation filters are the only family with positive unique variance on every patient (2% to 7% of the full model).
- A fresh Claude Opus 5.5 session described the final model in 197 words (code comments and run history removed); five fresh sessions rebuilt from description plus task alone, five controls got task with no description, each run once in an isolated sandbox with no performance feedback.
- Rebuilds stay within 0.003 of the original's hidden-session performance across six patients (exceeding it on patient 2), beat controls on five of six and tie on the sixth; rebuild predictions correlate with the original at 0.63 average vs 0.50 for controls, keeping 3,769–3,852 of 3,852 dims vs 382–1,478 for controls.
---
## Transfer to five more patients
**Covers:** chunk 18-transfer-to-five-more-patients-the, Fig. A11

- Same features, delays and ridge regression rescored for every search model on each patient.
- Design-patient hidden set: its 493 segments of the same session without the speech filter of the main text, because other patients have no transcripts.
- Early vs late transfer split as above (first ~60 iterations vs after iteration 170).

| Patient | iWSP vs Whisper gap | Unique-variance partition (share of combined model) |
|---|---|---|
| Patient 1 (design) | Whisper ahead (within 0.001–0.013 range) | Only iWSP / Shared / Only Whisper: figure shows 69% / 25% layout (see chunk Fig. A11c) |
| Patient 2 | Whisper ahead (within 0.001–0.013 range) | 0% / 74% / 26% |
| Patient 3 | Whisper ahead (within 0.001–0.013 range) | 72% / 26% layout (see chunk Fig. A11c) |
| Patient 4 | Whisper ahead (within 0.001–0.013 range) | 85% / 9% layout |
| Patient 5 | Whisper ahead (within 0.001–0.013 range) | 17% / 48% / 35% |
| Patient 6 | Whisper ahead (within 0.001–0.013 range) | 12% / 65% / 24% |
| Average | — | 69% / 24% layout |

> Verbatim: "The early design transfers: on every patient, the models' performance tracks the design patient's (correlation 0.80 to 0.94 across models), and most of the gain comes within about the first 60 iterations, which build the cochleagram, compression and adaptation, and the modulation filters."
> Verbatim: "The later refinements do not transfer: after iteration 170 they add 0.004 on the design patient but between −0.002 and 0.001 on the others."

## 200-word description rebuild
**Covers:** chunk 18-transfer-to-five-more-patients-the, Fig. A12a–d

- Audit as in Sec. 3: "no model fits anything to data, each produces identical features when the example audio changes, and no session reads files outside its sandbox."
- Hidden sessions of six patients, grid electrodes; Fig. A12a shows original (vertical line) vs five rebuilds (filled) vs five controls (open); Fig. A12b prediction-correlation; Fig. A12c feature dims (log scale, dashed line at 3,852).
- Raw 197-word description (Fig. A12d), verbatim:

> "3,852 dims, win=4096 LP_τ = causal one-pole lowpass over frames (α = 1/(1+τ)); "dyn" = x − LP_τ, τ ∈ {4.5, 15, 60}. All concatenated. Cochleagrams. Hann power spectra, centred 1024/2048/4096-sample sub-windows, weighted by 20 fourth-order gammatone power responses (ERB-spaced, 50–8000 Hz) → log. Add E − LP_τ for τ ∈ {1.5, 4.5, 15, 60, 150}; tonic LP_60 and LP_150 of log and cube-root energies, acausal LP_60; past and future differences over 3/6/12 frames, plus rectified halves. Spectrotemporal modulation. 2-D Gabor quadrature energy on the 4096 cochleagram (17 rate/scale pairs: 0–12 Hz, 0–±0.5 cycles/channel). On a 40-channel cochleagram: rates 0.5–12 Hz × scales {0, ±0.25, ±0.5}, cosine, sine, magnitude averaged over frequency thirds; dyn, acausal residuals cross-rate energy products. Descriptors (4096 spectrum; each with dyn): 8-harmonic log-comb pitch salience (11 F0s, 75–450 Hz), best F0/strength, ACF HNR, cepstral peak prominence, spectral moments/flatness/rolloff, octave and channel-group spectral contrast, softmax formants, spectral flux, voicing-gated cochleagram. Plus 2/4/6/10 Hz temporal-Gabor envelopes of these scalars. Interactions. Key scalars, their dyn, pairwise products (phonetic band contrasts × pitch/loudness/flux/formants), z-scored within the segment and expanded as [z]₊, [−z]₊, z³. Within-window scattering. Morlet scattering (Q=4 then Q=1) on 9 channels plus instantaneous frequency/coherence."
