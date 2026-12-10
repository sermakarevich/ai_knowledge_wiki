> [[index|Wiki]] | [[summary|Summary]]

# Doc2Query++: Topic-Coverage based Document Expansion and its Application to Dense Retrieval via Dual-Index Fusion — Digest

## 1. [[wiki/01-doc2query-plusplus-overview|Doc2Query++ Overview: Topic-Coverage Document Expansion]]

**In one sentence:** Doc2Query++ tackles uncontrolled, redundant and poorly generalizing document expansion by inferring latent document topics with unsupervised topic modeling, guiding LLM query generation with a hybrid keyword set for full topic coverage, and isolating text/query signals via Dual-Index Fusion to avoid dense-retrieval noise.

- Central problem is vocabulary mismatch — user terms differ from relevant-document terms — reducing recall in open-domain settings [20, 53].
- Query expansion enriches user queries (flexible, no re-indexing required [38]) while document expansion (DE) augments documents before indexing, leveraging full-document context for more semantically grounded, stable gains [2, 12, 25].
- Doc2Query [38] trains a sequence-to-sequence model on in-domain data (e.g., MS MARCO) to generate synthetic queries per document for indexing, outperforming RM3 in sparse retrieval; Doc2Query−− [21] filters low-relevance queries to reduce noise and index size.
- Prior neural DE has three stated limitations: (1) uncontrolled generation producing hallucinated, redundant, low-diversity queries with incomplete topic coverage; (2) poor generalization from in-domain training to out-of-domain benchmarks like BEIR [34, 48]; (3) direct query appending injects semantic noise that degrades dense retrieval as stronger encoders become sensitive to distortions [51].
- Prompt-based LLM query generation [8, 14, 28, 45] offers cross-domain capability [7, 44] but still suffers uncontrolled output with redundancy and omitted facets [29]; CCQGen [29] adds concept coverage via a predefined academic taxonomy but is limited to domains where such structures exist.
- Doc2Query++ replaces fixed taxonomies with unsupervised topic modeling via BERTopic [24] to infer latent document topics domain-agnostically, then builds a hybrid keyword set merging topic-derived terms (semantic novelty) with document-specific phrases (grounding).
- The LLM is prompted to generate multiple queries in a single pass that collectively span all topics while incorporating the keywords to ensure coverage and reduce redundancy; a Dual-Index Fusion strategy isolates text and query signals to prevent appending noise in dense retrieval.
- Claimed result in the abstract: significantly outperforms state-of-the-art baselines with substantial gains in MAP, nDCG@10 and Recall@100 across diverse datasets on both sparse and dense retrieval (no per-dataset numbers in this chunk).

## 2. [[wiki/02-topic-coverage-example|Motivating Example: Topic Coverage on UK Student Loan Document]]

**In one sentence:** A UK student-loan / debt-strategy document (Topic1: UK Student Loan, Topic2: Debt & Investment Strategy, Topic3: Asset Disposal) shows Doc2Query and Doc2Query−− generate redundant student-loan-only queries while Doc2Query++ generates topic-covering queries plus Dual-Index Fusion to make expansion help dense retrieval.

- The example document has three topics — Topic1: UK Student Loan, Topic2: Debt & Investment Strategy, Topic3: Asset Disposal — anchored by verbatim rules such as inflation-bound loans, repayment only over £15k salary, and no repayment if job is lost.
- Doc2Query generates 3 narrow queries (e.g., "can you pay out student loan with a job?", "can you borrow from student loan?", "do you have to pay student loan back?") that repeat the dominant student-loan theme.
- Doc2Query−− generates 3 similarly narrow queries (e.g., "can i pay my student loan if i lose my job?", "do student loan have to be paid back if you lose your job?") with filtering but still no coverage of debt/investment facets.
- Doc2Query++ generates 3 broader queries covering underrepresented facets: income-based repayment for earners over £15,000/year, dividend payments vs debt repayment with fluctuating income, and when to sell underperforming (>10% loss) shares to pay debts.
- The chunk states Doc2Query++ uses diverse, relevant keywords to minimize lexical overlap and explicitly cover underrepresented facets such as "Debt & Investment Strategy".
- For dense retrieval, the chunk states naive appending harms precision, so Doc2Query++ uses Dual-Index Fusion: separate indices for original-document embeddings and generated-query embeddings, fused at inference with tunable weighting.
- The chunk claims extensive BEIR-subset experiments show Doc2Query++ outperforms baselines in MAP, nDCG@10 and Recall@100 in both sparse and dense settings.

