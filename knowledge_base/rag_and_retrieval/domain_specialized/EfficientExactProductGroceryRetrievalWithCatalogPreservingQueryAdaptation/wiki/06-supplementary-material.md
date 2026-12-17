> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Supplementary Material
**In one sentence:** The supplement documents a PID-disjoint open-set evaluation protocol, the frozen-catalog query-LoRA implementation, matched controls showing catalog persistence and hard-negative effects, and additional checks on residual appearance-only failures, extra retailers, serving cost, optional VLM reranking, shelf retrieval, and public catalog growth.

## Key points
- The source pool contains 358,220 curated wild-to-catalog pairs spanning 183,165 PIDs, 2,832 categories, and 28,507 brands; training uses approximately 225,000 pairs with 137,211 distinct training PIDs, and every evaluation split preserves PID-level separation from training.
- Retailer A is reduced from 6,999 validated shopper photographs to 6,172 queries (one per PID) over 138,188 products, Retailer B has 26,082 queries over 156,351 products, Retailer C has 3,255 queries over 35,096 products, and the shelf stress test has 500 targets over 4,580 products, with exact PID equality defining correctness.
- Both pathways use SigLIP2-L with 1024-d ℓ2-normalized embeddings, but only the query pathway is trainable: LoRA (`r` = 16, `α` = 32) in q/k/v/o of the final 4 blocks plus a 3-layer Transformer head, trained with InfoNCE at `τ` = 0.07, 192 catalog candidates per query, 8,000 AdamW steps, 500-step warmup, cosine decay, and gradient clipping at 1.0.
- In the matched native 1024-d control on the same 137,948-image gallery, the frozen replica scores Shopper R@1 85.50 / R@5 95.90 / Product R@1 89.54 versus 85.64 / 95.41 / 88.64 for trainable 1024-d LoRA; the paired shopper R@1 difference is +0.15 points (95% CI [−0.65, +0.94], exact McNemar `p` = 0.75) and the product R@1 difference is −0.90 points.
- In a separate earlier study on 45,954 held-out PIDs, catalog hard negatives raise R@1 by 1.66 points (frozen 1024-d) and 1.61 points (trainable 256-d), while rotation (±20°) and MAE-style masking (ratio 0.4) do not improve their selected settings at the fixed budget, and neither study establishes repeatability across training seeds.
- Three of four retained top-10 misses are unpackaged blueberries, strawberries, and pineapple whose exact PIDs differ despite almost no product-specific visual evidence beyond produce type; the packaged sausage row is a conventional fine-grained mistake, every query stays in the aggregate metrics, and no post hoc packaging filter is introduced.
- The unchanged 8,000-step checkpoint transfers without retailer-specific adaptation to Retailer B (R@1 82.17, R@5 96.55, R@10 97.86, MRR 0.8857) and Retailer C (R@1 88.02, R@5 97.60, R@10 98.56, MRR 0.9252), with all query PIDs disjoint from the 137,211 training PIDs.
- Serving costs 29.94 ms image-only (0.84 ms remaining query transform + 21.70 ms query encoder + 7.40 ms one-thread exact FAISS lookup), a new product costs 15.55 ms to encode and append versus 35.7 min for full catalog re-embedding and ~2.68 s/query for network-served VLM reranking; on the shelf test YOLOv3 recovers 430/500 targets (0.86 recall), giving Ours 84.7% conditional R@1 and 72.8% end-to-end versus Marqo's 94.4% conditional, and on Products-10K R@1 moves 67.25 → 66.75 (−0.50) after appending 500 identities.
---
## S1. Dataset Construction and Open-Set Evaluation

Table S1. Evaluation resources and gallery scales. Every evaluation split preserves PID-level separation from training.

| Split / resource | Queries or pairs | Catalog / PIDs |
|---|---:|---:|
| Curated source pool | 358,220 pairs | 183,165 PIDs |
| Training | ~225,000 pairs | 137,211 PIDs |
| Retailer A benchmark | 6,172 queries | 138,188 products |
| Retailer B evaluation | 26,082 queries | 156,351 products |
| Retailer C evaluation | 3,255 queries | 35,096 products |
| Shelf stress test | 500 targets | 4,580 products |

