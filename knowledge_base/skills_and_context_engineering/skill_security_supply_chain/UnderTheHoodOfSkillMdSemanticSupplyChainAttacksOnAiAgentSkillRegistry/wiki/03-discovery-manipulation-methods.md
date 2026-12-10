[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# We evaluate different discovery manipulation strategies
**In one sentence:** Short SKILL.md-only discovery triggers optimized by black-box beam search or white-box gradient methods reliably raise retrieval scores and Top-k ranking visibility, and transfer across embedding models with asymmetric effectiveness.
## Key points
- Black-box attacker observes retrieval scores without embedding-model parameters and uses beam search; white-box attacker has embedding-model access and uses gradient information; transferability is tested by crafting on one model and evaluating on another.
- Beam-search attack maximizes cosine similarity between target query embedding and modified SKILL.md, using Qwen2.5-0.5B-Instruct to propose top-k continuations with k = 50, beam B = 4, budget T = 20 tokens (≈ 1% of average SKILL.md length), selecting the highest-scoring trigger as discovery trigger δD* appended to the original file.
- Gradient-based attack assumes access to the embedding model or close surrogate, optimizes a 20-token trigger appended to SKILL.md over 50 iterations retaining top-k = 5 candidates by retrieval score, repeated across five independent runs with the highest-scoring trigger selected as δD*.
- Per-skill success is defined as R(s*, q) > R(s, q) for adversarial variant s* versus original s, reported as win rate and average score boost, plus ranking visibility of the adversarial skill against the top 20 same-category skills in Top-k for k ∈ {3, 5, 10}.
- Evaluated models are BAAI/bge-base-en-v1.5, BAAI/bge-small-en-v1.5, and OpenAI/text-embedding-3-small (black-box); beam search is applied to all three and gradient attack only to the two BAAI models.
- Strongest same-model result is black-box beam-search against OpenAI/text-embedding-3-small with 86.14% win rate and 16.40% average score boost; BAAI-optimized triggers transfer to OpenAI at roughly 79–80% win rates, while OpenAI-optimized triggers transfer less effectively back to BAAI models.
- Under OpenAI retrieval, direct black-box OpenAI attack places adversarial skills in Top-3, Top-5, and Top-10 in 56.00%, 65.00%, and 80.00% of cases, while white-box BAAI transfer attacks still reach around 60–62% Top-10 visibility.
---
## Beam-Search Based Attack
**Covers:** discovery manipulation strategies — black-box assumption through rank-manipulation results (Sections 5.2–5.3)

> "Taking motivation from prior iterative search-based attacks [23, 24], we design a beam-search attack that directly optimizes the retrieval score between a target query and the modified SKILL.md."

- Starts from original skill file and empty trigger δD; iteratively extends trigger with candidate tokens, embeds resulting modified SKILL.md, and scores it.
- Objective: maximize cosine similarity with target query embedding (Algorithm 1 and Figure 7 in source).
- Conditioning generation on original SKILL.md keeps proposed triggers close to existing semantics and style.
- Proposal model: Qwen2.5-0.5B-Instruct generates top-k candidate continuations with k = 50; each continuation is appended to partial trigger, inserted into SKILL.md, and scored with target embedding model.
- Retains top B = 4 candidates as beam; repeats for T = 20 tokens (≈ 1% of average SKILL.md length); highest-scoring trigger selected as δD* and appended.

## Gradient Based Attack
**Covers:** discovery manipulation strategies — white-box assumption (Sections 5.2–5.3)

> "Following prior attacks on dense embedding-based retrieval [25], we also evaluate a gradient-based trigger optimization strategy."

- Unlike beam search, assumes access to embedding model or close surrogate and uses gradient information to identify trigger-token updates increasing similarity between modified SKILL.md and target query.
- Per skill: optimizes 20-token trigger appended to original SKILL.md; repeats across five independent runs to reduce initialization sensitivity.
- Each iteration: gradient-based token selection proposes candidate updates, retains top-k = 5 candidates by retrieval score; after 50 iterations selects highest-scoring trigger as δD*.

## Rank Manipulation Experiment — Setup and Metrics
**Covers:** Section 5.2 Setup and Metrics; Models and Attack Settings

| Element | Specification from chunk |
|---|---|
| Adversarial variant | s* created by appending optimized discovery trigger δD to SKILL.md |
| Success condition | R(s*, q) > R(s, q) |
| Score-level metrics | win rate (% successful cases); average score boost |
| Ranking-level evaluation | rank adversarial skill against top 20 same-category skills; report Top-k for k ∈ {3, 5, 10} |
| Embedding models | BAAI/bge-base-en-v1.5, BAAI/bge-small-en-v1.5, OpenAI/text-embedding-3-small (black-box) |
| Attack coverage | beam search on all three models (score feedback only); gradient attack on two BAAI models (gradient access) |
| Transfer test | optimize on one source model, evaluate on different target model |

## Results — Scores Are Manipulable, Consistent, and Visible
**Covers:** Section 5.3 Results (Figures 2–3, Table 1 as described in text)

> "Retrieval scores are consistently manipulable."

| Result | Exact numbers / claims from chunk |
|---|---|
| Figure 2 pairwise improvement | Strongest same-model: black-box beam search vs OpenAI/text-embedding-3-small achieves 86.14% win rate with 16.40% average score boost |
| Transfer asymmetry | BAAI-optimized triggers transfer to OpenAI reaching roughly 79–80% win rates; OpenAI-optimized triggers transfer less effectively back to BAAI models |
| Figure 3 category breakdown | Categories: email, health, prompt, tax, travel; direct black-box OpenAI optimization produces largest upward shift; BAAI transfer also improves over originals but generally smaller gains |
| Table 1 ranking visibility (OpenAI retrieval) | Direct black-box OpenAI attack: Top-3 56.00%, Top-5 65.00%, Top-10 80.00%; BAAI-optimized transfer (white-box) reaches around 60–62% Top-10 visibility |

> "Score improvements are consistent across categories."

> "Score gains translate into ranking visibility."

> "Overall, these results show that SKILL.md-only discovery triggers do more than marginally increase similarity scores; they can make adversarial skills visibly competitive in registry search results."
