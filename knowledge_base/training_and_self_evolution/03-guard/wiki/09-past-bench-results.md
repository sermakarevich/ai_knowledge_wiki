[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# PAST-Bench Results (Table 1)
**In one sentence:** On PAST-Bench across 12 families, GUARD leads on procedural task, mechanism, update, write precision, and evolve score while tying the lowest 0.167 pollution floor and staying within 0.001 of the recall ceiling.
## Key points
- Table 1 compares six arms across 12 families with matched backbone and unified suite: No-Evolve (W0), Hermes+, RRSI, GEPA, Meta-Harness, and GUARD.
- GUARD leads Proc. (0.830), Mech. (0.878), Upd. (0.924), W.Prec. (0.776), and Evolve (0.436) columns in Table 1.
- GUARD stays within 0.001 of the Recall ceiling (0.999 vs 1.000) and ties the 0.167 Pollution floor (lower-is-better).
- GUARD has positive mean gains on Mech., Upd., and W.Prec. against every persistent baseline, with 0/48 family losses on W.Prec. or Poll. across all four baseline comparisons.
- Unscoped accumulators (Hermes+, GEPA) reach 80.8%–81.5% procedural task at 0.167 overall pollution but retain stale clauses on updates (0.791 / 0.777 overall).
- Aggressive rewriters (RRSI, Meta-Harness) lift update correctness to 0.901–0.903 while tripling pollution to 0.500 overall (1.000 procedural) and depressing write precision to 0.438–0.479.
- On procedural slices GUARD leads task (83.0%), mechanism (90.0% vs at most 78.0%), and update (90.1%) at 0.000 procedural pollution, with 0.000 pollution on 10/12 families.
---
## Table 1: headline scores
**Covers:** Table 1 | PAST-Bench results across 12 families (this chunk only)

All columns except Poll. are higher-is-better; bold marks the best persistent arm. Metrics defined in §5.

| Arm | Task | Proc. | Mech. | Upd. | W.Prec. | Recall | Ret. | Poll.↓ | Evolve |
|---|---|---|---|---|---|---|---|---|---|
| No-Evolve (W0) | 0.372 | 0.427 | 0.454 | 0.278 | 0.000 | 0.000 | 0.990 | 0.000 | 0.000 |
| Hermes+ [50] | 0.852 | 0.808 | 0.840 | 0.791 | 0.724 | 0.854 | 1.000 | 0.167 | 0.421 |
| RRSI [45] | 0.809 | 0.714 | 0.725 | 0.901 | 0.438 | 0.811 | 0.974 | 0.500 | 0.350 |
| GEPA [1] | 0.858 | 0.815 | 0.837 | 0.777 | 0.719 | 0.858 | 0.996 | 0.167 | 0.424 |
| Meta-Harness [20] | 0.812 | 0.677 | 0.739 | 0.903 | 0.479 | 0.814 | 0.998 | 0.500 | 0.360 |
| GUARD (Ours) | 0.854 | 0.830 | 0.878 | 0.924 | 0.776 | 0.856 | 0.999 | 0.167 | 0.436 |

> "GUARD leads Proc., Mech., Upd., W.Prec., and Evolve, stays within 0.001 of the Ret. ceiling, and ties the 0.167 Poll. floor, with positive mean gains on Mech., Upd., and W.Prec. against every persistent baseline and 0/48 family losses on W.Prec. or Poll. across all four baseline comparisons (paired differences and sign tests in Table B.4)."

## Plasticity–pollution trade-off (§6.1 write path)
**Covers:** §6.1 PAST-Bench Cross-Session Memory Write Path (this chunk only)

- While 5 of 12 families are single-rule tasks where every persistent arm reaches 0.984–1.000, write-path attribution and multi-step procedural SOPs (PC01, PC03, PC04) expose "a sharp plasticity–pollution trade-off (Table 1, Figure 3; Tables B.3–B.4)."
- Unscoped accumulators (Hermes+, GEPA) reach 80.8%–81.5% procedural task at 0.167 overall pollution, "but retain stale clauses on updates (52.9% / 46.4% procedural; 0.791 / 0.777 overall)."
- Aggressive rewriters (RRSI, Meta-Harness) lift "update correctness to 0.901–0.903 (82.4%–84.1% procedural) while tripling pollution (0.500 overall, 1.000 procedural) and depressing write precision (0.438–0.479)."
- "Pairing regret ranking, rule pinning, and [iff] guards, GUARD leads procedural task (83.0%), procedural mechanism (90.0% vs. at most 78.0%), and update (90.1%) at 0.000 procedural pollution."
- Across all 12 families (12/12 > W0), GUARD "leads update (0.924, +13.3pp vs. Hermes+, +14.8pp vs. GEPA), mechanism (0.878, p=0.016 vs. RRSI), write precision (0.776, p=0.031 vs. RRSI), and evolve score (0.436) within 0.004 of top task score at the 0.167 pollution floor (0.000 on 10/12 families, and 0/48 family losses on W.Prec. or Poll. across all four baselines; Table B.4)."

## Figure 3 context in chunk
**Covers:** Figure 3 caption and procedural panels (this chunk only)

- Figure 3 covers "PAST-Bench procedural SOP and memory write-path attribution (12 families)": (a) multi-step SOP families PC01, PC03, PC04 with horizontal axis listing metrics alongside cold-start 42.7%; (b) write-path and pillar breakdown; (c) mechanism attribution vs. memory pollution.
- Chunk reports "0.0% pollution on 10/12 families under GUARD" and procedural progression "83.0 → 90.0 → 90.1%" for Task → Mech. → Update correctness.
