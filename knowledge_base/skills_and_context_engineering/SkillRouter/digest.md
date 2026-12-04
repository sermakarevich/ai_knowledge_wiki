> [[index|Wiki]] | [[summary|Summary]]
# SkillRouter: Skill Routing for LLM Agents at Scale — Digest

## 1. [[wiki/01-skillrouter-skill-routing-for-llm-agents|SkillRouter: Skill Routing for LLM Agents]]
**In one sentence:** On a SkillsBench-derived benchmark with ~80K overlapping skills, hiding skill implementation bodies drops routing accuracy by 37–44 percentage points, motivating SkillRouter, a compact 1.2B body-aware retrieve-and-rerank pipeline that reaches 74.0% Hit@1 at 13× fewer parameters and 5.8× faster serving than the strongest base pipeline.
- Reusable skills package task-specific procedures, tool affordances, and execution guidance into modular blocks, but exposing all tens of thousands of skills at inference time is infeasible, creating a skill-routing problem.
- The setting has a hidden-body asymmetry: the router can inspect all skill fields (name, description, body) while the downstream agent initially sees only name and description, and a wrong shortlist leaves planning/execution little chance to recover.
- On the ~80K-skill benchmark with 75 expert-verified queries, hiding the skill body causes a 37–44 percentage point drop in routing accuracy across representative dense and reranking baselines.
- The missing signal is body-resident, not length: body-distilled descriptions remain 7–21 points below direct all-field routing, and a metadata-only encoder trained with the same data remains 14.0 points below its all-field counterpart.
- SkillRouter is a compact 1.2B body-aware retrieve-and-rerank pipeline (0.6B encoder + 0.6B reranker) achieving 74.0% Hit@1 and 70.4% R@10 versus 68.0% Hit@1 for the strongest 16B base pipeline.
- Ranking gains generalize to SkillBench-Supp (256 LLM-generated queries from three skill sources), and in an end-to-end study across four coding agents routing gains transfer to task success, with larger gains for more capable agents.
- A scaled 8B encoder + 8B reranker (16B total) configuration reaches 76.0%, and the 1.2B pipeline serves queries at sub-second median latency on a real-pool GPU benchmark.

## 2. [[wiki/02-benchmark-construction-we-build-the-benchmark|Benchmark Construction: We Build the Benchmark]]
**In one sentence:** The benchmark is built from SkillsBench expert-curated mappings by filtering 87 tasks to 75 core queries (24 single-skill, 51 multi-skill) evaluated against an ~80K-skill pool with Easy (78,361) and Hard (79,141, adding 780 LLM-generated distractors) tiers whose results are averaged.
- The benchmark is built from SkillsBench (Li et al., 2026b), which provides expert-curated task–skill mappings rather than weakly inferred labels.
- Starting from 87 SkillsBench tasks, 12 generic-only cases whose labels contain only file-type skills (e.g., pdf or xlsx) are excluded, retaining 75 core queries: 24 single-skill and 51 multi-skill.
- Evaluation uses an ~80K-skill pool assembled from SkillsBench skills plus a large open-source skill collection spanning 51 categories, drawn from Claude Skill Registry Core (Majiayu000, 2026).
- Two robustness tiers are reported: Easy with 78,361 candidate skills, and Hard with 79,141 candidates after adding 780 LLM-generated distractor skills that are topically related but functionally distinct.
- All main results average Easy and Hard; the Hard additions are a controlled stress test rather than an estimate of synthetic-skill prevalence.
- The 780 Hard distractors are generated with three strategies: same domain but different problem, same technology but different use, and an over-generalized capability.
- The 75 core queries span 55 application domains across eight super-categories, with no single super-category exceeding 17%, targeting large registries with heavy overlap common in community ecosystems and internal tool catalogs.

