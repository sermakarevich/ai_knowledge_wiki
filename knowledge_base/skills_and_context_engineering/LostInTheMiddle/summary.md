# Lost in the Middle: How Language Models Use Long Contexts

**Paper:** [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172) — arXiv, July 2023

## Human Readable TL;DR

Think of a language model reading a long stack of papers before answering a question: it pays close attention to the first few pages and the last few pages, and it skims the pile in between. This paper shows that this really happens. When the one useful passage sits in the middle of a long input, the model's answers get much worse, sometimes worse than if it had been given no documents at all. Giving a model a bigger "desk" (a longer context window) does not fix this, because it still does not read the extra space any better. In practice this means that more retrieved documents is not always better, and it matters where you put the important one.

## TL;DR

The authors test how well language models use long inputs by moving a single relevant piece of information to different positions. They use two tasks: multi-document question answering built from NaturalQuestions-Open (one answer document among 10, 20 or 30 passages), and a synthetic key-value retrieval task with random UUIDs. Accuracy follows a U-shaped curve: highest when the relevant item is at the very start (primacy bias) or the very end (recency bias), and lowest in the middle. GPT-3.5-Turbo can lose more than 20 points depending on position, and at 20 and 30 documents its worst case falls below its closed-book score of 56.1%. Extended-context models (GPT-3.5-Turbo 16K, Claude-1.3 100K) are nearly identical to their standard versions when the input fits in both. Encoder-decoder models are robust only within their training length, putting the query before and after the data fixes key-value retrieval but not QA, and instruction tuning is not the cause of the U-shape. In an open-domain QA case study, reader accuracy saturates long before retriever recall: going from 20 to 50 documents adds only about 1.5% (GPT-3.5-Turbo) and about 1% (Claude-1.3).

---

## Problem & Motivation

Language models are used by putting both the task and the data into a text input, and that input can now hold thousands of tokens: legal or scientific documents, long chat histories, or documents returned by a search engine or database. Transformers need memory and compute that grow quadratically with input length, so early models were trained on windows of only 512 to 2048 tokens. Better hardware and algorithms have since pushed windows to 4K, 32K and even 100K tokens. The open question is whether models actually use all of that space. Many long-context efforts judge models by perplexity on web text, which the authors note says little about whether a model can find and use a specific fact deep inside the input.

The authors argue that a model uses its context robustly only if its performance is barely affected by where the relevant information sits. This matters in practice because retrieval-augmented systems, such as generative search tools like Bing Chat, paste several retrieved documents into the prompt and hope the model uses the right one. The paper frames longer context as a trade-off: more information may help, but it also gives the model more content to reason over, which may lower accuracy.

## Main Original Ideas

1. **Position as a controlled variable.** Instead of only asking whether a model can handle long inputs, the paper holds the content fixed and moves only the position of the relevant passage, by reordering documents. Length is varied separately by adding or removing distractors. This isolates how position, rather than content or length alone, changes accuracy, and the same prompt and desired answer are kept in every variant.

2. **Multi-document QA as a retrieval-augmented testbed.** Each input holds a question and k Wikipedia passages (at most 100 tokens each), exactly one of which contains the answer. The other k − 1 are the most relevant passages found by Contriever that contain no annotated answer. The data are 2655 NaturalQuestions-Open queries, scored by whether any correct answer appears in the output. Closed-book (no documents) and oracle (only the answer document) settings give a floor and a ceiling.

3. **Synthetic key-value retrieval as a minimal test.** The model gets a JSON object with k random UUID keys and values and must return the value for one key. Removing natural-language meaning leaves only exact token matching. If a model fails here, it cannot be blamed on hard reasoning.

4. **A robustness standard for long-context claims.** The paper proposes that to claim robust long-context use, a model should show a minimal gap between its best-case and worst-case position, and releases code and data for this protocol.

5. **Probing the causes.** Three factors are tested: architecture (decoder-only against encoder-decoder, using Flan-T5-XXL and Flan-UL2), query-aware contextualization (placing the query both before and after the data so a decoder-only model reads the documents already knowing the question), and instruction fine-tuning (MPT-30B against MPT-30B-Instruct, plus Llama-2 at 7B, 13B and 70B with and without SFT and RLHF).

6. **Context size versus retriever recall.** A case study compares retriever recall with reader accuracy as the number of retrieved documents k grows from 5 to 50, to show whether extra documents are actually used.

