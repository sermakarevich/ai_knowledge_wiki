> [[index|Wiki]] | [[summary|Summary]]
# WildGraphBench: Benchmarking GraphRAG with Wild-Source Corpora — Digest

## 1. [[wiki/01-overview-and-motivation|Overview and Motivation — WildGraphBench: Benchmarking GraphRAG with Wild-Source Corpora]]
**In one sentence:** WildGraphBench benchmarks GraphRAG in the wild by using Wikipedia articles' long, heterogeneous external references as the retrieval corpus and citation-linked statements as ground truth, with 1,100 questions across single-fact, multi-fact, and section-level summarization, finding GraphRAG helps multi-fact aggregation from a moderate number of sources but overemphasizes high-level statements and weakens on summarization.
## Key points
- GraphRAG organizes external knowledge as a hierarchical graph to retrieve and aggregate scattered evidence across documents, extending RAG which grounds LLM outputs but struggles to integrate multi-document evidence.
- Existing GraphRAG benchmarks rely on short, curated passages, making tasks closer to lookup-and-stitch where a few pre-trimmed passages suffice via concatenation or light paraphrasing rather than true multi-document aggregation.
- Even recent longer-document or dedicated GraphRAG benchmarks (e.g., UltraDomain, HotpotQA, 2WikiMultiHopQA, MultiHop-RAG, Xiao et al. 2025, Xiang et al. 2025) assume cleaner boundaries and less heterogeneous sources than wild corpora.
- WildGraphBench samples Wikipedia articles across 12 top-level topics, using external references as retrieval corpus and citation-linked statements as ground-truth facts, yielding 1,100 questions (1,100+ stated in Introduction) in three complexity levels.
- Three question types span single-fact QA (precise retrieval), multi-fact QA (evidence aggregation), and section-level summarization (broad factual coverage).
- Figure 1 motivates Wikipedia references as wild evidence: concise citation-linked articles grounded in long, noisy, heterogeneous sources (news sites, blogs, PDFs, public reports), with source mix including news, magazines, PDFs, books, research centers, and government/university sites.
- Experiments across multiple baselines reveal GraphRAG pipelines help on multi-fact aggregation when evidence comes from a moderate number of sources, but the aggregation paradigm may overemphasize high-level statements at the expense of fine-grained details, weakening summarization performance.

## 2. [[wiki/02-benchmark-instances-and-question-types|Benchmark Instances and Question Types]]
**In one sentence:** WildGraphBench illustrates its three question types with Donald Trump Wikipedia examples and positions itself against prior RAG/GraphRAG methods and benchmarks before detailing its three-phase construction from 12 Wikipedia topics into 1,197 questions.
## Key points
- Figure 2 grounds three instance types in Donald Trump examples: birth-order single-fact (fourth child, ref [1]), Wharton B.S. in economics multi-reference single statement ([12][13]), and Family-section summary over multi-statements/references ([638]–[641]).
- Related work defines flat RAG as retriever (e.g., BM25) plus LLM reader that reduces hallucination versus direct generation, citing Lewis et al. 2021, Robertson and Zaragoza 2009, Chen et al. 2017, and Shuster et al. 2021.
- GraphRAG is surveyed as graph-over-chunks retrieval via graph operations: Microsoft GraphRAG community-detection hierarchies, LightRAG dual-level entity–relation graph with vector retrieval, Fast-GraphRAG lightweight indexing, HippoRAG2 PPR memory retrieval, and LinearRAG linear-complexity propagation ranking.
- Prior benchmarks (HotpotQA, 2WikiMultiHopQA, MultiHop-RAG, UltraDomain, GraphRAG-Bench, Xiang et al. 2025) leave a gap for a benchmark stressing long-context, noise robustness, and multi-document aggregation in wild unstructured web settings.
- Construction has three phases after data collection: Phase 1 citation-aware extraction into a Wikipedia gold corpus, Phase 2 single-fact / multi-fact / summary question design, Phase 3 statement-grounded accuracy and statement-level precision/recall/F1 (Figures 2–3).
- Data collection starts from 12 high-level Wikipedia topics, selects large-reference articles, fetches pages via jina.ai with archived-page fallback, and keeps raw text including boilerplate and noise to simulate wild retrieval.
- Gold units are triples T = (statement, ref_urls, ref_count) at leaf-section granularity after regex leaf-section splitting, LLM rewriting (footnote removal, coreference fixing), URL parsing, and dropping cited sentences with any missing referenced page.
- The dataset totals 1,197 questions — 667 single-fact, 191 multi-fact, 339 summary — with ref_count = 1 mapping to single-fact and leaf sections to summary questions, and single-fact prompts requiring multi-constraint, non-copied questions aligned to one gold statement.

