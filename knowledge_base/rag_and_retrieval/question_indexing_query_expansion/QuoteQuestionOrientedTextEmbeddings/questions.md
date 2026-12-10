---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: QuOTE: Question-Oriented Text Embeddings

### Q1. What is QuOTE's core indexing idea and what semantic gap does it aim to close?
> [!tip]- Answer
> > QuOTE generates multiple hypothetical questions per corpus chunk with an LLM and embeds each question-plus-chunk as a separate vector-DB document instead of embedding raw text alone. This aligns document embeddings with user query semantics to fix naive-RAG failures on succinct queries such as entity lookups or detail extraction. The paper claims significantly enhanced retrieval accuracy including multi-hop QA and frames question generation as a fundamental indexing strategy. See [[wiki/01-overview-and-contributions|Overview and Contributions]].

### Q2. How do dense versus sparse retrievers, rerankers, and exact versus ANN search trade off in RAG design?
> [!tip]- Answer
> > Dense retrievers excel at semantic similarity for nuanced queries while sparse BM25/TF-IDF dominate where explicit token matches like entities or acronyms matter, leading to hybrid sparse-first then dense-refine pipelines. A fast retriever typically selects top-k candidates for a cross-encoder reranker, but beyond a threshold larger candidate sets plateau or degrade from noise. ANN is the de facto standard for scalable dense search while exact search offers greater precision for high-stakes QA at higher cost and ANN struggles on long-tail or subtly distinct queries. See [[wiki/02-related-work|Related Work on Retrievers, Rerankers, HyDE, and Asymmetric QA]].

### Q3. How does QuOTE build its index in Algorithm 1 and why does question diversity matter?
> [!tip]- Answer
> > Algorithm 1 splits the corpus into chunks, calls LLMGenerateQuestions(p, NumQuestions) per chunk, concatenates each question with its chunk as doc ← q∥p, and adds it with metadata originalChunk. Each chunk thus yields multiple question-based embeddings capturing diverse ways a user query can reference the same text. Quality and diversity from prompt engineering for specificity and coverage significantly affect effectiveness. See [[wiki/03-quote-method-index-and-retrieval|QuOTE Method: Index Building and Retrieval]].

### Q4. How does QuOTE retrieve and deduplicate at query time in Algorithm 2?
> [!tip]- Answer
> > Algorithm 2 embeds the user query, over-retrieves top = k × M question-based embeddings, deduplicates to unique chunks by original text, keeps top-k distinct chunks, and generates the answer as LLM(UserQuery ∥ finalContexts). Deduplication is necessary because multiple retrieved documents map to the same underlying chunk and would otherwise waste slots. The chunk states this deduplication step is unique to QuOTE and not in classical RAG pipelines. See [[wiki/03-quote-method-index-and-retrieval|QuOTE Method: Index Building and Retrieval]].

### Q5. Which datasets did QuOTE select versus reject and why?
> [!tip]- Answer
> > QuOTE selects Natural Questions for real Google queries over Wikipedia, SQuAD for exact-span extractive QA ideal for precise article-plus-span isolation, and MultiHop-RAG for multi-evidence queries requiring cross-referencing two or more articles. It rejects ELI5 for lacking short-answer ground truth and Reddit API access, HotpotQA for disjointed sentence-list contexts, Frames for small size and no provided corpus, and TriviaQA for missing explicit documents with multi-hop already covered. Corpus chunking of lengthy documents is required to create paragraph-level retrieval units. See [[wiki/04-datasets-and-corpus-setup|Benchmark Datasets and Corpus Setup]].

### Q6. What do Context Accuracy, Title Accuracy, Full Match, and Partial Match measure?
> [!tip]- Answer
> > Context Accuracy (C@k) is the fraction of queries with the correct paragraph retrieved within top-k, while Title Accuracy (T@k) is the coarser fraction with the correct article title in top-k. Full Match Accuracy (Full@k) for MultiHop-RAG requires all evidence pieces in top-k and marks the query failed if even one is missing. Partial Match (Part@k) measures the percentage of required evidence found, so 2 of 3 documents scores 66.7% and supports partial downstream reasoning. See [[wiki/04-datasets-and-corpus-setup|Benchmark Datasets and Corpus Setup]].

### Q7. What distinguishes the Basic versus Complex prompts for question generation and what was the finding?
> [!tip]- Answer
> > The Basic Prompt asks for enough short direct questions to capture important parts, with MultiHop-RAG variant requesting multi-hop integration, and no advanced reasoning cues. The Complex Prompt requests natural search-like factual pairs with varied lengths and how/why forms for SQuAD/NQ without text references or pronouns, and single-sentence synthesis questions for MultiHop-RAG. Table 3 shows the Complex Prompt achieves highest Top-1 Context Accuracy while Title Accuracy stays near-perfect beyond Top-1, so gains concentrate at paragraph selection. See [[wiki/05-evaluation-metrics-and-prompts|Evaluation Metrics and Prompt Templates for Question Generation]].

### Q8. How do retrieval gains vary with question count, embedding model, and HyDE comparison?
> [!tip]- Answer
> > On SQuAD 10 questions reach about 77.58% C@1 versus 67.11% naive with plateau around 74–76% beyond 10–15 questions, on NQ gains are modest from about 61% to 65% C@1, and on MultiHop-RAG Full@5 rises from about 8% to 15–18% with Part@20 above 60%. Across five embedding models QuOTE improves SQuAD C@1 in all cases and NQ modestly with mixed MultiHop Full@20, with 10–15 questions as the sweet spot. Unlike HyDE which needs per-query LLM calls adding 1–2 seconds per query, QuOTE moves generation to index time for amortized cost and faster querying. See [[wiki/06-retrieval-results-across-models|Retrieval Results Across Datasets, Embedding Models, and Question Counts]].

### Q9. What are QuOTE's deduplication overhead, cheaper-model results, and selective superiority pattern?
> [!tip]- Answer
> > For k in 5, 10, 20 QuOTE fetches e.g. k×5 candidates then deduplicates by original chunk text, unnecessary when k equals 1, adding only small overhead: about 141 ms/q versus 108 ms/q naive and 1274 ms/q HyDE while reaching 90.03% C@1 on the SQuAD subset. Even llama3.2-3b achieves 70.86% C@1 only a few points behind gpt-4o-mini at 76.73%, with Title Accuracy around or above 98% for nearly all models. Gains grow with context density from about 8% to over 20% in SQuAD where many similar passages share a title, versus smaller variable gains in sparse NQ. See [[wiki/07-deduplication-cost-and-model-analysis|Deduplication Cost and Cheaper Generator Models]].

### Q10. (Evaluation) Would you recommend adopting QuOTE's question-augmented index plus its proposed hybrid and feedback-driven extensions for a repeated-query RAG service?
> [!tip]- Answer
> > Recommend QuOTE when repeated queries amortize its one-time indexing cost and Top-1 disambiguation matters, since cheap 3B generators plus k×5 deduplication beat naive accuracy near HyDE quality at much lower query latency. Plan a hybrid as-is plus question-augmented store guided by scaling laws and density analysis rather than augmenting everything, because sparse corpora gain less. Add monitoring of queries and helpfulness feedback to selectively ingest corrected pairs plus automated prompt search or RL tuning for more precise questions. See [[wiki/08-limitations-and-future-work|Limitations and Future Work]].