## Key Findings

**The U-shape.** Across MPT-30B-Instruct, LongChat-13B (16K), GPT-3.5-Turbo and Claude-1.3, accuracy is highest when the answer document is first or last, and drops when it is in the middle. GPT-3.5-Turbo's accuracy swings by more than 20% depending on position. In the appendix tables, for 20 documents it goes from 75.8% with the answer first to 53.8% at position 10, and recovers to 63.2% at the end. With 20 and 30 documents, the middle-position score is below the closed-book score of 56.1%, so adding the right document in the wrong place is worse than giving no documents. Oracle accuracy for the same model is 88.3%, which shows how much is lost to position.

**Longer windows do not help by themselves.** When 10 or 20 documents fit in both GPT-3.5-Turbo and its 16K version, the two position curves nearly overlap. Claude-1.3 and Claude-1.3 (100K) also match each other closely, to within about 0.3 points in the appendix tables.

**Key-value retrieval.** Claude-1.3 and Claude-1.3 (100K) are nearly perfect at 75, 140 and 300 pairs. The other models struggle at 140 and 300 pairs even though the task is only exact matching, and GPT-3.5-Turbo, its 16K version and MPT-30B-Instruct do worst when the key is in the middle. LongChat-13B (16K) behaves differently in the 140-pair setting; when the key is at the start it often writes code to retrieve it instead of giving the value.

**Architecture.** Encoder-decoder models are robust within their training-time length: Flan-UL2 shows only a 1.9% gap between best and worst position inside its 2048-token window. Beyond that length they show the same U-shape, and Flan-T5-XXL degrades more as inputs get longer. The authors suggest a bidirectional encoder can read each document in light of the later ones.

**Query-aware contextualization.** Placing the query before and after the data makes key-value retrieval near-perfect for all models (the worst case without it was 45.6%, and GPT-3.5-Turbo 16K reaches perfect accuracy at 300 pairs). On multi-document QA it barely changes the trend: a small gain when the answer is first and a small loss elsewhere.

**Instruction tuning is not the cause.** Both MPT-30B (base) and MPT-30B-Instruct have a U-shape. Instruction tuning raises accuracy and cuts the best-to-worst gap from nearly 10% to about 4%. For Llama-2, the 7B models are only recency-biased, while 13B and 70B show the full U-shape. SFT with RLHF slightly softens the bias at 13B and has little effect at 70B. The authors suggest that earlier work missed primacy bias because it studied models under 1B parameters.

**Robustness checks.** The U-shape remains with an unambiguous subset of questions, random Wikipedia distractors (higher accuracy, but still a drop, so the problem is not only spotting relevant documents), shuffled document order with a prompt that says the order is random, and GPT-4 (8K), which scores higher than every other model but still shows the curve.

**More documents, little gain.** Reader accuracy flattens long before retriever recall. Using more than 20 documents gives about 1.5% for GPT-3.5-Turbo and about 1% for Claude-1.3, while input length, latency and cost go up. The pattern resembles the human serial-position effect, which is surprising because self-attention can in principle reach any token equally.

## Suggestions & Future Directions

The authors point to practical steps for systems that feed retrieved documents to a model. Reranking can move the most relevant material toward the start of the prompt, where models use it best, and ranked-list truncation can retrieve fewer documents when more would not help. Because extra documents add cost and latency for tiny accuracy gains, the right amount of context depends on the task and should be measured, not assumed.

For research, the paper offers its two tasks and the best-versus-worst-position standard as evaluation tools for new long-context models, and notes that perplexity alone is a poor proxy for precise access to long inputs. The causal study is described as preliminary: the effects of architecture, query placement and fine-tuning are only partly explained, and a fuller account of why the middle is neglected is left open. The experiments use greedy decoding only, and other decoding methods are left to future work. Full GPT-4 runs on all experiments were skipped because of an estimated cost above $6000, so GPT-4 results cover only a subset.

## Authors & Institutions

Nelson F. Liu (Stanford University, lead author, contact nfliu@cs.stanford.edu), Kevin Lin (University of California, Berkeley), John Hewitt (Stanford University), Ashwin Paranjape, Michele Bevilacqua and Fabio Petroni (all Samaya AI), and Percy Liang (Stanford University). Code and data are released at nelsonliu.me/papers/lost-in-the-middle.
