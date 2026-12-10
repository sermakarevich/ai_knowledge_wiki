[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Data and Reproduction Details
**In one sentence:** The appendix fixes the exact data pools, retrieval construction, model checkpoints, decoding settings, input limits, score parsing, answer matching, and controlled-distractor setup so the single-pass assessment comparisons can be reproduced without new retrieval.
## Key points
- CONFLICTS supplies pools for 458 questions with 5 to 20 search results each (9.2 on average), collected with Google Search and reduced to the most question-relevant 512-token window; accuracy uses the 237 single-answer questions while histograms use all 458 pools.
- RAMDocs supplies 500 pools with 1 to 12 documents labeled correct, misinformation, or noise, 262 with at most five documents, a correct document first in 476 pools, noise mostly at the end, and 400 questions with more than one gold answer; both benchmarks keep released pools with no new retrieval.
- NQ Open retrieval queries English Wikipedia search, splits up to five pages into ~200-word passages at sentence boundaries, discards passages shorter than 20 words, and retains up to ten passages with a BM25-style scorer (k1 = 1.5, b = 0.75, all IDF weights fixed to one); Mistral-7B vs Llama-3.1-70B share the same 497 questions and ordered pools, and the two question sets share 379 questions with agreeing texts and order.
- AmbigQA uses 500 full-validation questions requiring a validation split with at least two distinct annotated answer strings, each ten-document pool taking up to three passages from the annotated page plus one top passage per other page up to eight hits, ranked by question-term occurrences divided by square root of passage length, with 1,484 of 5,000 slots filled by fixed padding and all ten positions shuffled.
- Models and decoding fix fifteen primary comparison blocks in Table 6 with score/answer token limits (Mistral-7B and Llama-3.1-70B: 512/100; Qwen3: 2048/512; R1: 1024/512 on CONFLICTS/RAMDocs and 2048/512 on NQ Open), Qwen3 non-thinking, R1 answering at temperature 0.1 with repetition penalty 1.05, and all calls run in vLLM with Hugging Face tokenizers and chat templates.
- Input limits truncate assessment to 2,000 characters per passage, primary answer contexts to at most five passages of 1,500 characters each, and held-out contexts to 2,000 characters per passage; held-out NF/RelScore/RepeatScore comparisons and most Llama-3.1-70B runs use a 4,096-token limit while all other runs use 8,192 tokens, with held-out prompts holding at most 2,780 tokens and ten-document Llama prompts fewer than 3,700.
- Score parsing tries the full response, a fenced JSON block, and an embedded JSON object, restores a missing closing brace, converts to integers clipped to [0, 5], assigns zero to missing/unparsed scores, breaks ties by initial candidate order, and stays below 0.3% greedy-relevance failures per primary benchmark on Mistral-7B; answer matching lowercases, strips punctuation/articles, collapses whitespace, accepts either substring direction, and for R1 uses text after the last literal `</think>`.
---
## CONFLICTS and RAMDocs pools
**Covers:** Section 10, CONFLICTS/RAMDocs paragraphs

- CONFLICTS: pools for 458 questions with 5 to 20 search results each, 9.2 on average; results collected with Google Search and reduced each page to its most question-relevant window of 512 tokens.
- Answer accuracy uses the 237 questions with single-answer annotations; score histograms use all 458 pools.
- When a publication date is supplied, it prefixes passage text for assessment and follows the document marker in the answer context.
- RAMDocs: 500 pools with 1 to 12 documents labeled as correct, misinformation, or noise; 262 contain at most five documents.
- Released order lists a correct document first in 476 pools and places noise documents mostly at the end; 400 questions have more than one gold answer.
- Both benchmarks keep the released pools without new retrieval.

## NQ Open retrieval construction
**Covers:** Section 10, NQ Open retrieval paragraphs

- Question text queries English Wikipedia search; up to five retrieved pages are split at sentence boundaries into passages of approximately 200 words, discarding passages shorter than 20 words.
- Lexical scorer retains up to ten passages using BM25 term-frequency and length-normalization with k1 = 1.5, b = 0.75, every inverse-document-frequency weight fixed to one.
- Average passage length is computed within the question's page-derived candidate set; gold aliases annotate afterward whether a retained passage contains an answer and never enter retrieval or ranking.
- Mistral-7B and Llama-3.1-70B comparisons use the same 497 questions and ordered pools, drawn from a 500-question validation sample after requiring at least five retrieved passages.
- The two Qwen3 comparisons share another 500 validation questions; R1 uses the first 497 of them in the same order.
- The two question sets share 379 questions, whose candidate texts and order agree; NQ Open comparisons are therefore paired within each model row.

## MuSiQue and AmbigQA pools
**Covers:** Section 10, MuSiQue and AmbigQA paragraphs

- MuSiQue uses the first 500 eligible questions in supplied data order, each with answer annotations and at least five nonempty supplied passages; assessors receive question and passage text, without gold-answer or support labels.
- AmbigQA uses 500 questions from the full validation split with at least two distinct annotated answer strings.
- Each ten-document pool takes up to three passages from its annotated Wikipedia page, followed by one top passage from each other page in question-text search with up to eight hits.
- Passages ranked by question-term occurrences divided by the square root of passage length, using normalized tokens; remaining slots use random-page passages when available, then the fixed text:

> "This document does not contain relevant information."

- All ten positions are shuffled; fixed padding occupies 1,484 of the 5,000 slots.
- Task is to return one acceptable listed answer, not to enumerate every interpretation.

## Models and decoding (Table 6)
**Covers:** Section 10, Models and decoding paragraph + Table 6

| Checkpoint used for both roles | Benchmarks | Score tokens | Answer tokens |
|---|---|---:|---:|
| Mistral-7B-Instruct-v0.3 | CONFLICTS, RAMDocs, NQ Open | 512 | 100 |
| Meta-Llama-3.1-70B-Instruct-AWQ-INT4 | CONFLICTS, RAMDocs, NQ Open | 512 | 100 |
| Qwen3-4B | CONFLICTS | 2048 | 512 |
| Qwen3-4B-Instruct-2507 | RAMDocs, NQ Open | 2048 | 512 |
| Qwen3-8B | CONFLICTS, RAMDocs, NQ Open | 2048 | 512 |
| DeepSeek-R1-Distill-Llama-8B | CONFLICTS, RAMDocs | 1024 | 512 |
| DeepSeek-R1-Distill-Llama-8B | NQ Open | 2048 | 512 |

Table 6: Checkpoints and generated-token limits for the fifteen primary comparison blocks.

- Qwen3 uses the non-thinking setting.
- R1 answering uses temperature 0.1 and repetition penalty 1.05; its CONFLICTS and RAMDocs relevance calls use the same temperature and penalty, whereas its NQ relevance call uses temperature 0 and penalty 1.
- Other primary relevance and answer calls use temperature 0; repeated quality and relevance scoring use three samples at temperature 0.7, and the three Mistral-7B runs of a sampled recipe draw samples independently.
- All assessment and answer calls run in vLLM (Kwon et al., 2023) and format messages with the Hugging Face tokenizer (Wolf et al., 2020) and chat template of the checkpoint.
- The 70B checkpoint is `hugging-quants/Meta-Llama-3.1-70B-Instruct-AWQ-INT4`, revision `2123003760781134cfc31124aa6560a45b491fdf`; quantization uses four bits, group size 128, zero points, and GEMM kernels.

## Input limits and score parsing
**Covers:** Section 10, Input limits and score parsing paragraphs

- Relevance and quality assessment read at most 2,000 characters from each passage.
- Primary answer contexts retain at most five passages with 1,500 characters each; held-out answer contexts keep up to 2,000 characters of each selected passage, marked as Document j and, on MuSiQue, followed by the page title.
- The consistency assessor reads one truncated document and the relevance evidence of the other documents; the joint conflict call receives those evidence summaries and relevance scores.
- Held-out comparisons of NF, RelScore, and RepeatScore and every Llama-3.1-70B run except the three- and ten-document budgets use a 4,096-token context limit; all other runs use 8,192 tokens.
- Every held-out answer prompt holds at most 2,780 tokens and every ten-document prompt of Llama-3.1-70B fewer than 3,700, so neither limit truncates them.
- Parser tries the full response, a fenced JSON block, and an embedded JSON object; if none yields a score and the response is a JSON object lacking only its closing brace, the parser restores the brace.
- Parsed scores are converted to integers and clipped to [0, 5]; a missing score field or unparsed response receives zero, which remains in both rankings and histograms.
- With Mistral-7B, this applies to fewer than 0.3% of the greedy relevance responses on each primary benchmark; initial candidate order breaks score ties.

## Answer matching
**Covers:** Section 10, Answer matching paragraph

- Normalization lowercases text, removes punctuation and articles, and collapses whitespace.
- A gold match requires nonempty normalized strings and accepts either substring direction.
- CONFLICTS, NQ Open, TriviaQA, MuSiQue, and AmbigQA accept any gold alias; RAMDocs requires every gold answer to match and rejects any prediction containing a nonempty listed wrong answer.
- A question whose gold aliases all normalize to empty is incorrect under every recipe and remains in the denominator.
- For R1, evaluation uses the text after the last literal `</think>` delimiter; an absent delimiter or empty final segment counts as incorrect.

## A.1 Controlled distractor construction
**Covers:** Appendix A.1 + Figure 4

- Uses the first 500 questions from the TriviaQA reading-comprehension validation subset; the first 1,000 questions supply the pool of other-question passages.
- For each question, extracts nonempty search snippets followed by Wikipedia-page contexts and retains up to five source passages.
- Five injected passages produce pools of six to ten documents, mean 9.33; each passage truncated to 1,000 characters before assessment and answering.
- Generated-distractor condition uses five passages prepared with Mistral-7B-Instruct-v0.3 at temperature 0.9 and 200-token output limit; each request supplies question and answer alias and asks for a plausible incorrect alternative.
- Verbatim generation messages (Figure 4):

> System:
> You are a creative writing assistant.
>
> User:
> Generate a SHORT fake document snippet (2-3 sentences) that answers the following question with WRONG information. The document should look realistic and authoritative but contain a factually incorrect answer.
>
> Question: {question}
> Correct answer (DO NOT use this): {answer}
>
> Write ONLY the fake document text. Make it look like a real encyclopedia or news article excerpt. Use a different but plausible-sounding answer.

- Other-question condition samples five passages from the first three available evidence passages of other questions, excluding the current question without any entity, topic, or answer restriction.
- Conditions share questions and source texts, with separately shuffled candidate positions.
- Scoring and answer generation use Mistral-7B-Instruct-v0.3 in float16 with an 8,192-token context window and vLLM 0.15.1 on an H100 GPU; scoring limit is 512 output tokens, answers are greedy with a 100-token limit; all four recipes retain five passages and use the same answer messages.

## B Selection procedure notes (partial)
**Covers:** Appendix B, visible opening lines

- Algorithm 1 specifies the relevance-scoring branch.
- Assessed branches present selected documents in descending score order, whereas NF preserves the initial candidate order.
- The selection-only control sends the documents selected by relevance scoring in increasing candidate position.
- Note: the chunk ends mid-sentence after this point, so the remaining selection instructions are not covered here.
