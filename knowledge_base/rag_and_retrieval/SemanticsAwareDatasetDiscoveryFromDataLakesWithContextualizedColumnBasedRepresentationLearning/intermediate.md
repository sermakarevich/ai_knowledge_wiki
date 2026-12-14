> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Semantics-aware Dataset Discovery from Data Lakes with Contextualized Column-based Representation Learning — Intermediate

## The problem

Data lakes keep growing as governments, companies, and research groups publish tables, but dataset search engines that match keywords against incomplete metadata miss tables whose names and values are written differently.
Engineers instead need direct table search over open and enterprise lakes: given a query table, find the lake tables unionable with it, plus nearby tasks such as joinable-table search, domain discovery, and column clustering.

Prior union-search systems score pairs of columns in isolation and then aggregate, using bag-of-tokens, bag-of-embeddings, distribution similarity, regular-expression features as in D3L, or knowledge-base relations as in SANTOS.
Supervised type detectors such as Sherlock and SATO cover only a fixed set of types (78 types in the reported experiments), so they are not a general unionability solution.

The motivating example makes the gap concrete. Query Table A records travel expenses with Destination values that are cities such as London, Ottawa, and Bristol, plus a Year that is part of a travel date.
Table B records other travel with Destination values that are nations such as France, Belgium, and China. Table C records bird observations with Location values that are cities and a Date that is a bird-discovery year.

Single-column scoring prefers Table C over Table B for query Table A, which is the wrong answer when whole-table meaning is considered.
Syntactic overlap and containment Jaccard between the two Destination columns of Tables A and B is 0, so token overlap sees no match where a semantic match exists.
Average word embeddings place city vectors far from nation vectors, while an ontology puts Tables A and C in the same class and Table B in a different but related class, so both signals also point the wrong way.
Worse, the Year column in Table A can align with Date in Table C and Destination in Table A can align with Location in Table C, even though travel-year versus bird-discovery-year and travel-city versus bird-found-city mean different things.
Even relationship-aware scoring can be fooled when the Year-Destination pair in Table A looks unionable with the Date-Location pair in Table C through value overlap, because column representations were learned without table context.

The paper therefore poses two challenges. First, learn richer natural-language column semantics instead of averaging bag-of-word embeddings or comparing embedding distributions.
Second, use contextual information carried by other columns in the same table when learning each column representation.

## Main ideas

1. **Self-supervised contrastive column representation learning.** Starmie trains column encoders from pre-trained language models without labels by treating two randomly sampled columns as negatives and creating positives with data augmentation, encoding original and augmented batches into matrices Z_ori and Z_aug, and optimizing a SimCLR-style loss that pulls same-column views together while pushing apart all other pairs.

2. **Multi-column table Transformer for contextualized embeddings.** The input table is serialized by concatenating cell values with a separator token marking each column start, fed through a RoBERTa-style model with twelve or more Transformer layers, and the separator representations are read out as column embeddings, so identical surface values such as years mean bird-observation years or car-production years depending on neighboring columns via self-attention.

3. **Table-level augmentation with a multi-column contrastive loss.** Instead of transforming each column independently, batches are formed from all columns of sampled tables and augmented with cell-, row-, and column-level operators such as drop_cell, drop_token, sample and shuffle rows, and drop or shuffle columns, so aligned column pairs become positives while unaligned same-table pairs and cross-table pairs become negatives, averaged over the aligned set P; ablations favor simple column sampling on SANTOS Small and cell dropping on the TUS benchmarks.

4. **TF-IDF-based table preprocessing for language-model limits.** Because BERT-style models accept at most 512 sub-word tokens while real columns can hold thousands or millions, tokens are scored with TF-IDF, aggregated to cell scores and then row scores, and top rows, per-column cells, or per-column tokens are deterministically selected up to budget m, with cell-level TF-IDF sampling best on SANTOS Small and TUS Large and alphabetical ordering best on TUS Small in the reported settings.

5. **Thresholded bipartite matching inside filter-and-verification search.** Column unionability is cosine similarity with a lower-bound threshold tau that discards noisy edges, table unionability is the maximum-weight bipartite matching over that graph, and online top-k search replaces cubic-time linear scan over a cardinality-k heap with per-column candidate retrieval from simHash LSH or HNSW indices followed by cheap greedy upper- and lower-bound pruning before exact verification, accepting a small approximate-index recall loss for one-to-three orders of magnitude in speed.

