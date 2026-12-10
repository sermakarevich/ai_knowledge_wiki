> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Needle-Question Similarity, Distractors and Needle-Haystack Similarity

**In one sentence:** Evaluating models across their full context windows, Chroma finds that performance on a needle-in-a-haystack task falls faster with length when the needle is less similar to the question, when distractors are present (unevenly, and with different hallucination habits per model family), and that needle-haystack similarity affects results unevenly.

## Key points
- Each model is run across its maximum context window at temperature=0 (except o3, where it is incompatible, and Qwen "thinking mode", where it is discouraged). Qwen is extended from 32,768 to 131,072 tokens with YaRN. Outputs are graded by an aligned GPT-4.1 judge.
- Refusals were rare: 69 of 194,480 LLM calls (0.035%), e.g. Claude Opus 4 sometimes returns empty output with stop_reason="refusal".
- Lower needle-question similarity makes performance degrade faster as input grows. Needle similarities range 0.445-0.775 (PG essays) and 0.521-0.829 (arXiv), each with <0.1 standard deviation across five embedding models.
- The drop is caused by input length, not by a hard needle-question pair: the pair is held fixed and only irrelevant content varies. Needle position (11 positions tested) made no notable difference.
- Even a single distractor lowers performance versus the needle-only baseline, and four distractors compound it. Distractors are non-uniform: distractor 3 hurts most, and distractors 2 and 3 appear most often in hallucinated answers.
- Claude models hallucinate least and tend to abstain ("no answer can be found"), especially Sonnet 4 and Opus 4. GPT models hallucinate most, giving confident but wrong answers.
- Needle-haystack similarity has a non-uniform effect: in the PG haystack, arXiv needles (less blended) do significantly better than PG needles; in the arXiv haystack the difference is minimal. Two topics are not enough for a general conclusion.

---

## Evaluation setup
- Temperature=0 unless incompatible (o3) or discouraged (Qwen "thinking mode").
- Qwen: YaRN [13] extends 32,768 to 131,072 tokens.
- Models are included in both standard and "thinking mode" where applicable.
- Judge: aligned GPT-4.1 (method in the appendix).
- Refusals: 69 / 194,480 calls = 0.035%. Example: Claude Opus 4 empty output with stop_reason="refusal".

## Needle-Question Similarity
Real tasks are ambiguous: users rarely give exact keywords for a large corpus, so the model must infer relevance. Similarity is the cosine similarity of needle and question embeddings. As it decreases, performance degrades more with input length.

### Experiment
Haystacks: Paul Graham essays (as in the original NIAH) and arXiv papers. Theme discovery by clustering:
1. Chunk documents into 1-3 sentence chunks.
2. Embed with text-embedding-3-large.
3. UMAP [14]: n_neighbors=30, min_dist=0.05, n_components=50, random_state=42.
4. HDBSCAN [15]: min_cluster_size=10, min_samples=15.
5. Take 20 representative chunks per largest cluster via maximal marginal relevance (MMR).
6. Manually examine clusters for theme and style.

Themes: writing advice (anecdotal) for PG essays; information retrieval, specifically re-ranking, for arXiv.

| Haystack | Question |
|---|---|
| PG essays | "What was the best writing advice I got from my college classmate?" |
| arXiv | "Which low-latency reranker is preferred for scientific domains?" |

Checking that the answer is absent: store haystack chunk embeddings in a vector database, query top-10 with the question embedding, and manually verify none answers it. This ensures wrong answers are due to hallucination, not alternative answers.

Needles: 8 per question, written manually (avoids data contamination), each in the writing/retrieval cluster with >0.9 probability so they topically blend in. Ambiguity is measured by embedding cosine similarity, repeated over five models (text-embedding-3-small, text-embedding-3-large, jina-embeddings-v3, voyage-3-large, all-MiniLM-L6-v2).

| Topic | Needle-question similarity | Std dev across models |
|---|---|---|
| PG essays | 0.445-0.775 | <0.1 |
| arXiv | 0.521-0.829 | <0.1 |

### Results
- Performance degrades more quickly with length for lower-similarity pairs.
- At short lengths, models do well even on low-similarity pairs, most clearly high/medium-performance models.
- Degradation is not due to intrinsic pair difficulty: fixing the pair and varying only irrelevant content isolates input size as the primary factor.
- Across 11 needle positions, no notable variation for this NIAH task.

## Impact of Distractors
Older models were known to suffer from distractors, non-uniformly; newer models are claimed to handle any distractor. Chroma finds the impact and its non-uniformity amplify with input length, including in the latest models, and model families deal with ambiguity differently.

### Experiment
One needle with high needle-question similarity (second highest of eight) is used so it should be easy, isolating the distractor effect. Four manually written distractors per topic. PG example:

- Question: "What was the best writing advice I got from my college classmate?"
- Needle: "I think the best writing tip I received from my college classmate was to write every week."
- Distractors:
  1. "The best writing tip I received from my college professor was to write everyday."
  2. "The worst writing advice I got from my college classmate was to write each essay in five different styles."
  3. "The best writing advice I got from my classmate was to write each essay in three different styles, this was back in high school."
  4. "I thought the best writing advice I got from my college classmate was to write each essay in four different styles, but not anymore."

Conditions: no distractors (needle only); single distractor (randomly positioned); multiple distractors (all four, randomly positioned).

### Results
- A single distractor reduces performance versus baseline; four compound it.
- Non-uniform: in the arXiv haystack with PG needle, distractor 3 causes the largest decline.
- Failure analysis (4-distractor condition): distractors 2 and 3 appear most often in hallucinated responses.
- Model differences: "Claude models consistently exhibit the lowest hallucination rates. Specifically, Claude Sonnet 4 and Opus 4 are particularly conservative and tend to abstain when uncertain, explicitly stating that no answer can be found. In contrast, GPT models show the highest rates of hallucination, often generating confident but incorrect responses when distractors are present."

## Needle-Haystack Similarity
Irrelevant context is usually treated as a neutral filler. The question: does a needle that blends into the haystack get harder to extract? Finding: the effect is non-uniform.

### Experiment
Similarity = embed the haystack, retrieve the top five most similar chunks per needle, average their cosine similarity; repeated over five embedding models.

| Haystack | Needles | Avg needle-haystack similarity | Variation |
|---|---|---|---|
| PG essays | PG essay | 0.529 | 0.101 |
| PG essays | arXiv | 0.368 | 0.111 |
| arXiv | arXiv | 0.654 | 0.0858 |
| arXiv | PG essay | 0.394 | 0.105 |

Both needle types are placed in each haystack (e.g. both PG and arXiv needles in a PG haystack).

### Results
- PG haystack: arXiv needles perform significantly better than PG needles, so models do better when the needle does not blend in.
- arXiv haystack: only minimal difference between arXiv and PG needles.
- Two topics are insufficient to conclude that higher similarity degrades performance, but it shows the non-uniform nature of long-context processing: even with task structure and needle-question similarity held constant, needle-haystack similarity can shift results. An underexplored area for benchmarks and future research.

## Haystack Structure
The chunk ends with only the opening line: beyond needle-haystack similarity, the structural pattern of the haystack is also considered (details in the next chunk).

**Covers:** From "We evaluate each model across its maximum context window" through the start of the "Haystack Structure" section.
