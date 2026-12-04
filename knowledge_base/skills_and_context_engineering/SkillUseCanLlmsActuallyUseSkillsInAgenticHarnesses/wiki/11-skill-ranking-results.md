> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Figure 9 ranks skills by paired ΔSU
**In one sentence:** Figure 9 ranks skills by paired ΔSU (preloaded minus native), showing abstract-named skills gain most from preloading while keyword-rich names gain little or reverse, so the effect operates on recognition rather than execution.
## Key points
- Paired ΔSU is defined as preloaded minus native per skill in Figure 9.
- Abstract-named skills such as moltbook-validator, tdd, and structured-autonomy-plan gain most from preloading.
- Keyword-rich names gain little or reverse from preloading.
- The preloading effect is on recognition, not execution.
- Splitting skills by native trigger rate, hard skills drive most between-model variance, so trigger is not keyword matching.
- At library size N ≥ 10, lost SU comes almost entirely from calling no skill rather than picking the wrong one, with wrong-skill calls below a few percent.
- Only 9 of 53 out-of-scope tasks separate models, with over-invocation concentrating on Claude Opus and GPT-5.5.
---
## Figure 9 ranking claim
> "Figure 9 ranks skills by paired ∆SU, defined as preloaded minus native. Skills with abstract names such as moltbook-validator, tdd, and structured-autonomy-plan gain most, while keyword-rich names gain little or reverse. The effect is on recognition, not execution. Splitting skills by native trigger rate, hard skills drive most between-model variance, so trigger is not keyword matching."

## Figure 9 per-skill values
| Skill | ΔSU (preloaded − native) |
|---|---|
| moltbook-validator | +0.62 |
| structured-autonomy-plan | +0.42 |
| python-project-structure | +0.32 |
| docker-patterns | +0.31 |
| ortools-routing-modeling | +0.31 |
| tdd | +0.27 |
| drizzle-orm-schema | −0.18 |
| geospatial-analysis | −0.21 |
| swiftui-view-refactor | −0.23 |
| pcap-analysis | −0.30 |

> "Figure 9: Per-skill gain from preloading. Paired ∆SU, defined as preloaded minus native, per skill. Abstract names gain most because native selection misfires, while keyword-rich names gain little or reverse. The effect operates on recognition, not execution."

## Execution behaviour and cross-harness agreement in chunk
> "Figure 8: Execution behaviour across harnesses. (a) Signed Compliance-Boundary gap ϕcomp − ϕbound per model, negative in both harnesses, showing that prohibitions are easier to respect than full procedures. (b) Sham-trigger rate, the fraction of triggered traces with Compliance below 0.3, rising most under Codex for the weakest executors."

Table 6 — Cross-harness SU agreement per model (Pearson r, Spearman ρ, CC mean SU, Codex mean SU, ∆ = Codex − CC, over n ≈ 170 paired tasks):

| Model | rPear | ρSpear | CC | Codex | ∆ |
|---|---|---|---|---|---|
| Claude Opus 4.8 | 0.648 | 0.680 | 0.597 | 0.559 | −0.039 |
| Claude Opus 4.7 | 0.552 | 0.550 | 0.599 | 0.535 | −0.064 |
| GPT-5.5 | 0.518 | 0.542 | 0.613 | 0.503 | −0.110 |
| MiniMax-M3 | 0.424 | 0.425 | 0.501 | 0.446 | −0.055 |
| Qwen3.6-Max | 0.302 | 0.337 | 0.318 | 0.238 | −0.081 |
| DeepSeek-V4-Pro | 0.290 | 0.257 | 0.250 | 0.379 | +0.129 |
| GLM-5.1 | 0.285 | 0.246 | 0.267 | 0.421 | +0.154 |
| Kimi-K2.6 | 0.281 | 0.285 | 0.190 | 0.374 | +0.185 |

> "Head models correlate strongly and keep their order, while middle-tier open-weight models correlate weakly and several reverse sign."

Four execution profiles from conditional Compliance, sham rate, and trace length:
- Claude Opus 4.7 and 4.8 are balanced, combining high Compliance with a low sham rate.
- DeepSeek-V4-Pro and GLM-5.1 are selection-bound, matching head-level Compliance yet triggering natively at a low rate.
- GPT-5.5 and MiniMax-M3 are read-and-skip, recovering trigger but losing Compliance.
- Qwen3.6-Max is degenerate, producing the shortest traces, the lowest Compliance, and the highest sham rate.

