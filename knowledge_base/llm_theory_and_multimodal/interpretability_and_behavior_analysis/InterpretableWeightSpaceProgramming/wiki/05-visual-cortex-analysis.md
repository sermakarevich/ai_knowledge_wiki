[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Visual cortex feature profiles and story-listening scan confound
**In one sentence:** Early visual areas rely on Gabor energy while category-selective areas shift toward contour curvature, channel correlations and surface geometry, and a separate story-listening fMRI run shows iWSP exposing a scan-edge timing confound that position features alone can predict.
## Key points
- A feature labeled "7" falls from 38% in V1 to 15% in PPA, while local-mean Gabor energy drops from about 10% in V1–V3 to under 3% in FFA and PPA.
- The final V1 ridge regression relies more on later-added surface geometry than on the initial Gabor stage, per the chunk text.
- Contour curvature rises from 5% or less in V1–hV4 to 15% in FFA, and channel correlations rise from about 3% in V1–hV4 to about 10% in FFA and PPA.
- Color contrast peaks in hV4 and FFA, while correlated computations share 88% to 96% of the model's squared correlation.
- Leave-one-computation-out refits (Table A4, all five subjects): local-mean Gabor energy uniquely explains 1.4% to 2.0% in V1–V3 and none in FFA/PPA; surface geometry uniquely explains 0.7% to 1.5% in every area; channel correlations uniquely explain 4.9% in FFA and 1.2% in PPA versus none in V1–V3.
- In story-listening fMRI (subject UTS03, 84 scans, 157–521 volumes at 1 volume per 2 s, 95,556 voxels), iWSP performance jumps from 0.067 to 0.104 in one step by adding word-position rather than semantic features.
- Position features alone reach about 0.090, above the GPT-2 XL baseline of 0.079, and track the scan-edge timing signal at 0.97 correlation when fit on half the scans and tested on the other half.
---
## Visual cortex computation shares
**Covers:** chunk section "7 falls from 38% in V1" through Table A4 refit paragraph

| Computation | V1 / early areas | Higher areas |
|---|---|---|
| Feature "7" | 38% in V1 | 15% in PPA |
| Local-mean Gabor energy | about 10% in V1–V3 | under 3% in FFA and PPA |
| Contour curvature | 5% or less in V1–hV4 | 15% in FFA |
| Channel correlations | about 3% in V1–hV4 | about 10% in FFA and PPA |
| Color contrast | — | peaking in hV4 and FFA |

- Verbatim claim: "the final V1 ridge regression relies more on later-added surface geometry than on the initial Gabor stage."
- Correlated computations "share 88% to 96% of the model's squared correlation."
- Verification by "refitting the ridge regression without each computation (Table A4): in all five subjects, local-mean Gabor energy uniquely explains 1.4% to 2.0% in V1–V3 and none in FFA and PPA, local-mean surface geometry uniquely explains 0.7% to 1.5% in every area, and channel correlations uniquely explain 4.9% in FFA and 1.2% in PPA versus none in V1–V3."

## Story-listening fMRI confound (section 4.2)
**Covers:** chunk section 4.2 including experimental setup, confound, Figure 4, trimming, and model interpretation

- Data: "two recent studies," fMRI from "three subjects listening to more than 20 hours of narrative stories from podcasts"; analyzed subject UTS03 across "84 story scans, each 157 to 521 volumes long at one volume per 2 s (one TR)"; "Each scan covers 95,556 voxels"; preprocessed release "z-scores every voxel within each scan and has already removed 20 TRs per scan."
- Search: "fits ridge regression on 8 stories and evaluates it on 3 other stories" (visible set, seen every iteration); hidden set of "10 other stories, drawn at random and never seen by the agent, with ridge regression still fit on the original 8 stories."
- Runner: "iWSP with Claude Opus 4.7" with a fixed evaluator that "(i) aligns the features to the TRs, (ii) adds delays of one to four TRs for the slow hemodynamic response, (iii) fits ridge regression and (iv) returns the mean correlation across voxels on the visible stories."
- Input: "For every word in a story, the model is fed the word and the 10 words before it, and returns one feature vector per word."
- Baseline: "GPT-2 XL" hidden state of "the final token at layer 24 out of 48 (chosen via cross-validation over the layers 12, 24, and 36)," scoring "0.079 correlation."
- Jump: "performance suddenly jumps from 0.067 to 0.104 in a single step"; the added features "do not encode a word's semantic content, but rather only its position in the story"; "position features alone reach about 0.090, above even the strong GPT-2 XL black-box baseline."
- Signal: averaged response "starts abnormally high and ends abnormally low compared to the rest of the scan (Fig. 4b, black line); this signal appears in all three subjects (Fig. A8)"; position features "follow this average response curve at a correlation of 0.97" (fit to half the scans, tested on the other half), and "the jump they cause also appears on the hidden set (Table A6)."
- Context: dataset release "removes 10 TRs at each end of every scan"; Antonello et al. noted drift "over the first minute of each scan," letting "long-context features inflate measured performance by up to 20%," corrected by excluding "the first 100 seconds of each test story."
- Recommendation: "trimming the edges of each scan (in training as well as testing) by roughly 40 TRs."
- Caveat (verbatim sense): "this dataset remains of exceptional quality and ... the many valuable conclusions drawn from it (which essentially all use word-level or short-context encoding models) stand."
- After trimming: "iWSP can still build interpretable models that focus on semantics, performing on par with GPT-2 XL embeddings (Fig. A6)"; one feature "encodes words related to mental processing or speech" (Fig. A7); "8 points along the iWSP iterations" described in "at most 200 words" suffice for "a fresh agent to rebuild each of them closely enough to achieve similar performance, including the story-position features of the first model after the jump (Fig. A9)."

## ECoG audio setup fragment (section 4.3 opening)
**Covers:** chunk section 4.3 lines through the interrupted Figure 5 caption

- iWSP "raw-waveform features" reach "similar prediction performance as Whisper" and "can explain part of the response that Whisper fails to predict"; Whisper is "a standard, pretrained speech model" and "highly performant feature space for encoding."
- Setup: "high-gamma activity at 30 Hz from 166 intracranial electrodes in one patient, recorded continuously over 7 days"; stimulus is "raw audio from the room, cut into segments of about two minutes"; ridge fit on "500 segments (about 16 hours of data)."
- Visible set: "23 consecutive segments (about 44 minutes) during which a podcast was playing"; hidden set: "another 317 speech-rich segments from the same session (about 10 hours of data)."
- Runner: "iWSP with Claude Opus 4.7, editing a model that maps the audio waveform to features"; evaluator "adds 4 time-lagged delays, shifts the features by 100 ms, fits a ridge regression for each electrode."
- Whisper features: "Whisper-large-v3 encoder features go through the same evaluator"; interpretable baseline begins with "five isolated Claude Opus 5.5 sessions" (chunk cuts off mid-sentence).
- Figure fragment mentions "20 gammatone bands," "Smoothing over 2 s and 5 s," and "100 Hz / 1 kHz / 10 kHz" axis labels, but the chunk is truncated so no values are extracted beyond these labels.
**Covers:** chunk 05-7-falls-from-38-in-v1.md, lines 1–133 (visual-cortex shares, full section 4.2, truncated section 4.3 opening)