## 3. [[wiki/03-construction-and-evaluation|Construction and Evaluation: Multi-Fact, Summary Questions and Metrics]]
**In one sentence:** WildGraphBench builds multi-fact questions only from triples with at least two jointly-required references, builds summary questions from deduplicated leaf-section statement sets, and scores QA by LLM-judged accuracy and summaries by statement-level precision/recall/F1, under which graph methods lead on multi-fact aggregation while flat NaiveRAG leads on single-fact and summary recall.
## Key points
- Multi-fact candidates require triple ref_count ≥ 2, plus an LLM-judge check that no single reference alone supports all key facts — only triples needing at least two references jointly are kept.
- Multi-fact and single-fact questions are generated by conditioning an LLM on article title, section path, and the target statement, requiring recovery of that statement.
- Summary questions operate at leaf-section level: all valid triples under a section are deduplicated into gold set S*, and the LLM question uses only title plus section path, never section text.
- Single-fact/multi-fact accuracy is binary per instance (1 correct / 0 otherwise) via an LLM judge testing factual equivalence to gold statement s* under the evidence, reported separately.
- Summary scoring extracts predicted statements Ŝ, matches them with binary Match(s, ŝ) for correct paraphrase, and computes statement-level recall, precision, and harmonic-mean F1.
- Experimental defaults are chunk size 1200 tokens with 100 overlap, top_k = 5 for single/multi-fact and top_k = 10 for summary, gpt-4o-mini for graph construction and answering, and gpt-5-mini as evaluation judge.
- On Table 2 overall, HippoRAG2 leads average accuracy (64.33) and single-fact (71.51), Microsoft GraphRAG(global) leads multi-fact (47.64), and NaiveRAG leads summary recall (13.54) and F1 (15.84).

## 4. [[wiki/04-experiments-and-graph-analysis|Experiments and Graph Analysis]]
**In one sentence:** LightRAG-built graphs show WildGraphBench has denser, hub-centric connectivity (max degree 967) than UltraDomain, HotpotQA and GraphRAG-Bench, human annotators reach high F1 (e.g., 15.30 on people) as an upper bound, HippoRAG2 summary F1 peaks at top-k 8, and the authors conclude graph retrieval helps multi-fact aggregation but summarization remains hard.
## Key points
- Table 4 (LightRAG pipeline): Ours has 2.4M tokens, 23940 nodes, 37246 degrees, and max degree 967, versus UltraDomain (15.1M, 33018, 35284, 195), HotpotQA (1.4M, 28282, 20762, 50), and GraphRAG-Bench (1.1M, 11150, 10638, 155).
- Figure 4 defines graph quality as fraction of isolated nodes (lower means better connectivity) and average degree (higher means denser links), with WildGraphBench showing denser connectivity.
- UltraDomain's curated chapter/section corpora make entity mentions more "local", producing more low-degree or isolated nodes.
- HotpotQA's short paragraph-level Wikipedia evidence concentrates on a small set of supporting paragraphs per question, yielding weaker global entity sharing and a sparser graph.
- GraphRAG-Bench sparsity comes from Novel narrative locality plus coreference-heavy writing and Medical guideline density with isolated documents and LLM extraction ambiguity on terms like drug names.
- Despite UltraDomain's much larger token budget (15.1M vs 2.4M), the Ours max-degree gap (967 vs 195) indicates hub entities repeatedly linked by many distinct pages in hub-and-spoke patterns that stress cross-document multi-source summarization and reasoning.
- Human annotators under the same evidence constraint prioritize comprehensive coverage, sometimes lowering precision but keeping overall F1 high (e.g., 15.30 F1 on people subset) as a strong upper-bound reference.
- HippoRAG2 ablation varying top-k from 2 to 12 on a domain subset shows an inverted-U F1 trend peaking at k = 8: too small (k < 5) limits recall, too large (k > 8) adds distractor noise that overwhelms the generator and degrades F1.

