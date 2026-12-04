---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Doc2Query++: Topic-Coverage based Document Expansion and its Application to Dense Retrieval via Dual-Index Fusion

### Q1. What vocabulary-mismatch problem motivates Doc2Query++, and what three limitations of prior neural document expansion does it claim to fix?
> [!tip]- Answer
> Vocabulary mismatch means users phrase needs with terms absent from relevant documents, reducing recall in open-domain retrieval. Doc2Query++ targets three stated limits: uncontrolled hallucinated and redundant low-diversity queries with incomplete topic coverage, poor generalization from MS MARCO training to BEIR-style out-of-domain data, and semantic noise from appending queries that degrades dense retrieval. See [[wiki/01-doc2query-plusplus-overview|Doc2Query++ Overview: Topic-Coverage Document Expansion]].

### Q2. How does the UK student-loan example show the difference between Doc2Query, Doc2Query--, and Doc2Query++?
> [!tip]- Answer
> The document spans UK Student Loan, Debt and Investment Strategy, and Asset Disposal, but Doc2Query and Doc2Query-- generate only narrow student-loan repayment queries that repeat the dominant theme. Doc2Query++ instead generates queries on income-based repayment over £15,000 a year, dividends versus debt repayment, and selling shares down over 10% to pay debts, covering the underrepresented facets. See [[wiki/02-topic-coverage-example|Motivating Example: Topic Coverage on UK Student Loan Document]].

### Q3. Why do InPars, Promptagator, pairwise hard negatives, and CCQGen still leave room for Doc2Query++?
> [!tip]- Answer
> InPars, Promptagator, and pairwise hard-negative prompting improved unsupervised query synthesis but still struggle to ensure comprehensive coverage of a document's distinct concepts. CCQGen adds control through a predefined academic taxonomy, yet its fixed taxonomy restricts cross-domain applicability and requires curation for new fields. See [[wiki/03-related-work-query-generation|Related Work: Query Generation for Document Expansion]].

### Q4. How does Doc2Query++ build its hybrid keyword set, and why is LLM filtering needed?
> [!tip]- Answer
> It unions topic-level c-TF-IDF keywords with document-level KeyBERT n-grams (n = 1–3, top-20 by SBERT cosine similarity, MMR λ = 0.7), then prompts an LLM to select a final 10 that best fit the document core theme. Filtering is needed because raw corpus-level topic keywords can be irrelevant, as when a moving-average equity document grouped under a crypto topic yields misleading terms like blockchain and bitcoin. See [[wiki/04-topic-modeling-keyword-selection|Topic Modeling and Keyword Selection]].

### Q5. How does Doc2Query++ generate queries in batches, and how does Dual-Index Fusion score documents for dense retrieval?
> [!tip]- Answer
> Queries are generated in batches of b = 3 until reaching M in one pass so the set collectively spans all topics, avoiding the incomplete coverage of single-query generation without post-filtering. For dense retrieval, text index scores St(d) and max-pooled query scores Sq(d) over top-nq retrieved queries are fused as S(d) = (1−α)St(d) + αSq(d), with α = 0 recovering text-only retrieval. See [[wiki/05-query-generation-dual-index-fusion|Query Generation Batching and Dual-Index Fusion for Sparse and Dense Retrieval]].

### Q6. What datasets, retrievers, baselines, and generation budget define the experimental setup?
> [!tip]- Answer
> Evaluation uses five BEIR subsets (NFCorpus, SCIDOCS, FiQA-2018, ArguAna, SciFact) with BM25 via PyTerrier and Contriever facebook/contriever-msmarco with FAISS inner-product search, measured by nDCG@10, Recall@100, and MAP. All expansion methods generate 30 queries per document, comparing T5-based Doc2Query, ELECTRA-filtered Doc2Query--, and zero/few-shot LLaMA-3.1-8B-Instruct baselines against Doc2Query++. See [[wiki/06-experimental-setup|Experimental Setup: BEIR Datasets, BM25/Contriever Config, Metrics and Baselines]].

### Q7. What do the F versus F+K versus Doc2Query++ ablations and the keyword-source comparison show?
> [!tip]- Answer
> Moving from few-shot prompting to keyword guidance to full topic-coverage guidance improves monotonically on all five datasets in sparse retrieval, for example FiQA-2018 nDCG@10 from 0.2789 to 0.2854 to 0.2972. The keyword-source test shows LLM synthesis of KeyBERT plus BERTopic keywords gives the best averages (nDCG@10 0.35314, Recall@100 0.61066), with KeyBERT favoring precision and topic terms favoring recall. See [[wiki/07-ablation-results|Ablation Results: Keyword and Topic Guidance]].

### Q8. How is topic recall defined, and why does it correlate with dense gains but not sparse gains?
> [!tip]- Answer
> Topic recall is |Assigned Topics ∩ Gold Topics| / |Gold Topics|, where each generated query is embedded and hard-assigned to its nearest BERTopic centroid by cosine similarity. It correlates strongly and positively with dense gains because novel facet terms integrate smoothly via vector averaging in Contriever, while in sparse retrieval BM25 term-frequency weighting amplifies novel-vocabulary mismatches and dilutes original signals. See [[wiki/07-ablation-results|Ablation Results: Keyword and Topic Guidance]].

### Q9. What does Figure 3 show about query quantity versus topic coverage on FiQA-2018?
> [!tip]- Answer
> Scaling Doc2Query from 0 to 600 queries per document improves nDCG@10 and Recall@100 up to about 100 queries, then performance drops as redundancy and noise dominate. Doc2Query++ with only 30 coverage-aware queries beats the Doc2Query optimum (0.2972 versus 0.2902 nDCG@10 and 0.6197 versus 0.5981 Recall@100), showing breadth matters more than quantity. See [[wiki/08-retrieval-performance-figure|Figure 3: Retrieval Performance (nDCG@10 and Recall@100) — Query Quantity vs Topic Coverage]].

### Q10. What can and cannot be concluded from the discussion and conclusion chunk as extracted?
> [!tip]- Answer
> The only substantive extracted claim is the fragment pushing toward a generation framework that is effective, adaptive, and interpretable across retrieval paradigms. No methods, datasets, metrics, numerical results, comparisons, or future-work items survive in the chunk body beyond bibliography entries [1]–[47], so no takeaways beyond that fragment can be quoted. See [[wiki/09-discussion-conclusion|Discussion and Conclusion: Adaptive and Interpretable Generation Framework]].

### Q11. What do references [48]–[53] and the Appendix A.1 topic-name prompt specify?
> [!tip]- Answer
> Entries [48]–[53] cover BEIR, ArguAna counterargument retrieval, SciFact verification, the Weller study of when expansions fail, anchor-text web retrieval, and term necessity prediction. Appendix A.1 gives a few-shot template that takes sample texts plus keywords and requires exactly one output line starting with `topic: ` followed only by the concise label. See [[wiki/10-references|References [48]–[53] and Appendix Prompts]].

### Q12. Should a team serving both BM25 and dense retrieval adopt coverage-aware expansion with Dual-Index Fusion over simply generating more queries?
> [!tip]- Answer
> Yes: 30 coverage-aware queries beat 100+ naive queries in the reported FiQA-2018 comparison while using far less generation and index budget, and Dual-Index Fusion consistently beats naive appending across methods with α around 0.3–0.6 tuning precision against recall. Simply scaling query counts hits a saturation point and can degrade both sparse and dense quality, so structured coverage plus isolated fusion is the better default. See [[wiki/11-appendix-figures|Appendix Figures: Fusion Weight and Full Prompts]].
