> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Method (Unified Gemini 4) Adaptation Family
**In one sentence:** Under a unified Gemini 4 adaptation family, GUARD reaches 80.80% ACC with 0/43 budget exhaustions and 73.22% drift-gauntlet final mean with 0/12 block drops, beating all baselines on accuracy while cutting tokens/task by 54.5% and calls by 22.5%.
## Key points
- GUARD reaches 80.80% ACC and 58.14% Solved on EvoHarnessBench hosted SDK, vs next-best Meta-Harness 74.52% and static W0 71.91%.
- GUARD cohort progression is 78.47% / 84.17% / 89.29% (v1/v2/v3), vs W0 70.46% / 79.17% / 64.29% and Figure 4 summary 78.5 → 84.2 → 89.3%.
- GUARD has 0/43 eight-step budget exhaustions vs 7/43 in W0 and 6–10/43 on baselines, with a compact playbook (2,315 vs 4,538–10,013 chars) and two-layer gating (§6.4).
- Efficiency: 59,651 tokens/task (−54.5% vs 131,032 for W0) and 11.21 calls (−22.5%), solving 9.75 tasks per 1M tokens (1.50× Meta-Harness at 6.50, 2.61× W0 at 3.73).
- All five hosted GUARD configs (75.57%–80.80% ACC, mean 77.09%, 171–182/221 checks passed, 0–3/43 exhaustions) beat every external baseline (≤74.52% ACC, ≤170/221 checks, 6–10/43 exhaustions).
- On Drift Gauntlet (4 hidden-boundary streams, 12 blocks, 360 adaptation / 360 held-out test rollouts per arm), GUARD final mean is 73.22% (+3.30pp ΔK, +2.71pp mean, +4.55pp plasticity, 0.00pp forgetting, −0.93pp stability, 0/12 block drops).
- Across five local-gym domains (236 test tasks), GUARD macro accuracy goes 65.81% → 66.46% (+1.00pp mean FWT), including ITSM (+1.63pp ACC, +8.47pp Solved) and CSM (+1.60pp ACC with minor strict solve-rate trade-off).
---
## EvoHarnessBench hosted-SDK table (unified Gemini 4)
| Method | Variant | ACC | Solved | Cohort v1 / v2 / v3 ACC | BWT Score | BWT Pass | FWT | Tokens / Task | Calls | Latency |
|---|---|---:|---:|---|---|---|---|---:|---:|---:|
| No-Evolve (W0, Control) | Static ReAct Baseline | 71.91% | 48.84% | 70.46% / 79.17% / 64.29% | −6.00pp | −5.13pp | – | 131,032 | 14.47 | 221.6s |
| MemToolAgent [17] | Memory (#1 family) | 68.00% | 51.16% | 61.95% / 84.17% / 71.43% | −4.02pp | +2.56pp | −4.98pp | 82,426 | 15.84 | 239.2s |
| RRSI [45] | Reflective Harness Rewrite (M=1) | 74.28% | 51.16% | 75.06% / 73.17% / 71.43% | −0.45pp | 0.00pp | +1.79pp | 84,519 | 13.19 | 613.1s |
| GEPA [1] | Prompt (#1 family) | 70.69% | 48.84% | 68.45% / 71.17% / 85.71% | −3.97pp | −2.56pp | +13.61pp | 85,156 | 17.05 | 159.1s |
| Meta-Harness [20] | Agent Code (#1 family) | 74.52% | 51.16% | 73.42% / 81.83% / 64.29% | +5.83pp | +5.13pp | −13.21pp | 78,705 | 14.19 | 220.0s |
| GUARD (Ours) | Regret-Guided Harness RSI | 80.80% | 58.14% | 78.47% / 84.17% / 89.29% | +0.85pp | +2.56pp | 0.00pp | 59,651 (−54.5%) | 11.21 (−22.5%) | 233.8s |

**Covers:** method: unified Gemini 4 adaptation family setup — hosted-SDK comparison table

## Efficiency and negative transfer
- "ToolAgent (−4.02 / −4.98pp) each suffer negative transfer."
- "Together with two-layer gating (§6.4) and a compact playbook (2,315 vs. 4,538–10,013 chars), GUARD reaches 0/43 eight-step budget exhaustions (vs. 7/43 in W0 and 6–10/43 on baselines), which cuts tokens/task by 54.5% (59,651 vs. 131,032) and MCP calls by 22.5% while solving 9.75 tasks per 1M tokens (1.50× the best baseline, 6.50 on Meta-Harness, and 2.61× W0, 3.73)."
- "Every one of the five hosted GUARD configurations evaluated in our study (75.57%–80.80% ACC, mean 77.09%, 171–182/221 checks passed, 0–3/43 budget exhaustions; Appendix B) beats every external baseline (≤ 74.52% ACC, ≤ 170/221 checks, 6–10/43 [exhaustions])."
- "Across all five local-gym domains (236 test tasks; Table C.5), GUARD improves upon or matches W0 in final accuracy across domains (macro 65.81% → 66.46%, +1.00pp mean FWT), lifting multi-stage skill tracks such as ITSM (+1.63pp ACC, +8.47pp Solved) and CSM (+1.60pp ACC, with a minor trade-off on strict all-or-nothing solve rate) while safely abstaining where candidate edits do not clear Soft-HURT."

**Covers:** method: unified Gemini 4 adaptation family setup — gating, playbook size, exhaustions, local-gym domains

## Figure 4
> "Figure 4 | EvoHarnessBench Hosted SDK evaluation under unified Gemini 4 (evolving_tools/calendar, v1–v3). (a) Final-harness cohort progression A3,j. (b) Tasks exhausting the eight-step budget (0/43 for GUARD vs. 6–10 on baselines). (c) Overall accuracy vs. mean tokens per task."

- Figure labels in chunk: "GUARD: 80.8% ACC (#1)", "0/43 (none)", "78.5 → 84.2 → 89.3%", "GUARD (Ours) 80.8%, 59.7k".
- Panel titles: "(a) Cohort ACC (v1 → v3)", "(b) Budget-Exhausted Tasks", "(c) ACC vs. Token Efficiency".

**Covers:** method: unified Gemini 4 adaptation family setup — Figure 4

## Drift Gauntlet (Table 3)
> "Table 3 | Drift Gauntlet [5] continual RSI comparison under single-model Gemini 4 across all four hidden-boundary drift streams (12 blocks, 360 adaptation / 360 held-out test rollouts per arm; metrics in §5, full 24-row breakdown in Table C.4). Block Drops counts checkpoints t ∈ {1, . . ., K} where stream-mean accuracy Āt < Āt−1. Bold marks the best evolving arm per column (=exact stream tie)."

| Method (Single-Model Gemini 4) | Final Mean | ΔK | Δ̄ | Plast. P | Forgetting F | Stab. S | Block Drops | Workflow | Topic | Domain | Compound |
|---|---:|---|---|---|---|---|---:|---|---|---|---|
| No-Evolve (W0, Control) | 69.92% | 0.00pp | 0.00pp | 0.00pp | 0.00pp | 0.00pp | 0 / 12 | 65.00% (0.0) | 67.78% (0.0) | 76.05% (0.0) | 70.84% (0.0) |
| Hermes+ / MemToolAgent | 70.31% | +0.40pp | +1.09pp | +2.67pp | −5.59pp | −2.66pp | 5 / 12 | 65.00% (−13.3) | 70.00% (+1.7) | 76.26% (−1.8) | 70.00% (−8.9) |
| RRSI [45] | 67.92% | −2.00pp | −0.47pp | +4.49pp | −8.11pp | −6.02pp | 8 / 12 | 60.00% (−20.0) | 66.67% (−3.3) | 79.17% (−5.8) | 65.84% (−3.3) |
| GEPA [1] | 72.40% | +2.48pp | +2.18pp | +2.80pp | −1.09pp | −0.35pp | 3 / 12 | 70.00% (+3.3) | 67.78% (−1.7) | 79.31% (−2.7) | 72.50% (−3.3) |
| Meta-Harness [20] | 71.21% | +1.30pp | +0.15pp | +3.28pp | −0.07pp | −2.51pp | 4 / 12 | 63.33% (0.0) | 68.89% (−5.0) | 79.29% (+1.4) | 73.33% (+3.3) |
| GUARD (Ours) | 73.22% | +3.30pp | +2.71pp | +4.55pp | 0.00pp | −0.93pp | 0 / 12 | 70.00% (0.0) | 70.00% (0.0) | 78.69% (0.0) | 74.17% (0.0) |

Section header in chunk: "6.3. Drift Gauntlet: Continual RSI Under Hidden Stream Drift" with subhead "Sustained multi-block progression and the plasticity–stability trade-off."

**Covers:** method: unified Gemini 4 adaptation family setup — Drift Gauntlet continual-RSI comparison
