[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# 2Wiki, HotpotQA, MusiQue, NQ, PopQA, TriviaQA
**In one sentence:** Graph-R1 consistently beats chunk-based Search-R1 across six general QA datasets under I.I.D., single O.O.D., and combined training regimes and across five specialized domains in zero-shot, confirming hypergraph retrieval's cross-domain robustness and transferability.
## Key points
- Under Qwen2.5-3B-Instruct I.I.D. training, Graph-R1 (3B) averages 42.45 EM / 51.26 F1 versus Search-R1 (3B) at 28.65 EM / 35.69 F1 across the six datasets.
- Under single O.O.D. training (average when trained on one mismatched dataset), Graph-R1 averages 44.10 F1 versus Search-R1 at 25.28 F1.
- Under combined-datasets training, Graph-R1 averages 39.58 EM / 48.19 F1 versus Search-R1 at 28.52 EM / 35.25 F1.
- The regime ranking is stable: I.I.D. best, combined second, single O.O.D. worst — dataset-aligned supervision is most effective but balanced multi-dataset exposure beats a fully mismatched dataset.
- In zero-shot on five HyperGraphRAG specialized domains (Medicine, Agriculture, CS, Legal, Mix), Graph-R1 (3B) averages 27.54 EM / 39.26 F1 versus Search-R1 at 16.10 EM / 24.32 F1.
- On specialized domains Graph-R1 shows large gains in knowledge-intensive fields (e.g., Medicine 24.22 EM / 37.18 F1 vs 12.70 / 21.84; CS 27.54 / 37.45 vs 17.97 / 25.39; Mix 38.48 / 50.60 vs 23.83 / 31.90).
- The chunk attributes the advantage to hypergraph-structured retrieval providing more coherent, relationally grounded evidence than chunk-based retrieval, with relational inductive biases transferring to unseen verticals.
---
## Table 5: Three training regimes on six general datasets
**Covers:** 2Wiki, HotpotQA, MusiQue, NQ, PopQA, TriviaQA — I.I.D., single O.O.D., combined (Qwen2.5-3B-Instruct)

| Regime | Method | 2Wiki (EM/F1) | HotpotQA (EM/F1) | MusiQue (EM/F1) | NQ (EM/F1) | PopQA (EM/F1) | TriviaQA (EM/F1) | Avg. (EM/F1) |
|---|---|---|---|---|---|---|---|
| I.I.D. | Search-R1 (3B) | 31.25 / 38.04 | 38.28 / 43.84 | 3.91 / 7.65 | 24.22 / 37.96 | 33.59 / 38.67 | 40.62 / 47.99 | 28.65 / 35.69 |
| I.I.D. | Graph-R1 (3B) | 50.00 / 57.56 | 50.78 / 56.75 | 32.81 / 40.51 | 30.47 / 44.75 | 37.50 / 45.65 | 53.13 / 62.31 | 42.45 / 51.26 |
| Single O.O.D. avg | Search-R1 (3B) | – / 24.30 | – / 29.40 | – / 5.64 | – / 25.46 | – / 26.59 | – / 40.29 | – / 25.28 |
| Single O.O.D. avg | Graph-R1 (3B) | – / 42.65 | – / 50.20 | – / 32.06 | – / 38.20 | – / 42.63 | – / 58.85 | – / 44.10 |
| Combined | Search-R1 (3B) | 25.00 / 29.68 | 36.72 / 41.59 | 10.16 / 15.48 | 21.09 / 34.78 | 35.16 / 39.07 | 42.97 / 50.92 | 28.52 / 35.25 |
| Combined | Graph-R1 (3B) | 42.97 / 51.07 | 46.88 / 54.97 | 32.03 / 38.29 | 27.34 / 41.00 | 38.28 / 45.32 | 50.00 / 58.49 | 39.58 / 48.19 |

> "Graph-R1 achieves consistent and clear improvements over Search-R1 across all datasets and all training settings."

> "This confirms the advantage of hypergraph-structured retrieval, which provides more coherent and relationally grounded evidence than chunk-based retrieval, leading to stronger reasoning and higher EM/F1 scores."

> "I.I.D. training performs best, combined-dataset training ranks second, and single O.O.D. training performs worst."

> "This indicates that dataset-aligned supervision remains the most effective, but exposure to balanced multi-dataset data is still substantially better than training on a completely mismatched dataset."

## K.2 Additional O.O.D. results on five specialized domains
**Covers:** Medicine, Agriculture, CS, Legal, Mix + Avg. (Table 6, zero-shot; GPT-4o-mini baselines from HyperGraphRAG paper)

| Method | Medicine F1 | Agriculture F1 | CS F1 | Legal F1 | Mix F1 | Avg. F1 |
|---|---|---|---|---|---|---|
| NaiveGeneration (GPT-4o-mini) | 12.89 | 12.74 | 18.65 | 21.64 | 16.93 | 16.57 |
| StandardRAG (GPT-4o-mini) | 27.90 | 27.43 | 28.93 | 37.34 | 43.20 | 32.96 |
| GraphRAG (GPT-4o-mini) | 17.60 | 21.28 | 23.33 | 30.11 | 19.27 | 22.32 |
| LightRAG (GPT-4o-mini) | 12.79 | 18.24 | 22.72 | 31.64 | 27.03 | 22.48 |
| PathRAG (GPT-4o-mini) | 14.94 | 21.30 | 26.73 | 31.29 | 37.07 | 26.27 |
| HippoRAG2 (GPT-4o-mini) | 21.34 | 12.63 | 17.34 | 18.53 | 21.53 | 18.27 |
| HyperGraphRAG (GPT-4o-mini) | 35.35 | 33.89 | 31.30 | 43.81 | 48.71 | 38.61 |

Zero-shot with Qwen2.5-3B-Instruct (trained only under combined setting, no domain training):

| Method | Medicine (EM/F1) | Agriculture (EM/F1) | CS (EM/F1) | Legal (EM/F1) | Mix (EM/F1) | Avg. (EM/F1) |
|---|---|---|---|---|---|---|
| Search-R1 (3B) | 12.70 / 21.84 | 11.33 / 17.65 | 17.97 / 25.39 | 14.65 / 24.84 | 23.83 / 31.90 | 16.10 / 24.32 |
| Graph-R1 (3B) | 24.22 / 37.18 | 25.98 / 37.39 | 27.54 / 37.45 | 21.48 / 33.66 | 38.48 / 50.60 | 27.54 / 39.26 |

> "Across Medicine, Agriculture, CS, Legal, and the Mixed domain, Graph-R1 (3B) consistently surpasses Search-R1 by sizeable margins in both EM and F1."

> "Notably, Graph-R1 delivers strong improvements even in knowledge-intensive fields (e.g., Medicine and CS), where structured multi-entity relationships are crucial."

> "These findings suggest that the relational inductive biases encoded by the hypergraph representation transfer effectively across specialized verticals not seen during training."

> "Collectively, these experiments demonstrate that Graph-R1 offers superior cross-domain robustness, strong transferability to unseen fields, and stable zero-shot performance, significantly outperforming chunk-based RAG baselines across both horizontal (general) and vertical (specialized) domains."

**Covers:** chunks/22-2wiki-hotpotqa-musique-nq-popqa-triviaqa.md (Table 5: 2Wiki/HotpotQA/MusiQue/NQ/PopQA/TriviaQA under I.I.D./O.O.D./combined; K.2 Table 6: Medicine/Agriculture/CS/Legal/Mix zero-shot)
