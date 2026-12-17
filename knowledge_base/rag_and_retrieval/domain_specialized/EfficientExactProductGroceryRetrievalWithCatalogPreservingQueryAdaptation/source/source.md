# Efficient Exact-Product Grocery Retrieval with Catalog-Preserving Query Adaptation
PDF: https://arxiv.org/pdf/2612.20326
Source: https://arxiv.org/pdf/2612.20326
Kind: pdf
Fetched: 2026-12-17T09:15:39.849916+00:00
Tool: pdfparse

## **Efficient Exact-Product Grocery Retrieval with Catalog-Preserving Query** **Adaptation**

Snehal Singh Tomar [1,] _[†]_, Ali Maleky [2], Pradeep Karuturi [2], Shishir Kumar Prasad [2]


1Stony Brook University 2Instacart


stomar@cs.stonybrook.edu, _{_ ali.maleky,pradeep.karuturi,shishir.prasad _}_ @instacart.com



**Abstract**


_During_ _online_ _grocery_ _fulfillment,_ _in-store_ _shoppers_ _often_
_need to identify the exact product requested by a customer,_
_even_ _when_ _barcodes_ _are_ _unavailable_ _or_ _inconvenient_ _to_
_scan. Image-to-image retrieval offers a visual alternative by_
_encoding_ _shopper_ _photographs_ _and_ _catalog_ _images_ _into_ _a_
_shared feature space, typically using large-scale pretrained_
_vision_ _encoders._ _Grocery_ _retrieval,_ _however,_ _is_ _naturally_
_asymmetric._ _Catalog images are standardized, while shop-_
_per_ _photographs_ _vary_ _in_ _viewpoint,_ _lighting,_ _clutter,_ _and_
_occlusion._ _Jointly_ _updating_ _both_ _encoders_ _can_ _also_ _re-_
_quire regenerating a large catalog index._ _Frequent changes_
_in_ _inventories_ _and_ _visual_ _models_ _make_ _such_ _maintenance_
_particularly_ _relevant_ _to_ _retail_ _systems._ _We_ _therefore_ _first_
_select_ _a_ _strong_ _pretrained_ _visual_ _encoder_ _and_ _then_ _adapt_
_the_ _shopper-query_ _pathway_ _while_ _preserving_ _the_ _catalog_
_representation._ _Query-to-catalog_ _contrastive_ _learning_ _and_
_catalog-space_ _hard_ _negatives_ _improve_ _fine-grained_ _match-_
_ing_ _without_ _changing_ _stored_ _catalog_ _vectors._ _On_ _6,172_
_unseen-product_ _shopper_ _queries_ _against_ _138,188_ _catalog_
_entries,_ _our_ _image-only_ _retriever_ _achieves_ 85 _._ 64% _top-one_
_recall (R@1) on a reported_ 29 _._ 94 _-millisecond (ms) retrieval_
_path._ _A native 1024-dimensional trainable-catalog control_
_yields_ 85 _._ 64% _R@1, compared with_ 85 _._ 50% _for a retrained_
_frozen-catalog_ _replica_ _on_ _the_ _same_ _recovered_ _gallery._ _The_
_difference_ _is_ _not_ _statistically_ _significant_ _(p_ = 0 _._ 75 _)._ _Cata-_
_log_ _preservation_ _consequently_ _avoids_ _a_ _full_ _embedding_ _re-_
_fresh when only the query model changes._ _Optional vision-_
_language semantic refinement increases R@1 to_ 90 _._ 5% _,_ _at_
_approximately_ 2 _._ 68 _seconds_ _per_ _query_ _in_ _network-served_
_measurements._


**1. Introduction**


Online grocery platforms increasingly rely on the same visual retrieval problem across several in-store workflows,


†Work done during an internship at Instacart.


|(b|Ours + Gemini 90.5 b) Accuracy vs. rebuild c|
|---|---|
|||
||~~**Ours  85.64**~~|
|<br>**Trainable  84.11**|<br>**Trainable  84.11**|



![](../images/source-p1-1.png)

Figure 1. Accuracy and catalog-update cost. (a) Image-only
retrieval and optional Gemini reranking. (b) The earlier 256dimensional trainable-catalog control reaches 84.11% top-one recall (R@1) with a 35.7-minute rebuild. Unlike the native 1024dimensional control in Sec. 4.4, the comparison also changes embedding size.


mapping a noisy shopper photograph of a product to its
exact product ID (PID) in the online catalog. During fulfillment, a shopper may need to verify the exact requested
product or identify the correct replacement when it is unavailable. The same exact-PID resolution can also support in-store product discovery by linking a photographed
item to granular nutrition, allergen, or health information.
Exact matching is harder than category recognition, since
packages can share brand, color, and layout while differing only in size, flavor, or formulation, while shopper photographs depart sharply from catalog hero images in viewpoint, illumination, occlusion, clutter, and scale. Our shopper imagery comes from a large retail platform with approximately 13 million catalog products. The platform
scale motivates catalog reuse, although the experiments use
explicitly scoped catalogs. Catalogs and retrieval models
evolve independently, motivating accurate retrieval without
repeated catalog-wide recomputation.


Figure 1 shows image-only and vision-language model
(VLM) refinement alongside the maintenance cost of
an earlier dimension-unmatched control. The nativedimension comparison appears in Sec. 4.4.


Many image-to-image retrieval systems embed queries
and candidates in a shared space and jointly adapt both
sides through contrastive learning. Joint adaptation leaves



Ours

Marqo-Ecom-L

UniCom-L/14

CLIP-L/14

DINOv3-L



50 60 70 80 90
**Top-1 recall (%)**



90

88

86

84







0 35.7
**Rebuild time (min)**



1

both representation domains movable, even though grocery retrieval is strongly asymmetric. Catalog hero images
are standardized and comparatively clean, whereas shopper
photographs carry most of the domain shift. Updating the
catalog encoder consequently moves an already useful target representation and invalidates the embeddings stored in
the retrieval index, creating the catalog-migration problem
studied more broadly in compatible retrieval [24, 28, 30].
When an update changes the catalog representation, regenerating the stored embeddings and updating the index adds a
catalog-wide maintenance operation to the release process.
We therefore impose catalog preservation as a design constraint and seek lightweight adaptation on the query side.


