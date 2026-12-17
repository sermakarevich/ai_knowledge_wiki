> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# SpreadRAG: Evidence Spread as a Difficulty Axis for Multi-Evidence Retrieval — Intermediate

## The problem

Many questions in retrieval-augmented generation cannot be answered from one passage. They need several complementary facts, each
supported by a different passage, and the answer is incomplete if any required passage is missing. Retrieval is therefore a
set-coverage problem under a limited budget: the system must fit every gold passage into the top results, not merely find passages
that are individually relevant on average. In practice, success is often decided by the least accessible required passage, because
that is the one most likely to fall outside the budget while the generator is left with a partial evidence set.

The standard first stage makes this hard in a specific way. A dense dual encoder maps the query and every passage to a single vector
and ranks passages by inner product with that one query vector. One direction in embedding space must therefore place all required
passages above the distractors. That works when the required passages form a compact neighbourhood, but many multi-hop questions
combine distinct facets that do not sit close together. The paper's running example asks which city hosted the 2012 Summer Olympics
and is home to both the British Museum and the BBC: evidence about a sporting event, a museum, and a media organisation has to be
covered by the same query direction, jointly relevant without being mutually similar.

If the required passages are far apart, there is a wider region of embedding space that one query vector must somehow cover.
Distractors inside that region can score higher than the hardest gold passage and consume the fixed top-K budget before all gold
passages are reached. Large spread alone does not guarantee failure, since the covering region may contain few competitors, but as
the corpus grows there are more chances for distractors to outrank the least similar gold passage. The question is whether the
single-vector interface breaks down exactly when evidence is dispersed.

Existing multi-hop benchmarks show this decline observationally, but were not built to isolate geometry: high-spread examples are
sparse, and spread rises together with the number of required passages. One aggregate Recall@K therefore cannot tell whether to
improve the encoder, add a reranker, or split the query, so SpreadRAG separates those explanations.

## Main ideas

1. **Evidence spread as a geometric difficulty axis:** For a query whose gold passages are embedded as unit vectors, evidence spread
   is the minimum angular radius of a spherical cap containing all of them for a given encoder. It is the smallest coverage radius
   achievable by any single vector, so it measures the minimum burden placed on one query direction before any particular learned
   query or distractor set is considered. It connects directly to top-K retrieval: full recall needs the distractors ranked ahead of
   the least similar gold passage to fit within the spare budget beyond the gold set size, which means spread sets up the risk while
   query alignment and distractor competition decide the actual outcome.

2. **SpreadRAG as a controlled stress test:** Instead of reproducing the natural distribution of existing benchmarks, SpreadRAG
   fixes evidence geometry before any query wording exists. Passage sets are chosen by combining uniform random sampling with
   high-spread mining, stratified within each evidence count, and only then is a natural multi-hop question written to require all
   of them, followed by two-sided validation that discards any query with a valid but unlabelled alternative passage or a labelled
   passage that does not support the requested fact. This yields a benchmark where spread varies widely at every evidence count, so
   easy and hard cases can be compared while holding the number of required passages fixed.

3. **Distractor-growth and alignment-gap diagnostics:** Two controls isolate the mechanism behind the spread effect. In the first,
   queries and gold passages stay fixed while only distractors are subsampled to grow the corpus, which shows whether scale itself
   amplifies the cost of broad coverage. In the second, queries are compared at similar alignment gaps, defined as the excess of the
   encoded query's worst-case radius over the geometric minimum spread. If high-spread queries still fail under matched alignment,
   the problem is not merely that the learned query vector points in a poor direction, and if failure grows with corpus size under
   fixed queries, small-corpus evaluations are hiding the bottleneck rather than measuring it.

