> [[index|Wiki]] | [[summary|Summary]]

# TopoGraphRAG-Bench: Evaluating Multimodal GraphRAG on Layout-Grounded Evidence Reasoning — Digest

## 1. [[wiki/01-topographrag-bench-overview|TopoGraphRAG-Bench: Evaluating Multimodal GraphRAG on Layout-Grounded Evidence Reasoning — Overview]]
**In one sentence:** TopoGraphRAG-Bench is a layout-grounded benchmark of 2,024 questions over 201 visually rich long documents that evaluates whether text-only, page-level visual, and multimodal GraphRAG systems recover the intended evidence topology across three controlled structures — single-hop retrieval, bridge-chain reasoning, and multi-source synthesis.
## Key points
- Real-world documents distribute evidence across text, tables, figures, captions, and layouts, so answering complex questions requires recovering the evidence topology connecting heterogeneous units, not just retrieving passages.
- Existing GraphRAG evaluations remain largely text-centered (chunks, entities, relations, summaries), while multimodal document RAG benchmarks assess cross-modal retrieval/generation without directly evaluating recovery of the intended evidence topology.
- TopoGraphRAG-Bench comprises 2,024 questions over 201 long, visually rich documents: 302 single-hop, 1,014 bridge-chain, and 708 synthesis questions, including 773 cross-modal instances.
- Questions are constructed bottom-up from text, figure, and table evidence units under three controlled topologies — single-hop retrieval, bridge-chain reasoning, and multi-source synthesis — rather than from whole-document prompts.
- Counterfactual validation enforces shortcut resistance, modality necessity, and evidence necessity so each instance preserves its intended evidence structure.
- Evaluation covers text-only GraphRAG, page-level visual retrieval (VisRAG-style), and multimodal GraphRAG systems using retrieval, generation, and topology-aware reasoning metrics.
- Main finding: multimodal GraphRAG achieves the strongest overall performance but still fails when visual-textual alignment or multi-unit composition is incomplete; text-only GraphRAG misses figure/table dependencies and page-level visual retrieval lacks fine-grained structure for topology recovery.

## 2. [[wiki/02-evidence-topologies-and-question-construction|Multi-Evidence Reasoning Topologies and Question Construction]]
**In one sentence:** TopoGraphRAG-Bench builds questions directly from layout-grounded evidence units under three controlled topologies — single-hop, entity-mediated bridge-chain, and 3–6-source synthesis — with counterfactual validation that removes shortcut, pseudo-multimodal, and non-essential-evidence cases.
## Key points
- Questions are constructed directly from layout-grounded evidence units in complete documents, retaining page, layout, modality, and reasoning roles.
- Benchmark covers entity-mediated bridge chains and synthesis over 3–6 complementary evidence points, with topology-specific checks of evidence necessity.
- Built on MMDocIR with 201 randomly sampled documents covering nine of ten MMDocIR domains; layout-level "quotes" are reinterpreted as evidence units with document ID, page ID, layout ID, modality label, and semantic representation.
- Anchor discovery extracts salient entities per unit (text from original text; visual units from captions, topics, OCR, VLM descriptions), normalizes mentions with fuzzy matching, and uses recurring entities as semantic anchors for single-page, cross-page, and cross-modal instances.
- Bridge-chain questions compose two atomic QA pairs through a shared entity: the bridge QA asks for the entity indirectly without its surface form, the target QA mentions it explicitly, then an LLM rewrites the target by substituting the indirect description.
- Synthesis questions start from entities occurring in at least five evidence units, keep entities with at least three distinct facts after dedup, and pair each question with a structured answer linking evidence points to layouts/modalities plus a synthesis conclusion.
- Counterfactual topology validation removes bridge candidates answerable from either hop alone, cross-modal questions answerable from text-only context, and synthesis instances without at least three required evidence points via leave-one-out ablation.

