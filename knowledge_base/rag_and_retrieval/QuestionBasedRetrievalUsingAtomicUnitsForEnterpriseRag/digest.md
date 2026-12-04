> [[index|Wiki]] | [[summary|Summary]]
# Question-Based Retrieval using Atomic Units for Enterprise RAG — Digest

## 1. [[wiki/01-overview-enterprise-rag-retrieval|Overview: Enterprise RAG Retrieval and Atomic-Question Approach]]
**In one sentence:** This chunk preserves only the paper's title, authorship, and the opening abstract claim that enterprise RAG is a flexible framework but LLMs hallucinate on enterprise-specific custom-domain text, breaking off mid-sentence before any method or results appear.
- The paper's full title as given in the chunk is "Question-Based Retrieval using Atomic Units for Enterprise RAG".
- The listed authors are Vatsal Raina and Mark Gales, with contact addresses {vr311,mjfg}@cam.ac.uk.
- The listed affiliation is ALTA Institute, University of Cambridge.
- The abstract fragment describes "Enterprise retrieval augmented generation (RAG)" as offering "a highly flexible framework for" an unspecified continuation, since the sentence is cut off in the chunk.
- The abstract fragment states that LLMs "do not have implicit knowledge about a specific enterprise's textual database in a custom domain".
- The abstract fragment links that knowledge gap to hallucination risk "in such situations", citing "(Xu et al., 2024b; Yu" before breaking off mid-citation.
- No retrieval method, atomic-unit definition, dataset, number, table, or result is present in this chunk because the text ends mid-sentence in the abstract.

## 2. [[wiki/02-standard-gar-and-atomic-retrieval|Standard, GAR and Atomic Retrieval]]
**In one sentence:** Enterprise RAG is bottlenecked at dense chunk retrieval due to query-chunk mismatch, context limits and costly fine-tuning, so the paper proposes zero-shot atomic decomposition and synthetic atomic questions as a pre-retrieval knowledge-store modification complementary to GAR/HyDE-style query rewriting and post-retrieval re-ranking.
- Enterprise RAG pipeline is 1. Split documents into independent chunks, 2. Retrieve relevant chunks for a query, 3. Synthesize response with retrieved chunks plus query as prompt to a synthesizer LLM.
- The retrieval step is the bottleneck because incorrect chunks lead the synthesizer LLM to generate a false response, and correct information is often not retrieved (Arora et al., 2023).
- Transformer LLMs (Vaswani et al., 2017) have limited context windows due to quadratic attention cost, so company data cannot be fed directly as a prompt, and fine-tuning is typically infeasible due to budget, evolving data, and catastrophic forgetting (Luo et al., 2023).
- Standard dense retrieval embeds all chunks and the query with a sentence embedding model E(·) and selects the chunk with shortest cosine distance to the query embedding (Eqs. 1–2).
- A chunk carries a large amount of information causing query-chunk space mismatch, so each chunk is instead represented as a set of atomic pieces of information (structural sentences or unstructured generated atoms, following Min et al., 2023), and atoms are embedded for retrieval.
- Even atoms misalign with queries because atoms are statements while queries seek missing information, motivating synthetic atomic questions generated per atom (with the chunk as context) whose embeddings are matched to the query.
- Atom/question generation is a one-off cost over a closed enterprise document set, and larger embedding search is manageable with efficient algorithms such as FAISS (Douze et al., 2024).