4. **Interface-level comparison of interventions:** The remedies are separated by whether they preserve or change the retrieval
   interface. Reranking the first-stage candidates with a cross-encoder and fine-tuning the encoder to contract gold-passage
   geometry both keep one initial query vector responsible for all facets. Query decomposition instead issues several sub-queries,
   searches the full corpus for each, and fuses scores by their maximum, distributing coverage across multiple vectors. The
   comparison is deliberately not compute-matched, because it tests whether changing the interface reduces spread sensitivity, not
   whether decomposition wins at equal cost.

## How it works

Evidence spread is computed per encoder, not as a universal property of the text. For gold embeddings, the centre of the minimum
enclosing spherical cap is found from the minimum-norm point in their convex hull, and when that point is near zero the optimisation
is instead carried out directly on the unit sphere. The reported radius is the angle from that centre to the farthest gold passage,
which guarantees that the reported cap covers the complete gold set. A learned query's worst-case radius to the farthest gold
passage can never be smaller than this minimum. Aligning with that centre minimises worst-case distance but need not maximise
recall, because spread ignores distractor locations.

SpreadRAG is then built in three stages that keep geometry fixed before wording. First, eligible Wikipedia passages are embedded
with the construction encoder and candidate sets are built separately for each evidence count from two to seven passages drawn from
distinct articles, mixing random sampling with high-spread mining so that compact controls remain alongside dispersed cases. The
selected sets span roughly 2 degrees to 64 degrees, with about a 25-degree span between the 5th and 95th percentiles within every
evidence count, compared with a narrower natural range in existing benchmarks, although the attainable upper end still rises with
evidence count. Second, a language model writes one coherent multi-hop question requiring every selected passage, so the wording
cannot change either the evidence count or the construction-time spread. Third, two-sided validation looks outside the gold set for
a valid but unlabelled passage supporting the same fact, and checks every labelled passage for the right fact, entity, year,
edition, and scope. Failures are discarded and never repaired, because repair could change the fixed geometry.

The released benchmark contains 31,089 audited queries over a fixed corpus of 369,281 passages, compared with 69,459 provisional
evidence sets before validation removed the failures, and each query requires between two and seven passages from distinct articles
against a mean requirement of 4.24 passages per query. After validation, spread and evidence count remain correlated at 0.54 rather
than near the value of 1 that would make them inseparable, so the primary analyses compare spread levels within fixed evidence
counts instead of treating pooled spread as independent of count. Existing benchmarks, by contrast, have nearly empty coverage above
about 55 degrees under the same encoder, whereas SpreadRAG populates that region densely. Experiments score every passage exactly,
so recall reflects ranking rather than index approximation error.

The intervention experiments all use the same queries, corpus, and first-stage encoder, which makes the interface the variable
rather than the model. The dense baseline issues one query vector. The reranked baseline rescores only its top-100 candidates with a
cross-encoder before evaluation at a smaller cutoff, so it can reorder what was found but cannot recover a gold passage that never
entered those candidates. Query decomposition generates several sub-queries, searches the full corpus independently for each one,
and fuses passage scores by maximum, while its reranked variant rescores the fused top-100 candidates. Fine-tuning instead updates
the query and passage encoders with a multi-positive contrastive objective, either through a low-rank adapter or in full, and then
requires re-embedding the corpus under the changed geometry.

## Evidence

Recall@20 declines with evidence spread within SpreadRAG and within existing benchmarks, and SpreadRAG shows the same separate
decline for every evidence count from two passages through seven passages, compared with a single pooled trend that could have been
explained by larger gold sets in the high-spread bins. Evidence count remains an additional difficulty, since needing more passages
is harder at the same spread, but it does not explain this relationship away.

The decline is far steeper for dense single-vector retrievers than for sparse methods that never compress the query into one dense
vector. From the lowest to the highest spread bin, Recall@20 drops by 0.48 to 0.70 for dense models, exemplified by
Qwen3-Embedding-8B falling from 0.931 at low spread to 0.228 at high spread, compared with drops of only 0.22 to 0.26 for sparse
models, exemplified by BM25 falling from 0.755 at low spread to 0.492 at high spread, with the sparse retrievers overtaking every
dense model in the highest bins. The contrast is even larger for MRR@20, which falls by only 0.009 for BM25 and 0.023 for SPLADE
from low to high spread, compared with falls of 0.18 to 0.41 for dense models across encoders ranging from the smaller 1B-class
systems up to the larger 8B-class systems. Dense models there are binned by the other encoders' spread, not their own geometry.