## 3. [[wiki/03-related-work-query-generation|Related Work: Query Generation for Document Expansion]]

**In one sentence:** Early prompt-based methods (InPars, Promptagator, pairwise hard-negatives) improved unsupervised query synthesis but still fail to cover a document's distinct concepts, and CCQGen's fixed academic taxonomy fix does not transfer across domains, motivating Doc2Query++'s unsupervised topic-modeling plus four-stage pipeline for comprehensive topic coverage and balanced term augmentation.

- InPars [5] prompts models with documents to create relevant queries for unsupervised IR datasets.
- Promptagator [14] uses few-shot learning with document-query examples to shape output styles.
- The pairwise approach [8] generates relevant queries followed by less-relevant "hard negatives" to boost retriever training.
- Despite these advancements, existing prompting "struggles to ensure comprehensive coverage of a document's distinct concepts."
- CCQGen [29] integrates a control mechanism with a pre-defined academic topic taxonomy to guide broader and more diverse concept coverage in scientific contexts.
- CCQGen's fixed taxonomy "restricts cross-domain applicability, requiring curation for new fields."
- Doc2Query++ answers with two objectives — (1) Comprehensive Topic Coverage and (2) Balanced Term Augmentation — implemented in a structured four-stage pipeline plus Dual-Index Fusion for dense retrieval.

## 4. [[wiki/04-topic-modeling-keyword-selection|Topic Modeling and Keyword Selection]]

**In one sentence:** Doc2Query++ infers sentence-level topics with BERTopic, refines topic words with c-TF-IDF, and fuses topic-level keywords with KeyBERT document-level keywords via LLM selection to guide query generation.

- The framework infers latent topics via BERTopic and uses BERTopic's default settings (M = 10, L = 3), reported to yield robust and coherent results.
- Figure 1 shows the pipeline: infer latent topics, extract topic- and document-level keywords, guide LLM-based query generation, append queries for sparse retrieval, and fuse through Dual-Index Fusion for dense retrieval.
- Directly using the top-10 c-TF-IDF keywords from each document's inferred topic set introduced substantial noise because corpus-level cluster keywords were often irrelevant to individual documents.
- The chunk's failure example: a document on simple moving-average crossover strategies for equity trading grouped under a crypto-focused topic yields extraneous keywords such as "blockchain", "bitcoin", "mining", and "smart contract", steering the LLM away from moving averages and stock markets.
- To complement topic-level keywords, documents are encoded with KeyBERT (SBERT representations); candidate n-grams (n = 1–3) are ranked by cosine similarity to the document embedding to produce top-20 n-grams per document, diversified with Maximal Marginal Relevance (MMR, λ = 0.7).
- Topic-level keywords provide "new-term" signals for broader thematic novelty while document-level keywords emphasize salient in-text n-grams, unified as K_d = K_d^topic ∪ K_d^doc, then reduced by an LLM to a final subset \hat{K}_d ⊂ K_d with |\hat{K}_d| = 10 chosen to best align with the document's core theme.
- Section 4.2.3 is cited as an ablation verifying that topic-only, document-only, and hybrid keyword sources each contribute uniquely and that LLM-guided fusion outperforms either source in isolation.

## 5. [[wiki/05-query-generation-dual-index-fusion|Query Generation Batching and Dual-Index Fusion for Sparse and Dense Retrieval]]

**In one sentence:** Doc2Query++ generates queries in batches of 3 until reaching M for full topic coverage without post-filtering, and fuses sparse expansion (BM25 over appended text) with a Dual-Index dense strategy that scores text and expanded-query indices separately and combines them as S(d) = (1−α)St(d) + αSq(d).

