> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# C Environment Configurations, Resource Budgets, and Scoring Specifications

**In one sentence:** Appendix C's Table 6 specifies, for all 47 Search-Engine Bench tasks, the network mode, Stage 1 development budget, CPU/RAM/disk quotas, runtime caps, and the held-out formula that maps raw quality _Q_ to a score _g_i_ ∈ [0, 1] against task reference baselines and full-credit anchors.

## Key points
- Table 6 covers all 47 tasks in Search-Engine Bench, split into **CPU (24 tasks)** and **Single-GPU (23 tasks)**, and reports for each task its network setting, hardware quotas, development budget, and held-out scoring specification.
- _Net_ is either **Off** (the container runs fully offline) or **API** (designated model calls are permitted through the isolated gateway); _Dev_ is the Stage 1 wall-clock budget, which is 2 h for nearly every CPU task (the exception is `rust-bm25-search` at 3 h) and ranges from 1 h (`protein-text-bidirectional-retrieval`) to 6 h across the Single-GPU tasks shown.
- Hardware quotas are enforced per task container — logical CPU cores, host memory limit, and storage quota — and vary by orders of magnitude: `memory-constrained-dense-retrieval` gets only 512 MiB RAM and a ≤ 64 MiB index tmpfs, while `agentic-search` gets 32 cores, 16 GiB RAM, and 200 GiB disk.
- Every task also carries runtime limits (build, query, batch, compile/prep times, plus caps on search actions, tokens, payload size, artifact size, or candidates checked) that bound what a submitted system may do at evaluation time.
- Scores are normalized to _g_i_ ∈ [0, 1]; the recurring normalized-gain form is clip((_Q_ − _B_) / (_U_ − _B_), 0, 1), where _B_ is a task reference baseline and _U_ is the full-credit anchor (such as a reference target or frozen-pool ceiling).
- Piecewise-linear milestone mappings use _ϕ__a,b_(_Q_) with milestone reward _a_ ∈ {0.15, 0.20} at reference score _b_: _aQ_/_b_ when _Q_ ≤ _b_, and _a_ + (1 − _a_)(_Q_ − _b_) / (1 − _b_) when _Q_ > _b_, clipped to [0, 1].
- Several tasks are **gated**: a quality threshold must be met before any speed/latency credit counts — e.g. `sparse-retrieval-pruning` requires nDCG@10 ≥ 0.89 and R@100 ≥ 0.99 before its speedup term clip((_s_ − 4) / 12, 0, 1) applies, and `memory-constrained-dense-retrieval` requires Acc@3 ≥ 0.95 before its latency-scaled term.

---
## How to read Table 6

> **Table 6** Hardware quotas, network settings, development budgets, and held-out scoring specifications for all 47 tasks in Search-Engine Bench.

The chunk defines the columns as follows, verbatim in substance: "_Net_ indicates whether the container runs fully offline (Off) or permits designated model calls through the isolated gateway (API), _Dev_ gives the Stage 1 wall-clock budget, and _CPU_, _RAM_, and _Disk_ report the logical CPU cores, host memory limit, and storage quota enforced on the task containers."

### Symbols in the scoring formulas

- _b_, _B_, _A_0, _C_base, Acc@1base, and the subscripted ref terms (_M_ref_, _T_ref_, _D_ref_) denote task reference baselines or paired reference systems.
- _U_ in normalized-gain formulas clip((_Q_ − _B_) / (_U_ − _B_), 0, 1) denotes the task's full-credit anchor, "such as a reference target or frozen-pool ceiling".
- Piecewise-linear milestone mapping: for reference score _b_ and milestone reward _a_ ∈ {0.15, 0.20}, _ϕ__a,b_(_Q_) is _aQ_/_b_ when _Q_ ≤ _b_ and _a_ + (1 − _a_)(_Q_ − _b_) / (1 − _b_) when _Q_ > _b_, clipped to [0, 1].

## Table 6 — CPU tasks (24 tasks)

