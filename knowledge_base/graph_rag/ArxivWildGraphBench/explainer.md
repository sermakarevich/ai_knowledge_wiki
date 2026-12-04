> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# WildGraphBench: Benchmarking GraphRAG with Wild-Source Corpora — In Plain Language

## What is this about?

Imagine asking an AI assistant a question it cannot answer from memory alone.

The usual fix is called RAG: the system searches some documents, reads
the best matches, and then writes an answer grounded in what it found.

GraphRAG goes one step further. Instead of treating documents as a flat
pile of text chunks, it builds a map — a graph of people, places, events,
and how they connect — and then walks that map to pull together clues
scattered across many documents.

The problem is how we test these systems. Most existing tests use short,
tidy passages that were pre-trimmed for the question. That turns a hard
research task into a simple lookup-and-stitch exercise.

WildGraphBench is a tougher, more realistic exam. It takes Wikipedia
articles as the "answer key" and the messy web pages those articles cite —
news sites, blogs, PDFs, government pages, books — as the library the
system must search.

In numbers: about 1,197 questions across 12 broad topics such as Culture,
People, Health, and Technology. They come in three difficulty levels:

- Single-fact (667 questions): one cited sentence, one source. Example: what
  is Trump's birth order in his family? Answer: the fourth child.
- Multi-fact (191 questions): one statement that truly needs at least two
  sources combined. Example: which college degree did Trump earn, where facts
  from two references must be joined.
- Summary (339 questions): describe a whole section, such as Trump's family,
  covering many statements and many references at once.

## Why does it matter?

Real questions rarely live in one clean paragraph. A doctor, journalist, or
analyst must combine fragments from long, noisy, partly overlapping sources
while ignoring boilerplate, ads, outdated claims, and distractions.

Older benchmarks under-tested exactly that. Their corpora had cleaner
boundaries and tidier structure, so a simple keyword search plus a good
language model already looked strong. The special skill GraphRAG claims —
connecting scattered evidence — was never really stressed.

WildGraphBench closes that gap. Its source pages are kept raw, with noise
included. Its knowledge map is dense and hub-centered: a few famous entities
are mentioned by hundreds of pages, forcing systems to merge partially
overlapping evidence instead of quoting one chunk.

The headline result is balanced, not hype. Graph methods genuinely help when
evidence must be combined from several sources, but they can hurt when broad
coverage matters. That tells builders where graphs pay off — and where simpler
approaches still win.

## How does it work?

Think of the construction as a three-step factory.

Step 1 — Collect the wild library. Start from 12 top-level Wikipedia topics
and pick articles with many references. Download every cited page, using
archived copies when the original is gone. Keep the raw text, mess and all.

Step 2 — Build the answer key. Split each article into its smallest sections.
Find sentences with citations. Clean each one into a plain factual statement
(fix pronouns, drop footnote marks), and record its source links and how many
sources it has. Drop any sentence whose sources could not all be fetched.

Step 3 — Write and check questions. One source leads to a single-fact
question; a statement needing two or more sources becomes a multi-fact
question; a whole section becomes a summary question. Strict filters throw
away questions that copy the answer, leak details, or could be solved from a
single source when they claim to need several.

Scoring is also statement-based. For short questions, a judge model decides
whether the system's answer means the same thing as the gold statement.
For summaries, both the expected and predicted answers are split into
individual facts, then compared: recall measures how many expected facts were
found, precision measures how many predicted facts were correct, and F1
combines the two.

Test settings were kept fair: the same chunk size, the same retrieval budget
(5 chunks for short questions, 10 for summaries), and the same models for
building graphs, answering, and judging.

## Where can this be used?

Anyone building assistants that read the open web can use this exam:

- Enterprise and research assistants that must synthesize reports, filings,
  papers, and news rather than quote one page.
- News and biography tools where one claim is split across outlets and only
  makes sense when combined.
- Medical, legal, and policy helpers where guidance lives in many separate
  documents with dense terminology.
- Evaluation teams that need to know when to pay for a graph pipeline and
  when plain search is enough: single lookups favor simple retrieval, while
  scattered multi-source questions favor graph traversal.
- Retrieval tuning: one experiment showed summary quality rises with more
  retrieved chunks up to about 8, then falls as noise overwhelms the writer —
  a useful rule of thumb for setting budgets.

Human experts scored far above every system on the same evidence, so the
benchmark also works as a headroom measure: there is still clear room to
improve.

## Conclusions & takeaways

- Simple lookup does not need a graph. On single-fact questions, plain
  NaiveRAG and even keyword search stayed highly competitive; only HippoRAG2
  beat them clearly (about 72% vs 67% single-fact accuracy overall).
- Combining clues is where graphs shine. On multi-fact questions, Microsoft
  GraphRAG in its global mode led at about 48%, ahead of flat baselines.
- Summaries remain hard for everyone. Scores were low across the board, and
  plain NaiveRAG actually led on recall and overall F1 because it kept broader
  raw evidence, while graph pipelines sometimes filtered too aggressively.
- Wild graphs look different. Built the same way, this corpus produced far
  denser, hub-centered maps (maximum degree 967) than cleaner benchmarks,
  which is precisely what makes aggregation difficult.
- More context is not always better. Adding retrieved chunks helped up to a
  point, then hurt — an upside-down U peaking near 8 chunks.
- Caveats: Wikipedia consensus is not absolute truth, and part of the scoring
  relies on a language-model judge, which can carry its own biases.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| RAG | Answering by first searching outside documents, then writing with them open. |
| GraphRAG | RAG plus a map of entities and links, used to walk between related clues. |
| Flat retrieval | Plain search that ranks text chunks by similarity or keywords, with no map. |
| Wild-source corpus | Real, messy cited web pages: long, noisy, mixed formats, not cleaned up. |
| Gold statement | The trusted fact from Wikipedia used as the correct answer. |
| Ref count | How many source pages back one statement; 1 means single-fact, 2+ may mean multi-fact. |
| Leaf section | The smallest sub-section of an article, used as the unit for summary tasks. |
| Recall / Precision / F1 | Found enough of the truth? / Said little that was wrong? / The balance of both. |
| Top-k | How many evidence chunks the system is allowed to read before answering. |
| Hub entity | A famous name or topic linked by very many pages, creating a busy crossroads. |