The source pool spans 2,832 categories and 28,507 brands. Retrieval uses recall at rank *k* (R@*k*), with top-one recall denoted R@1, and mean reciprocal rank (MRR).

Retailer A begins from 6,999 validated shopper photographs and is reduced deterministically to one query per PID. As stated in the chunk:

> "Exact PID equality defines correctness, so visually similar size, flavor, formulation, or package variants remain negatives."

Every retained query has its target represented in the corresponding gallery. Retailers B and C follow the same identity-level exclusion principle, with 26,082 and 3,255 query PIDs disjoint from the training PID set and 156,351 and 35,096 successfully indexed catalog products, respectively.

> "The protocol therefore evaluates unseen product identities rather than memorized stock-keeping units (SKUs)."

## S2. Implementation and Evaluation Details

Table S2 is included as a reproducibility reference rather than as a second architecture description.

|  | Query pathway | Catalog pathway |
|---|---|---|
| Backbone | SigLIP2-L | SigLIP2-L |
| Adaptation | LoRA in q/k/v/o of final 4 blocks; *r* = 16, *α* = 32 | None |
| Head | 3-layer Transformer | None |
| Embedding | 1024-d, ℓ2 normalized | 1024-d, ℓ2 normalized |
| Trainable | LoRA + query head | No |
| Serving | Encoded per query | Precomputed persistent vectors |

Training uses query-to-catalog InfoNCE with *τ* = 0.07, distributed all-gather yielding 192 catalog candidates per query, and detached catalog embeddings. The selected checkpoint is optimized for 8,000 steps with AdamW, a 500-step warmup followed by cosine decay, and gradient clipping at 1.0. The fixed query image handling described in the main Method is held constant across training and evaluation.

The index-breaking comparison uses the same data and optimization schedule but replaces the persistent native target representation with a trainable 256-dimensional target head. The chunk warns:

> "The comparison does not isolate the effect of freezing, since catalog-side training and dimensionality change together."

External encoders are evaluated as released checkpoints on identical query and gallery identities while retaining their prescribed image transforms.

## S3. Catalog Persistence and Local Exact-PID Discrimination

**Native 1024-dimensional catalog control.** Both configurations are retrained with the same seed (42), 225,185 valid pairs, catalog hard-negative bank, batch of 192 candidates, 500-step warmup, cosine schedule, and fixed stopping step 8,000. The trainable control adds zero-initialized rank-16, scale-32 LoRA modules to the query/key/value/output projections of the catalog encoder's last four blocks and retains the native pooled representation; only that control receives catalog-side gradients.

Table S3. Matched native 1024-dimensional catalog control. Both configurations use the same recovered 137,948-image gallery; the secondary benchmark measures product R@1. Results are from one seed per model.

| Catalog | Shopper R@1 | Shopper R@5 | Product R@1 |
|---|---:|---:|---:|
| Frozen replica | 85.50 | **95.90** | **89.54** |
| Trainable 1024-d LoRA | **85.64** | 95.41 | 88.64 |

The paired trainable-minus-frozen shopper R@1 difference is +0.15 percentage points (10,000-resample paired-bootstrap 95% CI [−0.65, +0.94]; exact McNemar *p* = 0.75). The secondary product R@1 difference is −0.90 points. Confidence intervals characterize uncertainty over the observed queries, not across training seeds.

The original catalog contained 138,188 PIDs and 138,176 stored vectors; 137,948 files were recovered for the matched evaluation, leaving two primary queries without target images, counted as misses for both systems. The recovered-gallery evaluation is not pooled with the primary stored-vector results. Query-only updates retain catalog vectors; catalog-LoRA updates require re-embedding.

**Separate negative-sampling ablation.** An earlier recipe study compares a 1024-d frozen configuration with a 256-d trainable target across three settings on 45,954 held-out PIDs. Their cross-configuration accuracy difference cannot isolate freezing because catalog adaptation and embedding dimension change together; within each setting, however, the comparison between random negatives and catalog hard negatives isolates the negative-sampling recipe under that architecture.

Table S4. Separate, earlier negative-sampling study: held-out R@1 on 45,954 PIDs. The cross-column difference is dimension-confounded; within-column differences compare negative-sampling recipes.

