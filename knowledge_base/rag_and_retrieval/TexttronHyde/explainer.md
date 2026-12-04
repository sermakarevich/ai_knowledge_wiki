> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# texttron/hyde — In Plain Language

## What is this about?

This project is a small toolkit for a search trick called HyDE.
The full idea comes from the paper "HyDE: Precise Zero-Shot
Dense Retrieval without Relevance Labels".
In normal search, you type a short question and the system
tries to match it against long documents.
Short questions and long documents often "sound" different,
so plain similarity search can miss the right answer.
HyDE flips the problem around: instead of searching with
the short question directly, it first asks a large language
model to imagine an answer.
That imagined answer is fictional and may contain mistakes,
but it looks like a real document in style and length.
The system then searches for real documents that resemble
that imagined document.
The repository is the runnable code for that idea,
with a demo notebook and an evaluation notebook.

## Why does it matter?

Training a good search engine usually needs labeled examples:
someone must read many questions and mark which documents
count as correct answers.
That labeling is slow, expensive, and hard to repeat for
every new topic or language.
HyDE needs none of those labels.
It works "zero-shot", meaning it can start on a new task
without any task-specific training data.
According to the project description, it clearly beats
the underlying unsupervised search engine across tasks
and languages.
So you get better search quality without paying for
a large annotation effort.
That is useful whenever you have many documents, little
labeled data, and a powerful language model available.

## How does it work?

Think of HyDE as an assembly line with four stations:
Promptor, Generator, Encoder, and Searcher.
A query goes in one end, and matching documents come out the other.
Step 1: pick the right instructions. The Promptor holds a short
template for each kind of task. For web search it says, roughly:
"Write a passage that answers this question." There are eight
built-in templates, including scientific claims, financial questions,
news topics, COVID questions, and multilingual search.
An unknown task simply raises a not-supported error.
Step 2: imagine some answers. The Generator sends that instruction
plus your question to a large language model such as GPT-3 or Cohere.
By default it asks for eight imagined passages of up to about
512 tokens each. The OpenAI version can also rank drafts by internal
confidence scores and return the best ones first.
Step 3: turn words into numbers. The Encoder converts the original
question and every imagined passage into numeric lists called embeddings,
then averages them into one list called the HyDE vector.
In the demo it has 768 numbers with shape (1, 768).
Because it mixes the real question with several imagined answers,
it captures more detail than the question alone.
Step 4: find the nearest neighbors. The Searcher compares the HyDE
vector against a large prebuilt Contriever index of real passages.
The closest matches are returned as results. One helper call chains
the whole pipeline: prompt, generate, encode, and search.

## Where can this be used?

The demo shows the classic case: web-style question answering.
You ask something like "how long does it take to remove a wisdom tooth",
the system imagines an explanatory passage, then pulls back ten
real passages that look similar.
The same pattern fits scientific fact-checking: give it a claim,
it imagines a paper passage that supports or refutes it, then finds
real scientific passages nearby.
It also fits debate help, financial advice search, entity lookup,
news-topic search, COVID literature search, and multilingual search.
The evaluation notebook shows another use: benchmarking. It runs plain
search over a standard test collection, writes a top-1000 ranking file,
scores it, then repeats the process with HyDE turned on.
Any team with an unlabelled collection, a prebuilt dense index,
and a language-model key can copy that pattern for their own domain.

## Conclusions & takeaways

HyDE is a workaround for the vocabulary mismatch problem: short queries
are hard to match, so invent a fake long document and match on that instead.
The code itself is tiny: prompt selection, text generation, embedding average,
and nearest-neighbor lookup.
Its power comes from combining two strengths: the writing ability of
a large language model and the matching ability of an unsupervised retriever.
The tradeoff is cost and setup: you need a model key, a downloaded index,
and several model calls per question.
Use it when you have no labeled training data but you do have compute
budget and a good generator.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| HyDE | Search by imagined document: invent a fake answer, then find real documents like it. |
| Zero-shot | Works on a new task with no labeled training examples for that task. |
| Dense retrieval | Search by comparing numeric meaning-lists instead of matching exact words. |
| Embedding / vector | A long list of numbers that represents the meaning of a text. |
| Contriever | The unsupervised model used here to turn text into embeddings. |
| FAISS index | A fast library for finding the closest numeric lists among millions of documents. |
| Promptor | The part that picks the instruction template based on the task. |
| Generator | The part that calls a language model to write the imagined passages. |
| Encoder | The part that turns the question plus drafts into numbers and averages them. |
| Searcher | The part that looks up the closest real documents for the HyDE vector. |
| Relevance judgment | A human label saying which document answers which question. |
| TREC DL19 | A standard public test collection used here to measure search quality. |
