---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: TopoGraphRAG-Bench: Evaluating Multimodal GraphRAG on Layout-Grounded Evidence Reasoning

### Q1. What is TopoGraphRAG-Bench at a glance — scale, document base, topologies — and what evaluation gap does it claim to fill?

> [!tip]- Answer
> TopoGraphRAG-Bench comprises 2,024 questions over 201 long, visually rich documents (302 single-hop, 1,014 bridge-chain, 708 synthesis, including 773 cross-modal instances). It reframes document QA from isolated passage retrieval to recovering the evidence topology linking heterogeneous text, figure, and table units. It fills the gap where text-centered GraphRAG benchmarks ignore multimodal layout structure and multimodal document RAG benchmarks do not diagnose recovery of the intended evidence topology. See [[wiki/01-topographrag-bench-overview|Overview]].

### Q2. How are layout-grounded evidence units and semantic anchors constructed from the MMDocIR corpus?

> [!tip]- Answer
> The benchmark samples 201 documents covering nine of ten MMDocIR domains and reinterprets layout-level quotes as evidence units keeping document ID, page ID, layout ID, modality label, and semantic representation, with visual units augmented by OCR and VLM descriptions. Per-unit salient entities are extracted by LLM (text from raw text; visual units from captions, topics, OCR, and VLM descriptions) and normalized with fuzzy matching. Recurring entities become semantic anchors used to build single-page, cross-page, and cross-modal instances. See [[wiki/02-evidence-topologies-and-question-construction|Evidence Topologies and Question Construction]].

### Q3. How are bridge-chain and synthesis questions composed, and what does counterfactual validation remove?

> [!tip]- Answer
> Bridge-chain questions join two atomic QA pairs through a shared entity: the bridge QA describes the entity indirectly without its surface form, the target QA mentions it explicitly, and an LLM rewrites the target by substituting the indirect description. Synthesis questions start from entities in at least five units, keep those with three distinct facts after dedup, and pair each question with layout- and modality-linked evidence points plus a synthesis conclusion. Counterfactual validation removes bridge candidates answerable from either hop alone, cross-modal questions answerable from text-only context, and synthesis instances without at least three required evidence points via leave-one-out ablation. See [[wiki/02-evidence-topologies-and-question-construction|Evidence Topologies and Question Construction]].

### Q4. How is the retrieval stage defined and scored as evidence-structure recovery rather than flat relevance ranking?

> [!tip]- Answer
> Retrieval takes question q and evidence-unit set D and returns ranked contexts Rq (chunks, graph nodes, entity/relation descriptions, multimodal summaries, or page-level visual contexts), and must cover the source unit for single-hop, bridge plus target evidence including the bridge entity for bridge-chain, and the required joint evidence points for synthesis. It is scored with RAGAS context precision (relevant ranked ahead of irrelevant) and context recall (coverage of required reference), with references expanded to include reasoning traces, bridge entities, and synthesis evidence points. This enriched reference penalizes outputs that recover only final-hop evidence while missing bridge evidence or partial synthesis support. See [[wiki/03-retrieval-and-generation-tasks-metrics|Retrieval and Generation Tasks and Metrics]].

### Q5. How is generation scored, and what do the main Table 2 results show about retrieval versus generation rankings?

> [!tip]- Answer
> Generation receives q and Rq and must match the gold answer or synthesis conclusion while grounding claims in retrieved evidence and covering required reasoning steps; it is scored with answer accuracy, faithfulness, response relevancy, and step coverage over bridge hops or synthesis evidence points. On 2,024 questions RAG-Anything leads retrieval (0.8093 precision, 0.7215 recall) while MegaRAG leads generation (0.5350 accuracy, 0.9930 faithfulness, 0.8172 relevancy, 0.7329 step coverage). The divergent rankings show layout-grounded reasoning needs alignment and composition beyond relevance, with large modality gaps such as HippoRAG falling from 0.90 single-hop text to 0.17 Bridge-MM. See [[wiki/03-retrieval-and-generation-tasks-metrics|Retrieval and Generation Tasks and Metrics]].

### Q6. What happens to bridge-chain step coverage across text-only, mixed, and visual-only paths, and why does page-level visual retrieval not fix it?

> [!tip]- Answer
> Text-only GraphRAG step coverage collapses as visual grounding increases: LightRAG falls from 84.6% text-only to 65.1% mixed to 44.9% visual-only, HippoRAG from 65.4% to 44.5% to 23.9%, and Microsoft GraphRAG from 75.2% to 57.2% to 40.1%. VisRAG stays below 50% on mixed (49.8%) and visual-only (49.4%) families, reaching only 9.3% accuracy on figure-to-table and 18.3% on table-to-figure. Page-level visual retrieval exposes page images but does not reliably identify the specific layout unit linked by the bridge entity, whereas multimodal graphs (MegaRAG 83.0% visual-only step coverage) better preserve cross-modal dependencies. See [[wiki/04-bridge-chain-reasoning-results|Bridge-Chain Reasoning Results]].