## 3. [[wiki/03-false-negative-filtering-because-the-hard|False Negative Filtering, Cross-Encoder Reranking, and Key Ablations]]
**In one sentence:** Hard negatives mined from an overlapping skill pool contain functional duplicates that must be removed by a three-layer false-negative filter (+4.0pp Hit@1), and combined with listwise cross-encoder reranking (+30.7pp over pointwise) this lets the tuned compact 1.2B pipeline reach 74.0% Hit@1, beating the 16B base pipeline.
- Hard negatives mined from a pool where the same capability is independently implemented under different names inevitably include functionally equivalent skills, so treating them as negatives corrupts the contrastive signal.
- A three-layer filter — name deduplication, body-text trigram Jaccard > 0.6, and embedding similarity > 0.92 — removes ~10% of mined negatives and contributes +4.0pp Hit@1 (+3.1pp MRR@10) to the encoder.
- The reranker is a fine-tuned Qwen3-Rank-0.6B scoring each query–skill pair on flattened all-field text, trained on 32,283 candidate lists of 20 skills with binary labels retrieved by SR-Emb-0.6B, with the same false-negative filtering applied.
- Listwise cross-entropy (not pointwise classification) is essential for reranking because the top-20 candidates are all topically plausible: listwise reaches 74.0% Hit@1 vs 43.3% pointwise, a +30.7pp gap.
- Inference pre-embeds skills offline so a live query needs one encoder forward pass plus ANN search plus reranking of 20 candidates; K=20 was selected by sweep over {10, 20, 50}.
- SR-Emb-0.6B reaches 65.3% average Hit@1 (+9.3pp over Qwen3-Emb-0.6B base) and 75.4% R@20, edging past Qwen3-Emb-8B (64.0% Hit@1, 72.6% R@20) despite a 13× parameter gap.
- The primary 1.2B pipeline (SR-Emb-0.6B × SR-Rank-0.6B) reaches 74.0% average Hit@1 vs 68.0% for the 16B base pipeline, with +8.0pp Easy / +4.0pp Hard gains, 5.8× lower latency and 15.8% less GPU memory; the 8B-component scaling variant reaches 76.0%.

## 4. [[wiki/04-encoder-reranker-hit-1-hit-3-hit-5-hit-10|Encoder Reranker Hit@1 Hit@3 Hit@5 Hit@10]]
**In one sentence:** The compact 1.2B SkillRouter pipeline reaches .641 Hit@1 on the 256-query SkillBench-Supp transfer check (edging the 16B Qwen3 base at .637), the 8B recipe reaches .730 Hit@1, and routing gains transfer to +1.78pp/+2.33pp agent success at 5.8× lower latency.
- SkillBench-Supp is a 256 single-label query transfer check over a 77K-skill pool with 100 GT skills, built with Claude Sonnet queries and 30 pool-selected GT skills held out from training.
- The compact 1.2B pipeline (SR-Emb-0.6B × SR-Rank-0.6B) reaches .641 Hit@1, .746 Hit@3, .781 Hit@5, .809 Hit@10, .840 Hit@20, and .699 MRR@10, edging the 16B Qwen3 base pipeline (.637 Hit@1) without re-tuning.
- The 8B SkillRouter recipe (SR-Emb-8B × SR-Rank-8B) reaches .730 Hit@1, .828 Hit@3, .859 Hit@5, .895 Hit@10, .910 Hit@20, and .784 MRR@10.
- Downstream, SkillRouter improves average agent task success by +1.78pp (top-1) and +2.33pp (top-10), recovering ~71–73% of the no-skill→gold-skill uplift versus 59–61% for the base router.
- Top-1 and top-10 yield similar overall success (~27.6–27.8%), suggesting diminishing returns from expanding the shortlist beyond a quality threshold.
- The benefit is larger for stronger agents (Claude Sonnet/Opus 4.6: +3.22pp average) than for glm-5 and Kimi-K2.5 (+0.89pp).
- The 1.2B pipeline serves at 495.8 ms median latency — 5.8× faster than the 16B base pipeline while using 15.8% less GPU memory.

