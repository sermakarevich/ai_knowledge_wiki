[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Auditory encoding features: modulation, scattering, and Whisper-complementary variance

**In one sentence:** Hand-built interpretable acoustic features (compression/adaptation, spectro-temporal modulation filters, slow context, wavelet scattering) slightly underperform Whisper alone on ECoG prediction but capture unique brain-response variance that significantly improves a combined model.

## Key points

- Search ran 902 iterations (plateauing after ~500), switching partway to optimize the 125 surface-grid electrodes while still evaluating all 166 electrodes on the hidden set.
- On the hidden set (grid electrodes), iWSP rises from 0.039 with a plain gammatone cochleagram to 0.074, below Whisper at 0.082; over all 166 electrodes it reaches 0.065 versus 0.070 for Whisper and leads on 77 electrodes.
- The final model holds 3,852 features built from interpretable kernels: compression and adaptation, spectro-temporal modulation filters, slow context over previous seconds, and wavelet scattering.
- Concrete kernels include smoothing over the past 2 s, past 5 s and next 2 s, Gabors at 2, 4, 6 and 10 Hz, and a 2-D time-by-channel Gabor.
- Variance decomposition (mean signed squared correlation over 166 electrodes): 6% only iWSP, 69% shared, 25% only Whisper.
- Combining iWSP and Whisper in one ridge regression raises hidden-set correlation from 0.070 to 0.075 (gain 0.0052, 95% bootstrap interval 0.0039 to 0.0064); 126 of 166 electrodes improve and 40 get worse.
- Feature attribution is highly overlapping: on the visible set 87% of explained variance cannot be assigned to one family; cochleagram with slow context plus modulation filters carry the most unique variance, and spectral flatness alone reaches 29% of the full model.

---

## Search setup and textbook baseline

The chunk compares against textbook features defined as:

> "the feature space an expert would assemble from standard acoustic features (spectrograms, cepstral coefficients, pitch and loudness), using any open-source library."

These go through the same evaluator. Five textbook feature spaces were written by Claude Opus 5.5 "in one shot without feedback," with their mean dashed in Fig. 5a.

| Search detail | Value (chunk) |
|---|---|
| Iterations run | 902 iterations, plateau after ~500 |
| Optimization target after switch | 125 surface-grid electrodes, where Whisper's advantage was concentrated |
| Evaluation | all 166 electrodes using the hidden set |
| Fig. 5a display | dots = each iteration; line = model the search kept (best on visible set so far); band = five textbook spaces |

**Covers (this section):** chunk lines on textbook features and search loop (902 iterations, switch to 125 grid electrodes).

## Final iWSP feature set and performance versus Whisper

> "iWSP on its own slightly underperforms Whisper."

| Condition (hidden set) | iWSP | Whisper |
|---|---|---|
| Grid electrodes (textbook-scored grid) | 0.074 (from 0.039 plain gammatone cochleagram) | 0.082 |
| All 166 electrodes | 0.065 | 0.070 |
| Electrodes led by iWSP (all 166) | 77 electrodes | — |

Final model size: 3,852 features. Stated recipe for each gain:

> "compression and adaptation, spectro-temporal modulation filters, slow context over the previous seconds, and wavelet scattering"

Fig. 5b examples: "a filter bank, smoothing over the past 2 s (blue), past 5 s (gray) and next 2 s (dashed), Gabors at 2, 4, 6 and 10 Hz, and a 2-D Gabor" (caption: "2-D Gabor, time by channel").

Additional claims in chunk:

- "A 197-word description of these features is enough for fresh agents to rebuild the model with nearly the same hidden-set performance (Fig. A12)."
- "The search goes beyond the textbook features: the iWSP model passes them early in the search, while it adds the modulation filters, and stays well above them (Fig. 5a, d)."
- "It also outperforms them on all five more patients described in Sec. A.4."

**Covers (this section):** hidden-set grid and full-electrode scores, 3,852-feature composition, rebuild and textbook-passing claims.

## iWSP predicts signal that Whisper misses

> "iWSP predicts signal that Whisper misses. On the hidden set, the iWSP features capture unique variance that Whisper does not."

| Variance share of combined model (mean signed squared correlation, 166 electrodes) | Share |
|---|---|
| Only iWSP | 6% |
| Shared | 69% |
| Only Whisper | 25% |

Combined ridge regression (iWSP + Whisper):

- Whisper alone 0.070 to combined 0.075; gain 0.0052 with "95% interval of 0.0039 to 0.0064 from a bootstrap over electrodes."
- Per-electrode (Fig. 5e, log scales, points above dashed line improve): 126 of 166 improve and 40 get worse.
- Five more patients (each a hidden recording session): "Whisper outperforms the iWSP model on every patient, but the iWSP features still explain variance that Whisper misses in four of the six (Fig. A11)."

**Covers (this section):** Fig. 5c/5d/5e variance decomposition and combined-model gains.

## Which features are important

> "Because every feature has a formula, we can ask which ones the model relies on (Fig. A10)."

- "On the visible set, the feature families overlap heavily, and 87% of the variance explained in the brain responses cannot be assigned to any one of them."
- "The cochleagram with slow context and a set of modulation filters predict the most unique variance."
- "One feature, spectral flatness, reaches 29% of the full model alone."

**Covers (this section):** feature-family attribution paragraph (Fig. A10).

## Related-works tail captured in this chunk

The chunk continues into Section 5 ("Related works"), covering: inherently interpretable models (word/ngram models, concept-bottleneck models); agents that search for programs (AlphaEvolve loop, scientific-pipeline automation); translating programs into weights (RASP/Tracr, Learning Transformer Programs); networks generating weights directly (hypernetworks, HyperNEAT, model-zoo/diffusion approaches); and post-hoc interpretation (attribution, mechanistic interpretability, LLM-automated explanation). Per the chunk, iWSP differs by writing model weights/features directly "without an intermediate domain-specific language or compiler," setting target weights "without running gradient descent," and starting "from explanations" rather than explaining after training.

**Covers:** Figure 5 and surrounding auditory-encoding text through the related-works passage captured in the chunk body.

**Covers:** chunk 06-mean-over-surface-grid-modulation-scattering (Fig. 5 auditory ECoG / Whisper-comparison passage and related-works tail as present in the chunk file)
