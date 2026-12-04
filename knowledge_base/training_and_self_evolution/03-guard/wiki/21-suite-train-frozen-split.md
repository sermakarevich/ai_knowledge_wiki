> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Suite (24 TRAIN → 16 Frozen DEV)
**In one sentence:** On two professional suites trained on 24 TRAIN tasks with reference-free gating and tested on 16 frozen DEV tasks × 2 trials, GUARD reaches 66.67% Official (+7.19pp) on PRBench-Legal & Harvey LAB and 50.00% Official (+12.50pp) on Fin-Rate & Ledger with zero hurt tasks on both.
## Key points
- Eval setup is 24 TRAIN tasks with reference-free gating and 16 frozen DEV tasks × 2 trials, reported as multi-round frozen DEV results R0 → R3 in Table C.3.
- On PRBench-Legal & Harvey LAB (gemini-3.8-flash agent, claude-opus-5-5 distiller/judge), GUARD goes 59.48% → 66.67% → 66.67% → 66.67% Final, for +7.19pp over W0 with 95% CI [+1.85, +12.85] and 66.96% Uncapped.
- The PRBench-Legal gain is significant by exact two-sided sign-flip (p = 0.0251; M = 4 prior-free, four helped and zero hurt tasks; M = 2 prior-free reaches 65.76%, +6.28pp).
- On Fin-Rate & Ledger, GUARD goes 37.50% → 43.75% → 50.00% → 50.00% Final (+12.50pp over W0, 95% CI [+0.00, +31.25] touching 0 at n = 16, 0 hurt) and 82.96% Uncapped (+12.38pp), with two helped ledger tasks and exact sign-flip p = 0.50.
- Versus baselines on the same frozen DEV: on PRBench-Legal RRSI ends 63.30% (+3.82pp) and Meta-Harness 66.11% (+6.63pp); on Fin-Rate & Ledger RRSI ends 40.62% (+3.12pp, 1 hurt after dropping 6.26pp after R1) and Meta-Harness stalls at 40.62% (+3.12pp).
- GUARD has the lowest replicate variance among evolving arms on PRBench-Legal (σw = 5.56) and σw = 0.00 on Fin-Rate & Ledger (vs RRSI σw = 30.62 there); it lifts Tier-1 critical pass rates from 54.90% to 62.10% and Tier-2 from 63.85% to 69.38%.
- Sub-domain effects: Legal 60.24% → 66.01% (n = 15) plus the single Finance DEV task 48.05% → 76.62% (n = 1); SEC 10-K ledger extraction 62.50% → 87.50% (7/8 DEV tasks solved across both replicates) while fin_rate remains at 12.50%.
---
## Table C.3 — Multi-round frozen DEV results (R0 → R3)
Table C.3 caption, verbatim: "Multi-round frozen DEV results (R0 → R3) on the two professional suites (24 TRAIN tasks, reference-free gating; 16 frozen DEV tasks × 2 trials)."

PRBench-Legal & Harvey LAB (gemini-3.8-flash agent, claude-opus-5-5 distiller/judge):

| Arm | R0 | R1 | R2 | R3 (Final) | Δ Official vs. W0 [95% CI] | Final Uncapped | Δ Uncapped | Hurt | Sub-domain Breakdown (Official) |
|---|---|---|---|---|---|---|---|---|---|
| No-Evolve (W0) | 59.48% | 59.48% | 59.48% | 59.48% | — | 59.77% | — | — | Finance (n=1): 48.05% \| Legal: 60.24% |
| RRSI | 59.48% | 64.91% | 65.42% | 63.30% | +3.82pp [−0.21, +8.06] | 63.59% | +3.82pp | 0 | Finance (n=1): 72.08% \| Legal: 62.72% |
| Meta-Harness | 59.48% | 63.81% | 65.49% | 66.11% | +6.63pp [+2.52, +11.04] | 66.40% | +6.63pp | 0 | Finance (n=1): 76.62% \| Legal: 65.41% |
| GUARD (Ours) | 59.48% | 66.67% | 66.67% | 66.67% | +7.19pp [+1.85, +12.85] ∗ | 66.96% | +7.19pp | 0 | Finance (n=1): 76.62% \| Legal: 66.01% |

Fin-Rate & Ledger Suite (gemini-3.8-flash agent, claude-opus-5-5 distiller/judge):