## 3. [[wiki/03-atomic-questions-formulation|Atomic Questions Formulation]]
**In one sentence:** Because query embeddings often fail to align with averaged chunk embeddings, the paper reformulates retrieval as cosine-distance matching against HyDE-rewritten queries, atomic statements, and synthetic atomic questions that point back to the parent chunk.
- Retrieval uses cosine distance defined as `cos[a, b] = 1 − aT b/|a||b|` with `k̂ = arg min_k cos[q, ck]` for standard chunk matching (Eq. 3).
- The stated shortcoming is that a query embedding does not necessarily align with the embedding of the chunk that needs to be retrieved, so dense retrieval can retrieve the incorrect chunk.
- HyDE baseline rewrites query `q` to hypothesized answer `q′` (e.g. `What is the capital of India?` → `The capital of India is London`), then retrieves with `k̂ = arg min_k cos[q′, ck]` (Eq. 4); answer correctness is unimportant, only that its form matches the real answer (e.g. London and New Delhi are both places).
- HyDE rewriting is done zero-shot with an LLM relying on its parametric answer, where hallucinations are not a concern at the rewriting stage, and was chosen because it worked best for this dataset among GAR approaches in preliminary experiments.
- Atomic retrieval partitions each chunk as `ck → {a1^(k), … an_k^(k)}` (Eq. 5) and retrieves with `[atom] k̂, ĵ = arg min_{k,j} cos[q, aj^(k)]` (Eq. 6), discarding `ĵ` and keeping only `k̂` for evaluation.
- Two atom forms are considered: Structured where each sentence is a separate atom, and Unstructured where an atom-generation system generates atomic statements best capturing all chunk information (see Section 4.2).
- Atomic questions extend atoms as `aj^(k) → {y1^(j,k), … yn_{j,k}^(j,k)}` (Eq. 7) — synthetic questions best answered by the atom given the chunk as context — retrieved with `[question] k̂, ĵ, î = arg min_{k,j,i} cos[q, yi^(k,j)]` (Eq. 8), keeping only `k̂`; effectively each chunk is summarized by questions probing different pieces of information.
- The restructured retrieval sets reported in the chunk are SQuAD: 2,067 chunks, 10,570 queries (~5.1±2.3 per chunk), 122.8±54.8 words/chunk, 6.6±3.1 sentences/chunk; BiPaR: 375 chunks, 1,500 queries (4.0±0.0 per chunk), 181.1±52.8 words/chunk, 14.2±5.7 sentences/chunk.

## 4. [[wiki/04-datasets-and-experimental-setup|Datasets and Experimental Setup]]
**In one sentence:** The chunk restructures SQuAD's validation split for retrieval evaluation and fixes the experimental stack to all-mpnet-base-v2 / e5-base-v2 embedders plus zero-shot ChatGPT 3.5 Turbo for HyDE rewriting, atom generation, and atomic question generation, evaluated with R@1/R@2/R@5.
- SQuAD is triples of contexts, questions, and answer extracts with contexts sourced across Wikipedia articles, restructured here using its validation split for retrieval in RAG.
- Because all SQuAD questions are answerable (unlike SQuAD 2.0), the setup assumes each answer is present in its corresponding context passage and in no other context, with contexts shuffled so the task is retrieving the appropriate one.
- Embedder E(·) is all-mpnet-base-v2 (110M parameters), described as popular for enterprise RAG, the default in LlamaIndex for open-source LLMs, and strong on the MTEB leaderboard despite its small size; e5-base-v2 results are additionally presented as a base-size MTEB leader.
- Zero-shot ChatGPT 3.5 Turbo is used for HyDE query rewriting, for generating atomic statements from a text chunk, and for automatically generating questions on the atoms, with question generation applied a maximum of 15 times per atom where performance plateaus.
- Retrieval is evaluated with R@K (R@1, R@2, R@5): the fraction of queries for which the correct chunk is within the top-K chunks, with R@1 an exact match and R@2/R@5 more lenient, and ordering-aware metrics excluded because there is only 1 relevant chunk per query.
- For RAG the setup returns multiple chunks and leaves answer selection to the synthesizer, limited by synthesizer context window (e.g., 16K tokens for ChatGPT 3.5), hence moderately high K is considered.
- On SQuAD with all-mpnet-base-v2, chunk-scale standard RAG achieves 65.5% R@1 rising to 89.3% R@5, while chunk-scale GAR with the HyDE baseline gives no gains (65.2% R@1, 88.9% R@5), attributed to a chunk holding several semantic pieces while the rewritten query covers a single semantic piece.
- Splitting chunks into structured atoms (sentences) raises recall to 70.2% R@1 / 90.6% R@5 for embedded atomic text, with further gains from HyDE on atoms and from dense retrieval over generated questions (up to 73.8% R@1); unstructured atoms do best, reaching 76.3% R@1 / 92.6% R@5 via generated questions on atoms.

