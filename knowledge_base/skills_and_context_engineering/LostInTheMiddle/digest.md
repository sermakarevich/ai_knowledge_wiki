> [[index|Wiki]] | [[summary|Summary]]

# Lost in the Middle: How Language Models Use Long Contexts — Digest

## 1. [[wiki/01-overview-and-main-finding|Lost in the Middle: Overview and Main Finding]]

**In one sentence:** This chunk holds only the title block and the first lines of the abstract of "Lost in the Middle: How Language Models Use Long Contexts", which opens by noting that models can take long inputs but little is known about how well they use them.

## Key points

- The paper is titled "Lost in the Middle: How Language Models Use Long Contexts".
- Authors are Nelson F. Liu (Stanford), Kevin Lin (UC Berkeley), John Hewitt (Stanford), Ashwin Paranjape (Samaya AI), Michele Bevilacqua (Samaya AI), Fabio Petroni (Samaya AI) and Percy Liang (Stanford).
- Contact address shown: nfliu@cs.stanford.edu.
- The abstract begins: "While recent language models have the ability to take long contexts as input, relatively little is known about how well they use".
- The chunk is truncated mid-sentence; the rest of the abstract and its findings are not in it.
- A figure fragment is visible beside the abstract, labelled "20 Total Retrieved Documents (~4K tokens)", with a y-axis showing values such as 75 and 70 (accuracy-like scale). Its meaning is not explained in this chunk.

## 2. [[wiki/02-introduction-and-multi-document-qa|Introduction and Multi-Document QA Setup]]

**In one sentence:** Language models' accuracy depends strongly on where the relevant information sits in a long input (a U-shaped curve: best at the start or end, worst in the middle), and the authors test this with a controlled multi-document question answering task built from NaturalQuestions-Open.

## Key points

- Changing only the position of the relevant passage produces a U-shaped accuracy curve: models do best when it is at the very beginning (primacy bias) or end (recency bias) and degrade significantly when it is in the middle.
- Example: with the answer in the middle, GPT-3.5-Turbo's multi-document QA accuracy is lower than its closed-book accuracy (no documents at all), which is 56.1%.
- Extended-context models often perform identically to their standard-context counterparts, so a longer window does not mean the input is used better.
- A synthetic key-value retrieval task (JSON key-value pairs, return the value for one key) tests basic retrieval; some models solve it perfectly, others still show the U-shape.
- Three factors are studied: architecture (encoder-decoder models are robust only within their training-time sequence length), query-aware contextualization (near-perfect on key-value, minimal change on multi-document QA), and instruction fine-tuning (base models also show the U-shape).
- In an open-domain QA case study, performance saturates long before retriever recall: going from 20 to 50 retrieved documents improves accuracy only about 1.5% for GPT-3.5-Turbo and about 1% for claude-1.3.
- The authors argue a model robustly uses long context only if best- and worst-case performance differ minimally across positions.
- The multi-document QA task has exactly one answer-bearing document plus k − 1 distractors; position is varied by reordering, length by changing the number of distractors. Data: 2655 NaturalQuestions-Open queries, passages of at most 100 tokens, metric: accuracy.

## 3. [[wiki/03-prompt-examples-and-key-value-retrieval|Prompt Examples and Models Tested]]

**In one sentence:** This chunk shows the multi-document question answering prompt (Figures 2-4), explains how the answer's position and the context length are varied without changing the desired answer, lists the open and closed models tested, and presents Figure 5, where accuracy is highest when the answer sits at the very start or end of the context and falls sharply in the middle.

## Key points

