> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# An Extreme Multi-label Text Classification (XMTC) Library Dataset: What if we took "Use of Practical AI in Digital Libraries" seriously? — In Plain Language

## What is this about?

Imagine a giant library where every book needs a few sticky-note labels
so people can find it later. This paper builds a practice ground for
teaching computers to do that labeling job.

The team released TIB-SID, a collection of about 136,000 real library
records in English and German, each already labeled by expert librarians
with subjects from the GND authority file.

Alongside the records, they released a machine-readable version of the
GND subject vocabulary itself: 207,001 concepts with names, alternate
names, related subjects, sources, and sometimes definitions.

The task for the computer is simple to state: read a title plus abstract,
then suggest up to 20 GND subjects, ranked best-first.

Three example systems were tested on it, from plain embedding search to
LLM pipelines to a heavily trained hybrid, and librarians checked the
outputs by hand.

## Why does it matter?

Expert subject labeling is what makes library collections findable and
connected across languages and years. But catalogs keep growing —
around 15,000 new titles per month at TIB alone — and manual work
cannot keep up, especially in two languages.

Generic AI benchmarks do not fit libraries: they use flat or made-up
labels, while libraries need predictions tied to a trusted, shared
vocabulary with stable identifiers.

Without that grounding, an AI assistant might invent plausible-sounding
topics that no catalog can use, audit, or link to other collections.

This dataset fixes that gap: every prediction must point to a real GND
concept, in both English and German, with standard train/dev/test splits
(about 90k / 20k / 26k records) so teams can compare fairly.

It also asks a bigger question: what counts as *useful* help — exact
matches, sensible top-20 lists, explanations, or hours saved for the
cataloger?

## How does it work?

Think of it in three layers: the vocabulary, the records, and the test.

**1. The vocabulary.** The GND subject list was converted from a
librarian format (MARC 21) into plain JSON objects. Each has a code
like `gnd:4146660-3`, a classification, a preferred name like
"Brom-75" or "Copley-Medaille", plus variants, related subjects, and a
source. About half have alternate names, 80% have related subjects,
and 27% have definitions.

**2. The records.** Starting from about 5.7 million TIB records, the
authors kept only German/English items with abstracts and GND subjects,
leaving 136,569 items. Books dominate (about 74%), plus theses,
conferences, reports, and a few articles. Each record averages three
GND subjects. Seventeen subject specialists cover 28 domains, from
social sciences and economics to math and computer science.

**3. The test.** Systems rank up to 20 subjects per record and are
scored mainly with nDCG@k, which rewards putting the right answers near
the top. Librarians set k = 20 as the sweet spot between coverage and
effort. The label space is brutally long-tailed: only 41,218 of nearly
200,000 GND subjects ever appear, and just 6,164 appear in all splits.

The three baselines tell a clear story. System 1 matches by embeddings.
System 2 retrieves similar records, asks an LLM for keywords, maps them
to GND, and re-ranks. System 3 (ANNIF hybrid with translation,
synthetic data, ensembles, and reranking) wins at nDCG@5 = 0.60 versus
0.49 for System 2 — old-school trained models still beat pure LLMs.

Hand checks show all systems get the *neighborhood* right but miss the
exact house: they over-copy labels from similar books, map free words to
the wrong GND entry (e.g. "Spoofing" to "deceive"), or pick a broad term
instead of the precise one. Rare subjects with 0–7 training examples
fail most often.

## Where can this be used?

- Library cataloging co-pilots that suggest GND subjects at the point
  of description, leaving the final choice to a human.
- Cross-language search: find a German book with an English query via
  shared GND codes rather than matching words.
- Retrieval helpers that map free-text keywords to controlled terms
  before they enter the catalog.
- Agent workflows for triage, suggestion, and validation with curator
  feedback built into the loop.
- Research on long-tail, few-shot, and zero-shot classification under
  realistic library conditions.
- Training and testing multilingual embeddings on authority-grounded
  relevance instead of generic similarity.
- Spotting gaps in the vocabulary: filtered-out LLM suggestions become
  candidates for new GND synonyms or concepts.

## Conclusions & takeaways

- Structured scale beats raw scale: 136k records tied to 207k
  authority concepts make AI output linkable, auditable, and reusable.
- Traditional trained XMTC still wins: the engineered ANNIF hybrid
  clearly beat untrained LLM pipelines on nDCG.
- Close is not correct: librarian ratings show systems capture topical
  closeness but blur distinct subjects and over-predict broad terms.
- The hard parts are linking and rarity: mapping free words to exact
  GND codes, plus near-zero training examples, drive most misses.
- Future progress should be measured by usefulness — hierarchy,
  transparency, and cataloger effort saved — not just batch scores.
- The goal is a co-pilot, not a replacement: authority-anchored AI
  that amplifies what catalogers already do well.

## Jargon decoder

| Term | Plain definition |
|---|---|
| XMTC | Tagging one text with a few labels chosen from a huge list of thousands. |
| GND | The shared German authority file libraries use so everyone means the same thing by a subject. |
| Subject indexing | Sticking standard topic labels on a book so it can be found later. |
| Controlled vocabulary | An official, fixed list of allowed labels instead of free-form keywords. |
| Authority grounding | Forcing every AI guess to point to a real entry in that official list. |
| Long tail | Most labels appear rarely, so the AI gets few or zero examples to learn from. |
| nDCG@k | A score that rewards putting the right labels near the top of a short list. |
| Few-shot / zero-shot | Getting a label right after seeing only a few examples, or none at all. |
| ANNIF | An open toolkit libraries use to automate subject tagging. |
| JSON-LD / SKOS | Standard web-friendly formats for sharing linked catalog and vocabulary data. |