## How it works

Offline, Starmie pre-trains the multi-column encoder with contrastive learning
and then infers one embedding per lake column into a vector index.
The single-column formulation encodes a batch and its augmented view
into Z_ori and Z_aug, each of size N by embedding dimension such as 768 for BERT,
concatenates them into 2N vectors, and minimizes a temperature-scaled loss with temperature fixed at 0.07 within the (0, 1] range,
where each directed term maximizes similarity of the same-column pair in the numerator
while minimizing similarity to the other 2N minus 2 elements in the denominator,
averaged over all 2N directed same-column pairs.

The multi-column extension keeps the same loss shape but changes what a positive is.
Tables are serialized with separator tokens, contextualized by the Transformer,
augmented at table level, and trained so that aligned column pairs across the two views attract
while unaligned pairs from the same table and all pairs from distinct tables repel,
which is what teaches the model to distinguish columns with different table contexts.
Preprocessing sits in front of all of this: TF-IDF scores rank tokens, cells, and rows,
and only the highest-ranked content up to the token budget is serialized,
which both fits the model window and explains why accuracy stays flat as row counts grow
where baselines degrade.

Online, column unionability is cosine similarity between stored embeddings,
kept only when it meets threshold tau, illustrated with tau set to 0.5 in the worked example
where a 0.3-similarity edge is discarded and the remaining maximum matching totals 2.15.
Exact top-k search would score every lake table with cubic-time bipartite matching,
so Algorithm 3 first builds a candidate set as the union of per-query-column index lookups,
then for each candidate computes a greedy upper bound that relaxes the one-edge-per-node constraint
and a greedy lower bound that builds a valid matching by descending edge weight,
both in sorting time in the number of edges.
If the lower bound already beats the current heap top, the table is inserted directly;
if the upper bound cannot beat the heap top, it is discarded;
otherwise exact verification decides.
Candidate generation uses simHash LSH for cosine similarity or HNSW multi-layer proximity graphs,
the latter credited for orders-of-magnitude faster nearest-neighbor lookup than hash buckets
and for making a 50M-table and 250M-column WDC corpus queryable.

## Evidence

Effectiveness is measured with MAP at k, precision at k, and recall at k averaged over five runs,
with k set to 10 on SANTOS Small compared with k set to 60 on the TUS benchmarks,
against generative ground truth on TUS and manual annotations on SANTOS Small.
On SANTOS Small, Starmie reaches MAP at 10 of 0.993 with recall at 10 of 0.737,
compared with 0.930 MAP and 0.690 recall for SANTOS, 0.891 MAP for SingleCol without context,
0.878 MAP for SATO, 0.782 MAP for Sherlock, and 0.523 MAP for D3L,
sitting only 1.8 points of recall below the 0.75 ideal recall imposed by about 13 ground-truth tables per query at k set to 10.
On TUS Small, Starmie reaches MAP at 60 of 0.991 with recall at 60 of 0.277,
compared with 0.984 MAP for the strongest baseline Sherlock and 0.954 MAP for SingleCol,
sitting below the 0.341 ideal recall for that benchmark.
On TUS Large, Starmie reaches MAP at 60 of 0.965 with recall at 60 of 0.238,
compared with 0.930 MAP for SATO and 0.902 MAP for SingleCol,
closest among tested methods to the 0.277 ideal recall.
Across all values of k, Starmie stays on top for precision and recall,
and grouped by column count, row count, and numeric-column share it stays flat
where SATO, Sherlock, and SingleCol fall as tables get larger.

A microbenchmark on eight 470-table lakes drawn from TUS Small checks the random-negatives assumption,
with MAP at 60 rising from 0.99 with two negative classes compared with 1.0 with three to nine negative classes,
and MAP at 120 peaking at 0.95 with five negatives compared with 0.89 with two negatives
and 0.92–0.94 with the other counts, so the effect of occasional false negatives is negligible.

