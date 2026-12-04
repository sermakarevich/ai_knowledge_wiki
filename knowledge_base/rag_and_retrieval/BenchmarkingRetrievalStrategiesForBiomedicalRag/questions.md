---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Benchmarking Retrieval Strategies for Biomedical RAG

### Q1. What was the controlled experimental design and which five retrieval strategies were compared?
> [!tip]- Answer
> > The study fixed the generator (GPT-4o-mini), embeddings (text-embedding-3-small), vector store (ChromaDB), chunking, prompt, and 250-question sample so retrieval was the sole variable. It compared Dense Vector Search, Hybrid BM25 + Dense, Cross-Encoder Reranking, Multi-Query Expansion, and MMR against a no-context ablation. Evaluation used four DeepEval metrics with 95% confidence intervals: contextual precision, contextual recall, faithfulness, and answer relevancy. See [[wiki/01-overview-controlled-comparison|Overview]].

### Q2. What were the headline composite and precision results?
> [!tip]- Answer
> > Cross-Encoder Reranking achieved the best composite score (0.827) and highest contextual precision (0.852), attributed to joint query-document interaction. The Dense baseline was nearly tied at composite 0.822, within 0.005 points of the top. Multi-Query Expansion was weakest on precision (0.671), suggesting naive diversification adds noise, while all RAG conditions beat no-context on answer relevancy (0.658–0.701 vs. 0.287). See [[wiki/01-overview-controlled-comparison|Overview]].

### Q3. What dataset, sample, and chunking setup underpinned the benchmark?
> [!tip]- Answer
> > The corpus was rag-mini-bioasq (707 QA pairs, 40,181 PubMed-derived passages), sampled to 250 QA pairs with seed 42 for approximately ±0.04 confidence-interval width. Integrity was verified at startup, and 99.2% of QA pairs required multi-passage synthesis rather than verbatim extraction. The 40,181 passages were split with RecursiveCharacterTextSplitter into 45,491 chunks using 512 tokens with 50-token overlap and paragraph-to-word separator hierarchy. See [[wiki/02-pipeline-dataset-chunking|Pipeline, Dataset, Chunking, Embeddings and Vector Store]].

### Q4. How were retrieval, generation, and evaluation configured and held constant?
> [!tip]- Answer
> > All strategies retrieved k=10 passages: dense cosine k-NN baseline, hybrid BM25 (0.4) + dense (0.6) via Reciprocal Rank Fusion, cross-encoder rescoring of 30 dense candidates with ms-marco-MiniLM-L-6-v2, multi-query expansion with 3 GPT-4o-mini phrasings ranked by cross-variant frequency, and MMR with fetch_k=40 and λ=0.5. Generation used GPT-4o-mini (temperature 0.1, max 500 tokens) under a strict grounding prompt requiring exclusive reliance on passages, inline citations, and the fallback "Insufficient evidence in provided sources". Scoring used four DeepEval v1.4.9 metrics in [0,1] judged by GPT-4o-mini at temperature 0.0 with bootstrap CIs and an unweighted composite. See [[wiki/02-pipeline-dataset-chunking|Pipeline, Dataset, Chunking, Embeddings and Vector Store]].

### Q5. What was the full strategy ranking on composite score and answer relevancy?
> [!tip]- Answer
> > Composite ranking was Cross-Encoder 0.827, Dense 0.822, Hybrid 0.820, MMR 0.787, Multi-Query 0.772, and No Context 0.316, with all RAG conditions far above no-context on answer relevancy (0.658–0.701 vs. 0.287). Answer relevancy ranged from 0.658 for MMR to 0.701 for Cross-Encoder versus 0.695 for Dense, with no-context answers described as syntactically coherent but generically biomedical. Total cost was ~$11.00 and ~5.5 hours on a MacBook Pro with M4 Max, mostly DeepEval API latency. See [[wiki/03-strategies-generation-evaluation|Results: Per-Metric Scores, Rankings, and Tradeoffs]].

