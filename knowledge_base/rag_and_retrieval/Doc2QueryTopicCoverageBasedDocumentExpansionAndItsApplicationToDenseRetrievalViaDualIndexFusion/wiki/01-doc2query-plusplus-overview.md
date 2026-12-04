> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Doc2Query++ Overview: Topic-Coverage Document Expansion
**In one sentence:** Doc2Query++ tackles uncontrolled, redundant and poorly generalizing document expansion by inferring latent document topics with unsupervised topic modeling, guiding LLM query generation with a hybrid keyword set for full topic coverage, and isolating text/query signals via Dual-Index Fusion to avoid dense-retrieval noise.
## Key points
- Central problem is vocabulary mismatch — user terms differ from relevant-document terms — reducing recall in open-domain settings [20, 53].
- Query expansion enriches user queries (flexible, no re-indexing required [38]) while document expansion (DE) augments documents before indexing, leveraging full-document context for more semantically grounded, stable gains [2, 12, 25].
- Doc2Query [38] trains a sequence-to-sequence model on in-domain data (e.g., MS MARCO) to generate synthetic queries per document for indexing, outperforming RM3 in sparse retrieval; Doc2Query−− [21] filters low-relevance queries to reduce noise and index size.
- Prior neural DE has three stated limitations: (1) uncontrolled generation producing hallucinated, redundant, low-diversity queries with incomplete topic coverage; (2) poor generalization from in-domain training to out-of-domain benchmarks like BEIR [34, 48]; (3) direct query appending injects semantic noise that degrades dense retrieval as stronger encoders become sensitive to distortions [51].
- Prompt-based LLM query generation [8, 14, 28, 45] offers cross-domain capability [7, 44] but still suffers uncontrolled output with redundancy and omitted facets [29]; CCQGen [29] adds concept coverage via a predefined academic taxonomy but is limited to domains where such structures exist.
- Doc2Query++ replaces fixed taxonomies with unsupervised topic modeling via BERTopic [24] to infer latent document topics domain-agnostically, then builds a hybrid keyword set merging topic-derived terms (semantic novelty) with document-specific phrases (grounding).
- The LLM is prompted to generate multiple queries in a single pass that collectively span all topics while incorporating the keywords to ensure coverage and reduce redundancy; a Dual-Index Fusion strategy isolates text and query signals to prevent appending noise in dense retrieval.
- Claimed result in the abstract: significantly outperforms state-of-the-art baselines with substantial gains in MAP, nDCG@10 and Recall@100 across diverse datasets on both sparse and dense retrieval (no per-dataset numbers in this chunk).
---
## Abstract
**Covers:** Title, authors, arXiv identifier, Abstract block

Paper: "Doc2Query++: Topic-Coverage based Document Expansion and its Application to Dense Retrieval via Dual-Index Fusion" — Tzu-Lin Kuo∗ and Wei-Ning Chiu∗ (National Taiwan University), Wei-Yun Ma (Academia Sinica), Pu-Jen Cheng (National Taiwan University); ∗ equal contribution; arXiv:2510.09557v2 [cs.IR] 13 Oct 2025.

CCS Concepts: Information systems → Information retrieval; Document representation; Retrieval effectiveness.

Keywords: Information Retrieval, Document Expansion, Topic Coverage, Query Generation, Dual-Index Fusion.

Abstract claims (verbatim core):

> "Document expansion (DE) via query generation tackles vocabulary mismatch in sparse retrieval, yet faces limitations: uncontrolled generation producing hallucinated or redundant queries with low diversity; poor generalization from in-domain training (e.g., MS MARCO) to out-of-domain data like BEIR; and noise from concatenation harming dense retrieval."

Proposed fix (verbatim core):

> "we introduce Doc2Query++, a DE framework that structures query generation by first inferring a document's latent topics via unsupervised topic modeling for cross-domain applicability, then using hybrid keyword selection to create a diverse and relevant keyword set per document."

> "To prevent noise from query appending in dense retrieval, we propose Dual-Index Fusion strategy that isolates text and query signals, boosting performance in dense settings."

## Introduction — vocabulary mismatch and expansion strategies
**Covers:** §1 Introduction (opening paragraphs in chunk)

Verbatim problem statement:

> "One of the central challenges in information retrieval (IR) is the vocabulary mismatch problem—users often express information needs using terms that differ from those in relevant documents, reducing recall and hindering performance in open-domain settings [20, 53]."

Two traditional mitigations named in the chunk:

| Strategy | Mechanism in chunk | Stated trade-off |
|---|---|---|
| Query expansion | Enriches user queries with related terms from feedback | Dominates due to flexibility — no re-indexing required [38] |
| Document expansion (DE) | Augments documents themselves with predicted queries or contextual terms prior to indexing | Leverages full-document context for more semantically grounded representations, potentially yielding stable gains over fragile, query-dependent expansions [2, 12, 25] |

Recent neural DE is query generation (QG): Doc2Query [38] and Doc2Query−− [21] as above.

## Prior limitations and LLM / taxonomy baselines
**Covers:** §1 Introduction (prior-work critique in chunk)

Three limitations of Doc2Query-style methods restated in §1: uncontrolled hallucinated/redundant/low-diversity generation with incomplete coverage; poor OOD generalization; semantic noise from appending hurting dense retrieval [51].

LLM prompt-based QG [8, 14, 28, 45] explored for generalizability with cross-domain capabilities [7, 44], but same uncontrolled-output issues (redundancy, omitted facets [29]). CCQGen [29] is the noted exception: infers topics from a predefined academic taxonomy, extracts keywords, iteratively generates queries for uncovered concepts, with gains in scientific retrieval — but reliance on domain-specific taxonomies limits open-domain applicability.

## Doc2Query++ framing
**Covers:** §1 Introduction (framework sketch in chunk)

Unified DE framework for comprehensive topic coverage and balanced term augmentation for sparse and dense retrieval; inspired by CCQGen's control mechanisms but replacing fixed taxonomies with unsupervised topic modeling (via BERTopic [24]) in a domain-agnostic manner; hybrid keyword set (topic-derived + document-specific); single-pass multi-query LLM generation spanning all topics.

**Covers:** Title, Abstract, CCS/Keywords, §1 Introduction opening (chunk lines 1–61; introduction truncated mid-sentence in source chunk).