The asymmetry motivates a two-stage design. We
first compare pretrained retrieval foundations to identify
a suitable catalog space, then preserve that representation and concentrate lightweight learning on the shopperimage pathway. We formulate the resulting system as
_frozen-catalog asymmetric retrieval_ . A fixed Sigmoid Loss
for Language-Image Pretraining 2 (SigLIP2-L) catalog encoder [36] defines a persistent target space, while LowRank Adaptation (LoRA) [14] and a learned Transformer
head [37] adapt the query pathway. Hard negatives are
mined in the same catalog space to expose the query
encoder to near-duplicate products that determine exact
stock-keeping unit (SKU) errors. On the primary benchmark, query adaptation improves R@1 from 82 _._ 91% for the
preprocessing-matched frozen backbone to 85 _._ 64%, while
retaining its catalog embeddings.


Table 1 isolates the query-adaptation gain from pretrained backbone selection. A query-model update can
reuse the existing catalog vectors, avoiding the measured
35 _._ 7 minutes required to regenerate 138,188 catalog embeddings. A native 1024-dimensional catalog-adaptation
control, matched in output dimension and training recipe,
yields 85 _._ 64% R@1 compared with 85 _._ 50% for a retrained
frozen replica ( _p_ = 0 _._ 75) on the same recovered gallery.
Supplementary Sec. S3 reports the statistical interval and
single-seed scope.


The resulting serving tradeoff is practical. Our imageonly retriever exceeds the strongest evaluated external baseline, Marqo-Ecommerce-L [43], by 13 _._ 78 R@1 points.
Its measured retrieval path takes 29 _._ 94 ms on a single
NVIDIA A10G with one-thread Facebook AI Similarity
Search (FAISS) over the 138,188-product catalog, excluding network-served VLM reranking. Optional Gemini 2.5
Flash reranking [11] raises Ours to 90 _._ 5%, but takes approximately 2 _._ 68 s per query in our network-served measurements. Ours gains only 4 _._ 9 R@1 points from reranking, compared with gains of 15 _._ 7–24 _._ 5 points for competing retrievers; all but Marqo remain below our image-only
accuracy even after reranking. Semantic refinement thus
remains optional for Ours, rather than a default serving de


pendency.

We evaluate on a corpus of actual shopper photographs
paired with catalog images, comprising 358,220 curated
wild-to-catalog pairs spanning 183,165 products across
multiple retailer sources. The primary benchmark searches
6,172 PID-disjoint shopper queries against 138,188 catalog
products, with no evaluation PID seen during training. The
open-set evaluation combines retrieval quality with measured serving latency and catalog-update cost, moving beyond accuracy on a fixed gallery toward constraints that
govern deployment in evolving retail systems.

Our contributions are threefold:

- We study exact-product grocery retrieval under a catalogpreserving constraint, first selecting a pretrained foundation and then concentrating lightweight adaptation on the
domain-shifted shopper pathway.

- We establish a strong low-latency visual operating point,
reaching 85 _._ 64% R@1, the highest among evaluated
image-only retrievers, on a measured 29 _._ 94 ms retrieval
path excluding VLM reranking. Optional VLM reranking
reaches 90 _._ 5% at substantially higher measured latency,
making semantic refinement an optional accuracy stage
rather than a serving dependency.

- We evaluate the accuracy-maintenance tradeoff on
a production-derived, open-set 138,188-product grocery benchmark, including a native-dimension catalogadaptation control, serving costs, and reuse across retailer
and multi-object queries.

The study connects query-side specialization in a persistent catalog space to retrieval accuracy and avoided index
recomputation.


**2. Related Work**


Exact-product retrieval intersects fine-grained retail recognition, representation learning, embedding compatibility,
and efficient search. We review these areas through the deployment constraints most relevant to our setting, namely
improving the query model without invalidating the indexed
catalog and preserving an efficient query-time path.


**Exact-product** **recognition** **in** **retail.** Retail vision has
long studied matching clean exemplars to products observed in stores. GroZi-120 established grocery in-vitro-toin-situ recognition [21], followed by exemplar-based shelf
recognition, mobile product search, and domain-invariant
grocery embeddings [9, 29, 35]. Detection datasets address
cluttered scenes and dense localization [6, 7, 10], while oneshot recognition, IncreACO, and Products-10K broaden supervision and vocabulary scale [2, 17, 40]. Most of these
settings emphasize classification, detection, checkout, or
fixed candidate sets. Our focus instead lies in open-set
shopper-photo to catalog retrieval where the catalog and retrieval model evolve independently.



2

**Representation** **and** **contrastive** **learning** **for** **retrieval.**
Contrastive Language-Image Pretraining (CLIP), ALIGN
(A Large-scale ImaGe and Noisy-text embedding), SigLIP
and its successor SigLIP2 provide strong transferable representations [15, 26, 36, 42], while self-distillation with
no labels (DINO) models offer complementary vision-only
features [5, 23, 32]. Retrieval descriptors [12, 25], UniCom [1], and Marqo-Ecommerce [43] further specialize
representations for instance or product search. Contrastive
and metric-learning objectives depend strongly on negative
selection [18, 22, 33, 34]. Exact-product retrieval makes
this choice especially consequential since difficult negatives
are often near-identical different-PID variants. We therefore pair unidirectional query-to-catalog contrastive learning with hard negatives mined from the persistent catalog
space.


**Compatible** **and** **asymmetric** **representations.** A separate literature studies model evolution without invalidating
stored features. Backward-compatible embeddings align
new representations with existing ones [20, 30, 38], while
boundary-aware compatibility, stationary representations,
and online backfilling reduce model-replacement or gallerymigration cost [3, 24, 28]. Asymmetric metric learning
and cross-model compatibility connect representations produced by different models [4, 31], while QuARI learns
query-conditioned retrieval-time transformations [39]. LiT
locks the image tower while learning a paired text representation [41]; we instead lock the catalog image tower and
adapt the query image tower for exact-PID retrieval. Fixing the catalog space from the outset also removes modelupgrade dependence on gallery migration, whose delay
or failure can otherwise interrupt deployment. We evaluate this retail-specific design through pretrained foundation
comparisons, query-side adaptation, and measured catalog
re-embedding cost.


