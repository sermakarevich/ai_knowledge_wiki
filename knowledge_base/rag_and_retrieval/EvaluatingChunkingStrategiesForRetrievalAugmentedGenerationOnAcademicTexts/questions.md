---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Evaluating Chunking Strategies for Retrieval-Augmented Generation on Academic Texts
### Q1. What RAG pipeline does the paper study, and why must long academic theses be chunked?
> [!tip]- Answer
> The pipeline stores chunks from external documents in a vector database, retrieves them with a user query, and has the LLM generate an answer from the query plus retrieved chunks. Long theses cannot be processed as a whole because of embedding-model and LLM context windows, so they must be split. The paper states answer quality is coupled with retrieval quality, the source data, and the chunking strategy. See [[wiki/01-overview-contributions|Evaluating Chunking Strategies for Retrieval-Augmented Generation]].
### Q2. How do fixed-size and recursive chunking differ in this study?
> [!tip]- Answer
> Fixed-size chunking splits the corpus into uniform-length segments of 150 words with an overlap of 15, using an overlapping sliding window because fixed boundaries ignore semantic structure and fragment content. Recursive chunking splits into larger segments then progressively subdivides them by predefined criteria such as word limit or structural delimiters like sentence boundaries, newlines, paragraphs, and punctuation, with a selected size of 150 words. It thus combines fixed-size efficiency with format-aware flexibility. See [[wiki/01-overview-contributions|Evaluating Chunking Strategies for Retrieval-Augmented Generation]].
### Q3. How does cluster-based semantic chunking build chunks, and with what hyperparameters?
> [!tip]- Answer
> It embeds sentences with all-MiniLM-L6-v2 after regex sentence splitting, then merges semantically similar sentences into more coherent chunks with single-linkage clustering rather than fixing a cluster count. Chunk size is derived from target sentences and slack. The configuration is λ = 0.25 positional/semantic weight, τ = 0.5 distance threshold, target 3 sentences per chunk, and slack factor 1.2. See [[wiki/02-chunking-strategies-ragas-setup|Chunking Strategies and RAGAs Setup]].
### Q4. What models, context measure, and Answer Quality Score does the RAGAs setup use?
> [!tip]- Answer
> Under 16 GiB VRAM constraints the setup uses llama3.2:3b as generator, deepseek-r1:8b as evaluator LLM, and all-MiniLM-L6-v2 as embedder, with RAGAs using an LLM judge to reduce human evaluation. Context F1 is the harmonic mean of RAGAs context recall and context precision, assessing semantic relevance without manually annotated ground-truth chunks. The Answer Quality Score is the harmonic mean AQS = 2 · F · AR / (F + AR) of faithfulness and answer relevancy, penalizing confident but unsupported answers with high relevancy but low faithfulness. See [[wiki/02-chunking-strategies-ragas-setup|Chunking Strategies and RAGAs Setup]].
### Q5. What Context F1 results did fixed versus free questions produce across chunkers?
> [!tip]- Answer
> Fixed questions had Context F1 medians of 0 across recursive, cluster-based, and fixed-size chunking. The first five fixed questions target general information in the preliminaries, where cleaning artifacts and dot leaders survive and pollute indexing and retrieval. Free thesis-specific questions scored higher, with medians around 0.5 for recursive and 0.3 for fixed-size chunking, while cluster-based chunking performed poorly but with a wider IQR less concentrated at zero. See [[wiki/03-dataset-tfidf-context-f1|Dataset, TF-IDF Similarity, Pipeline, and Context-F1 Results]].
### Q6. How fragile was measurement in the reported 390-measurement evaluation run?
> [!tip]- Answer
> Faithfulness calculation failed in 44% of cases versus 2–3% for other metrics, because the evaluator timed out or returned invalid values. Failures spread evenly across chunkers at 47% recursive, 42% cluster-based, and 44% fixed-size. Retained samples were about 97% for Context F1 but only about 55% for AQS, so the authors interpret results with caution. See [[wiki/03-dataset-tfidf-context-f1|Dataset, TF-IDF Similarity, Pipeline, and Context-F1 Results]].
### Q7. Given the results, costs, and reliability limits, which chunking approach would you recommend for this kind of academic RAG setup?
> [!tip]- Answer
> Recommend a simpler strategy, recursive or fixed-size depending on the document, over cluster-based semantic chunking under the tested configuration. Across all configurations cluster-based chunking added computing complexity without consistent improvement, while simpler strategies were overall more reliable though still not reliably correct. Any choice must be qualified by document dependence and the caution that faithfulness loss and formatting artifacts limit what the scores prove. See [[wiki/04-aqs-results-conclusion|AQS Results, Conclusion and Future Work]].