## 3. [[wiki/03-retrieval-and-generation-tasks-metrics|Retrieval and Generation Tasks and Metrics]]
**In one sentence:** Retrieval is defined as evidence-structure recovery over ranked contexts and generation as answer-plus-reasoning-step production, both evaluated with topology-enriched references on 2,024 questions where multimodal GraphRAG systems lead but still degrade on cross-modal composition.
## Key points
- Retrieval takes question q and evidence-unit set D and returns ranked contexts Rq = {r1,...,rk}, which may be textual chunks, graph nodes, entity/relation descriptions, multimodal summaries, or page-level visual contexts.
- Retrieval must recover the intended evidence structure: single-hop needs the source unit, bridge-chain needs bridge plus target evidence including the intermediate bridge entity, and synthesis needs the required joint evidence points.
- Retrieval is scored with RAGAS context precision (relevant ranked ahead of irrelevant) and context recall (coverage of required reference), with references expanded to include reasoning traces and bridge entities for bridge-chain and required evidence points for synthesis.
- Generation receives q and Rq and must satisfy answer-level and structure-level requirements: matching the gold answer or synthesis conclusion while grounding in retrieved evidence and covering required reasoning steps.
- Generation is scored with answer accuracy, faithfulness (claims supported by retrieved contexts), response relevancy (addresses the question), and step coverage (bridge entity plus target-hop result; synthesis evidence points).
- On 2,024 questions, RAG-Anything leads retrieval (0.8093 precision, 0.7215 recall) while MegaRAG leads generation (0.5350 accuracy, 0.9930 faithfulness, 0.8172 relevancy, 0.7329 step coverage).
- Retrieval and generation rankings diverge: RAG-Anything has best retrieval but MegaRAG has stronger faithfulness, relevancy, and step coverage, showing layout-grounded reasoning needs alignment and composition beyond relevance.
- Modality gaps are large: HippoRAG drops from 0.90 on single-hop text to 0.17 on Bridge-MM, LightRAG from 0.71 to 0.30, and text→text bridge paths (~40–63% accuracy) far exceed figure→table and table→figure paths where text-only systems fall below 10–12%.

## 4. [[wiki/04-bridge-chain-reasoning-results|Bridge-Chain Reasoning Results]]
**In one sentence:** Text-only GraphRAG step coverage collapses on visual-only bridge paths while page-level visual retrieval does not recover bridge dependencies and multimodal GraphRAG preserves cross-modal dependencies better but still varies by ordered path.
## Key points
- LightRAG step coverage falls from 84.6% on text-only bridge paths to 65.1% on mixed paths and 44.9% on visual-only paths.
- HippoRAG declines more sharply from 65.4% on text-only paths to 44.5% on mixed paths and 23.9% on visual-only paths.
- Microsoft GraphRAG step coverage is 75.2% text-only, 57.2% mixed, and 40.1% visual-only, showing the same degradation is not limited to final-answer accuracy.
- VisRAG step coverage remains below 50% on mixed (49.8%) and visual-only (49.4%) bridge families, with ordered-path accuracy of 32.9% on figure→figure, 26.6% on table→table, 9.3% on figure→table, and 18.3% on table→figure.
- RAG-Anything and MegaRAG reach 51.8% accuracy on figure→table, and MegaRAG reaches 65.0% on table→figure, with MegaRAG step coverage of 85.2% text-only, 79.9% mixed, and 83.0% visual-only.
- On synthesis by evidence composition, LightRAG drops from 46.6% text-only to 27.4% cross-modal and HippoRAG drops from 44.4% to 18.4%, while RAG-Anything achieves 43.2% and MegaRAG 42.7% on cross-modal synthesis.
- MegaRAG achieves 83.0% step coverage on visual-only bridge paths compared with 44.9% for LightRAG and 49.4% for VisRAG, yet remaining variation across ordered paths shows modality alignment remains a central bottleneck.