| Arm | R0 | R1 | R2 | R3 (Final) | Δ Official vs. W0 [95% CI] | Final Uncapped | Δ Uncapped | Hurt | Sub-domain Breakdown (Official) |
|---|---|---|---|---|---|---|---|---|---|
| No-Evolve (W0) | 37.50% | 37.50% | 37.50% | 37.50% | — | 70.58% | — | — | fin_rate: 12.50% \| ledger: 62.50% |
| RRSI | 37.50% | 46.88% | 40.62% | 40.62% | +3.12pp [−6.25, +12.50] | 71.50% | +0.92pp | 1 | fin_rate: 18.75% \| ledger: 62.50% |
| Meta-Harness | 37.50% | 37.50% | 40.62% | 40.62% | +3.12pp [+0.00, +9.38] | 73.54% | +2.96pp | 0 | fin_rate: 18.75% \| ledger: 62.50% |
| GUARD (Ours) | 37.50% | 43.75% | 50.00% | 50.00% | +12.50pp [+0.00, +31.25] | 82.96% | +12.38pp | 0 | fin_rate: 12.50% \| ledger: 87.50% |

Significance notes from the chunk: "∗ Exact two-sided sign-flip p = 0.0251 (M = 4 prior-free, four helped and zero hurt tasks; M = 2 prior-free reaches 65.76%, +6.28pp); on Fin-Rate & Ledger (M = 2, n = 16), the 95% CI [+0.00, +31.25] touches 0 (two helped ledger tasks, exact sign-flip p = 0.50)."

## Stability, tiers, and sub-domains
- GUARD has "zero hurt tasks (4 helped / 0 hurt) and the lowest replicate variance among evolving arms (σw = 5.56)" on PRBench-Legal.
- "It lifts Tier-1 critical pass rates from 54.90% to 62.10% and Tier-2 from 63.85% to 69.38%, advancing both Legal (60.24% → 66.01%, n = 15) and the single Finance DEV task (48.05% → 76.62%, n = 1)."
- "On Fin-Rate & Ledger [16, 27], where RRSI drops 6.26pp after R1 (σw = 30.62, 1 hurt task) and Meta-Harness stalls at 40.62%, GUARD reaches 50.00% Official (+12.50pp over W0, 95% CI [+0.00, +31.25] touching 0 at n = 16, 0 hurt, σw = 0.00) and 82.96% Uncapped, lifting SEC 10-K ledger extraction from 62.50% to 87.50% (7/8 DEV tasks solved across both replicates while fin_rate remains at 12.50%)."

## Figure C.1 — Frozen DEV trajectories and final scores
Figure C.1 caption, verbatim: "Frozen DEV trajectories (R0 → R3, top), final Official (capped) scores (middle), and final Uncapped scores (bottom) on PRBench-Legal & Harvey LAB (panels (a)–(c), left) and Fin-Rate & Ledger (panels (d)–(f), right). GUARD is non-decreasing with zero hurt tasks on both suites (66.67% Official / 66.96% Uncapped on PRBench-Legal; 50.00% Official / 82.96% Uncapped with σw = 0.00 on Fin-Rate & Ledger)."
Panels in the chunk: (a) PRBench-Legal Trajectory (R0 → R3); (b) Final (R3) Official Score (%); (c) Final (R3) Uncapped Score (%); (d) Fin-Rate & Ledger Trajectory (R0 → R3); (e) Final (R3) Official Score (%); (f) Final (R3) Uncapped Score (%); annotated points include "GUARD: 66.67% (+7.19pp)", "GUARD: 50.00% (+12.50pp)", "66.67% (+7.19pp)", "50.00% (+12.50pp)", "66.96% (+7.19pp)", "82.96% (+12.38pp)".

## Chunk also contains (not this page's core split)
- Start of "C.3. Per-Stream Continual Breakdown and Dynamics on Drift Gauntlet": Table C.4 reports all 24 (stream, arm) evaluations underlying Table 3 (§6.3), and Figure C.2 plots the 5 × 4 per-group continual advantage trajectories; GUARD claims F = 0.00pp worst-case post-block forgetting and zero downward block transitions, with block-level examples (BFCL-Miss → BFCL-Base, BIRD topic drift, ScienceWorld in-round [iff] repair, four-block compound drift).
- Box C.1 admitted scoped rule, verbatim Tier-2 rule: "[iff the prompt or Evidence expresses year or date predicates such as YEAR(col) = YYYY in a SQLite environment] Replace unsupported YEAR() calls with valid SQLite date extraction (STRFTIME('%Y', col) = 'YYYY' or col LIKE 'YYYY%') and enforce the year filter on every date column specified in the Evidence." (validation net lift +5.21pp with no hurt; held-out BIRD-Code 76.67% → 80.00%).

**Covers:** Table C.3 + Figure C.1 frozen-DEV suite results (24 TRAIN → 16 frozen DEV × 2 trials); chunk tail previews §C.3 / Table C.4 / Box C.1 Drift Gauntlet material covered fully on the drift-stream page.