- Queries are generated in batches of size b = 3 until reaching M to balance generation efficiency with coverage control.
- Single-query generation often leads to incomplete coverage by overlooking remaining topics, while the multi-query approach consistently spans all facets.
- For sparse retrieval, each document's generated queries are concatenated to its original text, the inverted index is rebuilt over this expanded corpus (e.g., BM25), and retrieval proceeds as usual.
- Naive appending of expansions degrades dense retrieval effectiveness due to semantic noise injected by expanded queries weakening the original document embedding.
- Dual-Index Fusion decouples signals into text index It of document embeddings vd and query index Iq of query embeddings ud,i, each linked back to source document d.
- Query-side relevance is max-pooled: Sq(d) = max_{j in Qd} Sq(d,j) if Qd is non-empty, else 0, where Qd are top-nq retrieved queries originating from d.
- Final score is S(d) = (1−α)St(d) + αSq(d) with α in [0,1]; α = 0 recovers pure text-based dense retrieval and α = 1 relies solely on query-derived signals.
- Experiments use 5 BEIR subsets (NFCorpus, SCIDOCS, FiQA-2018, ArguAna, SciFact) with BM25 (k1 = 0.9, b = 0.4 via PyTerrier) and Contriever dense encoder, evaluated on nDCG@10, Recall@100, and MAP.

## 6. [[wiki/06-experimental-setup|Experimental Setup: BEIR Datasets, BM25/Contriever Config, Metrics and Baselines]]

**In one sentence:** The experiments use the facebook/contriever-msmarco checkpoint with FAISS inner-product search and Dual-Index Fusion (α = 0.5, n_t = 300, n_q = 1000), compare Doc2Query++ against Doc2Query, Doc2Query--, and zero/few-shot LLM baselines each generating 30 queries per document with LLaMA-3.1-8B-Instruct, and implement topic modeling with BERTopic plus KeyBERT using domain-specific SBERT encoders on three NVIDIA RTX A5000 GPUs.

- Dense retrieval uses the `facebook/contriever-msmarco` checkpoint with embeddings indexed in FAISS for inner-product search.
- Dual-Index Fusion to mitigate query-concatenation noise uses α = 0.5, n_t = 300 and n_q = 1000.
- All document-expansion methods generate 30 queries per document for fair comparison.
- LLM-based methods including Doc2Query++ use LLaMA-3.1-8B-Instruct with temperature 0.8, generating 3 queries per prompt until 30 are reached.
- Doc2Query baseline replicates Nogueira and Lin with T5-base and top-k sampling (k = 10); Doc2Query-- generates an initial pool of 100 via Doc2Query then retains the top 30% (~30) by ELECTRA cross-encoder scores.
- Few-shot LLM baseline supplies 6 query-document example pairs in the prompt, inspired by Promptagator; Doc2Query++ samples 6 held-out examples per dataset for few-shot prompting.
- Implementation runs on three NVIDIA RTX A5000 GPUs with vLLM hosting LLaMA-3.1-8B-Instruct for topic representation fine-tuning, keyword selection, and query generation; BERTopic uses default settings and KeyBERT uses defaults except `use_mmr=true`.
- Domain-specific SBERT encoders are BioBERT for NFCorpus, SPECTER for SCIDOCS, all-mpnet-v2 for Scifact and Arguana, and Fin-MPNET for FiQA-2018.

## 7. [[wiki/07-ablation-results|Ablation Results: Keyword and Topic Guidance]]

**In one sentence:** Incremental ablations show monotonic sparse-retrieval gains from Few-shot (F) to F+Keyword guidance (F+K) to full Doc2Query++ (F+K with Topic Coverage Guidance), topic recall correlates positively with dense-retrieval gains but weakly/negatively with sparse gains, and LLM-synthesized hybrid keywords beat KeyBERT-only and Topic-only selections on average.

