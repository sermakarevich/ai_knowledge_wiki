> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work and HippoRAG Foundations (PageRank / PPR)
**In one sentence:** HippoRAG 2 keeps HippoRAG's OpenIE knowledge graph and Personalized PageRank retrieval but fixes its lack of query-based contextualization and other structure-augmented methods' narrow robustness, yielding broad gains without losing factual memory.
## Key points
- HippoRAG 2 explicitly "leverages the strength of HippoRAG's OpenIE and Personalized PageRank (PPR) methodologies" while adding query-based contextualization via passages and triple selection plus LLM filtering of irrelevant triples.
- All previous structure-augmented methods underperform the strongest embedding-based RAG methods on all three benchmark types (associativity / multi-hop QA, sense-making / discourse understanding, factual memory / simple QA).
- Failure modes are task-specific: HippoRAG drops most on large-scale discourse understanding "due to its lack of query-based contextualization," while RAPTOR deteriorates on simple and multi-hop QA "due to the noise introduced into the retrieval corpora by its LLM summarization mechanism."
- The chunk reports "an average 7 point improvement over standard RAG in associativity tasks while showing no deterioration and even slight improvements in factual memory and sense-making tasks," with robustness to different retrievers and to strong open-source and proprietary LLMs.
- Continual learning for LLMs falls into three categories (Shi et al., 2024): continual fine-tuning, model editing, and RAG; fine-tuning suffers "catastrophic forgetting" and high cost of frequent updates, while model editing is lightweight but "highly localized."
- RAG is framed as the scalable non-parametric alternative because it "retrieves relevant external information at inference time, allowing for real-time adaptation to new knowledge"; NV-Embed-v2 (Lee et al., 2025) serves as the primary embedding comparison.
- GraphRAG and LightRAG use a KG "to expand the retrieval corpus itself," whereas HippoRAG 2 uses the KG "to aid in the retrieval process," introducing less LLM-generated noise that deteriorates single- and multi-hop QA.
- HippoRAG's online retrieval extracts query named entities with the LLM neocortex, links them via the retrieval encoder to KG seed nodes, and runs PPR with reset probabilities biased toward those seed nodes and their neighborhoods for context-based retrieval.
---
## Motivation: robustness across all three memory tasks
**Covers:** pp. 2–3, introduction bridge into §2

Previous structure-augmented methods show strong performance in their own target memory tasks, but "bringing RAG truly closer to human long-term memory requires robustness across simpler memory tasks as well." The chunk's evaluation therefore tests associativity and sense-making through multi-hop QA and large-scale discourse understanding, plus factual memory via simple QA where standard RAG is already strong.

| Observation | Mechanism / cause stated in chunk |
|---|---|
| All prior structure-augmented methods underperform strongest embedding-based RAG on all three benchmark types | Each method type decays most outside its own experimental setup |
| HippoRAG drops most on discourse understanding | Lack of query-based contextualization |
| RAPTOR drops substantially on simple and multi-hop QA | Noise introduced into retrieval corpora by LLM summarization |

The stated design response is HippoRAG 2, which addresses PPR's "query-based contextualization limitations by integrating passages into the PPR graph search process, involving queries more deeply in the selection of KG triples as well as engaging an LLM in the online retrieval process to recognize when retrieved triples are irrelevant."

## Related work: continual learning for LLMs
**Covers:** §2.1 Continual Learning for LLMs

As LLM real-world use grows, they must "acquire and integrate new knowledge over time while preserving past information." Given the cost of full-scale pretraining, three techniques are listed:

- **Continual fine-tuning:** continual pretraining (Jin et al., 2022), instruction tuning (Zhang et al., 2023), alignment fine-tuning (Zhang et al., 2024); effective for new linguistic patterns and reasoning skills but suffers from "catastrophic forgetting (Huang et al., 2024), where previously learned knowledge is lost," and frequent updates are impractical.
- **Model editing (Yao et al., 2023):** lightweight alternative that directly modifies specific parameters, but updates are "highly localized, having little effect on information associated with the update that should also be changed."
- **RAG:** "Instead of modifying the LLM itself, RAG retrieves relevant external information at inference time"; the next section discusses it as the non-parametric continual-learning solution.

## Related work: non-parametric continual learning and structure-augmented RAG
**Covers:** §2.2 Non-Parametric Continual Learning for LLMs (encoder, sense-making, associativity paragraphs)

Encoder improvements with LLM backbones generate higher-quality embeddings capturing semantic relationships (Li et al., 2023; Muennighoff et al., 2025; Lee et al., 2025), and "NV-Embed-v2 (Lee et al., 2025) serves as the primary comparison in this paper."

Sense-making is defined as "the ability to understand large-scale or complex events, experiences, or data (Koli et al., 2024)." Standard RAG is limited here because it requires integrating disparate passages. Stated mechanisms:

| Method | How it detects what to summarize / retrieve |
|---|---|
| RAPTOR (Sarthi et al., 2024) | Gaussian Mixture Model to detect document clusters to summarize |
| GraphRAG (Edge et al., 2024) | Graph community detection to summarize documents, entity clusters with relations, or a combination |
| LightRAG (Guo et al., 2024) | Dual-level retrieval mechanism to enhance comprehensive "information retrieval capabilities in both low-level and high-level knowledge, integrating graph structures with vector retrieval" |

Verbatim distinction: "Although both GraphRAG and LightRAG use a KG just like our HippoRAG 2 approach, our KG is used to aid in the retrieval process rather than to expand the retrieval corpus itself."

Associativity is defined as "the capacity to draw multi-hop connections between disparate facts for efficient retrieval," which "standard RAG cannot emulate due to its reliance on independent vector retrieval." Verbatim lineage: "HippoRAG (Gutiérrez et al., 2024) is the only RAG framework that has addressed this property by leveraging the PPR algorithm over an explicitly constructed open KG." HippoRAG 2 is "closely inspired by HippoRAG," and its "more comprehensive integration of passages, queries, and triples allows it to have a more comprehensive performance across sense-making and factual memory tasks as well."

## HippoRAG foundations: neurobiological mapping and PPR overview
**Covers:** §3 HippoRAG 2 / §3.1 Overview

"HippoRAG (Gutiérrez et al., 2024) is a neurobiologically inspired long-term memory framework for LLMs in which each component is inspired by its neurobiological analog for human memory":

1. LLM acting as artificial neocortex.
2. KG and Personalized PageRank mirroring auto-associative qualities of the hippocampus.
3. Retrieval encoder linking the two, reflecting a function of the parahippocampal regions.

Offline indexing: "HippoRAG's offline indexing process uses an LLM to process passages into KG triples, which are then incorporated into the KG, our artificial hippocampal index," while "the retrieval encoder is responsible for detecting synonymy to interconnect information."

Online retrieval: "the LLM neocortex extracts named entities from a query while the retrieval encoder finds their most similar counterparts in the KG," and the matching KG nodes ("seed nodes") run PPR. Verbatim mechanism: "these seed nodes are used to assign the reset probabilities within PPR, which alter the original PageRank algorithm to distribute probability towards the seed nodes and their neighborhoods, enabling HippoRAG's context-based retrieval."