| Training configuration | Frozen 1024-d | Trainable 256-d |
|---|---:|---:|
| Random negatives | 87.86 | 85.79 |
| Catalog hard negatives | **89.52** | **87.40** |
| Hard negatives + rotation/masked-autoencoder (MAE) masking | 89.37 | 86.76 |

Catalog hard negatives increase R@1 by 1.66 and 1.61 points in the frozen and trainable recipe comparisons, respectively. Rotation (±20°) and MAE-style query patch masking (ratio 0.4) do not improve their selected settings at the fixed budget.

Figure S1 shows additional different-PID products occupying extremely tight cosine neighborhoods — several anchors have nearest neighbors at cos 0.999 (same or different brand, same type), alongside neighbors at cos 0.893, 0.875, and 0.866 — concentrating training on local exact-PID distinctions.

## S4. Additional Exact-Product Retrieval Neighborhoods

Figure S2 complements the successful examples in the main paper with four archived queries that remain difficult after retrieval reaches the correct semantic neighborhood. Each missed target is shown beside its highest-ranked alternatives from saved full-gallery outputs.

![Figure S2 tile: residual retrieval example](images/source-p13-1.png)
![Figure S2 tile: residual retrieval example](images/source-p13-2.png)

The retrieved alternatives are semantically plausible rather than gross category mistakes. Several catalog identities can be visually compatible with each loose-produce query, whereas the packaged example retains finer product-specific cues.

## S5. Residual Failures and the Appearance-Only Limit

Three of the four retained top-10 misses in Fig. S2 are unpackaged blueberries, strawberries, and pineapple products. Their exact catalog PIDs may differ even when the photographed item and several entries provide almost no product-specific visual evidence beyond produce type. The packaged sausage row confirms that conventional fine-grained mistakes remain possible and is qualitatively distinct from the produce ambiguity.

In the figure, the exact ground truth is absent from the top 10 in the missed rows, with top-retrieval similarities such as 0.58 / 0.58 / 0.58, 0.59 / 0.58 / 0.57, and 0.51 / 0.46 / 0.39 for the packaged row.

Every query remains part of the aggregate metrics and no post hoc packaging filter is introduced. The four archived cases are not a dataset-wide frequency estimate. As stated in the chunk:

> "Shelf location, store assortment, metadata, or other context could resolve some of these ambiguities without requiring the catalog representation to move."

Figure S2 caption (verbatim): "Residual errors separate appearance ambiguity from ordinary fine-grained mistakes. Three unpackaged-produce queries admit several nearly indistinguishable catalog PIDs, placing exact identity near an image-only limit; the packaged row retains discriminative cues but is misordered. All candidates and ranks come from saved full-gallery outputs."

## S6. Additional-Retailer Evaluations

The unchanged 8,000-step query-adapted checkpoint is evaluated beyond Retailer A while retaining the same frozen-catalog operating point, with no retailer-specific adaptation.

Table S5. Additional-retailer retrieval with the unchanged query-adapted checkpoint (complete R@*k* and MRR retained here; the main paper reports R@1).

| Evaluation | R@1 | R@5 | R@10 | MRR |
|---|---:|---:|---:|---:|
| Retailer B | 82.17 | 96.55 | 97.86 | 0.8857 |
| Retailer C | 88.02 | 97.60 | 98.56 | 0.9252 |

All Retailer B query PIDs are disjoint from the 137,211 training PIDs, every retained target is present in the gallery, and six catalog images out of 156,357 scoped products failed to fetch before indexing. All 3,255 Retailer C query PIDs are likewise training-PID-disjoint, every retained target is present, and 35,096 of 35,098 scoped catalog products are successfully indexed. The evaluations therefore broaden the transfer check over unseen product identities without claiming that either retailer is entirely absent from the training corpus.

## S7. Serving and Catalog-Maintenance Measurements

Table S6. Measured serving and catalog-maintenance costs on the evaluated hardware.

| Operation | Measured time |
|---|---:|
| Reported image-only path | **29.94 ms** |
| New-product catalog encode + append | 15.55 ms / product |
| Catalog re-embedding | 35.7 min |
| Network-served VLM reranking | ~2.68 s / query |

The 29.94 ms image-only retrieval path includes recorded query preprocessing but excludes vision-language model (VLM) reranking. Its recorded components are: remaining query transform 0.84 ms, query encoder 21.70 ms, and one-thread exact FAISS (Facebook AI Similarity Search) lookup 7.40 ms, summing to 29.94 ms. No independent background removal timing entry is available.

