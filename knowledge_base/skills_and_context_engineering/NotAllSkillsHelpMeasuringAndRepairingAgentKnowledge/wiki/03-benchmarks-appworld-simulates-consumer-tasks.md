> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benchmarks: AppWorld Simulates Nine Consumer Applications
**In one sentence:** AppWorld (nine consumer apps via code REPL, 168 test_normal + 417 test_challenge tasks) and τ-bench retail (115 tasks via function-calling) are evaluated with fixed ReAct/ToolCalling agents, seven non-reasoning models, disjoint train/dev/test splits, and K=12-mask causal attribution to measure whether curated skill libraries improve Task Goal Completion.
## Key points
- AppWorld simulates nine consumer applications (email, calendar, Venmo, Spotify, Amazon, etc.) where the agent composes multi-step Python API calls via a code REPL, using a ReAct agent with a 40-step budget.
- AppWorld is evaluated on test_normal (168 tasks) and test_challenge (417 tasks) spanning difficulty levels 1–3, with test_challenge harder (47% level-3 vs 37% on test_normal); primary metric is Task Goal Completion (TGC), plus Sub-Goal Completion (SGC; Appendix J).
- τ-bench simulates retail customer service through function-calling tools with a GPT-4o (temperature 0) simulated customer, evaluated on 115 retail tasks by exact database-state match with no partial credit, using the native ToolCallingAgent with a 30-turn budget.
- Seven models are tested in standard non-reasoning mode — GPT-5.4, GPT-5.1, GPT-4.1, GPT-4o, DeepSeek-V3, Claude Sonnet 4.5, Gemini 2.5 Pro — excluding reasoning variants to isolate skill curation, with attribution matrix C recomputed per model and strictly disjoint splits (AppWorld: 90 train / 15 dev of 57 / 168+417 test; τ-bench: 500 train / 15 dev of 20 / 115 test).
- Baselines are the best published per-model method on AppWorld (ACE for GPT-5.1 and DeepSeek-V3, CUGA for GPT-4.1, Gupta et al. for GPT-4o, plus the leaderboard leader), unaugmented ReAct where no prior skill method exists (GPT-5.4, Sonnet 4.5, Gemini 2.5 Pro), and unaugmented baselines on τ-bench.
- Attribution uses K=12 random masks with inclusion probability f=0.4 (~5 masks per skill, per-cell std at most 0.29), per-task masking averaged over k=8 nearest development tasks (noise σ ≈ 0.10), 97.2% of masking decisions directionally stable under resampling, costing 180 rollouts per model (12×15) with no per-cell tuning.
- Every model improves over its baseline on both AppWorld splits after curation (e.g., GPT-5.1 77.4%/66.4%, DeepSeek-V3 83.3%/69.3%), while the uncurated library had regressed GPT-5.1 on test_challenge from 52.5% to 49.9%, and per-task masking recovers Level 3 from 43.1 to 71.3 (65.4% relative).
---
## Benchmarks setup
AppWorld [11] simulates nine consumer applications (email, calendar, Venmo, Spotify, Amazon, etc.) in which the agent composes multi-step Python API calls via a code REPL. Two official test splits:

| Split | N | Notes |
|---|---|---|
| test_normal | 168 tasks | difficulty levels 1–3; 37% level-3 |
| test_challenge | 417 tasks | difficulty levels 1–3; 47% level-3, substantially harder on average |

Primary metric is Task Goal Completion (TGC); Sub-Goal Completion (SGC) is reported in Appendix J. Agent is a ReAct agent [17] with a 40-step budget.

τ-bench [18] simulates retail customer service through function-calling tools. The agent converses with an LLM-simulated customer (GPT-4o, temperature 0) and must satisfy requests while adhering to a policy document. Retail domain (115 tasks) with exact database-state match; partial credit is not awarded. Agent is the benchmark's native ToolCallingAgent with a 30-turn budget.

> "In both benchmarks, the skill library is injected as part of the system prompt and all agent calls use temperature 0."

