> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Relevant Segment Extraction (RSE)
**In one sentence:** Relevant Segment Extraction is a query-time technique that merges clusters of related chunks into larger semantically coherent segments so complex queries get full context, and this chunk situates it alongside passage compression, prompt-making, post-generation, RAGSmith's search parameterization and objective, and the six-dataset experimental setup.
## Key points
- Relevant Segment Extraction (RSE) is a query-time technique that merges clusters of related text chunks into larger, semantically coherent segments instead of relying on fixed-length chunk boundaries [83].
- RSE aims to give language models richer contextual input by identifying the portions of text most relevant to the query, because straightforward factual queries may resolve within a single chunk while complex questions require synthesizing information spread across multiple sections.
- Passage Compression compresses long retrieved passages via Tree Summarize, which groups passages, summarizes each group, and progressively merges summaries in a tree-like structure, and via LLM Refining, which starts from a draft answer and iteratively revises it only when new evidence provides stronger or corrective information [99][100].
- Prompt Maker forms the final context string via Simple Listing (concatenating retrieved and processed chunks) and Long Context Reorder, which repositions the most relevant one or two passages at both the start and end of the prompt to counteract models emphasizing beginnings/ends and overlooking the middle [97].
- Post-Generation uses Reflection and Revising (Self-RAG), where the system signals need for external evidence, assesses relevance/support of retrieved passages, evaluates response usefulness, and revises outputs for factual accuracy and coherence [101].
- Candidates are scored by F(x) in [0,1] combining retrieval metrics (Recall@k, mAP, nDCG@k, MRR) and generation metrics (LLM-based score, semantic similarity), with RetrievalScore as the mean of four retrieval metrics, GenerationScore as the mean of LLM-Judge and Semantic scores, and F(x) as the mean of the two.
- RAGSmith searches via a genetic algorithm (Algorithm 1) over categorical genes indexing valid options per family with feasibility checks: initialize random population, evaluate via API with caching, then EliteSelect, UniformCrossover+AdaptiveMutation, ElitistReplacement, stopping on TargetReached or NoImprovement >= Patience.
- Experiments use six domain-specific datasets totaling 2,619 chunks, 600 questions, and 490,610 tokens, with Medicine the largest (106,552 tokens, 50.9 chunks/article) and Computer Science the most compact (65,157 tokens, 34.4 chunks/article); interpretation questions dominate overall (45%) while Mathematics has the highest long-answer share (41%).
---
## Relevant Segment Extraction (RSE)
**Covers:** p. 21, Section 2 (RSE)

Relevant Segment Extraction is a query-time technique that merges clusters of related text chunks into larger, semantically coherent segments. This method aims to provide language models with richer contextual input by identifying the portions of text most relevant to the query, rather than relying on fixed-length chunk boundaries. While straightforward factual queries may be resolved within a single chunk, complex questions often require synthesizing information spread across multiple sections. By dynamically constructing these extended segments, RSE ensures that retrieval captures the full context necessary for accurate and well-grounded generation. [83]

## Passage Compression
**Covers:** p. 21, Section 3.2.7

In Passage Compression, the long passages/chunks that are retrieved are summarized or refined to get smaller and more compressed ones.

1. Tree Summarize: Tree Summarize provides a hierarchical method for aggregating retrieved information in RAG pipelines. Instead of processing all retrieved passages at once, the method organizes them into smaller groups and generates summaries for each. These intermediate summaries are then progressively merged in a tree-like structure until a final comprehensive synthesis is produced. By compressing information step-by-step, Tree Summarize makes it easier to handle long contexts while ensuring that the final output reflects evidence from across the entire retrieved set. [99]
2. LLM Refining: LLM Refine adopts an iterative strategy for response synthesis in retrieval-augmented generation. The process begins with an initial draft answer constructed from a subset of retrieved passages. As additional evidence is introduced, the model revisits its prior output and refines it, modifying the response only when the new material provides stronger or corrective information. This incremental updating mechanism allows the model to build a more accurate and complete answer without discarding previously valid reasoning. [100]

## Prompt Maker
**Covers:** p. 21, Section 3.2.8

Prompt Maker combines the processed passages/chunks to finally form a context string (or prompt) ready to send to the generator for answer generation.

1. Simple Listing: Simple listing only concatenates the retrieved and processed chunks to form a list of documents.
2. Long Context Reorder: Long Context Reorder is designed to counteract the tendency of large language models to emphasize the beginning and end of long inputs while overlooking material in the middle. The method works by repositioning the most relevant one or two passages so that they appear at both the start and the end of the prompt. By reinforcing key content in these high-attention regions, the approach ensures that crucial information is not neglected, leading to more accurate and contextually grounded model outputs. [97]

## Post-Generation
**Covers:** pp. 21-22, Section 3.2.9

Post-Generation acts as the final step, post-processing the answer before presenting it to the user.

1. Reflection and Revising (Self-RAG): Self-RAG introduces a retrieval framework that incorporates self-reflection into the generation process, allowing models to critique their own outputs. The system signals the need for external evidence, assesses the relevance and support of retrieved passages, and evaluates the overall usefulness of its responses. This mechanism enables the model not only to ground its outputs in reliable sources but also to revise them for greater factual accuracy and coherence. As a result, Self-RAG improves both the precision of retrieval and the trustworthiness of long-form generations across diverse tasks. [101]

