> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# TopoGraphRAG-Bench: Evaluating Multimodal GraphRAG on Layout-Grounded Evidence Reasoning — Overview
**In one sentence:** TopoGraphRAG-Bench is a layout-grounded benchmark of 2,024 questions over 201 visually rich long documents that evaluates whether text-only, page-level visual, and multimodal GraphRAG systems recover the intended evidence topology across three controlled structures — single-hop retrieval, bridge-chain reasoning, and multi-source synthesis.
## Key points
- Real-world documents distribute evidence across text, tables, figures, captions, and layouts, so answering complex questions requires recovering the evidence topology connecting heterogeneous units, not just retrieving passages.
- Existing GraphRAG evaluations remain largely text-centered (chunks, entities, relations, summaries), while multimodal document RAG benchmarks assess cross-modal retrieval/generation without directly evaluating recovery of the intended evidence topology.
- TopoGraphRAG-Bench comprises 2,024 questions over 201 long, visually rich documents: 302 single-hop, 1,014 bridge-chain, and 708 synthesis questions, including 773 cross-modal instances.
- Questions are constructed bottom-up from text, figure, and table evidence units under three controlled topologies — single-hop retrieval, bridge-chain reasoning, and multi-source synthesis — rather than from whole-document prompts.
- Counterfactual validation enforces shortcut resistance, modality necessity, and evidence necessity so each instance preserves its intended evidence structure.
- Evaluation covers text-only GraphRAG, page-level visual retrieval (VisRAG-style), and multimodal GraphRAG systems using retrieval, generation, and topology-aware reasoning metrics.
- Main finding: multimodal GraphRAG achieves the strongest overall performance but still fails when visual-textual alignment or multi-unit composition is incomplete; text-only GraphRAG misses figure/table dependencies and page-level visual retrieval lacks fine-grained structure for topology recovery.
---
## Abstract
**Covers:** Title block, authors/affiliations, arXiv:2610.09360v1 [cs.AI] 7 Oct 2026, Abstract

- Paper: "TopoGraphRAG-Bench: Evaluating Multimodal GraphRAG on Layout-Grounded Evidence Reasoning" by Ruochi Li, Jianzhe Lin, Haoxuan Zhang, Haihua Chen, Junhua Ding, Edward Gehringer, Yang Zhang (NCSU, UNT, Univ. of Wyoming, Independent Researcher).
- Presented as: "40th Conference on Neural Information Processing Systems (NeurIPS 2026). Track on Evaluations and Datasets."
- Code and data: https://richardlrc.github.io/TopoGraphRAG-Bench/
- Core claim (verbatim): "Real-world documents distribute evidence across text, tables, figures, and captions within complex page layouts. Answering complex questions over such documents therefore requires more than retrieving relevant passages: systems must recover the evidence topology that connects heterogeneous evidence units."
- Gap (verbatim): "Existing GraphRAG evaluations remain largely text-centered, while multimodal document RAG benchmarks assess cross-modal retrieval and generation without directly evaluating recovery of the intended evidence topology."
- Design: "Questions are constructed bottom-up from text, figure, and table evidence units under three controlled topologies: single-hop retrieval, bridge-chain reasoning, and multi-source synthesis" with "counterfactual validation for shortcut resistance, modality necessity, and evidence necessity."
- Scale: "comprising 2,024 questions over 201 long, visually rich documents."
- Result summary (verbatim): "Multimodal GraphRAG systems achieve the strongest overall performance, but still fail when visual-textual evidence alignment or multi-unit composition is incomplete. Text-only GraphRAG struggles when key dependencies are grounded in figures or tables, while page-level visual retrieval lacks the fine-grained structure needed for topology recovery."
- Prescription (verbatim): "These findings motivate GraphRAG systems that move beyond text-derived entity relation graphs to explicitly model document layouts, cross-modal evidence alignment, and the reasoning roles of evidence units."

## 1 Introduction — from retrieval to structure recovery
**Covers:** Section 1 (complex documents, GraphRAG paradigm, benchmark introduction, contributions)