## 5. [[wiki/05-human-performance-ablation-and-conclusion|References, Dataset Statistics and Per-Domain Results (Culture–Human Activities)]]
**In one sentence:** This chunk lists the paper's Section 9 references and reports WildGraphBench per-domain question counts (Table 5, 1,197 total) plus per-method QA and summarization scores for the Culture, Geography, Health, History, and Human Activities domains (Tables 6–10).
## Key points
- The chunk contains 17 reference entries, from Chen et al. 2017 (Reading Wikipedia to answer open-domain questions) through Zhuang et al. 2025 (LinearRAG, arXiv:2510.10114), including Edge et al. 2025, Guo et al. 2025, Peng et al. 2024, Qian et al. 2025, and Zhang et al. 2025.
- WildGraphBench totals 1,197 questions: 667 single-fact, 191 multi-fact, and 339 summary (Table 5).
- The largest domains by total are Culture (155), People (154), Health (150), and Human activities (140); the smallest are Nature (28), Mathematics (33), and History (36).
- Multi-fact questions are highly uneven: Culture has 37, Technology 33, People 32, while Nature has 0, History 1, and Mathematics 1.
- In Geography QA average accuracy (Table 7), HippoRAG2 leads at 73.85% (85.37% single-fact, 54.17% multi-fact), ahead of NaiveRAG and LinearRAG (both 60.00%).
- In Health QA average accuracy (Table 8), HippoRAG2 leads at 62.10% (71.05% single-fact, 26.32% multi-fact), ahead of Microsoft GraphRAG (global) at 54.74% and LightRAG (hybrid) at 52.63%.
- In History (Table 9, only 1 multi-fact question), every method except BM25 scores 100.00% multi-fact accuracy, with HippoRAG2 highest average accuracy at 73.08% and LightRAG (hybrid) at 69.23%.
- Summary scores are low throughout: e.g., Culture F1 peaks at 10.62 (BM25) and 9.79 (NaiveRAG); Human Activities summary F1 peaks at 9.71 (Microsoft GraphRAG global); History summary F1 peaks at 5.45 (Microsoft GraphRAG global).

## 6. [[wiki/06-per-domain-results-and-appendix|Per-Domain Results and Appendix (Tables 11–17)]]
**In one sentence:** This chunk reports appendix per-domain Question Answering Summary tables (Tables 11–17: Mathematics, Nature, People, Philosophy, Religion, Society, Technology) with Ave. Acc., Single-fact Acc., Multi-fact Acc., Recall, Precision and F1 for eight methods, plus the Single-fact and Multi-fact question-generation prompts.
## Key points
- In Table 11 (Mathematics), LightRAG (hybrid) and LinearRAG jointly lead Ave. Acc. at 59.09, with 61.90 Single-fact Acc. and 0.00 Multi-fact Acc. for both.
- In Table 11 (Mathematics), only NaiveRAG (100.00) and Fast-GraphRAG (100.00) score above 0.00 on Multi-fact Acc.; BM25, HippoRAG2, Microsoft GraphRAG (local/global), LightRAG (hybrid) and LinearRAG all score 0.00.
- In Table 11 (Mathematics), LightRAG (hybrid) has the highest Recall at 40.91, LinearRAG the highest Precision at 33.63, and Fast-GraphRAG the highest F1 at 24.97.
- The chunk also contains Table 12 (Nature), Table 13 (People), Table 14 (Philosophy), Table 15 (Religion), Table 16 (Society) and Table 17 (Technology), each with the same six metrics across the same eight methods (e.g. Table 14 Philosophy leader LightRAG (hybrid) Ave. Acc. 71.16; Table 16 Society leader HippoRAG2 Ave. Acc. 68.97).
- The Single-fact generation prompt (Figure 6) instructs: write ONE natural-language question whose gold answer is exactly the given STATEMENT, with multiple constraints such that removing any constraint makes it under-specified or wrong, answerable solely from the statement and sentence, without copying any span of 4+ consecutive words and avoiding generic “What is X? / Who is Y? / When did X happen?” patterns, returning JSON ONLY as `{"question": "..."}`.
- The Multi-fact generation prompt (Figure 7) uses the same constraints and output format for questions requiring several citations together, with inputs ARTICLE TITLE, SECTION PATH, WIKI SENTENCE, CLEAN FACTUAL STATEMENT and REFERENCE URLS.

