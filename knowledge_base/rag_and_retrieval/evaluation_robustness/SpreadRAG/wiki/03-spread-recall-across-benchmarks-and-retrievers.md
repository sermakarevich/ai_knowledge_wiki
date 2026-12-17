> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Recall declines with spread: dense vs sparse, distractor growth, and interventions
**In one sentence:** The spread–recall decline persists at fixed evidence count, falls far more steeply for dense single-vector retrievers than for sparse BM25/SPLADE, is amplified by distractor growth, is reduced more by distributing retrieval over multiple query vectors than by reranking or geometry-contracting fine-tuning, and turns into omitted answer claims when source passages are missed.
## Key points
- At fixed evidence count *m*, the trend is not an artifact of high-spread groups containing more gold passages; evidence count remains an additional source of difficulty but does not explain the spread–recall relationship, and SpreadRAG's broad within-*m* coverage enables this matched-count comparison.
- From the lowest to the highest spread bin, Recall@20 drops by 0.48–0.70 for dense models (0.931 → 0.228 for Qwen3-Embedding-8B) versus only 0.22–0.26 for sparse models (0.755 → 0.492 for BM25), and the sparse retrievers overtake all dense models in the highest spread bins.
- The contrast is larger for MRR@20: BM25 and SPLADE decrease by only 0.009 and 0.023 respectively, whereas dense models decrease by 0.18–0.41; the same pattern appears across dense encoders from 1B to 8B parameters.
- Growing the corpus from 20K to 369K passages (about 18×) while retaining all gold passages raises relative Recall@10 loss from 5% in the lowest-spread band to 52% in the highest (Nemotron-3-Embed-1B: 1.3% to 39.0%), so only the distractor population changes yet the cost of broad gold-set coverage grows.
- Query decomposition trades low-spread for high-spread recall: Dense reaches 0.938 at low spread but only 0.236 at high spread, while QD(7) reaches 0.628 at high spread with a low-to-high drop of 0.191, versus 0.401 for QD(3) and 0.702 for Dense (Table 1).
- Reranking leaves dense mean recall nearly unchanged (0.632 → 0.629) and high-spread recall almost unchanged (0.236 → 0.246), and for QD(7) it raises mean Recall@20 (0.675 → 0.699) while lowering high-spread recall (0.628 → 0.554), widening the spread gap.
- Fine-tuning improves recall modestly (mean Recall@10 0.527 → 0.545 with LoRA, 0.560 with full fine-tuning) and concentrates gains at higher spread, yet 22–26% of test queries get worse and the low-to-high relative decline remains at least 68%, versus 86% for the base model.
- When a claim's source passage is absent from the top-10, the claim is expressed in only 1.5–1.8% of cases versus 83.6–85.2% when present, and 93–97% of the gold-to-retrieved coverage gap is attributed to missing source passages — retrieval failures appear mainly as omitted answer content.
---
## The trend is not explained solely by larger gold sets

> "the trend is not an artifact of high-spread groups containing more gold passages. Evidence count remains an additional source of difficulty, but does not explain the spread–recall relationship. The broad within- _m_ coverage of SpreadRAG enables this matched-count comparison."

## Dense and sparse retrieval

The spread–recall trend could reflect generic query difficulty rather than a limitation of single-vector retrieval. To separate these explanations, the chunk compares dense retrievers with sparse methods that do not compress the query into one dense vector. It also avoids measuring a dense model against its own embedding geometry: each dense retriever is binned using the mean spread assigned by the other dense encoders, while BM25 and SPLADE use the mean across all dense encoders, and spread is reported on an equal-count percentile axis.

Figure 6 compares four dense retrievers — Qwen3 Embedding-8B, E5-Mistral-7B, GritLM-7B, and Nemotron-3-Embed-1B — with BM25 and SPLADE.

![Figure 6: Dense retrievers are more sensitive to evidence spread than sparse retrievers (part 1)](images/source-p5-1.png)

![Figure 6: Dense retrievers are more sensitive to evidence spread than sparse retrievers (part 2)](images/source-p5-2.png)

> Figure 6: **Dense retrievers are more sensitive to evidence spread than sparse retrievers.** For each dense model, bins are defined using the mean spread assigned by the _other_ embedding models; sparse models use the mean across all dense models. The percentile axis accounts for differences in absolute spread scale, and no dense curve is evaluated using its own geometry.

From the lowest to the highest spread bin, Recall@20 drops by 0.48–0.70 for dense models (0.931 → 0.228 for Qwen3-Embedding-8B), compared with 0.22–0.26 for sparse models (0.755 → 0.492 for BM25). The sparse retrievers overtake all dense models in the highest spread bins.

