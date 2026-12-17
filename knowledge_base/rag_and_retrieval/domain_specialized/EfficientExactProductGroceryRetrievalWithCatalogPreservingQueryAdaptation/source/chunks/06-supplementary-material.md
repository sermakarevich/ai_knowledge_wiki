# **Supplementary Material**

## **Supplementary Material**



Table S1. Evaluation resources and gallery scales. Every evaluation split preserves PID-level separation from training.


Split / resource Queries or pairs Catalog / PIDs


Curated source pool 358,220 pairs 183,165 PIDs
Training _∼_ 225,000 pairs 137,211 PIDs
Retailer A benchmark 6,172 queries 138,188 products
Retailer B evaluation 26,082 queries 156,351 products
Retailer C evaluation 3,255 queries 35,096 products
Shelf stress test 500 targets 4,580 products


**S1. Dataset Construction and Open-Set Evalu-**

**ation**


Sec. 4.1 reports the headline dataset sizes. The additional
details needed to interpret those results concern identity
separation, gallery construction, and target coverage. The
source pool contains 358,220 curated wild-to-catalog pairs
spanning 183,165 product identifiers, 2,832 categories, and
28,507 brands. Training uses approximately 225,000 pairs
with 137,211 distinct training product identifiers (PIDs).
Retrieval uses recall at rank _k_ (R@ _k_ ), with top-one recall
denoted R@1, and mean reciprocal rank (MRR).

Retailer A begins from 6,999 validated shopper photographs and is reduced deterministically to one query per
PID. Exact PID equality defines correctness, so visually
similar size, flavor, formulation, or package variants remain negatives. Every retained query has its target represented in the corresponding gallery. Retailers B and C follow the same identity-level exclusion principle, with 26,082
and 3,255 query PIDs disjoint from the training PID set and
156,351 and 35,096 successfully indexed catalog products,
respectively. The protocol therefore evaluates unseen product identities rather than memorized stock-keeping units
(SKUs).


**S2. Implementation and Evaluation Details**


Table S2 summarizes the query-side Low-Rank Adaptation
(LoRA) configuration and frozen-catalog implementation.
The table is included as a reproducibility reference rather
than as a second architecture description.

Training uses query-to-catalog information noisecontrastive estimation (InfoNCE) with _τ_ = 0 _._ 07, distributed all-gather yielding 192 catalog candidates per
query, and detached catalog embeddings. The selected
checkpoint is optimized for 8,000 steps with AdamW, a
500-step warmup followed by cosine decay, and gradient
clipping at 1 _._ 0. The fixed query image handling described in
the main Method is held constant across training and evalu


Table S2. Implementation summary for the two retrieval pathways. Only the query pathway is trainable; q/k/v/o abbreviates
query/key/value/output projections.


Query pathway Catalog pathway


Backbone SigLIP2-L SigLIP2-L
Adaptation LoRA in q/k/v/o of final 4 blocks; None
_r_ = 16, _α_ = 32

Head 3-layer Transformer None
Embedding 1024-d, _ℓ_ 2 normalized 1024-d, _ℓ_ 2 normalized
Trainable LoRA + query head No
Serving Encoded per query Precomputed persistent vectors


Table S3. Matched native 1024-dimensional catalog control. Both
configurations use the same recovered 137,948-image gallery; the
secondary benchmark measures product R@1. Results are from
one seed per model.


Catalog Shopper R@1 Shopper R@5 Product R@1


Frozen replica 85.50 **95.90** **89.54**
Trainable 1024-d LoRA **85.64** 95.41 88.64


ation.

The index-breaking comparison uses the same data and
optimization schedule but replaces the persistent native target representation with a trainable 256-dimensional target
head. The comparison does not isolate the effect of freezing, since catalog-side training and dimensionality change
together. External encoders are evaluated as released checkpoints on identical query and gallery identities while retaining their prescribed image transforms.


**S3.** **Catalog** **Persistence** **and** **Local** **Exact-PID**

**Discrimination**


