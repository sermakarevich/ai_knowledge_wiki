> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Doc2Query--: When Less is More

## Claims vs. evidence
- Claim: filtering hallucinated queries improves effectiveness up to 16%.
  - Evidence: Dev RR@10 0.279 to 0.323 at n=80 with ELECTRA 30%.
  - Significant on Dev/Dev2 at n=40 and n=80 (paired t-test, p < 0.05) for all three filters.
- Claim: the pattern generalises beyond Dev.
  - Evidence is mixed: Eval RR@10 boost to 0.325 looks large but rests on few leaderboard submissions.
  - DL'19/DL'20 gains (e.g. 0.627 to 0.670) are explicitly not significant on only 43/54 queries.
- Claim: smaller index and faster queries (−33% GB, −23% MRT).
  - Evidence: 1.41 GB down to 0.95 GB and 30 ms down to 23 ms at best setting.
  - Mechanically plausible via fewer indexed tokens in Figure 2 token-vs-RR plot.
- Claim: wins survive extra filtering GPU cost.
  - Evidence: Table 2 equal-budget wins from +4% at 34 hrs to +12% at 216 hrs.
  - Unfiltered needs ~2.9x GPU hours to match n=5 filtered effectiveness.
- Claim: hallucination is the cause of the gain.
  - Evidence is weaker: Figure 1 barley example with TREC 0–3 scoring is illustrative.
  - No controlled ablation separates hallucinated from merely low-utility expansion.

## Genuinely new vs. repackaged
- Genuinely new: two-phase framing with formal rule `D0 = Concat d, q | q in e(d) and s(q,d) >= t`.
  - Corpus-wide top-p retention (e.g. p=0.3, t=3.215 for ELECTRA on MS MARCO).
  - No new generator or ranker is trained; existing relevance models are reused.
- Genuinely new: equal-compute argument that over-generate-then-filter beats generate-more.
  - Unfiltered curve flattens between n=40 and n=80, so extra generation alone stalls.
  - This gives a usable indexing-budget rule for practitioners.
- Repackaged: T5 Doc2Query from Nogueira and Lin (80 queries/passage) used as-is.
  - BM25 + PISA Block-Max WAND retrieval and ir-measures evaluation are standard.
  - ELECTRA / MonoT5 / TCT-ColBERT are off-the-shelf cross- and bi-encoders.
- Repackaged: classic lexical-mismatch story (Rocchio, Bo1, RM3, LSI, dense ANN).
  - Hallucination label is new language for the familiar low-quality-expansion problem.
  - MLM/SPLADE expansion is acknowledged but left untested.

## Weaknesses and blind spots
- Significance only where qrels are thinnest: Dev/Dev2 have ~1.1 qrels/query.
  - RR@10 rewards the first relevant hit and is brittle under sparse judgments.
  - Dense-judgment DL sets with 211–215 qrels/query show no significance.
- Tuning risk: BM25 k1/b, stopwords, and filter percentage p are tuned on Dev.
  - Thresholds are distribution-derived per scorer, so t=3.215 does not transfer.
  - Per-filter optima differ (ELECTRA 30%, MonoT5 40%, TCT 50%) without explanation.
- Missing negative results: generation-probability filters were "ineffective" but omitted.
  - Reader cannot judge whether a cross-encoder is required or calibration would suffice.
- Coarse retention policy: top-p over the whole corpus keeps variable counts per document.
  - No per-document adaptive cutoff or score-calibration analysis is reported.
- Cost framing is index-GPU-only: up to +78% GPU at n=10 for scoring candidates.
  - No accounting for production re-indexing, threshold maintenance, or energy.
- Scope is narrow: MS MARCO v1 passages with BM25 first stage only.
  - No dense-retriever, hybrid, out-of-domain, or long-document test.
  - Text/table mismatch (n=13 vs. n=31 for the 2.9x claim) hurts confidence.
- Single-token MLM expansion (e.g. SPLADE "reed, herb, troy") is dismissed.
  - Claim that tokens lack context for filtering is asserted without an experiment.

## Applicability
- Directly applicable anywhere a BM25/sparse first stage is kept for cost or exact match.
  - Useful when synthetic expansion is already used and index bloat is a concern.
- Pattern transfers: over-generate with an LLM, then score-and-prune before indexing.
  - Threshold-by-budget operation (target index size / MRT) aids capacity planning.
  - Cheaper bi-encoder (TCT) still helps where cross-encoder scoring is too costly.
- **Relevance to my work**
  - AI/ML engineering: use generate-then-filter as a quality gate for synthetic queries and training pairs; report equal-compute baselines, not just quality deltas.
  - Agentic systems: prune agent-proposed rewrites and retrieved chunk appends with a relevance scorer before they bloat context windows and slow tool loops.
  - Elisity data platform: trial ELECTRA-style filtering on device/network metadata expansions to cut index GB and p50/p99 latency while holding recall; recalibrate t per snapshot.

## What this changes
- Changes the default from "more expansion is better" to "generate wide, keep top 30–50%".
  - Filtered n=80 beats unfiltered n=80 and even larger unfiltered budgets.
  - Validates pruning as an effectiveness move, not just a compression move.
- Makes filtering cost defensible: extra index-time scoring pays back in storage and MRT.
  - Gap grows with budget, so the richer the indexing budget the stronger the case.
- Reframes hallucination control as retrieval-time hygiene, not generator retraining.
  - Reuse existing relevance models instead of building a new faithfulness head.
- Does not change the need for dense or hybrid second stages.
  - DL non-significance means this is a first-stage recall/cost win, not a ranking fix.

## Verdict
- Useful, narrow, and honest about significance limits on DL sets.
  - Equal-budget analysis plus released code, indices, and scores aid replication.
  - Filtering idea is cheap to trial and easy to roll back via threshold p.
- Do not adopt blindly: thresholds and filter choice are MS MARCO-passage-specific.
  - Re-measure on our corpus with dense-hybrid comparison before committing pipelines.
- Next step is a time-boxed reproduction on Elisity data with per-domain recalibration.
- **trial**