The contrast is larger for MRR@20. BM25 and SPLADE decrease by only 0.009 and 0.023, respectively, whereas dense models decrease by 0.18–0.41. The chunk reads this as consistent with single-vector compression being an important source of spread sensitivity, rather than generic query difficulty alone, and notes the same trend across the tested dense encoders from 1B to 8B parameters.

## Distractor Competition Amplifies Spread Sensitivity

Evidence spread characterizes the coverage required to retrieve the complete gold set, but does not by itself imply retrieval failure; its effect depends on how many distractors compete for the fixed top-*K* budget. To isolate this factor, queries and gold passages are held fixed, all gold passages are retained, and corpus size is increased by subsampling only distractors, reporting expected Recall@10 at each corpus size (20K, 50K, 100K, 200K, 369K/full).

![Figure 7: Distractor growth disproportionately harms high-spread queries](images/source-p6-1.png)

> Figure 7: **Distractor growth disproportionately harms high-spread queries.** Cells show expected Recall@10 as the corpus grows while all gold passages are retained and only distractors are subsampled. The bottom strip reports the relative recall loss from 20K passages to the full 369K corpus.

Spread bands in Figure 7 run from 15–25° to 55–66°, with −52% relative loss in the highest band. Recall@10 decreases across all spread bands as the corpus grows, but substantially more for high-spread queries: from 20K to 369K passages — an approximately 18× increase — the relative recall loss rises from 5% in the lowest-spread band to 52% in the highest. Nemotron-3-Embed-1B shows the same pattern, with losses increasing from 1.3% to 39.0%.

Because only the distractor population changes, this experiment shows corpus scale amplifies the cost of broad gold-set coverage, and evaluations on small corpora may therefore understate the single-vector bottleneck, which is likely more pronounced in large-scale retrieval settings.

## Model-Side and Multi-Query Interventions

These methods retain a single first-stage query vector versus query decomposition, which distributes retrieval across multiple vectors. All retrieval-interface experiments use the same queries, corpus, and Qwen3-Embedding-4B first-stage encoder. Dense issues one query vector, while Dense+Rerank rescores its top-100 candidates using an 8B cross-encoder. QD(*n*) generates *n* sub-queries, independently searches the full corpus for each, and fuses passage scores by their maximum; the reranked variants rescore the fused top-100 candidates. Because QD(*n*) performs *n* full-corpus searches, these comparisons are not compute-matched: they test whether distributing retrieval across multiple query vectors reduces spread sensitivity, not whether it matches single-vector efficiency.

### Query decomposition and reranking

Table 1: **Recall@20 by retrieval interface.** _Low_ and _high_ denote the bottom and top two evidence-spread deciles, respectively; _drop_ is their difference. QD(*n*) issues *n* sub-queries.

| Interface | Mean | Low | High | Drop |
|---|---|---|---|---|
| Dense | 0.632 | 0.938 | 0.236 | 0.702 |
| Dense+Rerank | 0.629 | 0.934 | 0.246 | 0.688 |
| QD (3 sub-q) | 0.538 | 0.778 | 0.377 | 0.401 |
| QD (3)+Rerank | 0.585 | 0.865 | 0.363 | 0.502 |
| QD (7 sub-q) | 0.675 | 0.818 | **0.628** | **0.191** |
| QD (7)+Rerank | **0.699** | 0.891 | 0.554 | 0.337 |

Mean recall obscures a tradeoff across spread levels: Dense performs best at low spread (0.938) but reaches only 0.236 at high spread, while QD(7) reduces low-spread recall to 0.818 but raises high-spread recall to 0.628. Increasing the sub-query budget from three to seven reduces the low-to-high drop from 0.401 to 0.191 without changing the underlying encoder; multi-query retrieval can therefore reduce spread-related degradation, although it requires additional searches.

Reranking has limited or mixed effects. For the dense baseline, reranking leaves mean recall nearly unchanged (0.632 → 0.629) and only slightly improves high-spread recall (0.236 → 0.246), since it cannot recover gold passages missing from the first-stage candidate set. For QD(7), reranking increases mean Recall@20 from 0.675 to 0.699 but lowers high-spread recall from 0.628 to 0.554, widening the spread gap. Better pointwise ordering does not therefore guarantee better coverage of a multi-passage gold set.

### Fine-tuning

Starting from Qwen3-Embedding-4B, a spread-stratified 70/10/20 train/dev/test split contains 21,759, 3,110, and 6,220 queries. LoRA (rank 16, applied to attention projections) and full fine-tuning use the same multi-positive contrastive objective; both update the query and passage encoders and require re-embedding the full corpus. Because training changes the embedding geometry, Figure 8 indexes every curve by the _base_-encoder spread percentile.