**Native** **1024-dimensional** **catalog** **control.** We retrain
a frozen-catalog replica and a native 1024-dimensional
trainable-catalog control using the same seed (42), 225,185
valid pairs, catalog hard-negative bank, batch of 192
candidates, 500-step warmup, cosine schedule, and
fixed stopping step 8,000. The trainable control adds
zero-initialized rank-16, scale-32 LoRA modules to the
query/key/value/output projections of the catalog encoder’s
last four blocks and retains the native pooled representation.
The query path and preprocessing do not change; only the
trainable control receives catalog-side gradients.

The paired trainable-minus-frozen shopper R@1 difference is +0 _._ 15 percentage points (10,000-resample pairedbootstrap 95% confidence interval (CI) [ _−_ 0 _._ 65 _,_ +0 _._ 94]; exact McNemar _p_ = 0 _._ 75). The secondary product R@1 difference is _−_ 0 _._ 90 points. Confidence intervals characterize
uncertainty over the observed queries, not across training
seeds. The original catalog contained 138,188 PIDs and



11

Table S4. Separate, earlier negative-sampling study: heldout R@1 on 45,954 PIDs. The cross-column difference
is dimension-confounded; within-column differences compare
negative-sampling recipes.


Training configuration Frozen 1024-d Trainable 256-d


Random negatives 87.86 85.79
Catalog hard negatives **89.52** **87.40**
Hard negatives + rotation/masked- 89.37 86.76
autoencoder (MAE) masking


**Anchor** **Nearest #1** **Nearest #2** **Nearest #3** **Nearest #4**



cos 0.999

diff. brand,same type


cos 0.999

same type



cos 0.893

same type


cos 0.999

diff. brand,same type



cos 0.875
different type


cos 0.999

same type



cos 0.866
different type


cos 0.999

same type



Figure S1. Additional catalog-mined neighborhoods. DifferentPID products can approach cosine similarity one, concentrating
training on local exact-PID distinctions.


138,176 stored vectors; 137,948 files were recovered for
the matched evaluation, leaving two primary queries without target images, counted as misses for both systems. The
recovered-gallery evaluation is not pooled with the primary
stored-vector results. Query-only updates retain catalog
vectors; catalog-LoRA updates require re-embedding.


**Separate** **negative-sampling** **ablation.** An earlier recipe
study compares a 1024-d frozen configuration with a 256d trainable target across three settings on 45,954 held-out
PIDs. Their cross-configuration accuracy difference cannot
isolate freezing because catalog adaptation and embedding
dimension change together. Within each setting, however,
the comparison between random negatives and catalog hard
negatives isolates the negative-sampling recipe under that
architecture.

Catalog hard negatives increase R@1 by 1 _._ 66 and 1 _._ 61
points in the frozen and trainable recipe comparisons, respectively. Rotation ( _±_ 20 _[◦]_ ) and MAE-style query patch
masking (ratio 0 _._ 4) do not improve their selected settings
at the fixed budget. Neither study establishes repeatability
across training seeds.

The catalog neighborhoods make the sampler’s role concrete. Figure S1 shows additional different-PID products
occupying extremely tight cosine neighborhoods.


**S4. Additional Exact-Product Retrieval Neigh-**

**borhoods**


Figure S2 complements the successful examples in the main
paper with four archived queries that remain difficult after



Table S5. Additional-retailer retrieval with the unchanged queryadapted checkpoint. The main paper reports R@1; the complete
recall-at-rank- _k_ (R@ _k_ ) and mean reciprocal rank (MRR) values
are retained here.


Evaluation R@1 R@5 R@10 MRR


Retailer B 82.17 96.55 97.86 0.8857
Retailer C 88.02 97.60 98.56 0.9252


retrieval reaches the correct semantic neighborhood. Each
missed target is shown beside its highest-ranked alternatives
from saved full-gallery outputs.

The retrieved alternatives are semantically plausible
rather than gross category mistakes. Several catalog identities can be visually compatible with each loose-produce
query, whereas the packaged example retains finer productspecific cues. Sec. S5 examines the resulting appearanceonly boundary.


