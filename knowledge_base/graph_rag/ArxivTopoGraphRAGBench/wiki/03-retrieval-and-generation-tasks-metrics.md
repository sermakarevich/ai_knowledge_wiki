> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Retrieval and Generation Tasks and Metrics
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
---
## Retrieval stage
**Covers:** Section 4.1-equivalent — retrieval input, output, and evidence-structure objective

The retrieval stage takes a question q and the document's evidence-unit set D as input, and returns a ranked set of candidate contexts Rq = {r1, r2, ..., rk}.

Returned contexts may be:

- textual chunks
- graph nodes
- entity or relation descriptions
- multimodal summaries
- page-level visual contexts, depending on the retrieval system

> "The retrieval objective is not merely to find evidence related to the final answer, but to retrieve the evidence units and intermediate links required by the intended evidence structure."

Required coverage by topology:

| Question type | Required retrieval |
|---|---|
| Single-hop | Covering the source evidence unit |
| Bridge-chain | Both bridge evidence and target evidence, including the intermediate bridge entity |
| Synthesis | Required evidence points that jointly support the synthesis conclusion |

> "Thus, retrieval is evaluated as evidence-structure recovery rather than flat relevance ranking."

## Retrieval metrics
**Covers:** RAGAS context precision and recall with topology-enriched references

| Metric | Definition in chunk |
|---|---|
| Context precision | Whether relevant contexts are ranked ahead of irrelevant ones |
| Context recall | How much required reference information is covered by the retrieved contexts |

To make metrics sensitive to compositional requirements, the reference is expanded beyond the final answer:

- bridge-chain questions include reasoning traces and bridge entities
- synthesis questions include required evidence points

> "This enriched reference penalizes retrieval outputs that recover only final-hop evidence while missing bridge evidence or partially covering synthesis support."

Formal metric definitions are provided in Appendix B.

## Generation task and metrics
**Covers:** Section 4.2 — generation input, correctness requirements, and four metrics

The generation stage receives the question q and the retrieved contexts Rq, and produces an answer âq.

A correct response must satisfy both:

- answer-level: match the gold answer or synthesis conclusion
- structure-level: be grounded in retrieved evidence while covering required reasoning steps

> "A model may produce the correct final answer while omitting the bridge entity, skipping an intermediate hop, or relying on only one evidence source in a synthesis question."

| Metric | Definition in chunk |
|---|---|
| Answer accuracy | Agreement between generated answer and gold answer |
| Faithfulness | Whether generated claims are supported by retrieved contexts |
| Response relevancy | Whether the response addresses the question |
| Step coverage | Whether response covers reasoning steps specified by question structure (bridge-chain: bridge entity and target-hop result; synthesis: required evidence points) |

Formal metric definitions and judging protocol are in Appendix B.

## Experimental setup and main results
**Covers:** Sections 5–5.2 — evaluated systems, model configuration, and Table 2 aggregate results

Evaluated systems grouped by evidence representation:

- Text-only GraphRAG baselines LightRAG, HippoRAG, Microsoft GraphRAG: graphs from textual chunks, entities, relations, or summaries
- VisRAG: page-level visual retrieval testing whether direct page-image access suffices
- Multimodal GraphRAG RAG-Anything and MegaRAG: visual, tabular, and textual evidence in graph-structured retrieval

Model configuration:

- Text-only GraphRAG: Qwen3-30B-A3B-Instruct with Qwen3-Embedding-8B
- VisRAG: Qwen3-VL-30B-A3B-Instruct for generation and VisRAG-Ret for page-image retrieval
- Multimodal GraphRAG: Qwen3-VL-30B-A3B-Instruct with Qwen3-VL-Embedding-8B
- All LLM-based evaluation metrics use Qwen3.5-35B-A3B as judge

Table 2: Overall retrieval and generation performance on 2,024 questions:

