[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Iteration progress: models 76–242 and rebuild test (Fig. A9–A10)
**In one sentence:** A 200-word text description is enough to rebuild the iWSP language fMRI models at 87% of hidden performance on average, with iteration 192 the hardest to rebuild, while audio ECoG features are highly redundant across families.
## Key points
- The chunk tabulates model (iteration) scores rising from 76 (.53/.68/.63) to 152 (.61/.73/.69/.74), 192 (.51/.58/.54/.59/.60), 238 (.53/.63/.60/.64/.65/.88), 239 (.37/.41/.41/.44/.44/.56/.91), and 242 (.38/.42/.41/.44/.45/.61/.85/.85).
- Figure A9 tests eight models (iterations 1, 40, 76, 152, 192, 238, 239, 242) by having a fresh Claude Opus 5.5 session describe each in at most 200 words, then two further fresh sessions rebuild each from the description alone.
- Rebuilds keep 87% of the original's hidden performance on average, ranging from 75% for iteration 192 to 98% for iteration 1, and both rebuilds of iteration 239 recreate its story-position features.
- Middle-search models lose the most because they rely on long hand-made word lists and hashed word identities that a description can name but not list.
- Rebuilds of iterations 1–192 have 2 to 26 times fewer parameters than originals, while models from iteration 238 on, built from word lists, store at most 13 numbers (word lists not counted).
- Original–rebuild predicted hidden-response correlation averages 0.78 on the diagonal versus 0.55 off-diagonal (p < 0.001, exact permutation test over all 40,320 pairings), largest in its row for 4 of 8 models.
- Figure A10 ECoG audio result: after pruning redundant columns (3,852 to 3,392 features, performance 0.0808 to 0.0805), the full model explains 1.58% variance, with family shares summing to 13% so 87% is shared across families.
---
## Iteration score table
**Covers:** Model (iteration) rows 76, 152, 192, 238, 239, 242

| Model (iteration) | Scores as printed |
|---|---|
| 76 | .53 .68 .63 |
| 152 | .61 .73 .69 .74 |
| 192 | .51 .58 .54 .59 .60 |
| 238 | .53 .63 .60 .64 .65 .88 |
| 239 | .37 .41 .41 .44 .44 .56 .91 |
| 242 | .38 .42 .41 .44 .45 .61 .85 .85 |

Accompanying feature text in chunk:
- Story-arc block: "for word i of N, let p = (i+0.5)/N. Compute sin and cos of 2πkp (k=1–10), Chebyshev and Legendre polynomials of 2p−1 (orders 1–10), and Gaussian bumps at evenly-spaced centres: 20 each at widths 0.5/21, 1/21 and 2/21, plus 5 at 0.2/6. Add log(i+1), log(N−i) and p−0.5. About 108 dimensions, each rescaled to variance 0.5."
- Content block (~1,800 dims): "WordNet lexical-category histograms (NLTK), 72 curated semantic categories from an external helper (interpretable_transformer), 50 function words, closed-class lists (pronouns, modals, negation, mental verbs, deixis, discourse markers), suffix, length and syllable cues. Summed over the 10-gram and kept separately for the newest word."
- Newest-word features "also averaged over the story with exponential decay (time constants 5, 20, 100, 500 words), plus short-minus-long differences, new-word distance from averages, log words since last sentence end or pronoun, novelty rate, and raw word counters."
- Variance mask: "dimensions with variance ≤0.14 on the first story are dropped, mainly keeping position, count and length/timing features. Category lists and mask are hand-tuned approximations."

## Rebuild test: 200-word descriptions (Fig. A9)
**Covers:** Fig. A9 a–f caption text

> "Figure A9. A 200-word description is enough to rebuild the language fMRI models. We apply the text bottleneck of Fig. 1b to the eight models of Table A6 from the iWSP search on all TRs: the first model (iteration 1), the best model so far at iterations 40, 76, 152 and 192, the last model before the jump (238), the first model after it (239) and the final model (242)."

Protocol (verbatim claims):
- "A fresh Claude Code session with Claude Opus 5.5 reads each model's code and describes it in at most 200 words."
- "Two further fresh sessions then rebuild each model from its description alone, under the same rules as the original search (no training and nothing fit to the fMRI responses), with at most 6 visible-set experiments each (to help ensure the network successfully compiles and adheres to the description) and no access to the hidden stories."
- Ridge regression fit on the search's 8 fitting stories as in Table A6; dashed line marks equal performance.

Results:
- "Rebuilds keep 87% of the original's hidden performance on average, from 75% for iteration 192 to 98% for iteration 1, and both rebuilds of iteration 239 recreate its story-position features."
- "Models from the middle of the search lose the most, since they rely on long hand-made word lists and hashed word identities that a description can name but not list."
- Parameters "counted as every number a model stores (tensor and array elements and numeric constants; word lists are not counted), on log scales; counts of 0 are drawn at 1."
- "The diagonal averages 0.78, against 0.55 off the diagonal (p < 0.001, exact permutation test over all 40,320 ways of pairing the originals with the rebuilt models)."
- "The eight models come from one search and share many features, and iterations 238, 239 and 242 are at most four iterations apart, yet the diagonal is the largest value in its row for 4 of the 8 models and the largest or second-largest for 7 of them."

## Hardest model: iteration 192 (Fig. A9f)
**Covers:** Fig. A9f description reproduced word for word

> "f Iteration 192, the hardest model to rebuild"
> "Hidden correlation 0.026 for the original, 0.019 for the rebuilds (181 words)"
> "This model is an untrained, hand-wired one-layer transformer with a 1,024-dimensional output. It effectively combines semantic-category counts with recency-weighted hashed word identity. Each lowercased, whitespace-split 10-gram becomes character tokens followed by md5-hashed tokens per word (4,096 buckets, random Gaussian embeddings in dims 563–1023): length bucket, first+last letters, skip-bigram, crude stem, character 2- to 5-grams, then whole-word identity, ordered oldest to newest. Words in a hand-made lexicon of about 70 semantic categories (BODY, FAMILY, MOTION, EMOTION, etc.) add tokens that set 8 repeated dims per category to 10,000."
> "Eight heads each pool their own 128-dim slice with a different exponential recency decay. Head 0 is a uniform mean, so it yields the fraction of tokens in roughly the 15 alphabetically-first categories (ABSTRACT to COLOR). The hash-dim heads decay sharply, so they mostly encode the last 1–3 words' identities, plus the last word's hash added directly. A final LayerNorm rescales each row by total token count (roughly character count) and leaks position values. This is approximate: LayerNorm distorts the decay, and character and subword tokens get little weight. It uses PyTorch and md5."

## Audio ECoG families (Fig. A10)
**Covers:** Section A.4 / Fig. A10 a–b

> "Figure A10. Variance across families of written audio features. We use all 166 electrodes and the final model. Reading its code revealed redundant columns and gates that never opened, so we removed them first (3,852 to 3,392 features, performance 0.0808 to 0.0805). The full model explains 1.58% of the variance, measured as the mean signed squared correlation over electrodes."

| Family (features) | Alone share (panel a) | Lost when removed (panel b) |
|---|---|---|
| Cochleagram and slow context (960) | 85% | — |
| Modulation filters (1,413) | 90% | — |
| Named interactions (405) | 80% | — |
| Spectral contrast (188) | 71% | — |
| Wavelet scattering (233) | 75% | — |
| Pitch and voicing (110) | 61% | — |
| Spectral shape and formants (83) | 68% | — |
| (removed-family loss axis) | — | 0–8% scale; bars show 95% intervals from paired bootstrap over 23 visible segments, intervals above zero in blue |

"These shares sum to 13%, so the remaining 87% is shared across families."
