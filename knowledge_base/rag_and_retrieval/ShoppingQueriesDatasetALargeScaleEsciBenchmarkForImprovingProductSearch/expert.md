> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Shopping Queries Dataset: A Large-Scale ESCI Benchmark for Improving Product Search

This paper is infrastructure, not modeling: a 130K-query, 2.6M-judgement multilingual product-search
benchmark with a four-grade ESCI ontology and three KDD Cup'22 tasks. Its value rests on sampling
discipline, label quality, and metric design — each defensible, each with caveats an expert user
must price in.

## Claims vs. evidence

**Claim 1: Breadth plus depth at scale.** Large version: 130,652 queries, 2,621,738 judgements (depth 20.1); harder ranking subset: 48,300 queries, ~1.12M judgements (depth 23.2); English, Spanish, Japanese. Evidence is strong: per-locale query/judgement/depth tables are consistent, splits are query-stratified 70/15/15, and records expose title, description, bullets, brand, color, locale, and Amazon catalog linkage. The breadth-plus-depth contrast with MS MARCO / TREC-DL / NLQEC is credible.

**Claim 2: ESCI beats binary relevance for shopping.** Exact / Substitute / Complement / Irrelevant is motivated by the `iPhone` → charger case and attribute-sensitive pairs (`plastic water bottle 24oz`, gluten-free bread, telescope vs. socks), operationalized as graded nDCG gains E 1.0 / S 0.1 / C 0.01 / I 0.0. Well-argued, but Complement (2.89% large, 5.13% small) is too rare to move metrics and overlaps Substitute conceptually.

**Claim 3: Deliberately hard queries.** Mining targets production-model failures via click-distribution anomalies, negation regexes (`energy bar without nuts`), complex parse patterns (`gluten free english biscuits`), price anomalies, near-perfect filtering, and short NLQEC queries. Label shift supports it: small set 43.7% Exact vs. 65.2% large, with deeper lists (23.2 vs. 20.1). But the authors admit bias from the choice of production baselines, so "model-agnostic hardness" is overstated.

**Claim 4: High-quality labels.** Minimum three annotations per pair, majority-vote gold, annotators viewing the live Amazon detail page, audit of 100 cases per language at 91% agreement (>96% Exact vs. Not-Exact). Solid, not exceptional: ~9% residual noise, half of it systematic leniency toward Substitute over Irrelevant; only ~15% of disagreements are extreme Exact-vs-Irrelevant errors.

**Claim 5: Neural beats lexical with headroom.** Task 1 neural stack (fine-tuned MS MARCO Cross-Encoder for English, multilingual MPNet for ES/JP) hits 0.852 nDCG vs. 0.563 default Terrier BM25; Task 2 frozen mBERT MLP hits 0.656 micro-F1, Task 3 0.780 F1. Directionally true, but baselines are deliberately weak — frozen encoders, title-only inputs, one epoch, binarized ranking labels — so "headroom" partly measures underfitting.

## Genuinely new vs. repackaged

The novelty is the combination, not any ingredient. Graded relevance, multilingual e-commerce
queries, catalog-grounded items with multi-level text, and failure-oriented sampling each predate
this work. No prior public collection joined all four at this scale with ~20 results per query plus
a shopping-specific four-way ontology tied to ranking, multiclass classification, and substitute
detection in one harness.

Repackaged: the ranker is a standard fine-tuned Cross-Encoder plus MPNet with cosine loss; the
classifier is frozen mBERT with max-pooling, concatenation, and a 128-unit MLP head; nDCG and
micro-F1 are textbook choices for graded, imbalanced labels. Even the mining recipe — behavioral
signals plus negation/parse regexes — is production folk wisdom formalized, not sampling theory. The
durable contribution is benchmark engineering: an easier classification superset plus a harder NDCG-
filtered ranking subset, guaranteed non-Irrelevant results per ranking query so nDCG is always
defined, and a reusable task/metric harness.

