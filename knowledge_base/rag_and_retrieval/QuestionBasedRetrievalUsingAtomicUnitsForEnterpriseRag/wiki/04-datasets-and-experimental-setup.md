> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Datasets and Experimental Setup
**In one sentence:** The chunk restructures SQuAD's validation split for retrieval evaluation and fixes the experimental stack to all-mpnet-base-v2 / e5-base-v2 embedders plus zero-shot ChatGPT 3.5 Turbo for HyDE rewriting, atom generation, and atomic question generation, evaluated with R@1/R@2/R@5.
## Key points
- SQuAD is triples of contexts, questions, and answer extracts with contexts sourced across Wikipedia articles, restructured here using its validation split for retrieval in RAG.
- Because all SQuAD questions are answerable (unlike SQuAD 2.0), the setup assumes each answer is present in its corresponding context passage and in no other context, with contexts shuffled so the task is retrieving the appropriate one.
- Embedder E(·) is all-mpnet-base-v2 (110M parameters), described as popular for enterprise RAG, the default in LlamaIndex for open-source LLMs, and strong on the MTEB leaderboard despite its small size; e5-base-v2 results are additionally presented as a base-size MTEB leader.
- Zero-shot ChatGPT 3.5 Turbo is used for HyDE query rewriting, for generating atomic statements from a text chunk, and for automatically generating questions on the atoms, with question generation applied a maximum of 15 times per atom where performance plateaus.
- Retrieval is evaluated with R@K (R@1, R@2, R@5): the fraction of queries for which the correct chunk is within the top-K chunks, with R@1 an exact match and R@2/R@5 more lenient, and ordering-aware metrics excluded because there is only 1 relevant chunk per query.
- For RAG the setup returns multiple chunks and leaves answer selection to the synthesizer, limited by synthesizer context window (e.g., 16K tokens for ChatGPT 3.5), hence moderately high K is considered.
- On SQuAD with all-mpnet-base-v2, chunk-scale standard RAG achieves 65.5% R@1 rising to 89.3% R@5, while chunk-scale GAR with the HyDE baseline gives no gains (65.2% R@1, 88.9% R@5), attributed to a chunk holding several semantic pieces while the rewritten query covers a single semantic piece.
- Splitting chunks into structured atoms (sentences) raises recall to 70.2% R@1 / 90.6% R@5 for embedded atomic text, with further gains from HyDE on atoms and from dense retrieval over generated questions (up to 73.8% R@1); unstructured atoms do best, reaching 76.3% R@1 / 92.6% R@5 via generated questions on atoms.
---
## SQuAD restructured for retrieval
**Covers:** Section 4.1-equivalent SQuAD description and retrieval restructuring

- "SQuAD (Rajpurkar et al., 2016) is a popular choice as an extractive reading comprehension dataset consisting of triples of contexts, questions and answer extracts."
- "The contexts are sourced across a wide variety of Wikipedia articles."
- "We re-structure the validation split of the SQuAD dataset for the task of retrieval in RAG as follows."
- "As all questions are answerable (unlike SQuAD 2.0 (Rajpurkar et al., 2018)), we assume that the answer to a given question must be present in its corresponding context passage."
- "We additionally assume that the answer to a specific question is not present in any other context."
- "Therefore, we shuffle all the contexts such that the task requires retrieval of the appropriate [chunk]."

## Model details: embedders and ChatGPT prompts
**Covers:** Section 4.2 Model details — embedders, LLMs, Table 2 prompts

- "For generating the embedding representations, the embedder E(·) is selected as all-mpnet-base-v2 from Huggingface."
- "This embedder is a popular choice for enterprise RAG (the default in LlamaIndex for open-source LLMs) as it performs well on the MTEB (Muennighoff et al., 2023) leaderboard despite its small size of 110M parameters."
- "We additionally present results using the e5-base-v2 embedder (Wang et al., 2022), which has topped the MTEB leaderboard for models of the base size."
- "For HyDE, the query re-writing process is achieved with zero-shot usage of ChatGPT 3.5 Turbo."
- "Similarly, ChatGPT is used for generating atomic statements from a chunk of text as described in Section 3.3."
- "Finally, we make use of the same model to automatically generate questions on the atoms."
- "Table 2 summarizes the prompts for each of these tasks."
- "The question generation system is applied for a maximum of 15 times on each atom at which the performance plateaus (see Section 5)."
- Manual prompt engineering was performed to identify the appropriate prompts to achieve sensible results.

Table 2 — ChatGPT prompts for zero-shot tasks (verbatim):

| Task | Prompt |
|---|---|
| Query re-writing | "Please write a full sentence answer to the following question. {query}" |
| Unstructured atom generation | "Please breakdown the following paragraph into stand-alone atomic facts. Return each fact on a new line. {chunk}" |
| Question generation | "Generate a single closed-answer question using: {chunk} The answer should be present in: {atom}" |

## Evaluation: R@K
**Covers:** Section 4.3 Evaluation

- "In information retrieval, there is a large number of metrics proposed for assessing retrieval capabilities (Arora et al., 2016). Here, we focus on calculating R@K (recall at K)."
- "R@K calculates the fraction of queries for which the correct chunk is within the top K chunks when retrieval is performed."
- "We specifically present R@1, R@2 and R@5."
- "Note, R@1 checks for the exact match while R@2 and R@5 are more lenient."
- "We do not consider other retrieval measures that account for the ordering of the documents retrieved as in the scope of this work there is only 1 relevant chunk for each query."
- "For RAG, it is of interest to return multiple chunks from the retrieval step and leave the job of finding the correct answer amongst the retrieved chunks to the synthesizer."
- "The limit on this approach is the context window of the synthesizer. For example the context window for ChatGPT 3.5 is 16K tokens."
- "Hence, we consider moderately high K for R@K."

