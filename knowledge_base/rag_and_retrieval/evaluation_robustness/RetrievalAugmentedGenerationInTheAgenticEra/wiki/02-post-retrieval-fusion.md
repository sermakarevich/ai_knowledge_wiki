[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Post-Retrieval Fusion (In-Context RALM, RA-DIT, FiD)
**In one sentence:** The chunk titled for In-Context RALM [79], RA-DIT [80] and FiD contains no substantive description of those fusion methods, only taxonomy-listing mentions plus unrelated review-positioning and offline-indexing material.
## Key points
- The chunk provides no mechanism, number, or comparison for In-Context RALM [79], RA-DIT [80], or FiD [81] beyond listing their names and citation numbers.
- FiD-Light [82] is likewise only listed by name in the taxonomy fragment, with no description in the chunk.
- The taxonomy fragment places "Fusion (§6.3)" alongside COCOM [83], xRAG [84], REFRAG [85], Retro [86], kNN-LM [87], Efficient kNN-LM [88], REST [89], RePlug [90], and P-RAG [91], with no further detail.
- The taxonomy fragment places "Linear (§7.1)" alongside RAG [4], Re2G [55], and MedRGAG [92], with no further detail.
- The bulk of the chunk body instead covers review positioning (Table 1) and offline indexing: chunking (late and adaptive), document augmentation, and tree structures.
- For indexing, the chunk states late chunking "inverts the order: embed the entire long document with a long-context encoder, then pool the token embeddings into chunk vectors" at "the cost of one long-context forward pass per document."
- For augmentation, the chunk states Doc2query [9] "generates hypothetical queries for each document and appends them before indexing," and a later method [10] "splits a document into atomic units, generates several questions per unit, and retrieves against the questions while mapping hits back to the unit."
---
## What the chunk actually contains vs. the planned topic
**Covers:** plan.md chunk 2 — Post-retrieval fusion methods (in-context, RA-DIT, FiD family); chunk body pages 3–5 with Figure 2 fragment, Table 1, Sections 2.x–3.3

The planned topic (post-retrieval fusion: In-Context RALM, RA-DIT, FiD family) is not described in the chunk body. The only fusion-relevant facts present are the taxonomy lines:

> "In-Context RALM [79], RA-DIT [80], FiD [81], FiD-Light [82],"
> "Fusion (§6.3)          COCOM [83], xRAG [84], REFRAG [85], Retro [86], kNN-LM [87],"
> "Efficient kNN-LM [88], REST [89], RePlug [90], P-RAG [91]"

No claim about how any of these methods work, when to use them, or how they perform appears in the chunk.

## Taxonomy fragment (Figure 2, verbatim lines)
**Covers:** Figure 2 — "The five-component taxonomy of the RAG lifecycle."

| Category | Entries as listed in chunk |
|---|---|
| Fusion (§6.3) | COCOM [83], xRAG [84], REFRAG [85], Retro [86], kNN-LM [87], Efficient kNN-LM [88], REST [89], RePlug [90], P-RAG [91] |
| Linear (§7.1) | RAG [4], Re2G [55], MedRGAG [92] |
| Branching (§7.2) | GRG [93], BlendFilter [94], RePlug [90] |
| Iterative (§7.3) | IRCoT [95], Iter-RetGen [96], FLARE [97], Self-Memory [98], ReflectiveRAG [99], RAS [76], Q-RAG [100] |
| Recursive (§7.4) | ToC [101], RA-ISF [102], TreeRare [103] |
| Agentic (§8) | Self-RAG [104], MA-RAG [105], Graph-R1 [106], Search-R1 [107], Search-o1 [108], DeepRAG [109], HiPRAG [110], Search-R2 [111], JADE [112], A-RAG [113], DocNavRAG [114], VecTree-RAG [115], CoRAG [116], LogicRAG [117], MMOA-RAG [118], TeaRAG [119], IGPO [120] |

Verbatim caption in chunk: "Figure 2 The five-component taxonomy of the RAG lifecycle. Section numbers (§) point to the section or subsection that discusses each stage and category."

## Review positioning (Table 1, verbatim)
**Covers:** Table 1 — "Representative RAG reviews and how this review is positioned. ✓ = covered; △ = partially covered; ✗ = not addressed."

| Review | Scope | Organizing axis | Traditional RAG | Agentic RAG |
|---|---|---|---|---|
| Li et al. [121] | General | Text generation | ✓ | ✗ |
| Fan et al. [122] | General | Pipeline | ✓ | ✗ |
| Gao et al. [123] | General | Paradigms | ✓ | ✗ |
| Sharma [124] | General | Architecture focuses | ✓ | ✗ |
| Cheng et al. [125] | General | Techniques | ✓ | ✗ |
| Wu et al. [126] | General | Pipeline | ✓ | ✗ |
| Huang and Huang [127] | General | Pipeline | ✓ | ✗ |
| Peng et al. [128] | Graph RAG | Pipeline | △ | ✗ |
| Zhang et al. [129] | Graph RAG | Knowledge operations | △ | ✗ |
| Singh et al. [130] | Agentic RAG | Agent techniques | ✗ | ✓ |
| Mishra et al. [131] | Agentic RAG | Architectures and patterns | ✗ | ✓ |
| Yu et al. [132] | Evaluation | Evaluation components | ✓ | ✗ |
| Ni et al. [133] | Trustworthy | Trustworthy dimensions | ✓ | △ |
| Mei et al. [134] | Multi-modality | Pipeline | ✓ | △ |
| Zhao et al. [135] | Multi-modality | Modality | ✓ | ✗ |
| Ours | General | RAG lifecycle | ✓ | ✓ |

Verbatim positioning claims in chunk:
> "Our organization, focusing on the whole lifecycle of RAG, is inspired by Huang and Huang [127], but we treat indexing and orchestration as first-class components and additionally discuss the recent stream of agentic RAG that has appeared since those reviews."
> "In this review, we treat graph methods as one option inside indexing (Section 3) rather than as a separate first-class paradigm."
> "Although agentic RAG can be categorized as a type of orchestration (Section 7), we discuss it in a separate section (Section 8) since its paradigm is significantly different from prior ones."
> "What we review is textual RAG. Multimodal retrieval (tables, databases, images, audio, video) and production system design fall outside it."

Footnote definition in chunk: "We define RAG lifecycle as the pipeline containing indexing, pre-retrieval, retrieval, and post-retrieval (which includes generation) stages, and an orchestration component controlling over these stages."

## Offline indexing material present in chunk (not fusion)
**Covers:** Section 3 (pages 5+) — 3.1 Chunking, 3.2 Document Augmentation, 3.3 Advanced Structures (Trees portion only)

- Naive chunking: "a fixed window of n tokens with some overlap, is fast and predictable but severs content mid-thought, and a chunk's embedding then reflects a fragment rather than a coherent idea."
- Late chunking [5]: "embed the entire long document with a long-context encoder, then pool the token embeddings into chunk vectors" at "the cost of one long-context forward pass per document."
- Adaptive chunking: LumberChunker [6] "feeds successive windows to an LM and asks where the next semantic split falls"; Meta-Chunking [7] "cuts where model uncertainty or a perplexity threshold indicates a semantic boundary, avoiding an LM call per decision"; MoC [8] "first classifies the appropriate chunking granularity and then routes to a matching splitting rule"; "The cost of adaptivity is typically an extra model pass of the corpus."
- Doc2query [9]: "generates hypothetical queries for each document and appends them before indexing, so a query is more likely to match."
- Enterprise method [10]: "splits a document into atomic units, generates several questions per unit, and retrieves against the questions while mapping hits back to the unit."
- Trees: MemWalker [11] "builds a summary tree and lets an LM walk it interactively, expanding subtrees on demand"; RAPTOR [12] "clusters chunks, summarizes each cluster, then recursively clusters and summarizes the summaries, forming a tree retrieved top-down"; SproutRAG [16] "adds attention-guided tree search with progressive embeddings"; TreeRAG [13] "uses the document's own section hierarchy"; "DiscoRAG [14] and DISRetrieval [15] use discourse relations as retrieval paths."