### Q7. How does multi-source synthesis accuracy vary by evidence composition, and what does that imply?

> [!tip]- Answer
> Text-only synthesis is consistently easiest and heterogeneous synthesis hardest: LightRAG drops from 46.6% text-only to 27.4% cross-modal and HippoRAG from 44.4% to 18.4%, while RAG-Anything reaches 43.2% and MegaRAG 42.7% on cross-modal synthesis. VisRAG does not close the gap despite page-image access (30.3% figure-only, 22.1% table-only, 22.7% cross-modal), showing page-level retrieval cannot aggregate multiple fine-grained evidence points. The pattern proves synthesis difficulty depends on whether facts are grounded in heterogeneous units, not merely on aggregating multiple facts. See [[wiki/04-bridge-chain-reasoning-results|Bridge-Chain Reasoning Results]].

### Q8. What baseline indexing and retrieval configurations were standardized, and what efficiency trade-offs does Table 5 report?

> [!tip]- Answer
> All systems are indexed independently at document level with official or default pipelines; only document input, model backend, and retrieval settings are standardized, with text-only GraphRAG on Qwen3-30B-A3B-Instruct plus Qwen3-Embedding-8B (top-k 3) and VisRAG/RAG-Anything/MegaRAG on Qwen3-VL-30B-A3B-Instruct (VisRAG with VisRAG-Ret top-3 pages; MegaRAG chunk top-k 6, no reranking). Per-document costs show RAG-Anything largest and most token-heavy (1,542.71 entities, 2,786.12 relationships, ~2.47M prompt tokens per doc) and LightRAG/MS-GraphRAG slowest to index (~2,348 and ~1,943 s/doc) versus HippoRAG (~118 s/doc) and VisRAG (~2.94 s/doc with no entity-relation graph. MegaRAG builds a smaller multimodal graph (804.59 entities, 1,142.22 relationships) but pays the highest retrieval cost (335.84 s/doc) from multimodal graph plus page-level retrieval. See [[wiki/05-references-and-related-work|References and Related Work]].

### Q9. What is the topology-enriched reference and step-coverage metric, and how reliable is step coverage across judges?

> [!tip]- Answer
> The reference yq augments the answer and evidence with the bridge entity bq and ordered trace for bridge questions or the required evidence set Pq for synthesis, and step coverage SC(q) scores covered bridge hops or synthesis evidence points via a judge comparing responses against annotated traces at temperature 0. Single-hop questions are excluded, so step coverage covers only the 1,722 multi-step questions. Reliability holds across Qwen3.5-35B-A3B, GLM-5.1, and GPT-5.1 judges with MegaRAG first and RAG-Anything second under every judge, hop-level pairwise agreement 0.8512–0.8958, and human-judge agreement 0.83–0.91 on a 100-unit spot check. See [[wiki/06-baseline-configuration-and-efficiency|Baseline Configuration and Efficiency]].

### Q10. What fine-grained Appendix C results show that retrieval coverage alone does not determine answer quality?

> [!tip]- Answer
> Approximate 95% confidence intervals preserve the main ranking (RAG-Anything 0.530 accuracy, MegaRAG 0.535 accuracy), while topology splits show RAG-Anything leads bridge-chain and synthesis retrieval but MegaRAG leads single-hop retrieval yet wins generation overall. Ordered paths are uneven: figure-to-text and table-to-text are easier than figure-to-table and table-to-figure where both hops need non-textual grounding, and comparison/contradiction synthesis patterns trail trend/causal ones. The 473-question UniDoc-Bench extension (60 financial/legal docs) replicates the ordering with RAG-Anything (0.5842 accuracy, 0.7632 step coverage) ahead of LightRAG and VisRAG. See [[wiki/07-additional-experimental-results|Additional Experimental Results]].

### Q11. Given the benchmark's stated bounds — sampled MMDocIR subset, three controlled topologies, limited system coverage, and heavy offline indexing costs — should a document-RAG team adopt multimodal GraphRAG as the default, and what would you recommend?

> [!tip]- Answer
> Treat multimodal GraphRAG as the default only for workloads requiring cross-modal bridge chains or multi-source synthesis, since RAG-Anything and MegaRAG reproduce their accuracy and step-coverage advantage on both MMDocIR and the UniDoc-Bench extension. For text-only single-hop or budget-constrained deployments, prefer lighter text-only GraphRAG or page retrieval because Table 5 indexing costs reach thousands of seconds and millions of tokens per document. Scope any adoption claim to the three tested topologies and validate on the team's own scientific, report, or enterprise layouts before generalizing. See [[wiki/08-system-comparison-and-synthesis-results|System Comparison and Synthesis Results]].
