[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Cross-Model Generations and Shared Harness
**In one sentence:** One shared harness built by unified synthesis matches separately evolved per-model harnesses on held-out text classification (75.24 vs 75.20), and continuing from the same evolved coding harness with SIM beats continuing without SIM by a mean of +2.36 points across ten independent paired runs.
## Key points
- Unified synthesis (S2) using feedback from all three models reaches 78.92 evolve / 75.24 held-out / 77.08 all, essentially matching per-model harnesses (B1: 77.40 / 75.20 / 76.30) on held-out.
- The shared seed (B2) scores 72.36 evolve / 73.28 held-out / 72.82 all, below both unified synthesis and sequential CRSI on held-out.
- Sequential CRSI (S1) reaches 76.72 evolve / 74.20 held-out / 75.46 all, below unified synthesis on held-out.
- Transferred single-model harnesses (S3) average 66.84–72.24 on held-out across evaluation models: Gemini 3.8 Flash 71.24, Grok 4.20 Reasoning 66.84, Claude Opus 5.5 72.24.
- Ten paired Terminus-2 → TB4 continuations start from a shared mean held-out TB4 score of 18.36 and finish at mean 21.70 with SIM vs 19.33 without SIM.
- SIM finishes higher in 9 of 10 pairs; the one loss is by 0.61 points (run 8: 19.39 SIM vs 20.00 No SIM).
- The mean paired advantage (SIM minus No SIM) is +2.36 points, 95% CI [1.05, 3.68], two-sided paired t(9) = 4.06, p = 0.003; signed-rank p = 0.006; dz = 1.28.
- With SIM, the proposer reuses the inherited Terminus-2 completion gate rationale to retain completion verification while adding target checks (feasibility versus optimality); without SIM the run tightens the gate, twice repairs completion deadlocks, and misattributes the inherited gate to its own first round.
---
## One harness for multiple models (text classification)
**Covers:** §4.3.3, Table 2

The chunk asks whether one harness can serve Grok 4.20 Reasoning, Claude Opus 5.5, and Gemini 3.8 Flash on the text-classification target suite (setup in Appendix C.6), comparing sequential CRSI, unified synthesis using feedback from all three models, and transfer of harnesses evolved separately with each policy.

| Harness construction | Evolve | Held-out | All |
|---|---|---|---|
| B1: Per-model harnesses | 77.40 | 75.20 | 76.30 |
| B2: Shared seed | 72.36 | 73.28 | 72.82 |
| S1: Sequential CRSI | 76.72 | 74.20 | 75.46 |
| S2: Unified synthesis | 78.92 | 75.24 | 77.08 |
| S3: Gemini 3.8 Flash (source policy used for RSI) | 74.28 | 71.24 | 72.76 |
| S3: Grok 4.20 Reasoning (source policy used for RSI) | 68.24 | 66.84 | 67.54 |
| S3: Claude Opus 5.5 (source policy used for RSI) | 75.20 | 72.24 | 73.72 |

Table notes verbatim from chunk:

> "Table 2 | Text-classification scores averaged over Grok 4.20 Reasoning, Claude Opus 5.5, and Gemini 3.8 Flash. S3 rows name the policy used to evolve each harness; each harness is evaluated with all three models. All averages the equally sized evolve and held-out splits. Bold marks the highest mean in each column."

Descriptive comparison stated in chunk:

> "Unified synthesis reaches a similar mean score to separately evolved harnesses: 75.24 versus 75.20 on held-out examples, above the shared seed's 73.28. Sequential CRSI reaches 74.20; the three S3 harnesses average 66.84–72.24 across the evaluation models."

The chunk adds:

> "This descriptive comparison assesses a common harness; the matched starting-harness comparisons in §4.3.1 test the full SIM procedure."

## Paired continuation from the same evolved harness (coding TB2.1 → TB4)
**Covers:** §4.4 opening, Table 3, Figure 5

Setup stated in chunk: repeat source RSI ten times from Terminus-2 on TB2.1 and initialize two ten-round TB4 runs from each resulting harness; within each pair the starting harness, policy, benchmark, and round and candidate budgets match; one run inherits that source run's SIM and appends target attempts while the other continues without SIM; the independent source run is the unit of analysis.

| Run | Start | No SIM | SIM | ∆ |
|---|---|---|---|---|
| 1 | 18.18 | 20.61 | 22.42 | +1.81 |
| 2 | 16.97 | 17.58 | 19.39 | +1.81 |
| 3 | 17.58 | 20.00 | 20.61 | +0.61 |
| 4 | 18.18 | 18.18 | 23.64 | +5.46 |
| 5 | 17.58 | 18.79 | 20.61 | +1.82 |
| 6 | 19.39 | 20.00 | 23.64 | +3.64 |
| 7 | 18.79 | 20.00 | 21.82 | +1.82 |
| 8 | 18.18 | 20.00 | 19.39 | −0.61 |
| 9 | 19.39 | 18.18 | 23.03 | +4.85 |
| 10 | 19.39 | 20.00 | 22.42 | +2.42 |
| Mean | 18.36 | 19.33 | 21.70 | +2.36 |

Table notes verbatim from chunk:

> "Table 3 | Paired coding continuations from ten independent Terminus-2 source runs. Start is the evolved harness's held-out TB4 score; No SIM and SIM are scores after ten target rounds. ∆ is SIM minus No SIM (mean +2.36; paired p = 0.003)."

Findings stated in chunk:

> "SIM finishes higher in 9 of 10 pairs (Table 3), with one pair favoring continuation without SIM by 0.61 points."

> "From a shared mean starting score of 18.36, the mean final score is 21.70 with SIM and 19.33 without it."

> "The mean paired advantage is 2.36 points (95% CI [1.05, 3.68]; two-sided paired t(9) = 4.06, p = 0.003). A two-sided signed-rank check gives p = 0.006; the paired standardized effect is dz = 1.28 (statistical details in Appendix C.4)."

Figure caption verbatim from chunk:

> "Figure 5 | Coding optimization (TB2.1→TB4). (a,b) Held-out TB4 scores of retained harnesses after each target round; round 0 is the starting harness. (c) Final-score differences (SIM minus No SIM) across ten paired continuations from independently evolved Terminus-2 harnesses. The dashed line marks the mean; Table 3 gives individual scores."

The chunk states Full SIM is best or tied throughout rounds 1–10 for both coding seeds (Figure 5a,b), and that it exceeds the strongest control's final score (20.61) by round 5 from AHE.

## How SIM guides reuse and revision
**Covers:** §4.4 case analysis, Appendices F.3–F.6, Figure 11b / Figure 12 references in chunk

The chunk states the paired comparisons test whether SIM improves continuation from a common starting harness, then follows individual memory entries to see how earlier diagnoses inform later edits.

Verbatim mechanism claims:

> "SIM guides reuse and revision of inherited edits. Full SIM and Harness Transfer inherit the same completion gate from Terminus-2 source RSI (Figure 11b, Appendix F.3)."

> "With SIM, the proposer uses the gate's rationale and source outcomes to retain completion verification while adding target checks, including feasibility versus optimality."

> "Without SIM, the run tightens the gate, twice repairs completion deadlocks, and misattributes the inherited gate to its own first round."

> "SIM preserves diagnoses while adding target evidence. P3 records a mismatch between deliverables and the verifier's interface contract (Figure 12; Appendix F.4)."

> "Target rounds 5 and 6 append revised checks and measured outcomes under this diagnosis, keeping source attempts and unresolved predictions available to later rounds."

The chunk states appendices F.5 and F.6 summarize transfer patterns across domains and models and the lessons for SIM.

Source-retention trace stated in chunk:

> "In the AHE source-retention trace, all transfer conditions start at 90.22 on held-out TB2.1 (Figure 8, Appendix E.3). Full SIM loses 3 successful rollouts out of 225, versus 4 for Problem-Only Memory and 6 for Harness Transfer, while gaining more on TB4 than Problem-Only Memory (6.67 versus 0.61 points)."

Conclusion fragment present in chunk:

> "CRSI continues harness optimization when the benchmark or policy model changes. SIM carries earlier diagnoses, edits, and outcomes into this process and records new attempts."

> "From matched starting harnesses, Full SIM outperforms harness-only continuation in all six cross-dataset settings and four Opus-to-Gemini domains."

> "The ten-pair coding study finds a mean advantage of 2.36 points across independent [runs — sentence cut off in chunk]."
