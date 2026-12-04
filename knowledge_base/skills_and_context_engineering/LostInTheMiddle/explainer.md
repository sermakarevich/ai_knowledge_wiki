> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Lost in the Middle: How Language Models Use Long Contexts — In Plain Language

## What is this about?

Modern AI chatbots can take in a very long input: a whole contract, a long chat history, or dozens of search results. The makers advertise this as "long context". But being able to *accept* a long text is not the same as being able to *use* it well.

This paper (Liu, Lin, Hewitt, Paranjape, Bevilacqua, Petroni and Liang, 2023) asks a simple question: if the one fact the model needs is hidden somewhere in a long input, does it matter where?

It does. The authors found a "U-shaped" pattern. Models answer best when the key fact is at the very start or the very end of the input. They answer worst when it sits in the middle.

Think of reading a long list of names and being asked later what was on it. You tend to remember the first few and the last few items. The middle blurs. The language models behave in a similar way.

## Why does it matter?

Many real products feed a model a pile of text and ask it to find the answer. Search assistants and "chat with your documents" tools do this. If the answer lands in the middle of the pile, the model may miss it.

The numbers show how serious this can be:

- GPT-3.5-Turbo's accuracy can drop by more than 20% depending only on where the right document sits.
- In the worst case, with 20 or 30 documents, it does *worse* than when given no documents at all. With no documents, it scores 56.1%.
- Models with a bigger "extended" window were not better at using the text. When the same input fit in both versions, their curves were nearly identical.

So a bigger window does not automatically mean better answers. It can also mean more cost and more delay for little gain.

## How does it work?

The authors ran controlled experiments. They changed one thing at a time.

**Test 1: multi-document question answering.**
- Each question came with several Wikipedia passages. Exactly one passage held the answer. The rest were distractors.
- The questions came from NaturalQuestions-Open (2,655 questions). The score was accuracy: does a correct answer appear in the model's reply?
- They moved the answer passage to different slots (1st, 5th, 10th, 15th, 20th) without changing anything else.
- They also added or removed distractors to change the total length.

**Test 2: key-value retrieval.**
- This is a deliberately simple task. The model gets a list of random ID pairs, like a JSON dictionary, and must return the value for one key.
- Random IDs remove any meaning that could help the model guess.
- Some models, such as Claude-1.3, did this almost perfectly. Others still showed the U-shape, even though the task only needs an exact match.

**Models tested.** They tried open models (MPT-30B-Instruct, LongChat-13B) and closed ones (GPT-3.5-Turbo, Claude-1.3). Later checks added GPT-4 and Llama-2.

**Why does it happen?** The authors looked at three possible causes. These were early checks, not final proof.

| Possible cause | What they found |
|---|---|
| Model design (decoder-only vs encoder-decoder) | Encoder-decoder models were fairly steady, but only for inputs up to the length they were trained on. Longer inputs brought the U-shape back. |
| Putting the question both before and after the documents | Key-value retrieval became near-perfect. Document question answering barely changed. |
| Instruction tuning (extra training to follow instructions) | Not the cause. Base models also show the U-shape. Tuning only narrowed the gap, from nearly 10% to about 4% for MPT-30B. |

Size also matters. In Llama-2, the 7B model only favoured the end of the input. The 13B and 70B models favoured both start and end.

**Robustness checks.** The pattern survived unambiguous questions, random distractors, shuffled document order, and GPT-4.

**Case study.** The authors also tested a standard "retrieve then read" setup. Going from 20 to 50 retrieved documents helped only about 1.5% for GPT-3.5-Turbo and about 1% for Claude-1.3. The retriever found more answers, but the reader could not use them.

## Where can this be used?

- **Retrieval-augmented generation (RAG).** Put the best passages first or last. Rerank results so the most relevant come at the edges.
- **Cutting retrieved lists.** Do not stuff in 50 documents when 20 give nearly the same accuracy. You save cost and wait time.
- **Prompt design.** Place key instructions and key facts at the start or end of a long prompt. For simple lookups, repeating the question before and after the data helps.
- **Evaluating new models.** The paper gives a test recipe: move the key fact around and check how much the score changes. A model uses its context robustly only if best and worst positions differ very little.
- **Agent and chat tools.** Long histories and tool outputs can bury important details, so keep them short and tidy.

## Conclusions & takeaways

1. A long window does not guarantee good use of it. Position matters a lot.
2. Models favour the beginning (primacy) and the end (recency) of the input, and lose track of the middle.
3. Longer-context versions of a model were not better at this than the standard ones.
4. Instruction tuning is not the root cause. Model size and design play a role, but the full explanation is still open.
5. More documents are not always better. Returns drop off after roughly 20.
6. Practical advice: rerank, truncate, and put the important text at the edges.

**Limits to keep in mind.**
- The experiments used 2023 models. Newer models may behave differently, and the paper does not say they do not.
- The tests were mostly question answering from Wikipedia and a toy retrieval task.
- The causes were only studied in preliminary form.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Context window | The amount of text a model can read at once. It covers your question plus any documents you paste in. |
| Long-context model | A model built to accept very long inputs, such as tens of thousands of words. |
| U-shaped curve | A graph where accuracy is high at the start, drops in the middle, and rises again at the end. |
| Primacy bias | Favouring information that comes first. |
| Recency bias | Favouring information that comes last. |
| Distractor | A passage that looks relevant but does not contain the answer. |
| Closed-book | Answering with no documents at all, from memory only. |
| Key-value retrieval | A simple lookup test: given a list of ID pairs, return the value that matches one key. |
| Query-aware contextualization | Putting the question both before and after the documents, so the model reads them knowing what to look for. |
| Instruction fine-tuning | Extra training that teaches a model to follow written instructions. |
| Retriever / reader | The retriever finds documents. The reader is the model that writes the answer from them. |
| Reranking | Reordering retrieved documents so the best ones come first. |