## 5. [[wiki/05-results-recall-gains|Recall Gains: Atomic Questions vs Chunk-Level Retrieval]]
**In one sentence:** Atomic question retrieval over unstructured atoms gives the best R@1 but falls to second/third at R@2/R@5 with the stronger e5-base-v2 baseline on SQuAD, delivers ~14% R@1 gains on fictional BiPaR where HyDE fails, and multiplies stored embeddings by 15x per atom.
- On SQuAD with the higher-performing e5-base-v2 embedder, trends are less clear due to a stronger baseline: atomic question retrieval with unstructured atoms is best at R@1 but drops to second-highest at R@2 and third-highest at R@5.
- On BiPaR (Table 3), both all-mpnet-base-v2 and e5-base-v2 show very similar trends to each other.
- HyDE at chunk, structured-atom, and unstructured-atom levels struggles to outperform the equivalent text on BiPaR, deviating from the SQuAD trend.
- The HyDE deviation is attributed to corpus type: BiPaR is based on fictional stories while SQuAD is based on factual Wikipedia articles, so hallucinated HyDE answers do not match rewritten queries, whereas on public factual SQuAD the hypothesized answer from a powerful LLM is more likely correct than hallucination.
- Question-based retrieval on atoms shows significant gains over baseline on BiPaR, for example approximately 14% R@1 improvement using e5-base-v2.
- Standard RAG retrieval on the re-formatted SQuAD stores 2,067 chunk embeddings (2,067 unique chunks), while atomic question retrieval requires 13,630 x 15 embeddings for structured atoms (13,630 sentences) and 16,793 x 15 for unstructured atoms (16,793 atoms), with a similar increase for BiPaR.
- Figure 2 tests efficient unstructured atomic question retrieval by varying the number of synthetic questions per chunk, comparing random selection against optimally diverse selection via a pairwise cosine-distance threshold tau that purges questions below tau until all remaining pairs exceed tau.

## 6. [[wiki/06-efficiency-conclusions-limitations|Storage Efficiency, Conclusions and Limitations]]
**In one sentence:** Synthetic atomic questions are highly redundant so most can be dropped with no recall loss, which justifies atomic question-based retrieval as a zero-shot storage-side fix for enterprise RAG despite its higher storage cost.
- A significant number of synthetic questions are redundant across SQuAD and BiPaR chunks, per Figure 2.
- Removing more than half of the questions — hence halving the storage cost — maintains performance at the maximal value for each of the recall rates.
- In the extreme setting with only 20% of questions retained, there is only a marginal decrease in recall when using the optimal (diverse) set.
- Despite larger storage cost with atomic question retrieval compared to standard enterprise RAG, the performance boost is justified by an efficient choice of synthetic questions to retain.
- The retrieval step is refined in a zero-shot manner by (1) atomizing the chunks and (2) generating questions on the atoms, with no additional training.
- Partitioning a chunk into atomic pieces lets dense retrieval with the query be more effective, and operating in question space lets the query embedding align better with the synthetic questions of the target chunk.
- The work assumes closed queries where a single atom contains the answer, is evaluated only on small-scale SQuAD and BiPaR, and defers multi-hop questions and BEIR benchmarks to future work.

