> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Document Expansion by Query Prediction — In Plain Language

## What is this about?

Imagine a library filed only by the exact words inside each book.
You ask for "foods that lower blood sugar," but the best note only
says "cinnamon reduces blood sugar naturally," so you miss it.
That word gap is the problem this paper tackles.

Its fix is called doc2query. For every document, a computer guesses
"what questions could this document answer?" and glues those guessed
questions onto the document before filing it away.

A plain example from the paper:

- Original note: cinnamon reduces blood sugar levels when taken daily.
- Guessed question glued on: "does cinnamon lower blood sugar?"
- Your later query about foods and supplements matches the added
words, so the right document surfaces with an ordinary search engine.

In short: teach documents to advertise themselves in the language
of future questions, then search exactly as before.

## Why does it matter?

Search engines are torn between quality and speed. Smart neural models
are accurate but too slow to read every document for every question.
In practice, everyone runs a fast word-match first pass, usually BM25,
then lets a slow neural model re-check only the top 1,000 candidates.

Doc2query matters because it makes that fast first pass much better:

- No slow AI at question time. All smart work happens once, before
indexing. At search time everything runs as before.
- Alone, fast search gets close to slow neural rankers while staying
much faster: about 90 ms per query versus 50 ms for plain BM25, and
about seven times faster than a neural ranker scoring 3 points higher.
- With a strong re-ranker such as BERT, it reached the best-known
scores of its day: best on TREC CAR, near the top on MS MARCO.
- It gives the re-ranker a better shortlist: Recall in the top 1,000
rises from 85.3 to 89.3, so BERT has more correct answers to pull up.

Before this, document-side fixes were unpopular. The whole collection
must be re-filed each time the method changes, while query fixes happen
instantly at search time. Older studies even concluded query expansion
usually wins. This paper shows the document side can win when a neural
model does the expanding.

## How does it work?

Think of four steps: learn, guess, file, find.

1. Learn from examples. Collect many pairs of a real question and a
document known to answer it. Train a standard transformer, the base
2017 attention shape, to read document words and write a likely question.
2. Guess questions for every document. Ask the model to write 10 varied
questions per document with top-k random sampling, which beats plain
beam search. Paste them on with no markup separating old from new text.
3. File everything as usual. Index the longer documents with the Anserini
toolkit and rank with BM25. Optionally re-rank the top hits with BERT.
4. Find as before. User questions go to the same search engine, now over
the expanded index, and return better-ranked documents.

Practical details, in plain terms: text is split with the Moses tokenizer
plus subword pieces, cut to 400 tokens per document and 100 per question
to save memory. Ten guesses per document is the sweet spot: fewer gives
too little variety, more adds noise and drowns out the original. Training
ran on four graphics cards with batches of 4,096 tokens, up to 30 passes,
warmup plus decay, and early stopping when train-test quality drifts apart.

Why do the guesses help? Two complementary effects:

- Copying (about 69% of meaningful guessed words). The model repeats key
words such as Washington DC, River, or chromosome, telling the engine
those words matter more.
- Adding (about 31%). The model invents related words absent from the text,
such as weather or relationship, bridging synonyms and related ideas.

Each alone helps, from 18.4 to 18.8 or 19.7 on the MS MARCO score, but
together they reach 21.5. The classic query-side trick RM3 actually hurt
here, likely because these tasks reward precision and long documents hold
richer clues than short queries. Tests used MS MARCO (8.8M Bing passages,
~500K training pairs, MRR@10) and TREC CAR (Wikipedia paragraphs matched
to title-plus-section queries, ~3M training pairs, MAP).

## Where can this be used?

Anywhere people type short questions but answers use different words:

- Web and site search where per-question AI is too costly. Expanded
indexes give better first-page results from the same fast engine.
- Question answering over help centers and manuals, where the document
knows the answer but never phrases it as a question.
- Retrieval before generation in modern assistants: a better top-1,000
means the final reader sees more correct passages.
- Wikipedia-style lookup by title plus section, as in TREC CAR, where
queries are formal but paragraphs are informal.
- Noisy collections such as speech transcripts or multi-language search,
where document expansion historically helped most.
- Systems that already re-rank with a large model. Expansion cheaply
upgrades the candidate pool without changing the re-ranker.

It fits least well where queries are already long and precise, or where
re-indexing the whole collection is too expensive to repeat. Then
query-time tricks may still be simpler.

## Conclusions & takeaways

- Guess the questions, glue them on, search as before. A simple idea with
an off-the-shelf transformer beat years of mixed document-expansion results.
- Do the smart work before indexing: pay once at filing time, keep every
search fast, yet stay compatible with a later re-ranker.
- Gains come from emphasis plus vocabulary: repeat what matters, add what
is missing. Together they lift direct search and the re-ranker shortlist.
- Ten diverse guesses per document was best. More is not better; noise wins.
- On these precision-focused collections, expanding long documents beat
expanding short queries. Documents hold more signal to exploit.
- Built from open toolkits, the recipe is easy to copy: translation code,
a standard index, and a standard re-ranker.

## Jargon decoder

| Term | What it means in plain language |
| --- | --- |
| Vocabulary mismatch | You and the document use different words for the same thing, so word match misses it. |
| Document expansion | Adding helpful extra words to a document before filing it, so future questions find it. |
| Query expansion | Adding helpful extra words to the user's question at search time, the mirror image. |
| doc2query | This paper's method: predict questions a document could answer and glue them on. |
| Sequence-to-sequence transformer | A standard AI reader-writer: reads one text, writes another; here document in, question out. |
| BM25 | The classic fast word-match ranking formula for the first pass over millions of texts. |
| Re-ranking | A second, slower, smarter check that reorders only the top candidates. |
| MRR@10 | Main MS MARCO score: how high the first correct answer ranks within the top 10. |
| MAP | Main TREC CAR score: average quality across all correct paragraphs per query. |
| Top-k random sampling | Diverse guessing that samples among likely next words instead of one best path. |