## 5. [[wiki/05-references-and-related-work|References and Related Work]]
**In one sentence:** This chunk lists references [16]–[32] grounding the benchmark in multi-hop, multimodal document, and GraphRAG literature, and opens the appendix by defining its structure and reporting baseline indexing/retrieval configurations with per-document efficiency and graph-size statistics.
## Key points
- References [16]–[32] span multi-hop QA (HotpotQA, MuSiQue, MultiHop-RAG), multimodal document benchmarks (MultimodalQA, DocBench, UniDoc-Bench, Real-MM-RAG, VisRAG), and GraphRAG systems/analyses (Raptor, Think-on-Graph, When to use graphs in RAG, In-depth analysis of graph-based RAG).
- The appendix overview defines four sections: A (baseline configuration and efficiency), B (evaluation metrics and topology-aware step coverage), C (fine-grained synthesis-pattern results), D (limitations), and E (license/data-use and MMDocIR relation).
- All systems are indexed independently at document level using official/framework-default pipelines unless explicitly specified; text-only GraphRAG uses layout-grounded text chunks, VisRAG indexes page images, and multimodal GraphRAG indexes textual, tabular, and visual layout units natively.
- Table 4 standardizes only document input, model backend, and retrieval settings: LightRAG/HippoRAG/MS-GraphRAG use Qwen3-30B-A3B-Instruct + Qwen3-Embedding-8B with top-k=3, while VisRAG/RAG-Anything/MegaRAG use Qwen3-VL-30B-A3B-Instruct (VisRAG with VisRAG-Ret, top-3 pages; MegaRAG chunk top-k=6, reranking disabled).
- Table 5 reports per-document (201-document denominator) runtime, LLM calls/tokens, and graph size: RAG-Anything is largest/most token-heavy (1542.71 entities, 2786.12 relationships, 2470006.99 prompt tokens/doc), and LightRAG/MS-GraphRAG show high indexing cost (2347.73 and 1942.94 s/doc) versus HippoRAG (117.95 s/doc) and VisRAG (2.94 s/doc indexing, no entity-relation graph).
- MegaRAG builds a smaller multimodal graph (804.59 entities, 1142.22 relationships, 45.55 chunks/doc) but has the highest retrieval cost (335.84 s/doc) due to its multimodal graph and page-level retrieval, while VisRAG has lowest indexing/retrieval cost but exposes no fine-grained graph statistics.
- Efficiency is split into indexing versus retrieval+generation because GraphRAG moves entity, relationship, community, and multimodal-graph construction offline; missing Table 5 entries mean not applicable or not recorded.

## 6. [[wiki/06-baseline-configuration-and-efficiency|Baseline Configuration and Efficiency (Table 5 Scope, Metrics, Step-Coverage Reliability)]]
**In one sentence:** This chunk frames Table 5 efficiency/index statistics normalized by the 201-document denominator while defining the topology-enriched reference, RAGAS-derived metrics, topology-aware step coverage, and the multi-judge plus human reliability checks for step coverage.
## Key points
- Table 5 normalizes runtime, token usage, and graph/index sizes by the 201-document benchmark denominator, with "–" meaning not applicable or not recorded, and no Table 5 system rows are present in this chunk.
- VisRAG is a visual page-retrieval baseline that does not construct an entity-relation graph, so its text-based retrieval RAGAS scores and faithfulness are not reported or directly comparable.
- Retrieval and answer quality are evaluated against a topology-enriched reference yq that adds bridge entity bq, ordered trace πq, or synthesis evidence set Pq to the answer and evidence.
- Context precision, context recall, faithfulness, response relevancy, and answer accuracy follow RAGAS-style definitions, with step coverage SC(q) separately scoring required bridge hops or synthesis evidence points.
- Step-coverage reliability uses three fixed-response judges (Qwen3.5-35B-A3B, GLM-5.1, GPT-5.1 at temperature 0) over 1,722 multi-step questions, excluding 302 single-hop questions.
- MegaRAG and RAG-Anything rank first and second in mean step coverage under every judge, with hop-level pairwise agreement 0.8512–0.8958 and human–judge agreement 0.83–0.91 on a 100-unit spot check.

## 7. [[wiki/07-additional-experimental-results|Additional Experimental Results (Appendix C)]]
**In one sentence:** Appendix C provides fine-grained uncertainty intervals, topology- and path-level breakdowns, and a UniDoc-Bench extension showing that retrieval coverage alone does not determine answer quality and that visual/tabular and comparison/contradiction patterns remain hardest.
## Key points
- 95% CIs (mean ± 1.96 SE over non-missing per-question scores) preserve main ranking: RAG-Anything leads answer accuracy at 0.530 [0.515, 0.545] and MegaRAG at 0.535 [0.521, 0.549], with step coverage 0.701 [0.685, 0.717] and 0.733 [0.718, 0.748].
- MegaRAG reaches faithfulness 0.993 [0.991, 0.995]; step-coverage CIs use only 1,722 non-single-hop (bridge-chain + synthesis) questions.
- By topology, RAG-Anything has strongest retrieval on bridge-chain (0.881 precision / 0.793 recall) and synthesis (0.691 / 0.580), while MegaRAG is strongest on single-hop (0.911 / 0.906).
- Ordered bridge paths are uneven: figure→text (e.g., RAG-Anything 71.0% accuracy, 91.1% step coverage) and table→text are easier than figure→table and table→figure where both hops need non-textual grounding or cross-modal alignment.
- Hardest bridge paths by accuracy are table→figure (LightRAG 7.5%, HippoRAG 2.5%, MS GraphRAG 1.7%) and figure→table (12.0%, 2.8%, 8.8%), versus text→text (57.6%, 49.5%, 40.1%).
- Synthesis accuracy varies by relation type: comparison (e.g., RAG-Anything 39.2%, MegaRAG 34.8%) and contradiction are often challenging versus trend (50.7%, 48.6%) and causal (54.0%, 54.0%).
- UniDoc-Bench extension (60 financial/legal docs → 5,134 atomic + 2,137 bridge-chain candidates → retained 473: 72 single-hop, 236 bridge-chain, 165 synthesis) replicates ranking: RAG-Anything 0.5842 accuracy / 0.7632 step coverage beats LightRAG (0.5356 / 0.5716) and VisRAG (0.3800 / 0.5021).

