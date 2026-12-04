> [[index|Wiki]] | [[summary|Summary]]
# Evaluating Chunking Strategies for Retrieval-Augmented Generation on Academic Texts — Digest

## 1. [[wiki/01-overview-contributions|Evaluating Chunking Strategies for Retrieval-Augmented Generation]]
**In one sentence:** The paper evaluates whether cluster-based semantic chunking improves retrieval and answer quality over fixed-size and recursive chunking on long, structured academic theses using the RAGAs framework, finding under the tested configuration that it did not outperform simpler strategies while RAGAs-based faithfulness showed limited reliability.
## Key points
- RAG systems store chunks from external documents in a vector database, retrieve them with a user query, and have the LLM generate an answer from the query plus retrieved chunks.
- Long documents cannot be processed as a whole because of embedding-model and LLM context windows, so they must be split; the paper states answer quality is coupled with retrieval quality, the source data, and the chunking strategy.
- Fixed-size chunking splits the corpus into uniform-length segments of 150 words with an overlap of 15, using an overlapping sliding window in practice because fixed boundaries ignore semantic structure and fragment content.
- Recursive chunking splits into larger segments then progressively subdivides by predefined criteria such as word limit or structural delimiters (sentence boundaries, newlines, paragraphs, punctuation), with selected chunk-size 150 words, combining fixed-size efficiency with format-aware flexibility.
- Cluster-based semantic chunking, which groups on sentence similarity, is computationally more demanding than traditional methods and, under the tested configuration, did not outperform simpler strategies.
- Core contributions claimed are: a combined Answer Quality Score (AQS) from faithfulness and answer relevancy; documenting evaluation issues using RAGAs on mid-range hardware; and showing how the chunking strategies perform within this system using RAGAs.
- RAGAs-based faithfulness shows limited reliability in this setup, and performance on fixed versus document-specific questions varied substantially, likely related to document formatting and preprocessing.

## 2. [[wiki/02-chunking-strategies-ragas-setup|Chunking Strategies and RAGAs Setup]]
**In one sentence:** Cluster-based chunking groups semantically similar sentences using single-linkage clustering with all-MiniLM-L6-v2 embeddings, and retrieval plus answer quality are evaluated with the RAGAs framework using Context F1 and a harmonic-mean Answer Quality Score.
## Key points
- Cluster-based chunking "combine[s] semantically similar sentences to more coherent chunks" following [2], but substitutes the all-MiniLM-L6-v2 sentence encoder under hardware constraints.
- Chunk size is derived from target sentences and slack rather than a fixed cluster count, with regex sentence splitting [5].
- Clustering hyperparameters are λ = 0.25 (positional/semantic weight), τ = 0.5 (distance threshold), target 3 sentences per chunk, slack factor 1.2, single-linkage clustering, and all-MiniLM-L6-v2 encoder.
- The experiment uses the Python framework RAGAs [6], which uses an LLM to evaluate outputs and reduces the need for human evaluation.
- Under 16 GiB VRAM constraints the setup uses llama3.2:3b as generator, deepseek-r1:8b as evaluator LLM, and all-MiniLM-L6-v2 as embedder.
- Context F1 is the harmonic mean of context recall and context precision [7], using RAGAs variants because they assess semantic relevance without manually annotated ground-truth chunks [6].
- Answer Quality Score (AQS) is the harmonic mean `AQS = 2 · F · AR / (F + AR)`, penalizing confident but unsupported answers with high answer relevancy but low faithfulness.

## 3. [[wiki/03-dataset-tfidf-context-f1|Dataset, TF-IDF Similarity, Pipeline, and Context-F1 Results]]
**In one sentence:** This chunk reports the TF-IDF bigram similarity analysis, the RAGAS evaluation pipeline with its measurement-validity limits, and the context-F1 results where fixed questions score zero across chunkers while free questions favor recursive chunking.
## Key points
- Fixed questions have context-F1 medians of 0 across all chunkers (recursive, cluster-based, fixed-sized).
- The first five fixed questions target general information in the preliminaries, where cleaning artifacts and dot leaders survive and pollute indexing and retrieval.
- Free questions reach context-F1 medians of approximately 0.5 for recursive chunking and 0.3 for fixed-sized chunking, outperforming fixed questions.
- Cluster-based chunking performs poorly on free-question context-F1 but with a wider IQR not as close to zero as for fixed questions.
- One evaluation run using the Fig. 3 configuration produced 390 measurements, with faithfulness calculation failing in 44% of cases versus 2–3% for other metrics.
- Failure rates spread evenly across chunkers (47% recursive, 42% cluster-based, 44% fixed-sized); retained samples are ~97% for context F1 and ~55% for AQS.
- Context-F1 boxplots (Fig. 5) use n=64/64/64 for fixed questions and n=64/63/65 (recursive/cluster-based/fixed-sized) for free questions.

## 4. [[wiki/04-aqs-results-conclusion|AQS Results, Conclusion and Future Work]]
**In one sentence:** Answer quality was limited on fixed questions and moderate on free questions with a cautionary loss of faithfulness, cluster-based semantic chunking gave no consistent improvement while adding compute cost, and simpler strategies were more reliable with the best choice document-dependent.
## Key points
- Answer quality "was limited, as seen in Fig. 5" for fixed questions, "while being moderate for the free questions."
- General answer quality was "in parts good, as seen in Fig. 6," but must be "interpreted with caution considering the loss of faithfulness."
- The faithfulness loss "might be due to model capacity" and "the highly specialized nature of the benchmark documents."
- "Across all configurations in this setup, cluster-based semantic chunking did not yield any consistent improvement with the implemented configuration."
- Cluster-based semantic chunking "adds computing complexity" without consistent benefit in this setup.
- "Simpler chunking strategies were overall more reliable though still did not yield reliable outputs, with the best choice depending on the document provided."
- Future work proposes testing different clustering algorithms and bigger embedding models, switching to ID-based context recall, and validating the F1–AQS divergence against human-annotated chunk relevance.

## The argument in five moves
1. Long structured theses must be chunked for RAG because of context limits, and answer quality is coupled with retrieval quality, source data, and chunking strategy.
2. The study fixes the comparison to fixed-size, recursive, and cluster-based semantic chunking with a defined RAGAs setup measuring Context F1 and the harmonic-mean Answer Quality Score.
3. Retrieval on general fixed questions collapses to zero Context F1 across chunkers due to preliminaries artifacts, while thesis-specific free questions separate the chunkers in favor of recursive chunking.
4. Measurement itself is fragile in this setup, with faithfulness failing in 44% of cases and leaving only ~55% retained samples for AQS, forcing cautious interpretation.
5. Answer quality is therefore limited on fixed questions and only moderate on free questions, with no consistent win for cluster-based chunking despite added compute cost.
6. Simpler strategies remain more reliable though still unreliable, the best choice is document-dependent, and future work should vary clustering, enlarge embedders, and validate RAGAs against human-annotated relevance.
