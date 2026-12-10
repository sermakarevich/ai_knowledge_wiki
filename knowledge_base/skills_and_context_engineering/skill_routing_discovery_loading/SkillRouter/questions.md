---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: SkillRouter: Skill Routing for LLM Agents at Scale

### Q1. What is the skill-routing problem and its hidden-body asymmetry?

> [!tip]- Answer
> Skill routing retrieves the needed skill set Gq for a query from a pool of tens of thousands where exposing every body at inference time is infeasible. The router can inspect all fields (name, description, body) while the downstream agent initially sees only name and description, so a wrong shortlist leaves planning and execution little chance to recover. On the ~80K-skill benchmark with 75 expert-verified queries, hiding the body drops accuracy by 37–44 percentage points. See [[wiki/01-skillrouter-skill-routing-for-llm-agents|SkillRouter: Skill Routing for LLM Agents]].

### Q2. How are routing quality and the illustrative Hard distractor measured?

> [!tip]- Answer
> Hit@1 is the primary top-1 metric (for multi-skill queries, whether any ground-truth skill ranks first), with MRR@10, Recall@K for K in {10, 20, 50}, and FC@10 requiring all ground-truth skills in the top 10. Table 1 contrasts ground truth speech-to-text (Whisper transcription) against a pool distractor audio-transcriber and a Hard distractor video-subtitle-sync that is topically plausible but fails the required function. SkillRouter (0.6B encoder + 0.6B reranker, 1.2B total) reaches 74.0% Hit@1 versus 68.0% for the strongest 16B base pipeline. See [[wiki/01-skillrouter-skill-routing-for-llm-agents|SkillRouter: Skill Routing for LLM Agents]].

### Q3. How was the 75-query core benchmark over the ~80K pool built?

> [!tip]- Answer
> It is built from SkillsBench expert-curated task–skill mappings: 87 tasks minus 12 generic-only cases (labels with only pdf/xlsx-type skills) leaves 75 core queries (24 single-skill, 51 multi-skill). The pool combines SkillsBench skills with a large open-source collection across 51 categories, reported as Easy (78,361) and Hard (79,141, adding 780 LLM-generated distractors), with main results averaging both tiers. The 780 distractors use same-domain-different-problem, same-tech-different-use, and over-generalized strategies as a stress test, not a prevalence estimate. See [[wiki/02-benchmark-construction-we-build-the-benchmark|Benchmark Construction: We Build the Benchmark]].

### Q4. Why is false-negative filtering needed and what does the three-layer filter do?

> [!tip]- Answer
> Hard negatives mined from a pool where the same capability is independently implemented under different names inevitably include functional equivalents, so treating them as negatives corrupts the contrastive signal. The three-layer filter — name deduplication, body-text trigram Jaccard > 0.6, and embedding similarity > 0.92 — removes ~10% of mined negatives (39,065 pairs: 24,879 + 13,860 + 326). It contributes +4.0pp Hit@1 (+3.1pp MRR@10) to SR-Emb-0.6B (clean .653 versus raw .613). See [[wiki/03-false-negative-filtering-because-the-hard|False Negative Filtering, Cross-Encoder Reranking, and Key Ablations]].

### Q5. Why listwise reranking, and what is the headline 1.2B versus 16B result?

> [!tip]- Answer
> The reranker fine-tunes Qwen3-Rank-0.6B on flattened all-field text over 32,283 top-20 lists from SR-Emb-0.6B with the same false-negative filtering applied. Listwise cross-entropy reaches 74.0% Hit@1 versus 43.3% for pointwise (+30.7pp), because the top-20 candidates are all topically plausible and must be compared against each other. The compact SR-Emb-0.6B × SR-Rank-0.6B pipeline reaches 74.0% average Hit@1 versus 68.0% for the 16B base pipeline at 5.8× lower latency and 15.8% less GPU memory. See [[wiki/03-false-negative-filtering-because-the-hard|False Negative Filtering, Cross-Encoder Reranking, and Key Ablations]].

