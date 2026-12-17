> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: SpreadRAG: Evidence Spread as a Difficulty Axis for Multi-Evidence Retrieval

## Claims vs. evidence

- **Spread predicts failure at fixed evidence count — well supported.**
  Recall@20 falls with spread within every m from 2 to 7, in existing benchmarks and in SpreadRAG, ruling out the simple confound that high-spread bins merely contain more required passages.

- **The effect is not an artefact of the construction encoder.**
  Across eight encoders scored exactly on the full 369,281-passage corpus, Recall@20 drops 0.497–0.733 from own low- to high-spread deciles, and encoders largely agree on spread orderings after controlling for m.

- **Dense single-vector retrieval is specially vulnerable.**
  Dense Recall@20 drops 0.48–0.70 (Qwen3-Embedding-8B: 0.931 → 0.228) versus 0.22–0.26 for sparse methods (BM25: 0.755 → 0.492), sparse methods overtake dense in high bins, and MRR@20 drops are far smaller for sparse models. Leave-other-encoders-out binning reduces self-geometry circularity.

- **Distractor growth amplifies the bottleneck — the cleanest manipulation.**
  Holding queries and gold fixed while subsampling only distractors, growing 20K → 369K passages raises relative Recall@10 loss from 5% (lowest spread) to 52% (highest); a second encoder shows 1.3% → 39.0%. Small-corpus evaluation therefore understates production difficulty.

- **Poor query alignment is not the whole explanation.**
  Restricting to a comparable alignment-gap band (9.2°–17.5°) still leaves Recall@20 at 99.6% in the lowest spread quintile versus 28.6% in the highest, although band restriction is a diagnostic, not a randomised intervention.

- **Decomposition helps; reranking and fine-tuning do not solve it — descriptively yes, practically unpriced.**
  QD(7) reaches 0.628 high-spread Recall@20 versus 0.236 dense, with drop 0.191 versus 0.702, but uses seven full searches and loses low-spread recall (0.818 vs 0.938). Reranking cannot recover passages missing from the first-stage top-100. Fine-tuning contracts mean gold radius 44.0° → 22.2° yet improves Recall@10 by only 0.033.

- **Retrieval failure becomes answer omission.**
  Required-claim coverage falls with spread only under retrieved context; a claim whose source is absent from top-10 appears in 1.5–1.8% of answers versus 83.6–85.2% when present, and 93–97% of the gold-to-retrieved gap is attributed to missing passages.

## Genuinely new vs. repackaged

- **New:** geometry of the complete gold set as an instance-level difficulty variable. The minimum enclosing spherical cap per encoder makes "one vector must cover several facets" measurable, where average query–passage relevance is not.

- **New:** SpreadRAG's construction order. Passage geometry is fixed before any query wording exists (random sampling plus high-spread mining, stratified within each m), giving dense coverage above ~55° where natural benchmarks are nearly empty and enabling matched-count comparisons.

- **New:** two-sided audit discipline — discard, never repair, queries with a valid-but-unlabelled alternative or an unsupported labelled passage, preserving the fixed geometry. Only 31,089 of 69,459 provisional sets survive.

- **New as synthesis:** the diagnostic package — distractor subsampling, alignment-gap restriction, cross-encoder agreement, and leave-own-geometry-out binning — which together make the mechanism hard to explain away.

- **Repackaged:** the mathematics. Minimum enclosing balls/caps and the minimum-norm point in a convex hull are classical (Welzl; Bădoiu and Clarkson; Wolfe); the paper applies them to embeddings, it does not invent new geometry.

- **Repackaged:** the remedies. Decomposition, multi-positive contrastive fine-tuning, LoRA, cross-encoder reranking, BM25 and SPLADE are established. The contribution is locating the bottleneck at first-stage coverage across query vectors, not proposing a new retriever.

- **Not new despite framing:** that multi-hop questions need decomposed or iterative retrieval. What is new is a measurable condition for predicting when a single search is most likely to fail.

## Weaknesses and blind spots

- **Spread is an oracle diagnostic, not a deployable signal.**
  It needs the gold set and a chosen encoder; no query-time predictor of facet dispersion, trigger rule, or calibration is evaluated.

- **Encoder-relative metric.**
  Degrees do not transfer across embedding spaces, thresholds such as 55° are model-specific, and percentiles hide absolute scale. Re-embedding silently invalidates any operational threshold.

- **Synthetic-query circularity.**
  Qwen3.5-27B must invent a unifying question for arbitrarily sampled passage sets; natural evidence is usually linked by a real information need. Forced unification may inflate apparent difficulty, and survivors after heavy discarding may be atypical.

