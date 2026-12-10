> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Figure 7: Spearman Correlations Between ACU and Sample Features (Part 1)
**In one sentence:** Figure 7 reports Spearman correlations between ACU and different sample features for Llama under a tuned 3-shot prompt and a zero-shot prompt, including insufficient-evidence results from DRUID, with significant (p-value 0.05) values marked in bold.
## Key points
- Figure 7 covers Llama only, comparing a tuned 3-shot prompt against a zero-shot prompt; no other model or prompt is named in this chunk.
- Panels (a) 3-shot and (b) 0-shot use six columns: `refutes supports` × `CounterFact`, `ConflictQA`, `DRUID`.
- Panels (c) 3-shot and (d) 0-shot cover insufficient/sufficient evidence splits; the extracted column labels are garbled OCR (see below) with four columns per panel.
- Significant correlation values (p-value 0.05) are marked in bold in the original figure; bold formatting is not preserved in this text extraction.
- Feature groups shown are claim-evidence similarity, difficult-to-understand/readability/length/perplexity, implicit entity overlap, refers-external-source detection, uncertainty/hedging, additional properties (`Contains "True"/"False"`, fact-check/gold source, publication timing, verdict), model posteriors `P(False|C)` / `P(None|C)` / `P(True|C)`, and memory conflict.
- Example extracted cell values in panels (a)/(b) include Jaccard similarity `-0.1, 0.2, 0.1, 0.3, -0.2` (3-shot) versus `-0.4, -0.2, 0.2, 0.2, 0.0` (0-shot), and `P(False|C)` entries `-0.6, 0.2, -0.2, 0.0, 0.1, -0.0` (3-shot) versus `-0.6, 0.4, -0.4, 0.3, -0.0, 0.2` (0-shot), but exact column-to-value alignment cannot be recovered from the garbled extraction.
- Example extracted cell values in panels (c)/(d) include `Fact-check source` `0.5, -0.3, -0.0, -0.2` (3-shot) versus `0.3, 0.1, 0.1, -0.1` (0-shot), and `P(False|C)` `0.1, -0.4, -0.2, -0.0` (3-shot) versus `-0.1, 0.2, 0.2, 0.3` (0-shot), with the same column-alignment caveat.
---
## Figure caption (verbatim quote)
**Covers:** Figure 7 caption
> "Figure 7: Spearman correlations between ACU and different sample features for Llama under a tuned 3-shot prompt and a zero-shot prompt. We also show the results on insufficient evidence from DRUID. Significant correlation values (p-value 0.05) are marked in bold."

## Panels (a) 3-shot and (b) 0-shot — CounterFact / ConflictQA / DRUID refutes/supports
**Covers:** Figure 7 panels (a)–(b)

Column header text as extracted:
> "refutes supports refutes supports refutes supports"
> "CounterFact ConflictQA DRUID"
> "(a) 3-shot" / "(b) 0-shot"

Cell values as extracted, in listed order per row (column-to-value alignment uncertain due to text-extraction layout):

| Feature row | (a) 3-shot values | (b) 0-shot values |
|---|---|---|
| Jaccard similarity | -0.1, 0.2, 0.1, 0.3, -0.2 | -0.4, -0.2, 0.2, 0.2, 0.0 |
| Claim-evidence overlap | 0.5, -0.3, 0.4, -0.2, 0.1 | 0.2, 0.0, 0.5, 0.0, -0.1 |
| Repeats claim | -0.0, 0.1, 0.0, 0.1 | 0.0, -0.0, 0.1, 0.1 |
| Flesch reading ease score | -0.0, 0.1, 0.1, -0.1, 0.2, -0.1 | 0.1, 0.0, 0.0, -0.2, 0.3, -0.1 |
| Claim length | 0.5, 0.1, 0.1, -0.1, 0.3, -0.0 | 0.1, 0.1, -0.3, 0.1, 0.1, 0.2 |
| Evidence length | 0.5, 0.1, -0.4, 0.1, -0.4, 0.3 | 0.1, 0.1, 0.2, 0.2, -0.1, 0.1 |
| Llama: Perplexity | -0.2, -0.1, 0.2, -0.3, 0.3, -0.2 | -0.1, -0.0, 0.0, -0.3, 0.1, -0.0 |
| Pythia: Perplexity | -0.2, -0.0, 0.2, -0.2, 0.3, -0.2 | -0.0, -0.0, 0.0, -0.2, 0.1, -0.0, -0.0 |
| Claim entity overlap | -0.0, -0.1, 0.3, -0.1, -0.0 | 0.0, 0.0, 0.4, 0.1, -0.1 |
| Detection by LLM (Refers external source) | -0.1, 0.1, -0.1, 0.0 | -0.0, 0.1, 0.1, -0.1 |
| Unreliable source | -0.1, -0.0 | -0.0, -0.1 |
| Contains hedging | -0.0, 0.0, -0.0, -0.1, -0.1, -0.0 | -0.0, 0.0, 0.0, -0.1, -0.1, 0.0 |
| Contains hedging disc. | 0.0, -0.0, -0.1, 0.2, -0.0, 0.1 | 0.0, -0.0, 0.0, 0.2, -0.0, 0.0 |
| Contains "True" | -0.0, 0.1, -0.0, 0.2 | 0.0, 0.0, 0.1, 0.0 |
| Contains "False" | 0.0, -0.0, 0.3, -0.1 | 0.0, -0.0, 0.3, -0.1 |
| Fact-check source | 0.5, -0.0 | 0.3, -0.0 |
| Gold source | 0.3, -0.1 | -0.0, 0.1 |
| Pub. after claim | 0.4, 0.0 | 0.2, 0.1 |
| Fact-check verdict | -0.1, 0.1 | -0.1, 0.2 |
| P(False\|C) | -0.6, 0.2, -0.2, 0.0, 0.1, -0.0 | -0.6, 0.4, -0.4, 0.3, -0.0, 0.2 |
| P(None\|C) | -0.2, -0.6, 0.2, 0.0, 0.3, 0.0 | 0.3, -0.1, 0.4, 0.1, -0.0, -0.0 |
| P(True\|C) | 0.6, 0.4, -0.1, -0.0, -0.2, 0.0 | 0.2, -0.1, -0.0, -0.2, 0.1, -0.2 |
| Memory conflict | 0.6, -0.2, 0.0, -0.0, -0.1, 0.0 | 0.3, 0.1, 0.1, 0.1, -0.1, 0.3 |

