---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: From RAG to Memory: Non-Parametric Continual Learning for Large Language Models

### Q1. What three memory abilities does Figure 1 use to frame continual learning, which benchmarks map to each, and what does HippoRAG 2 claim across them?

> [!tip]- Answer
> The three abilities are factual memory (NaturalQuestions, PopQA), sense-making over long discourse (NarrativeQA), and associativity over multi-hop links (MuSiQue, 2WikiMultihopQA, HotpotQA, LV-Eval). Sense-making means interpreting larger or uncertain contexts, while associativity means connecting disparate facts. HippoRAG 2 claims to surpass other methods on all three, including a 7% associativity gain over the strongest embedding model. See [[wiki/01-overview-from-rag-to-memory|From RAG to Memory: Non-Parametric Continual Learning]].

### Q2. What are the three continual-learning approaches for LLMs, and why does prior structure-augmented RAG fail outside its own target task?

> [!tip]- Answer
> The three approaches are continual fine-tuning (suffers catastrophic forgetting and costly updates), model editing (lightweight but highly localized), and RAG (non-parametric inference-time retrieval, the de facto production choice). All prior structure-augmented methods underperform the strongest dense retriever on all three benchmark types. HippoRAG drops most on discourse understanding from lack of query-based contextualization, while RAPTOR drops on simple and multi-hop QA from summarization noise in its corpus. See [[wiki/02-related-work-and-hipporag-foundations|Related Work and HippoRAG Foundations (PageRank / PPR)]].

### Q3. What are the three offline-indexing steps that build HippoRAG 2's open knowledge graph, and what nodes and edges result?

> [!tip]- Answer
> Step 1 uses an LLM with unconstrained OpenIE to extract triples per passage into a schema-less graph, where subjects and objects are phrases and the link is a relation edge. Step 2 adds synonym edges between phrase pairs whose embedding similarity exceeds a threshold, linking synonyms across passages for old-new knowledge integration. Step 3 adds passage nodes with "contains" context edges to their phrases, so the final graph holds conceptual (phrase) plus contextual (passage) information. See [[wiki/03-offline-indexing-openie-graph|Offline Indexing: OpenIE Graph with Phrase and Passage Nodes]].

### Q4. How does HippoRAG 2 link a query to the graph, filter candidates with recognition memory, and seed PPR for passage ranking?

> [!tip]- Answer
> It replaces concept-centric NER-to-node linking with query-to-triple by default, matching the whole query to triples with text embeddings because triples preserve contextual relations; NER-to-node and query-to-node are the evaluated alternatives. Recognition memory then retrieves top-k triples T and uses an LLM to filter them to T′ ⊆ T, with prompts in Appendix A. Up to 5 phrase nodes ranked by average filtered-triple score plus all passage nodes become seeds, with reset probabilities from ranking scores for phrases and weighted embedding similarity for passages, then PPR ranks passages; empty T′ falls back to direct dense retrieval. See [[wiki/04-online-retrieval-triple-filtering|Online Retrieval: Triple Linking, Recognition Filtering, and PPR]].

### Q5. Which datasets, sample sizes, and metrics evaluate factual memory, associativity, and sense-making, and what is the fixed implementation stack?

> [!tip]- Answer
> Simple QA uses 1,000 queries each from NQ and PopQA (December 2021 Wikipedia dump), with PopQA testing rarer entities; multi-hop QA uses 1,000 each from MuSiQue, 2WikiMultihopQA, and HotpotQA plus all 124 LV-Eval hotpotwikiqa-mixup queries with leakage-reducing replacements and segmented long contexts. Discourse understanding uses only NarrativeQA with 10 full novels and 293 queries. Retrieval is scored by passage recall@5 and QA by token F1, using Llama-3.3-70B-Instruct for extraction and filtering, NV-Embed-v2 for retrieval, DSPy MIPROv2-tuned filtering over top-5 triples, and QA over top-5 passages. See [[wiki/05-datasets-and-experimental-setup|Datasets and Experimental Setup]].

