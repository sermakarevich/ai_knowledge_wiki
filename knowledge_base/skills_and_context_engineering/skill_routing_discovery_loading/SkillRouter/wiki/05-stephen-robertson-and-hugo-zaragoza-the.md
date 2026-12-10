> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References fragment, metadata audit, and evaluation appendices (A–C start)
**In one sentence:** This chunk is a references fragment plus appendices reporting the 78,361-skill Easy-pool metadata audit, the 75-query core benchmark definitions and diversity profile, per-tier body-access results, and Hard-tier distractor generation.
## Key points
- The Easy-pool metadata audit covers 78,361 skills where only 0.12% of descriptions are empty, but descriptions are compressed: 18.66% under 10 words, 59.22% under 25 words, median 21 words versus 704-word median body and 1,991-word P90 body.
- Of the 75 core queries, 24 are single-skill (exactly one ground-truth skill) and 51 are multi-skill (two or more ground-truth skills required).
- For multi-skill queries with ground-truth set Gq, Hit@1 is whether any ground-truth skill is rank 1, MRR@10 uses the highest-ranked ground-truth skill's reciprocal rank, Recall@K is |Gq ∩ top-K|/|Gq|, and FC@10 equals 1 only when all ground-truth skills appear in the top 10.
- The 75-query core benchmark is the subset of 87 SkillsBench-derived tasks with at least one non-generic core skill (59 clean + 16 mixed tasks); the remaining 12 generic-only tasks with only pdf, docx, pptx, or xlsx auxiliary skills are excluded from tier-specific routing metrics.
- The 75 core queries span 55 application domains in 8 super-categories (no super-category over 17%), 244 unique topic tags, SkillsBench difficulty easy 4 / medium 45 / hard 26, GT skills per query 1–7 (mean 2.75), and instruction length 36–586 words (median 169).
- Among the 51 multi-skill queries, 43% are complementary/pipeline (sequential stages), 25% substitute/overlap (similar functions), and 32% mixed; pipeline queries stress recall while substitute queries stress precision.
- The body-access study (Table 11) shows all-field input far exceeds name+description (nd) input, e.g. Qwen3-Emb-8B nd Easy Hit@1 .307 / Hard .200 versus all-field .653 / .627, and Qwen3 8B×8B pipeline nd .293 / .187 versus all-field .680 / .680.
- The Hard tier adds 780 LLM-generated distractor skills (3–5 per ground-truth skill via GPT-4o-mini using same-domain-different-problem, same-tech-different-use, and over-generalized strategies), and the 80K pool is deduplicated by skill ID only with same-name overlaps retained to preserve near-duplicate confusion.
---
## References fragment
**Covers:** pp. 12–13 reference list tail

Cited works visible in this fragment include:

