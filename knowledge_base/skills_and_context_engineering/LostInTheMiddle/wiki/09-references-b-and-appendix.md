> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# References (B) and Appendix: Robustness Checks

**In one sentence:** The appendix shows that the U-shaped position curve survives unambiguous questions, random distractors, shuffled document order, GPT-4 and Llama-2, with the Llama-2 runs showing that primacy bias appears only in larger models (13B and 70B) while the 7B model is recency-biased only.

## Key points

- The chunk opens with the last reference (Zaheer et al., 2020, "Big Bird: Transformers for longer sequences", NeurIPS), then the appendix starts.
- The 2018 Wikipedia dump mismatches the NaturalQuestions annotations in time. Example: "what nfl team does robert griffin iii play for" is annotated "currently a free agent", but the corpus says "Baltimore Ravens". Experiments on an unambiguous subset (using the ambiguity annotations of Min et al., 2020) give similar results and conclusions (Figure 12).
- With random Wikipedia distractors instead of retrieved ones, absolute accuracy is higher, but models still struggle to reason over the whole context. So the degradation is "not solely due to an inability to identify relevant documents" (Figure 13).
- Randomizing distractor order and telling the model "The search results are ordered randomly" keeps the U-shaped curve. It slightly lowers accuracy when the answer is first and slightly raises it in the middle and at the end (Figure 14).
- GPT-4 (8K), tested on 500 random multi-document QA examples with 20 documents, has higher absolute accuracy than any other model but still shows a U-shaped curve (Figure 15).
- In Llama-2, only the 13B and 70B models show both primacy and recency bias. The 7B models are solely recency-biased. The authors hypothesize earlier work missed primacy bias because its models were under 1B parameters.
- Fine-tuning (SFT and RLHF, "-chat-" models) dramatically improves Llama-2 multi-document QA accuracy. The 13B base model has a 20-point gap between best and worst position. Fine-tuning cuts this to a 10-point worst-case degradation. For 70B, fine-tuning minimally changes the bias.
- Token counts: MPT-30B and MPT-30B-Instruct share a tokenizer, as do GPT-3.5-Turbo and GPT-3.5-Turbo (16K), and Claude-1.3 and Claude-1.3 (100K). The Claude-1.3 tokenizer equals the GPT-3.5-Turbo tokenizer apart from unused special tokens, so those two families have identical counts.

---

## Last reference

Manzil Zaheer, Guru Guruganesh, Kumar Avinava Dubey, Joshua Ainslie, Chris Alberti, Santiago Ontanon, Philip Pham, Anirudh Ravula, Qifan Wang, Li Yang, and Amr Ahmed. 2020. Big Bird: Transformers for longer sequences. In Proc. of NeurIPS.

## A. Ambiguity in multi-document QA

Following past work on NaturalQuestions-Open (Izacard et al., 2021; Izacard and Grave, 2021), a Wikipedia dump from late 2018 is the retrieval corpus. It has a small temporal mismatch with the NaturalQuestions annotations.

- Question: "what nfl team does robert griffin iii play for"
- NaturalQuestions answer: "currently a free agent"
- Wikipedia corpus: "Baltimore Ravens" (he was released between the dump timestamp and the annotation process)

The ambiguity annotations of Min et al. (2020) are used to build a subset of unambiguous questions. Results on it match the full collection (Figure 12).

## B. Random distractors

Multi-document QA with random Wikipedia documents as distractors ablates the impact of retrieved distractors (hard negatives). Here the answer document can often be found with simple heuristics such as lexical overlap with the query. Setting: 20 total documents (~4K tokens), random distractors (Figure 13).

Result: accuracy is higher in absolute terms for all models, but they "surprisingly still struggle to reason over their entire input context, indicating that their performance degradation is not solely due to an inability to identify relevant documents."

## C. Randomizing distractor order

The prompt may carry a prior that search results are sorted by decreasing relevance, so documents near the start would be more useful. To check the conclusions are not a byproduct of that bias, the instruction becomes:

> "Write a high-quality answer for the given question using only the provided search results (some of which might be irrelevant). The search results are ordered randomly."

The k − 1 distractor documents are also randomly shuffled (20 total documents, ~4K tokens, Figure 14).

- The U-shaped curve continues, with degradation for information in the middle.
- Compared with §2.3, randomization slightly decreases performance when the relevant information is at the very beginning, and slightly increases it in the middle and at the end.

Models plotted: claude-1.3, claude-1.3-100k, gpt-3.5-turbo-0613, gpt-3.5-turbo-16k-0613, mpt-30b-instruct, longchat-13b-16k.

## D. GPT-4 performance

| Setting | Detail |
|---|---|
| Model | GPT-4 (8K), gpt-4-0613 |
| Sample | 500 random multi-document QA examples |
| Documents per context | 20 (~4K tokens) |

GPT-4 has higher absolute performance than any other model but still shows a U-shaped curve: highest when the relevant information is at the very start or end, lower when it is in the middle (Figure 15).

## E. Llama-2 performance

- 20 total documents per context. The Llama tokenizer yields longer sequences, so 20 of 2655 examples exceeding Llama-2's 4096-token limit are discarded.
- Sizes: 7B, 13B, 70B, each with and without supervised fine-tuning and RLHF ("-chat-" models) (Figure 16).

| Finding | Detail |
|---|---|
| Model size | Only 13B and 70B show the U-shape (primacy and recency bias). 7B is solely recency-biased. |
| Prior work | Khandelwal et al., 2018 and Sun et al., 2021 saw no primacy bias, likely because their models were under 1B parameters. |
| Fine-tuning | Dramatically improves accuracy on multi-document QA. |
| 7B | With and without fine-tuning: minimal primacy bias, largely recency-biased. |
| 13B base | Dramatic primacy and recency bias, 20-point gap between best and worst case. |
| 13B fine-tuned | Slightly reduced bias (10-point worst-case degradation), still significant. |
| 70B | Similar trends with and without fine-tuning (primacy and recency bias). Fine-tuning minimally changes bias severity. |

## F. Token counts

Tables 2, 3, and 4 give the average and maximum token counts of the input contexts for all settings. Tokenizer sharing: MPT-30B and MPT-30B-Instruct; GPT-3.5-Turbo and GPT-3.5-Turbo (16K); Claude-1.3 and Claude-1.3 (100K). Claude-1.3 and GPT-3.5-Turbo use the same tokenizer (modulo unused special tokens), so their counts are the same.

Closed-book and oracle token counts (the part of the table in this chunk):

| Model | Closed-book avg ± stdev | Closed-book max | Oracle avg ± stdev | Oracle max |
|---|---|---|---|---|
| LongChat-13B (16K) | 55.6 ± 2.7 | 70 | 219.7 ± 48.5 | 588 |
| MPT-30B | 43.5 ± 2.2 | 58 | 187.9 ± 41.8 | 482 |
| GPT-3.5-Turbo | 15.3 ± 2.2 | 29 | 156.0 ± 41.8 | 449 |
| Claude-1.3 | 15.3 ± 2.2 | 29 | 156.0 ± 41.8 | 449 |

**Covers:** Final reference (Zaheer et al., 2020) and Appendices A–F up to the closed-book/oracle token table (Table 2).