**Efficient** **retrieval** **and** **VLM** **reranking.** Faiss and
ScaNN enable large-scale similarity search once embeddings are available [13, 16], while multimodal models can
refine an initial candidate set with richer reasoning [19].
Their added inference cost motivates separating a fast
image-to-image path from optional semantic refinement.
Our system therefore searches a frozen Faiss index by default and uses Gemini 2.5 Flash only to rerank the top ten
when the deployment latency budget permits.


**3. Method**


Exact-product retrieval in an evolving retail catalog imposes
two requirements beyond matching accuracy: model updates should not invalidate the indexed catalog, and the primary retrieval path should remain inexpensive enough for



where ( _xi_ _[, x]_ _i_ [)][ is a matched query-to-catalog pair and] _[ y][i]_ [is]

its product identifier (PID). Each PID identifies one product;
correctness requires retrieving the catalog item labeled _yi_ .
Similar size, flavor, and formulation variants remain distinct
products, making package-level discrimination central.

Figure 2 summarizes the resulting architecture. The
serving path in panel (a) keeps the catalog representation
and index persistent while applying learned specialization
to the incoming shopper image; optional VLM refinement
acts only on the retrieved shortlist. Panel (b) shows how
training realizes the same separation: gradients update only
the query pathway, while positives and mined hard negatives remain anchored in the fixed catalog space.

The query transform _Tq_ applies a fixed foreground standardization before resizing to 512 _×_ 512, while _Tc_ only resizes and normalizes the standardized catalog hero image.
The former uses an off-the-shelf background-removal utility [8]; it is fixed rather than learned, and the catalog representation remains the direct output of the frozen encoder.
Supplementary Sec. S2 records this input convention together with the model and evaluation configuration.


**3.2.** **Pretrained Representation Selection**


The catalog-preserving constraint makes the choice of pretrained representation consequential: it defines the target
space retained during subsequent adaptation. We compare
released retrieval encoders on the shopper-to-catalog task
and select SigLIP2-L as the foundation. The pretrained
comparisons characterize available representations, while
Table 1 separately reports the selected backbone before and
after query adaptation. Foundation selection requires no
catalog-side training.


**3.3.** **Lightweight** **Query** **Adaptation** **with** **a** **Fixed**
**Catalog**


Both towers are initialized from the SigLIP2-L visual encoder [36]. The catalog tower _fθ_ ¯ is completely frozen,
where _θ_ [¯] denotes fixed pretrained weights. The query tower



interactive serving. We address both in two stages: selecting a pretrained retrieval foundation, then treating its
catalog space as persistent while concentrating lightweight
adaptation on the domain-shifted query pathway. The
resulting framework couples frozen-catalog asymmetric
learning with catalog-space hard negatives and a direct
image-to-image serving path, while richer vision-language
model (VLM) reasoning remains optional.


**3.1. Overview and Problem Formulation**


Formally, let the training set consist of matched shopperquery and catalog-image pairs,



_D_ = _{_ ( _x_ _[q]_




_[c]_ _i_ _[, y][i]_ [)] _[}][N]_ _i_



_i_ =1 _[,]_ (1)




_[q]_ _i_ _[, x]_ _i_ _[c]_