### Q6. Do SkillRouter gains transfer to SkillBench-Supp and end-to-end agents, and at what serving cost?

> [!tip]- Answer
> On the 256-query SkillBench-Supp transfer check over a 77K pool, the frozen 1.2B pipeline reaches .641 Hit@1 (.746/.781/.809 Hit@3/5/10, .699 MRR@10), edging the 16B Qwen3 base (.637), while the 8B recipe reaches .730. Downstream over four coding agents it improves success by +1.78pp top-1 and +2.33pp top-10, recovering ~71–73% of the no-skill→gold uplift, with larger gains for stronger Claude Sonnet/Opus agents (+3.22pp) than glm-5/Kimi-K2.5 (+0.89pp). It serves at 495.8 ms median latency, 5.8× faster than the 16B pipeline, with top-1 and top-10 success similar (~27.6–27.8%). See [[wiki/04-encoder-reranker-hit-1-hit-3-hit-5-hit-10|Encoder Reranker Hit@1 Hit@3 Hit@5 Hit@10]].

### Q7. What do the Easy-pool audit and core-query definitions establish?

> [!tip]- Answer
> In the 78,361-skill Easy pool only 0.12% of descriptions are empty, but they are compressed: median 21 words versus 704-word median body (P90 1,991 words), with 59.22% under 25 words. Of 75 queries, 24 are single-skill and 51 multi-skill; Hit@1 and MRR@10 use the highest-ranked ground-truth skill, Recall@K is |Gq ∩ top-K|/|Gq|, and FC@10 equals 1 only when all ground-truth skills appear in the top 10. The core set spans 55 domains in 8 super-categories (none over 17%), 244 tags, difficulty 4/45/26, 1–7 GT skills per query (mean 2.75), and instruction length 36–586 words (median 169). See [[wiki/05-stephen-robertson-and-hugo-zaragoza-the|References fragment, metadata audit, and evaluation appendices (A–C start)]].

### Q8. What proves the body gap is functional signal, not length or description quality?

> [!tip]- Answer
> Length-controlled attention for SR-Rank-0.6B shows 7.3% name versus 3.0% token share overall with a 26.3% spike at Layer 19, while final-layer body attention (98.1%) exceeds its token share on 69 of 75 queries with r = 0.04 against absolute body length. Stratified by GT-description length, the nd→all-field Hit@1 gap stays large in every quartile, including +31.8pp in Q4 (>35 words). Oracle-ND (GPT-5.4-mini 40–60 word body-grounded GT-only descriptions) still leaves a 5.1–12.1pp pipeline and 7.0–11.3pp encoder all-field advantage on SkillBench-Supp. See [[wiki/06-the-three-skill-fields-t-ti-f|The Three Skill Fields: ∑t∈Ti,f]].

### Q9. How are the 37,979 synthetic training pairs and hard negatives constructed?

> [!tip]- Answer
> Queries are generated with GPT-4o-mini over 51 stratified categories (mean 160 words) using the Table 17 prompt, which forbids mentioning the skill name and demands a concrete scenario with specific inputs/outputs. Each query gets 10 mined negatives: 4 semantic, 3 lexical BM25, 2 same-category taxonomy, and 1 random different-category. Filtering removes 39,065 pairs (~10%), and reranker training uses 32,283 top-20 lists from trained SR-Emb-0.6B with binary labels and the same filter. See [[wiki/07-section-4-summarizes-the-37-979-synthetic|Section 4 Summarizes the 37,979 Synthetic (Query, Skill) Pairs]].

### Q10. What input caps, losses, and K setting define the SkillRouter recipe?

> [!tip]- Answer
> Encoder inputs truncate query/descriptions/bodies at 1,500/300/2,500 chars (2,048 tokens max) with InfoNCE τ = 0.05; reranker inputs use 500/2,000 chars (4,096 tokens max) with listwise cross-entropy τ = 1.0, both trained 1 epoch with AdamW on a single 96GB Hopper GPU. The operating point K = 20 matches or exceeds K = 10/50, while K = 50 hurts fine-tuned SR-Rank-0.6B by −2.0pp average. Serving on the real pool gives 19.8 ms p50 encoder-only versus 495.8 ms p50 full 1.2B pipeline. See [[wiki/07-section-4-summarizes-the-37-979-synthetic|Section 4 Summarizes the 37,979 Synthetic (Query, Skill) Pairs]].

