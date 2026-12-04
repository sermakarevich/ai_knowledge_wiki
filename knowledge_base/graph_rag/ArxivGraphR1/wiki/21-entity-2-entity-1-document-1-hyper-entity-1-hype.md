> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Knowledge HyperGraph Construction and O.O.D. Evaluation Settings
**In one sentence:** Graph-R1 builds its knowledge hypergraph via a three-stage pipeline — 1200-token chunking with 50-token overlap, GPT-4o-mini n-ary extraction with coherence scores, and bge-large-en-v1.5 embedding — and evaluates O.O.D. robustness under in-domain, single-O.O.D., and combined-dataset training regimes.
## Key points
- Documents are segmented with a 1200-token window and 50-token overlap to preserve local semantics and cross-sentence continuity.
- Each chunk is processed by a GPT-4o-mini-based n-ary relation extraction module using the prompt in Appendix A.1, Figure 8.
- Each extracted relational fact is represented as a hyperedge with a coherence score reflecting internal semantic consistency and reliability.
- Nodes represent entities and hyperedges capture n-ary facts, with examples of coherence values 1.8, 1.2, and 0.5 shown in Figure 12.
- Entities and hyperedges are embedded with bge-large-en-v1.5 into an entity vector base and a hyperedge vector base for retrieval and reasoning.
- Versus HyperGraphRAG, Graph-R1 adds optimizations in parallelization, prompt efficiency, storage layout, and vectorization, reducing token consumption and overhead (Table 6a, Section 5.4).
- O.O.D. robustness is tested under three regimes: (i) in-domain I.I.D. per Table 2, (ii) single O.O.D. training on a different dataset per Figure 11, and (iii) combined training on merged six datasets downsampled to 1/6 volume.
---
## Figure 12: Knowledge HyperGraph Construction
**Covers:** Figure 12 and three-stage pipeline description

As shown in Figure 12, Graph-R1 constructs the Knowledge HyperGraph through the pipeline stages:

| Stage | Mechanism | Details from chunk |
|---|---|---|
| Document2Chunks | Fixed token window with a small marginal overlap | 1200-token window with 50-token overlap; adjacent chunks retain contextual continuity |
| Chunk2Hyperedges | N-ary Relation Extraction | GPT-4o-mini module with prompt in Appendix A.1, Figure 8; each fact is a hyperedge with a coherence score |
| Semantic Embedding → Knowledge HyperGraph | Vectorization | bge-large-en-v1.5 embeddings for entities and hyperedges; entity vector base and hyperedge vector base |

Verbatim quotes:
> "First, we segment raw documents into fixed-size textual units to maintain stable local semantics. Specifically, each document is divided using a 1200-token window with a 50-token overlap, ensuring that adjacent chunks retain sufficient contextual continuity."

> "Second, each chunk is processed using a GPT-4o-mini–based n-ary relation extraction module. We adopt the carefully designed prompt shown in Appendix A.1, Figure 8, which guides the model to identify sets of entities and the higher-order relations binding them."

> "Each extracted relational fact is represented as a hyperedge, and we assign a coherence score that reflects the internal semantic consistency and reliability of the extracted n-ary relation."

> "Third, to enable semantic retrieval and reasoning over the constructed hypergraph, we generate dense embeddings for both entities and hyperedges using the large-scale embedding model bge-large-en-v1.5."

> "Compared with the original HyperGraphRAG implementation, we introduce several architectural and engineering optimizations, particularly in parallelization, prompt efficiency, storage layout, and vectorization."

## Appendix K: More Experimental Results on O.O.D. Settings
**Covers:** Section K, three training regimes; K.1 Table 5 header

Three regimes to isolate domain transferability and compare chunks vs. hypergraphs under shift:

- (i) In-Domain (I.I.D.) Training Setting: "trained exclusively on the training split of its own dataset" — same configuration as Table 2; upper-bound scenario with aligned supervision.
- (ii) Single O.O.D. Training Setting: "trained not on its own data, but on the training split of a different dataset"; results averaged per target dataset; corresponds to Figure 11.
- (iii) Combined-Dataset Training Setting: "merge all six datasets into a single training pool and then uniformly downsample 1/6 of the combined data to ensure that the total training data volume remains identical to the I.I.D. setting"; balanced multi-domain signals controlling for data quantity.

K.1 Results and Analysis on Six Open-Domain Datasets: Table 5 compares Search-R1 (3B) and Graph-R1 (3B) "across six multi-hop and open-domain datasets under three training regimes" with "Best results are in bold and second in underline" — the table body is not present in this chunk.

**Covers:** Figure 12 three-stage hypergraph construction (1200/50 chunking; GPT-4o-mini + coherence; bge-large-en-v1.5) and Appendix K O.O.D. settings (I.I.D. / single-O.O.D. / combined 1/6 downsample) through Table 5 header
