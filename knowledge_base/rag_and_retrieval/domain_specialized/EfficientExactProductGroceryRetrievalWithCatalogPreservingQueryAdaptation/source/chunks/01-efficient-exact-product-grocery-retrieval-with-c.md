# **Efficient Exact-Product Grocery Retrieval with Catalog-Preserving Query** **Adaptation**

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