**S5.** **Residual** **Failures** **and** **the** **Appearance-**

**Only Limit**


Three of the four retained top-10 misses in Fig. S2 are
unpackaged blueberries, strawberries, and pineapple products. Their exact catalog PIDs may differ even when
the photographed item and several entries provide almost
no product-specific visual evidence beyond produce type.
The packaged sausage row confirms that conventional finegrained mistakes remain possible and is qualitatively distinct from the produce ambiguity.

Every query remains part of the aggregate metrics and no
post hoc packaging filter is introduced. The four archived
cases are not a dataset-wide frequency estimate. They
ground the limitation discussed in the main paper in observed retrieval neighborhoods. Shelf location, store assortment, metadata, or other context could resolve some of
these ambiguities without requiring the catalog representation to move.


**S6. Additional-Retailer Evaluations**


The unchanged 8,000-step query-adapted checkpoint is
evaluated beyond Retailer A while retaining the same
frozen-catalog operating point. Table S5 reports the complete retrieval metrics for the two additional retailers. No
retailer-specific adaptation is performed.

All Retailer B query PIDs are disjoint from the 137,211
training PIDs, every retained target is present in the gallery,
and six catalog images out of 156,357 scoped products
failed to fetch before indexing. All 3,255 Retailer C query
PIDs are likewise training-PID-disjoint, every retained target is present, and 35,096 of 35,098 scoped catalog products are successfully indexed. The evaluations therefore
broaden the transfer check over unseen product identities
without claiming that either retailer is entirely absent from



12

**Query** **Exact GT (missed)** **Ours top retrievals**


#1 #2 #3


0.58 0.58 0.58
GT absent from top 10


0.58 0.58 0.58
GT absent from top 10


0.59 0.58 0.57
GT absent from top 10


0.51 0.46 0.39


Figure S2. Residual errors separate appearance ambiguity from ordinary fine-grained mistakes. Three unpackaged-produce queries admit
several nearly indistinguishable catalog PIDs, placing exact identity near an image-only limit; the packaged row retains discriminative cues
but is misordered. All candidates and ranks come from saved full-gallery outputs.



![](../images/source-p13-1.png)

![](../images/source-p13-2.png)

![](../images/source-p13-3.png)

![](../images/source-p13-4.png)

![](../images/source-p13-5.png)

![](../images/source-p13-6.png)

![](../images/source-p13-7.png)

![](../images/source-p13-8.png)

![](../images/source-p13-9.png)

![](../images/source-p13-10.png)

![](../images/source-p13-11.png)

![](../images/source-p13-12.png)

![](../images/source-p13-13.png)

![](../images/source-p13-14.png)

Table S6. Measured serving and catalog-maintenance costs on the
evaluated hardware.


Operation Measured time


Reported image-only path **29.94 ms**
New-product catalog encode + append 15.55 ms / product
Catalog re-embedding 35.7 min
Network-served VLM reranking _∼_ 2.68 s / query


the training corpus.


**S7.** **Serving** **and** **Catalog-Maintenance** **Mea-**

**surements**


The main paper reports the aggregate online and maintenance costs. Table S6 reports the 29.94 ms image-only retrieval path, including recorded query preprocessing but excluding vision-language model (VLM) reranking, alongside
catalog maintenance.

The recorded remaining query transform takes 0 _._ 84 ms,
the query encoder takes 21 _._ 70 ms, and one-thread exact
FAISS (Facebook AI Similarity Search) lookup takes 7 _._ 40
ms, summing to 29 _._ 94 ms. No independent background


![](../images/source-p13-15.png)

![](../images/source-p13-16.png)

![](../images/source-p13-17.png)

![](../images/source-p13-18.png)

![](../images/source-p13-19.png)

![](../images/source-p13-20.png)

![](../images/source-p13-21.png)

removal timing entry is available. The measurements
separate per-query serving, local product insertion, and
collection-wide migration. A query-model release leaves
stored catalog vectors intact, while an index-breaking target
update requires the full rebuild. New products remain local
additions through one frozen catalog forward pass and an
index append.


