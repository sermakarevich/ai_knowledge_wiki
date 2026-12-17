> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Efficient Exact-Product Grocery Retrieval with Catalog-Preserving Query Adaptation

**In one sentence:** By freezing a SigLIP2-L catalog encoder and adapting only the shopper-query pathway with LoRA, a learned Transformer head, query-to-catalog contrastive learning, and catalog-space hard negatives, the system reaches 85.64% top-one recall at 29.94 ms without regenerating catalog embeddings, while optional Gemini reranking raises recall to 90.5% at approximately 2.68 seconds per query.

*Snehal Singh Tomar (Stony Brook University), Ali Maleky, Pradeep Karuturi, and Shishir Kumar Prasad (Instacart). Work done during an internship at Instacart.*

## Key points

- Grocery retrieval is asymmetric: catalog hero images are standardized and comparatively clean, while shopper photographs vary in viewpoint, lighting, clutter, occlusion, and scale, so most of the domain shift sits on the query side.
- The design selects a pretrained foundation first, then preserves it: a fixed Sigmoid Loss for Language-Image Pretraining 2 (SigLIP2-L) catalog encoder defines a persistent target space, while Low-Rank Adaptation (LoRA) and a learned Transformer head adapt only the shopper-image pathway, trained with query-to-catalog contrastive learning and hard negatives mined in the catalog space.
- Query adaptation improves the primary benchmark from 82.91% top-one recall (R@1) for the preprocessing-matched frozen backbone to 85.64% R@1, while retaining the backbone's catalog embeddings.
- Catalog preservation costs no measured accuracy against a native-dimension control: a 1024-dimensional trainable-catalog control yields 85.64% R@1 versus 85.50% for a retrained frozen-catalog replica on the same recovered gallery, a difference that is not statistically significant (p = 0.75).
- A query-model update can reuse existing catalog vectors, avoiding the measured 35.7 minutes required to regenerate 138,188 catalog embeddings when the catalog representation changes.
- The image-only retriever runs on a measured 29.94 ms retrieval path (single NVIDIA A10G, one-thread Facebook AI Similarity Search over 138,188 products, excluding VLM reranking) and exceeds the strongest evaluated external baseline, Marqo-Ecommerce-L, by 13.78 R@1 points.
- Optional Gemini 2.5 Flash reranking raises recall to 90.5% — a gain of only 4.9 points for this system, versus 15.7–24.5 points for competing retrievers — at approximately 2.68 seconds per query in network-served measurements, so semantic refinement remains optional rather than a default serving dependency.

---
## Abstract: asymmetry and the catalog-preservation constraint

During online grocery fulfillment, in-store shoppers often need to identify the exact product requested by a customer even when barcodes are unavailable or inconvenient to scan. Image-to-image retrieval offers a visual alternative by encoding shopper photographs and catalog images into a shared feature space, typically using large-scale pretrained vision encoders.

The paper frames grocery retrieval as naturally asymmetric:

> Catalog images are standardized, while shopper photographs vary in viewpoint, lighting, clutter, and occlusion.

Jointly updating both encoders can also require regenerating a large catalog index, and frequent changes in inventories and visual models make that maintenance particularly relevant to retail systems. The proposed response is to first select a strong pretrained visual encoder and then adapt the shopper-query pathway while preserving the catalog representation. Query-to-catalog contrastive learning and catalog-space hard negatives improve fine-grained matching without changing stored catalog vectors.

On 6,172 unseen-product shopper queries against 138,188 catalog entries, the image-only retriever achieves 85.64% top-one recall (R@1) on a reported 29.94-millisecond retrieval path. Catalog preservation consequently avoids a full embedding refresh when only the query model changes.

## 1. Introduction: exact-product identification in fulfillment

The same visual retrieval problem recurs across in-store workflows: mapping a noisy shopper photograph of a product to its exact product ID (PID) in the online catalog. During fulfillment, a shopper may need to verify the exact requested product or identify the correct replacement when it is unavailable. The same exact-PID resolution can also support in-store product discovery by linking a photographed item to granular nutrition, allergen, or health information.