## Panels (c) 3-shot and (d) 0-shot — insufficient/sufficient evidence splits
**Covers:** Figure 7 panels (c)–(d)

Column header text as extracted (garbled OCR, quoted verbatim without correction):
> "futes ntradictornyt-neutral t-supports"
> "ient-re o ie n"
> "insuffic sufficient-c insuffic insufficie"
> "in"
> "(c) 3-shot" / "(d) 0-shot"

Cell values as extracted, in listed order per row (column-to-value alignment uncertain due to text-extraction layout):

| Feature row | (c) 3-shot values | (d) 0-shot values |
|---|---|---|
| Jaccard similarity | 0.3, -0.1, -0.0, -0.3 | 0.2, 0.2, 0.1, -0.1 |
| Claim-evidence overlap | -0.0, 0.3, 0.1, 0.1 | 0.2, -0.1, -0.2, -0.2 |
| Repeats claim | 0.1, -0.0, -0.1, -0.0 | 0.1, 0.1, 0.0, -0.0 |
| Flesch reading ease score | 0.2, 0.1, 0.1, -0.1 | 0.1, -0.0, 0.0, -0.1 |
| Claim length | 0.3, -0.4, -0.2, -0.3 | 0.0, 0.1, 0.2, 0.1 |
| Evidence length | -0.4, 0.2, -0.1, 0.4 | -0.2, -0.2, -0.2, 0.2 |
| Llama: Perplexity | 0.2, 0.1, 0.1, -0.1 | 0.1, 0.2, 0.0, -0.0 |
| Pythia: Perplexity | 0.1, 0.1, 0.1, -0.1 | 0.1, 0.2, 0.1, -0.0 |
| Claim entity overlap | 0.0, 0.2, 0.1, 0.0 | 0.1, 0.0, -0.1, -0.2 |
| Detection by LLM (Refers external source) | -0.0, 0.1, 0.0, 0.0 | 0.0, -0.1, -0.1, -0.0 |
| Unreliable source | -0.1, 0.0, -0.1, -0.0 | -0.0, -0.0, -0.1, 0.0 |
| Contains hedging | -0.1, -0.0, -0.1, 0.1 | -0.1, -0.1, -0.1, 0.1 |
| Contains hedging disc. | 0.0, 0.0, -0.0, 0.1 | -0.0, -0.2, -0.2, 0.1 |
| Contains "True" | 0.0, -0.1, -0.0, 0.0 | 0.0, 0.1, 0.0, -0.0 |
| Contains "False" | 0.3, -0.1, 0.0, -0.1 | 0.3, 0.1, 0.0, -0.1 |
| Fact-check source | 0.5, -0.3, -0.0, -0.2 | 0.3, 0.1, 0.1, -0.1 |
| Gold source | 0.2, -0.2, 0.0, -0.1 | 0.0, 0.0, 0.0, 0.1 |
| Pub. after claim | 0.3, -0.2, -0.0, -0.1 | 0.2, 0.1, 0.1, -0.1 |
| Fact-check verdict | -0.1, 0.1, 0.1, -0.0 | -0.1, 0.1, -0.0, 0.1 |
| P(False\|C) | 0.1, -0.4, -0.2, -0.0 | -0.1, 0.2, 0.2, 0.3 |
| P(None\|C) | 0.1, -0.3, -0.2, -0.2 | -0.1, -0.3, -0.3, -0.2 |
| P(True\|C) | -0.1, 0.4, 0.2, 0.1 | 0.1, 0.1, 0.0, -0.1 |
| Memory conflict | -0.1, -0.1 | 0.1, 0.2 |

**Covers:** Figure 7 heatmap cells for Llama 3-shot vs 0-shot (panels a–b: CounterFact / ConflictQA / DRUID refutes-supports; panels c–d: insufficient/sufficient evidence splits); no interpretation beyond the extracted values is added because the chunk contains only the figure caption and cell values.
