> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# HiChunk: Evaluating and Enhancing Retrieval-Augmented Generation with Hierarchical Chunking — In Plain Language

## What is this about?

This work is about a hidden weak spot in AI assistants that look things up before answering.

That setup is called Retrieval-Augmented Generation (RAG): the assistant first retrieves
a few text pieces from documents, then writes an answer from them.

The weak spot is *chunking* — how a long document is cut into pieces for retrieval.
Cut badly, and a complete idea gets split across pieces, or unrelated ideas get glued together.

The authors make two contributions:

1. **HiCBench**, a new test set that can actually tell good chunking from bad chunking.
2. **HiChunk**, a method that organizes documents into a hierarchy — sections to subsections
   to paragraphs — and retrieves at the right level of detail for each question.

In short: better ruler (HiCBench) plus better cutter (HiChunk).

## Why does it matter?

Current tests mostly cannot judge chunking, because their questions are too easy on this front.

The problem is called *evidence sparsity*: each question needs only one or two sentences.
The digest reports about 1.7 evidence sentences per question in OHRBench (36.5 words)
and GutenQA (39.3 words), versus 10.5 sentences (239.4 words) in Qasper.

A vivid example: "When was Scott Derrickson born?" Both a bad chunk and a good chunk
contain "July 16, 1966", so both get it right. The test says "tie", even though one
cut the document much more cleanly.

Real user tasks are often *evidence-dense*: list everything, summarize a whole section,
or combine facts spread across a complete passage. If the retriever misses half of
that passage because of a bad cut, the answer is incomplete — and sparse tests never notice.

Older chunkers also work only in one flat layer. They notice when the topic shifts,
but they do not record that a chapter contains sections which contain paragraphs.
So at retrieval time they cannot zoom out for a broad question or zoom in for a detail.

That is why a benchmark with dense evidence and a chunker that keeps hierarchy matters.

## How does it work?

There are two halves: building the benchmark, then building the chunker.

**1. Building HiCBench.**

Start from OHRBench documents. Keep mid-sized ones: drop anything under 4,000 words
or over 50 pages. People then hand-mark where sections, subsections, and paragraphs break.

An LLM drafts questions from one or two complete passages, plus section summaries.
Another pass maps each answer sentence back to supporting context sentences, repeated
five times, keeping only sentences found in at least four runs.

Weak samples are filtered out: evidence must cover at least 10% of the passage,
and answers must score over 80% on Fact-Cov (factual coverage) when given the full passage,
averaged over five runs.

This yields three task types:

- **T0, evidence-sparse:** answer lives in one or two sentences (kept from OHRBench).
- **T1, single-chunk dense:** evidence fills much of one complete passage of 512–4,096 words.
- **T2, multi-chunk dense:** evidence spreads across several complete passages of 256–2,048 words.

The final HiCBench has 130 documents and 659 T1 plus 541 T2 questions, with about
20.5 evidence sentences (around 560 words) each — far denser than older sets.

**2. Building HiChunk.**

A Qwen3-4B model is fine-tuned only for chunking, trained on Gov-report, Qasper, and Wiki-727
with tricks like shuffling chapters and deleting content so it learns structure, not memorization.
Given numbered sentences S[1:N], it predicts cut points at each level: GCP1:k.

Very long documents do not fit in one pass, so HiChunk works window by window and stitches
the local cuts into global ones. A fix called residual-line correction handles *hierarchical
drift*: when a window looks like one big section, leftover structure from earlier windows
guides the model so it does not flatten everything to one level.

For retrieval, the hierarchy is cut into fixed-size pieces (HC200) and searched with
**Auto-Merge**. Ranked small chunks can merge upward into their parent when all three hold:

- at least two children of the same parent were retrieved,
- their combined length passes an adaptive threshold that grows as the token budget fills,
- the parent still fits in the remaining budget (max 4,096 tokens by default).

Top-ranked hits merge easily; low-ranked ones stay small. This balances detail with completeness.

Tests cover cut-point accuracy (F1 at level 1, level 2, and overall), evidence recall,
and answer quality (F1, Rouge, Fact-Cov), using Bge-m3 retrieval and Llama 3.1 8B,
Qwen3 8B, and Qwen3 32B as answer writers.

## Where can this be used?

Any assistant that answers from long documents:

- **Summarization and enumeration:** "summarize this report section" or "list all side effects
  mentioned" — exactly the dense cases where a full passage must come back intact.
- **Research and reports:** papers (Qasper-style), government reports, manuals, and books
  (GutenQA-style, averaging 146k words) where chapters, sections, and paragraphs matter.
- **Multi-document QA:** LongBench-style tasks over NarrativeQA, HotpotQA, MuSiQue, and similar,
  where evidence spans several places.
- **Domain help desks:** finance, law, medicine, or support docs where missing one sentence
  of a procedure changes the answer.
- **Benchmark builders:** anyone designing RAG tests can reuse the recipe — hand-mark structure,
  generate dense questions, keep only high-density and high-consistency samples.

It is least critical for one-fact questions ("when was X born?"), where any reasonable cutter works.

## Conclusions & takeaways

- Sparse benchmarks hide chunking differences; dense benchmarks reveal them.
- HiChunk finds cut points far better than flat methods: for example, F1 L1 of 0.6742 on Qasper
  and 0.4841 on out-of-domain HiCBench, versus 0.5481 / 0.2849 for LumberChunker and near-zero
  for a plain semantic chunker.
- That accuracy carries into retrieval: on HiCBench T1 with Qwen3-32B, HC200+AM reaches
  81.03 evidence recall versus 74.06 for fixed-size chunks, with Fact-Cov 68.12 versus 63.20.
- On sparse GutenQA and OHRBench, all methods look nearly tied (recall 64.50 vs 65.53),
  which confirms the diagnosis rather than refuting the method.
- The advantage holds across retrieval budgets from 2k to 4k tokens, and three hierarchy
  levels capture most of the gain — deeper than that plateaus, while level-1-only merging hurts.
- Practical rule: if your users ask "give me everything about X", keep hierarchy and let
  retrieval merge adaptively; if they ask single lookup questions, simple chunking is enough.

## Jargon decoder

| Term | What it means in plain words |
|---|---|
| RAG | An assistant that first looks up document pieces, then writes an answer from them. |
| Chunking | Cutting a long document into retrievable pieces; bad cuts split ideas or mix topics. |
| Evidence sparsity | When a question needs only one or two sentences, so chunk quality barely matters. |
| Evidence density | When the answer needs much of a whole passage, so a bad cut loses part of it. |
| HiCBench | The new test set with hand-marked structure and dense questions for judging chunkers. |
| HiChunk | The new chunker that predicts multi-level breaks (chapter, section, paragraph). |
| Auto-Merge | Retrieval trick that merges small hits back into their parent passage when justified. |
| Hierarchical drift | Error where a long-document window forgets its level and flattens everything. |
| Evidence recall | Share of needed evidence sentences the retriever actually brought back. |
| Fact-Cov | Share of answer facts supported by the generated response; used for filtering and scoring. |
| Token budget | Maximum amount of retrieved text (e.g. 4,096 tokens) allowed into the answer writer. |
