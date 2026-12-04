> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Precise Zero-Shot Dense Retrieval without Relevance Labels — In Plain Language

## What is this about?

This paper tackles a simple but hard problem: how do you build a good
search engine when you have no examples of "this query matches that document"?

Most modern search systems learn from thousands or millions of judged
query-document pairs. Without those labels, they struggle. The paper proposes
a workaround called HyDE, short for Hypothetical Document Embeddings.

The core idea is disarmingly simple. Instead of trying to match a short,
vague query directly against documents, first ask a large language model
to imagine what an ideal answer would look like — then search for real
documents that resemble that imagined answer.

No models are trained or fine-tuned in this process. Both the generator
and the search encoder are used exactly as they are, off the shelf.

## Why does it matter?

Good search usually depends on relevance labels: humans (or click logs)
telling the system which documents answered which queries.

That dependence is a bottleneck because:

- Collecting judged pairs is slow and expensive, especially for new topics,
  new languages, or specialized collections such as science or finance.
- The most common large training set, MS-MARCO, cannot always be assumed
  to exist for a new task, and it restricts commercial use.
- A model trained on one big dataset often transfers poorly to very
  different tasks, from fact-checking to argument retrieval.

The paper shows that HyDE substantially beats the best label-free retriever
of its time (Contriever) and performs comparably to models that did see
relevance labels — across web search, low-resource tasks, and several
languages, including Swahili, Korean, and Japanese.

In practical terms, that means a new search system can start out strong
on day one, before any usage logs or judgments exist.

## How does it work?

HyDE splits retrieval into two jobs: imagining, then matching.

**Step 1 — Imagine a hypothetical document.**

Give an instruction-following language model (for example InstructGPT)
a short instruction plus the query, such as:

> "Please write a passage to answer the question. Question: how long does
> it take to remove a wisdom tooth? Passage:"

The model writes a plausible passage. It may get facts wrong — dates,
numbers, or details can be invented. That is expected and acceptable,
because the passage is only a sketch, not the final answer.

Different tasks get different instructions: write a scientific passage for
a science claim, a counter-argument for a debate passage, a financial
article for a finance question, a news passage for a news topic, or a
passage in Swahili, Korean, Japanese, or Bengali for those languages.

**Step 2 — Ground the sketch in the real collection.**

An unsupervised contrastive encoder (for example Contriever) turns every
real document into a vector — a list of numbers capturing what the document
is about. It turns the hypothetical passage into a vector the same way.

Retrieval is then just a similarity search: find the real documents whose
vectors sit closest to the hypothetical vector, using inner-product
similarity with a standard fast index (MIPS).

The encoder acts like a lossy compressor. It keeps the general topic and
relevance pattern but drops fine details, so the invented specifics in the
hypothetical passage are mostly filtered out. What remains points to the
right neighborhood of the collection, where genuinely similar real
documents live.

Notably, the system never computes a query-to-document relevance score
directly. It replaces that hard matching problem with one generation task
plus one document-to-document similarity task.

Bigger instruction-following models help more: a 175-billion-parameter
GPT model helps more than a 52-billion or 11-billion model. Weaker models
still improve an unsupervised encoder, but they can slightly hurt an
already fine-tuned encoder.

## Where can this be used?

Any setting where you need search before you have training data:

- **New search products:** launch with HyDE-level quality on day one, then
  gradually replace it with a supervised retriever as query logs accumulate.
- **Rare and emerging queries:** keep HyDE as a fallback for the long tail
  that supervised models see too seldom to learn well.
- **Low-resource tasks:** science fact-checking, debate search, finance
  questions, entity and news search — all tested in the paper with strong
  gains over the unsupervised baseline.
- **Multilingual search:** languages with few or no judged collections,
  such as Swahili, Korean, Japanese, and Bengali in the paper's tests.
- **Restricted or commercial settings:** places where MS-MARCO-style data
  cannot be assumed or legally reused.

The intended deployment story is a handoff: HyDE serves everything at the
start, and over time common queries move to a supervised model while HyDE
keeps handling the uncommon ones.

## Conclusions & takeaways

- Relevance matching can be delegated from score-fitting to text
  generation: let the language model sketch an answer, then match sketches
  to real documents.
- Hallucinated details in the sketch are tolerable because the encoder's
  dense bottleneck filters them out during grounding.
- HyDE beats plain unsupervised retrieval by large margins, beats classic
  keyword search (BM25) on nearly every tested collection, and rivals
  supervised models — all without relevance labels or training.
- The approach uses standard fast vector search, needs no special index,
  and adapts to new tasks just by changing the instruction sentence.
- Open question the authors raise: if generation captures relevance this
  well, is a numeric relevance score just a side effect of language
  understanding — and will even a simple retriever suffice as language
  models keep improving?

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Dense retrieval | Searching by meaning (vectors) rather than by exact shared words. |
| Relevance labels | Examples of which documents answered which queries, used for training. |
| Zero-shot / unsupervised | Working with no training examples for the task at hand. |
| HyDE | Hypothetical Document Embeddings: search via an imagined answer document. |
| Instruction-following LM | A language model trained to obey written instructions on new tasks. |
| Contrastive encoder | A model that turns documents into vectors so similar texts sit near each other. |
| Embedding vector | A list of numbers summarizing what a text is about. |
| Inner product / MIPS | A fast math score for "how close are these two vectors", scaled to huge collections. |
| BM25 | The classic keyword-matching search baseline. |
| Contriever | A label-free dense retriever that HyDE builds on and improves. |
| Transfer learning setup | Training on one big labeled set (MS-MARCO) and testing on new tasks. |
| Generative retrieval | An alternative that generates document IDs directly instead of searching vectors. |
