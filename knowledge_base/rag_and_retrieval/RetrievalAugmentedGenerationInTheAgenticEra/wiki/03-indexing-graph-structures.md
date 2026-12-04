> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Indexing with Graph Structures
**In one sentence:** Graphs capture relationships that trees cannot, and Graph RAG variants build entity-relation graphs, hypergraphs for n-ary facts, and ontology-typed edges — but structure only pays when the task's reasoning follows the structure with information similarity alone cannot supply.
## Key points
- Graphs capture relationships trees cannot, and Graph RAG is a widely-studied paradigm [129].
- Earlier SURGE [23] encoded a knowledge graph with a graph network; Microsoft's GraphRAG [17] extracts entities and relations, detects communities, summarizes them, and answers from both community summaries and entity paths.
- HippoRAG [18] extracts triples, links the query to graph nodes, and retrieves by Personalized PageRank, "so activating one memory activates its neighbours."
- LightRAG [19] uses simpler construction with low-level and high-level keys; AutoGraph-R1 [20] trains graph construction with reinforcement learning from downstream accuracy; T-Retriever [24] builds a hierarchy over a textual graph (tree-on-graph hybrid).
- Cheap/simple variants exist: SubgraphRAG [21] argues simple subgraph retrieval with an LM is competitive, MiniRAG [22] targets extreme simplicity, LinearRAG [25] is a relation-free hierarchical graph linking passages and sentences with co-occurring entities, and TIGRAG [26] uses token co-occurrence graphs cheap to construct.
- Hypergraphs handle n-ary facts binary edges cannot: HyperGraphRAG [27] stores facts as hyperedges (e.g. a clinical definition binding three entities at once) stored as nodes for graph-DB compatibility; PropRAG [28] builds a hypergraph over propositions and retrieves by beam search over proposition paths.
- Ontology-guided RAG (OG-RAG [29], MultiCube-RAG [30]) fits documents into a domain ontology so types and fields become typed edges — "typed, rule-constrained construction rather than aimless extraction" — but ontologies must be hand-authored and maintained as the domain evolves.
- Indexing is a bet: it "returns either higher quality at the same online cost, or the same quality at a lower cost," and "structure pays only when the task's reasoning follows the structure, which must then supply information that similarity cannot, a bar that rises with every new embedding model."
---
## Graphs
**Covers:** Sec 3.3 Graphs (chunk pp. 6–7)

> "Graphs. Graphs capture relationships that trees cannot, and Graph RAG has been a widely-studied paradigm [129]."

| Method | Mechanism (from chunk) |
|---|---|
| SURGE [23] | Earlier graph-augmented LM; encoded a knowledge graph with a graph network |
| GraphRAG (Microsoft) [17] | Extracts entities and relations into a knowledge graph, detects communities, summarizes them, answers from both community summaries and entity paths |
| HippoRAG [18] | Inspired by the hippocampus: extracts triples, links query to graph nodes, retrieves by Personalized PageRank, "so activating one memory activates its neighbours" |
| LightRAG [19] | Simpler construction; leverages both low-level and high-level keys to boost retrieval |
| AutoGraph-R1 [20] | Trains graph construction with reinforcement learning from downstream accuracy |
| T-Retriever [24] | Hybrid tree-on-graph: builds a hierarchy over a textual graph |
| SubgraphRAG [21] | Simple subgraph retrieval with an LM is competitive; cost-reduction push |
| MiniRAG [22] | Extreme simplicity |
| LinearRAG [25] | Relation-free hierarchical graph linking passages and sentences with co-occurring entities |
| TIGRAG [26] | Retrieval from simple token co-occurrence graphs, cheap to construct |

## Hypergraphs
**Covers:** Sec 3.3 Hypergraphs (chunk p. 6)

> "Ordinary edges are binary, but many facts are n-ary."

| Method | Mechanism (from chunk) |
|---|---|
| HyperGraphRAG [27] | Represents n-ary facts as hyperedges (e.g., "a clinical definition that binds three entities at once"), stored as nodes for compatibility with graph databases |
| PropRAG [28] | Builds a hypergraph over extracted propositions and retrieves by beam search over proposition paths |

## Ontology-guided Structures
**Covers:** Sec 3.3 Ontology-guided Structures (chunk p. 6)

> "Ontology-guided RAG, being increasingly popular in enterprise application domains recently due to its reliability and faithfulness, pushes further."

- OG-RAG [29]: "fills documents into a domain ontology so that types and fields become typed edges."
- MultiCube-RAG [30]: "maps entities into an ontology cube of typed dimensions."
- Appeal: "typed, rule-constrained construction rather than aimless extraction."
- Cost: "ontologies must be authored by hand and maintained as the domain evolves."

## Discussion: when structure pays
**Covers:** Sec 3.4 Discussion excerpt on indexing (chunk pp. 6–7)

Verbatim claims from the chunk:

- "Chunking, augmentation, and structuring all spend offline time to change what the online budget buys, though the first two are cheap next to the third."
- "An index is a bet that construction time returns either higher quality at the same online cost, or the same quality at a lower cost."
- "Indexing also decides something before a query exists, and cannot learn at index time the correctness of the decision: chunking fixes where evidence may sit, augmentation fixes the wording that reaches it, structure fixes the paths retrieval may follow."
- "Only the first commitment is unavoidable, so the other two carry the burden of proof: augmentation pays when the corpus is stable and the form of its queries is predictable, and structure pays only when the task's reasoning follows the structure, which must then supply information that similarity cannot, a bar that rises with every new embedding model."
- "The question worth asking is therefore how much of this guessing can be moved to retrieval time. On the evidence of this section, very little: every method here decides at index time, and the corpus is fixed before the first query arrives."