- Complex document evidence is distributed across "prose, tables, figures, charts, captions, and layout structures," and answering often requires "grounding in textual, tabular, and visual sources across pages and layouts."
- Beyond single-fact retrieval, complex questions require connecting multiple pieces: "one unit may reveal an intermediate entity or condition that determines which subsequent unit is relevant, while several units may jointly support a comparison, summary, or higher-level pattern."
- Retrieval objective shift (verbatim): "the retrieval objective shifts from finding isolated relevant evidence to recovering the dependency structure among evidence units. We therefore view complex document retrieval as a structure-recovery problem: the system must identify relevant evidence units as well as the entities, relations, and higher-order connections that bind them together."
- GraphRAG framing: GraphRAG "organiz[es] textual chunks, entities, relations, and summaries into graph structures that support long-range dependency modeling, multi-hop reasoning, and synthesis beyond local similarity search."
- Text-centered limitation: existing GraphRAG benchmarks cover "fact retrieval, complex reasoning, contextual summarization, and creative generation" but "the evidence graph is typically built from textual chunks, entities, or textual summaries."
- Multimodal RAG limitation: "document-centric multimodal RAG benchmarks such as MMDocRAG, UniDoc-Bench, and REAL-MM-RAG have advanced multimodal page retrieval, evidence selection, quote selection, and answer generation over text, figures, and tables" but "are not designed to diagnose whether systems recover the intended evidence topology across multimodal document layouts."
- Open question (verbatim): "whether graph-structured retrieval can recover and support reasoning over layout-grounded multimodal evidence structures, rather than being limited to text-derived entities and chunks."
- Construction method: "atomic questions are generated from layout-grounded evidence units and then composed through explicit evidence links into three reasoning topologies, single-hop retrieval, bridge-chain reasoning, and multi-source synthesis" plus "counterfactual validation for shortcut resistance, modality necessity, and evidence necessity, so that each instance preserves its intended evidence structure."

| Benchmark composition | Count |
|---|---:|
| Total questions | 2,024 |
| Documents | 201 |
| Single-hop | 302 |
| Bridge-chain | 1,014 |
| Synthesis (multi-source) | 708 |
| Cross-modal instances | 773 |

- Systems evaluated: "text-only GraphRAG, VisRAG-style page retrieval, and multimodal GraphRAG systems using retrieval and generation metrics."
- Paradigm limitations stated: "text-only GraphRAG misses visual and tabular dependencies, page-level visual retrieval struggles with fine-grained evidence topology, and multimodal GraphRAG remains limited by modality alignment failures and incomplete synthesis across heterogeneous evidence."
- Contributions:
  - "Topology-aware multimodal GraphRAG benchmark. We introduce TOPOGRAPH RAG-BENCH, a layout-grounded benchmark with 2,024 QA pairs over 201 long documents, covering single-hop retrieval, bridge-chain reasoning, and multi-source synthesis across text, figures, and tables."
  - "Bottom-up evidence-topology construction. We construct questions from verifiable layout-grounded evidence units rather than whole-document prompts, and use counterfactual validation to enforce shortcut resistance, modality necessity, and evidence necessity."
  - "Diagnostic evaluation of GraphRAG paradigms. We evaluate text-only GraphRAG, page-level visual retrieval, and multimodal GraphRAG systems, showing that current systems still struggle with cross-modal alignment and fine-grained evidence-topology recovery."

## 2 Related Work (partial in this chunk)
**Covers:** Section 2 start — GraphRAG methods/benchmarks; multimodal document RAG benchmarks

- GraphRAG methods cited: "hierarchical or community-based retrieval methods such as RAPTOR and Microsoft GraphRAG, graph-indexed systems such as LightRAG, personalized PageRank-based methods such as HippoRAG, and KG- or GNN-based systems such as G-Retriever, GFM-RAG, and ToG."
- GraphRAG benchmarks "evaluate whether graph-based retrieval improves fact retrieval, complex reasoning, contextual summarization, and generation over conventional RAG" but "graphs constructed from textual chunks, entities, relations, or summaries, leaving multimodal document evidence structures underexplored."
- Multimodal document RAG benchmarks cited: "MMDocRAG introduces multi-page cross-modal evidence chains, quote selection, and multimodal answer generation; UniDoc Bench compares text-only, image-only, fusion, and joint retrieval paradigms; REAL MM RAG emphasizes realistic multimodal retrieval queries and accurate labeling; and MMDocIR and ViDoRe focus on multimodal document retrieval."
- Limitation (verbatim): "These works provide strong multimodal evaluation settings, but they are not primarily designed to diagnose whether graph structured retrieval can recover evidence topologies across multimodal document layouts."

**Covers:** Abstract + Section 1 + Section 2 opening (chunk 01-topographrag-bench-evaluating-multimodal-graphra, lines 1–130); later pipeline/details are in subsequent chunks.
