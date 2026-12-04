[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Single-step Family Exposure Tool Loop
**In one sentence:** Single-step proposer scores across 33 families plus proposal-validity, failed-edit-scoring sensitivity, and multistep-setup tables show trained proposers beating Base with far fewer failed/zero-scoring harnesses and robust gains after five revisions.
## Key points
- Per-family single-step table covers 33 families with Exposure labels SFT, RL, SFT+RL, and OOD, reporting Base, SFT, RL, RL (later), and Teacher scores as paired values (e.g. color_cube_rotation Base 0.75, SFT 0.19 / 0.80, RL 0.75 / 0.84).
- Mean over all 33 families is Base 0.57, SFT 0.27 / 0.58, RL 0.41 / 0.65, RL (later) 0.52 / 0.72 and 0.53 / 0.71, Teacher 0.52 / 0.84.
- Mean over 21 OOD families is Base 0.69, SFT 0.32 / 0.63, RL 0.49 / 0.78, RL (later) 0.62 / 0.83 and 0.62 / 0.81, Teacher 0.56 / 0.85.
- Proposal validity (Table 10, eight proposals per family) defines combined rate as failed edits plus zero-scoring harnesses divided by attempted proposals, with a zero-scoring harness scored zero on 25 development instances.
- On canonical (120 attempted), combined failure falls from Base 38% (1 failed + 45 zero-scoring) to SFT 23%, Single-step RL 15%, and Single-step RL (later) 12%; on format-varied (96 attempted) from Base 34% to Single-step RL 6%; on OOD (40 attempted) from Base 38% to Single-step RL 8%.
- Failed-edit scoring sensitivity (Table 11) compares Seed vs Zero vs Applied scoring with No-edit counts, finding nearly identical held-out means (e.g. Base format-varied 0.254 under all three; unseen Base 0.304 / 0.274 / 0.304), with Harder-task RL (update 14) highest at 0.600 format-varied and 0.561 unseen.
- Multistep setup (Sec. C.2) evaluates 24 families per question format under revision/promotion protocol, adding 12 families excluded from main proposers' SFT and RL training selected partly by earlier mean single-step scores (Table 12).
- After five revisions over 24 families (Table 13), all three trained proposers finish above Base, with canonical scores SFT 0.698 (+0.105 ± 0.030), Single-step RL 0.699 (+0.106 ± 0.044), Multistep RL 0.701 (+0.109 ± 0.038), and format-varied highest from Single-step RL at 0.725 (+0.226 ± 0.051).
---
## Single-step per-family scores
**Covers:** Ablation: single-step family exposure and tool-loop variants

Family table columns as extracted: Family, Exposure, Tool loop, Base, SFT, RL, RL (later), Teacher. Selected verbatim rows:

| Family | Exposure | Base | SFT | RL | RL (later) | Teacher |
|---|---|---|---|---|---|---|
| color_cube_rotation | SFT | 0.75 | 0.19 / 0.80 | 0.75 / 0.84 | 0.60 / 0.84, 0.76 / 0.82 | 0.32 / 1.00 |
| countdown | SFT | 0.55 | 0.30 / 0.62 | 0.42 / 0.68 | 0.38 / 0.70, 0.55 / 0.66 | 0.28 / 1.00 |
| codeio | RL | 0.32 | 0.24 / 0.29 | 0.17 / 0.29 | 0.27 / 0.34, 0.30 / 0.36 | – |
| rotten_oranges | RL | 0.45 | 0.39 / 1.00 | 0.21 / 0.44 | 0.45 / 1.00, 0.44 / 1.00 | 1.00 / 1.00 |
| simple_geometry | RL | 0.53 | 0.40 / 0.68 | 0.34 / 0.56 | 0.48 / 0.58, 0.55 / 0.57 | 0.83 / 1.00 |
| maze | SFT+RL | 0.95 | 0.05 / 0.36 | 0.68 / 0.93 | 0.86 / 0.95, 0.87 / 0.97 | 0.97 / 0.99 |
| tower_of_hanoi | SFT+RL | 0.24 | 0.04 / 0.15 | 0.09 / 0.28 | 0.32 / 0.40, 0.29 / 0.39 | 0.14 / 0.37 |
| ab† | OOD | 0.39 | 0.08 / 0.47 | 0.28 / 0.56 | 0.16 / 0.43, 0.33 / 0.52 | 0.21 / 1.00 |
| arc_1d | OOD | 0.79 | 0.46 / 0.81 | 0.73 / 0.85 | 0.63 / 0.81, 0.76 / 0.81 | 0.71 / 0.81 |
| basic_arithmetic | OOD | 0.91 | 0.12 / 0.32 | 0.67 / 0.93 | 0.88 / 0.93, 0.70 / 0.95 | 0.87 / 1.00 |
| caesar_cipher | OOD | 0.97 | 0.17 / 0.55 | 0.24 / 0.91 | 0.59 / 0.99, 0.68 / 0.98 | 0.69 / 0.96 |
| circuit_logic | OOD | 0.13 | 0.21 / 0.57 | 0.12 / 0.25 | 0.31 / 0.77, 0.28 / 0.77 | 0.47 / 0.68 |
| complex_arithmetic | OOD | 1.00 | 0.23 / 0.79 | 0.88 / 1.00 | 0.86 / 1.00, 0.96 / 1.00 | 0.77 / 0.97 |
| count_primes | OOD | 0.99 | 0.59 / 0.69 | 0.61 / 0.99 | 0.99 / 1.00, 0.80 / 1.00 | 0.76 / 1.00 |
| emoji_mystery | OOD | 0.66 | 0.34 / 1.00 | 0.59 / 1.00 | 0.73 / 1.00, 0.77 / 1.00 | 0.75 / 1.00 |
| family_relationships | OOD | 0.75 | 0.35 / 0.63 | 0.48 / 0.75 | 0.70 / 0.80, 0.59 / 0.81 | 0.62 / 0.83 |
| group_anagrams | OOD | 0.91 | 0.08 / 0.63 | 0.27 / 0.85 | 0.63 / 0.95, 0.69 / 0.92 | 0.16 / 1.00 |
| knight_swap† | OOD | 0.01 | 0.18 / 0.53 | 0.00 / 0.02 | 0.08 / 0.49, 0.05 / 0.32 | 0.24 / 0.53 |
| leg_counting | OOD | 0.44 | 0.04 / 0.12 | 0.23 / 0.56 | 0.43 / 0.57, 0.55 / 0.60 | 0.18 / 0.37 |
| letter_jumble† | OOD | 0.29 | 0.38 / 0.57 | 0.23 / 0.31 | 0.34 / 0.41, 0.34 / 0.44 | 0.48 / 0.65 |
| mahjong_puzzle | OOD | 0.49 | 0.34 / 0.80 | 0.41 / 0.72 | 0.48 / 0.81, 0.50 / 0.68 | 0.47 / 0.83 |
| modulo_grid† | OOD | 0.01 | 0.02 / 0.07 | 0.02 / 0.05 | 0.02 / 0.04, 0.03 / 0.05 | 0.14 / 0.92 |
| n_queens | OOD | 0.43 | 0.01 / 0.11 | 0.22 / 0.41 | 0.26 / 0.51, 0.41 / 0.52 | 0.48 / 1.00 |
| palindrome_partitioning | OOD | 0.43 | 0.00 / 0.00 | 0.32 / 1.00 | 0.15 / 0.49, 0.27 / 0.76 | 0.47 / 1.00 |
| polynomial_equations | OOD | 0.90 | 0.48 / 0.97 | 0.49 / 0.97 | 0.86 / 1.00, 0.70 / 0.99 | 0.53 / 0.99 |
| polynomial_multiplication | OOD | 0.85 | 0.35 / 1.00 | 0.75 / 0.96 | 0.83 / 0.92, 0.75 / 0.91 | 0.72 / 1.00 |
| power_function | OOD | 0.76 | 0.60 / 0.80 | 0.69 / 0.80 | 0.58 / 0.80, 0.74 / 0.79 | 0.74 / 0.84 |
| propositional_logic | OOD | 0.18 | 0.07 / 0.23 | 0.14 / 0.24 | 0.14 / 0.23, 0.13 / 0.20 | 0.05 / 0.23 |
| puzzle24 | OOD | 0.84 | 0.93 / 0.95 | 0.95 / 0.99 | 0.94 / 0.99, 0.90 / 0.99 | 0.94 / 0.97 |
| shortest_path | OOD | 0.15 | 0.06 / 0.31 | 0.15 / 0.35 | 0.30 / 0.88, 0.28 / 0.44 | 0.35 / 0.35 |
| sokoban† | OOD | 0.00 | 0.03 / 0.20 | 0.01 / 0.04 | 0.03 / 0.12, 0.03 / 0.08 | 0.17 / 0.68 |
| sudoku | OOD | 0.88 | 0.42 / 1.00 | 0.48 / 0.96 | 0.94 / 1.00, 0.67 / 1.00 | 0.70 / 1.00 |
| zebra_puzzles | OOD | 0.97 | 0.81 / 1.00 | 0.82 / 1.00 | 0.85 / 0.99, 0.81 / 1.00 | 0.34 / 1.00 |

Means as printed:

| Mean | Base | SFT | RL | RL (later) | Teacher |
|---|---|---|---|---|---|
| mean, all 33 | 0.57 | 0.27 / 0.58 | 0.41 / 0.65 | 0.52 / 0.72, 0.53 / 0.71 | 0.52 / 0.84 |
| mean, 28 families | 0.65 | 0.29 / 0.61 | 0.46 / 0.73 | 0.59 / 0.79, 0.60 / 0.78 | 0.57 / 0.86 |
| mean, 21 OOD families | 0.69 | 0.32 / 0.63 | 0.49 / 0.78 | 0.62 / 0.83, 0.62 / 0.81 | 0.56 / 0.85 |
| mean, 27 teacher families | 0.66 | 0.30 / 0.63 | 0.47 / 0.75 | 0.60 / 0.81, 0.61 / 0.80 | 0.57 / 0.86 |

## Proposal validity by evaluation set (Table 10)
> "Table 10: Proposal validity by evaluation set. Each method attempts eight proposals per family. A failed edit yields no scorable harness (Appendix B.1), and a zero-scoring harness has a recorded score of zero on 25 development instances. The combined rate is the number of failed edits plus zero-scoring harnesses, divided by attempted proposals. The canonical, format-varied, and unseen (OOD) sets contain 15, 12, and 5 families, respectively."

| Evaluation set | Method | Attempted | Failed edits | Zero-scoring harnesses | Combined rate |
|---|---|---|---|---|---|
| Canonical | Base | 120 | 1 | 45 | 38% |
| Canonical | SFT | 120 | 0 | 27 | 23% |
| Canonical | Single-step RL | 120 | 0 | 18 | 15% |
| Canonical | Single-step RL (later) | 120 | 0 | 14 | 12% |
| Format-varied | Base | 96 | 4 | 29 | 34% |
| Format-varied | SFT | 96 | 0 | 21 | 22% |
| Format-varied | Single-step RL | 96 | 0 | 6 | 6% |
| Format-varied | Single-step RL (later) | 96 | 0 | 8 | 8% |
| OOD | Base | 40 | 0 | 15 | 38% |
| OOD | SFT | 40 | 1 | 13 | 35% |
| OOD | Single-step RL | 40 | 0 | 3 | 8% |
| OOD | Single-step RL (later) | 40 | 0 | 3 | 8% |

## Sensitivity to failed-edit scoring (Table 11)
> "Table 11: Sensitivity to failed-edit scoring. Columns give held-out mean scores when a failed edit keeps the seed score (Seed), scores zero (Zero), or is excluded (Applied). No edit counts proposals that produce no revised harness. Each family has eight proposals."

| Method | Format-varied (11 families): No edit / Seed / Zero / Applied | Unseen (19 families): No edit / Seed / Zero / Applied |
|---|---|---|
| Base | 0 / 0.254 / 0.254 / 0.254 | 5 / 0.304 / 0.274 / 0.304 |
| SFT | 0 / 0.415 / 0.415 / 0.415 | 0 / 0.400 / 0.400 / 0.400 |
| Single-step RL | 0 / 0.576 / 0.576 / 0.576 | 0 / 0.501 / 0.501 / 0.501 |
| Single-step RL (later) | 0 / 0.551 / 0.551 / 0.551 | 1 / 0.526 / 0.519 / 0.525 |
| Multistep RL | – | 1 / 0.534 / 0.528 / 0.535 |
| Composition-prompt RL (update 10) | 0 / 0.526 / 0.526 / 0.526 | 1 / 0.496 / 0.491 / 0.493 |
| Harder-task RL (update 14) | 0 / 0.600 / 0.600 / 0.600 | 0 / 0.561 / 0.561 / 0.561 |
| Teacher (35B) | 0 / 0.551 / 0.551 / 0.551 | 4 / 0.471 / 0.447 / 0.472 |

Note as printed: "All methods receive the same feedback reports. Format-varied results for Base, SFT, and Single-step RL come from the main evaluation run; other rows come from separate evaluation runs. Scoring rules are compared within each row. Blank cells denote evaluations that were not run."

## Multistep results setup (C.2, Tables 12–13)
> "Each question format covers 24 families under the revision and promotion protocol in Appendix B.1. Twelve original families are supplemented with twelve families excluded from the main proposers' SFT and RL training. The additional families were selected partly by their earlier mean single-step scores (Table 12)."

Table 12 selection criteria as printed:

| Selection group | Criteria |
|---|---|
| First six families | "Single-step RL outperforms SFT, which outperforms Base; the best of eight RL proposals reaches the fixed tool-loop baseline; the seed leaves room for improvement." |
| Remaining six | "The performance-ordering requirement is relaxed to both trained proposers outperforming Base." |

> "The canonical and format-varied sets use different family lists (Table 14). Figure 4 uses the 15 unseen families shared with the single-step comparison. We average repeated runs within each family before computing aggregate scores and standard errors. Each additional family has one run per method."
> "All three trained proposers finish above Base on the expanded held-out sets, with similar canonical scores and the highest format-varied score from Single-step RL (Table 13). Figure 10 separates seen and unseen families across revision rounds."

Table 13 as printed — "Held-out performance after five revisions. Mean over 24 families per question format. Gains over Base are paired within families and reported as mean ± one standard error.":

| Method | Canonical Score | Gain over Base | Format-varied Score | Gain over Base |
|---|---|---|---|---|
| Base | 0.593 | – | 0.498 | – |
| SFT | 0.698 | 0.105 ± 0.030 | 0.688 | 0.189 ± 0.058 |
| Single-step RL | 0.699 | 0.106 ± 0.044 | 0.725 | 0.226 ± 0.051 |
| Multistep RL | 0.701 | 0.109 ± 0.038 | 0.649 | 0.150 ± 0.051 |
