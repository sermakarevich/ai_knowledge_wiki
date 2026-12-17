> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 4.2. Open-Set Retrieval with a Persistent Catalog
**In one sentence:** With catalog embeddings fixed, query-side LoRA and a query head raise SigLIP2-L from 82.91% to 85.64% R@1, and the resulting persistent-catalog system serves image-only retrieval in 29.94 ms, absorbs new products and retailers without re-embedding, and is not significantly improved by a dimension-matched trainable catalog tower.
## Key points
- The selected SigLIP2-L foundation reaches 82.91% R@1 without adaptation, and with its catalog embeddings fixed, LoRA plus the query head raise R@1 to 85.64% and MRR from 0.8782 to 0.9028, with R@5 and R@10 also improving over the preprocessing-matched unadapted backbone.
- On 6,172 unseen-PID shopper queries against 138,188 products, Ours reaches 85.64% R@1 and 0.9028 MRR, exceeding Marqo-Ecommerce-L (71.86% R@1) by 13.78 R@1 points, with R@5 at 95.88% and R@10 at 96.82%; external methods are evaluated as released and do not share a matched in-domain training recipe.
- Exact-product success depends on local PID ordering after the product family is recognized: in the mushroom example, Ours ranks the exact PID first while Marqo-Ecommerce-L ranks it fifth among package variants, whereas hot-honey and guava queries are resolved by both methods.
- Image-only retrieval reaches 85.64% R@1 at 29.94 ms per query, already exceeding the VLM-assisted UniCom, CLIP-L/14, and DINOv3-L endpoints stated in the chunk; optional top-10 network-served Gemini 2.5 Flash reranking raises R@1 to 90.5% at approximately 2.68 s per query.
- A query-model update changes no stored catalog vector, a new product costs one frozen catalog forward pass plus an index append (15.55 ms/product), and re-embedding the full 138,188-product catalog after a catalog-side change takes approximately 35.7 minutes.
- The unchanged query-adapted checkpoint transfers without retailer-specific adaptation to Retailer B (82.17% R@1 on 26,082 PID-disjoint queries against 156,351 indexed products) and Retailer C (88.02% R@1 on 3,255 PID-disjoint queries against 35,096 indexed products), and composes with YOLOv3 shelf detection at 84.7% conditional and 72.8% end-to-end R@1, below specialized Marqo's 94.4% and 81.2% under the same detections.
- At fixed 1024-d output, a trainable catalog tower (85.64% shopper R@1) shows no statistically significant primary improvement over the frozen replica (85.50%, +0.15 points, 95% CI [−0.65, +0.94], exact McNemar *p* = 0.75, one seed), which the chunk explicitly says does not demonstrate equivalence; separately, catalog-mined hard negatives improve R@1 by 1.66 points (frozen) and 1.61 points (256-d trainable) over random negatives in a held-out recipe study.
---
## 4.2. Open-Set Retrieval with a Persistent Catalog

### Foundation selection and query adaptation

The pretrained comparisons establish the retrieval foundation before query-side learning. The selected SigLIP2-L representation reaches 82.91% R@1 without adaptation. With its catalog embeddings fixed, LoRA and the query head increase R@1 to 85.64% and MRR from 0.8782 to 0.9028 (Table 1). R@5 and R@10 also improve over the preprocessing-matched unadapted backbone. As the chunk puts it:

> "Query adaptation therefore improves the first-result ordering central to exact-product matching."

### External comparison

Table 1 establishes the image-only operating point before external reasoning. Ours reaches 85.64% R@1 and 0.9028 MRR, exceeding Marqo-Ecommerce-L by 13.78 R@1 points under the reported configurations. The preprocessing-matched backbone comparison isolates the additional gain from query adaptation. The margin is largest where the exact-product workflow acts, at the first returned SKU, while R@5 and R@10 remain above 95%.

Table 1 is image-only retrieval on 6,172 unseen-PID shopper queries against 138,188 products. External methods are evaluated as released and do not share a matched in-domain training recipe. The SigLIP2-L reference shares the query foreground standardization used by Ours; the native 1024-d control is reported separately. R@*k* means recall at rank *k*, MRR means mean reciprocal rank, and ViT means Vision Transformer.

| Method | R@1 ↑ | R@5 ↑ | R@10 ↑ | MRR ↑ |
|---|---|---|---|---|
| OpenAI CLIP-L/14 | 55.44 | 80.61 | 85.64 | 0.6633 |
| DINOv3-L | 53.84 | 78.40 | 84.09 | 0.6431 |
| UniCom ViT-L/14 | 62.38 | 84.61 | 89.05 | 0.7192 |
| Marqo-Ecommerce-L | 71.86 | 90.39 | 93.29 | 0.8004 |
| LoRA-adapted CLIP-B/16 | 61.41 | 80.70 | 84.67 | 0.6980 |
| SigLIP2-L (unadapted, query cutout) | 82.91 | 94.04 | 94.85 | 0.8782 |
| Ours | **85.64** | 95.88 | 96.82 | **0.9028** |

