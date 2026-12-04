> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# SemEval-2025 Task 5: LLMs4Subjects - LLM-based Automated Subject — In Plain Language

## What is this about?

Imagine a giant science library with millions of books, reports, and theses.
Every item needs a few descriptive labels so readers can find it later.
This project asked: can AI do that labeling automatically?

The contest is called LLMs4Subjects, run as part of SemEval-2025.
Teams built systems that read a record's title and abstract, in English or German,
and suggested a ranked list of the best subject labels.

The labels come from the GND, the standard subject list used by German libraries.
It has hundreds of thousands of possible subjects, from Chemistry to Architecture.
Each record usually has only about 3 to 5 correct labels,
so picking the right few out of 200,000 options is genuinely hard.

The test data came from TIBKAT, the open-access catalog of Germany's
national library for science and technology.
The organizers filtered about 189,000 records with abstracts down to
about 123,000 German and English records.

They offered two tracks: "all-subjects" with the full 204,739-subject list,
and "tib-core" with a smaller 79,427-subject list covering 14 core
science and engineering fields.
Fourteen teams submitted systems, and twelve wrote up how they did it.

## Why does it matter?

Libraries are drowning in new material.
This one library alone adds around 15,000 new titles every month.
Today, 17 expert librarians covering 28 subjects do the labeling by hand,
reading titles, abstracts, and full texts.

That expert work is high quality but slow and labor-intensive.
A good automatic helper could draft the labels, speed up cataloging,
and make collections easier to search — without replacing the experts.

It also matters as a fair test.
Before this task, almost nobody had measured whether large language models
are actually better than older methods at library subject tagging.
This contest created a shared benchmark with open data, open scoring code,
and judging by both numbers and real librarians.

The human judging is the special part.
Beyond counting matches against old labels, librarians re-checked
122 records by hand, marking each suggestion correct, borderline, or wrong.
That catches good new labels the old catalog had missed.

## How does it work?

The input is simple: a title plus a short abstract.
The output is a ranked top-k list of subjects, ideally the best 5 to 20 guesses.

Most winning designs worked in three stages: find, reorder, polish.

First, find candidates.
Systems turned titles, abstracts, and subject names into number
representations (embeddings) and searched for the closest matches
with fast tools like Faiss or Milvus.
Some copied labels from the most similar already-cataloged records.

Second, reorder carefully.
A slower, more precise model (a cross-encoder) re-scored the top 100 or so
candidates. This step alone nearly doubled recall for one team.

Third, polish with a language model.
A small or large LLM filtered, re-ranked, or generated the final list,
sometimes using few-shot examples or synthetic training data.

Three tricks separated the winners.
Ensembles combined several models instead of trusting one.
Synthetic data used an LLM to invent extra training examples.
Multilingual models handled German and English in one shared space.

The headline result: the Annif team won the numbers race with an ensemble
of classic classifiers plus synthetic data, while the DNB-AI team won
the librarian-judged race with a pure ensemble of seven LLMs and
few-shot prompting — no fine-tuning at all.

## Where can this be used?

The most direct use is library cataloging help.
When a new book, thesis, article, or report arrives, the system proposes
20 candidate subjects and a librarian picks or corrects the best few.

The same pattern fits any large document collection: company reports,
government publications, university repositories, or open-access archives.
Anywhere humans now tag documents by hand from a fixed vocabulary,
a retrieve-then-rerank helper can draft the tags.

Because the systems handle two languages at once, they suit
multilingual collections where the label list itself is in one language
(here mostly German) but the documents arrive in several.

The code bases involved — Annif, OntoAligner, and the open task
repository with data and scoring scripts — make it easy to adapt
the approach to a different taxonomy or a different library.

One caution from the results: short theses were the hardest record type,
and tricky engineering fields like Traffic Engineering tripped up most teams.
Human review stays essential for those corners.

## Conclusions & takeaways

- Automatic subject tagging at this scale is feasible: top systems recovered
  more than half of the expected labels, and librarians judged many
  extra suggestions correct.
- There is no single winning recipe: classic ensembles with synthetic data,
  similar-record retrieval, and pure LLM ensembles all reached the top four.
- Small and clever often beats big and generic: well-tuned systems under
  8 billion parameters rivaled 72-billion and 130-billion-parameter giants,
  and a plain GPT-4o assistant baseline ranked below the participants.
- Retrieval plus reranking is the workhorse: fast embedding search followed
  by careful re-scoring beat using either step alone.
- Multilingual training works: German and English records scored similarly,
  so one shared model can serve both.
- Human judgment changes the ranking: the team ranked fourth on numbers
  finished first with librarians, because precision on the top guesses
  matters more in practice than recall at 50.
- The honest bottom line from the organizers: whether LLMs beat traditional
  methods is still debatable — which is why the planned second edition
  will focus on energy- and compute-efficient systems.

## Jargon decoder

| Term | What it means in plain words |
| --- | --- |
| Subject tagging | Attaching a few topic labels to a book or article so it can be found later |
| GND taxonomy | The official German-library list of allowed subject labels, with ~200,000 entries |
| TIBKAT | The catalog of Germany's national science-and-technology library used as test data |
| Top-k list | The system's best k guesses in ranked order, e.g. the top 5, 10, or 20 labels |
| Recall@k | Share of the true labels the system found inside its top-k guesses |
| Precision@k | Share of the system's top-k guesses that turned out correct |
| Embedding | A list of numbers capturing a text's meaning, so similar texts sit close together |
| Bi-encoder / cross-encoder | A fast searcher that finds rough candidates vs. a slow checker that re-scores them closely |
| RAG (retrieval-augmented generation) | Looking up similar records or subjects first, then letting the LLM decide using them |
| Fine-tuning | Extra training of a ready-made model on the library's own records and labels |
| Ensemble | Combining several models and averaging or voting their answers for a safer result |
| Synthetic data | Artificial training examples invented by an LLM to fill gaps in real training data |
