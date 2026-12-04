> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Section 4 Summarizes the 37,979 Synthetic (Query, Skill) Pairs
**In one sentence:** Section 4's 37,979 synthetic (query, skill) pairs are generated with a GPT-4o-mini prompt over 51 stratified categories, then paired with 10 mined negatives per query, three-layer false-negative filtering, and fixed encoder/reranker input caps, losses, and K=20 serving settings.
## Key points
- The dataset contains 37,979 synthetic (query, skill) training pairs drawn from 51 categories with stratified sampling, with generated queries averaging 160 words via GPT-4o-mini and the Table 17 prompt template.
- Query generation forbids mentioning the skill name `<name>` and requires a concrete scenario with specific inputs/outputs plus enough detail that the skill is clearly useful, outputting ONLY the task description.
- Hard-negative mining produces 10 negatives per query from four sources: 4 semantic, 3 lexical (BM25), 2 taxonomy, and 1 random.
- Three-layer false-negative filtering removes 39,065 pairs (~10% of mined negatives): 24,879 by name deduplication, 13,860 by body trigram Jaccard > 0.6, and 326 by embedding cosine > 0.92.
- Reranker training uses 32,283 training queries, each with top-20 candidates retrieved by trained SR-Emb-0.6B with binary relevance labels for listwise cross-entropy, with the same three-layer filter applied.
- Encoder and reranker inputs use fixed truncation and lengths (query 1,500 chars; skill desc 300 / body 2,500 chars, max 2,048 tokens for encoder; desc 500 / body 2,000 chars, max 4,096 tokens for reranker), InfoNCE with τ = 0.05 for SR-Emb-0.6B and listwise CE with τ = 1.0 for SR-Rank-0.6B, 1 epoch on a single 96GB HBM3 Hopper GPU with AdamW, weight decay 0.01, 5% warmup cosine schedule, BF16, and gradient checkpointing.
- The main benchmark operating point is K = 20: Table 19 shows K = 20 matches or exceeds K = 10/50, K = 50 hurts fine-tuned SR-Rank-0.6B by −2.0pp average, and serving on the real pool gives 19.8 ms p50 encoder-only vs 495.8 ms p50 full SR pipeline (1.2B).
---
## Query generation prompt (Table 17)
Table 17 shows the prompt template used with GPT-4o-mini. The LLM receives the skill's metadata and produces a realistic task description without mentioning the skill name.

Verbatim template:

System: `You are an experienced user of AI assistants. You write clear, realistic task requests that describe what you need to accomplish.`

User: `Given the following skill specification, write a realistic task description that someone would ask an AI assistant to help with. The task should naturally require the capabilities described in this skill.`

```
Skill name: <name>
Category: <category>
Description: <description>
Skill body: <body preview>
Requirements: (1) Describe a concrete scenario with specific inputs/outputs. (2) Include enough detail that the skill would be clearly useful. (3) Do NOT mention the skill name "<name>" anywhere in the task.
Output ONLY the task description.
```

## Hard negative mining (F.2)
Effective contrastive learning requires informative negatives that are challenging but not false positives. The chunk states a multi-source strategy producing 10 negatives per query from four complementary sources:

- Semantic negatives (4 per query): pre-compute embeddings for all skills with base Qwen3-Emb-0.6B, retrieve top-50 most similar by cosine similarity, sample 4 non-positive skills; described as the hardest negatives — semantically close but functionally distinct.
- Lexical negatives (3 per query): BM25 scoring over skill text (name + description + body) on the same top-50 candidate set, capturing term-overlap confounders semantic search may miss.
- Taxonomy negatives (2 per query): randomly sampled from the same category as the positive skill but with a different name, providing same-domain distractors.
- Random negatives (1 per query): uniformly sampled from a different category, serving as easy negatives for calibration.

## False negative filtering (F.3)
Mined negatives are post-processed with a three-layer filter, with per-layer removal counts:

1. Name deduplication: removing negatives sharing the same name as any ground-truth skill for the query — 24,879 pairs removed.
2. Body overlap: removing negatives whose body trigram Jaccard similarity > 0.6 with a ground-truth skill's body — 13,860 pairs removed.
3. Embedding similarity: removing negatives with cosine similarity > 0.92 to a ground-truth skill's embedding — 326 pairs removed.

In total, 39,065 false negative pairs are removed (approximately 10% of all mined negative pairs).

## Reranker training data (F.4)
For each of the 32,283 training queries, the top-20 candidates are retrieved using the trained SR-Emb-0.6B encoder. Each candidate list contains 20 skills with binary relevance labels (positive or negative), forming one training group for listwise cross-entropy optimization. The same three-layer false negative filtering is applied to the reranker training data.

## Model input templates and training details (G)
Bi-encoder (query side), following Qwen3-Emb's instruction-prefixed format:

```
Instruct: Given a task description, retrieve the most relevant skill document that would help an agent complete the task
Query: <query text>
```

Before tokenization, raw query text is truncated to 1,500 characters.

Bi-encoder (skill side), plain concatenated text without instruction prefix:

```
<name> | <description> | <body>
```

Before tokenization, description is truncated to 300 characters and body to 2,500 characters. During encoder training, each query / positive / negative input is tokenized with maximum length 2,048 tokens.