- In the multi-document QA example, the input holds several retrieved documents plus the question "who got the first nobel prize in physics"; the desired answer is "Wilhelm Conrad Röntgen", found in the document titled "List of Nobel laureates in Physics".
- The prompt instruction is "Write a high-quality answer for the given question using only the provided search results (some of which might be irrelevant)."
- Figure 3 changes the position of the relevant document (for example from Document [1] to Document [2]) by reordering the documents; this does not change the desired output.
- Figure 4 changes the input length by adding documents that do not contain the answer (Figure 4 example goes from 3 to 5 documents); this also does not change the desired output.
- The setup resembles the needle-in-a-haystack experiments of Ivgi et al. (2023), who found encoder-decoder models do much better when relevant information is at the start of the input; this work studies finer-grained position changes.
- Open models tested: MPT-30B-Instruct (8192-token maximum context, ALiBi positions) and LongChat-13B (16K) (context extended from 2048 to 16384 tokens with condensed rotary positional embeddings).
- Closed models tested through the OpenAI API start with GPT-3.5-Turbo (the chunk is cut off after this); Figure 5 also plots claude-1.3, claude-1.3-100k, and gpt-3.5-turbo-16k-0613.
- Figure 5 result: performance is highest when relevant information is at the very start or end of the context, and rapidly degrades when models must reason over information in the middle. Panels cover 10, 20, and 30 total retrieved documents (about 2K, 4K, and 6K tokens).

## 4. [[wiki/04-model-results-and-context-length|Model Results and Context Length]]

**In one sentence:** On multi-document QA, models do best when the answer sits at the start or end of the context (a U-shaped curve), and extended-context versions of the same models are no better at using their input than the standard ones.

## Key points

- Accuracy follows a U-shaped curve over position: models are much better at using information at the very beginning (primacy bias) and very end (recency bias) of the context, and degrade when it is in the middle.
- GPT-3.5-Turbo's multi-document QA performance can drop by more than 20% depending on where the relevant document sits.
- In the worst case, GPT-3.5-Turbo with 20 and 30 documents scores below its closed-book performance of 56.1%, i.e. worse than having no documents at all.
- Extended-context models are not necessarily better: when the input fits in both a model and its extended counterpart (e.g. 10 and 20 documents for GPT-3.5-Turbo vs. GPT-3.5-Turbo (16K)), their position curves are nearly superimposed.
- On the synthetic key-value retrieval task, Claude-1.3 and Claude-1.3 (100K) are nearly perfect at all lengths (75, 140, 300 pairs), while the other models struggle at 140 and 300 pairs, even though the task only needs an exact match.
- GPT-3.5-Turbo, GPT-3.5-Turbo (16K) and MPT-30B-Instruct do worst when the key is in the middle of the context; LongChat-13B (16K) shows a different trend in the 140 key-value setting.
- Key-value retrieval uses random UUIDs to strip out natural-language semantics that could confound results.

## 5. [[wiki/05-why-it-happens-architecture-and-instruction-tuning|Why It Happens: Architecture and Query-Aware Contextualization]]

**In one sentence:** After Figure 7 shows the U-shaped curve again on key-value retrieval, the paper starts asking why models are not robust to position, finding that encoder-decoder models (Flan-UL2, Flan-T5-XXL) are robust only within their training-time sequence length and then show the same U-shape, and that query-aware contextualization is the next factor examined.

## Key points

- Figure 7 (key-value retrieval) shows some models with perfect accuracy (e.g., Claude-1.3 and Claude-1.3 (100K)), but performance is often highest when relevant information is at the very start or end and "rapidly degrades" in the middle.
- LongChat-13B (16K), when the key is at the start of the context, tends to generate code to retrieve the key rather than outputting the value directly.
- Section 4 asks why models are not robust to position, with preliminary investigations into three factors: model architecture (decoder-only vs. encoder-decoder), query-aware contextualization, and instruction fine-tuning.
- The open models evaluated are all decoder-only, so at each timestep they attend only to prior tokens; the paper compares them with encoder-decoder models Flan-T5-XXL and Flan-UL2.
- Within its 2048-token training-time window, Flan-UL2 is relatively robust to position: a 1.9% absolute difference between best- and worst-case performance.
- Beyond 2048 tokens, Flan-UL2 degrades when relevant information is in the middle; Flan-T5-XXL shows a similar trend, with longer inputs causing greater middle-position degradation.
- The authors hypothesize encoder-decoder models use context better because the bidirectional encoder can process each document in the context of future documents, potentially improving relative importance estimation.
- In the main experiments the query comes after the data, so decoder-only models cannot attend to the query while contextualizing documents or key-value pairs. With query-aware contextualization, GPT-3.5-Turbo (16K) achieves perfect performance at 300 key-value pairs.