Figure 3 panels referenced in the chunk (`source-p6-1.png` to `source-p6-10.png`):

![Figure 3 panel](images/source-p6-1.png)
![Figure 3 panel](images/source-p6-2.png)
![Figure 3 panel](images/source-p6-3.png)
![Figure 3 panel](images/source-p6-4.png)
![Figure 3 panel](images/source-p6-5.png)
![Figure 3 panel](images/source-p6-6.png)
![Figure 3 panel](images/source-p6-7.png)
![Figure 3 panel](images/source-p6-8.png)
![Figure 3 panel](images/source-p6-9.png)
![Figure 3 panel](images/source-p6-10.png)

> "Figure 3. Exact-product retrieval depends on local PID ordering after the product family is recognized. Under the wild-to-catalog shift, methods resolve hot-honey and guava queries, while the mushroom case separates their behavior: Ours ranks the exact PID first and Marqo-Ecommerce-L ranks it fifth among package variants. Ground-truth (GT) rank denotes the exact PID's position in each method's unchanged full-gallery output."

The chunk notes that the fuller protocol, backbone reference, and baseline configurations are in Supplementary Secs. S1–S2, and Sec. 4.4 retains the context for this comparison without widening the main table.

### Exact-product qualitative

Figure 3 places the methods under the shopper-to-catalog appearance shift that defines the task. Once semantic recognition has localized the right product family, exact-PID retrieval depends on ordering nearly interchangeable packages correctly. The mushroom example makes that distinction visible: Ours ranks the target first, while Marqo places it fifth within a plausible local neighborhood. The evidence motivates the catalog-space analysis in Sec. 4.4, rather than treating success as coarse product recognition.

Remaining Figure 3 panels referenced in the chunk (`source-p6-11.png` to `source-p6-16.png`):

![Figure 3 panel](images/source-p6-11.png)
![Figure 3 panel](images/source-p6-12.png)
![Figure 3 panel](images/source-p6-13.png)
![Figure 3 panel](images/source-p6-14.png)
![Figure 3 panel](images/source-p6-15.png)
![Figure 3 panel](images/source-p6-16.png)

Supplementary Sec. S4 broadens the view to independent full-gallery neighborhoods, and Sec. S5 examines the appearance-only boundary exposed by the remaining misses.

## 4.3. Serving Efficiency and Catalog Evolution

### Accuracy-latency operating points

Figure 4 places image-only retrieval and optional top-10 Gemini 2.5 Flash [11] reranking on an accuracy-latency view. Ours reaches 85.64% R@1 at 29.94 ms without a VLM and 90.5% when seconds-scale refinement is permitted. The image-only point already exceeds the VLM-assisted UniCom, CLIP-L/14, and DINOv3-L endpoints, leaving semantic refinement optional for the strongest visual operating point. Supplementary Sec. S8 provides the base-to-refined breakdown.

> "Figure 4. Accuracy–latency operating points for image-only retrieval and optional top-10 VLM refinement. Ours achieves 85.64% R@1 on the measured 29.94 ms image-only path; network-served Gemini 2.5 Flash increases R@1 to 90.5% at approximately 2.68 s. Dashed segments connect evaluated endpoints and are not intermediate operating-point measurements. The VLM-side timing uses the measured network-served refinement budget, not independently profiled per-baseline VLM latencies."

Table 2 reports measured online retrieval and catalog maintenance. The 29.94 ms path comprises the recorded remaining query transform, encoding, and exact search, and excludes VLM reranking; foreground removal is not independently timed.

| Operation | Measured time |
|---|---|
| Image-only retrieval | **29.94 ms / query** |
| Network-served VLM reranking | ~2.68 s / query |
| New-product encode + append | 15.55 ms / product |
| Catalog re-embedding | 35.7 min |

### Catalog maintenance and growth

A query-model update changes no stored catalog vector. Re-encoding the evaluated 138,188-product catalog after a catalog-side change takes approximately 35.7 minutes. New products remain local updates with one frozen catalog forward pass followed by an index append.

For the public Products10K check [2], the authors train on its training split, freeze both towers, withhold 500 evaluation identities from the initial gallery, and then append them without retraining or recomputing existing embeddings. R@1 changes from 67.25% to 66.75% with existing catalog vectors unchanged. The gallery-growth result is descriptive rather than a controlled estimate of gallery-size effects. Supplementary Secs. S7 and S10 detail the timing and protocol.

> "Figure 5. Catalog-space hard negatives concentrate learning where exact-PID decisions are made. Different products can have cosine similarity near one despite package-level distinctions, so placing these neighbors in the same query-side batches supplies discrimination that random sampling rarely exposes."

