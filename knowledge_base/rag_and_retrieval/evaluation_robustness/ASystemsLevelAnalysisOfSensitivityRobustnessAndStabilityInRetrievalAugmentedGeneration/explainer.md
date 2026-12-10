> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# A Systems-Level Analysis of Sensitivity, Robustness, and Stability in Retrieval-Augmented Generation — In Plain Language

## What is this about?

Think of Retrieval-Augmented Generation (RAG) like an open-book exam.
The AI first looks up relevant pages, then writes an answer using only those pages.

Most evaluations only check the final answer: right or wrong.
This study says that is not enough, because a wrong answer can fail in four different places.

It treats RAG as a chain with four stages: chopping documents into pieces,
retrieving the best pieces, packing them into the prompt, and generating the answer.

The researchers tested one fixed RAG setup 56 times on 500 questions.
They changed only the setup: piece size, how many pieces to fetch,
whether to re-sort them, how much random junk to inject, and the random seed.

The headline result: fetching more pages helps the retriever,
but often hurts the writer. Better search does not always mean better answers.

## Why does it matter?

If you only track final accuracy, you cannot fix what is broken.
A missing answer could mean bad search, bad packing, or bad writing —
and each needs a completely different fix.

This matters for anyone building AI assistants over docs, help centers,
or knowledge bases. Tuning for "retrieve more" feels safe, but this study shows
it can backfire by overloading the model with long, noisy context.

It also matters for reliability. Real search is messy: stale indexes,
ambiguous questions, and mismatched embeddings all corrupt results.
The study measures that decay step by step, instead of pretending retrieval is perfect.

Finally, it matters for cost. Fetching 5 passages instead of 2 nearly doubled
input tokens (242 to 470) and latency (about 1.5s to 2.5s), while answers got worse
past a sweet spot. You pay more to get less if you tune blindly.

## How does it work?

The pipeline is simple and fixed so every change can be measured.

First, documents are chopped into fixed-size pieces of 80, 100, 120, or 140 tokens.
Small pieces fragment answers: at size 80, 23 of 500 answers were lost before search even started.
At size 140, only 3 were lost.

Second, the system retrieves the top 2, 3, 4, or 5 pieces using MiniLM embeddings and FAISS search.
Optionally it re-sorts them by embedding similarity. That re-sorting barely changed anything here,
likely because it used almost the same signal as the original search.

Third, retrieved pieces are packed into a prompt with a budget of about 452 tokens.
The study tracks whether the correct answer survived this packing step.

Fourth, a small model (FLAN-T5-base) answers briefly from that packed context only,
or says NOT_FOUND. Decoding is deterministic, so variation comes from retrieval and packing,
not creative sampling.

Four separate scores are tracked: Hit@k (did we fetch the right source?),
gold-in-packed-context (did the answer survive packing?), and EM/F1 (did the final answer match?).
Robustness is tested by randomly swapping 10%, 20%, or 30% of fetched pieces with random junk.
Stability is tested by repeating the same setup with three different random seeds.

The sweet spot was chunk size 120 with top-3 retrieval: EM 0.496, F1 0.556.
Broader setups won on coverage — for example chunk 140 top-5 reached Hit@k 0.850 —
but one telling case (chunk 120 top-5) had the best packing survival at 0.818 yet EM collapsed to 0.196.
The evidence was there, but the model could not use it.

Under corruption, quality fell gradually, not all at once: F1 dropped from 0.548 at 10% noise
to 0.442 at 30% noise. Narrow setups varied less across seeds than broad ones,
but three seeds is only an early signal, not a strong statistical claim.

## Where can this be used?

Use this way of thinking wherever an AI answers from retrieved documents.

For customer support and enterprise search, separate your dashboards into retrieval,
packing, and generation failures. A retrieval miss means fix indexing or chunking.
A generation miss with good evidence means fix prompts, context budget, or the model.

For tuning, stop maximizing top-k alone. Tune chunk size, top-k, and context budget together,
watch token counts and latency, and pick the moderate depth that balances coverage and clarity.

For deployment checks, add corruption tests before launch: randomly degrade retrieval by 10–30%
and see how gracefully answers degrade. Add repeat-run checks with different seeds for critical configs.

For reranking decisions, do not assume re-sorting always helps. If the reranker uses the same
kind of similarity as the retriever, expect little gain. Look for a stronger or more diverse signal.

The same approach applies to medical, legal, or finance assistants where a confident wrong answer
is costly. Knowing which stage failed is the difference between a quick fix and weeks of guessing.

## Conclusions & takeaways

More retrieval is not automatically better. Coverage rises with top-k, but answer quality peaks
at moderate depth and then falls as context gets longer and noisier.

Failures have addresses. Retrieval failure, packing failure, and generation failure look identical
in final accuracy but need different repairs. Measure all three.

Preprocessing counts. Tiny non-overlapping chunks can delete answers before retrieval begins.
Chunking is part of system behavior, not just setup detail.

Degradation is gradual. Dirty retrieval slowly poisons packing and then generation.
Test robustness explicitly instead of assuming clean search.

Stability depends on shape. Broader retrieval showed somewhat higher run-to-run variance,
narrow retrieval was steadier but can be fragile if its few pieces are corrupted.

Treat these numbers as behavior of this specific setup — 500 questions, one corpus,
small top-k values, one reranker — not universal laws for all RAG. The durable lesson
is the method: evaluate sensitivity, robustness, stability, and stage-wise failures,
not just the final score.

## Jargon decoder

| Term | Plain definition |
|------|------------------|
| RAG | AI that first searches documents, then writes an answer based on what it found. |
| Chunk size | How big each chopped-up document piece is, in tokens; too small can split or drop answers. |
| Top-k | How many pieces the retriever fetches; more means broader coverage but longer prompts. |
| Reranking | Re-sorting fetched pieces to put the best first; only helps if it adds a fresh signal. |
| Context packing | Fitting fetched pieces into the model's limited prompt budget before generation. |
| Hit@k | Did we fetch at least one piece from the correct source document? |
| Gold-in-packed-context | Did the correct answer text survive packing and reach the model? |
| Exact Match (EM) | Strict check: is the model's answer exactly the expected answer? |
| F1 score | Softer check: how much word overlap is there between prediction and expected answer? |
| Retrieval corruption / noise | Test where some good pieces are randomly replaced with junk to simulate messy search. |
| Stability / seeded runs | Repeating the same setup with different random seeds to see how much results wobble. |
| Attention dilution | When too much extra context distracts the model from the key evidence. |