| System | Context Precision | Context Recall | Answer Accuracy | Faithfulness | Response Relevancy | Step Coverage |
|---|---|---|---|---|---|---|
| LightRAG | 0.6952 | 0.6353 | 0.4045 | 0.7317 | 0.7269 | 0.6031 |
| HippoRAG | 0.3834 | 0.4353 | 0.3388 | 0.6517 | 0.5924 | 0.3952 |
| Microsoft GraphRAG | 0.6018 | 0.5839 | 0.3111 | 0.6802 | 0.6754 | 0.5402 |
| VisRAG | – | – | 0.3459 | – | 0.7688 | 0.4337 |
| RAG-Anything | 0.8093 | 0.7215 | 0.5300 | 0.8346 | 0.7808 | 0.7010 |
| MegaRAG | 0.7125 | 0.6632 | 0.5350 | 0.9930 | 0.8172 | 0.7329 |

Notes from chunk: step coverage computed over bridge-chain and synthesis questions only; VisRAG omitted from text-based retrieval evaluation and its faithfulness not reported because its context is page-level visual input; approximate 95% confidence intervals in Appendix C.

> "Multimodal GraphRAG systems achieve the strongest overall generation results."
> "Retrieval and generation do not produce identical system rankings."
> "This gap suggests that layout-grounded multimodal reasoning depends not only on retrieving relevant evidence, but also on aligning and composing the retrieved evidence according to the intended topology."

VisRAG limitation: despite direct page-image access, answer accuracy and step coverage remain substantially below multimodal GraphRAG, suggesting page-level visual context alone is insufficient for fine-grained layout units and cross-modal dependencies.

## Topology, modality, and bridge paths
**Covers:** Sections 5.3–5.4 — accuracy by topology/modality and ordered bridge path

Topology and modality findings:

- Performance generally declines from local grounding to structured multimodal reasoning.
- HippoRAG reaches 0.90 accuracy on single-hop text questions but drops to 0.17 on Bridge-MM; LightRAG drops from 0.71 to 0.30.
- VisRAG: 0.65 on figure questions, 0.56 on table questions, but 0.26 on Bridge-MM and 0.25 on Synthesis-MM.
- RAG-Anything: 0.48 on Bridge-MM and 0.43 on Synthesis-MM; MegaRAG: 0.53 and 0.43 respectively.
- Bridge-MM aggregates mixed-modality and visual-only bridge-chain questions; Synthesis-MM aggregates figure-only, table-only, and cross-modal synthesis questions.

> "Overall, these results indicate that multimodal document reasoning requires not only access to visual evidence, but also a mechanism for connecting heterogeneous evidence units."

Bridge-path findings:

- Text→text paths are relatively easier: LightRAG 57.6%, HippoRAG 49.5%, RAG-Anything 63.3%, MegaRAG 55.8%.
- Visual/tabular bridge grounding is much harder for text-only systems: LightRAG drops to 12.0% on figure→table and 7.5% on table→figure, while HippoRAG and Microsoft GraphRAG remain below 10% on both paths.

Family-level table excerpt present in chunk:

Answer Accuracy (%):

| Family | LightRAG | HippoRAG | Microsoft GraphRAG | VisRAG | RAG-Anything | MegaRAG |
|---|---|---|---|---|---|---|
| Text-only | 57.6 | 49.5 | 40.1 | 39.0 | 63.3 | 55.8 |
| Mixed | 36.6 | 23.5 | 23.1 | 26.9 | 44.2 | 50.4 |
| Visual-only | 18.4 | 7.4 | 11.9 | 24.3 | 53.8 | 57.8 |

Faithfulness (%):

| Family | LightRAG | HippoRAG | Microsoft GraphRAG | VisRAG | RAG-Anything | MegaRAG |
|---|---|---|---|---|---|---|
| Text-only | 77.9 | 75.2 | 75.2 | – | 92.4 | 98.6 |
| Mixed | 74.3 | 70.3 | 72.0 | – | 85.5 | 98.9 |
| Visual-only | 70.2 | 60.9 | 71.9 | – | 77.7 | 99.4 |

**Covers:** Retrieval/generation task definitions and topology-aware metrics; Sections 4.1–5.4 Tables 2 and family bridge-path tables on 2,024 questions.
