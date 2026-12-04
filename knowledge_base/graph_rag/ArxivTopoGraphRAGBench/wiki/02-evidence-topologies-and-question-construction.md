> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Multi-Evidence Reasoning Topologies and Question Construction
**In one sentence:** TopoGraphRAG-Bench builds questions directly from layout-grounded evidence units under three controlled topologies — single-hop, entity-mediated bridge-chain, and 3–6-source synthesis — with counterfactual validation that removes shortcut, pseudo-multimodal, and non-essential-evidence cases.
## Key points
- Questions are constructed directly from layout-grounded evidence units in complete documents, retaining page, layout, modality, and reasoning roles.
- Benchmark covers entity-mediated bridge chains and synthesis over 3–6 complementary evidence points, with topology-specific checks of evidence necessity.
- Built on MMDocIR with 201 randomly sampled documents covering nine of ten MMDocIR domains; layout-level "quotes" are reinterpreted as evidence units with document ID, page ID, layout ID, modality label, and semantic representation.
- Anchor discovery extracts salient entities per unit (text from original text; visual units from captions, topics, OCR, VLM descriptions), normalizes mentions with fuzzy matching, and uses recurring entities as semantic anchors for single-page, cross-page, and cross-modal instances.
- Bridge-chain questions compose two atomic QA pairs through a shared entity: the bridge QA asks for the entity indirectly without its surface form, the target QA mentions it explicitly, then an LLM rewrites the target by substituting the indirect description.
- Synthesis questions start from entities occurring in at least five evidence units, keep entities with at least three distinct facts after dedup, and pair each question with a structured answer linking evidence points to layouts/modalities plus a synthesis conclusion.
- Counterfactual topology validation removes bridge candidates answerable from either hop alone, cross-modal questions answerable from text-only context, and synthesis instances without at least three required evidence points via leave-one-out ablation.
---
## Multi-hop and multimodal foundations
**Covers:** chunk sections lines 3–13

Complex questions often require connecting multiple pieces of evidence rather than retrieving a single fact, per HotpotQA, 2WikiMultiHopQA, MuSiQue, and MultiHop RAG. Multimodal benchmarks extend this to text, tables, images, charts, and long documents, including MultiModalQA, CHARGE, BRIDGE, and DocHop QA. Building on these foundations, this benchmark constructs questions directly from layout-grounded evidence units in complete documents, retaining page, layout, modality, and reasoning roles, covering both entity-mediated bridge chains and synthesis over 3–6 complementary evidence points, with topology-specific checks of evidence necessity.

## Construction pipeline overview
**Covers:** Benchmark §3.1, pipeline overview

> "Starting from layout-grounded document units, we build evidence units, identify shared entities as cross-layout anchors, generate questions under three controlled evidence topologies, and apply counterfactual topology validation to remove shortcut questions, pseudo-multimodal questions, and synthesis questions that do not require multiple evidence sources."

## Layout-grounded evidence units
**Covers:** Benchmark §3.1, evidence units

Built on MMDocIR, a multimodal document retrieval corpus of long, visually rich documents; 201 documents randomly sampled. Layout-level "quotes" reinterpreted as layout-grounded evidence units: textual units retain original text; visual units (figures, tables) preserve original image and are augmented with OCR and VLM descriptions. Each unit keeps document ID, page ID, layout ID, modality label, and semantic representation for entity extraction, evidence linking, and question construction. The 201 documents cover nine of MMDocIR's ten application domains.

## Anchor discovery
**Covers:** Benchmark §3.1, anchor discovery

Inspired by MuSiQue's bottom-up strategy for constructing multi-hop questions from connected single-hop questions; adapted to multimodal document layouts. Instead of prompting an LLM over an entire document, questions are constructed over explicit evidence topologies: isolated units support direct retrieval questions, entity-linked units form bridge-chain questions, complementary evidence sets support multi-source synthesis. Per unit, salient entities/concepts extracted via LLM (textual from original text; visual from captions, topics, OCR outputs, VLM descriptions). Entity schema covers people, organizations, demographic groups, locations, dates, numerical values, metrics, and other domain-specific concepts. Mentions normalized with fuzzy matching to find recurring entities as semantic anchors; page and modality distributions used to construct single-page, cross-page, and cross-modal instances.

## Single-hop retrieval construction
**Covers:** Benchmark §3.1, single-hop

| Aspect | Value |
|---|---|
| Source | Individual text, figure, or table unit |
| Purpose | Evaluate local evidence grounding without compositional dependency |
| Gold evidence | Restricted to the source unit |
| Constraint | Answer must be recoverable without consulting any other layout |