Design-choice and efficiency results on SANTOS Small separate accuracy cost from speed gain.
Linear scan and bound pruning both score 0.993 MAP at 10, 0.984 precision at 10, and 0.737 recall at 10,
but pruning at 61 seconds per query compared with 96 seconds for linear scan,
because average verifications fall from 550 per query without bounds compared with 342 per query with bounds,
about a 38% reduction.
The LSH index at 0.932 MAP, 0.780 precision, and 0.580 recall in 12 seconds per query
compared with the HNSW index at 0.945 MAP, 0.810 precision, and 0.606 recall in 4 seconds per query
shows HNSW preserving accuracy as well or better than LSH while running much faster,
both far ahead of SATO at 0.878 MAP in 252 seconds, Sherlock at 0.782 MAP in 264 seconds,
and SingleCol at 0.891 MAP in 108 seconds on the same benchmark.
Preprocessing at 3.1 hours for pre-training plus 4.4 minutes for inference plus 10–30 seconds for indexing
compared with 7.6 hours for D3L indexes and 17 hours for SANTOS indexes
shows language-model training adds less overhead than existing index builds.

Scale results widen the gap.
On SANTOS Large, pruning runs 2 times faster than linear scan compared with LSH at 20 times faster than linear scan,
while HNSW averages around 300 milliseconds per query, about 220 times faster than linear scan
and 11 times faster than LSH, staying around 400 milliseconds as the lake grows to full size
where linear and pruning times keep climbing.
On full WDC, linear and pruning time out beyond 1M tables compared with LSH timing out at 2,520 seconds average on 10M tables,
while HNSW stays consistent at around 60 milliseconds up to the full 50M tables and 250M columns,
about 250 times more columns than the 5,000-table and 1M-column largest setting evaluated by prior union search.
As the requested result count k grows to 60, HNSW stays around 250 milliseconds per query,
reported as 3,000 times faster than linear scan compared with 400 times faster than LSH on that sweep.
Memory overhead on the 11 GB SANTOS Large lake is 359 MB without an index (3.26% overhead)
compared with 733 MB with LSH (6.66% overhead) and 749 MB with HNSW (6.81% overhead),
because condensed column vectors occupy only about 3% of lake size.

Generalization holds beyond union search.
On 25 WDC Rating regression tasks with gradient-boosted trees, Starmie retrieval plus left-join
reaches 0.0699 average mean squared error, a 14.75% reduction from the 0.0820 NoJoin baseline on 15 of 25 tasks improved
at 20.64% average improvement on improved tasks,
compared with 0.0753 error and 8.23% improvement for Jaccard and 0.0748 error and 8.82% improvement for overlap.
A congress-members case drops error from 0.1598 without augmentation compared with 0.1198 with Starmie retrieval,
because Starmie retrieves interest-group fundraising features where Jaccard retrieves an irrelevant dog-competition table sharing State.
On unsupervised column clustering over 119,360 WDC columns, Starmie yields 2,297 clusters
at 51.96 average size and 51.19 purity, compared with 30.5 purity for Sherlock and 37.36 purity for SATO
at similar cluster counts, while the single-column variant collapses to 20.38% purity,
and inspection finds finer-grained school, grocery-store, and song-name clusters absent from the original 78 types.

## How to apply it

Treat Starmie as an offline-embedding plus online-search pattern for any lake of CSV-like tables.
First profile the lake: if tables are wide, long, or numeric-heavy, plan on TF-IDF cell sampling
with per-column budgets, since that setting won on SANTOS Small and TUS Large in the reported ablations,
and validate alphabetical head sampling too because it won on TUS Small.
Pre-train or fine-tune the multi-column encoder with table-level augmentation,
starting from column dropping on cleaner lakes and cell dropping on noisier TUS-like lakes,
then infer one vector per column and load it into HNSW when queries must return in hundreds of milliseconds
or LSH when exact tooling matters more than tail latency.

At query time, expose the column-similarity threshold tau and result count k as tuning knobs:
raise tau above the 0.5 example value to cut noisy edges and verifications,
lower it to favor recall, and keep the greedy upper- and lower-bound pruning enabled
because it preserves the exact linear-scan scores while cutting verifications by more than a third.
Reuse the same embeddings for neighboring problems before building new pipelines:
retrieve the highest-cosine non-target column plus the target-column match and left-join after de-duplication
to preserve row count for ML feature augmentation, and build a cosine-similarity graph
with threshold such as 0.6 followed by connected components for unsupervised column clustering.
Track MAP at k and recall at k against ideal recall for the chosen k,
plus verifications per query, milliseconds per query, and index memory as a share of lake bytes,
since those four views together caught every major trade-off in the paper.
