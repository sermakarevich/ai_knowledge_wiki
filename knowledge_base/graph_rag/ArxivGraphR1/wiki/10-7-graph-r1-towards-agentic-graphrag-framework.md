[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# 7 Graph-R1: Towards Agentic GraphRAG Framework
**In one sentence:** This chunk contains only garbled OCR text of Figure 6 (time/cost table on 2Wiki and generation evaluations) and Figure 7 (step-wise response length, interaction turns, and efficiency comparison on HotpotQA), with no readable prose argument.
## Key points
- The chunk body is garbled figure/table OCR, not prose, so no full argument can be reconstructed from it alone.
- A legible table header lists Knowledge Construction columns (TP1KT, CP1MT, #Node, #Edge) and Retrieval & Generation columns (TPQ, CP1KQ, F1).
- The legible `Graph-R1 (7B) (ours)` table row reads approximately `5.69 s`, `2.81 $`, `120,499` nodes, `98,073` edges, `7.0 s`, `0 $`, and F1 `65.0`.
- Other legible table rows include NaiveGeneration, StandardRAG, GraphRAG, LightRAG, PathRAG, HippoRAG2, and HyperGraphRAG, but their cell values are fragmented by OCR column mixing.
- Figure 6(b) appears to be a generation-evaluation radar/bar chart mentioning Overall, Factuality, Comprehensiveness, Coherence, Knowledge-ability, Correctness, Relevance, and Diversity.
- Figure 7 is captioned "Step-wise response length & turns of interaction, and efficiency comparison on HotpotQA" with panels (a) Response Length vs Step, (b) Turns of Interaction vs Step, and (c) Efficiency Comparison (F1 Score vs Average Content Length).
- Figure 7 legends mention Graph-R1 (1.5B/3B/7B), R1-Searcher, Search-R1, R1, SFT, NaiveGeneration, StandardRAG, GraphRAG, LightRAG, PathRAG, HippoRAG2, and HyperGraphRAG, but exact curve values are not recoverable from the OCR text.
---
## Figure 6(a) — Time and cost comparison table (2Wiki, OCR-garbled)
**Covers:** Figure 6(a) table rows as extracted

| Method | Knowledge Construction (time, cost, #Node, #Edge) | Retrieval & Generation (time, cost, F1) |
|---|---|---|
| NaiveGeneration | 0s, 0$, -, - | 3.7 s, 0.16 $, 17.0 |
| StandardRAG | 0s, 0$, -, - | 4.1 s, 1.35 $, 22.3 |
| GraphRAG | 8.04 s, 3.35 $, 7,771, 4,863 | 7.4 s, 3.97 $, 16.0 |
| LightRAG | 6.84 s, 4.07 $, 59,197, 24,596 | 12.2 s, 8.11 $, 16.6 |
| PathRAG | 6.84 s, 4.07 $, 59,197, 24,596 | 15.8 s, 8.28 $, 12.4 |
| HippoRAG2 | 3.25 s, 1.26 $, 11,819, 40,654 | 8.8 s, 7.68 $, 16.3 |
| HyperGraphRAG | 6.76 s, 4.14 $, 173,575, 114,426 | 9.6 s, 8.76 $, 21.1 |
| Graph-R1 (7B) (ours) | 5.69 s, 2.81 $, 120,499, 98,073 | 7.0 s, 0 $, 65.0 |

Note: column alignment is reconstructed from fragmented OCR lines; values are transcribed as printed in the chunk and may contain OCR errors.

## Figure 6(b) — Generation evaluations (OCR-garbled)
**Covers:** Figure 6(b) caption and axis/label fragments

- Caption fragment: "Figure 6. (a) Time & Cost Comparisons on 2Wiki. (b) Generation Evaluations."
- Legible dimension labels: Overall, Factuality, Comprehensiveness, Logical Coherence, Knowledge-ability, Correctness, Relevance, Diversity.
- Legible numeric fragments (unattributable to specific methods due to OCR mixing): 100, 90, 82.4, 80, 86.6, 70, 83.2, 70.3, 74.3, 60, 59.2, 59.4, 41.1, 51.7, 58.8, 60.9, 72.0, 84.8, 88.5, 78.8, 65.3, 45.7, 70.5, 67.5, 80.3, 86.9, 95.2.
- Legible legend fragments: NaiveGeneration, StandardRAG, HyperGraphRAG, R1 (7B), Search-R1 (7B), R1-Searcher (7B), Graph-R1 (7B) (ours).

## Figure 7 — Response length, turns, and efficiency on HotpotQA (OCR-garbled)
**Covers:** Figure 7 caption, axes, and legend fragments

- Caption fragment: "Figure 7. Step-wise response length & turns of interaction, and efficiency comparison on HotpotQA."
- Panel (a): "Response Length" vs "Step" (x-axis ticks 5, 10, 15, 20, 25, 30, 35, 40; y-axis ticks 500, 1000, 1500, 2000, 2500, 3000).
- Panel (b): "Turns" of Interaction vs "Step" (y-axis ticks 1.00, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0; x-axis ticks 5, 10, 15, 20, 25, 30, 35, 40).
- Panel (c): "Efficiency Comparison", "F1 Score" (10–70) vs "Average Content Length" (0–2000).
- Legend fragments: Graph-R1 (ours) (1.5B/3B/7B), R1-Searcher (1.5B/3B/7B), Search-R1 (1.5B/3B/7B), R1 (1.5B/3B/7B), SFT (1.5B/3B/7B), NaiveGeneration (1.5B/3B/7B), StandardRAG (1.5B/3B/7B), GraphRAG, LightRAG, PathRAG, HippoRAG2, HyperGraphRAG.

**Covers:** chunk 10-7-graph-r1-towards-agentic-graphrag-framework (Figure 6–7 OCR fragments); planned Section 7 follow-up analysis and conclusions per plan.md
