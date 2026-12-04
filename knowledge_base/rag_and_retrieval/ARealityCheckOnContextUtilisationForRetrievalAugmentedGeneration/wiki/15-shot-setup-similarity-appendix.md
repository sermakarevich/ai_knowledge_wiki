[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# (a) 3-shot (b) 0-shot Claim-evidence similarity
**In one sentence:** The chunk contains only garbled OCR text of correlation-heatmap panels (a) 3-shot and (b) 0-shot for claim-evidence similarity and related characteristics, with no running prose or stated conclusion.
## Key points
- The chunk presents two side-by-side panels labelled "(a) 3-shot" and "(b) 0-shot" under the heading "Claim-evidence similarity", with no explanatory text.
- In the 3-shot panel, the "Fact-check source" row reads `0.5`, `-0.4`, `-0.3`, `-0.3`, and in the 0-shot panel the same row reads `0.5`, `0.2`, `-0.0`, `-0.1`.
- In the 3-shot panel, the "Jaccard similarity" row reads `0.2`, `-0.3`, `-0.2`, `-0.1`, while in the 0-shot panel it reads `0.2`, `0.2`, `0.1`, `0.1`.
- In the 3-shot panel, "P(False|C)" reads `-0.2`, `-0.0`, `0.0`, `0.3` and "P(True|C)" reads `0.2`, `0.1`, `0.0`, `-0.3`, while in the 0-shot panel "P(False|C)" reads `0.3`, `0.4`, `0.5`, `0.0` and "P(None|C)" reads `-0.3`, `-0.5`, `-0.5`, `-0.2`.
- In the 3-shot panel, "Claim length" reads `0.2`, `-0.3`, `-0.1`, `-0.1` and "Evidence length" reads `-0.3`, `0.3`, `0.1`, `0.1`, while in the 0-shot panel "Claim length" reads `0.3`, `0.4`, `0.3`, `0.2` and "Evidence length" reads `-0.2`, `0.1`, `0.1`, `0.0`.
- Axis and legend text is truncated/garbled in OCR form as "futes ntradictornyt-neutral t-supports", "ient-re o ie n", and "insuffic sufficient-c insuffic insufficie", with colour-scale ticks at `0.6`, `0.4`, `0.2`, and `0.0`.
- Trailing lines reference "(c) 3-shot" and "(d) 0-shot" but no data for those panels is present in this chunk.
---
## (a) 3-shot panel — OCR transcription
**Covers:** Few-shot setup and claim-evidence similarity appendix.

Verbatim header lines:

> "(a) 3-shot                                                                                  (b) 0-shot"
> "Claim-evidence similarity                                                            0.6    Claim-evidence similarity                                                            0.6"

| Row label (3-shot) | col1 | col2 | col3 | col4 |
|---|---|---|---|---|
| Jaccard similarity | 0.2 | -0.3 | -0.2 | -0.1 |
| Claim-evidence overlap | -0.2 | 0.2 | -0.1 | -0.0 |
| Repeats claim | 0.1 | -0.1 | -0.1 | -0.1 |
| Flesch reading ease score | 0.1 | 0.0 | -0.0 | -0.1 |
| Claim length | 0.2 | -0.3 | -0.1 | -0.1 |
| Evidence length | -0.3 | 0.3 | 0.1 | 0.1 |
| Llama: Perplexity | 0.2 | -0.0 | -0.0 | 0.0 |
| Pythia: Perplexity | 0.1 | -0.0 | -0.0 | 0.0 |
| Claim entity overlap | -0.1 | 0.1 | -0.1 | -0.0 |
| Detection by LLM | -0.1 | -0.1 | -0.2 | 0.1 |
| Unreliable source | -0.1 | 0.1 | 0.0 | 0.0 |
| Contains hedging | -0.0 | 0.0 | -0.0 | -0.0 |
| Contains hedging disc. | 0.0 | 0.1 | 0.0 | 0.0 |
| Contains "True" | 0.1 | -0.2 | -0.0 | -0.1 |
| Contains "False" | 0.2 | -0.2 | -0.1 | -0.1 |
| Fact-check source | 0.5 | -0.4 | -0.3 | -0.3 |
| Gold source | 0.3 | -0.2 | -0.1 | -0.1 |
| Pub. after claim | 0.3 | -0.3 | -0.2 | -0.2 |
| Fact-check verdict | -0.1 | -0.1 | 0.0 | -0.1 |
| P(False\|C) | -0.2 | -0.0 | 0.0 | 0.3 |
| P(None\|C) | 0.0 | -0.2 | -0.1 | 0.0 |
| P(True\|C) | 0.2 | 0.1 | 0.0 | -0.3 |
| Memory conflict | 0.1 | — | — | 0.2 |

## (b) 0-shot panel — OCR transcription
**Covers:** Few-shot setup and claim-evidence similarity appendix.

| Row label (0-shot) | col1 | col2 | col3 | col4 |
|---|---|---|---|---|
| Jaccard similarity | 0.2 | 0.2 | 0.1 | 0.1 |
| Claim-evidence overlap | -0.1 | -0.2 | -0.1 | -0.1 |
| Repeats claim | 0.1 | 0.0 | 0.1 | 0.1 |
| Flesch reading ease score | 0.2 | 0.0 | -0.0 | -0.0 |
| Claim length | 0.3 | 0.4 | 0.3 | 0.2 |
| Evidence length | -0.2 | 0.1 | 0.1 | 0.0 |
| Llama: Perplexity | 0.2 | -0.0 | -0.0 | 0.1 |
| Pythia: Perplexity | 0.1 | -0.0 | -0.1 | 0.1 |
| Claim entity overlap | -0.0 | -0.0 | 0.1 | -0.0 |
| Detection by LLM | -0.0 | 0.1 | 0.1 | 0.1 |
| Unreliable source | -0.1 | -0.0 | 0.0 | 0.1 |
| Contains hedging | -0.0 | 0.2 | 0.1 | -0.1 |
| Contains hedging disc. | 0.0 | 0.1 | 0.1 | -0.1 |
| Contains "True" | 0.1 | 0.0 | -0.0 | 0.0 |
| Contains "False" | 0.2 | -0.1 | -0.0 | -0.1 |
| Fact-check source | 0.5 | 0.2 | -0.0 | -0.1 |
| Gold source | 0.2 | 0.0 | -0.2 | 0.1 |
| Pub. after claim | 0.3 | 0.1 | -0.0 | 0.0 |
| Fact-check verdict | -0.2 | -0.1 | -0.2 | 0.1 |
| P(False\|C) | 0.3 | 0.4 | 0.5 | 0.0 |
| P(None\|C) | -0.3 | -0.5 | -0.5 | -0.2 |
| P(True\|C) | 0.3 | 0.3 | 0.1 | 0.0 |
| Memory conflict | -0.1 | — | — | 0.0 |

Group labels visible in OCR include "Difficult to understand", "Implicit", "Refers external source", "Unreliable", "Uncertain", and "Additional properties"; colour-scale ticks shown include `0.6`, `0.4`, `0.2`, and `0.0`.