### Q6. What precision–recall–faithfulness tradeoffs were observed versus the Dense baseline?
> [!tip]- Answer
> > Dense led recall at 0.887, followed by Hybrid 0.874, while Cross-Encoder and Multi-Query formed a middle tier (0.852 and 0.839) and MMR was lowest at 0.775. Cross-Encoder gained +0.043 precision at −0.035 recall cost versus Dense (0.809/0.887), while MMR gained only +0.015 precision at −0.112 recall cost, described as a poor trade. Faithfulness was uniformly high across RAG (0.893–0.902) while no-context scored 0.978 as a measurement artifact, since with no context there is nothing to contradict. See [[wiki/03-strategies-generation-evaluation|Results: Per-Metric Scores, Rankings, and Tradeoffs]].

### Q7. Why does cross-encoder reranking outperform bi-encoder retrieval in this biomedical setting?
> [!tip]- Answer
> > A bi-encoder compresses each document into a single fixed vector before seeing the query, losing query-specific signals, while a cross-encoder jointly encodes query and passage tokens with full attention. This matters for polysemous terms like "resistance," letting it match "fluoroquinolone resistance in E. coli" to "how do bacteria evade ciprofloxacin" despite moderate cosine distance. Cost stays manageable because dense search pre-filters to 30 candidates and the cross-encoder scores only k=30 per query rather than the full corpus. See [[wiki/04-results-discussion-guidance|Results, Discussion, and Practitioner Guidance]].

### Q8. Why did multi-query expansion and fixed-weight hybrid fusion underperform pure dense retrieval?
> [!tip]- Answer
> > Multi-query expansion posted the lowest precision (0.671) with recall 0.839 versus 0.887 for Dense, because on 45,491 chunks with already-specific questions the three LLM paraphrases added topically adjacent noise without resolving real ambiguity. Hybrid BM25 (0.4) + dense (0.6) scored just below Dense on recall (0.874 vs. 0.887) and composite (0.820 vs. 0.822) because rag-mini-bioasq questions are synthesis queries rather than exact-match lookups. Both used fixed untuned settings, so dataset-specific or query-adaptive tuning could change the outcome. See [[wiki/04-results-discussion-guidance|Results, Discussion, and Practitioner Guidance]].

### Q9. What limitations and follow-on investigations do the authors acknowledge?
> [!tip]- Answer
> > Key limits are judge-generator circularity (GPT-4o-mini as both generator and judge), single modest corpus (40,181 passages), fixed text-embedding-3-small embeddings, no human validation, single untuned hyperparameters per strategy, unmeasured latency, and fixed 512-token chunking. Five follow-ons are named: domain-adapted encoders, per-dataset tuning of BM25 weight, MMR lambda, and candidate pool size, cross-judge evaluation, chunking variation, and larger-corpus plus additional-task extension. Code, configs, outputs, and visualization scripts are released publicly for reproducibility. See [[wiki/05-limitations-conclusion|Limitations, Future Work and Reproducibility]].

### Q10. (Evaluation) Which retrieval strategy would you recommend for a precision-critical clinical QA system versus a recall-critical literature review, and why?
> [!tip]- Answer
> > Recommend Cross-Encoder Reranking for precision-critical clinical QA because it leads precision (0.852) and composite (0.827) at a modest recall cost (−0.035 vs. Dense), which is favorable unless throughput is a hard constraint. Recommend single-pass Dense Vector Search for recall-critical review because it leads recall (0.887) at the lowest complexity, reserving MMR only for exploratory scoping where diversity outweighs its relevancy penalty (0.658). Avoid default multi-query expansion and fixed-weight hybrid at this scale given tripled LLM calls, degraded precision, and no recall advantage. See [[wiki/04-results-discussion-guidance|Results, Discussion, and Practitioner Guidance]].