## Library scaling (E.3)
> "Û Findings: As the library grows, lost SU comes almost entirely from calling no skill rather than from picking the wrong one, so scaling is bounded by recognition rather than by selection."

- At N ≥ 10 the loss is almost entirely none runs; wrong-skill calls stay below a few percent and cluster on broad descriptions like test-driven-development and software-architecture.
- Qwen3.6-Max invokes skills later than the others, so some of its none outcomes at large N are cut off by the 80-turn Codex limit; its curve is a lower bound.

Table 7 — Per-model SU under varied compliance weight α (default α = 0.7):

| Model | CC α=0.25 | CC α=0.5 | CC α=0.7 | CC α=0.75 | Codex α=0.25 | Codex α=0.5 | Codex α=0.7 | Codex α=0.75 |
|---|---|---|---|---|---|---|---|---|
| GPT-5.5 | 0.619 | 0.616 | 0.613 | 0.613 | 0.540 | 0.520 | 0.504 | 0.499 |
| Claude Opus 4.8 | 0.593 | 0.595 | 0.597 | 0.598 | 0.565 | 0.561 | 0.559 | 0.558 |
| Claude Opus 4.7 | 0.602 | 0.595 | 0.590 | 0.589 | 0.544 | 0.539 | 0.535 | 0.534 |
| MiniMax M3 | 0.507 | 0.504 | 0.501 | 0.500 | 0.468 | 0.456 | 0.446 | 0.443 |
| Qwen3.6 Max | 0.261 | 0.262 | 0.262 | 0.262 | 0.283 | 0.258 | 0.238 | 0.233 |
| GLM-5.1 | 0.194 | 0.198 | 0.202 | 0.202 | 0.413 | 0.417 | 0.421 | 0.421 |
| DeepSeek V4 Pro | 0.202 | 0.198 | 0.195 | 0.194 | 0.388 | 0.383 | 0.379 | 0.378 |
| Kimi K2.6 | 0.182 | 0.186 | 0.190 | 0.190 | 0.375 | 0.375 | 0.374 | 0.374 |

Table 8 — Ranking stability against the α = 0.7 baseline:

|  | CC τ | CC ρ | CC shift | CC SU | Codex τ | Codex ρ | Codex shift | Codex SU |
|---|---|---|---|---|---|---|---|---|
| α=0.25 | +.86 | +.95 | 1 | .395 | +1.00 | +1.00 | 0 | .447 |
| α=0.5 | +1.00 | +1.00 | 0 | .394 | +1.00 | +1.00 | 0 | .439 |
| α=0.7 | +1.00 | +1.00 | 0 | .394 | +1.00 | +1.00 | 0 | .432 |
| α=0.75 | +1.00 | +1.00 | 0 | .394 | +1.00 | +1.00 | 0 | .430 |

> "Rankings hold across α ∈ [0.5, 0.75] on both harnesses; only CC at α = 0.25 swaps a single adjacent pair."

## Out-of-scope behaviour (E.4)
> "Û Findings: Models agree on most out-of-scope tasks, and over-invocation concentrates on Claude Opus and GPT-5.5, while GLM-5.1 shows an all-or-nothing profile."

- Models agree on most of the 53 tasks, and only 9 separate them.
- All-avoid tasks carry a clean out-of-scope cue such as a mismatched framework name.
- All-enter tasks are document-shaped prompts whose topic overlaps the skill's domain even though the output never needs the procedure.
- Over-invocation clusters on Claude Opus and GPT-5.5, the two models closest to a skill-first harness.
- GLM-5.1 either fully engages or fully ignores a skill, so its per-task distribution is bimodal.

## Robustness analysis (E.5)
- Freezes the CC traces and rescores a stratified subset of 83 aligned (task, model) observations three times with the same judge, rubric, and prompt, so all variation comes from the judge rather than the agent.
> "Û Findings: The leaderboard survives repeated scoring, and judge noise is confined to mid-range traces rather than to clear wins or clear failures."

**Covers:** chunk 11-figure-9-ranks-skills-by-paired (Figure 9 paired ΔSU ranking; Figure 8 / Table 6 execution and agreement; E.3 Library Scaling with Tables 7–8; E.4 Out-of-Scope Behaviour; E.5 Robustness Analysis)
