[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Elon Musk, the multifaceted Tree
**In one sentence:** Using an Elon Musk corpus split into 6 chunks, the chunk illustrates five graph types (Tree, Passage graph, Knowledge graph, Textual knowledge graph, Rich knowledge graph) and enumerates the Chunk, Subgraph, and Community retrieval operators plus the method–operator map (Table 3) and dataset statistics (Table 4).
## Key points
- The worked example splits a corpus about Elon Musk — founder of Space Exploration Technologies Corp. (SpaceX) in 2002 — into Chunk 1 through Chunk 6.
- Figure 3 shows five graph types: ❶ Tree (Layer 1/2/3 with summaries and new chunks), ❷ Passage graph (Chunk 1–6 connected by same entities), ❸ Knowledge graph (entities, relations), ❹ Textual knowledge graph (entities, relations, e.g. Name: Elon Musk; Source: Elon Musk / Target: SpaceX; Name: Founder of / Weight: 2), and ❺ Rich knowledge graph (entities, relations with Description, Keywords).
- Relationship scoring for interactions sums the scores of the two connected entities to select top-k relationships, while the Agent operator variant uses a candidate relationship list for LLM selection.
- Chunk retrieval uses three operators: Aggregator (relationship score vector × relationship–chunk matrix, top-k chunks), FromRel (all chunks containing at least one given relationship), and Occurrence (chunk score +1 when both entities of a relationship appear in the same chunk, then top-k).
- Subgraph retrieval uses three operators: ❶ KhopPath (iterative k-hop paths between entity sets, removing used entities, merging mergeable paths such as A→B→C and A→B→C→D into A→B→C→D), ❷ Steiner (seed nodes → Steiner tree [28]), and ❸ AgentPath (LLM-filtered k-hop paths).
- Community retrieval is used only by LGraphRAG and GGraphRAG with two operators, ❶ Entity (communities containing specified entities, each with an entity list, LLM-ranked top-k) and ❷ Layer (all communities at or below a specified layer attribute).
- Table 3 maps 12 methods to Node/Relationship/Chunk/Subgraph/Community operators (e.g. RAPTOR: VDB/N/A/N/A/N/A/N/A; HippoRAG: Link + PPR / Aggregator / Aggregator; G-retriever: VDB / VDB / Steiner), and Table 4 lists 11 datasets from 611,602 (Mix) to 13,490,670 (ALCE) tokens.
---
## Figure 3: Examples of five types of graphs
**Covers:** Elon Musk corpus (Tesla, PayPal, SpaceX founded 2002) split into Chunk 1–Chunk 6; Tree / Passage graph / Knowledge graph / Textual knowledge graph / Rich knowledge graph

- Corpus text (verbatim fragments): "Elon Musk, the multifaceted entrepreneur behind Tesla and PayPal, is the founder of Space Exploration Technologies Corp. (SpaceX) in 2002. Driven by a vision to reduce …"
- ❶ Tree — Layer 3: New Chunk; Layer 2: New Chunk, summary entries; Layer 1: summary, Chunk 1, Chunk 2, Chunk 3, Chunk 4, Chunk 5, Chunk 6; labels "Visionary founders revolutionized technology …".
- ❷ Passage graph — Chunk 1, Chunk 5, Chunk 2, Chunk 6, Chunk 3, Chunk 4 "connected by same entities".
- ❸ Knowledge graph — "entities relations".
- ❹ Textual knowledge graph — "entities relations"; "Name: Elon Musk"; "Description: Elon Musk is a CEO…"; "Source: Elon Musk Target: SpaceX"; "Source: Elon Musk Target: SpaceX Name : Founder of Weight: 2"; "Name : Founder of Description: Individual founded organization".
- ❺ Rich knowledge graph — "entities relations"; "Name: Elon Musk"; "Description: Elon Musk is a CEO…"; "Source: Elon Musk Target: SpaceX Name : Founder of Weight: 2"; "Description: Individual founded organization Keywords: startup, industry".

## Table 3: Operators utilized in graph-based RAG methods
**Covers:** Method × Node / Relationship / Chunk / Subgraph / Community; "N/A means that this type of operator is not used"

| Method | Node | Relationship | Chunk | Subgraph | Community |
|---|---|---|---|---|---|
| RAPTOR | VDB | N/A | N/A | N/A | N/A |
| KGP | TF-IDF | N/A | N/A | N/A | N/A |
| HippoRAG | Link + PPR | Aggregator | Aggregator | N/A | N/A |
| G-retriever | VDB | VDB | N/A | Steiner | N/A |
| ToG | Link + Onehop + Agent | Onehop + Agent | N/A | N/A | N/A |
| DALK | Link + Onehop + Agent | N/A | N/A | KhopPath + AgentPath | N/A |
| FastGraphRAG | Link + VDB + PPR | Aggregator | Aggregator | N/A | N/A |
| LGraphRAG | VDB | Onehop | Occurrence | N/A | Entity |
| RGraphRAG | N/A | N/A | N/A | N/A | Layer |
| LLightRAG | VDB | Onehop | Occurrence | N/A | N/A |
| GLightRAG | FromRel | VDB | FromRel | N/A | N/A |
| HLightRAG | VDB + FromRel | Onehop + VDB | Occurrence + FromRel | N/A | N/A |

## Chunk, Subgraph, and Community operators
**Covers:** Relationship scoring; Agent operator; Chunk-type (Aggregator / FromRel / Occurrence); Subgraph-type (KhopPath / Steiner / AgentPath); Community-type (Entity / Layer)

- "the score of each relationship is obtained by summing the scores of the two entities it connects. Thus, the top-k relevant relationships can be selected."
- "The key difference for the Agent operator is that, instead of using a candidate entity list, it uses a candidate relationship list, allowing the LLM to select the most relevant relationships based on the question."
- "Aggregator uses the relationship score vector from the Link operator and a relationship–chunk interaction matrix to aggregate chunk scores via matrix multiplication, selecting the top-k chunks with the highest scores."
- "For FromRel: Given a set of relationships, all chunks containing at least one of them are retrieved."
- "for each relationship, we identify its two associated entities. If both entities appear in the same chunk, the chunk's score is incremented by 1. After processing all relationships, the top-k chunks with the highest scores are selected."
- "The ❶ KhopPath operator aims to identify k-hop paths in G by iteratively finding such paths where the start and end points belong to the given entity set. After identifying a path, the entities within it are removed from the entity set, and this process repeats until the entity set is empty."
- "if two paths can be merged, they are combined into one path. For example, if we have two paths A → B → C and A → B → C → D, we can merge them into a single path A → B → C → D."
- "The ❷ Steiner operator first identifies the relevant entities and relationships, then uses these entities as seed nodes to construct a Steiner tree [28]."
- "The ❸ AgentPath operator aims to identify the most relevant k-hop paths to a given question, by using LLM to filter out the irrelevant paths."
- "Only the LGraphRAG and GGraphRAG using the community operators, which includes two detailed operators, ❶ Entity, and ❷ Layer."
- "This operator first identifies communities that contain the specified entities, with each community maintaining an associated entity list. It then ranks the selected communities based on relevance scores assigned by the LLM, returning the top-k highest-scoring ones."
- "Each community is associated with a layer attribute, and the Layer operator retrieves all communities at or below the specified layer."

## Table 4: Datasets used in experiments
**Covers:** Dataset / # of Tokens / # of Questions / # of Chunks / QA Type; underlined chunk count = pre-split by expert annotator

| Dataset | # of Tokens | # of Questions | # of Chunks | QA Type |
|---|---|---|---|---|
| MultihopQA | 1,434,889 | 2,556 | 609 | Specific QA |
| Quality | 1,522,566 | 4,609 | 265 | Specific QA |
| PopQA | 2,630,554 | 1,172 | 33,595 | Specific QA |
| MusiqueQA | 3,280,174 | 3,000 | 29,898 | Specific QA |
| HotpotQA | 8,495,056 | 3,702 | 66,581 | Specific QA |
| ALCE | 13,490,670 | 948 | 89,562 | Specific QA |
| Mix | 611,602 | 125 | 61 | Abstract QA |
| MultihopSum | 1,434,889 | 125 | 609 | Abstract QA |
| Agriculture | 1,949,584 | 125 | 12 | Abstract QA |
| CS | 2,047,923 | 125 | 10 | Abstract QA |
| Legal | 4,774,255 | 125 | 94 | Abstract QA |

**Covers:** chunk 05-elon-musk-the-multifaceted-tree (Figure 3 five graph types; Table 3 method–operator map; Chunk/Subgraph/Community operator definitions; Table 4 dataset statistics; §6.2 Operator configuration header)
