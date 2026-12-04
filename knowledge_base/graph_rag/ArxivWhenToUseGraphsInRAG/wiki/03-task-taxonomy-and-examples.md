> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Task Taxonomy and Examples
**In one sentence:** The chunk defines a four-level task taxonomy from fact retrieval to creative generation and argues existing benchmarks cannot test GraphRAG because their corpora are sparse and unstructured and their metrics ignore the graph pipeline, motivating the GraphRAG-Bench design with dual-density corpora and stage-specific metrics.
## Key points
- Level 1 Fact Retrieval tests isolated knowledge points with minimal reasoning and precise keyword matching, while Level 2 Complex Reasoning requires chaining multiple knowledge points across documents via logical connections.
- Level 3 Contextual Summarize synthesizes fragmented information into a coherent structured answer emphasizing logical coherence and context, while Level 4 Creative Generation requires inference beyond retrieved content in hypothetical or novel scenarios.
- Existing corpora are too sparse to test graph reasoning: average entities / relations are 170.6 / 73.2 for Ultradomain, 10.1 / 3.82 for MultiHop-RAG, and 39.3 / 12.7 for HotpotQA, which "falls far below the threshold of multi-hop reasoning."
- GraphRAG-Bench is built on two contrasting corpora — tightly structured NCCN medical guidelines with explicit hierarchies and standardized protocols, and loosely organized pre-20th-century Gutenberg novels with implicit non-linear narratives that minimize pretraining contamination.
- Evidence extraction transforms raw text into structured domain ontologies preserving contextual relationships and hierarchical dependencies, isolating self-contained subgraphs for basic retrieval and reconstructing multi-hop relational sequences for deeper inference.
- Question difficulty is calibrated by progressively integrating evidence types, from isolated subgraph fragments for retrieval tasks to global topology-aware reasoning for synthetic reasoning, rather than by factual scarcity or hop count.
- Graph quality is measured structurally by Node Count (domain coverage), Edge Count (semantic connectivity), Average Degree (mean edges per node), and Average Clustering Coefficient (triad completion, e.g. disease–treatment–symptom clusters).
---
## Four-level task taxonomy (Table 1)
**Covers:** Table 1 — Category / Task Name / Brief Description / Example

| Category | Task Name | Brief Description | Example |
|---|---|---|---|
| Level 1 | Fact Retrieval | "Require retrieving isolated knowledge points with minimal reasoning; mainly test precise keyword matching." | "Which region of France is Mont St. Michel located?" |
| Level 2 | Complex Reasoning | "Require chaining multiple knowledge points across documents via logical connections." | "How did Hinze's agreement with Felicia relate to the perception of England's rulers?" |
| Level 3 | Contextual Summarize | "Involve synthesizing fragmented information into a coherent, structured answer; emphasize logical coherence and context." | "What role does John Curgenven play as a Cornish boatman for the visitors exploring this region?" |
| Level 4 | Creative Generation | "Require inference beyond retrieved content, often involving hypothetical or novel scenarios." | "Retell the scene of King Arthur's comparison to John Curgenven and the exploration of the Cornish coastline as a newspaper article." |

Lower-level tasks validate retrieval capability while higher levels assess reasoning depth, ensuring models "balance precise fact extraction with clear contextual comprehension," with retrieval difficulty and reasoning complexity scaled progressively together.

## Why existing corpora fail (Table 2)
**Covers:** critique of existing benchmarks; Table 2 and Table 13 in Appendix E; Figure 2

Most datasets are built on generic sources like Wikipedia or news articles, which "lack structured domain-specific knowledge or explicit logical connections," so "a corpus with poorly defined conceptual hierarchies or loosely connected entities cannot meaningfully test whether graph-aware retrieval mechanisms improve multi-hop reasoning or preserve contextual coherence during knowledge integration."

Table 2: Average number of entities and relations across benchmarks (details in Table 13 in Appendix E):

| Metric | Ultradomain | MultiHop-RAG | HotpotQA |
|---|---|---|---|
| Avg Entities | 170.6 | 10.1 | 39.3 |
| Avg. Relations | 73.2 | 3.82 | 12.7 |

> "As shown in Table 2 and Table 13 in Appendix E, domain concepts and their hierarchical dependency appear sparsely in the corpus. This sparsity falls far below the threshold of multi-hop reasoning, which makes it impossible to assess GraphRAG's core strengths in leveraging domain hierarchies."

Even domain-oriented efforts such as UltraDomain, built from textbooks, "often fail to encode implicit hierarchies for real-world applications," and the absence of corpora with varying information densities "further restricts the evaluation of graph structures' scalability."

## Why output-only metrics fail
**Covers:** evaluation-metrics critique; Figure 3 framework preview

> "Third, current benchmarks fall short in evaluating GraphRAG since their evaluation metrics focus solely on the final outputs, answer accuracy or fluency, while treating GraphRAG's internal processes (graph construction, retrieval, and generation) as black boxes."

