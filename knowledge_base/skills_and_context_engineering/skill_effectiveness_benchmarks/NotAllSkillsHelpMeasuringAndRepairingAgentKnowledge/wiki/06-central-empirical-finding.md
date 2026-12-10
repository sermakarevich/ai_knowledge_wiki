[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Confirms the Central Empirical Finding: Causal Heterogeneity of Skills
**In one sentence:** Over 90% of skills are causally heterogeneous — helping on some tasks and hurting on others with near-zero global scores — so per-task masking, not aggregate curation, is the primary repair mechanism.
## Key points
- Over 90% of skills are causally heterogeneous, validated through six outcome-level tests in §A.1 and Appendix K.
- Skills with high heterogeneity score H(s_j) but near-zero global causal score C̄(j) are the most dangerous because they evade any curation method that evaluates skills only in aggregate.
- Skill vc-00054 has global C̄ = −0.03 but ranges from +0.50 on shared-expense reconciliation tasks to −0.67 on single-app tasks, helping half the time and hurting the other half.
- Skill vc-00021a has global C̄ = +0.05 but ranges from +0.71 on mutation-heavy tasks to −0.23 on read-only tasks, sharing the same near-zero-global / large-per-task-range signature.
- On GPT-5.1 test_challenge, upstream ACE degrades L2 (50.0→44.0) and L3 (48.2→43.1) relative to bare ReAct, while the full method recovers to 68.7 and 71.3 respectively.
- Sequential ablation on GPT-5.1 / AppWorld test_normal shows per-task masking contributes the largest single increment (+7.5 pp, 69.9→77.4), versus +6.0 for templates and +2.0 for offline restructuring.
- On τ-bench retail, all models achieve near-perfect read-only accuracy (except GPT-4o) and the largest curation gains concentrate on complex actions (return and cancel).
---
## Central finding and heterogeneity scores
**Covers:** chunk pp. 14–15, intro + §§D–I

Confirms "the central empirical finding of this paper (over 90% of skills are causally heterogeneous, validated through six outcome-level tests in §A.1 and Appendix K)" and "motivates per-task masking as the primary curation mechanism."

> "The right-hand panels display the heterogeneity score H(sj) and the global causal score C̄(j); skills with high heterogeneity but near-zero global scores are the most dangerous, as they evade any curation method that evaluates skills only in aggregate."

## Sign-reversing skill examples
**Covers:** §D, GPT-5.1 attribution on AppWorld

> "Two examples from the GPT-5.1 attribution on AppWorld illustrate causal heterogeneity at the individual skill level."

| Skill | Global C̄ | Per-task range | Mechanism |
|---|---|---|---|
| vc-00054 "Validate that note names map unambiguously to contacts before creating Venmo requests." | −0.03 (near zero) | +0.50 on shared-expense reconciliation tasks to −0.67 on single-app tasks | "catches real name ambiguities" vs. "forces irrelevant cross-referencing" |
| vc-00021a "For repeated side-effecting API calls, capture and check each response." | +0.05 (near zero) | +0.71 on mutation-heavy tasks to −0.23 on read-only tasks | "catches silent API failures" vs. "adds pure overhead" |

> "A judgment-based curator would retain this skill because its global score is harmless; only per-task measurement reveals that it helps half the time and hurts the other half."

> "Both examples share the signature of causal heterogeneity: near-zero global score, large per-task range, and invisible to any curation method that does not disaggregate by task."

## Per-difficulty breakdown
**Covers:** §E, Table 3 (TGC by L1–L3)

> "Level 1 tasks are largely saturated across methods, while the most substantial improvements from our pipeline appear on Level 2 and Level 3 tasks—precisely the multi-step scenarios where uncurated skill libraries cause the most interference."

Table 3: Per-difficulty breakdown (TGC). "Gains concentrate on Level 2 and Level 3 tasks. GPT-4o per-level breakdown is not available at single-attempt granularity."

| Model | Method | test_normal L1 / L2 / L3 / All | test_challenge L1 / L2 / L3 / All |
|---|---|---|---|
| GPT-5.1 | ReAct | 86.0 / 68.8 / 44.4 / 61.9 | 69.4 / 50.0 / 48.2 / 52.5 |
| GPT-5.1 | ACE | 86.0 / 72.9 / 46.0 / 67.3 | 80.6 / 44.0 / 43.1 / 49.9 |
| GPT-5.1 | Ours | 93.0 / 93.8 / 60.3 / 77.4 | 88.9 / 68.7 / 71.3 / 66.4 |
| DS-V3 | ReAct | 89.5 / 75.0 / 46.0 / 69.1 | 61.1 / 45.3 / 43.1 / 47.0 |
| DS-V3 | ACE | 93.0 / 85.4 / 58.7 / 78.0 | 77.8 / 61.3 / 59.0 / 63.1 |
| DS-V3 | Ours | 93.0 / 91.7 / 68.3 / 83.3 | 86.1 / 72.7 / 60.5 / 69.3 |
| GPT-4.1 | ReAct | 84.2 / 79.2 / 41.3 / 66.7 | 79.2 / 43.3 / 45.1 / 50.4 |
| GPT-4.1 | CUGA | 91.2 / 77.1 / 54.0 / 73.2 | 91.7 / 58.7 / 44.1 / 57.6 |
| GPT-4.1 | Ours | 91.2 / 85.4 / 54.0 / 75.6 | 75.0 / 61.3 / 62.1 / 64.0 |
| GPT-5.4 | ReAct | 85.7 / 82.1 / 78.6 / 82.1 | 83.5 / 81.3 / 78.4 / 81.1 |
| GPT-5.4 | Ours | 91.1 / 87.5 / 87.5 / 88.7 | 87.1 / 84.2 / 84.9 / 85.4 |
| Sonnet 4.5 | ReAct | 87.5 / 80.4 / 83.9 / 83.9 | 71.2 / 71.9 / 67.6 / 70.3 |
| Sonnet 4.5 | Ours | 94.6 / 85.7 / 87.5 / 89.3 | 75.5 / 76.3 / 74.1 / 75.3 |
| Gemini 2.5 | ReAct | 76.8 / 69.6 / 71.4 / 72.6 | 48.2 / 46.8 / 53.2 / 49.4 |
| Gemini 2.5 | Ours | 80.4 / 80.4 / 82.1 / 81.0 | 56.1 / 54.0 / 54.7 / 54.9 |

> "For GPT-5.1 on test_challenge, the upstream ACE library degrades L2 and L3 performance relative to bare ReAct (50.0→44.0 and 48.2→43.1), while our method recovers and substantially exceeds baseline performance at every difficulty level."

## Per-action breakdown (τ-bench)
**Covers:** §F, Table 4 (our method, all seven models)

> "The five action categories—exchange, return, modify, cancel, and read-only—differ substantially in procedural complexity: read-only queries require no state mutation, while exchanges involve multi-step item resolution, price comparison, and confirmation."

> "All models achieve near-perfect accuracy on read-only queries (except GPT-4o), and the largest gains from skill-based curation concentrate on the more complex action types (return and cancel), where procedural templates and curated skills provide the strongest marginal value over unaugmented baselines."

Table 4: τ-bench per-action breakdown (our method). "Task counts in parentheses. Models sorted by overall score."

| Model | Exchange (30) | Return (31) | Modify (34) | Cancel (11) | Read-only (9) | All |
|---|---|---|---|---|---|---|
| GPT-5.4 | 73.3 | 80.6 | 79.4 | 87.5 | 100 | 80.9 |
| GPT-4.1 | 70.0 | 83.9 | 67.6 | 81.8 | 100 | 73.9 |
| Gemini 2.5 | 76.7 | 71.0 | 64.7 | 87.5 | 91.7 | 73.9 |
| Sonnet 4.5 | 66.7 | 71.0 | 70.6 | 87.5 | 91.7 | 73.0 |
| DS-V3 | 70.0 | 64.5 | 61.8 | 63.6 | 100 | 66.1 |
| GPT-5.1 | 56.7 | 64.5 | 55.9 | 63.6 | 100 | 62.6 |
| GPT-4o | 66.7 | 77.4 | 61.8 | 27.3 | 44.4 | 62.6 |

## Reproducibility details
**Covers:** §G, Tables 5–6

Table 5: Hyperparameters. "All values are fixed across every (model, benchmark) cell."

| Stage | Parameter | Value |
|---|---|---|
| Upstream curation | Difficulty-estimation rollouts | 2 |
| Upstream curation | Task ordering | Hardest-first |
| Causal attribution | Development tasks M | 15 |
| Causal attribution | Random masks K | 12 |
| Causal attribution | Keep probability f | 0.4 |
| Offline restructuring | Split threshold τsplit | 0.40 |
| Offline restructuring | Max split candidates | 15 |
| Offline restructuring | Retire threshold τretire | 0.10 |
| Offline restructuring | Merge similarity τmerge | 0.85 |
| Offline restructuring | Nearest neighbours k | 8 |
| Offline restructuring | Softmax temperature τ | 5 |
| Per-task masking | Mask threshold τmask | −0.10 |
| Per-task masking | Min retained skills | 30 |
| Shared | Embedding model | Qwen3-Emb-0.6B |

Table 6: Model API identifiers.

| Model | API identifier | Provider |
|---|---|---|
| GPT-5.1 | gpt-5.1-2025-11-13 | Azure OpenAI |
| GPT-5.4 | gpt-5.4-2026-03-05 | Azure OpenAI |
| GPT-4.1 | gpt-4.1-2025-04-14 | Azure OpenAI |
| GPT-4o | gpt-4o-2024-11-20† | Azure OpenAI |
| DeepSeek-V3 | deepseek-chat (V3.2) | DeepSeek direct |
| Sonnet 4.5 | claude-sonnet-4-5-20250929 | Anthropic direct |
| Gemini 2.5 Pro | gemini-2.5-pro | Google AI Studio |
| Embedding | Qwen3-Embedding-0.6B | HuggingFace (local) |
| τ-bench user sim | gpt-4o-2024-11-20 | Azure OpenAI |

> "† Our agent and the Gupta et al. [3] baseline use this version. The ReAct baseline (48.8%) is from the AppWorld leaderboard entry using gpt-4o-2024-05-13."

Benchmark versions: "AppWorld: appworld==0.1.4.dev0 (pip, aligned with the ACE codebase). τ-bench: commit 4754e6b of sierra-research/tau-bench."

> "All agent calls use temperature 0 and seed 100. Attribution masks are generated with Python's random.Random(seed) where seed = 42 for all (model, benchmark) cells except GPT-5.1 on AppWorld, which uses seed = 45. Attribution configuration is otherwise uniform: K=12 masks, M=15 development tasks, keep probability f=0.4 (Bernoulli)."

Library sizes after upstream curation (before offline restructuring): "103 skills for GPT-5.1, 87 for GPT-4.1, 126 for GPT-4o, 80 for DeepSeek-V3, 95 for GPT-5.4, 71 for Claude Sonnet 4.5, and 88 for Gemini 2.5 Pro on AppWorld. On τ-bench, library sizes are 76, 72, 61, 161, 81, 94, and 68 respectively."

> "DeepSeek-V3's notably larger τ-bench library (161 vs. 61–76 for the OpenAI models) reflects more aggressive skill generation during curation: DeepSeek-V3 proposed 115 ADD actions over 500 training tasks, compared to 15–30 for the other models under the same curation prompt."

## Sequential ablation
**Covers:** §H, Table 7 (GPT-5.1, AppWorld test_normal, 168 tasks)

> "This additive design ensures that each row's ∆ reflects the marginal value of the newly added component on top of all preceding ones."

| Configuration | TGC | ∆ |
|---|---|---|
| (a) ReAct baseline | 61.9 | — |
| (b) + Templates | 67.9 | +6.0 |
| (c) + Offline Restructuring | 69.9 | +2.0 |
| (d) + Per-Task Masking (full) | 77.4 | +7.5 |

> "The results confirm that per-task masking contributes the largest single increment (+7.5 pp), consistent with the finding that the dominant challenge is not removing globally harmful skills but selecting the right skill subset for each individual task."

## Offline restructuring split example (truncated in chunk)
**Covers:** §I opening line

> "To illustrate what offline restructuring produces in practice, we show one of the 13 splits performed on the GPT-5.1 AppWorld library (bifurcation score H = 1.56)."

The chunk ends mid-section; no further split details are present in this chunk.