## Weaknesses and blind spots

First, the BM25 comparison is a strawman. Default Terrier config with no Japanese preprocessing
scores 0.136 nDCG on Japanese vs. 0.840 neural; the paper concedes unfairness. The 0.852-vs-0.563
gap shows tuned encoders beat untuned lexical search — not a general dense-vs-lexical verdict.

Second, the S-vs-I boundary is the weakest link. "Fundamental mismatch" is resolved inconsistently,
with annotator leniency toward Substitute; Complement (track pants for running shoes) is under-
specified and vanishingly rare yet occupies a full grade and class. Expect noisy S/C/I supervision
to cap classifier ceilings.

Third, "multilingual" is thin: three locales, English at 74.5% of large-version and 61.8% of small-
version queries, and a persistent English edge on frozen encoders (Task 2: 0.685 EN vs. 0.580 ES,
0.595 JP; Task 3 gaps roughly half that) deferred to future work. Tokenization, morphology, catalog
skew, and translationese go unexamined.

Fourth, baselines undersell modern retrieval. Title-only ranking ignores the descriptions and
bullets the dataset provides; ranking training binarizes E=1 else 0, discarding the graded signal
the metric rewards; there are no dense-biencoder recall, hybrid, LLM-rerank, calibration, latency,
session, price, or personalization analyses. Mobile/voice stringency is invoked but never measured.

Fifth, reproduction risk: private-test details withheld during competition, prose/table BM25
mismatch (0.551 vs. 0.563), small-version counts appearing as both 1,118,170 and 1,118,117, and
inevitable Amazon catalog drift. Treat exact reproduction as approximate.

## Applicability

Transfers best as evaluation discipline and negative-mining template, not verbatim training data.
Reuse the graded framing, hard-query taxonomy, and breadth-plus-depth reporting for any catalog,
help-center, or marketplace stack: rank E > S > C > I with explicit gains, require one acceptable
result per test query, and report per-locale slices instead of a pooled number one weak locale can
drag down. Build a held-out challenge split alongside a random split with the five mining signals,
document the mining-model bias, and make Exact-vs-Not-Exact (>96% agreement here) the primary
contract with S/C/I as auxiliary heads and adjudication concentrated on S-vs-I.

**Relevance to my work**
- **AI/ML engineering:** reuse the 70/15/15 query-stratified splits and nDCG-plus-micro-F1 pair; keep the frozen-mBERT MLP as a floor baseline to beat with fine-tuned bi-encoders, cross-encoder rerankers, and title-plus-bullet-plus-description fusion.
- **Agentic systems:** adopt ESCI as reward-shaping vocabulary — Exact = success, Substitute = penalized fallback, Complement = cross-sell action, Irrelevant = failure — and mine agent fallback traces with the negation and attribute-parsing patterns.
- **The Elisity data platform:** port the challenge-query taxonomy to internal search and retrieval-augmented pipelines, add per-locale and per-category nDCG slices to dashboards, and prefer Exact-agreement audits where labeling budget is constrained.

## What this changes

It moves product-search evaluation from binary hit-or-miss to graded fitness-for-purpose: a
substitute is not a failure, an accessory is not a match, and metrics should penalize accordingly.
Practically, it legitimizes dual test sets — representative plus adversarial — since the 21-point
Exact-rate gap between versions shows how a single pooled number misleads. It normalizes catalog-
linked, feature-rich retrieval objects over title-only corpora, even though its own baselines
underuse those fields. It does not move the modeling frontier; the neural wins reflect weak
baselines and leave dense retrieval, hybrid fusion, and calibrated classifiers open.

## Verdict

Real scale, a motivated ontology, audited-if-noisy labels, and a clean three-task harness — offset
by a strawman lexical baseline, fragile S/I boundary, thin multilinguality, and underpowered
reference models. Use it to grade rankers and copy its hard-mining and graded-metric discipline, not
as ground truth on architectures or cross-lingual generalization. On that basis: **trial**