## Results on SQuAD included in this chunk (Section 5 excerpt)
**Covers:** Section 5 Results — SQuAD with all-mpnet-base-v2 and e5-base-v2, Table 3

- "Table 3 presents the recall rates with various zero-shot approaches of the retrieval step using SQuAD and BiPaR with 2 different embedders."
- "Operating at the chunk scale, where the raw text is embedded for dense retrieval, the standard RAG achieves a recall of 65.5% with the top 1, which increases to 89.3% when considering the top 5 chunks retrieved."
- "By applying GAR with the HyDE baseline at the chunk scale, we do not observe gains."
- Explanation given: "the text chunk contains several semantic pieces of information while the re-written query remains related to a single semantic piece of information. Hence, it is challenging for the HyDE approach to improve recall at the chunk scale."
- "By splitting a chunk into structured atoms (sentences), Table 3 further shows the recall by embedding the atomic text or the corresponding synthetic questions generated on those atoms (Equations 6 and 8 respectively)."
- "Additionally, the HyDE approach is applied with the atomic embeddings, using the rewritten query instead of the original from Equation 6."
- "Embedding the atomic text instead of the chunk text observes significant gains, reaching 70.2% for R@1 and 90.6% for R@5."
- "As the length of a sentence in a chunk is closer in length to the re-written query, the HyDE approach on the structured atoms further boosts the recall rates."
- "An additional gain is again observed by performing dense retrieval with the set of generated questions, achieving up to 73.8% for R@1."
- "The final rows of Table 3 for SQuAD with all-mpnet-base-v2 further demonstrates the benefits of using unstructured atoms in place of the structured atoms."
- "A sentence from a chunk contains more granular information than the whole chunk but is not necessarily constrained to one piece of atomic information."
- "Therefore, by re-writing the chunk into a series of independent atoms, dense retrieval between the query and the set of atomic embeddings leads to higher recall rates."
- "As with the structured atoms, the HyDE approach leads to further performance gains with the unstructured atoms."
- "Finally, we observe the best performance across all three recall rates by applying dense retrieval using the generated questions on the atoms."
- "It is clear that higher recall retrieval is possible by matching queries with questions as they can expect to be of the same form rather than attempting to [match queries with chunk embeddings]."

Table 3 — Retrieval performance for enterprise RAG, all recall rates as percentages (as printed in chunk):

| Dataset | Item | Method | all-mpnet-base-v2 R@1 / R@2 / R@5 | e5-base-v2 R@1 / R@2 / R@5 |
|---|---|---|---|---|
| SQuAD | Chunk | Text | 65.5 / 78.9 / 89.3 | 76.2 / 87.1 / 94.4 |
| SQuAD | Chunk | HyDE | 65.2 / 77.9 / 88.9 | 66.4 / 79.9 / 91.1 |
| SQuAD | Atom-Structured | Text | 70.2 / 81.4 / 90.6 | 80.1 / 89.3 / 95.1 |
| SQuAD | Atom-Structured | HyDE | 71.5 / 82.3 / 91.1 | 73.7 / 84.6 / 93.0 |
| SQuAD | Atom-Structured | Question | 73.8 / 83.5 / 91.2 | 78.1 / 87.2 / 93.8 |
| SQuAD | Atom-Unstructured | Text | 72.6 / 83.9 / 91.9 | 80.0 / 88.3 / 94.6 |
| SQuAD | Atom-Unstructured | HyDE | 73.1 / 83.7 / 91.7 | 73.9 / 84.4 / 92.3 |
| SQuAD | Atom-Unstructured | Question | 76.3 / 85.4 / 92.6 | 80.2 / 88.6 / 94.5 |
| BiPaR | Chunk | Text | 33.7 / 43.1 / 54.7 | 42.1 / 52.6 / 63.7 |
| BiPaR | Chunk | HyDE | 31.2 / 41.2 / 51.7 | 36.6 / 47.4 / 58.9 |
| BiPaR | Atom-Structured | Text | 42.6 / 52.3 / 65.4 | 47.7 / 57.8 / 69.5 |
| BiPaR | Atom-Structured | HyDE | 40.1 / 50.1 / 62.1 | 43.5 / 52.1 / 64.9 |
| BiPaR | Atom-Structured | Question | 53.8 / 63.4 / 73.3 | 55.9 / 64.8 / 75.3 |
| BiPaR | Atom-Unstructured | Text | 43.9 / 54.3 / 66.9 | 49.7 / 58.1 / 69.1 |
| BiPaR | Atom-Unstructured | HyDE | 41.7 / 52.5 / 64.6 | 43.0 / 51.7 / 63.7 |
| BiPaR | Atom-Unstructured | Question | 53.7 / 61.9 / 72.9 | 55.3 / 64.1 / 74.5 |

**Covers:** SQuAD/BiPaR restructured retrieval data, embedders (all-mpnet-base-v2 110M, e5-base-v2), ChatGPT 3.5 Turbo zero-shot prompts (Table 2), R@K evaluation setup, and SQuAD recall results with Table 3 as contained in chunk 04.