where ( _x_ _[q]_




_[q]_ _i_ _[, x]_ _i_ _[c]_



3

![](../images/source-p4-1.png)





















![](../images/source-p4-2.png)



















Figure 2. Frozen-catalog asymmetry decouples query specialization from catalog migration. (a) The default image-only path searches a
persistent catalog index, with VLM reranking reserved for latency-tolerant requests. (b) Query-to-catalog information noise-contrastive
estimation (InfoNCE) updates only query-side Low-Rank Adaptation (LoRA) modules and the query head, while fixed catalog embeddings
also define the hard-negative neighborhoods. Model improvement therefore leaves the deployed reference space intact.



uses the same initialization but augments its final four encoder blocks with trainable LoRA parameters _ϕ_ and adds a
three-layer Transformer query head _hψ_ [37]. For a matched
pair, the normalized embeddings are



**q** _i_ = norm(︁



_hψ_ ( _fθ,ϕ_ ¯ ( _Tq_ ( _x_ _[q]_ _i_



_i_ [)))]



)︁



_,_



(2)



Training uses distributed all-gather over catalog embeddings, giving 192 in-batch catalog candidates per query under the final configuration. Catalog embeddings are detached from the graph, so optimization modifies only the
query-side LoRA parameters and query head.


**3.4. Catalog-Space Hard Negatives**


Random batches rarely contain different-PID products from
the same visual neighborhood by chance during contrastive
training. Exact-PID errors, however, typically involve products already nearby in the fixed catalog representation. We
therefore mine, for every catalog anchor _i_, its nearest products with a different PID,



**c** _i_ = norm( _fθ_ ¯( _Tc_ ( _x_ _[c]_ _i_ [)))] _[,]_



where **q** _i,_ **c** _i_ _∈_ R [1024] and norm( **z** ) = **z** _/∥_ **z** _∥_ 2. Stacking the
batch embeddings gives **Q** and **C**, with similarity matrix
**S** = **QC** _[⊤]_ as depicted in Fig. 2.

LoRA modules are inserted into the query, key, value,
and output projections of the final four query-encoder
blocks. For a pretrained projection **W** 0,

**W** ˜︂ = **W** 0 + _[α]_ _r_ **[BA]** _[,]_ _r_ = 16 _,_ _α_ = 32 _,_ (3)


where only the low-rank factors **A** and **B** are optimized.
The three-layer query head is also trainable; its parameters are separate from the LoRA adapter count. The catalog
tower receives no gradient and has no catalog-side projection head in the final model.

For a batch of _B_ matched pairs, we minimize a unidirectional query-to-catalog information noise-contrastive estimation (InfoNCE) objective,



_i_ [hard] = TopK _j_ : _yj_ = _yi_ **c** _i_ _[⊤]_



_N_ [hard]



_i_ **[c]** _[j][,]_ (5)



_B_

_j_ =1 [exp(] **[q]** _i_ _[⊤]_



_i_ **[c]** _[j][/τ]_ [)]



_Lq→c_ = _−_ [1]

_B_



_B_
∑︂


_i_ =1



log exp( **q** _[⊤]_ _i_



exp( **q** _i_ **[c]** _[i][/τ]_ [)]

∑ _B_ _[⊤]_



and construct training groups that deliberately place these
near-duplicate products in the same contrastive batch. Mining is performed in the same frozen space used at deployment, so the identity of a hard negative remains stable
throughout query-side training. Figure 5 shows differentPID products with cosine similarity near one, exposing
the tight visual neighborhoods that make exact-product retrieval difficult. Supplementary Sec. S3 provides additional
mined examples.


**3.5. Optimization and Persistent-Index Inference**


The selected model is trained for 8,000 optimizer steps with
AdamW, 500-step warmup followed by cosine decay, and



_,_ _τ_ = 0 _._ 07 _._


(4)



4

gradient clipping. Training updates only the query-side
LoRA modules and Transformer head. Catalog embeddings are computed once with _fθ_ ¯ and stored in a normalized
FAISS [16] inner-product index.

At inference, a shopper image is encoded once to obtain
**q** and exact nearest-neighbor search returns


TopK _j_ **q** _[⊤]_ **c** _j._ (6)


A query-model update changes neither **C** nor the existing FAISS index. New products require a frozen catalog
forward pass and an index append; modified catalog images likewise require updating their affected vectors. Existing, unchanged products do not require re-embedding after a query-model update. An optional VLM stage may
rerank the retrieved top- _K_ candidates when the application
can afford additional latency; the default path remains pure
image-to-image retrieval.


**4. Experiments**


We evaluate the two-stage design in Sec. 3, first comparing pretrained retrieval foundations and then measuring query adaptation within the selected catalog space.
We pair retrieval accuracy with serving and catalog reembedding measurements, and examine additional retailers, public catalog growth, and shelf queries. The native
1024-dimensional catalog-adaptation control is reported in
Sec. 4.4.


**4.1. Experimental Setup**


**Datasets** **and** **protocol.** Our production-derived grocery
corpus contains 358,220 curated wild-to-catalog pairs
across multiple retailer sources, spanning 183,165 product identifiers (PIDs), 2,832 categories, and 28,507 brands.
Training uses approximately 225,000 pairs with PIDdisjoint validation and test partitions. We anonymize the
primary retailer as Retailer A and the additional retailers
as Retailers B and C. Retailer A begins with 6,999 shopper photographs, is reduced to 6,172 unique-PID queries,
and searches a 138,188-PID union catalog; none of its
evaluation PIDs overlaps the 137,211 training PIDs. Retailers B and C contribute 26,082 and 3,255 PID-disjoint
queries against 156,351 and 35,096 successfully indexed
products, respectively. Products-10K supplies a public
catalog-growth check. Together, these settings test open-set
retrieval at practical industry scale, cross-retailer transfer,
and index maintenance. Supplementary Sec. S1 details the
splits, gallery policy, and identity checks.


**Comparisons** **and** **implementation.** OpenAI CLIPL/14 [26], DINOv3-L [32], UniCom ViT-L/14 [1], and
Marqo-Ecommerce-L [43] use released checkpoints and
are not adapted by us; the LoRA-adapted CLIP-B/16



comparison system is also evaluated as fixed. Every
method uses the same query and gallery identities with its
prescribed image transform, and normalized embeddings
are ranked by exact FAISS inner product. The native
1024-dimensional catalog-adaptation control is detailed
in Supplementary Sec. S3. Training runs on NVIDIA
A100 graphics processing units (GPUs), with distributed
all-gather yielding 192 catalog candidates per query.
Optional reranking uses Gemini 2.5 Flash over the top
ten. Serving latency is measured on NVIDIA A10G; the
reported 29 _._ 94 ms retrieval latency includes the recorded
query transform, encoding, and exact search, and excludes
VLM reranking. Supplementary Sec. S2 records the model,
input, and baseline configurations.


**Evaluation controls.** All primary queries have one exact
target PID in the candidate gallery, with no PID shared with
training. Every method searches the same candidate identities using exact normalized inner products. External checkpoints retain their prescribed transforms and are not trained
under a common in-domain recipe. Table 1 reports imageonly retrieval; optional VLM refinement is shown in Fig. 4.


**Metrics.** Recall at rank _k_ (R@ _k_ ) is the fraction of queries
retrieving the exact PID among the top _k_ _∈{_ 1 _,_ 5 _,_ 10 _}_ entries; mean reciprocal rank (MRR) averages the reciprocal
of the ground-truth rank. R@1 is primary for the exactproduct workflow using the first returned SKU. Serving latency and catalog-update cost are reported separately.


**4.2. Open-Set Retrieval with a Persistent Catalog**


**Foundation** **selection** **and** **query** **adaptation.** The pretrained comparisons establish the retrieval foundation before query-side learning. The selected SigLIP2-L representation reaches 82 _._ 91% R@1 without adaptation. With its
catalog embeddings fixed, LoRA and the query head increase R@1 to 85 _._ 64% and MRR from 0 _._ 8782 to 0 _._ 9028
(Table 1). R@5 and R@10 also improve over the
preprocessing-matched unadapted backbone. Query adaptation therefore improves the first-result ordering central to
exact-product matching.


**External** **comparison.** Table 1 establishes the imageonly operating point before external reasoning. Ours
reaches 85 _._ 64% R@1 and 0 _._ 9028 MRR, exceeding MarqoEcommerce-L by 13 _._ 78 R@1 points under the reported configurations. The preprocessing-matched backbone comparison above isolates the additional gain from query adaptation. The margin is largest where the exact-product
workflow acts, at the first returned SKU, while R@5 and
R@10 remain above 95%. The fuller protocol, backbone
reference, and baseline configurations in Supplementary



5

Table 1. Image-only retrieval on 6,172 unseen-PID shopper queries against 138,188 products. External methods are evaluated as released
and do not share a matched in-domain training recipe. The SigLIP2-L reference shares our query foreground standardization; the native
1024-d control is reported separately. R@ _k_ means recall at rank _k_, MRR means mean reciprocal rank, and ViT means Vision Transformer.


Method R@1 _↑_ R@5 _↑_ R@10 _↑_ MRR _↑_


OpenAI CLIP-L/14 55.44 80.61 85.64 0.6633
DINOv3-L 53.84 78.40 84.09 0.6431
UniCom ViT-L/14 62.38 84.61 89.05 0.7192
Marqo-Ecommerce-L 71.86 90.39 93.29 0.8004
LoRA-adapted CLIP-B/16 61.41 80.70 84.67 0.6980
SigLIP2-L (unadapted, query cutout) 82.91 94.04 94.85 0.8782


Ours **85.64** 95.88 96.82 **0.9028**


**Wild Query** **Exact GT** **Ours** **Marqo-Ecommerce-L**


#1 #2 #3 #1 #2 #3


GT rank 1 GT rank 1


GT rank 1 GT rank 1


GT rank 1 GT rank 5


Figure 3. Exact-product retrieval depends on local PID ordering after the product family is recognized. Under the wild-to-catalog shift,
methods resolve hot-honey and guava queries, while the mushroom case separates their behavior: Ours ranks the exact PID first and
Marqo-Ecommerce-L ranks it fifth among package variants. Ground-truth (GT) rank denotes the exact PID’s position in each method’s
unchanged full-gallery output.



![](../images/source-p6-1.png)

![](../images/source-p6-2.png)

![](../images/source-p6-3.png)

![](../images/source-p6-4.png)

![](../images/source-p6-5.png)

![](../images/source-p6-6.png)

![](../images/source-p6-7.png)

![](../images/source-p6-8.png)

![](../images/source-p6-9.png)

![](../images/source-p6-10.png)

Secs. S1–S2 and Sec. 4.4 retain the context for this comparison without widening the main table.


**Exact-product** **qualitative.** Figure 3 places the methods
under the shopper-to-catalog appearance shift that defines
the task. Once semantic recognition has localized the right
product family, exact-PID retrieval depends on ordering
nearly interchangeable packages correctly. The mushroom
example makes that distinction visible: Ours ranks the target first, while Marqo places it fifth within a plausible local neighborhood. The evidence motivates the catalogspace analysis in Sec. 4.4, rather than treating success as
coarse product recognition. Supplementary Sec. S4 broadens the view to independent full-gallery neighborhoods, and



![](../images/source-p6-11.png)

![](../images/source-p6-12.png)

![](../images/source-p6-13.png)

![](../images/source-p6-14.png)

![](../images/source-p6-15.png)

![](../images/source-p6-16.png)

Sec. S5 examines the appearance-only boundary exposed by
the remaining misses.


**4.3. Serving Efficiency and Catalog Evolution**


**Accuracy-latency** **operating** **points.** Figure 4 places
image-only retrieval and optional top-10 Gemini 2.5
Flash [11] reranking on an accuracy-latency view. Ours
reaches 85 _._ 64% R@1 at 29 _._ 94 ms without a VLM and
90 _._ 5% when seconds-scale refinement is permitted. The
image-only point already exceeds the VLM-assisted UniCom, CLIP-L/14, and DINOv3-L endpoints, leaving semantic refinement optional for the strongest visual operating point. Supplementary Sec. S8 provides the base-torefined breakdown.



6

**2nd nearest**
**different-PID**


cos 0.929

same type


cos 0.851

diff. brand,
same type





90


80


70


60


50







**Anchor** **Nearest**
**different-PID**


cos 0.999

same type


cos 0.998
same brand,

diff. variant


|Col1|imag|e-only|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|||||||87|
|||**Ours 85**|** .6**|||~~79~~<br>84|
||Marq|o 71.9||||78<br>|
||UniC|om 62.4|||||
||DINOv3<br>CLIP-|-L 53.8<br>L/14 55.4|||||
||||||||



10 30 100 300 1000 3000
Retrieval latency (ms, log scale)


Figure 4. Accuracy–latency operating points for image-only retrieval and optional top-10 VLM refinement. Ours achieves
85 _._ 64% R@1 on the measured 29 _._ 94 ms image-only path;
network-served Gemini 2.5 Flash increases R@1 to 90 _._ 5% at approximately 2 _._ 68 s. Dashed segments connect evaluated endpoints and are not intermediate operating-point measurements.
The VLM-side timing uses the measured network-served refinement budget, not independently profiled per-baseline VLM latencies.


Table 2. Measured online retrieval and catalog maintenance. The
29 _._ 94 ms path comprises the recorded remaining query transform,
encoding, and exact search, and excludes VLM reranking; foreground removal is not independently timed.


Operation Measured time


Image-only retrieval **29.94 ms / query**
Network-served VLM reranking _∼_ 2.68 s / query
New-product encode + append 15.55 ms / product
Catalog re-embedding 35.7 min


**Catalog** **maintenance** **and** **growth.** A query-model update changes no stored catalog vector. Re-encoding
the evaluated 138,188-product catalog after a catalog-side
change takes approximately 35 _._ 7 minutes. New products
remain local updates with one frozen catalog forward pass
followed by an index append. For the public Products10K check [2], we train on its training split, freeze both
towers, withhold 500 evaluation identities from the initial
gallery, and then append them without retraining or recomputing existing embeddings. R@1 changes from 67 _._ 25%
to 66 _._ 75% with existing catalog vectors unchanged. The
gallery-growth result is descriptive rather than a controlled
estimate of gallery-size effects. Supplementary Secs. S7
and S10 detail the timing and protocol.



Figure 5. Catalog-space hard negatives concentrate learning where
exact-PID decisions are made. Different products can have cosine
similarity near one despite package-level distinctions, so placing
these neighbors in the same query-side batches supplies discrimination that random sampling rarely exposes.


**Additional-retailer** **evaluations.** The unchanged queryadapted checkpoint transfers to 26,082 PID-disjoint Retailer B queries against 156,351 successfully indexed products and 3,255 PID-disjoint Retailer C queries against
35,096 successfully indexed products. It reaches 82 _._ 17%
and 88 _._ 02% R@1, respectively, without retailer-specific
adaptation or a changed catalog representation. Supplementary Sec. S6 records the complete metrics for both retailers.


**Query-shift** **stress** **test.** The shelf experiment examines
whether the same retriever, trained only on single-product
wild-to-catalog pairs, can be composed into a multi-object
system without retraining. After checkpoint selection, the
retrieval weights and catalog index remain fixed. You Only
Look Once version 3 (YOLOv3) [27] first localizes products in each cluttered shelf image. Each detected box is
cropped, passed through the same query preprocessing and
encoder used for single-product retrieval, and searched independently against the unchanged 4,580-product catalog.
The detector recovers 430 of 500 targets. Conditional R@1
evaluates retrieval among detected targets, while end-to-end
R@1 also counts detector misses. Ours reaches 84 _._ 7% conditional R@1 and 72 _._ 8% end to end without shelf-specific
adaptation or catalog re-embedding. Specialized Marqo remains stronger at 94 _._ 4% conditional R@1 and 81 _._ 2% endto-end R@1 under the same detections, leaving query-side
shelf specialization as the remaining extension while the
catalog stays fixed. Supplementary Fig. S3 visualizes the
detection, crop, and retrieval stages.


**4.4.** **Design** **Analysis** **of** **Catalog** **Persistence** **and**
**Rank-One Discrimination**


**Dimension-matched** **catalog** **adaptation.** To examine
catalog-side adaptation while holding the embedding di


7

Table 3. Catalog adaptation at fixed 1024-d output. Both models
use the same training recipe and recovered 137,948-image gallery.
Primary shopper R@1 differences are not statistically significant
( _p_ = 0 _._ 75); results are from one seed.


Catalog Shopper R@1 Shopper R@5 Product R@1


Frozen replica 85.50 **95.90** **89.54**
Trainable 1024-d LoRA **85.64** 95.41 88.64


mension fixed, we compare a frozen-catalog replica
with a native 1024-dimensional trainable catalog encoder.
The trainable control adds zero-initialized rank-16 LoRA
adapters to the final four catalog blocks without introducing
a new catalog projection head. Both configurations share
the seed, query pathway, hard-negative bank, optimization
schedule, fixed 8,000-step checkpoint, and a separately recovered 137,948-image gallery (Table 3). On 6,172 shopper queries, the trainable catalog reaches 85 _._ 64% R@1 versus 85 _._ 50% for the frozen replica, a difference of +0 _._ 15
percentage points (paired bootstrap 95% confidence interval (CI) [ _−_ 0 _._ 65 _,_ +0 _._ 94]; exact McNemar _p_ = 0 _._ 75). The
comparison does not demonstrate equivalence, nor does it
measure variation across training seeds. On the secondary
45,954-product benchmark, the frozen replica is higher by
0 _._ 90 points. Catalog-side adaptation thus provides no statistically significant primary R@1 improvement in the evaluated run, while a frozen query-model release can reuse
the existing catalog vectors. Supplementary Sec. S3 gives
the detailed protocol and the earlier, dimension-confounded
256-d comparisons separately.


**Catalog-space** **confusions** **and** **hard-negative** **sampling.**
The qualitative results expose a finer source of error
once the correct product family has been identified. Figure 5 shows packaging-discriminable different-PID neighbors with cosine similarity approaching one in the frozen
mining space, suggesting that exact matching often depends
on distinctions within an already tight local catalog neighborhood. The sampler in Sec. 3.4 deliberately places such
competitors in the same contrastive batches rather than relying on their accidental occurrence under random sampling.
In the separate held-out recipe study, catalog-mined hard
negatives improve R@1 by 1 _._ 66 points for the frozen configuration and 1 _._ 61 points for the 256-dimensional trainable
alternative, each relative to random negatives in its own
setting (Supplementary Sec. S3). Supplementary Sec. S3
shows further mined neighborhoods.


**5. Discussion**


The central result is an accuracy-maintenance operating
point in which strong image-only R@1 is obtained while
the catalog remains reusable across query-model upgrades.



The native 1024-dimensional trainable-catalog control does
not significantly improve primary shopper-query R@1, although the confidence interval does not establish equivalence. The 35 _._ 7-minute rebuild measurement and retailer,
growth, and shelf evaluations further characterize reuse
without catalog migration.


**Limitations.** The catalog comparison uses one training
seed and the matched control is evaluated on a recovered
gallery; no full joint fine-tuning or backward-compatible
training baseline is available. The external retrieval baselines retain their own preprocessing and do not receive the
same in-domain fine-tuning, so their performance differences are not isolated training effects. The full externalbaseline suite covers only Retailer A. Unpackaged produce
remains difficult under appearance-only matching (Supplementary Sec. S5). The shelf setting adds detector errors
and query shift without shelf-specific adaptation. Longitudinal query-model upgrades remain untested. Finally, the
reported 29.94 ms path does not include an independently
measured foreground-removal cost, VLM measurements
use network-served inference, and exact FAISS search at
the evaluated scale does not establish behavior for substantially larger distributed catalogs.


**Future** **work.** Appearance-ambiguous PIDs may benefit
from shelf context, store assortment, metadata, or other
multimodal cues without moving catalog vectors. Larger
galleries motivate approximate or distributed search and
lightweight local rerankers. Catalog preservation outside
grocery retrieval remains to be examined.


**6. Conclusion**


We studied exact-product retrieval by adapting the shopperquery pathway while retaining pretrained catalog embeddings. Catalog-space hard negatives aid fine-grained discrimination, and image-only R@1 reaches 85 _._ 64%. The
dimension-matched catalog-control result reveals no statistically significant primary R@1 improvement in the evaluated run. Catalog reuse thereby avoids collection-wide reembedding after query-model updates.


**References**


[1] Xiang An, Jiankang Deng, Kaicheng Yang, Jiawei Li, Ziy
ong Feng, Jia Guo, Jing Yang, and Tongliang Liu. Unicom:
Universal and compact representation learning for image retrieval. In _International Conference on Learning Represen-_
_tations_, 2023.

[2] Yalong Bai, Yuxiang Chen, Wei Yu, Linfang Wang, and Wei

Zhang. Products-10k: A large-scale product recognition
dataset. _arXiv preprint arXiv:2008.10545_, 2020.

[3] Niccol`o Biondi, Federico Pernici, Simone Ricci, and Alberto

Del Bimbo. Stationary representations: Optimally approximating compatibility and implications for improved model



8

replacements. In _Proceedings of the IEEE/CVF Conference_
_on Computer Vision and Pattern Recognition_, 2024.

[4] Mateusz Budnik and Yannis Avrithis. Asymmetric metric learning for knowledge transfer. In _Proceedings_ _of_
_the IEEE/CVF Conference_ _on Computer_ _Vision and Pattern_
_Recognition_, pages 8228–8238, 2021.

[5] Mathilde Caron, Hugo Touvron, Ishan Misra, Herv´e J´egou,

Julien Mairal, Piotr Bojanowski, and Armand Joulin. Emerging properties in self-supervised vision transformers. In
_Proceedings_ _of_ _the_ _IEEE/CVF_ _International_ _Conference_ _on_
_Computer Vision_, 2021.

[6] Patrick Follmann, Tobias B¨ottger, Philipp H¨artinger, Re
becca K¨onig, and Markus Ulrich. MVTec D2S: Densely
segmented supermarket dataset. In _European Conference on_
_Computer Vision_, pages 569–585, 2018.

[7] Alessandro Franco, Davide Maltoni, and Stefano Papi. Gro
cery product detection and recognition. _Expert Systems with_
_Applications_, 81:163–176, 2017.

[8] Daniel Gatis. rembg: A tool to remove image backgrounds. [https://github.com/danielgatis/](https://github.com/danielgatis/rembg)
[rembg, 2020.](https://github.com/danielgatis/rembg) Software.

[9] Marian George and Christian Floerkemeier. Recognizing
products: A per-exemplar multi-label image classification
approach. In _European_ _Conference_ _on_ _Computer_ _Vision_,
pages 440–455, 2014.

[10] Eran Goldman, Roei Herzig, Aviv Eisenschtat, Jacob Gold
berger, and Tal Hassner. Precise detection in densely packed
scenes. In _Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_
_Computer Vision and Pattern Recognition_, 2019.

[11] Google AI for Developers. Gemini 2.5 flash. [https:](https://ai.google.dev/gemini-api/docs/models)
[//ai.google.dev/gemini-api/docs/models,](https://ai.google.dev/gemini-api/docs/models)
2025. Official model documentation.

[12] Albert Gordo, Jon Almaz´an, J´erˆome Revaud, and Diane Lar
lus. End-to-end learning of deep visual representations for
image retrieval. _International_ _Journal_ _of_ _Computer_ _Vision_,
124(2):237–254, 2017.

[13] Ruiqi Guo, Philip Sun, Erik Lindgren, Quan Geng, David

Simcha, Felix Chern, and Sanjiv Kumar. Accelerating largescale inference with anisotropic vector quantization. In _Pro-_
_ceedings_ _of_ _the_ _37th_ _International_ _Conference_ _on_ _Machine_
_Learning_, pages 3887–3896, 2020.

[14] Edward J. Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen
Zhu, Yuanzhi Li, Shean Wang, Lu Wang, and Weizhu Chen.
LoRA: Low-rank adaptation of large language models. In _In-_
_ternational Conference on Learning Representations_, 2022.

[15] Chao Jia, Yinfei Yang, Ye Xia, Yi-Ting Chen, Zarana Parekh,

Hieu Pham, Quoc V. Le, Yun-Hsuan Sung, Zhen Li, and Tom
Duerig. Scaling up visual and vision-language representation
learning with noisy text supervision. In _Proceedings_ _of_ _the_
_38th_ _International_ _Conference_ _on_ _Machine_ _Learning_, pages
4904–4916, 2021.

[16] Jeff Johnson, Matthijs Douze, and Herv´e J´egou. Billionscale similarity search with GPUs. _IEEE_ _Transactions_ _on_
_Big Data_, 2019.

[17] Leonid Karlinsky, Joseph Shtok, Yochay Tzur, and Asaf

Tzadok. Fine-grained recognition of thousands of object categories with single-example training. In _Proceedings of the_



_IEEE Conference on Computer Vision and Pattern Recogni-_
_tion_, 2017.

[18] Prannay Khosla, Piotr Teterwak, Chen Wang, Aaron Sarna,

Yonglong Tian, Phillip Isola, Aaron Maschinot, Ce Liu, and
Dilip Krishnan. Supervised contrastive learning. In _Ad-_
_vances in Neural Information Processing Systems_, 2020.

[19] Yikun Liu, Yajie Zhang, Jiayin Cai, Xiaolong Jiang, Yao Hu,

Jiangchao Yao, Yanfeng Wang, and Weidi Xie. LamRA:
Large multimodal model as your advanced retrieval assistant.
In _Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_ _Computer_
_Vision and Pattern Recognition_, pages 4015–4025, 2025.

[20] Qiang Meng, Chixiang Zhang, Xiaoqiang Xu, and Feng

Zhou. Learning compatible embeddings. In _Proceedings_
_of the IEEE/CVF International Conference on Computer Vi-_
_sion_, pages 9939–9948, 2021.

[21] Michele Merler, Carolina Galleguillos, and Serge Belongie.

Recognizing groceries in situ using in vitro training data.
In _Proceedings of the IEEE Conference on Computer Vision_
_and Pattern Recognition_, 2007.

[22] Kevin Musgrave, Serge Belongie, and Ser-Nam Lim. A met
ric learning reality check. In _European Conference on Com-_
_puter Vision_, 2020.

[23] Maxime Oquab, Timoth´ee Darcet, Th´eo Moutakanni, Huy V.

Vo, Marc Szafraniec, Vasil Khalidov, Pierre Fernandez,
Daniel Haziza, Francisco Massa, Alaaeldin El-Nouby, Mahmoud Assran, Nicolas Ballas, Wojciech Galuba, Russell
Howes, Po-Yao Huang, Shang-Wen Li, Ishan Misra, Michael
Rabbat, Vasu Sharma, Gabriel Synnaeve, Hu Xu, Herv´e
J´egou, Julien Mairal, Patrick Labatut, Armand Joulin, and
Piotr Bojanowski. DINOv2: Learning robust visual features
without supervision. _Transactions on Machine Learning Re-_
_search_, 2024.

[24] Tan Pan, Furong Xu, Xudong Yang, Sifeng He, Chen Jiang,

Qingpei Guo, Feng Qian, Xiaobo Zhang, Yuan Cheng, Lei
Yang, and Wei Chu. Boundary-aware backward-compatible
representation via adversarial learning in image retrieval. In
_Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_ _Computer_ _Vi-_
_sion and Pattern Recognition_, pages 15201–15210, 2023.

[25] Filip Radenovi´c, Ahmet Iscen, Giorgos Tolias, Yannis

Avrithis, and Ondˇrej Chum. Revisiting oxford and paris:
Large-scale image retrieval benchmarking. In _Proceedings_
_of_ _the_ _IEEE_ _Conference_ _on_ _Computer_ _Vision_ _and_ _Pattern_
_Recognition_, 2018.

[26] Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya

Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry,
Amanda Askell, Pamela Mishkin, Jack Clark, Gretchen
Krueger, and Ilya Sutskever. Learning transferable visual
models from natural language supervision. In _Proceedings_
_of the 38th International Conference on Machine_ _Learning_,
pages 8748–8763, 2021.

[27] Joseph Redmon and Ali Farhadi. Yolov3: An incremental

improvement. _arXiv_, 2018.

[28] Seonguk Seo, Mustafa Gokhan Uzunbas, Bohyung Han,

Sara Cao, and Ser-Nam Lim. Metric compatible training for
online backfilling in large-scale retrieval. In _Proceedings of_
_the_ _IEEE/CVF_ _Winter_ _Conference_ _on_ _Applications_ _of_ _Com-_
_puter Vision_, pages 1537–1545, 2025.



9

[29] Xiaohui Shen, Zhe Lin, Jonathan Brandt, and Ying Wu. Mo
bile product image search by automatic query object extraction. In _European_ _Conference_ _on_ _Computer_ _Vision_, pages
114–127, 2012.

[30] Yantao Shen, Yuanjun Xiong, Wei Xia, and Stefano Soatto.

Towards backward-compatible representation learning. In
_Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_ _Computer_ _Vi-_
_sion and Pattern Recognition_, pages 6368–6377, 2020.

[31] Alon Shoshan, Ori Linial, Nadav Bhonker, Elad Hirsch, Lior

Zamir, Igor Kviatkovsky, and G´erard Medioni. Asymmetric
image retrieval with cross model compatible ensembles. In
_Proceedings of_ _the_ _IEEE/CVF_ _Winter_ _Conference on Appli-_
_cations of Computer Vision_, pages 1–11, 2024.

[32] Oriane Sim´eoni, Huy V. Vo, Maximilian Seitzer, Federico

Baldassarre, Maxime Oquab, Cijo Jose, Vasil Khalidov,
Marc Szafraniec, Seung Eun Yi, Michael Ramamonjisoa,
Francisco Massa, Daniel Haziza, Luca Wehrstedt, Jianyuan
Wang, Timoth´ee Darcet, Th´eo Moutakanni, Leonel Sentana,
Claire Roberts, Andrea Vedaldi, Jamie Tolan, John Brandt,
Camille Couprie, Julien Mairal, Herve Jegou, Patrick Labatut, and Piotr Bojanowski. DINOv3. _Transactions on Ma-_
_chine Learning Research_, 2026.

[33] Kihyuk Sohn. Improved deep metric learning with multi
class n-pair loss objective. In _Advances in Neural Informa-_
_tion Processing Systems_, 2016.

[34] Yifan Sun, Changmao Cheng, Yuhan Zhang, Chi Zhang,

Liang Zheng, Zhongdao Wang, and Yichen Wei. Circle loss:
A unified perspective of pair similarity optimization. In _Pro-_
_ceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_ _Computer_ _Vision_
_and Pattern Recognition_, 2020.

[35] Alessio Tonioni and Luigi Di Stefano. Domain invariant hierarchical embedding for grocery products recognition. _Computer_ _Vision_ _and_ _Image_ _Understanding_, 182:81–
92, 2019.

[36] Michael Tschannen, Alexey Gritsenko, Xiao Wang, Muham
mad Ferjad Naeem, Ibrahim Alabdulmohsin, Nikhil
Parthasarathy, Talfan Evans, Lucas Beyer, Ye Xia, Basil
Mustafa, Olivier J. H´enaff, Jeremiah Harmsen, Andreas
Steiner, and Xiaohua Zhai. SigLIP 2: Multilingual
vision-language encoders with improved semantic understanding, localization, and dense features. _arXiv_ _preprint_
_arXiv:2502.14786_, 2025.

[37] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszko
reit, Llion Jones, Aidan N. Gomez, Lukasz Kaiser, and Illia
Polosukhin. Attention is all you need. In _Advances in Neural_
_Information Processing Systems_, 2017.

[38] Timmy S. T. Wan, Jun-Cheng Chen, Tzer-Yi Wu, and Chu
Song Chen. Continual learning for visual search with
backward consistent feature embedding. In _Proceedings_ _of_
_the IEEE/CVF Conference_ _on Computer_ _Vision and Pattern_
_Recognition_, pages 16702–16711, 2022.

[39] Eric Xing, Abby Stylianou, Robert Pless, and Nathan Jacobs.

QuARI: Query adaptive retrieval improvement. In _Advances_
_in Neural Information Processing Systems_, 2025.

[40] Yandan Yang, Lu Sheng, Xiaolong Jiang, Haochen Wang,

Dong Xu, and Xianbin Cao. IncreACO: Incrementally
learned automatic check-out with photorealistic exemplar



augmentation. In _Proceedings of the IEEE/CVF Winter Con-_
_ference on Applications of Computer Vision_, 2021.

[41] Xiaohua Zhai, Xiao Wang, Basil Mustafa, Andreas Steiner,

Daniel Keysers, Alexander Kolesnikov, and Lucas Beyer.
LiT: Zero-shot transfer with locked-image text tuning. In
_Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_ _Computer_ _Vi-_
_sion and Pattern Recognition_, pages 18123–18133, 2022.

[42] Xiaohua Zhai, Basil Mustafa, Alexander Kolesnikov, and

Lucas Beyer. Sigmoid loss for language image pre-training.
In _Proceedings_ _of_ _the_ _IEEE/CVF_ _International_ _Conference_
_on Computer Vision_, 2023.

[43] Tianyu Zhu and Jesse Clark. Marqo ecommerce embeddings:

Foundation model for product embeddings, 2024.



10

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

