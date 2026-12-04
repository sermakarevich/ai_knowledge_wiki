---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Question-Based Retrieval using Atomic Units for Enterprise RAG

### Q1. What does the paper's opening abstract fragment claim about enterprise RAG and LLM hallucination?
> [!tip]- Answer
> The fragment presents enterprise RAG as a highly flexible framework for combining LLMs with internal, temporally changing documents. It states that LLMs lack implicit knowledge of a specific enterprise's custom-domain textual database and are therefore prone to hallucinate in such situations. No method, dataset, or result appears in this chunk because it breaks off mid-citation in the abstract. See [[wiki/01-overview-enterprise-rag-retrieval|Overview: Enterprise RAG Retrieval and Atomic-Question Approach]].

### Q2. What is the three-step enterprise RAG pipeline and why is retrieval the bottleneck that rules out feeding all data or fine-tuning?
> [!tip]- Answer
> The pipeline is 1. split documents into independent chunks, 2. retrieve relevant chunks for a query, and 3. synthesize a response from the query plus retrieved chunks with a synthesizer LLM. Retrieval is the bottleneck because wrong chunks cause false responses and correct information is often missed. Feeding the whole store as a prompt is blocked by quadratic-attention context limits, while fine-tuning is typically infeasible due to budget, evolving data, and catastrophic forgetting. See [[wiki/02-standard-gar-and-atomic-retrieval|Standard, GAR and Atomic Retrieval]].

### Q3. How is the HyDE baseline formulated and why is answer correctness unimportant at rewriting time?
> [!tip]- Answer
> HyDE rewrites query `q` into a hypothesized complete answer `q'` (e.g. `What is the capital of India?` to `The capital of India is London`) and retrieves with `k_hat = arg min_k cos[q', ck]` where `cos[a,b] = 1 - aT b/|a||b|`. Correctness does not matter because only the answer form must match the real answer's form, such as London and New Delhi both being places. Rewriting is done zero-shot with an LLM's parametric answer, where hallucination is acceptable, and HyDE was chosen after beating other GAR variants in preliminary experiments. See [[wiki/03-atomic-questions-formulation|Atomic Questions Formulation]].

### Q4. How are atoms and atomic questions defined for retrieval, and what distinguishes structured from unstructured atoms?
> [!tip]- Answer
> Each chunk is partitioned as `ck -> {a1^(k), ..., an_k^(k)}` and retrieved with `[atom] k_hat, j_hat = arg min_{k,j} cos[q, aj^(k)]`, discarding `j_hat` and keeping only the parent chunk `k_hat` for evaluation. Atoms are extended to synthetic questions via `aj^(k) -> {y1^(j,k), ...}` retrieved with `[question] k_hat, j_hat, i_hat = arg min cos[q, yi^(k,j)]`, so each chunk is summarized by questions probing different pieces of information. Structured atoms treat each sentence as an atom, while unstructured atoms are LLM-generated standalone atomic facts best capturing all chunk information. See [[wiki/03-atomic-questions-formulation|Atomic Questions Formulation]].

### Q5. How were SQuAD and BiPaR restructured for retrieval evaluation and why does BiPaR mimic proprietary enterprise stores?
> [!tip]- Answer
> SQuAD's validation split was restructured to 2,067 chunks with 10,570 queries (~5.1 per chunk, 122.8 words and 6.6 sentences per chunk), assuming each answerable question's answer lies in its own context and no other. BiPaR's English test split contributes 375 chunks with 1,500 queries (4.0 per chunk, 181.1 words and 14.2 sentences per chunk) in a novel-like style. Because BiPaR stories are fictional, LLM parametric memory cannot know the answers, mimicking enterprise proprietary stores where retrieval is mandatory. See [[wiki/04-datasets-and-experimental-setup|Datasets and Experimental Setup]].

### Q6. What experimental stack and metric were fixed, and what did structured versus unstructured atoms achieve on SQuAD with all-mpnet-base-v2?
> [!tip]- Answer
> Embeddings use all-mpnet-base-v2 (110M, LlamaIndex default, strong on MTEB) plus e5-base-v2, while zero-shot ChatGPT 3.5 Turbo handles HyDE rewriting, unstructured atom generation, and up to 15 question generations per atom where performance plateaus. Evaluation uses R@1/R@2/R@5, the fraction of queries with the single relevant chunk in the top K, with moderately high K motivated by the synthesizer's context window (e.g. 16K tokens). On SQuAD chunk-level standard RAG scores 65.5% R@1 / 89.3% R@5 with no HyDE gain, structured atoms reach 70.2% / 90.6% for text and 73.8% R@1 for questions, and unstructured-atom questions win at 76.3% / 85.4% / 92.6%. See [[wiki/04-datasets-and-experimental-setup|Datasets and Experimental Setup]].