Count: 302 (14.9%) of 2,024 questions.

## Bridge-chain construction
**Covers:** Benchmark §3.1, bridge-chain

Composed by joining two atomic QA pairs through a shared entity: bridge QA asks for the shared entity indirectly without mentioning its surface form; target QA explicitly mentions that entity and asks about an attribute, value, trend, or relation grounded in another evidence unit. An LLM rewrites the target question by replacing the explicit entity mention with the indirect description from the bridge QA.

Count: 1,014 (50.1%) of 2,024 questions. Bridge paths (ordered by hop sequence, from Table 1):

| Path | N |
|---|---|
| text→text | 337 |
| text→figure | 204 |
| text→table | 119 |
| figure→figure | 99 |
| table→table | 64 |
| figure→text | 62 |
| figure→table | 54 |
| table→text | 45 |
| table→figure | 30 |

## Multi-source synthesis construction
**Covers:** Benchmark §3.1, synthesis

Starting from shared entities, selects information-rich entities occurring in at least five evidence units and extracts concrete facts from each occurrence; for figures/tables the original image is additionally provided to a VLM for numerical/structural fidelity. After removing near-duplicate facts, retains entities with at least three distinct evidence facts; LLM identifies higher-level patterns (trends, contradictions, causal implications, group comparisons, summary-level observations). Each question paired with structured answer linking evidence points to specific layouts and modalities, plus concise synthesis conclusion.

Count: 708 (35.0%) of 2,024 questions. Synthesis sources (from Table 1):

| Sources | N |
|---|---|
| 3 evidence units | 575 |
| 4 evidence units | 101 |
| 5 evidence units | 23 |
| 6 evidence units | 9 |

## Dataset statistics (Table 1)
**Covers:** Table 1: Dataset statistics and fine-grained evidence topology

| Statistic | Number |
|---|---|
| Documents | 201 |
| Pages/doc (avg / median / max) | 45.5 / 27 / 318 |
| Evidence units/doc (avg / median / max) | 335.1 / 207 / 2,423 |
| Total Questions | 2,024 |
| Cross-page | 1,596 (78.9%) |
| Cross-modal | 773 (38.2%) |
| Figure/table-required | 1,353 (66.8%) |
| Gold evidence units (avg / median / max) | 2.3 / 2 / 6 |
| Gold pages (avg / median / max) | 2.1 / 2 / 6 |

Evidence modality:

| Modality | N |
|---|---|
| Text-only | 671 (33.2%) |
| Figure-only | 334 (16.5%) |
| Table-only | 246 (12.2%) |
| Cross-modal | 773 (38.2%) |

Single-hop modality breakdown: Figure-only 122, Table-only 113, Text-only 67. Synthesis modality breakdown: Text-only 267, Cross-modal 259, Figure-only 113, Table-only 69. Slash-separated values denote average / median / maximum; bridge paths ordered by hop sequence.

## Quality assurance and counterfactual validation
**Covers:** Benchmark §3.2, Quality Assurance

Question generation, answer generation, and quality assessment decoupled into independent LLM calls. For bridge-chain candidates: verify bridge entity not revealed in composed question, final answer not identical to bridge entity, two hops form coherent dependency. Single-source counterfactuals: provide only first-hop or second-hop evidence; instances answerable from either source alone removed as pseudo-multihop. Modality dependence: cross-modal questions re-tested with text-only context; cases still answerable without figures/tables removed. Evidence necessity: synthesis questions undergo leave-one-out ablations; only instances with at least three required evidence points retained. Manual audit: two PhD-level reviewers (multimodal LLM / RAG experience) audited 303 questions (15.0%), stratified by reasoning topology and evidence modality including borderline cases, on answer correctness, evidence grounding, attribution accuracy, modality necessity, topology consistency; Cohen's κ = 0.84; disagreements resolved by discussion; invalid instances revised or removed. Final strict benchmark: 2,024 questions across 201 documents (~15% single-hop, 50% bridge-chain, 35% synthesis).

## Task definition (evidence structure)
**Covers:** Task Definition §4 (as included in chunk)

Each document is a set of evidence units D = {ui}, each with modality mi ∈ {text, figure, table}, page index, layout identifier, and semantic representation from text, OCR, captions, or visual descriptions. Each question q provides gold answer aq, supporting evidence units Eq, reasoning type τq ∈ {single-hop, bridge-chain, synthesis}. Single-hop: answer grounded in one unit. Bridge-chain: ordered dependency path where an earlier hop resolves an intermediate entity/condition determining later unit relevance. Synthesis: multiple units jointly support a higher-level conclusion; no single source suffices.