Cross-encoder reranker (flattened all-field format), following Qwen3-Rank input convention (Zhang et al., 2025):

```
<Instruct>: Given a task description, judge whether the skill document is relevant and useful for completing the task
<Query>: <query text>
<Document>: <name> | <description> | <body>
```

Before prompt construction, description is truncated to 500 characters and body to 2,000 characters. Tokenized reranker inputs use maximum length 4,096 tokens.

LLM-as-judge (GPT-4o-mini / GPT-5.4-mini): both operate in listwise mode, receiving the full top-K list at once and selecting the single most relevant skill.

System prompt (verbatim):

```
You are an expert at matching tasks to reusable skill definitions. Given a task query and a numbered list of candidate skills, identify the SINGLE most relevant skill that best solves the task.
Respond with ONLY the number (e.g. '3') of the best matching skill, nothing else.
```

User message: query text followed by numbered candidates, each formatted as:

```
[1] Name: <name>
Description: <description>
Body: <body>
[2] Name: ...
```

The selected skill is placed at rank 1; all others retain original encoder ordering. LLM-judge candidates use the same caps as the reranker: description 500 characters, body 2,000 characters.

Loss definitions:

- SR-Emb-0.6B uses in-batch InfoNCE, Eq. (1), with τ = 0.05 and sim(·,·) as cosine similarity over normalized embeddings.
- SR-Rank-0.6B uses listwise cross-entropy over top-K, Eq. (2), with reranker score f(q,s) and τ = 1.0 in training.
- Pointwise ablation only uses binary cross-entropy, Eq. (3).

Training hyperparameters: single NVIDIA GPU with 96GB HBM3 (Hopper); AdamW with weight decay 0.01, cosine LR schedule with 5% warmup, BF16 mixed precision, gradient checkpointing; both reported models use a 1-epoch configuration.

| Setting | SR-Emb-0.6B | SR-Rank-0.6B |
|---|---|---|
| Objective | In-batch InfoNCE (τ = 0.05) | Listwise CE (τ = 1.0) |
| Input / prompt | Query instruction prefix; skill = name \| description \| body | flattened all-field query-document prompt over top-20 candidates |
| Field caps | query 1500 chars; desc 300 chars; body 2500 chars | desc 500 chars; body 2000 chars |
| Max len | 2048 | 4096 |
| Epoch | 1 | 1 |
| Batch | 8 | 1 listwise group |
| GA | 4 | 16 |
| LR | 2×10−5 | 1×10−5 |

Table 18: Selected training hyperparameters for the reported SkillRouter models. Character caps are applied before tokenization.

## Top-K candidate ablation (H)
For the main benchmark operating point, K ∈ {10, 20, 50} candidates passed from encoder to reranker. Encoder = SR-Emb-0.6B.

| Reranker | Easy @10 | Easy @20 | Easy @50 | Hard @10 | Hard @20 | Hard @50 | Avg @20 |
|---|---|---|---|---|---|---|---|
| SR-Rank-0.6B (FT) | .747 | .760 | .733 | .720 | .720 | .707 | .740 |
| Qwen3-Rank-0.6B | .720 | .720 | .667 | .693 | .693 | .640 | .707 |
| Qwen3-Rank-8B | .693 | .720 | .707 | .680 | .707 | .707 | .714 |

Table 19: Hit@1 as a function of top-K candidates for reranking on the main benchmark. Across reported Easy/Hard comparisons, K = 20 consistently matches or exceeds the alternatives.

Figure 4 shows Recall@K candidate coverage for three retrievers, with star markers at K = 20 indicating end-to-end pipeline Hit@1. Taken together, Table 19 and Figure 4 motivate K = 20: K = 20 already captures most available candidate coverage; moving to K = 50 does not improve downstream Hit@1 and often hurts, particularly for fine-tuned SR-Rank-0.6B (−2.0pp average), whereas K = 10 leaves less reranking headroom.

## Serving efficiency (I)
Table 20 reports the GPU serving benchmark on the real pool, covering the online query path only (one encoder forward pass, approximate nearest-neighbor retrieval, and top-20 reranking when applicable), excluding one-time model loading, offline pool embedding, and index construction costs.

| System | p50 (ms) | p95 (ms) | QPS | GPU Mem (MiB) | GPU-sec / 1K |
|---|---|---|---|---|---|
| SR-Emb-0.6B | 19.8 | 20.8 | 50.5 | 9364 | 19.8 |
| SR pipeline (1.2B) | 495.8 | 871.4 | 1.83 | 18976 | 547.0 |
| Qwen3-Emb-8B | 60.4 | 81.3 | 18.7 | 22539 | 53.5 |
| Qwen3 pipeline (16B) | 2900.1 | 5676.5 | 0.32 | 22539 | 6189.9 |

Table 20: Real-pool GPU serving benchmark on 80 timed queries (274–5109 chars). Encoder-only rows are encoder-bound; pipeline rows are rerank-forward-bound. GPU-sec / 1K is a benchmark compute-footprint measure rather than a dollar-cost estimate.

**Covers:** synthetic data summary (37,979 instances); Appendices F–I: query generation prompt, hard-negative mining, false-negative filtering, reranker data, input templates/losses/hyperparameters, K ablation, serving efficiency