Exact scoring of the full corpus confirms that the effect is not specific to the construction encoder. Across eight encoders scored
in their native spaces, Recall@20 drops by 0.497 to 0.733 from the model-specific lowest spread deciles to the highest, compared
with nDCG@20 drops of 0.383 to 0.602 over the same low-to-high comparison. Nemotron-3-Embed-1B retains the most high-spread
Recall@20 at 0.456, compared with 0.067 to 0.240 for the other seven encoders at high spread, yet it still drops by 0.497 from its
own low-spread level of 0.953 to that high-spread level. Encoders also largely agree on spread orderings once evidence count is
controlled, so the axis is shared rather than invented by one model.

Growing the corpus sharply amplifies the problem. Expanding from 20,000 to the full 369,281 passages, roughly an 18-fold increase
with all gold passages retained and only distractors added, raises the relative Recall@10 loss from 5% in the lowest-spread band to
52% in the highest band, compared with the same corpus growth applied to every band. The pattern repeats for Nemotron-3-Embed-1B,
whose relative loss rises from 1.3% at low spread to 39.0% at high spread over the identical 20,000-to-full-corpus expansion.
Because only the distractor population changes in this experiment, the result shows that corpus scale itself makes broad coverage
more expensive, and that small-corpus evaluation understates the single-vector bottleneck relative to deployment scale.

The alignment diagnostic rules out a purely directional explanation. On SpreadRAG, Recall@20 falls from 93.88% in the lowest spread
quintile to 23.67% in the highest quintile overall, compared with a mean query radius that rises from 53.20 degrees in the lowest
quintile to 76.65 degrees in the highest. Restricting the comparison to queries whose alignment gaps are comparable, between 9.2
degrees and 17.5 degrees, still leaves Recall@20 at 99.6% in the lowest quintile versus 28.6% in the highest, compared with the
unrestricted fall just stated. High-spread queries are therefore not simply queries whose vectors happen to be badly aimed.

Among interventions, decomposition trades low-spread recall for high-spread robustness rather than lifting every case. The dense
baseline reaches a mean Recall@20 of 0.632 from 0.938 at low spread down to 0.236 at high spread, a drop of 0.702, whereas
seven-sub-query decomposition reaches a mean of 0.675 from 0.818 at low spread down to 0.628 at high spread, a drop of only 0.191,
at the cost of seven full-corpus searches compared with one search for the dense baseline. Three-sub-query decomposition sits
between them, falling from 0.778 at low spread to 0.377 at high spread for a drop of 0.401, compared with 0.191 for seven
sub-queries, so more sub-queries shrink the gap, not only the mean. Reranking, by contrast, leaves dense mean Recall@20 almost
unchanged at 0.632 without it compared with 0.629 with it, and leaves dense high-spread recall almost unchanged at 0.236 without
reranking compared with 0.246 with reranking, because gold passages missing from the first-stage candidates cannot be ordered into
the results. For decomposed retrieval, reranking raises mean Recall@20 from 0.675 to 0.699 compared with no reranking, yet lowers
high-spread Recall@20 from 0.628 to 0.554, widening the spread gap even as the average improves.

Fine-tuning gives modest and uneven gains compared with changing the interface. Mean Recall@10 rises from 0.527 for the frozen base
encoder to 0.545 with LoRA and to 0.560 with full fine-tuning over the same test queries, with gains concentrated at higher spread,
yet 22% to 26% of test queries perform worse after fine-tuning than they did with the frozen encoder. The relative low-to-high
decline remains at least 68% after fine-tuning, compared with 86% for the base model over the same spread bins, so most of the
spread penalty survives. Full fine-tuning contracts the mean gold-set radius from 44.0 degrees to 22.2 degrees compared with the
base geometry, yet Recall@10 improves by only 0.033 over that same comparison, which shows that pulling gold passages together is
insufficient unless they also improve relative to nearby distractors competing for the budget.

