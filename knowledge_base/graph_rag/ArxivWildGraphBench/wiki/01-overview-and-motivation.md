> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview and Motivation — WildGraphBench: Benchmarking GraphRAG with Wild-Source Corpora
**In one sentence:** WildGraphBench benchmarks GraphRAG in the wild by using Wikipedia articles' long, heterogeneous external references as the retrieval corpus and citation-linked statements as ground truth, with 1,100 questions across single-fact, multi-fact, and section-level summarization, finding GraphRAG helps multi-fact aggregation from a moderate number of sources but overemphasizes high-level statements and weakens on summarization.
## Key points
- GraphRAG organizes external knowledge as a hierarchical graph to retrieve and aggregate scattered evidence across documents, extending RAG which grounds LLM outputs but struggles to integrate multi-document evidence.
- Existing GraphRAG benchmarks rely on short, curated passages, making tasks closer to lookup-and-stitch where a few pre-trimmed passages suffice via concatenation or light paraphrasing rather than true multi-document aggregation.
- Even recent longer-document or dedicated GraphRAG benchmarks (e.g., UltraDomain, HotpotQA, 2WikiMultiHopQA, MultiHop-RAG, Xiao et al. 2025, Xiang et al. 2025) assume cleaner boundaries and less heterogeneous sources than wild corpora.
- WildGraphBench samples Wikipedia articles across 12 top-level topics, using external references as retrieval corpus and citation-linked statements as ground-truth facts, yielding 1,100 questions (1,100+ stated in Introduction) in three complexity levels.
- Three question types span single-fact QA (precise retrieval), multi-fact QA (evidence aggregation), and section-level summarization (broad factual coverage).
- Figure 1 motivates Wikipedia references as wild evidence: concise citation-linked articles grounded in long, noisy, heterogeneous sources (news sites, blogs, PDFs, public reports), with source mix including news, magazines, PDFs, books, research centers, and government/university sites.
- Experiments across multiple baselines reveal GraphRAG pipelines help on multi-fact aggregation when evidence comes from a moderate number of sources, but the aggregation paradigm may overemphasize high-level statements at the expense of fine-grained details, weakening summarization performance.
---
## Abstract: benchmarking GraphRAG with wild-source corpora
**Covers:** Title block, authors, arXiv:2602.02053v2 [cs.CL] 3 Feb 2026, Abstract

Authors: Pengyu Wang, Benfeng Xu, Licheng Zhang, Shaohan Wang, Mingxuan Du, Chiwei Zhu, Zhendong Mao; affiliations: University of Science and Technology of China, Hefei, China; Metastone Technology, Beijing, China.

Verbatim core claim:

> "Graph-based Retrieval-Augmented Generation (GraphRAG) organizes external knowledge as a hierarchical graph, enabling efficient retrieval and aggregation of scattered evidence across multiple documents. However, many existing benchmarks for GraphRAG rely on short, curated passages as external knowledge, failing to adequately evaluate systems in realistic settings involving long contexts and large-scale heterogeneous documents."

Benchmark construction stated in Abstract:

| Element | Value |
|---|---|
| Corpus source | Wikipedia external references |
| Topic sampling | 12 top-level topics |
| Ground truth | Citation-linked statements |
| Question count | 1,100 questions |
| Complexity levels | Single-fact QA, multi-fact QA, section-level summarization |

Verbatim finding:

> "Experiments across multiple baselines reveal that current GraphRAG pipelines help on multi-fact aggregation when evidence comes from a moderate number of sources, but this aggregation paradigm may overemphasize high-level statements at the expense of fine-grained details, leading to weaker performance on summarization tasks."

Project page: https://github.com/BstWPY/WildGraphBench.

## Introduction: from RAG to GraphRAG variants and the wild gap
**Covers:** Section 1 Introduction (RAG background through contributions)

RAG background: retrieval-augmented generation (RAG) grounds LLM outputs by retrieving evidence from an external corpus (Lewis et al., 2021), but may struggle when scattered evidence must be extracted and integrated; GraphRAG (Peng et al., 2024) builds a graph over documents or chunks and performs graph-guided expansion and aggregation for multi-document assembly and long-context reasoning (Zhang et al., 2025).

Surveyed GraphRAG methods in chunk:

| Method | Mechanism / focus per chunk |
|---|---|
| Microsoft GraphRAG (Edge et al., 2025) | Document-level graphs, local-to-global aggregation for query-focused summarization |
| LightRAG (Guo et al., 2025) | Entity–relation graph coupled with vector retrieval and multi-stage expansion for evidence coverage |
| Fast-GraphRAG (CircleMind-AI, 2024) | Lightweight graph retrieval pipeline to reduce indexing and querying costs |
| HippoRAG2 (Gutiérrez et al., 2025) | External knowledge graph plus filtering mechanism to extend evidence access |
| LinearRAG (Zhuang et al., 2025) | Lightweight hierarchy and propagation-style ranking for scalable indexing and retrieval |

Gap claim — verbatim:

> "However, current GraphRAG benchmarks still rely on short, curated passages. As a result, retrieval and generation in long-context settings with large-scale, heterogeneous document collections remain under-tested."

Traditional datasets (HotpotQA, 2WikiMultiHopQA, MultiHop-RAG) follow lookup-and-stitch assumption; even UltraDomain (Qian et al., 2025) with longer domain documents still assumes cleaner boundaries; dedicated GraphRAG benchmarks (Xiao et al., 2025; Xiang et al., 2025) remain more structured than in-the-wild settings.

WildGraphBench instantiation: each Wikipedia article provides a concise entry with citation-linked statements, while external reference pages form a long, heterogeneous web corpus (Figure 1); sample from 12 top-level topics; reference pages as retrieval corpus; citation-linked statements as ground-truth facts; 1,100+ questions in three types (Figure 2, not in chunk body).

Contributions as listed:

- Construct WildGraphBench, a dataset based on Wikipedia references reflecting real-world noise and complexity.
- Design three question types: single-fact, multi-fact, and section-level summary, plus a statement-grounded evaluation method for all three.
- Experiments show GraphRAG improves multi-fact aggregation but struggles with broad summary tasks.

## Figure 1: why Wikipedia references are wild evidence
**Covers:** Figure 1 caption and depicted source heterogeneity

Verbatim caption:

> "Figure 1: Why we use Wikipedia references as wild evidence. Wikipedia articles are concise summaries with citation-linked statements. The linked reference pages are often long, noisy, and heterogeneous (e.g., news sites, blogs, PDFs, and public reports). This mismatch makes evidence retrieval and verification harder."

Depicted source categories in figure body include Pdf, News, Magazines, Books, Researchs, Document Cloud, US-Gov. website, University Archives, Google Books, with outlet-level shares (e.g., News 78%, Magazines 11%, Pdf 2%, Books 1%, Researchs 8% and outlet breakdowns such as The Washington Post 36%, NYTimes 30%, The Atlantic 21%, among others as rendered in chunk).
**Covers:** Chunk 01-february-4-2026-wildgraphbench-benchmarking-grap (Abstract + Section 1 Introduction through contributions; Figure 1)