### Q6. What are HippoRAG 2's headline QA and retrieval gains over NV-Embed-v2 with Llama-3.3-70B-Instruct as reader?

> [!tip]- Answer
> HippoRAG 2 achieves the highest average QA F1, beating NV-Embed-v2 (7B) by 9.5% F1 on 2Wiki and 3.1% on LV-Eval, while NV-Embed-v2 itself beats GTR (T5-base) by 6.6% on average. Reproducing HippoRAG with the same LLM and retriever adds only +1.3% F1 over the original and tops PopQA recall but lags elsewhere. In retrieval HippoRAG 2 tops most datasets with +5.0% Recall@5 on MuSiQue and +13.9% on 2Wiki over NV-Embed-v2. See [[wiki/06-qa-and-retrieval-results|QA and Retrieval Results]].

### Q7. What do the dense-retriever robustness test, the continual-learning curves, and the two qualitative examples show, and what future work is proposed?

> [!tip]- Answer
> On a MuSiQue subset HippoRAG 2 beats direct dense retrieval for every retriever (GTE-Qwen2-7B 63.6→68.8, GritLM-7B 66.0→71.6, NV-Embed-v2 69.7→74.7 recall@5). Figure 3 shows consistent gains as knowledge grows on both NQ (solid lines stay strong) and MuSiQue (dotted lines degrade similarly for both methods), motivating varied-complexity continual-learning benchmarks. Qualitatively it jumps directly to "Thrissur" for I. P. Paul and to "Montebello" for Erik Hort where dense retrieval stalls on the query entity; future work targets episodic memory for long conversations. See [[wiki/07-ablations-and-continual-learning|Dense-Retriever Robustness, Qualitative Analysis, and Conclusion]].

### Q8. Which works does the A–M bibliography slice cite for sparse coding, GraphRAG, LightRAG, and HippoRAG?

> [!tip]- Answer
> Beyeler et al. (2019) is cited for neural correlates of sparse coding and dimensionality reduction in PLoS Comput Biol, and Chen et al. (2023) for interactive reading beyond context limits as arXiv 2310.05029. Edge et al. (2024) GraphRAG is arXiv 2404.16130 and Guo et al. (2024) LightRAG is arXiv 2410.05779. Gutiérrez et al. (2024) HippoRAG is the NeurIPS 2024 neurobiologically inspired long-term memory paper. See [[wiki/08-references-a-m|References A–M: Llama 3, Memory, Editing, and Graph-Enhanced RAG]].

### Q9. Which continual-learning, embedding, and foundational retrieval works appear in the N–Z bibliography slice?

> [!tip]- Answer
> The slice lists Li et al. (2024) Tic-LM as a multi-year continual-pretraining benchmark, Liska et al. (2022) StreamingQA for adaptation to new knowledge over time, and Mallen et al. (2023) on parametric versus non-parametric memory. Embedding and retrieval entries include Lee et al. (2025) NV-embed at ICLR 2025, Ni et al. (2022) large dual encoders, Lü (2024) BM25S, and Robertson & Walker on the 2-Poisson probabilistic retrieval model. Infrastructure cites Kwon et al. (2023) PagedAttention and Paszke et al. (2019) PyTorch. See [[wiki/09-references-n-z-proceedings|References N–Z: Proceedings, QA Datasets and Continual-Learning Works]].

### Q10. What appendices are listed in the roadmap, what does the triple-filter prompt require, and what are the Appendix C and E headline findings?