- "Stephen Robertson and Hugo Zaragoza. The probabilistic relevance framework: Bm25 and beyond. Foundations and Trends in Information Retrieval, 3(4):333–389, 2009."
- "Timo Schick, Jane Dwivedi-Yu, Roberto Dessı̀, Roberta Raileanu, Maria Lomeli, Eric Hambro, Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom. Toolformer: Language models can teach themselves to use tools. In Advances in Neural Information Processing Systems, volume 36, 2023."
- "Yongliang Shen, Kaitao Song, Xu Tan, Dongsheng Li, Weiming Lu, and Yueting Zhuang. Hugginggpt: Solving ai tasks with chatgpt and its friends in hugging face. Advances in Neural Information Processing Systems, 2023."
- "Zhengliang Shi, Yuhan Wang, Lingyong Yan, Pengjie Ren, Shuaiqiang Wang, Dawei Yin, and Zhaochun Ren. Retrieval models aren't tool-savvy: Benchmarking tool retrieval for large language models. In Findings of the Association for Computational Linguistics: ACL 2025, pp. 24497–24524."
- "Weiwei Sun, Lingyong Yan, Xinyu Ma, Shuaiqiang Wang, Pengjie Ren, Zhumin Chen, Dawei Yin, and Zhaochun Ren. Is chatgpt good at search? investigating large language models as re-ranking agents. arXiv preprint arXiv:2304.09542, 2023."
- "Liang Wang, Nan Yang, Xiaolong Huang, Binxing Jiao, Linjun Yang, Daxin Jiang, Rangan Majumder, and Furu Wei. Text embeddings by weakly-supervised contrastive pre-training. arXiv preprint arXiv:2212.03533, 2022."
- "Lee Xiong, Chenyan Xiong, Ye Li, Kwok-Fung Tang, Jialin Liu, Paul Bennett, Junaid Ahmed, and Arnold Overwijk. Approximate nearest neighbor negative contrastive learning for dense text retrieval. In Proceedings of ICLR, 2021."
- "Lifan Yuan, Yangyi Chen, Xingyao Wang, Yi R. Fung, Hao Peng, and Heng Ji. Craft: Customizing llms by creating and retrieving from specialized toolsets. In Proceedings of ICLR, 2024."
- "Yanzhao Zhang et al. Qwen3 embedding: Advancing text embedding and reranking through foundation models. arXiv preprint arXiv:2506.05176, 2025."
- "Yuanhang Zheng et al. Toolrerank: Adaptive and hierarchy-aware reranking for tool retrieval. In Proceedings of LREC-COLING, pp. 16263–16273, 2024."

## Metadata audit — Table 9
**Covers:** Appendix text + Table 9, 78,361-skill Easy pool

| Statistic | Value |
|---|---|
| Descriptions empty | 0.12% |
| Descriptions < 10 words | 18.66% |
| Descriptions < 25 words | 59.22% |
| Median description length | 21 words |
| Median body length | 704 words |
| P90 body length | 1,991 words |

> "Table 9: Metadata audit for the 78,361-skill Easy pool. Descriptions are usually present, but they are far more compressed than bodies."

> "In the Easy pool, descriptions are almost always present (only 0.12% empty), but they are much shorter than full skill bodies: the median description length is 21 words, versus 704 words for the body."

## Appendix A — Evaluation details
**Covers:** Appendix A, single/multi-skill split, metrics, selection protocol, diversity, Table 10, Table 11

Single- vs. multi-skill queries:

> "Of the 75 core queries, 24 are single-skill queries (exactly one ground-truth skill) and 51 are multi-skill queries (two or more ground-truth skills required to complete the task)."

Metric computation:

> "For queries with multiple ground-truth skills Gq = { g1 , . . . , gm }, we define Hit@1 as the indicator of whether any ground-truth skill appears at rank 1. MRR@10 uses the highest-ranked ground-truth skill's reciprocal rank. Recall@K measures the fraction of ground-truth skills that appear in the top-K results: R@K = |Gq ∩ top-K |/|Gq |. FC@10 (Full Coverage at 10) is the strictest metric: it equals 1 only when all ground-truth skills for a query appear in the top 10."

Core-query selection:

> "The underlying relevance file contains 87 SkillsBench-derived tasks. We define the reported 75-query core benchmark as the subset with at least one non-generic core skill (core gt ids non-empty), which yields 59 clean tasks and 16 mixed tasks. The remaining 12 tasks are generic only: their labels contain only auxiliary file-type skills such as pdf, docx, pptx, or xlsx, so they are excluded from tier-specific routing metrics."

Query diversity (Table 10):

| Dimension | Value |
|---|---|
| Application domains | 55 (8 super-categories) |
| Unique topic tags | 244 |
| SkillsBench task difficulty | easy 4 / medium 45 / hard 26 |
| Single / multi-skill | 24 / 51 |
| GT skills per query | 1–7 (mean 2.75) |
| Multi-skill types | pipeline 43% / substitute 25% / mixed 32% |
| Instruction length | 36–586 words (median 169) |

> "Table 10: Diversity profile of the 75 core benchmark queries."