### Q11. What do Recall@K, per-query decomposition, and the five retrieval cases show?

> [!tip]- Answer
> SR-Emb-0.6B reaches E-Hit@1 .667/E-R@20 .762 and H-Hit@1 .640/H-R@20 .745; the full pipeline reaches A-Hit@1 .740 versus .640 for the same-size base and .747 for SR-Emb-0.6B × SR-Rank-8B. Listwise beats pointwise .740 to .433 (encoder-only .653), and the reranker fixes 19 of 150 evaluations (12.7%) while degrading 6 (4.0%), a net +8.7pp with 33 misses (22.0%) mainly from recall failures or multi-hop inference. Cases show rescue inside top-20 (rank 13 simpo-code-reproduction, rank 11 config-format-converter), pointwise collapse to ~0.52 scores (openapi-doc-generator rank 1→18), and multi-hop failure (invoice-fraud-detection → pdf-table-extractor). See [[wiki/08-recall-k-0-65-0-60-0-55-0-50-top-20|Recall@K 0.65 0.60 0.55 0.50 top-20]].

### Q12. How do the three downstream mechanism cases qualify the average agent gains?

> [!tip]- Answer
> Cases are mechanism illustrations from the 3-trial natural-pool evaluation, not statistical proofs. Case A (dependency audit): baseline dependency-security scores 0/12 while SkillRouter trivy-offline-vulnerability-scanning scores 12/12; Case B (video indexer): baseline video-explorer scores 0/12 while SkillRouter speech-to-text scores 9/12. Case C (HVAC control, negative): baseline retrieves gold first-order-model-fitting and scores 8/12 while SkillRouter retrieves non-gold simulation-metrics and scores 4/12, recovering only 1 of 5 gold skills in top-10 versus 5 for the baseline. See [[wiki/09-these-cases-illustrate-how-routing-quality|These cases illustrate how routing quality]].

### Q13. What makes SkillBench-Supp credible, and which queries are harder?

> [!tip]- Answer
> Supp separates generation (Claude Sonnet queries, different prompts and source mix) from GPT-4o-mini training queries, filters leakage (skill-name substring, CLI command-name, length compliance with up to 3 regenerations), removes 114 functional overlaps via BM25 plus LLM judgment, isolates the 30 pool-selected GT skills from training, and diversifies 100 GT skills across OpenClaw (51), AgentSkillOS (19), and pool-selected (30) sources. Encoder-only SR-Emb-8B leads at H@1 .605 (Qwen3-Emb-8B .504, BM25 .066). Indirect queries (88) are consistently harder than Descriptive (168), with the largest gap on BM25 (.083 to .034). See [[wiki/10-several-design-choices-ensure-that-skillbench-su|Several design choices ensure that SkillBench-Supp is credible and unbiased]].

### Q14. Should a team serving a large overlapping skill catalog adopt the compact body-aware SkillRouter recipe?

> [!tip]- Answer
> Yes, when the catalog has heavy overlap and bodies carry functional signal: adopt the 1.2B retrieve-and-rerank stack with all-field inputs, three-layer false-negative filtering, listwise loss at K = 20, and offline pool embeddings, since it tops the 16B base on Hit@1 (74.0% vs 68.0%) at 5.8× lower latency and transfers to Supp and agent success. Do not rely on metadata-only routing, pointwise reranking, or larger shortlists by default, given 37–44pp body-removal drops, pointwise collapse (.433 vs .740), and flat top-1/top-10 agent success. Re-validate on the team's own tasks first, especially specialized multi-skill and multi-hop queries where the compact router still misses. See [[wiki/10-several-design-choices-ensure-that-skillbench-su|Several design choices ensure that SkillBench-Supp is credible and unbiased]].