## 5. [[wiki/05-stephen-robertson-and-hugo-zaragoza-the|References fragment, metadata audit, and evaluation appendices (A–C start)]]
**In one sentence:** This chunk is a references fragment plus appendices reporting the 78,361-skill Easy-pool metadata audit, the 75-query core benchmark definitions and diversity profile, per-tier body-access results, and Hard-tier distractor generation.
- The Easy-pool metadata audit covers 78,361 skills where only 0.12% of descriptions are empty, but descriptions are compressed: 18.66% under 10 words, 59.22% under 25 words, median 21 words versus 704-word median body and 1,991-word P90 body.
- Of the 75 core queries, 24 are single-skill (exactly one ground-truth skill) and 51 are multi-skill (two or more ground-truth skills required).
- For multi-skill queries with ground-truth set Gq, Hit@1 is whether any ground-truth skill is rank 1, MRR@10 uses the highest-ranked ground-truth skill's reciprocal rank, Recall@K is |Gq ∩ top-K|/|Gq|, and FC@10 equals 1 only when all ground-truth skills appear in the top 10.
- The 75-query core benchmark is the subset of 87 SkillsBench-derived tasks with at least one non-generic core skill (59 clean + 16 mixed tasks); the remaining 12 generic-only tasks with only pdf, docx, pptx, or xlsx auxiliary skills are excluded from tier-specific routing metrics.
- The 75 core queries span 55 application domains in 8 super-categories (no super-category over 17%), 244 unique topic tags, SkillsBench difficulty easy 4 / medium 45 / hard 26, GT skills per query 1–7 (mean 2.75), and instruction length 36–586 words (median 169).
- Among the 51 multi-skill queries, 43% are complementary/pipeline (sequential stages), 25% substitute/overlap (similar functions), and 32% mixed; pipeline queries stress recall while substitute queries stress precision.
- The body-access study (Table 11) shows all-field input far exceeds name+description (nd) input, e.g. Qwen3-Emb-8B nd Easy Hit@1 .307 / Hard .200 versus all-field .653 / .627, and Qwen3 8B×8B pipeline nd .293 / .187 versus all-field .680 / .680.
- The Hard tier adds 780 LLM-generated distractor skills (3–5 per ground-truth skill via GPT-4o-mini using same-domain-different-problem, same-tech-different-use, and over-generalized strategies), and the 80K pool is deduplicated by skill ID only with same-name overlaps retained to preserve near-duplicate confusion.

## 6. [[wiki/06-the-three-skill-fields-t-ti-f|The Three Skill Fields: ∑t∈Ti,f]]
**In one sentence:** Field-level attention shares are compared against token-share length baselines to show the name-field spike is not a length effect, description-length stratification and an Oracle-ND control both still leave a large all-field routing gap, and the appendix then starts training-data construction details.
- Field attention share is defined as mean attention over tokens in field f normalized across fields, with the length baseline as the field's token share.
- For SR-Rank-0.6B on 75 queries, overall attention is 7.3% name vs 3.0% token share, 1.0% desc vs 0.5% share, and 91.7% body vs 96.5% share.
- The name field spikes to 26.3% at Layer 19 versus its 3.0% token share, while the final Layer 27 returns to 1.5% name, 0.4% desc, 98.1% body.
- Final-layer body attention exceeds its token share on 69 of 75 queries and is uncorrelated with absolute body length (r = 0.04).
- Stratified by GT-description length for Qwen3-Emb-8B on the ~80K pool, the nd→all-field Hit@1 gap stays large in every quartile, including +31.8pp in Q4 (>35 words) and +50.0pp in Q2.
- Oracle-ND replaces only the GT skill's description with a GPT-5.4-mini 40–60 word body-grounded description, and on SkillBench-Supp all-field routing still keeps a 5.1–12.1pp pipeline and 7.0–11.3pp encoder advantage.
- For the separately nd-fine-tuned encoder, replacing raw nd with Oracle-ND changes Hit@1 from 51.3% to 32.0%, with no corresponding all-field value and no direct comparability to pipeline rows.

## 7. [[wiki/07-section-4-summarizes-the-37-979-synthetic|Section 4 Summarizes the 37,979 Synthetic (Query, Skill) Pairs]]
**In one sentence:** Section 4's 37,979 synthetic (query, skill) pairs are generated with a GPT-4o-mini prompt over 51 stratified categories, then paired with 10 mined negatives per query, three-layer false-negative filtering, and fixed encoder/reranker input caps, losses, and K=20 serving settings.
- The dataset contains 37,979 synthetic (query, skill) training pairs drawn from 51 categories with stratified sampling, with generated queries averaging 160 words via GPT-4o-mini and the Table 17 prompt template.
- Query generation forbids mentioning the skill name `<name>` and requires a concrete scenario with specific inputs/outputs plus enough detail that the skill is clearly useful, outputting ONLY the task description.
- Hard-negative mining produces 10 negatives per query from four sources: 4 semantic, 3 lexical (BM25), 2 taxonomy, and 1 random.
- Three-layer false-negative filtering removes 39,065 pairs (~10% of mined negatives): 24,879 by name deduplication, 13,860 by body trigram Jaccard > 0.6, and 326 by embedding cosine > 0.92.
- Reranker training uses 32,283 training queries, each with top-20 candidates retrieved by trained SR-Emb-0.6B with binary relevance labels for listwise cross-entropy, with the same three-layer filter applied.
- Encoder and reranker inputs use fixed truncation and lengths (query 1,500 chars; skill desc 300 / body 2,500 chars, max 2,048 tokens for encoder; desc 500 / body 2,000 chars, max 4,096 tokens for reranker), InfoNCE with τ = 0.05 for SR-Emb-0.6B and listwise CE with τ = 1.0 for SR-Rank-0.6B, 1 epoch on a single 96GB HBM3 Hopper GPU with AdamW, weight decay 0.01, 5% warmup cosine schedule, BF16, and gradient checkpointing.
- The main benchmark operating point is K = 20: Table 19 shows K = 20 matches or exceeds K = 10/50, K = 50 hurts fine-tuned SR-Rank-0.6B by −2.0pp average, and serving on the real pool gives 19.8 ms p50 encoder-only vs 495.8 ms p50 full SR pipeline (1.2B).