Supporting text: "The queries span 55 application domains, which we group into eight super-categories for readability; the distribution is relatively balanced, with no single super-category exceeding 17% of queries." "Within these domains, 244 unique topic tags cover areas from seismology and quantum simulation to BGP routing and video dubbing." "The SkillsBench source-task difficulty distribution is intentionally skewed toward non-trivial tasks (medium 60%, hard 35%, easy 5%); this annotation is distinct from the Easy/Hard candidate-pool tiers used in our routing evaluation."

Body-access study (Table 11, Hit@1 on same pool and 75 core queries):

| Stage | Model | Input | Easy Hit@1 | Hard Hit@1 | Avg Hit@1 |
|---|---|---|---|---|---|
| Encoder | Qwen3-Emb-0.6B | nd | .227 | .147 | .187 |
| Encoder | Qwen3-Emb-0.6B | all-field | .587 | .533 | .560 |
| Encoder | Qwen3-Emb-8B | nd | .307 | .200 | .253 |
| Encoder | Qwen3-Emb-8B | all-field | .653 | .627 | .640 |
| Pipeline | Qwen3 0.6B × 0.6B | nd | .360 | .173 | .267 |
| Pipeline | Qwen3 0.6B × 0.6B | all-field | .653 | .627 | .640 |
| Pipeline | Qwen3 8B × 8B | nd | .293 | .187 | .240 |
| Pipeline | Qwen3 8B × 8B | all-field | .680 | .680 | .680 |

> "Table 11: Detailed nd/all-field Hit@1 on the same benchmark pool and 75 core queries used in the main text."

## Appendix B — Benchmark data (Hard tier and dedup)
**Covers:** Appendix B, distractor generation + Table 12 + dedup

> "The Hard tier augments the Easy pool with 780 LLM-generated distractor skills. For each ground-truth skill, we prompt GPT-4o-mini to generate 3–5 plausible-but-incorrect skills using three distractor strategies: same-domain-different-problem (same technical domain but solves a different task), same-tech-different-use (same technology stack but different application), and over-generalized (broader version that lacks the specific capability needed)."

> "We use these distractors as a targeted robustness stress test for function-level confusion, not as an estimate of their exact prevalence in natural repositories."

> "The 80K pool is deduplicated by skill ID only. Exact duplicate IDs are removed as data-cleaning artifacts, but same-name overlaps with ground-truth skills are intentionally retained to preserve realistic near-duplicate confusion rather than construct an artificially conflict-free catalog."

Distractor prompt (Table 12, truncated in chunk):

> "System: You are a skill document writer for a coding agent platform. You produce SKILL.md-style documents that are plausible but address a DIFFERENT problem than the reference skill. Each distractor must look like a real, useful skill document but must NOT solve the same task as the reference."
> "User: I have a ground-truth skill used for the task(s): <task ids> Reference skill (name: <skill name>, category: <category>): <body truncated> Generate <num distractors> HARD distractor skills."
> "Use these distractor strategies (one per distractor): same-domain-diff-problem, same-tech-diff-use, over-generalized"
> "For EACH distractor, output a JSON object with fields: distractor type, name, description, body (400–1200 words)."

> "Table 12: Distractor skill generation prompt for the Hard evaluation tier."

## Appendix C — Detailed attention analysis (start, truncated)
**Covers:** Appendix C opening, computation setup (cut off mid-sentence in chunk)

> "Table 13 summarizes the raw per-layer attention distribution for SR-Rank-0.6B. Because raw attention mass is length-confounded, Table 14 compares the same traces against field token-share baselines."

> "Exact computation. For each analyzed query–skill pair i, we tokenize the flattened reranker input and identify the token spans Ti, f of the three skill fields f ∈ {name, desc, body} in the model input. Let pi denote the last input position, whose hidden state is used to predict the next token and thus the yes/no decision. At each layer ℓ, we average attention from pi over heads and sum the resulting mass over the tokens in each field."

Note: the chunk ends mid-sentence after "We then normalize within" on p. 15; Tables 13–14 and Figure 3 values are not present in this chunk.

**Covers:** references pp. 12–13 fragment + Appendices A–C start (Tables 9–12; pp. 13–15 in chunk)