> [!tip]- Answer
> The roadmap lists Appendix A prompts, B pipeline example, C detailed results, D graph statistics, E error analysis, F cost and efficiency, and G implementation and hyperparameters. The triple-filter prompt selects up to 4 relevant candidate facts as JSON `{"fact": [["s1","p1","o1"], ...]}` or `{"fact": []}` without generating new facts. Appendix C reports HippoRAG 2 leading on MuSiQue, 2Wiki, NarrativeQA, and low-leakage LV-Eval with GPT-4o-mini, with recall@2 trends matching recall@5. See [[wiki/10-references-sigir-and-retrieval-methods|References Tail and Appendices A–E: Prompts, Pipeline, and Extended Results]].

### Q11. How does triple filtering work in the Gloria, Old Guard, and Aulad examples, and what does the Erik Hort pipeline return?

> [!tip]- Answer
> Filtering keeps only the director or composer link plus the film-type triple, e.g. ("gloria","written and directed by","john cassavetes") with ("a new life","directed by","alan alda"), and ("aulad","has music composed by","chitragupta shrivastava") with its Hindi-drama type. For "What county is Erik Hort's birthplace a part of?" it keeps only ("Erik Hort","born in","Montebello") and ("Erik Hort","born in","New York"), seeding ("Montebello",1.0), ("Erik Hort",0.995), ("New York",0.989). Top passages are Erik Hort, then Montebello, New York (Ramapo, Rockland County), which supplies the answer. See [[wiki/11-appendix-worked-multihop-example|Appendix Worked Multi-hop Example]].

### Q12. What are HippoRAG 2's extended QA scores, KG scale, PPR initialization, cost, and tuned hyperparameters?

> [!tip]- Answer
> In the extended table HippoRAG 2 with Llama-3.3-70B-Instruct averages 61.1/78.2 ahead of NV-Embed-v2 at 58.9/73.4, scoring 56.1/74.7 on MuSiQue, 76.2/90.4 on 2Wiki, and 83.5/96.3 on HotpotQA. Graphs are synonym-edge dominated (e.g. MuSiQue Llama: 1,125,951 synonym edges of 1,399,367 total, 96,944 nodes), with GPT-4o-mini extracting more phrase nodes per corpus. PPR keeps at most 5 phrase seeds by average filtered-triple score plus all passage seeds, weights passage reset scores by the Section 6.2 factor, ranks by PageRank via python-igraph, and skips search on empty triples; tuned values are synonym threshold 0.8, PPR damping 0.5, temperature 0.0. See [[wiki/12-appendix-kg-stats-and-extra-results|Appendix: KG Stats and Extra Results]].

### Q13. How are dense retrievers, BM25, GraphRAG, and LightRAG implemented and configured for fair comparison?

> [!tip]- Answer
> Dense retrievers use PyTorch and HuggingFace, BM25 uses BM25s, and GraphRAG and LightRAG keep default hyperparameters and prompts. The same HippoRAG-derived QA prompt rephrases GraphRAG and LightRAG outputs for consistent evaluation. QA tuning uses the same 100 MuSiQue samples as Appendix G.1, with Table 14 fixing both baselines to Local mode, Short-phrase response, top-60 phrases, 1,200-token chunks, and 100-token overlap. See [[wiki/13-appendix-implementation-details|Appendix Implementation Details: Comparison Methods and Hyperparameters (G.2)]].

### Q14. For a production assistant that must absorb weekly documents and answer both factual and multi-hop questions, would you adopt HippoRAG 2 over pure NV-Embed-v2 or GraphRAG/LightRAG, and what caveat matters most?

> [!tip]- Answer
> Adopt HippoRAG 2 because it is the only tested method that improves over strong NV-Embed-v2 on factual, sense-making, and associative tasks while updating incrementally via graph insertion, avoiding GraphRAG and LightRAG's heavy summarization and corpus-expansion costs. The main caveat is operational overhead: indexing and per-query cost and memory exceed pure dense retrieval, and Appendix E shows triple filtering plus graph search remain the dominant errors, so pilot on associative queries and monitor filter precision. See [[wiki/07-ablations-and-continual-learning|Dense-Retriever Robustness, Qualitative Analysis, and Conclusion]].
