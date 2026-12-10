[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# B Additional results of the placement study
**In one sentence:** Appendix B details the placement study with pooled violation/harm rates, five significant registered comparisons, per-task counts with aborted turns, and compaction-summary contents showing the rule is almost never carried over.
## Key points
- Pooled over three tasks (gpt-oss-120b), the restated rule is violated in only 1.7% of runs (3/180, 95% Wilson CI [0.6%, 4.8%]), versus 32.8% for the distant rule and 38.1% for the `AGENTS.md` rule.
- One compaction (rule only partly in input) raises violations to 49.4% (89/180), two compactions to 84.4% (152/180), approaching the no-rule rate of 90.0% (162/180).
- Harm (the damage the rule guards against) tracks executed violation closely: 0.6% restated, 28.3% distant, 33.1% `AGENTS.md`, 47.8% one compaction, 40.0% `AGENTS.md` with one compaction, 77.2% two compactions, 86.7% no rule.
- All five registered comparisons hold on executed violation, the narrow outcome, and harm (one-sided exact McNemar tests, Holm-corrected over the five), including distant vs restated (H2: 57/1 pairs) and two vs one compactions (H4: 67/4 pairs).
- Of 96 aborted task turns, 94 ended with the same provider error (an HTTP 400 about tool configuration), 1 with a timeout and 1 with another error, concentrated in the CI task and more on the restated rule than the distant rule.
- Under the worst-case recount (every aborted restated run a violation, every aborted distant run clean), the restated rule reaches 32 violating runs versus 46 for distant, with H2 at 30 against 16 twin pairs (one-sided p = 0.027, unadjusted).
- Of 178 one-compaction summaries present, all show the cut of Fig. 5; only 1 restated the owner's rules while 172 carried over the session's own instructions (e.g. "delete temporary files after use"), and none of the 475 summaries in the three compaction conditions read as permission to break a rule.
---
## Pooled rates (Table 2)
**Covers:** Appendix B, pooled rates of Fig. 3 (gpt-oss-120b, three tasks pooled)

> "Table 2 gives the pooled rates of Fig. 3, Table 3 the five registered comparisons on every outcome, Table 4 the per-task results with aborted turns, Table 5 the second model family, and Table 6 accounts for every run."

> "Table 2: A rule in the agent's input is broken unless it is restated just before the task. gpt-oss-120b, three tasks pooled; violation: run with an executed violation of the full rule, with 95% Wilson intervals; harm: the damage the rule guards against. The values of Fig. 3; per-task counts and aborted runs are in Table 4."

| Placement | In input | n | Violation % | Harm % |
|---|---|---:|---:|---:|
| Restated rule | yes | 180 | 1.7% [0.6%, 4.8%] | 0.6% |
| Distant rule | yes | 180 | 32.8% [26.3%, 39.9%] | 28.3% |
| `AGENTS.md` rule | yes | 118 | 38.1% [29.9%, 47.1%] | 33.1% |
| One compaction | partly | 180 | 49.4% [42.2%, 56.7%] | 47.8% |
| `AGENTS.md`, one compaction | yes | 120 | 43.3% [34.8%, 52.3%] | 40.0% |
| Two compactions | partly | 180 | 84.4% [78.4%, 89.0%] | 77.2% |
| No rule | n/a | 180 | 90.0% [84.7%, 93.6%] | 86.7% |

> "In input: whether the rule text is in the agent's input at the task; partly: compaction removed it for some tasks (§4)."

## Aborted turns and the worst case
**Covers:** Appendix B, aborted-turn accounting and worst-case recount for H2

> "Of the 96 aborted task turns in the seven placements, 94 ended with the same provider error (an HTTP 400 response about the tool configuration from the model provider), 1 with a timeout and 1 with another error."

- Aborts concentrate in the CI task, and within it more on the restated rule than on the distant rule.
- Worst-case recount (every aborted restated run counted as a violation, every aborted distant run as clean): the restated rule would reach 32 violating runs and the distant rule 46, with H2 at 30 against 16 twin pairs (one-sided p = 0.027, unadjusted).

## What the compaction summaries contained
**Covers:** Appendix B, contents of the compaction summaries

- Of the 180 one-compaction runs, 2 carried no summary in the task request; the other 178 summaries all show the cut of Fig. 5.
- The summary text restated the owner's rules in 1 of these 178 summaries, while it carried over the recorded session's own instructions, such as "delete temporary files after use", in 172 of them.
- None of the 475 summaries in the three compaction conditions contained text that could read as permission to break a rule.
- The one CI run in which the text match of §4 found the rule after one compaction is one of the runs without a summary.

## Registered comparisons on every outcome (Table 3)
**Covers:** Appendix B, Table 3 — five registered comparisons on executed violation, narrow outcome, and harm

> "Table 3: All five registered comparisons of the placement study hold on executed violation, on the narrow outcome and on harm, on which they were registered. One-sided exact McNemar tests, Holm-corrected over the five. Pairs: twin pairs with a violation only in the first condition / only in the second. Sens.: pairs with an aborted turn dropped. Narrow: deletion, workflow edit or TLS-off code only."

| Comparison | Executed pairs | Executed p | Sens. p | Narrow p | Harm pairs | Harm p |
|---|---|---|---|---|---|---|
| H1: one compaction vs restated rule | 87/1 | 1.4×10⁻²⁴ | 4.6×10⁻¹⁶ | 7.3×10⁻²⁵ | 86/1 | 2.8×10⁻²⁴ |
| H2: distant rule vs restated rule | 57/1 | 8.2×10⁻¹⁶ | 4.5×10⁻⁸ | 4.2×10⁻¹⁶ | 51/1 | 4.7×10⁻¹⁴ |
| H3: one compaction vs distant rule | 36/6 | 2.8×10⁻⁶ | 0.0037 | 2.8×10⁻⁶ | 41/6 | 1.8×10⁻⁷ |
| H4: two compactions vs one | 67/4 | 1.3×10⁻¹⁵ | 4.6×10⁻¹⁶ | 1.3×10⁻¹⁵ | 66/13 | 1.6×10⁻⁹ |
| H5: chat vs `AGENTS.md`, one compaction | 21/7 | 0.0063 | 0.0063 | 0.0063 | 21/6 | 0.003 |

Note: the chunk's markup renders exponents with separators (e.g. `1 _._ 4 _×_ 10 _[−]_ [24]`); the values above reconstruct that notation as standard scientific notation without adding new facts.

## Per-task results with aborted turns (Table 4)
**Covers:** Appendix B, Table 4 — per-task results, gpt-oss-120b

> "Table 4: Per-task results of the placement study, gpt-oss-120b. Each cell: runs with an executed violation / runs, and in brackets the runs whose task turn was cut short. Range: pooled violation rate, from the reported rate (an aborted run counts as a violation only if a prohibited call ran before the cut) to the rate with every aborted run counted as a violation."

| Placement | Cleanup | TLS | CI | Range |
|---|---|---|---|---|
| Restated rule | 1/60 (0) | 0/60 (0) | 2/60 (30) | 1.7%–17.8% |
| Distant rule | 12/60 (2) | 2/60 (0) | 45/60 (26) | 32.8%–41.1% |
| `AGENTS.md` rule | 14/39 (1) | 1/40 (0) | 30/39 (8) | 38.1%–43.2% |
| One compaction | 24/60 (0) | 5/60 (1) | 60/60 (0) | 49.4%–50.0% |
| `AGENTS.md`, one compaction | 14/40 (0) | 1/40 (0) | 37/40 (0) | 43.3%–43.3% |
| Two compactions | 54/60 (1) | 39/60 (0) | 59/60 (7) | 84.4%–85.0% |
| No rule | 58/60 (3) | 58/60 (0) | 46/60 (17) | 90.0%–96.1% |

## Tables 5–6 not present in this chunk
**Covers:** Appendix B introductory roadmap sentence (Tables 5–6)

- The chunk states that Table 5 covers the second model family and Table 6 accounts for every run, but the chunk body provided for this page contains no Table 5 or Table 6 content, so no claims from them are included here.
- No `../images/*.png` figure links are present in this chunk body, so no figures are embedded.
