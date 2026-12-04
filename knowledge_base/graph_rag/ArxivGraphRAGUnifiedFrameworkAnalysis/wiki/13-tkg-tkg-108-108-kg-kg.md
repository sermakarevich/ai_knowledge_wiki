> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Graph-Type Results Slice — Token and Time Costs Plus LGraphRAG Variants (TKG/KG Artifact)
**In one sentence:** This chunk is a garbled extraction artifact preserving only figure/table fragments — Figure 14 and Figure 15 on graph-building token costs, Table 12 on average time/token costs by method and dataset, Table 13 on retrieved-node proportions across tree layers, and Table 14 on LGraphRAG variants — without any connected prose argument.
## Key points
- Figure 14 reports "Token cost of graph building on specific QA datasets" split as (a) HotpotQA, (b) ALCE, (c) token costs on HotpotQA, and (d) token costs on ALCE, broken by Tree/KG/TKG/RKG and prompt vs completion tokens.
- Figure 15 reports "Proportion of the token costs for prompt and completion in graph building stage across all datasets" for (a) MultihopQA, (b) Quality, (c) PopQA, (d) MusiqueQA, (e) Mix, (f) Agriculture, (g) CS, and (h) Legal, broken by Tree/KG/TKG/RKG and prompt vs completion tokens.
- Table 12 reports "The average time and token costs of all methods on specific QA datasets" across MultihopQA, Quality, PopQA, MusiqueQA, HotpotQA, and ALCE for 13 methods from ZeroShot to RAPTOR.
- Table 12 shows ToG and KGP are the slowest/most token-heavy on several datasets (e.g., ToG 69.74 s / 16,859.6 tokens on MultihopQA; KGP 105.09 s / 9,326.6 tokens on ALCE), while ZeroShot, VanillaRAG, HippoRAG, LGraphRAG, and RAPTOR are among the fastest per row.
- Table 12 marks G-retriever, ToG, and KGP entries on HotpotQA as "—" (missing), while all other listed methods have time/token values on HotpotQA and ALCE.
- Table 13 reports "Proportion of retrieved nodes across tree layers" with layer 0 dominating (59.3% MultihopQA, 76.8% Quality, 76.1% PopQA, 69.3% MusiqueQA, 89.7% HotpotQA, 90.6% ALCE), layer 1 next (27.5%, 18.7%, 16.5%, 28.1%, 9.5%, 8.8%), and layer >1 smallest (13.2%, 4.5%, 7.4%, 2.6%, 0.8%, 0.6%).
- Table 14 defines "Descriptions of the different variants of LGraphRAG": LGraphRAG (Entity, Relationship, Community, Chunk; no new retrieval strategy), GraphRAG-ER (Entity, Relationship; no), GraphRAG-CC (Community, Chunk; no), VGraphRAG-CC (Community, Chunk; yes), VGraphRAG (Entity, Relationship, Community, Chunk; yes).
---
## Figure 14 — Token cost of graph building on specific QA datasets
**Covers:** Figure 14 panels (a)–(d)

Verbatim caption present in chunk:

> Figure 14: Token cost of graph building on specific QA datasets.

Panels as labeled in chunk:

| Panel | Label in chunk |
|---|---|
| (a) | HotpotQA |
| (b) | ALCE |
| (c) | The token costs on HotpotQA |
| (d) | The token costs on ALCE |

Legends/axes preserved in fragment: graph types `Tree`, `KG`, `TKG`, `RKG`; token-cost axes include values `7`, `10`, `106`, `108`; panels (c)–(d) use "Token cost proportion (%)" over `0 20 40 60 80 100` split by "Prompt token" vs "Completion token". No interpretable comparison values survive beyond these labels.

## Figure 15 — Proportion of prompt vs completion token costs in graph building
**Covers:** Figure 15 panels (a)–(h)

Verbatim caption present in chunk:

> Figure 15: Proportion of the token costs for prompt and completion in graph building stage across all datasets.

Panels as labeled in chunk:

| Panel | Label in chunk |
|---|---|
| (a) | MultihopQA |
| (b) | Quality |
| (c) | PopQA |
| (d) | MusiqueQA |
| (e) | Mix |
| (f) | Agriculture |
| (g) | CS |
| (h) | Legal |

Legends/axes preserved in fragment: graph types `Tree`, `KG`, `TKG`, `RKG`; x-axis "Token usage proportion (%)" over `0 20 40 60 80 100` split by "Prompt token" vs "Completion token". No numeric proportions survive in the text fragment.

## Table 12 — Average time and token costs by method
**Covers:** Table 12, all methods × MultihopQA / Quality / PopQA / MusiqueQA / HotpotQA / ALCE

Verbatim title present in chunk:

> Table 12: The average time and token costs of all methods on specific QA datasets.