Downstream, retrieval failures appear mainly as omitted claims rather than invented content. With one required claim extracted per
gold passage, retrieved context yields coverage (the fraction of those claims stated in the answer) of 0.459 to 0.562 across
retrievers, compared with 0.855 to 0.885 under gold context and 0.106 to 0.109 with no context, while coverage declines with spread
under every retrieved condition compared with little low-to-high difference under gold or closed-book conditions. When a claim's
source passage is absent from the top-10, the claim is expressed in only 1.5% to 1.8% of cases, compared with 83.6% to 85.2% when
the source passage is present, and 93% to 97% of the gold-to-retrieved coverage gap is attributed to missing source passages rather
than to unsupported generation. Generated claims have a contextual support rate of 0.998 to 0.999, compared with only 0.6% to 1.9%
of answers containing an unsupported claim, so the generator is mostly faithful to what it received and silent about what it did
not.

## How to apply it

For evaluation, report retrieval quality by spread band at fixed evidence count instead of reporting only one aggregate Recall@K. A
single mean can hide exactly the failure that matters here, because a system can look strong overall while failing on dispersed
evidence that production queries may contain in larger proportion. Build the evaluation at realistic corpus scale with exact or
otherwise controlled scoring, since the loss from growing 20,000 passages to the full 369,281 passages is far larger in the highest
band at 52% than in the lowest band at 5%, so a small-corpus benchmark will systematically flatter single-vector retrieval for the
hardest multi-evidence queries.

For system design, treat dispersed evidence as a candidate-generation problem first. If a query combines several distinct facets,
entities, or evidence types, distribute the search across targeted sub-queries and fuse the results rather than asking one vector to
cover every facet, because seven sub-queries lift high-spread Recall@20 to 0.628 compared with 0.236 for the single-vector baseline
over the same high-spread cases. Budget for the extra full-corpus searches that decomposition requires compared with a single
search, and consider cheaper fallbacks such as hybrid dense-plus-sparse retrieval for suspected high-spread queries, since sparse
BM25 retains 0.492 Recall@20 at high spread compared with 0.228 for the large dense exemplar at the same end of the spread axis. Do
not expect a cross-encoder reranker to repair this failure mode on its own, because reranking the top-100 candidates leaves
high-spread dense recall at 0.246 compared with 0.236 before reranking when the needed passages were never candidates to begin with.

If you fine-tune the encoder, aim the objective at the competition that actually causes failure. Contracting gold geometry from a
mean radius of 44.0 degrees to 22.2 degrees bought only a 0.033 Recall@10 gain over the base model, compared with the larger
high-spread gain obtained by decomposition over the same difficulty axis, so training should improve gold passages relative to
nearby distractors rather than merely pulling gold passages toward each other. Check for regressions per query rather than only on
average, since 22% to 26% of fine-tuned test queries got worse than the frozen baseline compared with the queries that improved, and
keep the option of routing between the base, fine-tuned, sparse, and decomposed paths by query type.

Finally, measure the answer consequences directly. Track required-claim coverage and omissions alongside recall, because a claim
whose source is present in the top-10 is expressed 83.6% to 85.2% of the time compared with only 1.5% to 1.8% when the source is
absent, which means most high-spread answer failures will present as missing content rather than as visibly wrong content. Where
gold labels exist offline, compute spread per encoder and per evidence count to find the vulnerable slice before users do. Where
they do not exist in production, use the structure of the query and the divergence of targeted sub-query results as practical
signals of dispersion, and route those queries to the multi-search interface whose advantage appears precisely when one vector
cannot cover the evidence.