## 6. [[wiki/06-query-aware-contextualization|Query-Aware Contextualization]]

**In one sentence:** Placing the query both before and after the documents (query-aware contextualization) makes key-value retrieval near-perfect for all models, but barely changes the position-dependent accuracy curve in multi-document question answering, and the paper then opens a test of whether instruction fine-tuning (MPT-30B vs MPT-30B-Instruct) explains the bias toward the start of the context.

## Key points

- The motivation: decoder-only models can only attend to prior tokens at each timestep, while encoder-decoder models use a bidirectional encoder to contextualize the input and seem more robust to changes in the position of relevant information (§4.1).
- The idea tested: put the query before and after the data, so a decoder-only model can read the documents (or key-value pairs) already knowing the query.
- On the synthetic key-value retrieval task, query-aware contextualization dramatically improves performance: all models achieve near-perfect performance (the sentence is cut off in the chunk).
- Without query-aware contextualization, the worst-case key-value retrieval performance is 45.6% (Figure 7).
- On multi-document question answering, query-aware contextualization minimally affects the performance trends (Figure 9).
- In multi-document QA it slightly improves performance when the relevant information is at the very beginning of the input context, but slightly decreases performance in other settings.
- Section 4.3 asks whether instruction fine-tuning causes the start-of-context bias: instruction/task specs usually sit at the start of the input in supervised instruction fine-tuning data, which might make models weight the start more.
- To test this, the paper compares MPT-30B-Instruct with its base model MPT-30B (before instruction fine-tuning), using the same experimental setup as §2.

## 7. [[wiki/07-instruction-tuning-and-open-domain-qa-case-study|Instruction Tuning and the Open-Domain QA Case Study]]

**In one sentence:** The U-shaped position curve appears in sufficiently large models with or without instruction fine-tuning, and in an open-domain QA case study reader accuracy saturates long before retriever recall, so adding more than ~20 documents barely helps while raising latency and cost.

## Key points

- Instruction fine-tuning is not what causes the U-shape: both MPT-30B (base) and MPT-30B-Instruct show highest performance when relevant information is at the very beginning or very end of the context (Figure 10).
- MPT-30B-Instruct is uniformly better in absolute terms, and instruction fine-tuning shrinks the worst-case disparity (best vs. worst position) from nearly 10% in the base model to around 4%.
- For Llama-2, the U-shaped curve only appears in sufficiently large models: the 7B models are solely recency biased, while 13B and 70B show a U-shape (with or without supervised fine-tuning and RLHF).
- Llama-2 supervised fine-tuning plus RLHF slightly mitigates positional bias in the smaller 13B model but minimally affects the 70B model.
- In the open-domain QA case study (NaturalQuestions-Open, Contriever retriever fine-tuned on MS-MARCO), reader performance saturates long before retriever recall.
- Using more than 20 retrieved documents improves reader performance only marginally (~1.5% for GPT-3.5-Turbo, ~1% for Claude-1.3) while significantly increasing input length, latency and cost.
- The authors suggest effective reranking (pushing relevant information toward the start) or ranked list truncation (retrieving fewer documents when appropriate) as promising directions.
- The U-shape resembles the human serial-position effect (best recall of first and last list items), which is surprising because self-attention is technically equally capable of retrieving any token.

## 8. [[wiki/08-conclusion-and-references-a|References (middle section) and Figure 12]]

**In one sentence:** This chunk contains no conclusion or argument, only the middle of the reference list (Lee et al. 2019 through Wang et al. 2020) plus a plot, Figure 12, showing how six models score by answer position on the 20-document, unambiguous-question subset.

## Key points

