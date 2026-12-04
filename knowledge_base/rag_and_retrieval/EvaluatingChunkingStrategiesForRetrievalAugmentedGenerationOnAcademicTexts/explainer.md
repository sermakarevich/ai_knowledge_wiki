> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Evaluating Chunking Strategies for Retrieval-Augmented Generation on Academic Texts — In Plain Language

## What is this about?

This paper asks a practical question: when you build a chatbot that answers
questions from long academic documents, does it help to split those documents
in a "smart," meaning-based way?

The setup is Retrieval-Augmented Generation (RAG). Instead of relying only on
what a language model memorized during training, you store pieces of real
documents in a search index, fetch the most relevant pieces for each question,
and let the model answer from those pieces.

Because a whole thesis is far too long to feed into a model at once, you must
first cut it into chunks. The study compares three ways of cutting:

- Fixed-size chunking: cut every 150 words, with a 15-word overlap.
- Recursive chunking: cut at natural breaks first (paragraphs, line breaks,
  sentences), then split further until each piece is about 150 words.
- Cluster-based semantic chunking: group sentences that mean similar things,
  even if they sit far apart, aiming for more coherent chunks.

The test bed is thirteen academic theses (roughly 10,000–27,000 words each,
median around 16,000), plus ten questions: five general ones (author, title,
supervisors) and five specific to each thesis.

## Why does it matter?

Anyone building a document assistant, library search, or company knowledge
base faces the same choice: how should long files be sliced before indexing?

Good slicing should improve both retrieval (finding the right passage) and the
final answer. Bad slicing buries the answer across fragments or drowns it in
irrelevant text, and the model then guesses or hallucinates.

Semantic chunking sounds appealing — keep related ideas together — but it costs
extra computing power. This paper checks whether that extra cost actually pays
off on long, structured academic writing, and it honestly reports where the
popular automatic evaluation toolkit (RAGAs) itself becomes unreliable.

## How does it work?

Think of the pipeline as a small factory line, run separately for each thesis:

1. Load one thesis and split it with one of the three strategies.
2. Turn each chunk into a number (an embedding) and store it in a vector index.
3. For each question, retrieve the most similar chunks.
4. Ask a small generator model (llama3.2:3b) to answer from the question plus
   the retrieved chunks.
5. Score the result with a second, larger evaluator model (deepseek-r1:8b).

The semantic chunker works like this: split text into sentences, embed each
sentence with the all-MiniLM-L6-v2 model, then merge nearby-in-meaning
sentences with single-linkage clustering. Its settings were a target of
3 sentences per chunk, a slack factor of 1.2, a distance threshold of 0.5,
and a positional/semantic balance of 0.25.

Quality is measured with two combined scores:

- Context F1: did we fetch passages that are semantically relevant? It blends
  recall (did we find what was needed?) and precision (did we avoid junk?),
  without requiring hand-labeled "correct" chunks.
- Answer Quality Score (AQS): the harmonic mean of faithfulness (what share
  of the answer's claims are supported by the fetched text?) and answer
  relevancy (does the answer actually address the question?).

A harsh property of AQS: a confident, on-topic answer that is not grounded in
the retrieved text gets dragged down, because low faithfulness sinks the mean.

The whole experiment ran on modest hardware (16 GiB VRAM), which is part of
the point: what breaks when you evaluate RAG the affordable way?

## Where can this be used?

The lessons transfer to any RAG system over long, formatted documents:

- University libraries and thesis portals answering "who supervised this?" or
  "what method did chapter 4 use?"
- Company wikis, manuals, legal files, and medical records where boilerplate
  front matter (title pages, tables of contents) can pollute search.
- Teams choosing between simple and fancy chunking under a compute budget.
- Teams using LLM-based judges (like RAGAs) instead of expensive human rating,
  and needing to know the failure modes — here faithfulness scoring failed
  in 44% of runs, leaving only about 55% of samples usable for AQS.

The paper's caution applies broadly: cleanup of headers, dot leaders
("Chapter 1 ...... 5"), and other formatting leftovers matters as much as
the chunking algorithm, especially for generic questions.

## Conclusions & takeaways

- On general questions about the preliminaries (title, author, supervisors),
  retrieval collapsed: median Context F1 was 0 for all three chunkers,
  largely because leftover formatting artifacts polluted the index.
- On thesis-specific questions, recursive chunking did best (median Context
  F1 around 0.5), fixed-size was next (around 0.3), and cluster-based
  semantic chunking was poor though slightly less flat than on general
  questions.
- Answer quality was limited on general questions and only moderate on
  specific ones — and even the decent-looking answers must be read with
  caution, given how often faithfulness could not be computed.
- Across all tested settings, cluster-based semantic chunking gave no
  consistent improvement over the simpler methods, while adding computing
  complexity.
- Simpler strategies were more reliable overall, but none was truly reliable;
  the best choice depended on the document.
- Future work suggested: try other clustering methods and bigger embedders,
  switch to ID-based recall with a cleaner question set, and check RAGAs
  scores against human judgment to separate real retrieval failures from
  metric quirks.

Bottom line: fancier chunking is not automatically better. On long academic
texts with this modest setup, careful cleaning plus a format-aware simple
splitter beat the semantically clever but costly option.

## Jargon decoder

| Term | What it means in plain words |
| --- | --- |
| Retrieval-Augmented Generation (RAG) | Answering by first searching your documents, then letting the model write from what was found. |
| Chunking | Cutting a long document into small pieces a model and search index can handle. |
| Fixed-size chunking | Cutting every N words, with a little overlap so ideas are not sliced cleanly in half. |
| Recursive chunking | Cutting at natural breaks (paragraphs, sentences) first, then splitting big pieces further. |
| Semantic / cluster-based chunking | Grouping sentences that mean similar things into one chunk, even if far apart. |
| Embedding | Turning text into a list of numbers so similar meanings sit close together. |
| Vector database | A search index that finds chunks by meaning-similarity rather than exact keywords. |
| Context F1 | A combined grade for "did we fetch the right passages and avoid the wrong ones?" |
| Faithfulness | What share of the answer's claims is actually backed up by the fetched text. |
| Answer relevancy | Does the answer speak to the question asked, rather than wandering off? |
| Answer Quality Score (AQS) | One grade blending faithfulness and relevancy; low grounding sinks the score. |
| RAGAs | An automatic toolkit that uses one language model to grade another one's RAG answers. |