- Three incremental sparse-retrieval configurations are evaluated: (1) Few-shot Prompting (F) with no external constraints, (2) F+Keyword Guidance (F+K) adding extracted document keywords, and (3) full Doc2Query++ extending F+K with BERTopic-derived Topic Coverage Guidance.
- Table 3 shows consistent monotonic improvement F to F+K to Doc2Query++ on all five datasets, e.g. FiQA-2018 N@10 0.2789 to 0.2854 to 0.2972 and R@100 0.5869 to 0.5888 to 0.6197; SCIDOCS N@10 0.1406 to 0.1461 to 0.1568 and R@100 0.3323 to 0.3664 to 0.3749.
- Topic recall is defined as `|Assigned Topics ∩ Gold Topics| / |Gold Topics|`, where each generated query is embedded, compared by cosine similarity to BERTopic topic centroids, and hard-assigned to its nearest centroids.
- Figure 2 analysis finds topic recall correlates strongly and positively with dense-retrieval performance gains (nDCG@10 and Recall@100 over the backbone) because novel terms integrate via vector averaging in models like Contriever, while in sparse retrieval correlations weaken or turn negative.
- The sparse shortfall is attributed to BM25's term-frequency weighting amplifying mismatches from coverage-induced novel vocabulary, diluting original document signals in the inverted index and favoring exact overlaps over broad expansions.
- Table 4 compares keyword sources appended as top-10 keywords before indexing: LLM-based synthesis of KeyBERT plus BERTopic c-TF-IDF topic keywords yields the highest averages, nDCG@10 0.35314 and Recall@100 0.61066, versus KeyBERT averages 0.35042 / 0.6028 and Topic averages 0.3448 / 0.605.
- KeyBERT generally outperforms Topic in nDCG@10 (precision) while Topic outperforms KeyBERT in Recall@100 on 4 out of 5 datasets, confirming a Precision vs. Recall trade-off that the LLM hybrid selection synthesizes.

## 8. [[wiki/08-retrieval-performance-figure|Figure 3: Retrieval Performance (nDCG@10 and Recall@100) — Query Quantity vs Topic Coverage]]

**In one sentence:** On FiQA-2018, Doc2Query performance peaks around 100 generated queries then degrades, while Doc2Query++ with only 30 coverage-aware queries outperforms Doc2Query at its optimum, showing effectiveness depends on topical breadth not quantity.

- Experiment scales Doc2Query-generated queries per document from 0 up to 600 (e.g., 30, 50, 100, 200, etc.) on FiQA-2018 under sparse retrieval.
- Both nDCG@10 and Recall@100 increase with more queries, peaking at around 100 queries, then drop significantly beyond that point.
- Beyond the peak, excessive queries introduce redundancy or noise rather than improving coverage, revealing a saturation point.
- Doc2Query++ uses only 30 queries per document yet beats Doc2Query at its optimal point: nDCG@10 0.2972 vs. 0.2902 and Recall@100 0.6197 vs. 0.5981.
- Dual-Index Fusion consistently outperforms the Append strategy across all evaluated QG methods, datasets, and metrics (Table 5).
- Naively appending generated queries degrades strong dense bi-encoders by integrating excessive semantic noise into document embeddings, while Dual-Index Fusion preserves original text and generated queries independently before score aggregation.
- Fusion weight α acts as a precision–recall tuner: nDCG@10 peaks at α ≈ 0.3–0.5 for FiQA and α ≈ 0.5–0.6 for SCIDOCS, recall rises with α, but all methods drop at α = 1.0.

## 9. [[wiki/09-discussion-conclusion|Discussion and Conclusion: Adaptive and Interpretable Generation Framework]]

**In one sentence:** This chunk contains only a concluding-phrase fragment and bibliography entries, with no discussion results or future-work claims intact.

- The chunk's only substantive claim fragment is that the work pushes toward a generation framework that is effective, adaptive, and interpretable across retrieval paradigms.
- The chunk provides no methods, datasets, metrics, or numerical results to support that fragment.
- The chunk provides no comparison of Doc2Query variants or retrieval paradigms beyond the single fragment.
- The remainder of the chunk is a References list spanning entries [1] through [47] as extracted.
- The visible reference entries cover document expansion, query generation, topic modeling, and retrieval topics, but the chunk body does not connect them to any conclusion.
- Because the discussion/conclusion text is missing, no takeaways or future-work items can be quoted from this chunk.

## 10. [[wiki/10-references|References [48]–[53] and Appendix Prompts]]

**In one sentence:** This chunk preserves bibliography entries [48]–[53] together with garbled figure-axis fragments and the Appendix A.1–A.2 prompt templates for topic-name refinement and keyword selection.