**S8. Optional VLM Refinement**


The optional VLM stage reranks only the top-ten shortlist
produced by the visual retriever. Table S7 records the exact
image-only and reranked R@1 endpoints used in the main
accuracy-latency figure.


The smaller lift for Ours reflects the stronger visual starting point. The application can therefore use the millisecond
image-only path by default and invoke network-served semantic refinement only when the additional latency is acceptable.



13

**Detected shelf** **Crop** **Ours #1** **Marqo #1** **CLIP-B/16 #1**


det. 0.82 GT rank 1 GT rank 1 GT rank 1


det. 0.83 GT rank 1 GT rank 1 GT rank 1


det. 0.81 GT rank 1 GT rank 1 GT rank 1


det. 0.81 GT rank 1 GT rank 1 GT rank 1


Figure S3. Shelf retrieval for four matched detections. The overview is blurred to protect proprietary retail imagery; evaluated crops remain
visible. Table S8 gives the aggregate comparison.



![](../images/source-p14-1.png)

![](../images/source-p14-2.png)

![](../images/source-p14-3.png)

![](../images/source-p14-4.png)

Table S7. Image-only and top-10 VLM-reranked R@1 endpoints.


Retriever Image-only +VLM Gain


DINOv3-L 53.8 78.2 +24.4
CLIP-L/14 55.4 79.9 +24.5
UniCom 62.4 84.1 +21.7
Marqo-Ecommerce-L 71.9 87.6 +15.7
Ours **85.6** **90.5** **+4.9**


**S9. Multi-Object Shelf Query Shift**


You Only Look Once version 3 (YOLOv3) [27] supplies
boxes to the fixed single-product retriever. Each crop follows the unchanged query encoder and exact-FAISS path
over the same 4,580-product catalog, with no shelf-specific
retrieval adaptation or re-embedding. The detector recovers
430 of 500 targets, giving 0 _._ 86 recall.
End-to-end metrics retain all 500 targets and therefore
include detection misses. Ours reaches 84 _._ 7% conditional
R@1 and 72 _._ 8% end to end; specialized Marqo reaches
94 _._ 4% conditional R@1.


**S10. Public Catalog-Growth Check**


Products-10K provides the public-data counterpart to the
main catalog-growth result. With both towers fixed, 500



![](../images/source-p14-5.png)

![](../images/source-p14-6.png)

![](../images/source-p14-7.png)

![](../images/source-p14-8.png)

![](../images/source-p14-9.png)

![](../images/source-p14-10.png)

![](../images/source-p14-11.png)

![](../images/source-p14-12.png)

![](../images/source-p14-13.png)

![](../images/source-p14-14.png)

![](../images/source-p14-15.png)

![](../images/source-p14-16.png)

Table S8. Shelf retrieval over 500 targets and 4,580 products. Conditional R@1 excludes detector misses; e2e denotes end-to-end retrieval.


Method e2e R@1 e2e R@5 e2e R@10 e2e MRR Cond. R@1


Marqo-Ecommerce-L **81.2** **85.8** **86.0** **0.834** **94.4**
Ours 72.8 80.8 82.2 0.764 84.7
OpenAI CLIP-L/14 72.2 83.2 84.2 0.769 84.0
LoRA-adapted CLIP-B/16 69.4 81.0 83.2 0.744 80.7
UniCom ViT-L/14 68.2 81.8 83.8 0.741 79.3
DINOv3-L 65.0 81.4 83.8 0.717 75.6


evaluation identities are withheld and later appended without recomputing existing vectors.


Table S9. Products-10K additive catalog growth.


Setting R@1 _↑_ R@5 _↑_ R@10 _↑_


Before adding 500 **67.25** 82.65 87.49
After additive update 66.75         -         

R@1 changes by 0 _._ 50 points after gallery growth. The
supplied protocol does not establish identical before/after
query populations, so this difference is not interpreted as an
isolated effect of gallery growth. Only the new products are
encoded.



14