## 7. [[wiki/07-back-matter-and-project-links|Back Matter and Project Links: Appendix Prompt Templates (Figures 8–11)]]
**In one sentence:** This chunk preserves the appendix prompt templates for summary-question generation and for post-hoc filtering of summary, single-fact, and multi-fact questions (Figures 8–11, pp. 17–18).
## Key points
- Figure 8 defines the topic-centered summary-question generation prompt, which takes a topic path, optional body excerpt, and gold statements and returns JSON `{"question": "..."}` of 20–200 characters.
- The Figure 8 prompt requires one natural-language encyclopedic overview question anchored to the most specific (last 1–2 elements) topic in the path, using gold statements only as soft guidance.
- Figure 8 imposes strict constraints: no mention of Wikipedia/article/section/heading, no 4+ consecutive-word copies from gold statements, and no leaking of exact numbers, dates, long proper names, or verbatim event descriptions.
- Figure 9 defines the summary-question filtering prompt as post-hoc verification that references collectively support every key factual claim in each candidate gold statement, returning `{"items": ["idx": 1, "keep": true/false, "reason": "brief"], "summary": "brief"}` with strict keep=false when unsure.
- Figure 10 defines the single-fact question filtering prompt, which judges whether references holistically justify the Q/A pair and returns `{"supported": true/false, "reason": "brief"}` without explaining the reasoning process.
- Figure 11 defines the multi-fact question filtering prompt, which sets `all_needed = false` if any single reference alone supports all key factual claims (numbers, named entities, relationships, conditions), and `all_needed = true` only when at least two references must be combined.
- All three filtering prompts instruct the judge to use only the given references and ignore outside world knowledge.

## The argument in five moves
1. Existing GraphRAG benchmarks use short, curated passages that reduce evaluation to lookup-and-stitch, so wild long, noisy, heterogeneous web evidence remains under-tested.
2. WildGraphBench fills this by taking Wikipedia external references as the wild corpus and citation-linked statements as ground truth across 12 topics, yielding 1,197 questions in three tiers.
3. Construction enforces genuine difficulty: ref_count-gated single- vs multi-fact selection with a jointly-required two-reference LLM check, leaf-section deduplicated summary sets, and statement-grounded accuracy plus precision/recall/F1 judged by gpt-5-mini.
4. Results split by task: graph methods (HippoRAG2 on single-fact, Microsoft GraphRAG global on multi-fact) beat flat retrieval where aggregation across sources matters, while flat NaiveRAG/BM25 retain the lead on broad-coverage summary recall/F1 because graph bottlenecks limit breadth.
5. Graph-structure, human, and budget evidence confirm the diagnosis: WildGraphBench graphs are denser and hub-centric (max degree 967), humans prioritizing coverage remain a high-F1 upper bound, and retrieval budget shows an inverted-U peaking at top-k 8, leaving robust wild summarization open.