## 8. [[wiki/08-recall-k-0-65-0-60-0-55-0-50-top-20|Recall@K 0.65 0.60 0.55 0.50 top-20]]
**In one sentence:** Recall@K curves with a top-20 operating point anchor the SkillRouter evaluation, where SR-Emb/SR-Rank tables, loss ablations, per-query diagnostics, and five case studies quantify encoder coverage, reranker rescue versus degradation, and remaining multi-hop failures.
- Figure 4 plots Recall@K candidate coverage for three encoder retrievers on Easy and Hard, with a star marker at K=20 showing the primary SR-Emb-0.6B × SR-Rank-0.6B pipeline's end-to-end Hit@1 only as a reference against Recall@K curves.
- On the 80K skill pool (Table 21, all-field skill input), SR-Emb-0.6B reaches E-Hit@1 .667 / E-R@20 .762 and H-Hit@1 .640 / H-R@20 .745, while SR-Emb-8B reaches E-Hit@1 .693 / E-R@20 .785 and H-Hit@1 .667 / H-R@20 .769.
- In top-20 encoder×reranker results (Table 22), SR-Emb-0.6B × SR-Rank-0.6B reaches E-Hit@1 .760 / H-Hit@1 .720 / A-Hit@1 .740, versus Qwen3-Emb-0.6B × Qwen3-Rank-0.6B at .653 / .627 / .640 and SR-Emb-0.6B × SR-Rank-8B at .787 / .707 / .747.
- Reranker input format dominates LLM-judge results: Qwen3-Emb-8B + GPT-4o-mini with nd (no body) input gives A-Hit@1 .240, while the same pair with all-field input gives A-Hit@1 .647.
- Listwise (LW) versus pointwise (PW) reranker loss on SR-Emb-0.6B top-20 (Table 23) gives A-Hit@1 .740 / A-MRR@10 .791 / FC@10 .520 for LW, versus .433 / .578 / .320 for PW, with encoder-only at .653 / .723 / .480.
- Per-query decomposition over 150 Easy+Hard evaluations (Table 24) shows the reranker fixes 19 cases (12.7%) retrieved into the top-20 window while degrading only 6 cases (4.0%), for a net +8.7pp Hit@1 from 65.3% to 74.0%, with 33 misses (22.0%) remaining mainly from recall failures or multi-hop prerequisite inference.
- Case studies show reranker rescues when GT is inside top-20 (e.g., rank 13 simpo-code-reproduction, rank 11 config-format-converter), encoder advantage via fine-tuned mappings (GitHub Actions rank 1 vs. 8), pointwise collapse to ~0.52 scores on homogeneous pools (openapi-doc-generator rank 1→18), and system limitation on multi-hop chains (invoice-fraud-detection → pdf-table-extractor).

