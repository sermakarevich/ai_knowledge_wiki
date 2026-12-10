[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Coverage vs Utilization Across Systems
**In one sentence:** RAW-RAG achieves the highest evidence coverage on both MemoryAgentBench (45.29%) and MEME (76.35%) while utilization is highest in EMem/MemU-type systems, with Tables 27–28 reporting all pairwise row-minus-column differences with paired-bootstrap 95% intervals and Holm-adjusted p-values.
## Key points
- On MemoryAgentBench, RAW-RAG coverage is 45.29% (938/2071, 95% CI [43.65, 46.93]), above Mem0 at 40.03% (829/2071, [38.29, 41.77]) and EMem at 34.72% (719/2071, [33.17, 36.26]).
- On MemoryAgentBench, utilization (conditional on covered evidence) is highest for EMem at 89.71% (645/719, [87.46, 91.87]) and MemU at 89.37% (353/395, [86.24, 92.31]), versus RAW-RAG at 84.43% (792/938, [82.15, 86.66]).
- On MEME, RAW-RAG coverage is 76.35% (907/1188, [74.32, 78.31]), above MemMachine at 70.37% (836/1188, [68.47, 72.23]) and Mem0 at 63.22% (751/1188, [60.41, 65.94]).
- On MEME, utilization leaders differ from coverage leaders: EMem reaches 86.55% (515/595, [83.89, 89.15]), MemU 84.20% (357/424, [80.50, 87.78]), and MemMachine 82.66% (691/836, [80.57, 84.75]), versus RAW-RAG at 73.76% (669/907, [70.98, 76.44]).
- Tables 27 and 28 report every pairwise contrast including nonsignificant ones as system-by-system matrices with a shared ordering: upper triangle is coverage and lower triangle is utilization.
- Each pairwise cell gives the row-minus-column difference in percentage points, its paired-bootstrap 95% percentile interval, and the Holm-adjusted pH, with bold differences and stars marking pH < 0.05.
- The chunk also introduces the complete-store evaluation scope: same 100 MEME episodes with 32k distractor tokens and 1,188 question IDs (494 before-phase, 694 after-phase) across Native, Complete-store, and Raw-evidence conditions using GPT-4o-mini answers.
---
## Evidence coverage and utilization by system
**Covers:** Coverage / Utilization table with % , n/N, 95% CI for MemoryAgentBench and MEME

| System | Coverage % | Coverage n/N | Coverage 95% CI | Utilization % | Utilization n/N | Utilization 95% CI |
|---|---|---|---|---|---|---|
| MemoryAgentBench |||||||
| Mem0 [4] | 40.03 | 829/2071 | [38.29, 41.77] | 82.39 | 683/829 | [79.84, 84.86] |
| EMem [59] | 34.72 | 719/2071 | [33.17, 36.26] | 89.71 | 645/719 | [87.46, 91.87] |
| MemOS [21] | 34.48 | 714/2071 | [32.83, 36.17] | 85.85 | 613/714 | [83.33, 88.30] |
| EverMemOS [10] | 25.11 | 520/2071 | [23.56, 26.65] | 80.00 | 416/520 | [76.60, 83.30] |
| MemMachine [49] | 21.54 | 446/2071 | [19.99, 23.08] | 84.30 | 376/446 | [80.89, 87.59] |
| MemU [31] | 19.07 | 395/2071 | [17.62, 20.57] | 89.37 | 353/395 | [86.24, 92.31] |
| RAW-RAG | 45.29 | 938/2071 | [43.65, 46.93] | 84.43 | 792/938 | [82.15, 86.66] |
| MEME |||||||
| MemMachine [49] | 70.37 | 836/1188 | [68.47, 72.23] | 82.66 | 691/836 | [80.57, 84.75] |
| Mem0 [4] | 63.22 | 751/1188 | [60.41, 65.94] | 65.51 | 492/751 | [62.28, 68.83] |
| MemOS [21] | 62.12 | 738/1188 | [59.59, 64.65] | 66.67 | 492/738 | [63.99, 69.37] |
| EMem [59] | 50.08 | 595/1188 | [47.90, 52.31] | 86.55 | 515/595 | [83.89, 89.15] |
| EverMemOS [10] | 47.64 | 566/1188 | [44.87, 50.42] | 76.86 | 435/566 | [73.64, 79.96] |
| MemU [31] | 35.69 | 424/1188 | [33.33, 38.05] | 84.20 | 357/424 | [80.50, 87.78] |
| RAW-RAG | 76.35 | 907/1188 | [74.32, 78.31] | 73.76 | 669/907 | [70.98, 76.44] |

## Pairwise contrasts: Tables 27 and 28
**Covers:** Tables 27 and 28 report every pairwise contrast, including nonsignificant ones

> "Tables 27 and 28 report every pairwise contrast, including nonsignificant ones, as system-by-system matrices with a shared ordering. The upper triangle reports coverage and the lower triangle utilization. Each cell gives the row-minus-column difference in percentage points, its paired-bootstrap 95% percentile interval, and the Holm-adjusted pH , from top to bottom. Bold differences and stars mark pH < 0.05."

Table conventions verbatim from chunk:

> "Table 27 | Pairwise differences in MemoryAgentBench evidence coverage (upper triangle, blue) and utilization (lower triangle, gray). Each cell lists the row-minus-column difference in percentage points (pp), its paired-bootstrap 95% confidence interval (CI), and the Holm-adjusted p-value pH . Bold and ∗ mark pH < 0.05, with correction over 21 pairs per metric. MemMach. [49] denotes MemMachine [49]."

> "Table 28 | Pairwise differences in MEME evidence coverage (upper triangle, blue) and utilization (lower triangle, gray). Each cell lists the row-minus-column difference in percentage points (pp), its paired episode-bootstrap 95% confidence interval (CI), and the Holm-adjusted p-value pH . Bold and ∗ mark pH < 0.05, with correction over 21 pairs per metric. MemMach. [49] denotes MemMachine [49]."

Selected pairwise differences (row-minus-column, pp [95% CI], pH):

MemoryAgentBench coverage (upper triangle, Table 27):
- Mem0 − EMem: +5.31* [+3.43,+7.19], 4.96 × 10−7
- Mem0 − MemOS: +5.55* [+3.77,+7.34], 2.91 × 10−7
- Mem0 − EverMemOS: +14.92* [+12.99,+16.85], 5.02 × 10−46
- Mem0 − MemMachine: +18.49* [+16.37,+20.57], 3.12 × 10−54
- Mem0 − MemU: +20.96* [+18.98,+22.89], 3.47 × 10−67
- Mem0 − RAW-RAG: −5.26* [−7.39,−3.14], 9.84 × 10−6
- EMem − MemOS: +0.24 [−1.64,+2.12], 0.853 (nonsignificant)

MemoryAgentBench utilization (lower triangle, Table 27):
- EMem − Mem0: +7.32* [+4.43,+10.22], 0.00084
- MemOS − Mem0: +3.47 [+0.54,+6.41], 0.225 (nonsignificant)
- MemOS − EMem: −3.85 [−6.76,−0.94], 0.124 (nonsignificant)
- RAW-RAG − EMem: −5.27* [−7.92,−2.62], 0.00216

MEME coverage (upper triangle, Table 28):
- Mem0 − EMem: +13.13* [+9.98,+16.22], 0.00084
- Mem0 − MemOS: +1.09 [−1.51,+3.66], 0.432 (nonsignificant)
- Mem0 − MemMachine: −7.15* [−10.03,−4.28], 0.00084
- Mem0 − RAW-RAG: −13.13* [−15.95,−10.35], 0.00084
- MemMachine − RAW-RAG: −5.98* [−7.65,−4.34], 0.00084
- MemU − RAW-RAG: −40.66* [−43.70,−37.60], 0.00084

MEME utilization (lower triangle, Table 28):
- EMem − Mem0: +21.04* [+16.94,+25.08], 0.00084
- MemOS − EMem: −19.89* [−23.18,−16.55], 0.00084
- MemMachine − Mem0: +17.14* [+13.10,+21.11], 0.00084
- RAW-RAG − Mem0: +8.25* [+3.52,+12.90], 0.00512
- RAW-RAG − EverMemOS: −3.10 [−7.01,+0.89], 0.504 (nonsignificant)

## Complete-store evaluation scope (adjacent context in chunk)
**Covers:** A.5.2 Complete-store evaluation — Evaluation scope and packing-cap sensitivity intro

> "Evaluation scope. The diagnostic covers the same 100 MEME episodes with 32k distractor tokens and 1,188 question IDs in every condition: 494 before-phase and 694 after-phase questions."

> "Native (N) uses the designated system's ordinary retrieval and reader path. Complete-store (C) replaces native retrieval with privileged selection over the exported persisted representations, subject to the phase/provenance rules in Appendix C.5, and adds a task-aware reader policy."

> "Raw evidence (R) selects original support sessions with the same gold signals and task policy. All three columns use GPT-4o-mini answers; Overall is the macro-average of the six after-phase task accuracies, including the benchmark's before-pass gate for Del, Cas, and Abs. The repeated R column reports one shared raw-evidence run."

> "Packing-cap sensitivity. To test whether the nominal 5,000-token packing ceiling drives the complete-store results, we repeat the diagnostic with that ceiling removed while holding the exported candidate set, gold-informed selector, ordering, task policy, reader, and scoring fixed."

**Covers:** Coverage vs utilization comparison across systems with CIs; Tables 27–28 pairwise coverage/utilization contrasts; A.5.2 complete-store evaluation scope intro