A holistic evaluation must cover "the efficiency of graph construction and the quality of the resulting graph, the structure and relevance of the knowledge retrieved via the graph, and finally, the faithfulness of the generated answer to this graph-derived context."

Figure 3 shows the overall framework of GraphRAG-Bench with three components: "(i) pipeline of benchmark construction (left), (ii) task classification by difficulty (upper right), and (iii) a multi-stage evaluation framework covering indexing, retrieval, and generation (lower right)."

## GraphRAG-Bench overview and task formulation (Sections 3–3.1)
**Covers:** Section 3 GRAPH RAG-BENCH; Section 3.1 TASK FORMULATION; Table 1 reference; Figure 2

GraphRAG-Bench consists of "(i) tasks of increasing difficulty, covering fact retrieval, multi-hop reasoning, Contextual Summarize, and creative generation, and (ii) real-world corpora with different information density, and (iii) a systematic evaluation across the entire pipeline, from graph construction and knowledge retrieval to final generation."

Traditional benchmarks focus on "simple fact retrieval or linear multi-hop reasoning, where answers depend on linking concepts or facts across a limited set of documents"; these test locating scattered information (retrieval difficulty) but "do not reflect real-world scenarios demanding complex logical synthesis (reasoning complexity)." The four tasks "progressively scale both retrieval difficulty and reasoning complexity" and "ensure more comprehensive evaluation" per Table 1. Figure 2 shows the distribution of question difficulty levels.

## Dataset construction (Section 3.2)
**Covers:** Section 3.2 DATASET CONSTRUCTION — corpus collection, logic and evidence extraction, question generation, relevance check

Corpus collection: "(i) integrating tightly structured domain data from NCCN medical guidelines to embed explicit hierarchies and standardized protocols, which provide dense conceptual relationships (e.g., treatment protocols linking symptoms, drugs, and outcomes) at scales exceeding typical domain corpora, and (ii) collecting loosely organized texts (pre-20th-century novels) from Gutenberg library to simulate real-world documents with implicit, non-linear narratives, ensuring the corpus reflects the complexity of unstructured knowledge while minimizing pretraining contamination."

Logic and evidence extraction: "systematically transforms raw text into structured domain ontologies. These ontologies preserve not only entities but also their contextual relationships and hierarchical dependencies, enabling the extraction of fine-grained evidence that reflects both localized factual clusters and interconnected reasoning chains." It "isolates self-contained subgraphs for basic retrieval while reconstructing multi-hop relational sequences that expose deeper inferential patterns."

Question generation: "we generate the questions according to the complexity of the underlying evidence. Rather than treating difficulty as a function of factual scarcity or hop count, we calibrate questions by progressively integrating evidence types, from isolated subgraph fragments for retrieval tasks to global topology-aware reasoning for synthetic reasoning." Complex questions thus require "not merely aggregating discrete facts but synthesizing contextual hierarchies and domain-specific ontologies."

Relevance check and refinement: "rigorous validation and refinement processes after initial construction. Full methodological details are provided in Appendix C, while the visualization of our datasets is in Appendix E." Novel and Medical dataset details are in Appendix C.

## Evaluation metrics — graph quality (Section 3.3, part 1)
**Covers:** Section 3.3 EVALUATION METRICS — Graph Quality subsection with equations (1)–(2)

> "GraphRAG constructs graphs to represent the domain concepts and their relations, which enables structured and effective knowledge organization."

- "NODE COUNT quantifies the number of entities extracted during knowledge graph construction. Higher values imply broader domain coverage and finer-grained knowledge representation."
- "EDGE COUNT measures the number of relations among entities. Higher values indicate denser semantic connectivity, facilitating multi-hop reasoning and complex query handling."
- "AVERAGE DEGREE captures global connectivity by averaging the number of edges per node. Higher values of AVERAGE DEGREE indicate more integrated knowledge representations, enabling efficient cross-node traversal. It is computed as:" `AVERAGE DEGREE = (1/|V|) Σ deg(v), v ∈ V`, "where V is the set of nodes, and deg(v) is the degree of node v." (1)
- "AVERAGE CLUSTERING COEFFICIENT evaluates local neighborhood connectivity via triad completion. Higher values, common in domain-specific clusters (e.g., disease–treatment–symptom in medical graphs), indicate coherent subgraphs that support localized reasoning. It can be obtained by:" `AVERAGE CLUSTERING COEFFICIENT = (1/|V|) Σ C(v), C(v) = 2·T(v) / (deg(v)·(deg(v)−1))`. (2) "Here, C(v) is the clustering coefficient of node v, with T(v) denoting its centered triangle number."

The chunk then begins Retrieval Performance ("CONTEXT RELEVANCE measures how well the retrieved content aligns with the…") but cuts off at page 6, so recall/relevance metric definitions are not included here.

**Covers:** Table 1 (four-level taxonomy) through Table 2, Figure 2–Figure 3, Sections 3–3.3 Graph Quality (ICLR 2026 paper pp. 4–6); retrieval-performance metrics cut off mid-sentence and are excluded.