### Additional-retailer evaluations

The unchanged query-adapted checkpoint transfers to 26,082 PID-disjoint Retailer B queries against 156,351 successfully indexed products and 3,255 PID-disjoint Retailer C queries against 35,096 successfully indexed products. It reaches 82.17% and 88.02% R@1, respectively, without retailer-specific adaptation or a changed catalog representation. Supplementary Sec. S6 records the complete metrics for both retailers.

### Query-shift stress test

The shelf experiment examines whether the same retriever, trained only on single-product wild-to-catalog pairs, can be composed into a multi-object system without retraining. After checkpoint selection, the retrieval weights and catalog index remain fixed. You Only Look Once version 3 (YOLOv3) [27] first localizes products in each cluttered shelf image. Each detected box is cropped, passed through the same query preprocessing and encoder used for single-product retrieval, and searched independently against the unchanged 4,580-product catalog. The detector recovers 430 of 500 targets.

Conditional R@1 evaluates retrieval among detected targets, while end-to-end R@1 also counts detector misses. Ours reaches 84.7% conditional R@1 and 72.8% end-to-end R@1 without shelf-specific adaptation or catalog re-embedding. Specialized Marqo remains stronger at 94.4% conditional R@1 and 81.2% end-to-end R@1 under the same detections, leaving query-side shelf specialization as the remaining extension while the catalog stays fixed. Supplementary Fig. S3 visualizes the detection, crop, and retrieval stages.

## 4.4. Design Analysis of Catalog Persistence and Rank-One Discrimination

### Dimension-matched catalog adaptation

To examine catalog-side adaptation while holding the embedding dimension fixed, the chunk compares a frozen-catalog replica with a native 1024-dimensional trainable catalog encoder. The trainable control adds zero-initialized rank-16 LoRA adapters to the final four catalog blocks without introducing a new catalog projection head. Both configurations share the seed, query pathway, hard-negative bank, optimization schedule, fixed 8,000-step checkpoint, and a separately recovered 137,948-image gallery (Table 3).

On 6,172 shopper queries, the trainable catalog reaches 85.64% R@1 versus 85.50% for the frozen replica, a difference of +0.15 percentage points (paired bootstrap 95% confidence interval (CI) [−0.65, +0.94]; exact McNemar *p* = 0.75). The comparison does not demonstrate equivalence, nor does it measure variation across training seeds. On the secondary 45,954-product benchmark, the frozen replica is higher by 0.90 points. Catalog-side adaptation thus provides no statistically significant primary R@1 improvement in the evaluated run, while a frozen query-model release can reuse the existing catalog vectors. Supplementary Sec. S3 gives the detailed protocol and the earlier, dimension-confounded 256-d comparisons separately.

Table 3 is catalog adaptation at fixed 1024-d output. Both models use the same training recipe and recovered 137,948-image gallery. Primary shopper R@1 differences are not statistically significant (*p* = 0.75); results are from one seed.

| Catalog | Shopper R@1 | Shopper R@5 | Product R@1 |
|---|---|---|---|
| Frozen replica | 85.50 | **95.90** | **89.54** |
| Trainable 1024-d LoRA | **85.64** | 95.41 | 88.64 |

### Catalog-space confusions and hard-negative sampling

The qualitative results expose a finer source of error once the correct product family has been identified. Figure 5 shows packaging-discriminable different-PID neighbors with cosine similarity approaching one in the frozen mining space, suggesting that exact matching often depends on distinctions within an already tight local catalog neighborhood. The Figure 5 labels reproduced in the chunk include a nearest different-PID neighbor at cos 0.999 and a second-nearest different-PID neighbor at cos 0.929. The sampler in Sec. 3.4 deliberately places such competitors in the same contrastive batches rather than relying on their accidental occurrence under random sampling.

In the separate held-out recipe study, catalog-mined hard negatives improve R@1 by 1.66 points for the frozen configuration and 1.61 points for the 256-dimensional trainable alternative, each relative to random negatives in its own setting (Supplementary Sec. S3). Supplementary Sec. S3 shows further mined neighborhoods.

## 5. Discussion

The opening of the Discussion present in the chunk states the central result:

> "The central result is an accuracy-maintenance operating point in which strong image-only R@1 is obtained while the catalog remains reusable across query-model upgrades."

The native 1024-dimensional trainable-catalog control does not significantly improve primary shopper-query R@1, although the confidence interval does not establish equivalence. The 35.7-minute rebuild measurement and retailer, growth, and shelf evaluations further characterize reuse without catalog migration.

**Covers:** Section 4.2 "Open-Set Retrieval with a Persistent Catalog" through Section 4.3 "Serving Efficiency and Catalog Evolution," Section 4.4 "Design Analysis of Catalog Persistence and Rank-One Discrimination," and the opening of Section 5 "Discussion," as present in the chunk.