Exact matching is harder than category recognition, since packages can share brand, color, and layout while differing only in size, flavor, or formulation, while shopper photographs depart sharply from catalog hero images in viewpoint, illumination, occlusion, clutter, and scale. The shopper imagery comes from a large retail platform with approximately 13 million catalog products; that platform scale motivates catalog reuse, although the experiments use explicitly scoped catalogs. Catalogs and retrieval models evolve independently, motivating accurate retrieval without repeated catalog-wide recomputation.

### Joint training creates a catalog-migration cost

Many image-to-image retrieval systems embed queries and candidates in a shared space and jointly adapt both sides through contrastive learning. Joint adaptation leaves both representation domains movable, even though grocery retrieval is strongly asymmetric. Updating the catalog encoder moves an already useful target representation and invalidates the embeddings stored in the retrieval index — the catalog-migration problem studied more broadly in compatible retrieval [24, 28, 30]. When an update changes the catalog representation, regenerating the stored embeddings and updating the index adds a catalog-wide maintenance operation to the release process.

> We therefore impose catalog preservation as a design constraint and seek lightweight adaptation on the query side.

### Frozen-catalog asymmetric retrieval: the two-stage design

The asymmetry motivates a two-stage design. First, pretrained retrieval foundations are compared to identify a suitable catalog space; then that representation is preserved and lightweight learning is concentrated on the shopper-image pathway. The resulting system is formulated as *frozen-catalog asymmetric retrieval*:

- A fixed SigLIP2-L catalog encoder [36] defines a persistent target space.
- LoRA [14] and a learned Transformer head [37] adapt the query pathway.
- Hard negatives are mined in the same catalog space to expose the query encoder to near-duplicate products that determine exact stock-keeping unit (SKU) errors.

Figure 1 summarizes the operating points this design enables, and the catalog-update cost it avoids.

![Figure 1: Accuracy and catalog-update cost — (a) image-only retrieval and optional Gemini reranking; (b) the earlier 256-dimensional trainable-catalog control at 84.11% R@1 with a 35.7-minute rebuild](images/source-p1-1.png)

*Figure 1, from the chunk: (a) Image-only retrieval and optional Gemini reranking. (b) The earlier 256-dimensional trainable-catalog control reaches 84.11% top-one recall (R@1) with a 35.7-minute rebuild. Unlike the native 1024-dimensional control in Sec. 4.4, that comparison also changes embedding size. Figure 1 shows image-only and vision-language model (VLM) refinement alongside the maintenance cost of an earlier dimension-unmatched control; the native-dimension comparison appears in Sec. 4.4.*

### Headline results and the serving tradeoff

| Condition | Top-one recall (R@1) | Latency / catalog cost | Basis in the chunk |
| --- | ---: | --- | --- |
| Preprocessing-matched frozen backbone (before query adaptation) | 82.91% | Catalog embeddings retained | Primary benchmark, before adaptation |
| Ours, image-only | 85.64% | 29.94 ms retrieval path | 6,172 unseen-product queries vs. 138,188 catalog entries |
| Native 1024-dimensional trainable-catalog control | 85.64% | Catalog representation changes | Matched output dimension and training recipe |
| Retrained frozen-catalog replica | 85.50% | Catalog embeddings retained | Same recovered gallery; difference from the control is not significant, p = 0.75 |
| Earlier 256-dimensional trainable-catalog control (Figure 1b) | 84.11% | 35.7-minute rebuild | Dimension-unmatched comparison; also changes embedding size |
| Ours + Gemini 2.5 Flash reranking | 90.5% | Approximately 2.68 s per query, network-served | Optional vision-language semantic refinement |

Table 1 in the paper isolates the query-adaptation gain from pretrained backbone selection, and Supplementary Sec. S3 reports the statistical interval and single-seed scope for the native-dimension comparison.

The resulting serving tradeoff is practical. The image-only retriever exceeds the strongest evaluated external baseline, Marqo-Ecommerce-L [43], by 13.78 R@1 points. Its measured retrieval path takes 29.94 ms on a single NVIDIA A10G with one-thread Facebook AI Similarity Search (FAISS) over the 138,188-product catalog, excluding network-served VLM reranking. Optional Gemini 2.5 Flash reranking [11] raises Ours to 90.5% but takes approximately 2.68 s per query in network-served measurements. Ours gains only 4.9 R@1 points from reranking, compared with gains of 15.7–24.5 points for competing retrievers; all but Marqo remain below the image-only accuracy of Ours even after reranking. Semantic refinement thus remains optional for Ours, rather than a default serving dependency.