## Search Space Parameterization
**Covers:** p. 22, Section 3.3

Families and options are drawn from concrete implementations registered in the repository. Each gene indexes a valid option per family; feasibility checks rule out incompatible combinations (e.g., reranking requiring retrieval outputs of sufficient size). Each gene encodes a categorical decision within the modular RAG pipeline. This representation allows the search to explore heterogeneous architectures spanning multiple retrieval paradigms.

## Objective and Scalarization
**Covers:** p. 22, Section 3.4

Candidates are scored by an overall function F(x) in [0, 1] combining retrieval metrics (Recall@k, mAP, nDCG@k, MRR) and generation metrics (LLM-based score, semantic similarity). Component metrics are reported alongside F(x).

| Formula | Definition |
| --- | --- |
| (1) RetrievalScore(x) | 1/4 (Recall@k(x) + mAP(x) + nDCG@k(x) + MRR(x)) |
| (2) GenerationScore(x) | 1/2 (LLM-Judge(x) + Semantic(x)) |
| (3) F(x) | 1/2 (RetrievalScore(x) + GenerationScore(x)) |

Algorithm 1 RAGSmith: Genetic Architecture Search for Modular RAG — Require: category sizes (d1,...,d9), population P, generations T, rates (pc, pm), elitism size k; steps: Initialize population S0 with random genes xi; Evaluate S0 via API with caching to obtain F(x); for t = 1 to T: Et = EliteSelect(St-1, k), Ot = UniformCrossover+AdaptiveMutation(Et, pc, pm), Evaluate Ot via API with caching, St = ElitistReplacement(St-1, Ot), break if TargetReached or NoImprovement >= Patience; return Best individual and run statistics.

## Experiment: setup, datasets, baselines, metrics, implementation
**Covers:** pp. 22-24, Sections 4.1-4.5

RAGSmith is presented as a framework to systematically explore combinations of advanced RAG techniques on a given dataset to identify the configuration achieving highest task performance, using the genetic search algorithm described in Section 3.2. Goals are threefold: (i) evaluate RAGSmith effectiveness in discovering high-performing combinations, (ii) analyze whether gains show consistent patterns across datasets or vary by subject, and (iii) discover the relation between question types and RAG configurations.

Table 1: Dataset Characteristics and Statistics:

| Dataset | Chunks | Avg. Chunks/Article | Questions | Tokens | Avg. Tokens/Chunk |
| --- | --- | --- | --- | --- | --- |
| Mathematics | 401 | 40.1 | 100 | 75,540 | 188.4 |
| Law | 373 | 37.3 | 100 | 67,960 | 182.2 |
| Finance | 435 | 43.5 | 100 | 81,212 | 186.7 |
| Medicine | 560 | 50.9 | 100 | 106,552 | 190.3 |
| Defense Industry | 506 | 50.6 | 100 | 94,189 | 186.1 |
| Computer Science | 344 | 34.4 | 100 | 65,157 | 189.4 |
| Total | 2,619 | 42.9 | 600 | 490,610 | 187.3 |

Table 2: Question Type Distribution Across Datasets:

| Question Type | Math | Law | Finance | Medicine | Defense | Computer Science | Total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| factual | 25% | 23% | 19% | 23% | 24% | 30% | 24% |
| interpretation | 34% | 49% | 51% | 53% | 46% | 37% | 45% |
| long-answer | 41% | 28% | 30% | 24% | 30% | 33% | 31% |

Datasets vary in content density reflecting Wikipedia article nature: Medicine has highest content volume (106,552 tokens) and chunk density (50.9 chunks/article), characteristic of comprehensive medical entries covering symptoms, treatments, mechanisms, and related conditions; Computer Science is most compact (34.4 chunks/article, 65,157 tokens), reflecting focused, definition-oriented technical articles. Mathematics has highest proportion of long-answer questions (41%), followed by Computer Science (33%); Medicine (53%), Finance (51%), and Law (49%) show predominance of interpretation questions.

Baselines: baseline is naive/vanilla RAG instantiated within RAGSmith with none of the advanced techniques enabled, relying solely on vector-based retrieval and straightforward answer generation; per-dataset performance under this configuration is the baseline for comparison.

Metrics and Evaluation: retrieval evaluation is an equally weighted aggregate of mAP, nDCG@k, Recall@k, and MRR; generation evaluation is an equally weighted combination of (i) semantic similarity from an embedding model and (ii) LLM-based judgment from a sufficiently large language model; overall score is the mean of retrieval and generation scores, used as the fitness function for genetic search.

Implementation Details: LLM generation and techniques requiring LLM capabilities used Qwen235b-a22b-Instruct-2507; LLM-Judge for evaluation used gpt-oss-120b; embedding and similarity-score calculation used mxbai-embed-large; cross-encoder reranking used BAAI/bge-reranker-v2-m3; reranking of passages in dataset creation used Cohere API and rerank-v3.5 model.
