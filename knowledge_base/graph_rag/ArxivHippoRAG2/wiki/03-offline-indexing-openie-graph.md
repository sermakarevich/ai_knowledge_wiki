[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Offline Indexing: OpenIE Graph with Phrase and Passage Nodes
**In one sentence:** HippoRAG 2 builds its open KG offline by extracting unconstrained OpenIE triples with an LLM, linking synonyms by embedding similarity, and combining phrase nodes with passage nodes so the index holds both conceptual and contextual information.
## Key points
- Offline indexing follows a two-stage structure inherited from HippoRAG: offline indexing plus online retrieval, as shown in Figure 2.
- Step 1 extracts triples from each passage with an LLM using OpenIE, with relations and entities generated without constraints or schema, arranged into a schema-less KG or hippocampal index.
- Subjects and objects of triples are called phrases, and the edge connecting them is called the relation edge.
- Step 2 adds synonym edges: the retrieval encoder evaluates phrase pairs within the KG and links those with vector similarity above a predefined threshold.
- Synonym edges link synonyms across different passages, facilitating integration of old and new knowledge during learning.
- Step 3 combines the phrase-based KG with the original passages, so the final open KG incorporates both conceptual and contextual information (§3.2).
- The chunk diagnoses the prior flaw as entity-centric: context loss during indexing and inference plus difficulties in semantic matching, addressed by refinements including concept-context integration, context-aware retrieval via KG structure beyond isolated nodes, and recognition memory for seed-node selection.
---
## Figure 2 — methodology overview
The chunk's Figure 2 legend lists offline indexing as: "1 OpenIE by LLM", "2 Synonym detection by embedding", "3 Dense-sparse integration", with node/edge types "Seed Node", "Relation Edge", "Synonym Edge", "Context Edge", plus "Phrase Node" and "Passage Node" flowing from "Passages" to "Triples" to "Knowledge Graph".

Verbatim caption from the chunk:

> "Figure 2. HippoRAG 2 methodology. For offline indexing, we use an LLM to extract open KG triples from passages, with synonym detection applied to phrase nodes. Together, these phrases and passages form the open KG. For online retrieval, an embedding model scores both the passages and triples to identify the seed nodes of both types for the Personalized PageRank (PPR) algorithm. Recognition memory filters the top triples using an LLM. The PPR algorithm then performs context-based retrieval on the KG to provide the most relevant passages for the final QA task. The different colors shown in the KG nodes above reflect their probability mass; darker shades indicate higher probabilities induced by the PPR process."

Online retrieval steps as stated in the caption/legend (context only, not this page's focus): 1) retrieving passages and triples, 2) recognition memory (triple filtering), 3) assigning seed node weights, 4) PPR graph search, 5) QA reading with selected passages.

**Covers:** Figure 2 caption and legend (offline-indexing branch)

## Two-stage pipeline and three refinements
Built on the neurobiologically inspired long-term memory framework of HippoRAG (Gutiérrez et al., 2024), HippoRAG 2 follows offline indexing and online retrieval but adds:

1. Seamless integration of conceptual and contextual information within the KG, enhancing comprehensiveness and atomicity of the constructed index (§3.2).
2. More context-aware retrieval by leveraging KG structure beyond isolated KG nodes (§3.3).
3. Recognition memory to improve seed node selection for graph search (§3.4).

Prior limitation as stated: "an entity-centric approach that causes context loss during both indexing and inference, as well as difficulties in semantic matching."

**Covers:** §3 intro (pipeline overview and refinements 1–3)

## Offline indexing steps 1–3
1. LLM OpenIE triple extraction per passage into a schema-less KG / hippocampal index; subject/object = phrases, connecting edge = relation edge.
2. Synonym detection by the retrieval encoder on phrase pairs, thresholded vector similarity, adding synonym edge between such pairs; links synonyms across passages for old/new knowledge integration.
3. (Dense-sparse integration pointer) Phrase-based KG combined with original passages so the final open KG holds conceptual plus contextual information (§3.2).

**Covers:** Offline Indexing steps 1)–3)

## §3.2 Dense-Sparse Integration (opening only in this chunk)
Phrase nodes = nodes consisting of phrases describing concepts; the chunk frames the concept-context tradeoff: "Concepts are concise and easily generalizable but often entail information loss. In contrast, context provide specific circumstances that shape the interpretation and application of these concepts, enriching semantics but increasing complexity."

It adds that in human memory concepts and contexts are intricately interconnected, and that dense and sparse coding theory offers insights into how the brain represents information at different granularities (Beyeler et al., 2019), with: "Dense coding encodes information through the simultaneous activation of many neurons, resulting in a distributed and redundant" — sentence cut off at the chunk boundary, so no further claims are recorded here.

**Covers:** §3.2 opening paragraphs (concept-context tradeoff through dense-coding definition start)