![Figure 8: Fine-tuning shifts gains toward high-spread queries](images/source-p7-1.png)

> Figure 8: **Fine-tuning shifts gains toward high-spread queries.** Top: Recall@10 against the percentile of base encoder evidence spread. Bottom: paired change relative to the frozen base encoder. LoRA and full fine-tuning improve high-spread retrieval but leave a substantial low-to-high-spread decline.

Mean Recall@10 increases from 0.527 to 0.545 with LoRA and to 0.560 with full fine-tuning. The gains concentrate at higher spread, while 22–26% of test queries perform worse than with the frozen encoder. The relative decline from the lowest to the highest spread bin remains at least 68%, compared with 86% for the base model.

Full fine-tuning reduces the mean gold-set cap radius from 44.0° to 22.2°, but Recall@10 improves by only 0.033:

> "Contracting the gold-passage geometry is therefore insufficient by itself; the gold passages must also improve relative to nearby distractors. The tested fine-tuning methods provide modest gains but leave a substantial spread-related gap."

## Impact of Missing Evidence on Answer Generation

For each query, one required claim per gold passage is identified and _required-claim coverage_ — the fraction expressed by Qwen3.6-27B and Gemma-4-31B-it — is measured. Closed Book provides no context, each retrieved condition provides the top-10 passages from the corresponding retriever, and Gold Context provides all gold passages in randomized order; a fixed Qwen3.6-27B judge evaluates the outputs.

Across all queries, retrieved context yields 0.459–0.562 coverage, compared with 0.855–0.885 under gold context and 0.106–0.109 without context. There is little difference between low- and high-spread groups under closed-book and gold-context conditions, while coverage declines under every retrieved condition. The low-to-high drop is 0.129–0.133 for N3, 0.362–0.371 for Q3, and 0.260–0.263 for EG. Evidence Recall@10 shows the same ordering, with relative losses of 24.2% for N3, 60.5% for Q3, and 46.0% for EG, so the answer-level decline tracks each retriever's sensitivity to evidence spread.

Table 2: **High evidence spread reduces required-claim coverage under retrieved context.** Coverage is the fraction of required claims expressed in the answer; higher is better. Low and High denote the bottom and top 20% of spread within each evidence count, and L − H is their signed difference. Retrieved contexts use the top-10 passages from Nemotron-3-Embed-1B, Qwen3-Embedding-4B, or EmbeddingGemma; Gold Context provides all gold passages. The chunk presents two answer-model blocks, reproduced below in chunk order.

| Context | Low | High | L − H |
|---|---|---|---|
| Closed Book | 0.125 | 0.114 | 0.011 |
| Retrieved (Nemotron-3) | 0.673 | 0.540 | 0.133 |
| Retrieved (Qwen3-Embedding) | 0.653 | 0.282 | 0.371 |
| Retrieved (EmbeddingGemma) | 0.624 | 0.364 | 0.260 |
| Gold Context | 0.858 | 0.918 | −0.060 |
| Closed Book | 0.124 | 0.123 | 0.001 |
| Retrieved (Nemotron-3) | 0.661 | 0.532 | 0.129 |
| Retrieved (Qwen3-Embedding) | 0.639 | 0.277 | 0.362 |
| Retrieved (EmbeddingGemma) | 0.621 | 0.358 | 0.263 |
| Gold Context | 0.828 | 0.895 | −0.067 |

When a claim's source passage is absent from the retrieved top-10, the claim is expressed in only 1.5–1.8% of cases, compared with 83.6–85.2% when the passage is present. A claim-weighted decomposition attributes 93–97% of the gold-to-retrieved coverage gap to missing source passages. Generated claims have a contextual support rate of 0.998–0.999, and only 0.6–1.9% of answers contain an unsupported claim. Retrieval failures at high spread thus appear mainly as omitted answer content.

## Conclusion

As far as this chunk goes:

> "We introduced _evidence spread_, the minimum angular radius needed to cover a query's gold passages, as a geometric difficulty axis for multi-evidence retrieval. To our knowledge, this work is the first to isolate the geometry of the complete evidence set as an instance-level retrieval challenge, construct a benchmark controlled along this axis, and systematically examine its effects across retrieval methods, corpus scales, …"

**Covers:** Matched-count control ("trend is not explained solely by larger gold sets"); dense vs sparse retrieval separation (Figure 6); distractor competition amplifying spread sensitivity (Figure 7); model-side and multi-query interventions — query decomposition and reranking (Table 1) and fine-tuning (Figure 8); impact of missing evidence on answer generation (Table 2); and the opening of the Conclusion, where the chunk ends mid-sentence.