## 8. [[wiki/08-system-comparison-and-synthesis-results|System Comparison and Synthesis Results]]
**In one sentence:** On the extension set with fixed construction, configurations, and evaluation protocol, RAG-Anything leads answer accuracy and step coverage in the same ordering as MMDocIR, supporting generalizability of the methodology and of the multimodal GraphRAG advantage, with stated bounds on corpus, topologies, systems, and data use.
## Key points
- RAG-Anything achieves the highest answer accuracy at 0.5842, compared with 0.5356 for LightRAG and 0.3800 for VisRAG.
- RAG-Anything achieves the highest step coverage at 0.7632, compared with 0.5716 for LightRAG and 0.5021 for VisRAG.
- Both metrics reproduce the ordering observed on MMDocIR: RAG-Anything outperforms LightRAG, which in turn outperforms VisRAG.
- With construction procedure, system configurations, and evaluation protocol held fixed across corpora, the results support applicability of the methodology beyond MMDocIR.
- The advantage of multimodal GraphRAG in final-answer correctness and coverage of required reasoning content persists on the extension set for the three representative systems evaluated.
- The benchmark is bounded by its sampled MMDocIR subset: document domains, layout styles, and evidence distributions are limited, with future extension to scientific papers, reports, manuals, and real-world enterprise documents.
- Evaluation covers only three controlled topologies — single-hop retrieval, bridge-chain reasoning, and multi-source synthesis — and evaluated paradigms — text-only GraphRAG, page-level visual retrieval, and multimodal GraphRAG — under controlled generation/embedding settings with substantial offline indexing costs noted.
- The benchmark uses 201 documents plus layout-grounded units from the MMDocIR evaluation dataset, with source materials under upstream MMDocIR terms and new questions, answers, topology labels, bridge entities, synthesis points, and validation metadata released for academic and noncommercial research use with citation of both works.

## The argument in five moves
1. Complex document QA is reframed from retrieving isolated passages to recovering the evidence topology that links heterogeneous text, figure, and table units across layouts.
2. TopoGraphRAG-Bench operationalizes this with 2,024 questions over 201 long documents built bottom-up from layout-grounded evidence units under single-hop, entity-mediated bridge-chain, and 3–6-source synthesis topologies, with counterfactual validation for shortcut resistance, modality necessity, and evidence necessity.
3. Retrieval and generation are then defined and scored as structure recovery — RAGAS context precision/recall over topology-enriched references plus answer accuracy, faithfulness, relevancy, and hop/evidence-point step coverage.
4. Across text-only GraphRAG, page-level visual retrieval, and multimodal GraphRAG systems, multimodal GraphRAG leads overall (RAG-Anything retrieval 0.8093/0.7215; MegaRAG generation 0.5350 accuracy, 0.9930 faithfulness, 0.7329 step coverage) yet rankings diverge between retrieval and generation and collapse on visual-only bridge paths and cross-modal/heterogeneous synthesis.
5. Fine-grained path, pattern, uncertainty, reliability, and UniDoc-Bench extension results confirm retrieval coverage alone does not determine answer quality and replicate the multimodal advantage ordering, bounding the claims to three controlled topologies and motivating GraphRAG beyond text-derived graphs toward explicit layout, cross-modal alignment, and reasoning-role modeling.