## 9. [[wiki/09-these-cases-illustrate-how-routing-quality|These cases illustrate how routing quality]]
**In one sentence:** Three mechanism illustrations drawn from the 3-trial evaluation show routing quality determines end-to-end agent execution, with SkillRouter flipping complete failures to successes in two positive cases but losing to the larger baseline in one specialized multi-skill domain.
- Cases are mechanism illustrations from the 3-trial evaluation, not statistical proofs, of how routing quality affects end-to-end agent execution.
- Case A (software-dependency-audit): baseline top-1 retrieves `dependency-security` and scores 0/12 across all four agents, while SKILLROUTER top-1 retrieves `trivy-offline-vulnerability-scanning` and scores 12/12.
- Case A gold skills are `cvss-score-extraction`, `trivy-offline-vulnerability-scanning`, and `vulnerability-csv-reporting` for the query auditing dependencies, extracting CVSS scores, and producing a CSV report.
- Case B (video-tutorial-indexer): Qwen3-Emb-0.6B and Qwen3-Emb-8B rank gold skill `speech-to-text` at positions 25 and 6 while SR-Emb-0.6B ranks it first; baseline top-1 (`video-explorer`) scores 0/12 vs SKILLROUTER top-1 (`speech-to-text`) scoring 9/12 (glm-5 3/3, Kimi-K2.5 2/3, Opus 3/3, Sonnet 1/3).
- Case C (hvac-control, negative): baseline top-1 retrieves gold skill `first-order-model-fitting` and scores 8/12 while SKILLROUTER top-1 retrieves non-gold `simulation-metrics` and scores 4/12; in top-10 the baseline recovers all 5 gold skills vs SKILLROUTER recovering only 1.
- Table 25 reports direct end-to-end agent success rates (%) by model and skill condition with 3 trials per task using the natural (non-synthetic, no Hard-tier distractors) pool, including Gold-skills oracle, No-skills, and Retrieved-skills at Top-1/10 for Qwen3-Pipeline-16B vs SkillRouter-1.2B.
- Supplementary SkillBench-Supp appendix details in this chunk cover GT skill sources (51 OpenClaw + 19 AgentSkillOS + 30 pool-selected), 77,537-skill pool after removing 114 equivalent pairs, and 256 generated queries (168 descriptive + 88 indirect).

## 10. [[wiki/10-several-design-choices-ensure-that-skillbench-su|Several design choices ensure that SkillBench-Supp is credible and unbiased]]
**In one sentence:** SkillBench-Supp is made a credible, unbiased evaluation by separating its generation methodology from training, filtering leakage, removing functional overlaps, isolating GT skills, and diversifying GT sources, with full encoder-only and difficulty-breakdown results confirming that Indirect queries are harder and SR-Emb/SR-Rank systems lead.
- Evaluation queries are generated by Claude Sonnet (claude-sonnet-4-6), while SKILLROUTER training queries are generated by GPT-4o-mini with a different prompt design and skill sampling strategy.
- This separation prevents overlap between evaluation queries and training data in model, prompt template, and source distribution.
- Automated leakage filtering checks each query for skill-name substring match, CLI command-name match against the skill body, and length compliance with the target difficulty level, with non-conforming queries regenerated up to 3 times before being discarded.
- Functional-overlap removal identifies and removes 114 functionally equivalent pool entries via BM25 + LLM-based equivalence judgment, preventing false-negative contamination.
- The 30 pool-selected GT skills are explicitly excluded from the training GT skill set, so the supplementary benchmark does not reuse training positive skills from the base pool.
- The 100 GT skills span three independent sources (official repository, existing benchmark, and pool selection) across 25+ application domains, reducing systematic bias toward any skill type or domain.
- On 256 single-label queries over the 77K pool, SR-Emb-8B leads encoder-only results (H@1 .605, MRR@10 .675) ahead of Qwen3-Emb-8B (.504 / .575) and BM25 (.066 / .088).
- Indirect queries (88) are consistently harder than Descriptive queries (168) across all systems, with the largest gap on BM25 (H@1 drops from .083 to .034).

## The argument in five moves
1. Large skill registries with heavy overlap make routing the bottleneck: hiding bodies drops accuracy 37–44pp and a wrong shortlist leaves agents little chance to recover.
2. The benchmark isolates this failure with 75 expert-verified queries over ~80K skills in Easy/Hard tiers plus a leakage-controlled 256-query Supp transfer set.
3. Controls prove the gap is body-resident function, not length or description quality: attention, stratification, and Oracle-ND diagnostics all leave a large all-field advantage.
4. SkillRouter answers with a compact 1.2B body-aware retrieve-and-rerank recipe — synthetic training, three-layer false-negative filtering, and listwise reranking at K=20 — reaching 74.0% Hit@1 past the 16B base.
5. Gains transfer beyond retrieval: Supp leadership without retuning, +1.78/+2.33pp agent success recovering ~71–73% of oracle uplift, and 5.8× faster serving, with remaining misses concentrated in multi-hop and specialized multi-skill cases.