## Models and data
Seven models in standard (non-reasoning) mode: GPT-5.4, GPT-5.1, GPT-4.1, and GPT-4o (OpenAI); DeepSeek-V3 (DeepSeek, open-weight); Claude Sonnet 4.5 (Anthropic); and Gemini 2.5 Pro (Google).

> "We deliberately exclude reasoning variants to isolate the effect of skill curation from chain-of-thought reasoning."

Each model runs the complete pipeline independently; the attribution matrix C is recomputed per model because the causal structure of a skill library depends on the model that interprets it (§2.1).

Strictly disjoint partitions:

| Benchmark | Train | Dev | Test |
|---|---|---|---|
| AppWorld | 90 | 15 (of 57) | 168+417 |
| τ-bench | 500 | 15 (of 20) | 115 |

## Baselines
For each model on AppWorld, comparison is against the best available published method: ACE [22] for GPT-5.1 and DeepSeek-V3, CUGA [8] for GPT-4.1, and Gupta et al. [3] for GPT-4o. The current AppWorld leaderboard leader is additionally reported. On τ-bench, comparison is against each model's unaugmented baseline, since no prior skill-based method has reported results on this benchmark under the same evaluation protocol. For GPT-5.4, Claude Sonnet 4.5, and Gemini 2.5 Pro, no prior skill-based method has reported results on AppWorld either; comparison is against the unaugmented ReAct baseline for these models.

## Attribution parameters
Attribution uses K=12 random masks with inclusion probability f=0.4, yielding approximately 5 masks per skill and a per-cell standard deviation of at most 0.29. Per-task masking averages over k=8 nearest development tasks, reducing effective per-decision noise to σ ≈ 0.10. Bootstrap analysis confirms that 97.2% of masking decisions are directionally stable under mask resampling (Appendix K). The full attribution requires 180 agent rollouts per model (K=12 masks × M=15 development tasks). All remaining hyperparameters are listed in Appendix Table 5 (Appendix G); no per-cell tuning is performed.

## Main results — AppWorld (Table 1: TGC, %; ∆ relative to bare ReAct)
| Model | Method | test_normal TGC | ∆ | test_challenge TGC | ∆ |
|---|---|---|---|---|---|
| GPT-5.1 | ReAct | 61.9 | — | 52.5 | — |
| GPT-5.1 | ACE | 67.3 | +5.4 | 49.9 | −2.6 |
| GPT-5.1 | Ours | 77.4 | +15.5 | 66.4 | +13.9 |
| DeepSeek-V3 | ReAct | 69.1 | — | 47.0 | — |
| DeepSeek-V3 | ACE | 78.0 | +8.9 | 63.1 | +16.1 |
| DeepSeek-V3 | Ours | 83.3 | +14.2 | 69.3 | +22.3 |
| GPT-4.1 | ReAct | 66.7 | — | 50.4 | — |
| GPT-4.1 | CUGA | 73.2 | +6.5 | 57.6 | +7.2 |
| GPT-4.1 | Ours | 75.6 | +8.9 | 64.0 | +13.6 |
| GPT-4o | ReAct | 48.8 | — | 30.2 | — |
| GPT-4o | Gupta et al. | 68.5 | +19.7 | 38.9 | +8.7 |
| GPT-4o | Ours | 71.4 | +22.6 | 41.0 | +10.8 |
| GPT-5.4 | ReAct | 82.1 | — | 81.1 | — |
| GPT-5.4 | Ours | 88.7 | +6.6 | 85.4 | +4.3 |
| Sonnet 4.5 | ReAct | 83.9 | — | 70.3 | — |
| Sonnet 4.5 | Ours | 89.3 | +5.4 | 75.3 | +5.0 |
| Gemini 2.5 | ReAct | 72.6 | — | 49.4 | — |
| Gemini 2.5 | Ours | 81.0 | +8.4 | 54.9 | +5.5 |
| Leaderboard best (Qwen3-14B, wt-tuned)* | — | 86.9 | — | 67.6 | — |

\* No accompanying publication; see footnote in §3. Bold per column is best prompt-based method; red degrades over ReAct; SGC in Appendix J.