The measurements separate per-query serving, local product insertion, and collection-wide migration. A query-model release leaves stored catalog vectors intact, while an index-breaking target update requires the full rebuild. New products remain local additions through one frozen catalog forward pass and an index append.

## S8. Optional VLM Refinement

The optional VLM stage reranks only the top-ten shortlist produced by the visual retriever.

Table S7. Image-only and top-10 VLM-reranked R@1 endpoints.

| Retriever | Image-only | +VLM | Gain |
|---|---:|---:|---:|
| DINOv3-L | 53.8 | 78.2 | +24.4 |
| CLIP-L/14 | 55.4 | 79.9 | +24.5 |
| UniCom | 62.4 | 84.1 | +21.7 |
| Marqo-Ecommerce-L | 71.9 | 87.6 | +15.7 |
| Ours | **85.6** | **90.5** | **+4.9** |

The smaller lift for Ours reflects the stronger visual starting point. The application can therefore use the millisecond image-only path by default and invoke network-served semantic refinement only when the additional latency is acceptable.

## S9. Multi-Object Shelf Query Shift

You Only Look Once version 3 (YOLOv3) supplies boxes to the fixed single-product retriever. Each crop follows the unchanged query encoder and exact-FAISS path over the same 4,580-product catalog, with no shelf-specific retrieval adaptation or re-embedding. The detector recovers 430 of 500 targets, giving 0.86 recall. End-to-end metrics retain all 500 targets and therefore include detection misses.

![Figure S3 tile: shelf retrieval detection](images/source-p14-1.png)
![Figure S3 tile: shelf retrieval detection](images/source-p14-2.png)

Figure S3 caption (verbatim): "Shelf retrieval for four matched detections. The overview is blurred to protect proprietary retail imagery; evaluated crops remain visible. Table S8 gives the aggregate comparison." In the four matched detections shown, detection scores are 0.82, 0.83, 0.81, and 0.81, with ground-truth rank 1 for Ours, Marqo, and CLIP-B/16 in each row.

Table S8. Shelf retrieval over 500 targets and 4,580 products. Conditional R@1 excludes detector misses; e2e denotes end-to-end retrieval.

| Method | e2e R@1 | e2e R@5 | e2e R@10 | e2e MRR | Cond. R@1 |
|---|---:|---:|---:|---:|---:|
| Marqo-Ecommerce-L | **81.2** | **85.8** | **86.0** | **0.834** | **94.4** |
| Ours | 72.8 | 80.8 | 82.2 | 0.764 | 84.7 |
| OpenAI CLIP-L/14 | 72.2 | 83.2 | 84.2 | 0.769 | 84.0 |
| LoRA-adapted CLIP-B/16 | 69.4 | 81.0 | 83.2 | 0.744 | 80.7 |
| UniCom ViT-L/14 | 68.2 | 81.8 | 83.8 | 0.741 | 79.3 |
| DINOv3-L | 65.0 | 81.4 | 83.8 | 0.717 | 75.6 |

Ours reaches 84.7% conditional R@1 and 72.8% end to end; specialized Marqo reaches 94.4% conditional R@1.

## S10. Public Catalog-Growth Check

Products-10K provides the public-data counterpart to the main catalog-growth result. With both towers fixed, 500 evaluation identities are withheld and later appended without recomputing existing vectors. Only the new products are encoded.

Table S9. Products-10K additive catalog growth.

| Setting | R@1 ↑ | R@5 ↑ | R@10 ↑ |
|---|---:|---:|---:|
| Before adding 500 | **67.25** | 82.65 | 87.49 |
| After additive update | 66.75 | - | - |

R@1 changes by 0.50 points after gallery growth. The supplied protocol does not establish identical before/after query populations, so this difference is not interpreted as an isolated effect of gallery growth.

**Covers:** Supplementary Material S1–S10 (Tables S1–S9, Figures S1–S3): dataset construction and open-set evaluation, implementation details, catalog persistence and local exact-PID discrimination, additional retrieval neighborhoods, residual failures/appearance-only limit, additional-retailer evaluations, serving and catalog-maintenance measurements, optional VLM refinement, multi-object shelf query shift, and public catalog-growth check.
