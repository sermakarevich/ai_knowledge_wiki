> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Introduction and Multi-Document QA Setup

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

---

## Abstract fragment (Figure 1)
The chunk begins mid-abstract: models are analyzed on multi-document question answering and key-value retrieval. Performance "can degrade significantly when changing the position of relevant information", so current models "do not robustly make use of information in long input contexts". It is often highest when relevant information occurs at the beginning or end and degrades in the middle, "even for explicitly long-context models".

Figure 1 (shown for gpt-3.5-turbo-0613 and its closed-book baseline, positions 1st, 5th, 10th, 15th, 20th; y-axis accuracy roughly 55–65): changing the location of the passage that answers the question gives a U-shaped curve, with primacy bias at the start and recency bias at the end.

## 1 Introduction
- Language models perform tasks via prompting: task specification and data go into a textual input context, and the model returns a completion. Contexts can hold thousands of tokens (legal or scientific documents, conversation histories, or retrieved documents from search engines and databases).
- Transformers need memory and compute that grow quadratically with sequence length, so models were often trained with small windows (512–2048 tokens). Hardware and algorithm improvements gave windows of 4096, 32K, and even 100K tokens, but it is unclear how these models use their contexts.
- Models tested: open (MPT-30B-Instruct, LongChat-13B (16K)) and closed (OpenAI GPT-3.5-Turbo, Anthropic Claude-1.3).
- If models used long contexts robustly, performance would be minimally affected by the position of relevant information.

### Multi-document QA findings
- Mimics the retrieval-augmented generation setup behind commercial generative search (e.g., Bing Chat). Controlled: (i) context length via the number of documents; (ii) position via document order.
- U-shaped curve (§2.3). GPT-3.5-Turbo with relevant info in the middle scores below its closed-book 56.1%.
- Extended-context models often match their standard counterparts (§2.3).

### Key-value retrieval
Models get JSON key-value pairs and must return the value for a key. Length is controlled by adding pairs, position by moving the relevant pair. Some models are perfect; others struggle with middle-positioned matches and keep the U-shape.

### Why it happens (§4)
| Factor | Finding |
|---|---|
| Encoder-decoder vs decoder-only | Encoder-decoder robust to position only within training-time sequence length; U-shape appears on longer sequences (§4.1) |
| Query-aware contextualization (query before and after documents/pairs) | Near-perfect on key-value; minimally changes multi-document QA trends (§4.2) |
| Instruction fine-tuning | Even base models show a U-shape |

### Trade-off and case study (§5)
> "prompting language models with longer input contexts is a trade-off—providing the language model with more information may help it perform the downstream task, but it also increases the amount of content that the model must reason over, potentially decreasing accuracy."

In open-domain QA, none or many of the top k documents may contain the answer. Retrieving from Wikipedia for NaturalQuestions-Open queries, model performance saturates long before retriever recall does; 50 instead of 20 documents gives only ~1.5% (GPT-3.5-Turbo) and ~1% (claude-1.3).

### Contribution
New evaluation protocols: to claim robust use of long context, show performance is minimally affected by position (e.g., minimal difference between best and worst case). Code and data are released (nelsonliu.me/papers/lost-in-the-middle).

## 2 Multi-Document Question Answering
Goal: see how models use input context by making controlled changes to context length and the position of relevant information.

### 2.1 Experimental setup
- Inputs: a question and k documents (e.g., Wikipedia passages); exactly one contains the answer, k − 1 are distractors.
- Data: NaturalQuestions-Open (historical Google search queries with human-annotated Wikipedia answers). The authors use the 2655 queries whose annotated long answer is a paragraph (not a list or table). Documents are Wikipedia passages of at most 100 tokens.
- Answer document: the Wikipedia paragraph with the annotated answer.
- Distractors: the k − 1 most relevant Wikipedia chunks per Contriever (fine-tuned on MS-MARCO; Izacard et al., 2021) that contain none of the annotated answers, presented in order of decreasing relevance.
- Position: reorder documents to move the answer document (Figure 3). Length: add or remove distractors (Figure 4).
- Metric: accuracy (following Kandpal et al., 2022 and Mallen et al., 2023), whether any correct answer appears in the predicted output.
- Prompt text (Figure 2 start): "Write a high-quality answer for the given question using only the provided search results (some of which might be irrelevant)."

### Footnotes
- Ambiguity in NaturalQuestions-Open means a few distractors may contain a reasonable answer; an unambiguous-question subset gave similar results (Appendix A).
- Random documents as distractors were also explored (Appendix B).
- Randomly ordering distractors (and saying so in the task description) gave the same trends (Appendix C).

**Covers:** Abstract (end), Figure 1, Section 1 Introduction, Section 2 start through 2.1 Experimental Setup and the start of Figure 2's prompt.