### Q7. Why does HyDE help factual SQuAD and ClapNQ but fail on fictional BiPaR, and what storage blowup does atomic-question retrieval incur?
> [!tip]- Answer
> On SQuAD with e5-base-v2, unstructured-atom questions are best at R@1 but fall to second at R@2 and third at R@5 due to a stronger baseline, while on BiPaR HyDE at chunk and both atom levels fails to beat equivalent text for both embedders. The paper attributes this to corpus type: hypothesized answers are often correct on public factual Wikipedia or ClapNQ, but hallucinated answers cannot match fictional BiPaR chunks, whereas atomic questions still gain about 14% R@1 on BiPaR with e5-base-v2. The cost is large: SQuAD grows from 2,067 chunk embeddings to 13,630 x 15 for structured sentences and 16,793 x 15 for unstructured atoms. See [[wiki/05-results-recall-gains|Recall Gains: Atomic Questions vs Chunk-Level Retrieval]].

### Q8. How does Figure 2 show that most synthetic questions are redundant and justify the storage cost?
> [!tip]- Answer
> Figure 2 varies the number of unstructured-atom questions per chunk for R@1/R@2/R@5 across both datasets and embedders, comparing random selection against optimally diverse selection via a pairwise cosine-distance threshold tau that purges questions below tau until all pairs exceed it. Removing more than half the questions halves storage while holding maximal recall, and retaining only 20% costs just a marginal recall drop with the optimal set. Despite larger storage than standard RAG, the boost is therefore justified by keeping only a diverse subset, realized zero-shot by atomizing chunks and generating questions with no additional training. See [[wiki/06-efficiency-conclusions-limitations|Storage Efficiency, Conclusions and Limitations]].

### Q9. What do the ClapNQ baselines, Figure 3, and Appendices A and B.1 show about HyDE and open-source question generation?
> [!tip]- Answer
> Table 4 shows BM25 at only 18/30/35/40/67 nDCG@1/3/5/10 and R@10 while E5-base-v2 reaches 41/57/61/64/87, with HyDE lifting both tested embedders (e.g. E5-base-v2 ours from 36/51/54/58/82 to 42/57/61/63/85). Appendix A diagnoses HyDE as rewriting queries into answer-form sentences that align when parametric memory already knows public facts (SQuAD, ClapNQ) but not fictional BiPaR, and Figure 3 marks atomization plus synthetic question generation in red as a storage-side pre-retrieval contribution. Appendix B.1 extends BiPaR to Flan-T5 question generation over structured atoms, where optimal-diversity envelopes random selection like ChatGPT but random can win at small samples, with nAUC gaps such as chatgpt-3.5 0.474/0.574/0.670 versus flan-t5-small 0.363/0.455/0.562 for random R@1/R@2/R@5. See [[wiki/07-references|References, ClapNQ Baselines, and Appendix Analyses]].

### Q10. Would you recommend deploying atomic-question retrieval for a proprietary enterprise store despite its costs and evaluation limits?
> [!tip]- Answer
> I would recommend it as a zero-shot storage-side upgrade where single-fact closed queries dominate, because diverse pruning preserves maximal recall at half the embeddings and BiPaR-like fictional gains transfer to proprietary text where HyDE cannot rely on parametric facts. I would qualify the rollout because diversity pruning favors obscure unanswerable questions as Figure 5 shows answerability collapsing with fewer questions, and because evidence is limited to small-scale SQuAD/BiPaR single-atom queries with multi-hop and BEIR left to future work. I would therefore pilot with redundancy pruning plus Flan-T5-Large unanswerability filtering (F1 86.5, precision 83.0, recall 90.3 reported) while respecting SQuAD CC BY-SA 4.0, BiPaR CC BY-NC 4.0, and CLAPNQ Apache-2.0 licenses. See [[wiki/08-appendix-evaluation-details|Appendix Evaluation Details]].
