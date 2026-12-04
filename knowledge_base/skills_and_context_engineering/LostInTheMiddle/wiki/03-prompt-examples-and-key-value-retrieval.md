> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Prompt Examples and Models Tested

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

---

## Example task (Figure 2)
Input context (abridged in the figure):

> Document [1](Title: Asian Americans in science and technology) Prize in physics for discovery of the subatomic particle J/ψ. Subrahmanyan Chandrasekhar shared...
> Document [2](Title: List of Nobel laureates in Physics) The first Nobel Prize in Physics was awarded in 1901 to Wilhelm Conrad Röntgen, of Germany, who received...
> Document [3](Title: Scientist) and pursued through a unique method, was essentially in place. Ramón y Cajal won the Nobel Prize in 1906 for his remarkable...
>
> Question: who got the first nobel prize in physics
> Answer:

Desired answer: Wilhelm Conrad Röntgen. The document with the answer is bolded in the figure for clarity (Document [2]).

## Varying position and length (Figures 3 and 4)
| Figure | What changes | Example | Effect on desired output |
|---|---|---|---|
| 3 | Position of the relevant document | "List of Nobel laureates in Physics" is Document [1] in one prompt and Document [2] in the other; "Asian Americans in science and technology" swaps with it | None |
| 4 | Input context length | Left: 3 documents. Right: 5 documents, adding "Norwegian Americans" and "Maria Goeppert Mayer" | None |

Both prompts use the same instruction, question, and desired answer "Wilhelm Conrad Röntgen".

## Related setup
Ivgi et al. (2023) compare QA performance when the relevant paragraph is placed (i) at the beginning of the input or (ii) at a random position. They find encoder-decoder models have significantly higher performance when relevant information is at the start. The present work studies finer-grained position changes.

## 2.2 Models
- Several state-of-the-art open and closed language models are analyzed.
- Greedy decoding is used; other decoding methods are left to future work.
- A standard set of prompts is used for each model (Figure 2).

### Open models
| Model | Context | Details |
|---|---|---|
| MPT-30B-Instruct | 8192 tokens max | Pre-trained on 1 trillion tokens with 2048-token sequences, then a sequence length adaptation phase on 50 billion tokens with 8192-token sequences; uses ALiBi (Press et al., 2022) for positional information |
| LongChat-13B (16K) (Li et al., 2023) | 16384 tokens | Extends LLaMA-13B (Touvron et al., 2023a) from 2048 to 16384 tokens using condensed rotary positional embeddings, then fine-tunes with 16384-token sequences |

### Closed models
The OpenAI API is used for GPT-3.5-Turbo (the chunk ends mid-sentence; further closed models are described in the next chunk).

## Results (Figure 5)
Accuracy (y-axis roughly 50-75) against the position of the document with the answer, in three panels:

| Panel | Total retrieved documents | Approx. tokens | Positions on x-axis |
|---|---|---|---|
| Left | 10 | ~2K | 1st, 5th, 10th |
| Middle | 20 | ~4K | 1st, 5th, 10th, 15th, 20th |
| Right | 30 | ~6K | 1st, 5th, 10th, 15th, 20th, 25th, 30th |

Models plotted: claude-1.3, claude-1.3-100k, gpt-3.5-turbo-0613, gpt-3.5-turbo-16k-0613, mpt-30b-instruct, longchat-13b-16k.

Verbatim caption: "The effect of changing the position of relevant information (document containing the answer) on multi-document question answering performance. Lower positions are closer to the start of the input context. Performance is highest when relevant information occurs at the very start or end of the context, and rapidly degrades when models must reason over information in the middle of their input context."

Note: the plan lists this page as covering the key-value retrieval task, but the key-value task does not appear in this chunk.

**Covers:** Figures 2-5 and Section 2.2 (Models) of the paper: the multi-document QA example prompt, position and length modulation, open and closed models, and the position-effect results.