### Corpus and primary benchmark

| Item | Figure |
| --- | ---: |
| Curated wild-to-catalog pairs in the corpus | 358,220 |
| Distinct products spanned by the corpus | 183,165 |
| Retailer sources represented | Multiple |
| Primary-benchmark shopper queries (PID-disjoint) | 6,172 |
| Primary-benchmark catalog products searched | 138,188 |
| Catalog products behind the originating platform (context for reuse) | Approximately 13 million |
| Time to regenerate 138,188 catalog embeddings (avoided by preservation) | 35.7 minutes |

The corpus consists of actual shopper photographs paired with catalog images. The primary benchmark searches 6,172 PID-disjoint shopper queries against 138,188 catalog products, with no evaluation PID seen during training. The open-set evaluation combines retrieval quality with measured serving latency and catalog-update cost, moving beyond accuracy on a fixed gallery toward the constraints that govern deployment in evolving retail systems.

### Contributions

The paper states three contributions:

1. It studies exact-product grocery retrieval under a catalog-preserving constraint, first selecting a pretrained foundation and then concentrating lightweight adaptation on the domain-shifted shopper pathway.
2. It establishes a strong low-latency visual operating point, reaching 85.64% R@1 — the highest among evaluated image-only retrievers — on a measured 29.94 ms retrieval path excluding VLM reranking. Optional VLM reranking reaches 90.5% at substantially higher measured latency, making semantic refinement an optional accuracy stage rather than a serving dependency.
3. It evaluates the accuracy–maintenance tradeoff on a production-derived, open-set 138,188-product grocery benchmark, including a native-dimension catalog-adaptation control, serving costs, and reuse across retailer and multi-object queries.

The study connects query-side specialization in a persistent catalog space to retrieval accuracy and avoided index recomputation.

## 2. Related Work (beginning)

Exact-product retrieval intersects fine-grained retail recognition, representation learning, embedding compatibility, and efficient search. The paper reviews these areas through the deployment constraints most relevant to its setting: improving the query model without invalidating the indexed catalog, and preserving an efficient query-time path.

### Exact-product recognition in retail

Retail vision has long studied matching clean exemplars to products observed in stores. GroZi-120 established grocery in-vitro-to-in-situ recognition [21], followed by exemplar-based shelf recognition, mobile product search, and domain-invariant grocery embeddings [9, 29, 35]. Detection datasets address cluttered scenes and dense localization [6, 7, 10], while one-shot recognition, IncreACO, and Products-10K broaden supervision and vocabulary scale [2, 17, 40].

Most of these settings emphasize classification, detection, checkout, or fixed candidate sets. This work instead focuses on open-set shopper-photo to catalog retrieval where the catalog and retrieval model evolve independently.

### Representation and contrastive learning for retrieval

Contrastive Language-Image Pretraining (CLIP), ALIGN (A Large-scale ImaGe and Noisy-text embedding), SigLIP and its successor SigLIP2 provide strong transferable representations [15, 26, 36, 42], while self-distillation with no labels (DINO) models offer complementary vision-only features [5, 23, 32]. Retrieval descriptors [12, 25], UniCom [1], and Marqo-Ecommerce [43] further specialize representations for instance or product search.

Contrastive and metric-learning objectives depend strongly on negative selection [18, 22, 33, 34]. Exact-product retrieval makes this choice especially consequential, since difficult negatives are often near-identical different-PID variants. The paper therefore pairs unidirectional query-to-catalog contrastive learning with hard negatives mined from the persistent catalog space.

**Covers:** Title and author block, Abstract, §1 Introduction (problem framing, catalog-migration cost, frozen-catalog asymmetric retrieval design, headline results, corpus/benchmark, contributions), and the beginning of §2 Related Work (exact-product recognition in retail; representation and contrastive learning for retrieval).