Reported findings: every model improves over its baseline on both splits. On test_normal, GPT-5.1 gains 10.1 points over ACE (67.3→77.4) and DeepSeek-V3 gains 5.3 points (78.0→83.3), both from the same upstream library with only curation changed. Three additional models (GPT-5.4, Sonnet 4.5, Gemini 2.5 Pro) confirm generality across four providers with gains +4.3 to +8.4 across both splits, with no per-provider tuning. On the harder split, DeepSeek-V3 achieves 69.3% TGC, a new state of the art among all published methods including weight-tuned approaches, representing a 47.4% relative improvement over bare ReAct.

Regression before gain: on test_challenge, the upstream skill library decreases GPT-5.1's TGC from 52.5% to 49.9%. The curated method reverses this and improves by 26.5% relative beyond bare ReAct. Figure 3 (per-difficulty breakdown, GPT-5.1, 417 tasks) shows the uncurated library improves Level 1 but degrades Level 2 and 3, while per-task masking recovers at every level, with the largest gain on Level 3 (43.1→71.3, a 65.4% relative improvement). A reverse-masking control (suppressing the most positively-scoring skills instead) degrades performance, confirming direction of masking, not mere context reduction, drives improvement.

## Main results — τ-bench (Table 2: retail positioning)
| Rank | Method | Score |
|---|---|---|
| 1–5 | Claude family | 80.5–86.2 |
| — | Ours (GPT-5.4) ↑7.0 | 80.9 |
| 6 | GLM-4.5 | 79.7 |
| 7 | GLM-4.5-Air | 77.9 |
| 8 | Qwen3-Coder 480B | 77.5 |
| — | Ours (GPT-4.1) ↑5.9 | 73.9 |
| — | Ours (Gemini 2.5) ↑8.7 | 73.9 |
| 9 | o4-mini | 71.8 |
| 10 | o1 | 70.8 |
| 13 | GPT-4.5 | 68.4 |
| 14 | GPT-4.1 (raw) | 68.0 |
| — | Ours (DS-V3) ↑2.2 | 66.1 |
| — | Ours (GPT-4o) ↑2.2 | 62.6 |
| — | GPT-4o (raw) | 60.3 |

Green rows with ↑ show gain over raw baseline. GPT-4.1 improves by 8.7% relative (68.0%→73.9%), advancing from rank 14 to rank 8–9 range past o4-mini, o1, and GPT-4.5, without weight modification. GPT-5.4 gains 9.5% relative (73.9%→80.9%) and Gemini 2.5 Pro gains 13.3% relative (65.2%→73.9%). Two models show zero gain: GPT-5.1 (62.6%→62.6%) and Sonnet 4.5 (73.0%→73.0%), attributed to high baseline competence saturating prompt-time skill injection (§A.3). Gains concentrate on multi-step return and cancel tasks (Appendix Table 4), where the library encodes procedural knowledge the unaugmented agent must otherwise rediscover from the policy document.

## Ablation and causal heterogeneity
Table 7 (Appendix H) sequential ablation on GPT-5.1 / AppWorld test_normal: Templates provide 9.7% relative improvement; offline restructuring adds a further 2.9% relative gain by resolving heterogeneous skills and retiring inert ones; per-task masking contributes the largest increment (10.7% relative improvement). Full pipeline achieves 25.0% relative improvement over bare ReAct.

> "the bottleneck is not which skills are in the library, but which skills each task should see."

Two GPT-5.1 AppWorld examples: Contact Validation Rule (vc-00054), "Validate that note names map unambiguously to contacts before creating Venmo requests," global C̄ = −0.03, helps (+0.50) shared-expense reconciliation where validation catches name ambiguities, hurts (−0.67) single-app tasks where it forces irrelevant cross-referencing; Response Checking Rule (vc-00021a), "For repeated side-effecting API calls, capture and check each response," global C̄ = +0.05, helps (+0.71) mutation-heavy tasks where unchecked calls cause silent failures, hurts (−0.23) read-only tasks where checks are overhead.

**Covers:** benchmarks — AppWorld setup simulating consumer tasks (plus models/data, baselines, attribution parameters, Table 1–2 main results, ablation, and two causal-heterogeneity skill examples as given in chunk 03).