- **Judge circularity is unresolved in the available record.**
  Qwen-family models generate questions, validate labels, generate some answers, and judge coverage. The prompts are careful, but human-audit rates and judge agreement are not reported in the summary/wiki material, so label noise cannot be quantified.

- **Residual confounding.**
  After validation corr(ρ, m) = 0.54 and the attainable ceiling rises with m (~48° at m = 2 to ~64° at m = 7). Fixed-m analysis mitigates this; pooled comparisons should not be read as independent of m.

- **No compute-matched decomposition.**
  QD(7) buys robustness with seven searches, lower low-spread recall, and max-score fusion. Without latency, cost, decomposition-quality, or triggering analysis, the practical claim is "distribution helps if affordable," not "always decompose."

- **Key alternative barely tested.**
  Late-interaction/multi-vector retrieval is cited as related work but not evaluated under the same protocol. A ColBERT-style model might change the conclusions; its absence limits the generality of "change the interface."

- **Narrow fine-tuning evidence.**
  One base encoder, one multi-positive objective, 22–26% of queries worsening. Radius contraction without distractor-relative improvement fails here, but coverage-oriented training objectives are not ruled out.

- **Limited setting.**
  369K Wikipedia passages, paragraph chunks, one passage per article, exact scoring (no ANN error), and passage-only generation instructions are far from enterprise corpora with conflicts and open-ended answers. Extrapolation beyond 369K is argued, not tested.

- **Thin statistical reporting in the record.**
  Quintile/decile contrasts are consistent, but confidence intervals and per-query variance are not reproduced in the summary/wiki material, so precision is unclear.

## Applicability

**Relevance to my work**

- **AI/ML engineering:** add evidence-spread slices to RAG evaluation — per encoder, at fixed evidence count, at realistic corpus size — beside aggregate Recall@K. A retriever that wins on average while collapsing on dispersed evidence carries a different deployment risk.

- **AI/ML engineering:** use hybrid retrieval as the cheap hedge the data suggests: sparse fallback is strongest exactly where dense vectors degrade most. Encoder choice should be stress-tested on high-spread sets; even the best reported encoder still drops 0.497 in Recall@20, so model shopping alone does not close the gap.

- **Agentic systems:** agents already decompose, but this gives a budget principle — when an information need spans disconnected facets, fan out targeted searches in parallel and fuse by facet coverage, rather than one broad search plus a reranker asked to repair missing candidates.

- **Agentic systems:** add a per-facet coverage check before synthesis. Since failures appear mainly as omitted claims, verify every required facet has supporting evidence in context and re-search missing facets instead of answering from an incomplete set.

- **Elisity data platform:** heterogeneous sources with different vocabularies are where required evidence can be widely dispersed in embedding space. Stratify retrieval quality by spread and source diversity, not only corpus-wide averages, and test whether metadata- or entity-derived sub-queries recover facets a single semantic query misses.

- **Elisity data platform:** do not validate retrieval changes on a small sample corpus and assume rankings hold at platform scale; the distractor-growth result implies corpus size can change the apparent severity of the single-vector bottleneck.

## What this changes

- **Evaluation practice:** aggregate Recall@K hides a systematic failure mode. Reporting recall by spread band at fixed evidence count should become a standard slice for multi-evidence retrieval.

- **Architecture defaults:** the locus of failure shifts from "embedding model not good enough" to "one vector must cover several facets while distractors consume the budget," favouring multi-search interfaces, hybrid first stages, and coverage-aware candidate generation over larger encoders and pointwise rerankers.

- **Debugging:** a missing gold passage is not a slightly worse ranking. Because downstream loss appears mainly as omission, debugging should identify which facet was never retrieved, not merely which document ranked low.

- **Model selection:** benchmarks on small corpora or compact evidence systematically flatter dense retrievers. Encoder comparisons need high-spread, large-corpus stress tests before conclusions transfer.

- **Research direction:** the open problem is predicting dispersion before retrieval, deciding when extra searches are worth their cost, learning coverage-oriented objectives, and testing multi-vector models under the same protocol.

## Verdict

The diagnostic is credible, replicated across encoders and natural benchmarks, and mechanistically supported by distractor and alignment controls.
The benchmark is artificial and judge-dependent, the metric is not yet computable at query time, and the winning intervention is not compute-matched.
That warrants a bounded experiment — spread-stratified evaluation plus facet-wise decomposition where evidence is dispersed — not wholesale adoption.

**trial**
