[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evidence-length distribution and 5,000-token cap controls (Tables 21–24)
**In one sentence:** A 5,000-token evidence ceiling leaves RAW-RAG unchanged while clipping the long tails of EMem/Mem0 and most EverMemOS/MemMachine questions, yet RAW-RAG still leads on MemoryAgentBench, LoCoMo, LongMemEval, and MEME under the cap.
## Key points
- RAW-RAG stays below the 5,000-token ceiling on every question, so its mean evidence length remains 3,915.8 tokens.
- EMem and Mem0 have lower medians but long upper tails with 95th percentiles exceeding 5,000 tokens; clipping affects 511 and 500 questions respectively, reducing means to 1,417.7 and 1,961.3 tokens.
- EverMemOS and MemMachine supply much longer uncapped evidence (means 15,394.8 and 26,296.9 tokens); clipping affects 2,011 and 2,030 of 2,071 questions, reducing means to 4,160.6 and 4,479.2 tokens.
- Under the 5k cap on MemoryAgentBench with GPT-4o-mini, RAW-RAG Overall remains 48.32% (∆ 0.00) versus 44.74% for the strongest baseline in this control (Mem0), with all five baselines decreasing by 0.28–3.89 points.
- RAW-RAG budget-sensitivity reruns disable turn expansion without dropping or clipping any of the 15 selected chunks; contexts change for 41/1,540 LoCoMo, 500/500 LongMemEval, and 1,188/1,188 MEME questions.
- Capped RAW-RAG scores are 89.42% on LoCoMo (+0.35), 89.20% on LongMemEval (+1.67), and 38.21% on MEME (−1.09), exceeding the strongest non-RAG baseline by 1.30, 1.80, and 1.15 points respectively.
- Most of the LoCoMo gain comes from unchanged contexts: 41 modified contexts contribute +0.065 points while 1,499 unchanged contexts contribute +0.281 points, so reader/judge variability is included in the change.
---
## Table 21: uncapped lengths and effect of the 5,000-token ceiling
**Covers:** Table 21 distribution summary (MemoryAgentBench evidence lengths)

> "Table 21 summarizes the distribution of uncapped reader-evidence lengths and the effect of the 5,000-token ceiling."

- RAW-RAG stays below the ceiling for every question; mean remains 3,915.8 tokens.
- EMem and Mem0: lower medians but long upper tails; 95th percentiles exceed 5,000 tokens; clipping affects 511 and 500 questions; means fall to 1,417.7 and 1,961.3 tokens.
- EverMemOS and MemMachine: uncapped means 15,394.8 and 26,296.9 tokens; clipping affects nearly all questions (2,011 and 2,030 of 2,071); means fall to 4,160.6 and 4,479.2 tokens.
- Summary claim: "the same ceiling leaves RAW-RAG unchanged, shortens the upper tails of EMem and Mem0, and substantially reduces evidence length for most EverMemOS and MemMachine questions."

## Table 22: MemoryAgentBench with 5,000-token cap (GPT-4o-mini)
**Covers:** Table 22 — AR/TTL/LRU/CR, Overall (5k), Native, ∆

| System | AR | TTL | LRU | CR | Overall (5k) | Native | ∆ |
|---|---|---|---|---|---|---|---|
| EMem [59] | 57.60 | 45.87 | 16.94 | 30.00 | 37.60 | 38.44 | −0.84 |
| Mem0 [4] | 65.10 | 46.25 | 21.13 | 46.50 | 44.74 | 45.27 | −0.53 |
| EverMemOS [10] | 42.42 | 41.38 | 22.62 | 28.50 | 33.73 | 36.49 | −2.76 |
| MemMachine [49] | 53.55 | 23.39 | 26.13 | 23.50 | 31.64 | 35.53 | −3.89 |
| MemOS [21] | 52.72 | 46.06 | 21.83 | 15.00 | 33.90 | 34.18 | −0.28 |
| RAW-RAG | 67.85 | 47.68 | 31.74 | 46.00 | 48.32 | 48.32 | 0.00 |

AR = Accurate Retrieval; TTL = Test-Time Learning; LRU = Long-Range Understanding; CR = Conflict Resolution; Overall averages the four capabilities; Native = score before capping; ∆ = 5k minus Native in percentage points. Bold marks highest capped score per column. Mem0 [4] and MemOS [21] use earlier hosted-service configurations.

Interpretation (verbatim points):
- "RAW-RAG requires no clipping on any MemoryAgentBench source: its largest evidence input is 4,262 tokens and its Overall remains 48.32%, versus 44.74% for the strongest baseline in this control."
- "Overall scores for all five baselines decrease under the historical 5k intervention, although individual sources can improve."
- "RAW-RAG thus remains ahead under the 5k ceiling."
- "Clipping can remove useful items or disrupt their format, and all systems use their original tuning."
- "This control covers the six listed systems with GPT-4o-mini."

## RAW-RAG budget sensitivity (5k cap on LoCoMo, LongMemEval, MEME)
**Covers:** Appendix A.4.4 — frozen top-15 chunks, expansion-disabled policy, Table 23

Policy and rerun design:
- Uses main GPT-4o-mini LoCoMo and MEME conditions and GPT-4.1-mini LongMemEval condition; selected top-15 chunks and ordering frozen.
- For over-budget questions, turn expansion is disabled before any clipping; full policy in Appendix C.4; no other baseline rerun under this policy.
- Disabling expansion alone suffices for every over-budget question: all 15 chunks remain, no chunk dropped or clipped.
- Contexts change for 41 of 1,540 LoCoMo questions and all 500 LongMemEval and 1,188 MEME questions; all 3,228 answers and evaluations rerun, including 1,499 unchanged-context LoCoMo questions.
- Same reader aliases and benchmark prompts as native conditions; each answer evaluated three times (GPT-4o-mini-2024-07-18 for LoCoMo, GPT-4o-mini alias for LongMemEval, GPT-4o-2024-11-20 for MEME); evidence-token counts include formatting but exclude outer prompt and question.

Table 23 — RAW-RAG with 5,000-token cap (N = questions; Changed = contexts shortened; ∆ = 5k minus Native):

| Benchmark | N | Changed | Mean 5k tokens | Maximum | Native | 5k | ∆ |
|---|---|---|---|---|---|---|---|
| LoCoMo | 1,540 | 41 | 4,753.5 | 4,999 | 89.07 | 89.42 | +0.35 |
| LongMemEval | 500 | 500 | 4,144.4 | 4,271 | 87.53 | 89.20 | +1.67 |
| MEME | 1,188 | 1,188 | 4,173.1 | 4,273 | 39.30 | 38.21 | −1.09 |

Findings and limitations:
- Higher rerun scores on LoCoMo and LongMemEval; 1.09-point decrease on MEME.
- Relative to Table 20, mean evidence length falls by 63.5% on LongMemEval and 65.2% on MEME.
- Direct verification of rerun reader inputs confirms agreement with display policy, 5,000-token ceiling, and no recorded answer-generation errors.
- On LoCoMo, 41 modified contexts contribute +0.065 points vs +0.281 from 1,499 unchanged contexts; score changes include reader and judge variability.
- Significance and equivalence not tested; comparisons use original baseline scores and budgets.

Baseline comparison: 5k Overall exceeds strongest non-RAG baseline by 1.30 points on LoCoMo (MemMachine, 88.12), 1.80 points on LongMemEval (Memora, 87.40), and 1.15 points on MEME (MemMachine, 37.06); category results remain mixed — e.g., RAW-RAG (5k) trails EMem on LongMemEval multi-session questions and MEME aggregation, deletion, and cascades despite higher Overall.

## Table 24: category-level native vs capped RAW-RAG accuracy
**Covers:** Table 24 — LoCoMo / LongMemEval / MEME task breakdowns

LoCoMo (GPT-4o-mini; Single/Multi/Temp./Open = single-hop, multi-hop, temporal, open-domain):

| Condition | Single | Multi | Temp. | Open | Overall |
|---|---|---|---|---|---|
| Native | 94.57 | 85.93 | 82.04 | 73.61 | 89.07 |
| fixed | 95.05 | 88.06 | 80.17 | 75.00 | 89.42 |

LongMemEval (GPT-4.1-mini; S-U./S-A./S-P. = single-session user/assistant/preference; M-S. = multi-session; KU. = knowledge update; TR. = temporal reasoning):

| Condition | S-U. | S-A. | S-P. | M-S. | KU. | TR. | Overall |
|---|---|---|---|---|---|---|---|
| Native | 100.00 | 98.21 | 100.00 | 77.69 | 91.03 | 81.45 | 87.53 |
| fixed | 98.57 | 98.21 | 96.67 | 74.94 | 95.30 | 89.47 | 89.20 |

MEME (GPT-4o-mini; ER = exact recall; Agg = aggregation; Tr = tracking; Del = deletion; Cas = cascade; Abs = invalidation requiring abstention):

| Condition | ER | Agg | Tr | Del | Cas | Abs | Overall |
|---|---|---|---|---|---|---|---|
| Native | 97.00 | 19.00 | 78.00 | 26.00 | 4.27 | 11.54 | 39.30 |
| fixed | 93.00 | 13.00 | 81.00 | 24.00 | 3.66 | 14.62 | 38.21 |

Bold marks higher score per column including ties.

## Diagnostic analyses entry and coverage/utilization omnibus (Tables 25–26 header)
**Covers:** Appendix A.5–A.5.1 intro; Table 25 omnibus tests

- Diagnostics address: whether a mutation policy helps long-term conversation understanding, whether readers can reconstruct state from supplied evidence, whether retrieved contexts contain sufficient evidence and paths, and what changes under privileged access to stored representations.
- Main text reports mutation audit (Figure 2, Table 1), source oracle (Table 2), and result/path assessment (Table 9); following tables give uncertainty and complete-store results.
- Coverage/utilization omnibus (Table 25): MemoryAgentBench coverage Cochran Q(6) = 897.802, p = 1.12×10−190, 20/21 Holm-significant; MemoryAgentBench utilization range 9.71 pp, p = 6.00×10−5, 7/21; MEME coverage 40.66 pp, p = 2.00×10−5, 19/21; MEME utilization 21.04 pp, p = 2.00×10−5, 17/21.
- All four omnibus nulls rejected; more pairwise contrasts significant for coverage than utilization (20 vs 7 on MemoryAgentBench; 19 vs 17 on MEME); coverage range larger in each case, supporting coverage as broader cross-system bottleneck.

**Covers:** Tables 21–24 with A.4.4 budget-sensitivity method plus A.5/A.5.1 diagnostic intro and Table 25 omnibus (chunk pp. 24–26)
