> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# From RAG to Memory: Non-Parametric Continual Learning
**In one sentence:** The paper argues that standard RAG cannot mimic human long-term memory's sense-making and associativity, that prior structure-augmented RAG fixes those gaps only at the cost of factual memory, and proposes HippoRAG 2 — PPR plus deeper passage integration and online LLM use — to outperform standard RAG on all three with a 7% associative-memory gain.
## Key points
- Continual learning with LLMs is hard because parametric knowledge is distributional: new knowledge is incompletely absorbed and old knowledge is catastrophically forgotten.
- RAG circumvents this by accessing new information non-parametrically without altering parametric representations, making it the de facto continual-learning solution for production systems.
- Standard RAG's reliance on simple vector retrieval fails to capture sense-making and associativity, the two vital aspects of interconnected human long-term memory.
- Sense-making is defined as the ability to interpret larger, more complex, or uncertain contexts; associativity is the capacity to draw multi-hop connections between disparate pieces of knowledge.
- Recent structure-augmented RAG methods use an LLM to summarize passage groups or build a knowledge graph, improving sense-making and associativity, but their factual-memory performance drops considerably below standard RAG.
- HippoRAG 2 builds on HippoRAG's Personalized PageRank algorithm and adds deeper passage integration plus more effective online LLM use to fix that deterioration.
- HippoRAG 2 is claimed to comprehensively outperform standard RAG on factual, sense-making, and associative memory tasks, including a 7% improvement in associative memory over the state-of-the-art embedding model.
---
## Abstract
**Covers:** Title, authors, Abstract (arXiv:2502.14802v2 [cs.CL] 19 Jun 2025)

Paper: "From RAG to Memory: Non-Parametric Continual Learning for Large Language Models" by Bernal Jiménez Gutiérrez *1, Yiheng Shu *1, Weijian Qi 1, Sizhe Zhou 2, Yu Su 1 (* equal contribution; 1 The Ohio State University; 2 University of Illinois Urbana-Champaign), Proceedings of the 42nd International Conference on Machine Learning, PMLR 267, 2025. Code and data at https://github.com/OSU-NLP-Group/HippoRAG.

Verbatim core claims from the Abstract:

> "Our ability to continuously acquire, organize, and leverage knowledge is a key feature of human intelligence that AI systems must approximate to unlock their full potential."
> "Given the challenges in continual learning with large language models (LLMs), retrieval-augmented generation (RAG) has become the dominant way to introduce new information."
> "However, its reliance on vector retrieval hinders its ability to mimic the dynamic and interconnected nature of human long-term memory."
> "Recent RAG approaches augment vector embeddings with various structures like knowledge graphs to address some of these gaps, namely sense-making and associativity. However, their performance on more basic factual memory tasks drops considerably below standard RAG."
> "We address this unintended deterioration and propose HippoRAG 2, a framework that outperforms standard RAG comprehensively on factual, sense-making, and associative memory tasks."
> "HippoRAG 2 builds upon the Personalized PageRank algorithm used in HippoRAG and enhances it with deeper passage integration and more effective online use of an LLM."
> "This combination pushes this RAG system closer to the effectiveness of human long-term memory, achieving a 7% improvement in associative memory tasks over the state-of-the-art embedding model while also exhibiting superior factual knowledge and sense-making memory capabilities."

## 1. Introduction — why RAG, and what it lacks
**Covers:** Section 1. Introduction (opening paragraphs in chunk)

- Continual absorption, integration, and leveraging of knowledge underpins productivity (e.g., lawyers navigating shifting legal frameworks, researchers tracking scientific progress); AI assistants must approximate it to become truly useful human-level assistants.
- LLM long-term memory efforts face two cited failures: incompletely absorbing new knowledge and catastrophic forgetting due to complex distributional parametric knowledge.
- RAG's simplicity and robustness made it the de facto continual-learning solution for production LLM systems, because it accesses new information non-parametrically without altering parametric representations.
- Missing capabilities, with source definitions:
  - sense-making (Klein et al. (2006)): "the ability to interpret larger, more complex, or uncertain contexts";
  - associativity (Suzuki (2005)): "the capacity to draw multi-hop connections between disparate pieces of knowledge".
- Structure-augmented RAG responses in the chunk: to enhance sense-making, an LLM generates summaries or a KG to link disparate but related passages for longer, complex discourse such as long stories; for associativity, HippoRAG uses Personalized PageRank (details beyond this chunk).

## Figure 1 — three-dimension evaluation framing
**Covers:** Figure 1 caption (p. 1)

> "Figure 1. Evaluation of continual learning capabilities across three key dimensions: factual memory (NaturalQuestions, PopQA), sense-making (NarrativeQA), and associativity (MuSiQue, 2Wiki, HotpotQA, and LV-Eval). HippoRAG 2 surpasses other methods across all benchmark categories, bringing it one step closer to a true long-term memory system."

- Factual memory benchmarks named: NaturalQuestions, PopQA.
- Sense-making benchmark named: NarrativeQA.
- Associativity benchmarks named: MuSiQue, 2Wiki, HotpotQA, LV-Eval.
- Claimed result in caption: HippoRAG 2 surpasses other methods across all benchmark categories.

**Covers:** Chunk 01-from-rag-to-memory-non-parametric-continual (title + Abstract + Section 1 opening + Figure 1 caption); no methods, results tables, or later sections in this chunk.
