[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Abstract QA Win-Rate Matrices, Generation Costs, and CheapRAG
**In one sentence:** Pairwise abstract-QA win-rate matrices (Figures 6–10) plus Tables 8–10 show GGraphRAG on top for abstract QA but at extreme cost (57× time, 210× tokens, ~9 min / 300K tokens per query on MultihopSum), motivating the vector-filtered Map-Reduce variant CheapRAG that beats GGraphRAG at 100× lower token cost.
## Key points
- The chunk is a garbled OCR slice of Figures 6–10: pairwise win-rate matrices over methods abbreviated VR / RA / GS / LR / FG with diagonal 50, split into (a) Comprehensiveness, (b) Diversity, (c) Empowerment, (d) Overall.
- Table 8 on specific datasets with complex questions reports VGraphRAG best: MultihopQA Accuracy 59.664 (vs LGraphRAG 55.360, RAPTOR 56.064); MusiqueQA Accuracy 26.933 (vs 12.467 / 24.133); ALCE STRREC 41.023, STREM 15.401, STRHIT 71.835 for VGraphRAG.
- Table 9 shows LLM-backbone effects on MultihopQA and ALCEAll: e.g. VGraphRAG + GPT-4o-mini reaches 68.193 Accuracy / 56.564 Recall / 43.963 STRREC / 18.038 STREM / 74.473 STRHIT; HippoRAG + GPT-4o-mini reaches 67.723 / 55.482.
- Exp.2 (Table 10): GGraphRAG is the most expensive abstract-QA method; on "MutihopSum" it needs "57 × more time and 210 × more tokens per query compared to VanillaRAG", i.e. "around 9 minutes and consumes 300K tokens" per query, "making it impractical for real-world scenarios".
- Exp.3 proposes CheapRAG, a cost-efficient GGraphRAG variant: vector similarity filters communities first, LLM applied only to the most relevant communities, plus original chunks are also retrieved, then Map-Reduce partial answers into a final response; on MultihopSum it "reduces token costs by 100× compared to GGraphRAG, while achieving better answer quality".
- Exp.4 on chunk size / backbone (Overall metric, Figure 12): GGraphRAG stable across chunk sizes via Map-Reduce synthesis; FastGraphRAG and VanillaRAG vary more with chunk granularity; RAPTOR and GGraphRAG consistently best, and CheapRAG "consistently achieves the best performance across all settings".
- Section 8 opens Lessons and Opportunities (L/O), with L1 as a Figure 13 roadmap of recommended RAG methods per scenario derived from all experiments.
---
## Figures 6–10: abstract QA pairwise win rates (VR / RA / GS / LR / FG)
**Covers:** Figures 6, 7, 8, 9, 10 — (a) Comprehensiveness, (b) Diversity, (c) Empowerment, (d) Overall

Row/column headers in the chunk are abbreviated "VR RA GS LR FG" with self-comparison 50 on the diagonal; values are win rates. Selected Overall (d) values verbatim from the chunk:

Figure 6 (Mix), Overall (d): VR row "50 60 19 32 93"; RA row "40 50 44 24 82"; GS row "81 56 50 14 88"; LR row "68 76 86 50 98"; FG row "7 18 12 2 50".

Figure 7 (MultihopSum), Overall (d): VR "50 52 44 46 95"; RA "48 50 45 47 94"; GS "56 55 50 52 97"; LR "54 53 48 50 93"; FG "5 6 3 7 50".

Figure 8 (Agriculture), Overall (d): VR "50 30 38 53 85"; RA "70 50 16 76 95"; GS "62 84 50 62 90"; LR "47 24 38 50 79"; FG "15 5 10 21 50".

Figure 9 (CS), Overall (d): VR "50 15 22 30 79"; RA "85 50 54 73 67"; GS "78 46 50 62 97"; LR "70 27 38 50 97"; FG "21 33 3 3 50".

Figure 10 (Legal), Overall (d): VR "50 26 30 37 94"; RA "74 50 31 67 96"; GS "70 69 50 62 96"; LR "63 33 38 50 97"; FG "6 4 4 3 50".

> "Figure 6: The abstract QA results on Mix dataset."
> "Figure 7: The abstract QA results on MultihopSum dataset."
> "Figure 8: The abstract QA results on Agriculture dataset."
> "Figure 9: The abstract QA results on CS dataset."
> "Figure 10: The abstract QA results on Legal dataset."

## Table 8: newly designed methods on specific complex-question datasets
**Covers:** Table 8

> "Table 8: Comparison of our newly designed methods on specific datasets with complex questions."

| Dataset | Metric | LGraphRAG | RAPTOR | VGraphRAG |
|---|---|---|---|---|
| MultihopQA | Accuracy | 55.360 | 56.064 | 59.664 |
| MultihopQA | Recall | 50.429 | 44.832 | 50.893 |
| MusiqueQA | Accuracy | 12.467 | 24.133 | 26.933 |
| MusiqueQA | Recall | 23.996 | 35.595 | 40.026 |
| ALCE | STRREC | 28.448 | 35.255 | 41.023 |
| ALCE | STREM | 8.544 | 11.076 | 15.401 |
| ALCE | STRHIT | 54.747 | 65.401 | 71.835 |

Fragment in chunk: "typically second, demonstrating the value of high-level summaries and the effectiveness of Map-Reduce."

## Table 9: LLM backbones for specific QA
**Covers:** Table 9 — MultihopQA Accuracy/Recall, ALCEAll STRREC/STREM/STRHIT

> "Table 9: Effect of LLM backbones for specific QA task."

| Method | LLM backbone | Accuracy | Recall | STRREC | STREM | STRHIT |
|---|---|---|---|---|---|---|
| ZeroShot | Llama-3-8B | 49.022 | 34.256 | 15.454 | 3.692 | 30.696 |
| ZeroShot | Qwen-2.5-32B | 45.070 | 33.332 | 30.512 | 10.127 | 56.118 |
| ZeroShot | Llama-3-70B | 55.908 | 52.987 | 31.234 | 7.170 | 61.920 |
| ZeroShot | GPT-4o-mini | 59.546 | 48.322 | 34.965 | 10.232 | 66.245 |
| VanillaRAG | Llama-3-8B | 50.626 | 36.918 | 29.334 | 8.228 | 56.329 |
| VanillaRAG | Qwen-2.5-32B | 56.299 | 47.660 | 39.490 | 14.873 | 69.937 |
| VanillaRAG | Llama-3-70B | 56.768 | 49.127 | 34.961 | 9.810 | 68.038 |
| VanillaRAG | GPT-4o-mini | 59.311 | 47.941 | 35.735 | 10.127 | 68.249 |
| HLightRAG | Llama-3-8B | 50.313 | 41.613 | 22.475 | 6.329 | 43.776 |
| HLightRAG | Qwen-2.5-32B | 53.678 | 51.403 | 34.168 | 10.971 | 63.819 |
| HLightRAG | Llama-3-70B | 57.081 | 54.510 | 29.548 | 8.228 | 57.911 |
| HLightRAG | GPT-4o-mini | 55.829 | 46.424 | 41.334 | 15.506 | 71.730 |
| HippoRAG | Llama-3-8B | 53.760 | 47.671 | 21.633 | 5.696 | 41.561 |
| HippoRAG | Qwen-2.5-32B | 48.083 | 40.488 | 37.419 | 13.397 | 66.245 |
| HippoRAG | Llama-3-70B | 57.277 | 57.736 | 32.904 | 9.916 | 32.534 |
| HippoRAG | GPT-4o-mini | 67.723 | 55.482 | 39.274 | 12.447 | 72.046 |
| RAPTOR | Llama-3-8B | 56.064 | 44.832 | 34.044 | 10.971 | 62.342 |
| RAPTOR | Qwen-2.5-32B | 60.485 | 56.359 | 39.267 | 13.924 | 70.359 |
| RAPTOR | Llama-3-70B | 63.028 | 61.042 | 37.286 | 12.236 | 68.671 |
| RAPTOR | GPT-4o-mini | 60.603 | 51.521 | 29.770 | 8.017 | 58.861 |
| VGraphRAG | Llama-3-8B | 59.664 | 50.893 | 35.213 | 11.603 | 64.030 |
| VGraphRAG | Qwen-2.5-32B | 57.277 | 55.151 | 39.234 | 14.557 | 69.831 |
| VGraphRAG | Llama-3-70B | 67.567 | 68.445 | 37.576 | 12.447 | 69.198 |
| VGraphRAG | GPT-4o-mini | 68.193 | 56.564 | 43.963 | 18.038 | 74.473 |

## Exp.2: generation time and token costs
**Covers:** Exp.2 + Table 10 (referenced, body beyond chunk cut)

> "Exp.2. Evaluation of the generation costs. In this experiment, we present the time and token costs for each method in abstract QA tasks. As shown in Table 10, GGraphRAG is the most expensive method, as expected, while other graph-based methods exhibit comparable costs, although they are more expensive than VanillaRAG. For example, on the MutihopSum dataset, GGraphRAG requires 57 × more time and 210 × more tokens per query compared to VanillaRAG. Specifically, each query in GGraphRAG takes around 9 minutes and consumes 300K tokens, making it impractical for real-world scenarios. This is because, to answer an abstract question, GGraphRAG needs to analyze all retrieved communities, which is highly time- and token-consuming, especially when the number of communities is large (e.g., in the thousands)."

> "Table 10: The average time and token costs on abstract QA datasets."

## Exp.3: CheapRAG cost-efficient variant
**Covers:** Exp.3 (new SOTA algorithm)

> "Exp.3. New SOTA algorithm. While the GGraphRAG shows remarkable performance in abstract QA, its time and token costs are not acceptable in practice, since given a question 𝑄, GGraphRAG needs to use LLM to analyze all communities via Map-Reduce. (See Section 6.3) To alleviate this issue, we propose a cost-efficient variant of GGraphRAG, named CheapRAG. Instead of applying the LLM to analyze all communities, CheapRAG first computes the vector similarity between each community and the query to filter out irrelevant ones. It then applies the LLM only to the most relevant communities, significantly reducing token costs compared to GGraphRAG."
> "Moreover, we observe that many top-performing methods, such as RAPTOR, HLightRAG, and GGraphRAG, all leverage the original chunks. This suggests that original chunks remain useful for certain questions. Hence, CheapRAG also incorporates original chunks into its retrieval process."
> "communities and chunks, CheapRAG adopts a Map-Reduce strategy: the LLM generates partial answers for each selected community and chunk independently, and then summarizes them into a final response. As shown in Figure 11 and Table 10, CheapRAG not only achieves better performance than GGraphRAG but also significantly reduces token costs (in most cases). For example, on the MultihopSum dataset, CheapRAG reduces token costs by 100× compared to GGraphRAG, while achieving better answer quality. We leave improving the answer diversity of CheapRAG to future work."

## Exp.4: chunk size and LLM backbone
**Covers:** Exp.4 + Figure 12 (Overall metric; details in [74])

> "Exp.4. Effect of chunk size and LLM backbone. We also study the impact of chunk size and LLM backbone on abstract QA tasks, following the same experimental setup as in Section 7.2. Due to space limitations, we report the results based on the “Overall” metric in Figure 12, with additional details provided in [74]. Our key observations are as follows: (1) The performance of GGraphRAG remains stable across different chunk sizes, likely due to its use of the Map-Reduce strategy for final answer synthesis, which mitigates the influence of chunk granularity. (2) In contrast, methods like FastGraphRAG and VanillaRAG show greater variance across chunk sizes, as their performance relies heavily on the granularity of individual chunks—smaller chunks tend to provide more precise information, directly impacting retrieval and generation quality. (3) Regardless of chunk size, RAPTOR and GGraphRAG consistently achieve the best performance, reaffirming our earlier conclusion that high-level structural information is essential for abstract QA tasks. (4) All methods still lag behind GGraphRAG, further highlighting that community-level information is particularly beneficial for abstract QA tasks. In addition, we evaluate our newly proposed method CheapRAG against the baselines under varying chunk sizes and LLM backbones. As shown in [74], CheapRAG consistently achieves the best performance across all settings."

## Lessons and opportunities (opening)
**Covers:** Section 8 opening + L1

> "8 LESSONS AND OPPORTUNITIES"
> "We summarize the lessons (L) for practitioners and propose practical research opportunities (O) based on our observations."
> "L1. In Figure 13, we depict a roadmap of the recommended RAG methods, highlighting which methods are best suited for different scenarios. It is derived from all conducted experiments, which is an overall conclusion for both graph-based RAG methods."

**Covers:** Figures 6–10, Tables 8–10 (Table 10 referenced), Exp.2–Exp.4, Section 8 opening; chunk is a garbled OCR slice with VR/RA/GS/LR/FG shorthand matrices.
