---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: A Systems-Level Analysis of Sensitivity, Robustness, and Stability in Retrieval-Augmented Generation

### Q1. What are the three research questions and the scale of the controlled RAG study?
> [!tip]- Answer
> > RQ1 asks how sensitive RAG is to chunk size, top-k, and reranking; RQ2 asks how robust it is under controlled retrieval corruption; and RQ3 asks how stable it is across repeated seeded runs with identical configurations. The study runs 56 experiments on a fixed 500-question QA subset mapped to 20,958 unique corpus contexts. Its stated goal is behavioral analysis of tradeoffs among coverage, robustness, latency, stability, and generation quality rather than leaderboard optimization. See [[wiki/01-systems-level-analysis-overview|Systems-Level Analysis Overview]].

### Q2. Why is final-answer accuracy alone insufficient, and what three failure stages does the paper separate?
> [!tip]- Answer
> > Final EM/F1 alone cannot localize faults because a wrong answer may come from retrieval missing the gold context, packing dropping answer-bearing evidence, or generation failing despite the answer being in the prompt. Preprocessing can additionally remove answer-bearing text before retrieval begins, especially with small chunks. The paper therefore frames RAG as a multi-step reliability problem requiring multi-stage failure analysis. See [[wiki/01-systems-level-analysis-overview|Systems-Level Analysis Overview]].

### Q3. How does the paper position itself against prior RAG, reranking, and context-utilization work?
> [!tip]- Answer
> > It follows the retrieval-then-generation pattern of Lewis et al. (2020) but studies behavior of a fixed pipeline under configuration changes, corruption, and seeds instead of developing a new model. Dense retrieval uses MiniLM embeddings with FAISS, and embedding-similarity reranking had limited effect because the rerank signal closely resembled the retrieval signal. Consistent with "Lost in the Middle" (Liu et al., 2024), regimes appear where Hit@k and gold-in-packed-context rise while EM/F1 fall, motivating separate packing and generation failure tracking. See [[wiki/02-related-work|Related Work]].

### Q4. What are the four stage-separated metrics and the packing-generation setup they diagnose?
> [!tip]- Answer
> > Hit@k measures whether any retrieved chunk comes from the gold context id, gold-in-packed-context measures whether the answer string survives the ~452-token packing budget, and EM/F1 measure whether greedy `google/flan-t5-base` generation (max 32 new tokens, NOT_FOUND fallback) produced the expected answer. Reporting all four separates retrieval failure from packing and generation failure instead of collapsing them into one score. Packing is a distinct stage because retrieval success does not guarantee evidence reaches the generator. See [[wiki/03-pipeline-methodology-and-evaluation|Pipeline Methodology and Evaluation]].

### Q5. How are the 56 runs divided across sensitivity, robustness, and stability, and how is noise injected?
> [!tip]- Answer
> > Sensitivity uses 32 baseline runs at zero noise over chunk sizes {80, 100, 120, 140} x top-k {2, 3, 4, 5} x rerank {off, on} to characterize tradeoffs rather than crown a universal best. Robustness uses 12 runs over four anchors (80/k2/off, 80/k2/on, 140/k5/off, 140/k5/on) at 10%, 20%, and 30% noise, where each retrieved chunk is independently replaced by a random corpus chunk with probability noise/100 while depth stays fixed. Stability repeats four groups at fixed 20% noise with seeds 1, 2, and 3 for 12 runs. See [[wiki/03-pipeline-methodology-and-evaluation|Pipeline Methodology and Evaluation]].

### Q6. Which configuration maximizes generation quality, and which case best illustrates the retrieval-generation mismatch?
> [!tip]- Answer
> > Chunk 120 with top-k 3 (rerank off or on) gives the strongest EM/F1 at Hit@k 0.790, gold 0.766, EM 0.496, F1 0.556. By contrast, chunk 120 with top-k 5 reaches the highest gold-in-packed rate of 0.818 (Hit@k 0.842) yet EM collapses to 0.196 with F1 0.242. The paper treats this as evidence divergence rather than retrieval failure: placing answer-bearing evidence in the prompt is necessary but not sufficient for reliable generation. See [[wiki/04-sensitivity-and-robustness-results|Sensitivity and Robustness Results]].

### Q7. How do retrieval-corruption noise and seeded-run variance behave quantitatively?
> [!tip]- Answer
> > Averaged across four anchors, raising noise from 10% to 30% drops Hit@k from 0.711 to 0.561, gold from 0.672 to 0.541, EM from 0.421 to 0.339, and mean F1 from 0.548 to 0.442 while retrieval failure rises from 0.289 to 0.439, so degradation is progressive across all stages. Stability variance is modest but regime-dependent: strict 80/k2 groups show EM std 0.0058 and F1 std 0.0091 versus 0.0140 and 0.0108 for broader 140/k5 groups, with identical means for rerank off/on pairs. Because only three seeds per group are used, these are exploratory variance observations, not broad statistical claims. See [[wiki/04-sensitivity-and-robustness-results|Sensitivity and Robustness Results]].

### Q8. What mechanisms explain the mismatch, and what does broader retrieval cost in tokens and latency?
> [!tip]- Answer
> > More evidence eases retrieval but hardens generation: higher top-k raises input tokens, and higher-token regimes show weaker EM/F1, consistent with attention dilution and irrelevant or conflicting context competing with the answer passage. Raising top-k from 2 to 5 increases mean input tokens from 242.3 to 470.2 and mean latency from 1549.9 ms to 2534.1 ms averaged across baselines. The prescription is to tune top-k jointly with chunk size and context budget since more context is not automatically better context. See [[wiki/05-discussion-mismatch-and-tradeoffs|Discussion]].

### Q9. (Evaluation) For a production QA system over a noisy, shifting corpus, would you deploy the highest-coverage configuration?
> [!tip]- Answer
> > No: prefer the moderate-depth configuration (chunk 120, top-k 3) with corruption testing and seed-stability checks over the highest-Hit@k or highest-gold setup. Broader retrieval maximizes coverage but risks context overload, higher latency, and higher seed variance, as shown by the gold-0.818 yet EM-0.196 mismatch case. Reserve broad retrieval only when redundancy is proven to help under measured noise, and pair it with token/latency budgets plus signal-diverse reranking rather than embedding-similarity reordering alone. See [[wiki/06-recommendations-limitations-conclusion|Recommendations, Limitations, and Conclusion]].

### Q10. How do the appendix representative runs anchor the tradeoff story with exact numbers?
> [!tip]- Answer
> > Runs 19/20 (chunk 120, k3, noise 0) define the best-EM region at EM 0.496/F1 0.556 regardless of rerank, while run 31 (chunk 140, k5) records peak Hit@k 0.850 with lower EM 0.454, and run 23 (chunk 120, k5) is the mismatch extreme at gold 0.818 but EM 0.196. At 20% noise, anchor B (run 38: 80/k5/on) is strongest at EM 0.394/F1 0.519 while anchor A (run 37: 80/k2/off) is weakest at EM 0.324/F1 0.423. Stability groups A/B (80/k2) give EM 0.357 and groups C/D (140/k5) give EM 0.381, each identical across rerank pairs. See [[wiki/07-appendix-run-configs|Appendix Run Configurations]].