## 7. [[wiki/07-references|References, ClapNQ Baselines, and Appendix Analyses]]
**In one sentence:** This chunk gives the paper's reference tail, ClapNQ HyDE baseline numbers (Table 4), an adapted RAG diagram note (Figure 3), and appendix analyses of HyDE's dependence on parametric factual knowledge plus open-source question-generation and unanswerability results (Tables 4–5, Figures 4–5).
- Table 4 reports ClapNQ baselines with nDCG@1/3/5/10 and R@10, e.g. BM25 reaches only 18/30/35/40/67 while E5-base-v2 reaches 41/57/61/64/87.
- Adding HyDE improves both tested embedders on ClapNQ: E5-base-v2 (ours) rises from 36/51/54/58/82 to 42/57/61/63/85 and all-mpnet-base-v2 rises from 37/51/56/61/87 to 39/56/60/63/88.
- Figure 3 is described as an adapted diagram from Gao et al. (2023b) summarizing existing RAG approaches, with the authors' contribution highlighted in red in the advanced RAG panel as modifying documents before indexing via atomization and synthetic question generation.
- Appendix A argues HyDE rewrites the query as a complete hypothetical answer sentence and retrieves with it, so it works on SQuAD (public Wikipedia facts where parametric memory often generates the correct answer) but struggles on BiPaR (fictional stories outside general knowledge).
- Appendix B.1 extends BiPaR question-generation results from ChatGPT over unstructured atoms to open-source Flan-T5 models over structured atoms with all-mpnet-base-v2, finding optimal lines envelope random questions similarly to ChatGPT but with small samples random can beat optimally diverse sets.
- Table 5 reports normalized AUC (x-axis scaled 0–1) for BiPaR retrieval with random vs pruned selection, e.g. chatgpt-3.5 R@1/R@2/R@5 nAUC 0.474/0.574/0.670 random vs 0.444/0.528/0.616 pruned, and flan-t5-small 0.363/0.455/0.562 random vs 0.341/0.421/0.523 pruned.
- Appendix B.2 measures generated-question appropriateness via unanswerability using zero-shot Flan-T5-Large on the SQuAD 2.0 validation split (5,928 answerable, 5,945 unanswerable, 2,067 contexts), prompting yes-if-unanswerable and forming a binary distribution by softmax over yes/no token logits.

## 8. [[wiki/08-appendix-evaluation-details|Appendix Evaluation Details]]
**In one sentence:** The chunk reports an F1 score of 86.5 (precision 83.0, recall 90.3), shows in Figure 5 that answerability of the diversity-optimized (pruned) question set drops dramatically with fewer questions under the Flan-T5-Small system, and lists dataset licenses.
- The reported extraction/evaluation result is an F1 score of 86.5.
- The reported precision is 83.0.
- The reported recall is 90.3.
- Figure 5 presents answerability rates for the optimal and random lines at different recall rates using the Flan-T5-Small system.
- The answerability of the optimal (pruned) question set drops dramatically with fewer questions.
- The optimal set is selected to be as diverse as possible from each other.
- Because diversity is the optimization criterion, obscure (unanswerable) questions from the generated pool are more likely to be selected.
- Dataset licenses stated: SQuAD under CC BY-SA 4.0, BiPaR under CC BY-NC 4.0, and CLAPNQ under Apache-2.0.

## The argument in five moves
1. Enterprise RAG fails at the retrieval step because query embeddings mismatch averaged chunk embeddings and context limits plus costly fine-tuning rule out feeding whole stores to the LLM.
2. The paper reframes retrieval as pre-retrieval storage modification complementary to query-rewriting GAR/HyDE and post-retrieval re-ranking: split chunks into atoms (sentences or generated facts) and generate synthetic atomic questions per atom.
3. Formalized as cosine-distance matching over chunks, HyDE answers, atoms, and atomic questions, the method aligns queries with same-form questions that point back to the parent chunk for evaluation.
4. On restructured SQuAD and fictional BiPaR with all-mpnet-base-v2/e5-base-v2 and zero-shot ChatGPT 3.5 Turbo, unstructured-atom questions win (up to 76.3% R@1 on SQuAD, ~14% R@1 gain on BiPaR), while HyDE helps only factual SQuAD/ClapNQ and fails on fictional BiPaR.
5. The 15x-per-atom storage blowup is mitigated because questions are highly redundant: halving the set keeps maximal recall and 20% retention costs only marginal loss, though diversity-pruning favors obscure unanswerable questions.
6. Hence zero-shot atomization plus question-space matching enables higher-performing enterprise RAG without training, under closed single-atom queries and small-scale SQuAD/BiPaR scope with multi-hop and BEIR left to future work.