- Entry [48] is Nandan Thakur, Nils Reimers, Andreas Rücklé, Abhishek Srivastava, and Iryna Gurevych (2021), BEIR benchmark for zero-shot evaluation of information retrieval models, arXiv:2104.08663.
- Entry [49] is Henning Wachsmuth, Shahbaz Syed, and Benno Stein (2018), retrieval of the best counterargument without prior topic knowledge, ACL 2018 Volume 1: Long Papers, pages 241–251.
- Entry [50] is David Wadden, Shanchuan Lin, Kyle Lo, Lucy Lu Wang, Madeleine van Zuylen, Arman Cohan, and Hannaneh Hajishirzi (2020), fact-or-fiction scientific-claim verification, arXiv:2004.14974.
- Entry [51] is Orion Weller, Kyle Lo, David Wadden, Dawn Lawrie, Benjamin Van Durme, Arman Cohan, and Luca Soldaini (2023), study of when generative query and document expansions fail, arXiv:2309.08541.
- Entry [52] is THW Westerveld, Wessel Kraaij, and Djoerd Hiemstra (2002), retrieving web pages using content, links, urls and anchors, TREC-10 2001, NIST, pages 663–672.
- Entry [53] is Le Zhao and Jamie Callan (2010), term necessity prediction, Proceedings of the 19th ACM international conference on Information and knowledge management, pages 259–268.
- Appendix A.1 specifies a few-shot template for natural-language topic-name generation that takes sample texts plus keywords and requires exactly one output line starting with `topic: ` followed only by the concise label.

## 11. [[wiki/11-appendix-figures|Appendix Figures: Fusion Weight and Full Prompts]]

**In one sentence:** This chunk shows Figure 4 on fusion-weight effects across expansion methods plus the full Doc2Query++ prompts for keyword selection and topic-coverage multi-query generation with a worked example.

- Figure 4 plots retrieval performance against fusion weight α (0.0–1.0) for the expanded-queries index across document expansion methods.
- Compared curves in the figure include Doc2Query, Doc2Query-- zero-shot, Doc2Query-- few-shot, Doc2Query++ (ours), and Text Only (α=0.0).
- Panel (b) of Figure 4 covers FiQA-2018; the x-axis is labeled "(fusion weight for expanded queries index)".
- Appendix A provides full prompts for query generation, including topic name refinement (Section 3.1.2), keyword selection (Section 3.2), and topic-coverage multi-query generation (Section 3.3).
- The keyword-selection prompt instructs the model to select up to [final keyword num] keywords from only the candidate set of topic-level + document-level keywords, excluding broad or less relevant ones.
- The topic-coverage multi-query generation prompt asks for 3 queries per passage that collectively cover the given topics using the given keywords, with Passage, Topics, and Keywords as inputs.
- The worked few-shot Example 1 uses an index-fund investing passage with Topics "Index-fund investing, Dollar-cost averaging, Investment horizon planning" and 3 generated queries on dollar-cost averaging, transition timing, and long-term vs panic selling.
- Few-shot examples for topic refinement and topic-coverage multi-query generation are hosted at https://anonymous.4open.science/r/doc2queryPlusPlus-41BB/.

## The argument in five moves

1. Vocabulary-mismatch motivates document expansion, but prior Doc2Query variants and prompt-based LLM generation remain uncontrolled, redundant, poorly generalizing, and harmful to dense retrieval when appended naively.
2. A UK student-loan example makes the failure concrete — dominant-theme repetition missing debt/investment facets — and previews the fix: coverage-aware queries plus Dual-Index Fusion separating text and query signals.
3. The framework answers with unsupervised BERTopic sentence-level topics plus hybrid keywords (topic-novelty K_d^topic fused with document-grounded KeyBERT K_d^doc, LLM-filtered to 10) to steer single-pass batched (b=3) multi-query generation for comprehensive coverage and balanced augmentation.
4. Retrieval is split by paradigm: sparse appends queries for BM25, dense uses Dual-Index Fusion S(d)=(1−α)St(d)+αSq(d) with max-pooled query scores to isolate noise, evaluated on five BEIR subsets with Contriever/FAISS against T5, filtered, and zero/few-shot LLM baselines at 30 queries per document.
5. Ablations and scaling validate design: stepwise F→F+K→full gains, hybrid keywords best on average with precision/recall trade-off, topic recall driving dense gains, 30 coverage-aware queries beating 100+ naive queries, and Dual-Index Fusion with α≈0.3–0.6 restoring dense gains toward an effective, adaptive, interpretable framework.
