[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Systems-Level Analysis Overview — Sensitivity, Robustness, and Stability in RAG
**In one sentence:** This chunk frames RAG as a multi-stage system that must be evaluated by sensitivity, robustness, stability, and stage-wise failure analysis across 56 controlled runs, because broader retrieval improves retrieval metrics while exact-match/F1 often behave non-monotonically.
## Key points
- The study uses a fixed RAG pipeline evaluated across 56 experimental runs varying chunk size, retrieval depth (top k), embedding-based reranking, probabilistic retrieval noise, and repeated seeded runs.
- The testbed is a fixed 500-question QA subset mapped to 20,958 unique corpus contexts, with analysis of both final answer metrics and intermediate failure modes.
- The stated goal prioritizes behavioral analysis over leaderboard optimization to understand tradeoffs among retrieval coverage, robustness, latency, stability, and generation quality.
- The study is organized around three research questions: RQ1 sensitivity to chunk size / top k / reranking, RQ2 robustness under controlled retrieval corruption, and RQ3 stability across repeated seeded runs with identical configurations.
- Across experiments, retrieval-oriented metrics improved under broader retrieval settings, while downstream exact-match and F1 scores often behaved non-monotonically, including plateau or decline.
- The chunk reports preprocessing-induced answer loss under smaller chunk sizes, where answer-bearing text can be removed before retrieval begins.
- The chunk reports progressive degradation under retrieval corruption and higher observed variance in broader retrieval regimes, motivating multi-stage failure analysis rather than final-answer accuracy alone.
---
## Abstract
**Covers:** Abstract (arXiv:2606.28337v1 [cs.IR] 29 May 2026)

The abstract defines the object of study as final-answer accuracy versus stage-wise origins of failure:

> "Retrieval-Augmented Generation (RAG) systems are often evaluated using final answer accuracy, even though their failures can originate from preprocessing, retrieval, context packing, or generation."

Study scope stated in the chunk:

> "This paper presents a controlled empirical study of RAG sensitivity, robustness, and stability across 56 experimental runs."

Variables listed:

- chunk size
- retrieval depth (top k)
- embedding-based reranking
- probabilistic retrieval noise
- repeated seeded runs

These are said to affect "retrieval, context packing, and generation behavior."

Testbed numbers (exact):

| Item | Value |
|---|---|
| QA questions | 500-question fixed subset |
| Unique corpus contexts | 20,958 |
| Experimental runs | 56 |

Main empirical claims in the abstract:

- "retrieval-oriented metrics improved under broader retrieval settings, while downstream exact-match and F1 scores often behaved non-monotonically"
- "we also observe preprocessing-induced answer loss under smaller chunk sizes"
- "progressive degradation under retrieval corruption"
- "higher observed variance in broader retrieval regimes"

Prescription verbatim:

> "These findings suggest that RAG evaluation should include sensitivity, robustness, stability, and multi-stage failure analysis rather than relying only on final answer accuracy."

## 1 Introduction — RAG as a multi-stage reliability problem
**Covers:** Section 1 Introduction

Core framing claim:

> "Retrieval-Augmented Generation (RAG) systems are often evaluated using final answer accuracy, despite being multi-stage pipelines whose failures can originate from preprocessing, retrieval, context packing, or generation."

Pipeline definition given: "a RAG system retrieves relevant passages from a corpus and conditions generation on the retrieved context," attractive for knowledge-intensive QA because retrieval "can expose the generator to task-specific or up-to-date information."

Why final EM/F1 alone is insufficient — three distinct failure locations named:

1. the correct source context may not have been retrieved;
2. the answer-bearing evidence may have been retrieved but excluded during context packing;
3. the generator may fail even when the answer is present in the prompt.

Additional mechanism: "preprocessing choices such as chunk size and filtering can remove answer-bearing text before retrieval begins."

Summary statement:

> "These stages create a multi-step reliability problem rather than a single model-accuracy problem."

Study intent restated:

> "We do not aim to introduce a new RAG architecture or optimize for a leaderboard result. Instead, we ask how the behavior of a fixed RAG pipeline changes when retrieval configuration, retrieval corruption, and random seed conditions are varied."

> "This study intentionally prioritizes behavioral analysis over leaderboard optimization. The goal is to understand tradeoffs among retrieval coverage, robustness, latency, stability, and generation quality."

## Research questions RQ1–RQ3
**Covers:** Section 1 Introduction, RQ list

| RQ | Wording in chunk |
|---|---|
| RQ1 | "How sensitive is RAG performance to retrieval configuration changes such as chunk size, top k, and reranking?" |
| RQ2 | "How robust is RAG under controlled retrieval corruption?" |
| RQ3 | "How stable is RAG across repeated seeded runs with identical configurations?" |

## Recurring theme: retrieval-generation mismatch
**Covers:** Section 1 Introduction

Verbatim theme statement:

> "Across these questions, a recurring theme emerges: retrieval improvements do not necessarily produce generation improvements."

Mechanism stated:

> "Increasing retrieval depth improves Hit@k and often improves whether the gold answer appears in the packed context, but downstream EM and F1 can plateau or decline."

Interpretation given:

> "This retrieval-generation mismatch indicates that RAG reliability depends on how retrieved evidence is converted into usable generation context, not only on whether relevant evidence is retrieved."

## Contributions listed in this chunk
**Covers:** Section 1 Introduction, contributions list

- "We present a controlled empirical evaluation framework for analyzing sensitivity, robustness, and stability in RAG systems."
- "We quantify preprocessing-induced answer loss across chunk sizes and show how failure can arise before retrieval begins."
- "We characterize retrieval-generation tradeoffs, including cases where retrieval coverage improves while generation quality declines."
- "We evaluate robustness under controlled retrieval corruption using probabilistic chunk replacement."
- "We measure seed-level stability across repeated identical configurations under a moderate noise condition."
- "We decompose final answer errors into retrieval, packing, and generation failure modes."

**Covers:** Abstract + Section 1 Introduction — paper framing as multi-stage RAG system, RQ1–RQ3, 56-run study on 500 questions / 20,958 contexts.