| Method | MultihopQA (time, token) | Quality (time, token) | PopQA (time, token) | MusiqueQA (time, token) | HotpotQA (time, token) | ALCE (time, token) |
|---|---|---|---|---|---|---|
| ZeroShot | 3.23 s, 270.3 | 1.47 s, 169.1 | 1.17 s, 82.2 | 1.73 s, 137.8 | 1.51 s, 125.0 | 2.41 s, 177.2 |
| VanillaRAG | 2.35 s, 3,623.4 | 2.12 s, 4,502.0 | 1.41 s, 644.1 | 1.31 s, 745.4 | 1.10 s, 652.0 | 1.04 s, 849.1 |
| G-retriever | 6.87 s, 1,250.0 | 5.18 s, 985.5 | 37.51 s, 3,684.5 | 31.21 s, 3,260.5 | —, — | 101.16 s, 5,096.1 |
| ToG | 69.74 s, 16,859.6 | 37.03 s, 10,496.4 | 42.02 s, 11,224.2 | 53.55 s, 12,480.8 | —, — | 34.94 s, 11,383.2 |
| KGP | 38.86 s, 13,872.2 | 35.76 s, 14,092.7 | 37.49 s, 6,738.9 | 39.82 s, 7,555.8 | —, — | 105.09 s, 9,326.6 |
| DALK | 28.03 s, 4,691.5 | 13.23 s, 2,863.6 | 16.33 s, 2,496.5 | 17.48 s, 3,510.9 | 21.33 s, 3,989.7 | 17.04 s, 4,071.9 |
| LLightRAG | 19.28 s, 5,774.1 | 15.76 s, 5,054.5 | 10.71 s, 2,447.5 | 13.95 s, 3,267.6 | 13.94 s, 3,074.2 | 10.34 s, 4,427.9 |
| GLightRAG | 18.37 s, 5,951.5 | 15.97 s, 5,747.3 | 12.10 s, 3,255.6 | 15.20 s, 3,260.8 | 13.95 s, 3,028.7 | 13.02 s, 4,028.1 |
| HLightRAG | 19.31 s, 7,163.2 | 21.49 s, 6,492.5 | 17.71 s, 5,075.8 | 20.93 s, 5,695.3 | 19.58 s, 4,921.7 | 16.55 s, 6,232.3 |
| FastGraphRAG | 7.17 s, 5,874.8 | 3.48 s, 6,138.9 | 13.25 s, 6,157.0 | 15.19 s, 6,043.5 | 28.71 s, 6,029.8 | 25.82 s, 6,010.9 |
| HippoRAG | 3.46 s, 3,261.1 | 3.03 s, 3,877.6 | 2.32 s, 721.3 | 2.69 s, 828.4 | 3.12 s, 726.4 | 2.94 s, 858.2 |
| LGraphRAG | 2.98 s, 6,154.9 | 3.77 s, 6,113.7 | 1.72 s, 4,325.2 | 2.66 s, 4,675.7 | 2.05 s, 4,806.2 | 2.11 s, 5,441.1 |
| RAPTOR | 3.18 s, 3,210.0 | 2.46 s, 4,140.7 | 1.36 s, 1,188.3 | 1.85 s, 1,742.9 | 1.48 s, 757.6 | 1.54 s, 793.6 |

## Table 13 — Proportion of retrieved nodes across tree layers
**Covers:** Table 13, layers 0 / 1 / >1 × six datasets

Verbatim title present in chunk:

> Table 13: Proportion of retrieved nodes across tree layers.

| Layer | MultihopQA | Quality | PopQA | MusiqueQA | HotpotQA | ALCE |
|---|---|---|---|---|---|---|
| 0 | 59.3% | 76.8% | 76.1% | 69.3% | 89.7% | 90.6% |
| 1 | 27.5% | 18.7% | 16.5% | 28.1% | 9.5% | 8.8% |
| >1 | 13.2% | 4.5% | 7.4% | 2.6% | 0.8% | 0.6% |

## Table 14 — LGraphRAG variants
**Covers:** Table 14, variant names × retrieval elements × new-retrieval strategy

Verbatim title present in chunk:

> Table 14: Descriptions of the different variants of LGraphRAG.

| Name | Retrieval elements | New retrieval strategy |
|---|---|---|
| LGraphRAG | Entity, Relationship, Community, Chunk | ✗ |
| GraphRAG-ER | Entity, Relationship | ✗ |
| GraphRAG-CC | Community, Chunk | ✗ |
| VGraphRAG-CC | Community, Chunk | ✓ |
| VGraphRAG | Entity, Relationship, Community, Chunk | ✓ |

## Residual fragment
**Covers:** Trailing garbled lines 68–72

The chunk ends with detached axis fragments ("Prompt token / Completion token", "104", "103") with no associated caption or claim; they are not interpreted.
