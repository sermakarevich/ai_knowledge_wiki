[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Baseline Configuration and Efficiency (Table 5 Scope, Metrics, Step-Coverage Reliability)
**In one sentence:** This chunk frames Table 5 efficiency/index statistics normalized by the 201-document denominator while defining the topology-enriched reference, RAGAS-derived metrics, topology-aware step coverage, and the multi-judge plus human reliability checks for step coverage.
## Key points
- Table 5 normalizes runtime, token usage, and graph/index sizes by the 201-document benchmark denominator, with "–" meaning not applicable or not recorded, and no Table 5 system rows are present in this chunk.
- VisRAG is a visual page-retrieval baseline that does not construct an entity-relation graph, so its text-based retrieval RAGAS scores and faithfulness are not reported or directly comparable.
- Retrieval and answer quality are evaluated against a topology-enriched reference yq that adds bridge entity bq, ordered trace πq, or synthesis evidence set Pq to the answer and evidence.
- Context precision, context recall, faithfulness, response relevancy, and answer accuracy follow RAGAS-style definitions, with step coverage SC(q) separately scoring required bridge hops or synthesis evidence points.
- Step-coverage reliability uses three fixed-response judges (Qwen3.5-35B-A3B, GLM-5.1, GPT-5.1 at temperature 0) over 1,722 multi-step questions, excluding 302 single-hop questions.
- MegaRAG and RAG-Anything rank first and second in mean step coverage under every judge, with hop-level pairwise agreement 0.8512–0.8958 and human–judge agreement 0.83–0.91 on a 100-unit spot check.
---
## Table 5 scope note
Table 5 is described as: "Efficiency and index statistics for evaluated RAG systems. Runtime, token usage, and graph/index sizes are normalized by the 201-document benchmark denominator. “–” denotes not applicable or not recorded in the available artifact. VisRAG is a visual page retrieval baseline and does not construct an entity-relation graph."

No Table 5 per-system efficiency or index-size rows appear in this chunk body.

**Covers:** baseline configurations, index statistics, and efficiency (chunk 06-table-5-efficiency-and-index-statistics)
## Topology-enriched reference
> "Topology-enriched reference. Standard RAG evaluation usually compares retrieved contexts against the final answer alone. In our benchmark, the reference also includes the reasoning structure required by the question."

Definition given:

- τq = single: yq = (aq, Eq)
- τq = bridge: yq = (aq, Eq, bq, πq), where "bq is the bridge entity, πq is the ordered bridge reasoning trace"
- τq = synthesis: yq = (aq, Eq, Pq), where "Pq is the set of required synthesis evidence points"

"This reference is used for retrieval evaluation and for topology-aware judging."

**Covers:** topology-enriched reference definition
## Context precision, recall, accuracy, faithfulness, relevancy
Context precision: "Following the RAGAS context precision metric, we evaluate whether relevant contexts are ranked before irrelevant ones." Let "vk = Rel(rk, q, yq) ∈ {0, 1} indicate whether retrieved context rk is relevant to the topology-enriched reference." Precision at rank k: "Pk = (1/k) Σ_{i=1}^{k} vi". Score CP(q) weights Pk by vk and averages over retrieved relevant contexts, else 0.

Context recall: "Following RAGAS context recall, we decompose the topology-enriched reference yq into atomic reference claims Cq." Let "uc = Supp(c, Rq) ∈ {0, 1} indicate whether claim c is supported by the retrieved contexts." Then "CR(q) = (1/|Cq|) Σ_{c∈Cq} uc". "For bridge-chain questions, Cq includes claims about both the bridge evidence and the target evidence. For synthesis questions, Cq includes the required evidence points and the synthesis conclusion."

Answer accuracy: "Acc(q) = Jacc(q, âq, aq) ∈ [0, 1], where the judge assigns full credit to semantically equivalent answers, zero credit to incorrect or irrelevant answers, and partial credit when a response captures only part of a multi-evidence answer." "Direct single-hop answers are judged primarily by semantic equivalence to the gold answer, while bridge and synthesis answers are judged against the full gold conclusion."

Faithfulness: "Following the RAGAS faithfulness metric, we decompose the generated answer âq into atomic response claims Dq." Let "wd = Supp(d, Rq) ∈ {0, 1} indicate whether response claim d is supported by the retrieved context." Then "Faith(q) = (1/|Dq|) Σ_{d∈Dq} wd". "This metric measures grounding in the retrieved evidence rather than agreement with the gold answer."

Response relevancy: "Following the RAGAS response relevancy metric, the judge generates N question variants {gi(âq)}_{i=1}^{N} from the response and compares them with the original question by embedding similarity." Score: "RelAns(q) = (1/N) Σ_{i=1}^{N} Egi · Eo / (‖Egi‖ ‖Eo‖)". "Intuitively, a response is relevant when the original question can be reconstructed from the answer content."

Metric applicability: "Text-based context precision, context recall, and faithfulness require retrieved contexts that can be represented as textual or structured evidence strings. VisRAG retrieves page-level visual inputs rather than fine-grained textual evidence units, so its retrieval RAGAS scores and text-based faithfulness are not directly comparable to the GraphRAG systems and are not reported."

**Covers:** RAGAS-derived metric definitions and VisRAG applicability caveat
## Topology-aware step coverage
Required step set Sq:

- τq = bridge: Sq = {sbridge, starget}, "the required steps correspond to the bridge and target hop results"
- τq = synthesis: Sq = {sp : p ∈ Pq}, "they correspond to the required evidence points; the synthesis conclusion is evaluated by answer accuracy rather than counted as an additional step"
- "Because single-hop questions do not contain an intermediate or multi-source reasoning structure, step coverage is reported only for bridge-chain and synthesis questions."

Protocol: "For each bridge-chain question, the judge receives four inputs: the question, the gold answer, the annotated per-hop reasoning trace, and the system response. Each hop in the trace specifies a sub-question, its gold result, and the source modality." "The judge compares the response with the annotated trace and marks a hop as covered when the response clearly conveys the corresponding gold result, allowing for differences in wording." "Synthesis questions follow the same protocol, with the annotated evidence points replacing the per-hop reasoning trace and a covered/not-covered decision assigned to each required evidence point."

Let "zs = 1 if the judge marks step or evidence point s as covered, and zs = 0 otherwise." Then "SC(q) = (1/|Sq|) Σ_{s∈Sq} zs". "Coverage does not require the response to present an explicitly enumerated reasoning chain."

> "Answer accuracy and step coverage jointly assess final-answer correctness and coverage of the required reasoning content. A response may provide the correct final answer while omitting intermediate results, or cover some required steps without reaching the correct answer."

**Covers:** step-coverage definition and judging protocol
## Reliability of step coverage (B.2)
"We assess the reliability of step coverage using three judges from distinct model families: Qwen3.5-35B-A3B, GLM-5.1, and GPT-5.1. All six systems' responses are held fixed, and each judge applies the scoring protocol defined above at temperature 0. The analysis covers 1,722 multi-step questions, comprising 1,014 bridge-chain and 708 synthesis questions. The remaining 302 single-hop questions are excluded."

Table 6 — Mean step coverage under three model judges (Qwen3.5 denotes Qwen3.5-35B-A3B):

| System | Qwen3.5 | GLM-5.1 | GPT-5.1 |
|---|---|---|---|
| LightRAG | 0.6031 | 0.6121 | 0.6743 |
| HippoRAG | 0.3952 | 0.4153 | 0.4858 |
| Microsoft GraphRAG | 0.5402 | 0.5721 | 0.6029 |
| VisRAG | 0.4337 | 0.5024 | 0.4783 |
| RAG-Anything | 0.7010 | 0.7349 | 0.7442 |
| MegaRAG | 0.7329 | 0.7723 | 0.7601 |

Finding: "Although absolute scores vary, MegaRAG and RAG-Anything consistently achieve the highest and second-highest scores, respectively. Their advantage over the text-only GraphRAG and page-level visual retrieval baselines therefore persists across evaluator families."

Hop-level cross-judge agreement: "Each evaluation unit consists of one annotated bridge-chain hop or synthesis evidence point within a fixed system response." Table 7 "shows overall agreement ranging from 0.8512 to 0.8958, with κ ranging from 0.7054 to 0.7923. Agreement remains high under both topologies: topology-specific agreement ranges from 0.8479 to 0.9028, and κ ranges from 0.7002 to 0.8039."

| Judge pair | Overall Agreement | Overall κ | Bridge-chain Agreement | Bridge-chain κ | Synthesis Agreement | Synthesis κ |
|---|---|---|---|---|---|---|
| Qwen3.5 / GLM-5.1 | 0.8592 | 0.7208 | 0.8663 | 0.7328 | 0.8529 | 0.7105 |
| Qwen3.5 / GPT-5.1 | 0.8512 | 0.7054 | 0.8479 | 0.7002 | 0.8541 | 0.7103 |
| GLM-5.1 / GPT-5.1 | 0.8958 | 0.7923 | 0.9028 | 0.8039 | 0.8896 | 0.7814 |

Human spot-check: "We manually annotated a stratified sample of 100 evaluation units, consisting of 50 bridge-chain hops and 50 synthesis evidence points. The sample covered all six systems and included cases where the model judges agreed and cases where they disagreed." "Agreement ranges from 0.83 to 0.91, with Cohen's κ ranging from 0.6561 to 0.8190."

| Comparison | Agreement | Cohen's κ |
|---|---|---|
| Human / Qwen3.5 | 0.8300 | 0.6561 |
| Human / GLM-5.1 | 0.8800 | 0.7580 |
| Human / GPT-5.1 | 0.9100 | 0.8190 |

**Covers:** B.2 reliability analysis including Tables 6–8
