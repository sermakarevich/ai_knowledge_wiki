> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Naive RAG Baselines and Foundations
**In one sentence:** Naive RAG (Lewis et al., 2020) chunks external sources into vectors, retrieves by keyword/vector similarity, and injects chunks into the LLM prompt — but its flat, chunk-based structure limits multi-hop reasoning, contextual relationships, and context-window efficiency, motivating GraphRAG's graph-based representation plus a new benchmark, GraphRAG-Bench, with stated unimodal and evaluative scope limits.
## Key points
- Naive RAG operates in three steps — knowledge preparation (chunking plus vector indexing), retrieval (keyword matching or vector similarity), and integration (retrieved chunks plus query into an LLM prompt).
- Modern naive-RAG extensions add hierarchical layered retrieval, broaden-then-refine multi-phase retrieval, autonomous decomposition into executable subqueries, and query-complexity-aware real-time retrieval tactics.
- Limitation (i): vector-database chunk retrieval only surfaces chunks containing anchor entities, so query expansion and metadata enrichment cannot restore disconnected cross-chunk relations needed for multi-hop and domain-specific synthesis.
- Limitation (ii): chunking discards hierarchical and conceptual dependencies between specialized terms and abstract concepts, leaving models unable to reconstruct professional knowledge networks from fragmented chunks.
- Limitation (iii): vector-similarity retrieval floods fixed LLM context windows with redundant content, and pruning, fine-tuning, and sliding windows cannot add the missing explicit inter-chunk relational links.
- GraphRAG variants improve on this via hierarchical community plus local/global search (Microsoft GraphRAG / LazyGraphRAG), dual-level retrieval and graph indexing (LightRAG), soft pruning plus graph-aware prompt tuning (GRAG), task-specific schema selection (StructRAG), and expert schemas with conceptual semantic reasoning (KAG).
- GraphRAG-Bench is proposed because HotpotQA, MultiHopRAG, and UltraDomain fail on problem design and corpus composition, and DIGIMON-style architectural comparisons miss hierarchical-expertise plus narrative synthesis; it uses hybrid corpora, increasing-complexity tasks, and stage-specific metrics for construction, retrieval, and synthesis failures.
- Stated scope limits: the benchmark is unimodal (text-only, excluding visual/tabular/temporal data), and LLMs were used only as writing assistants for grammar, clarity, and initial table formatting, with authors retaining final content decisions.
---
## Naive RAG: three steps
> "The naive RAG systems (Lewis et al., 2020) operate through three key steps: knowledge preparation, retrieval, and integration."

| Step | Mechanism in chunk |
|---|---|
| Knowledge preparation | External sources such as documents, databases, or webpages are divided into manageable textual chunks and converted into vector representations for efficient indexing. |
| Retrieval | On a user query, the system searches for relevant chunks using keyword matching or vector similarity measures. |
| Integration | Retrieved chunks are combined with the original query to create an informed prompt for the LLM's response. |

**Covers:** chunk opening, naive RAG definition
## Modern extensions of naive RAG
- Hierarchical architectures maintaining document organization via layered retrieval processes (Chen et al., 2024a; Li et al., 2024).
- Multi-phase retrieval that first broadens then refines context selection (Glass et al., 2022; Xu et al., 2023).
- Autonomous query parsing that breaks intricate questions into executable subqueries (Asai et al., 2023).
- Context-aware systems modifying retrieval tactics in real-time by query complexity and intent (Tang et al., 2024; Sarthi et al., 2024).
- Claimed gains: improving context awareness, retrieval accuracy, and handling complex queries; plus structured-knowledge integration advances (Xiao et al., 2026; 2025; Chen et al., 2025b).