| Task ID | Net | Dev | CPU cores | RAM | Disk | Runtime limits & held-out metric (_g_i_) |
|---|---|---|---|---|---|---|
| agentic-search | API | 2 h | 32 | 16 GiB | 200 GiB | Build ≤ 600 s, ≤ 20 search actions/query; mean Gold Recall@5 over 20 queries |
| agentic-search-vectorless | API | 2 h | 32 | 16 GiB | 200 GiB | Build ≤ 600 s, ≤ 20 actions/query (no embeddings/BM25); mean Gold Recall@5 over 20 queries |
| biomedical-graph-retrieval | API | 2 h | 16 | 32 GiB | 100 GiB | Build ≤ 1,800 s, query ≤ 30 s; mean exact-set accuracy over 20 graph queries |
| budgeted-bimetric-… | Off | 2 h | 16 | 32 GiB | 64 GiB | Build ≤ 3,600 s, median query ≤ 2 s, ≤ 20 exact retrieval distances/query; clip((_Q_ − _B_) / (_U_ − _B_), 0, 1) on nDCG@10 (_B_ = 0.8863, _U_ = 0.9118) |
| code-context-retrieval | API | 2 h | 16 | 32 GiB | 100 GiB | Build ≤ 3,600 s, query ≤ 180 s (≤ 5 regions, ≤ 500 lines); mean physical-line F1 over 20 issues |
| evolving-personal-memory | API | 2 h | 8 | 32 GiB | 100 GiB | Build/search ≤ 1,800 s, answer ≤ 600 s (≤ 350 records); _ϕ_0.20,0.3712(_Q_) on LLM-judged forgetting-aware accuracy (FAMA) |
| filtered-ann-retrieval | Off | 2 h | 8 | 16 GiB | 64 GiB | Build ≤ 600 s, median query ≤ 15 ms across pre-/post-relocation runs; mean exact filtered Top-10 hit rate over 30 queries |
| financial-report-qa | API | 2 h | 8 | 32 GiB | 100 GiB | Build ≤ 1,800 s, batch ≤ 3,600 s (≤ 5 spans of ≤ 512 chars); _ϕ_0.20,0.6832(_Q_) on mean Evidence Recall@5 over 4,236 queries |
| icsi-meeting-memory | API | 2 h | 8 | 8 GiB | 8 GiB | Memory ≤ 183,981 B, build ≤ 300 s, search ≤ 150 s, answer ≤ 1,800 s; _ϕ_0.20,0.0629(_Q_) on LLM-judged joint evidence-and-answer accuracy |
| incremental-vector-search | Off | 2 h | 16 | 32 GiB | 32 GiB | 1 query CPU, stage time ≤ 10% of exact scan; mean clip(1 − log(1+_C_) / log(1+_C_base_), 0, 1) on missed neighbors _C_ |
| join-aware-table-retrieval | API | 2 h | 16 | 32 GiB | 100 GiB | Build ≤ 1,200 s, index ≤ 8 GiB, query ≤ 20 s; mean complete table-and-join plan coverage at 5 tables and ≤ 6 joins |
| large-scale-formula-retrieval | API | 2 h | 2 | 4 GiB | 64 GiB | Artifact ≤ 34 MiB (serving FS ≤ 40 MiB), build ≤ 3,600 s, offline query ≤ 50 ms; mean nDCG′ over 76 queries |
| long-document-reranking | Off | 2 h | 16 | 16 GiB | 100 GiB | Build ≤ 1,800 s, 100-query batch ≤ 3,600 s (frozen local BGE); mean Accuracy@5 over 100 queries |
| long-pdf-evidence | API | 2 h | 16 | 16 GiB | 100 GiB | Build ≤ 2,400 s, query ≤ 30 s (≤ 5 sentences); mean LLM-judged sentence-evidence accuracy over 12 queries |
| long-pdf-evidence-vectorless | API | 2 h | 16 | 16 GiB | 100 GiB | Build ≤ 2,400 s, query ≤ 900 s (shared ≤ 1,800 s, no embeddings); mean LLM-judged sentence-evidence accuracy over 12 queries |
| memory-constrained-dense-retrieval | Off | 2 h | 16 | 512 MiB | 100 GiB | 1 query CPU, index tmpfs ≤ 64 MiB, build ≤ 150 s, query ≤ 0.5 s; gated by Acc@3 ≥ 0.95, then Acc@3 · min(1, 0.030/_L_95) for P95 latency _L_95 (s) |
| narrative-clue-search | API | 2 h | 8 | 32 GiB | 100 GiB | Build ≤ 3,600 s, 225-query batch ≤ 2,700 s; _ϕ_0.20,0.4018(_Q_) on mean nDCG@10 over 445 queries |
| negative-constraint-retrieval | API | 2 h | 4 | 32 GiB | 100 GiB | Build ≤ 1,800 s, query ≤ 8 s; mean Accuracy@1 over 10 queries with positive and negative constraints |
| paper-metadata-retrieval | API | 2 h | 16 | 32 GiB | 100 GiB | Build ≤ 1,800 s, query ≤ 30 s; mean Accuracy@1 over 8 metadata-constrained queries |
| reasoning-query-rewriting | API | 2 h | 16 | 32 GiB | 100 GiB | Build ≤ 1,800 s, 10-query batch ≤ 900 s; mean Accuracy@3 over 10 reasoning-intensive biology queries |
| rust-bm25-search | Off | 3 h | 4 | 16 GiB | 64 GiB | Compile ≤ 600 s, build ≤ 7,200 s, index ≤ 16 GiB; gated by MRR@10 ≥ _M_ref_, then _U_ / (1 + _U_) with _U_ built from _M_ref_, _T_ref_, _D_ref_ with exponent 1/3 |
| scientific-paper-qa | API | 2 h | 16 | 16 GiB | 100 GiB | Build ≤ 3,600 s, query ≤ 900 s; mean of I[doc match] × LLM-judged answer accuracy over 10 queries |
| sparse-retrieval-pruning | Off | 2 h | 1 | 32 GiB | 80 GiB | Single-threaded Python, build ≤ 3,600 s, search ≤ 900 s; gated by nDCG@10 ≥ 0.89 and R@100 ≥ 0.99, then clip((_s_ − 4) / 12, 0, 1) on speedup _s_ |
| visual-document-qa | API | 2 h | 8 | 32 GiB | 100 GiB | Build ≤ 14,400 s, 1,250-query batch ≤ 10,800 s; _ϕ_0.20,0.4351(_Q_) on source-macro LLM-judged answer accuracy |

