---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: WildGraphBench: Benchmarking GraphRAG with Wild-Source Corpora

### Q1. What "wild gap" motivates WildGraphBench, and why do the authors call prior benchmarks lookup-and-stitch tasks?

> [!tip]- Answer
> Prior benchmarks use short, curated passages with clean boundaries, so a few pre-trimmed passages suffice via concatenation or light paraphrasing rather than true multi-document aggregation. WildGraphBench instead uses long, noisy, heterogeneous Wikipedia external references (news, blogs, PDFs, reports) as the corpus with citation-linked statements as ground truth. The mismatch between concise cited articles and long wild sources makes retrieval and verification harder. See [[wiki/01-overview-and-motivation|Overview and Motivation]].

### Q2. What are the three WildGraphBench question types, and which Donald Trump examples illustrate each in Figure 2?

> [!tip]- Answer
> Single-fact grounds one statement in one reference (Trump as fourth child, ref [1]); multi-fact grounds one statement in multiple references (Wharton B.S. in economics, refs [12][13]); summary covers a leaf section's multiple statements and references (Family section, refs [638]–[641]). The three tiers span precise retrieval, evidence aggregation, and broad factual coverage. Counts total 1,197: 667 single-fact, 191 multi-fact, 339 summary. See [[wiki/02-benchmark-instances-and-question-types|Benchmark Instances and Question Types]].

### Q3. How does WildGraphBench turn Wikipedia articles into a retrieval corpus and gold triples T = (statement, ref_urls, ref_count)?

> [!tip]- Answer
> Collection starts from 12 high-level Wikipedia topics (Reference dropped), selects large-reference articles, fetches pages via jina.ai with archived-page fallback, and keeps raw text including boilerplate and noise. Articles are split into leaf sections by regex, cited sentences are LLM-rewritten into clean statements with coreference fixes, and sentences missing any referenced page are dropped. Each leaf-section unit stores the triple with its reference count, which routes ref_count = 1 to single-fact and leaf sections to summary questions. See [[wiki/02-benchmark-instances-and-question-types|Benchmark Instances and Question Types]].

### Q4. What selection rules make multi-fact and summary questions genuinely aggregative rather than single-source answerable?

> [!tip]- Answer
> Multi-fact candidates require ref_count ≥ 2 plus an LLM-judge check that no single reference alone supports all key facts, keeping only triples needing at least two references jointly. Summary questions collect all valid triples under a leaf section, deduplicate them into gold set S*, and phrase the question from title plus section path only, never the section text. Together these force cross-document combination and broad section coverage under noisy long-context evidence. See [[wiki/03-construction-and-evaluation|Construction and Evaluation]].

### Q5. How does WildGraphBench score the three question types, and what does Table 2 show about graph versus flat methods?

> [!tip]- Answer
> Single- and multi-fact accuracy is binary per instance via an LLM judge testing factual equivalence to gold statement s*, while summaries are scored by extracting predicted statements Ŝ and computing statement-level recall, precision, and harmonic-mean F1. Defaults use chunk size 1200 with overlap 100, top_k 5 for QA and 10 for summary, gpt-4o-mini for building/answering, and gpt-5-mini as judge. HippoRAG2 leads average accuracy (64.33) and single-fact (71.51), Microsoft GraphRAG global leads multi-fact (47.64), and NaiveRAG leads summary recall (13.54) and F1 (15.84). See [[wiki/03-construction-and-evaluation|Construction and Evaluation]].

### Q6. What do the LightRAG-built graph statistics show about WildGraphBench versus UltraDomain, HotpotQA, and GraphRAG-Bench?

> [!tip]- Answer
> WildGraphBench has the highest average degree (3.11) and lowest isolated-node fraction (0.14), with Table 4 showing 2.4M tokens, 23940 nodes, and max degree 967 versus UltraDomain's 195, HotpotQA's 50, and GraphRAG-Bench's 155. Baselines are sparser because UltraDomain mentions stay local to chapters, HotpotQA uses compact paragraph evidence, and GraphRAG-Bench splits into narrative-locality and isolated medical documents with extraction ambiguity. The max-degree gap despite UltraDomain's larger token budget signals hub entities linking many pages in hub-and-spoke patterns. See [[wiki/04-experiments-and-graph-analysis|Experiments and Graph Analysis]].

### Q7. What do the per-domain counts and Culture-to-Human Activities results reveal about benchmark skew and summary difficulty?

> [!tip]- Answer
> Table 5 totals 1,197 questions with Culture (155), People (154), and Health (150) largest and Nature (28), Mathematics (33), History (36) smallest, while multi-fact items are highly uneven (Culture 37 versus Nature 0, History 1, Mathematics 1). QA leaders vary by domain, e.g., HippoRAG2 in Geography (73.85%) and Health (62.10%), yet summary F1 stays low everywhere such as Culture peaking at 10.62 (BM25) and History at 5.45. The pattern confirms domain imbalance plus uniformly hard broad-coverage summarization. See [[wiki/05-human-performance-ablation-and-conclusion|References, Dataset Statistics and Per-Domain Results]].

### Q8. What do appendix Tables 11–17 and the Figure 6–7 generation prompts specify?

> [!tip]- Answer
> Tables 11–17 report the same six metrics across eight methods for Mathematics, Nature, People, Philosophy, Religion, Society, and Technology, with quirks like Mathematics multi-fact accuracy at 100.00 only for NaiveRAG and Fast-GraphRAG and 0.00 for all others. The Figure 6 single-fact and Figure 7 multi-fact prompts both require one natural-language question whose gold answer is exactly the given statement, with multiple load-bearing constraints and no 4+ word copied spans or generic What/Who/When patterns. Both return JSON only as {"question": "..."} from title, section path, sentence, statement, and reference URLs. See [[wiki/06-per-domain-results-and-appendix|Per-Domain Results and Appendix]].

### Q9. What constraints do the Figure 8 summary-generation and Figures 9–11 filtering prompts enforce?

> [!tip]- Answer
> Figure 8 writes one 20–200 character encyclopedic overview anchored to the most specific 1–2 path elements, using gold statements only as soft guidance with no Wikipedia meta-words, no 4+ word copies, and no leaked numbers, dates, or long names. Figure 9 keeps a summary statement only if the references collectively support every key claim (strict keep=false when unsure); Figure 10 returns supported true/false for single-fact Q/A; and Figure 11 sets all_needed=true only when no single reference suffices alone. All three judges use only the given references and ignore outside knowledge. See [[wiki/07-back-matter-and-project-links|Back Matter and Project Links]].

### Q10. A team building a production summarizer over noisy web sources asks whether to adopt a GraphRAG pipeline or stay with flat NaiveRAG on the basis of WildGraphBench — what is your recommendation?

> [!tip]- Answer
> Recommend staying with flat retrieval (NaiveRAG/BM25 with tuned top-k near 8) for broad-coverage summarization, since graph bottlenecks in extraction, sparsification, and traversal budgets lower recall and F1 under wild noise despite helping multi-fact aggregation. Reserve graph pipelines for moderate-source multi-fact aggregation where structured traversal combines complementary pieces flat top-k misses. Treat absolute scores cautiously because gold statements inherit Wikipedia consensus gaps and gpt-5-mini judging may carry phrasing biases. See [[wiki/04-experiments-and-graph-analysis|Experiments and Graph Analysis]].