**Covers:** recent-advancements paragraph
## Three structural limitations of traditional RAG
- (i) Multi-hop reasoning: vector-database architectures retrieve only text chunks containing anchor entities; query expansion (Mao et al., 2020) and metadata enrichment (Wang et al., 2024a) remain constrained by the chunk-based structure that disconnects related concepts, hindering logical synthesis across distributed evidence.
- (ii) Contextual relationships: chunking sacrifices relationships between specialized terms and abstract concepts despite real-time retrieval alignment (Jiang et al., 2024) and external API integration (Lazaridou et al., 2022); flat vector organization fails to preserve hierarchical or conceptual dependencies for domain expertise.
- (iii) Context-window overload: vector-similarity retrieval overwhelms fixed LLM context windows (OpenAI, 2023; Anthropic, 2024) with redundant content and limited long-range dependency modeling; context pruning (Arefeen et al., 2024), LLM fine-tuning (Luo et al., 2023), and sliding windows (Wang et al., 2024a) reduce volume but cannot establish explicit connections between chunks or enable relational reasoning.

**Covers:** limitations (i)–(iii)
## GraphRAG and its advantages
- Emergence claim: graph retrieval-augmented generation (GraphRAG) (Peng et al., 2024; Procko & Ochoa, 2024) leverages external structured graphs to improve LLMs' contextual comprehension (Han et al., 2024; Zhang et al., 2025a).
- Microsoft GraphRAG (Edge et al., 2024) and LazyGraphRAG (Darren Edge, 2024): hierarchical community-based search combining local/global querying.
- LightRAG (Guo et al., 2024): dual-level retrieval and graph-enhanced indexing for scalability.
- GRAG (Hu et al., 2024): soft pruning of irrelevant entities plus graph-aware prompt tuning for topological structure.
- StructRAG (Li et al., 2024): dynamically selects optimal graph schemas per task.
- KAG (Liang et al., 2024): domain expert knowledge via conceptual semantic reasoning and human-annotated schemas, reducing OpenIE noise.
- Advantage 1: graph representation captures hierarchical relationships and multi-hop dependencies, enabling nuanced reasoning, latent-connection discovery, and ambiguity resolution via multiple semantic paths (Yang et al., 2026).
- Advantage 2: unified integration of structured databases, semi-structured formats, and unstructured text in one graph, supporting cross-modal queries over textual, numerical, and multimedia data (Procko & Ochoa, 2024; Luo et al., 2024; 2025; Xia et al., 2025).
- Advantage 3: auditable decision pathways by visualizing traversed entity relationships, supporting multi-hop logical synthesis for healthcare and finance (Procko & Ochoa, 2024; Han et al., 2024).

**Covers:** Section I.2 GraphRAG and its advantages
## Existing benchmarks and analysis
- Assessment problem: quantitatively and fairly assessing the role of graph structures in RAG is challenging; identifying factors limiting GraphRAG real-world performance is crucial.
- HotpotQA (Yang et al., 2018), MultiHopRAG (Tang & Yang, 2024), UltraDomain (Qian et al., 2024) fail to evaluate graph-structure effectiveness due to problem-design and corpus-composition limitations.
- DIGIMON (Zhou et al., 2025) and Han et al. (2025) focus on architectural comparisons on homogeneous datasets, missing synthesis of hierarchical expertise and unstructured narratives.
- Proposed remedy: GraphRAG-Bench, with hybrid corpora, increasing-complexity tasks, and stage-specific metrics to expose failures in graph construction, knowledge retrieval, or contextual synthesis, and to test when GraphRAG surpasses traditional RAG and why.

**Covers:** Section I.3 Existing benchmarks and analysis
## Limitation, broader impact, and LLM use
- Limitation (Section J): framework is unimodal (text-based) only, omitting visual diagrams, tabular datasets, and sensor-generated temporal sequences; future work expands to multimodal evaluation while preserving contextual fidelity across data types.
- Broader impact (Section K): paradigm shift toward evaluating structural and procedural integrity, not just outputs; encourages traceable reasoning, explicit domain hierarchies, causal relationships, and contextual dependencies (e.g., traversing medical guideline graphs for treatment recommendations); warns current answer-centric metrics reward superficial fluency over semantic and causal fidelity.
- LLM use (Section L): a large language model was used as a writing assistant for English grammar, clarity/style refinement, and initial formatting of several tables; authors made all final content decisions and checked suggestions for scientific accuracy and integrity.

**Covers:** Sections J–L plus Figure 10 caption and ICLR 2026 venue/pagination markers (pp. 31–34)