- The chunk is mostly bibliography; the plan labelled it "Conclusion, limitations", but the text holds neither. It is the middle of the reference list, with a figure that landed in the middle of it.
- Figure 12 is titled "Language model performance on a unambiguous subset of questions." The setting is 20 total retrieved documents (~4K tokens, unambiguous questions).
- Figure 12 plots accuracy (y-axis, ticks 60, 65, 70, 75) against "Position of Document with the Answer" (x-axis: 1st, 5th, 10th, 15th, 20th).
- Six models are in the legend: claude-1.3, claude-1.3-100k, gpt-3.5-turbo-0613, gpt-3.5-turbo-16k-0613, mpt-30b-instruct, longchat-13b-16k.
- The chunk gives no data values for the curves, only the axes and legend, so no per-model numbers can be stated here.
- Section "B Random Distractors in Multi-Document QA" begins at the end of the chunk, with no body text yet.
- The references cluster around long-context modelling, retrieval-augmented LMs, and tool use: Press et al. on ALiBi and Shortformer, Sun et al. 2021 "Do long-range language models actually use long-range context?", Ram et al. 2023 on in-context retrieval-augmented LMs, and Schick et al. on Toolformer.

## 9. [[wiki/09-references-b-and-appendix|References (B) and Appendix: Robustness Checks]]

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

## 10. [[wiki/10-appendix-token-statistics|Appendix: Token Statistics and Full Multi-Document QA Results]]

**In one sentence:** The appendix lists how many tokens each model's prompts use for the QA and key-value tasks, and gives the full accuracy tables for multi-document QA, which show the best accuracy when the answer document is first (or last) and the worst in the middle.

## Key points

- Multi-document QA prompts grow roughly linearly: for GPT-3.5-Turbo, about 1475.6 tokens (10 docs), 2946.2 (20 docs) and 4419.2 (30 docs) on average.
- LongChat-13B (16K) needs the most tokens for the same prompts (1749.9 / 3464.6 / 5181.9 average; max 7729 at 30 docs), more than MPT-30B, GPT-3.5-Turbo and Claude-1.3.
- GPT-3.5-Turbo and Claude-1.3 have identical token statistics in every table, so the numbers are shared.
- Key-value (KV) retrieval prompts are much longer: from 3768.7 average tokens (75 pairs, GPT-3.5-Turbo) up to 21467.3 (300 pairs, LongChat-13B), with very small spread (stdev 19.1–50.7).
- With 10 documents, GPT-3.5-Turbo scores 76.8% when the answer is at index 0, but 61.2% at index 4 and 62.4% at index 9.
- With 20 documents, GPT-3.5-Turbo falls from 75.8% (index 0) to 53.8% (index 9), then recovers to 63.2% (index 19).
- With 30 documents, MPT-30B-Instruct has its lowest score, 49.0%, at index 14, and its highest, 54.1%, at index 29, with 51.6% at index 0.
- The extended-context versions (Claude-1.3 100K, GPT-3.5-Turbo 16K) match their standard versions to within about 0.3 points in the 10- and 20-document tables.

## The argument in five moves

1. Long context windows exist, but little is known about how well models actually use what is inside them.
2. A controlled multi-document QA test (move the one relevant passage, or add distractors) shows a U-shaped curve: accuracy is best at the start or end and worst in the middle, sometimes below the no-documents baseline.
3. Longer windows do not fix it: extended-context models match their standard versions, and even a simple key-value retrieval task shows the U-shape in most models.
4. Looking for causes, the paper finds encoder-decoder models robust only within their training length, query-aware placement fixing key-value retrieval but not QA, and instruction tuning not being the cause (base models and larger Llama-2 models show it too).
5. Robustness checks (unambiguous questions, random distractors, shuffled order, GPT-4, Llama-2) leave the pattern intact; the bias needs sufficiently large models.
6. In open-domain QA, reader accuracy saturates long before retriever recall, so more than ~20 documents adds cost and latency for little gain.
7. The practical lesson: put important information at the start or end, rerank or truncate retrieved lists, and don't assume a bigger window means better use.
