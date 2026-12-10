> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Benchmarking Retrieval Strategies for Biomedical RAG — In Plain Language

## What is this about?

This study asks a simple question: when a medical Q&A assistant looks up facts before answering,
which way of looking things up works best?
The setup is called Retrieval-Augmented Generation (RAG). The model first searches a library
of medical passages, then writes an answer grounded in what it found.
Everything is fixed except the search method: same writer (GPT-4o-mini), same embeddings
(text-embedding-3-small), same store (ChromaDB), same chunking, same 250 test questions.
Only retrieval changes — so any score gap comes from the search step alone.
Five strategies are compared head to head:
- **Dense Vector Search:** turn the question into an embedding and return the 10 passages with the closest meaning.
- **Hybrid BM25 + Dense:** blend word-match search (BM25, weight 0.4) with meaning search (0.6) via Reciprocal Rank Fusion.
- **Cross-Encoder Reranking:** grab 30 candidates with dense search, then re-read each question-plus-passage pair and keep the best 10.
- **Multi-Query Expansion:** have the model rephrase the question three ways, search once per phrasing, then merge the results.
- **MMR:** pick 10 passages that are both relevant and different from each other, to avoid repetition.
A sixth condition uses no search at all, so the model answers from memory — showing how much retrieval actually adds.

## Why does it matter?

Medical language models have two dangerous habits: frozen training knowledge and confident-sounding
but wrong facts. In medicine a wrong fact can harm a patient.
Looking up sources before answering adds fresh evidence and citations. But it only works if the lookup
returns the right passages — bad search means a bad answer, however smart the writer is.
Few earlier studies compared several search methods inside one fixed medical pipeline with confidence
intervals, so builders were guessing which upgrade was worth its cost.
The headline proof: with retrieval, answer relevancy scores about 0.66–0.70; without it, just 0.287.
Left alone, the model writes generic off-target medical text; with lookup, it answers the actual question.

## How does it work?

Think of it as a cooking contest where every chef gets the same kitchen and only the shopping method differs.
**The library.** The test uses rag-mini-bioasq (a RAG-ready BioASQ subset): 40,181 PubMed-style passages,
250 sampled questions (seed 42). Nearly all questions (99.2%) need combining several passages,
so search quality decides answer quality.
**Preparation.** Passages are sliced into ~45,491 chunks of 512 tokens with 50-token overlap, embedded
as 1,536-number vectors, and stored in ChromaDB. Domain embeddings like BioBERT are deliberately
excluded to isolate strategy effects.
**Answering.** Each strategy returns exactly 10 passages. The writer (low randomness, 500-token cap) must use
only those passages, add numbered citations, use precise terms, append a "not medical advice" disclaimer,
and say "Insufficient evidence in provided sources" when passages fall short.
**Grading.** An automated judge scores each answer 0–1 on four scales, with 95% confidence intervals
over the 250 samples: precision (useful share of retrieved context), recall (coverage of needed evidence),
faithfulness (claims backed by context), relevancy (does the answer address the question).
The four average into one composite score.
The full run cost ~$11 in API calls and ~5.5 hours on a MacBook Pro, mostly grading latency.
**Results.** Cross-Encoder Reranking wins overall (composite 0.827) with the cleanest context (precision 0.852),
since reading question and passage together catches distinctions — e.g. which "resistance" is meant —
that fixed vectors miss.
Dense search is a close second (0.822) and best at coverage (recall 0.887). Hybrid trails slightly (0.820,
recall 0.874): fixed untuned weights add little for synthesis questions. MMR sacrifices coverage for variety
(recall 0.775, relevancy 0.658). Multi-query rewriting is last on precision (0.671): paraphrasing specific
questions mostly adds nearby-but-irrelevant passages.
One warning label: the no-search condition scores 0.978 faithfulness — not from truthfulness, but because
with no passages there is nothing to contradict. Faithfulness without context is meaningless.

## Where can this be used?

- **Clinical Q&A needing precision:** use cross-encoder reranking — top precision (0.852) justifies the extra per-query re-reading cost.
- **Literature reviews needing recall:** use plain dense search — best coverage (0.887) with the simplest single-pass setup.
- **Broad exploratory scoping:** consider MMR for its varied angles, but avoid it for precise clinical questions (lowest relevancy, 0.658).
- **Exact-term collections (drug/gene names):** consider hybrid BM25 + dense only with tuned weights — fixed 0.4/0.6 fusion trailed pure dense here.
- **Any high-stakes assistant:** keep the strict grounding prompt (cite, admit gaps). Faithfulness held at ~0.89–0.90 across all methods, so the prompt does much anti-hallucination work.
- **Short vague queries over huge libraries:** multi-query expansion might still help, but not as the default for focused medical collections — here it tripled model calls while lowering precision and recall.

## Conclusions & takeaways

- Retrieval is the engine: relevancy jumps from 0.287 without search to ~0.66–0.70 with it.
- Careful re-reading wins on precision: cross-encoder gains 4.3 precision points at a 3.5-point
  recall cost vs. dense — a trade most medical deployments should take.
- Simple is strong: dense search trails the winner by just 0.005 and leads recall — the best default
  when speed and simplicity matter.
- Complexity can backfire: paraphrasing, fixed-weight fusion, and diversity filtering all trailed
  the baseline at this scale.
- Read metric bundles: one near-perfect faithfulness score with no context proves single metrics mislead.
- Treat rankings as conditional: same judge-as-writer, one dataset, one embedding model, untuned settings,
  fixed chunks, no latency data — swaps, tuning, and larger corpora could reorder results.

## Jargon decoder

| Term | What it means in plain words |
| --- | --- |
| RAG | Model searches documents first, then writes an answer based on them. |
| Dense vector search | Search by meaning via closest question-to-passage embeddings. |
| BM25 / hybrid search | Exact word-match search, here blended with meaning search. |
| Cross-encoder reranking | Re-read each candidate with the question and re-sort by fit. |
| Multi-query expansion | Rewrite the question several ways, search each, merge results. |
| MMR | Picker favoring passages relevant yet different from each other. |
| Contextual precision | Share of retrieved passages that were actually useful. |
| Contextual recall | Whether retrieved passages covered everything needed. |
| Faithfulness | Whether each answer claim is backed by retrieved text. |
| Answer relevancy | Whether the answer addresses the question asked. |
| Composite score | Plain average of the four scores above, used for ranking. |
| Confidence interval | Range showing how wobbly a score is on 250 questions. |