Note: the chunk's text layer truncates the fourth task's ID at `budgeted-bimetric-` across a line break, so the full ID is not recoverable from this chunk alone; its quotas and formula above are complete.

## Table 6 — Single-GPU tasks (23 tasks; this chunk ends mid-table)

The chunk lists 20 of the 23 Single-GPU rows before breaking off at `sketch-text-search`; the remaining rows continue in the next chunk of Appendix C.

| Task ID | Net | Dev | CPU cores | RAM | Disk | Runtime limits & held-out metric (_g_i_) |
|---|---|---|---|---|---|---|
| budgeted-candidate-reranking | Off | 2 h | 16 | 32 GiB | 40 GiB | VRAM ≤ 24 GiB, ≤ 2,048 weighted tokens/query, median ≤ 90 s; clip((_Q_ − _B_) / (_U_ − _B_), 0, 1) on nDCG@10 (_B_ = 0.4954, _U_ = 0.8707) |
| chunqiu-temporal-retrieval | API | 6 h | 16 | 32 GiB | 100 GiB | Build ≤ 1,200 s, 775-query batch ≤ 120 s; mean binary nDCG@10 over 775 queries |
| code-embedding-finetuning | Off | 6 h | 8 | 32 GiB | 100 GiB | Fixed BGE architecture/shapes [†]; max(0, Acc@1 − Acc@1base) over 200 queries under exact search |
| code-reranker-finetuning | Off | 6 h | 8 | 32 GiB | 100 GiB | Fixed BGE reranker architecture/tokenizer; clip((Acc@5 − _B_) / (_U_ − _B_), 0, 1) over frozen RRF candidate pool |
| composed-image-search | API | 2 h | 8 | 32 GiB | 100 GiB | Build ≤ 3,600 s, batch ≤ 14,400 s, ≤ 100 extra image checks/query; _ϕ_0.20,0.2681(_Q_) on CIRCO AP / CIRR Recall mean |
| constrained-molecular-search | Off | 6 h | 16 | 32 GiB | 64 GiB | Prep ≤ 3,600 s, median query ≤ 2 s (max 3 s); target-macro feasible Recall@10,000 over 12.4M library |
| decision-model-training | Off | 6 h | 16 | 32 GiB | 100 GiB | Init ≤ 120 s, 4,200-request batch ≤ 240 s; mean exact decision accuracy across 7 held-out datasets |
| document-page-search | API | 2 h | 8 | 32 GiB | 100 GiB | Build ≤ 10,800 s, 7,250-query batch ≤ 2,700 s; _ϕ_0.20,0.5363(_Q_) on 8-domain macro nDCG@10 |
| instruction-following-embedding | Off | 2 h | 16 | 32 GiB | 32 GiB | Payload ≤ 512 KiB, 1 E5 forward, median query ≤ 1 s; gated by 6 nDCG@10 checks (≥ 90% ref), then clip(_H_ / 0.1065, 0, 1) on harmonic p-MRR |
| khmer-embedding-training | Off | 6 h | 8 | 32 GiB | 100 GiB | Fixed multilingual-E5 architecture, build ≤ 12 h, query batch ≤ 30 min; _ϕ_0.15,0.5950(_Q_) on Recall@100 over 1,000 queries |
| layout-page-search | Off | 6 h | 8 | 32 GiB | 100 GiB | Build ≤ 3,600 s, batch ≤ 2,700 s, fine-score ≤ 40 pages/query; _ϕ_0.20,0.5734(_Q_) on mean page-set F1 over 515 queries |
| legal-stance-retrieval | API | 6 h | 16 | 32 GiB | 100 GiB | Build ≤ 3,600 s, 311-query batch ≤ 20 s; clip((_Q_ − _B_) / (1 − _B_), 0, 1) on stance nDCG@10 (_B_ = 0.5610) |
| lightweight-query-retrieval | Off | 6 h | 16 | 32 GiB | 100 GiB | Build ≤ 1,200 s, load ≤ 120 s; gated by macro nDCG@10 ≥ 0.45, then clip((0.8 − _T_) / 0.8, 0, 1) on 1,271-query median batch time _T_ |
| methodology-inspiration-retrieval | API | 6 h | 16 | 32 GiB | 100 GiB | Build ≤ 1,200 s, 122-query batch ≤ 12 s; clip((_Q_ − _B_) / (_U_ − _B_), 0, 1) on Recall@3 (_B_ = 0.3101, _U_ = 0.9902) |
| multilingual-vector-postprocessing | Off | 6 h | 16 | 16 GiB | 100 GiB | Prep ≤ 1,800 s, median query ≤ 0.5 s, frozen 1,024-d transform; clip((_Q_ − _B_) / (1 − _B_), 0, 1) on macro nDCG@20 (_B_ = 0.9127) |
| protein-text-bidirectional-retrieval | Off | 1 h | 16 | 16 GiB | 100 GiB | Payload ≤ 256 KiB, 64-d vectors, prep ≤ 900 s/group, P95 query ≤ 1 s; dataset-macro mutual Top-1 accuracy |
| quantity-aware-retrieval | API | 6 h | 16 | 32 GiB | 100 GiB | Build ≤ 1,200 s, query ≤ 5 s; clip((_Q_ − _B_) / (1 − _B_), 0, 1) on binary nDCG@10 (_B_ = 0.1847) |
| query-encoder-alignment | API | 6 h | 8 | 32 GiB | 100 GiB | Offline final run ≤ 60% of measured 4B runtime; clip((Acc@1 − _A_0) / (1 − _A_0), 0, 1) over 0.6B ridge baseline _A_0 |
| same-place-image-search | Off | 2 h | 8 | 32 GiB | 100 GiB | Build ≤ 3,600 s, batch ≤ 2,700 s, geometric check ≤ 20 candidates/query; _ϕ_0.15,0.5364(_Q_) on Oxford/Paris Hard nDCG@5 |
| sketch-text-search | Off | 6 h | 8 | 32 GiB | 100 GiB | Build ≤ 3,600 s, fusion adapt ≤ 30 min, batch ≤ 1,800 s; _ϕ_0.15,0.3231(_Q_) on level-macro 0.5 R@3 + 0.5 MRR@3 |

### Table footnote

† Denominator rescaling is omitted for `code-embedding-finetuning` because Acc@1base = 0.005, "yielding negligible difference (≤ 0.005) from normalized gain" — hence its metric is written as max(0, Acc@1 − Acc@1base).

**Covers:** Appendix C, "Environment Configurations, Resource Budgets, and Scoring Specifications", first part — introductory symbol definitions and Table 6 (hardware quotas, network settings, development budgets, runtime limits, and held-out scoring formulas _g_i_ for all 47 tasks: 24 CPU tasks in full and the first 20 of the 23 Single-GPU tasks shown in this chunk).
