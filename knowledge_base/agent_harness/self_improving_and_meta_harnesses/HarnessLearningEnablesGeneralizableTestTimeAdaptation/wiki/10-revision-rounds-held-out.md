[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Revision Rounds: Held-out Performance (Figure 10)
**In one sentence:** Multi-round revision is scored by the harness retained after each round on development sets, with Figure 10 showing held-out performance, Table 14 reporting per-family development scores after rounds 1 and 5 in canonical and format-varied formats, and Figure 11 showing family-level revision curves.
## Key points
- Figure 10 plots held-out performance over revision rounds, where each point scores the harness that development-set selection retains after that round.
- Panels split families by question format and training exposure, with family counts in parentheses.
- A revision run keeps the seed until it promotes a proposal, and diamonds mark the seed score averaged over runs in each question format.
- Bands show one standard error across families, computed after averaging repeated runs within each family.
- Table 14 reports development scores after rounds 1 and 5 on 25 development instances per family, with all methods starting from the same shared Seed column and exposure labels following Table 9.
- On caesar_cipher, the ordering of SFT and Single-step RL reverses between canonical and format-varied questions.
- Canonical mean rises from Seed 0.40 to Multistep RL r5 0.73; format-varied mean rises from Seed 0.38 to Single-step RL r5 0.74 and Multistep RL r5 0.71.
---
## Figure 10: Held-out performance over revision rounds
> "Figure 10: Held-out performance over revision rounds. Each point scores the harness that development-set selection retains after that round. Panels split families by question format and training exposure, with family counts in parentheses. A revision run keeps the seed until it promotes a proposal, and diamonds mark the seed score averaged over runs in each question format. Bands show one standard error across families, computed after averaging repeated runs within each family."

## Table 14: Multistep revision by task family — canonical questions
> "Table 14: Multistep revision by task family: canonical questions. Columns r1 and r5 score the harness retained after rounds 1 and 5 on 25 development instances per family. All methods start from the same seed, so the Seed column is shared. Exposure labels follow Table 9. Families below the dividing line form the additional evaluation set (Appendix C.2) and have one run per method. Scores for the other families average repeated runs within each family. The format-varied results continue in the next panel."

| Family | Exposure | Seed | Base r1 | Base r5 | SFT r1 | SFT r5 | Single-step RL r1 | Single-step RL r5 | Multistep RL r1 | Multistep RL r5 |
|---|---|---|---|---|---|---|---|---|---|---|
| basic_arithmetic | OOD | 0.49 | 0.56 | 0.58 | 0.49 | 0.92 | 0.49 | 0.87 | 0.79 | 0.91 |
| bf | OOD | 0.00 | 0.00 | 0.00 | 0.04 | 0.04 | 0.00 | 0.00 | 0.00 | 0.04 |
| color_cube_rotation | SFT | 0.17 | 0.29 | 0.33 | 0.80 | 0.88 | 0.80 | 0.80 | 0.71 | 0.82 |
| count_primes | OOD | 0.16 | 0.16 | 1.00 | 1.00 | 1.00 | 0.96 | 1.00 | 0.97 | 0.97 |
| countdown | SFT | 0.57 | 0.57 | 0.57 | 0.57 | 0.72 | 0.57 | 0.60 | 0.67 | 0.68 |
| cryptarithm | OOD | 0.47 | 0.47 | 0.52 | 0.47 | 0.47 | 0.47 | 0.49 | 0.48 | 0.48 |
| maze | SFT+RL | 0.08 | 0.08 | 0.64 | 0.96 | 1.00 | 0.64 | 0.88 | 0.84 | 0.97 |
| products | SFT | 0.48 | 1.00 | 1.00 | 0.92 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| propositional_logic | OOD | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.17 |
| rotten_oranges | RL | 0.20 | 0.20 | 0.44 | 0.20 | 0.56 | 1.00 | 1.00 | 0.48 | 0.55 |
| sudoku | OOD | 0.65 | 0.65 | 0.65 | 0.92 | 0.92 | 0.96 | 1.00 | 0.95 | 0.99 |
| word_ladder | OOD | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.10 | 0.10 | 0.07 | 0.07 |
| ab | OOD | 0.48 | 0.64 | 0.64 | 0.48 | 0.56 | 0.48 | 0.48 | 0.48 | 0.48 |
| arc_1d | OOD | 0.72 | 0.72 | 0.80 | 0.80 | 0.80 | 0.72 | 0.72 | 0.84 | 0.88 |
| caesar_cipher | OOD | 0.00 | 0.00 | 0.64 | 0.16 | 0.88 | 0.00 | 0.07 | 0.88 | 1.00 |
| complex_arithmetic | OOD | 0.69 | 0.81 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| emoji_mystery | OOD | 0.01 | 0.01 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.84 | 0.84 |
| family_relationships | OOD | 0.52 | 0.52 | 0.56 | 0.72 | 0.72 | 0.68 | 0.80 | 0.56 | 0.72 |
| group_anagrams | OOD | 0.56 | 0.56 | 0.56 | 0.56 | 0.56 | 0.56 | 0.96 | 0.96 | 0.96 |
| leg_counting | OOD | 0.52 | 0.52 | 0.52 | 0.56 | 0.56 | 0.52 | 0.52 | 0.52 | 0.52 |
| mahjong_puzzle | OOD | 0.76 | 0.76 | 0.80 | 0.76 | 0.76 | 0.76 | 0.76 | 0.76 | 0.76 |
| n_queens | OOD | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 |
| palindrome_partitioning | OOD | 0.16 | 0.16 | 0.16 | 0.24 | 0.60 | 0.20 | 0.60 | 0.16 | 0.88 |
| polynomial_multiplication | OOD | 0.80 | 0.80 | 0.80 | 0.84 | 0.96 | 0.80 | 1.00 | 0.88 | 1.00 |
| mean | — | 0.40 | 0.44 | 0.59 | 0.61 | 0.71 | 0.61 | 0.69 | 0.66 | 0.73 |

Notable canonical values: caesar_cipher Seed 0.00, SFT r1 0.16 / r5 0.88, Single-step RL r1 0.00 / r5 0.07, Multistep RL r1 0.88 / r5 1.00.

## Table 14 (continued): Format-varied questions
> "Table 14: Multistep revision by task family: format-varied questions (continued). Columns and evaluation protocol match the canonical panel. Families below the dividing line form the additional evaluation set."

| Family | Exposure | Seed | Base r1 | Base r5 | SFT r1 | SFT r5 | Single-step RL r1 | Single-step RL r5 | Multistep RL r1 | Multistep RL r5 |
|---|---|---|---|---|---|---|---|---|---|---|
| basic_arithmetic | OOD | 0.43 | 0.43 | 0.43 | 0.80 | 0.93 | 0.84 | 0.92 | 0.58 | 0.86 |
| codeio | RL | 0.28 | 0.28 | 0.28 | 0.33 | 0.35 | 0.29 | 0.40 | 0.31 | 0.38 |
| color_cube_rotation | SFT | 0.25 | 0.25 | 0.41 | 0.45 | 0.84 | 0.70 | 0.74 | 0.70 | 0.74 |
| count_primes | OOD | 0.08 | 0.68 | 0.72 | 0.32 | 0.94 | 0.87 | 0.98 | 0.96 | 0.96 |
| countdown | SFT | 0.54 | 0.54 | 0.73 | 0.61 | 0.65 | 0.63 | 0.70 | 0.54 | 0.69 |
| maze | SFT+RL | 0.04 | 0.04 | 0.12 | 0.94 | 0.94 | 0.80 | 0.92 | 0.91 | 1.00 |
| propositional_logic | OOD | 0.17 | 0.22 | 0.22 | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 |
| rotten_oranges | RL | 0.28 | 0.28 | 0.44 | 0.68 | 0.72 | 0.94 | 0.94 | 0.40 | 0.46 |
| simple_geometry | RL | 0.04 | 0.25 | 0.32 | 0.36 | 0.58 | 0.56 | 0.58 | 0.59 | 0.64 |
| sudoku | OOD | 0.65 | 0.65 | 0.89 | 0.92 | 0.98 | 1.00 | 1.00 | 0.96 | 1.00 |
| tower_of_hanoi | SFT+RL | 0.10 | 0.10 | 0.10 | 0.11 | 0.30 | 0.22 | 0.38 | 0.35 | 0.46 |
| word_ladder | OOD | 0.01 | 0.11 | 0.11 | 0.06 | 0.09 | 0.01 | 0.05 | 0.01 | 0.06 |
| ab | OOD | 0.64 | 0.64 | 0.64 | 0.64 | 0.72 | 0.64 | 0.64 | 0.64 | 0.64 |
| arc_1d | OOD | 0.72 | 0.72 | 0.84 | 0.72 | 0.76 | 0.72 | 0.72 | 0.72 | 0.84 |
| caesar_cipher | OOD | 0.00 | 0.59 | 0.63 | 0.88 | 0.88 | 0.96 | 1.00 | 1.00 | 1.00 |
| complex_arithmetic | OOD | 0.80 | 0.80 | 0.80 | 0.85 | 1.00 | 0.80 | 1.00 | 1.00 | 1.00 |
| emoji_mystery | OOD | 0.01 | 1.00 | 1.00 | 0.01 | 0.84 | 1.00 | 1.00 | 0.84 | 0.84 |
| family_relationships | OOD | 0.48 | 0.48 | 0.48 | 0.48 | 0.76 | 0.68 | 0.80 | 0.84 | 0.84 |
| group_anagrams | OOD | 0.56 | 0.56 | 0.56 | 0.56 | 0.56 | 0.88 | 0.96 | 0.88 | 0.96 |
| leg_counting | OOD | 0.52 | 0.52 | 0.52 | 0.52 | 0.56 | 0.52 | 0.72 | 0.56 | 0.56 |
| mahjong_puzzle | OOD | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 |
| n_queens | OOD | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 |
| palindrome_partitioning | OOD | 0.20 | 0.20 | 0.20 | 0.20 | 1.00 | 0.64 | 0.64 | 0.28 | 0.28 |
| polynomial_multiplication | OOD | 0.72 | 0.72 | 0.84 | 0.72 | 1.00 | 1.00 | 1.00 | 0.92 | 0.96 |
| mean | — | 0.38 | 0.49 | 0.54 | 0.54 | 0.72 | 0.69 | 0.74 | 0.66 | 0.71 |

Notable format-varied values: caesar_cipher Seed 0.00, SFT r1 0.88 / r5 0.88, Single-step RL r1 0.96 / r5 1.00, Multistep RL r1 1.00 / r5 1.00 — reversing the canonical SFT vs Single-step RL ordering noted in the chunk.

## Figure 11: Development scores by family over revision rounds
> "Figure 11: Development scores by family over revision rounds. (a) Original families, canonical questions. Curves track the harness retained after each revision; diamonds mark the seed."
> "Figure 11: Development scores by family (continued). (b) Additional families, canonical questions. These families were selected as described in Appendix C.2 and have one run per method."

- Figure 11 shows the family-level revision curves across the original and additional families in both formats.
- Axes in the chunk fragment: y-axis "Retained harness score (dev-25)" from 0.0 to 1.0; x-axis "Revision round" from 0 to 5; series legend: Base, SFT, Single-step RL, Multistep RL, Seed.
- Panel (a) covers original families, canonical questions (families listed include basic arithmetic, bf, color cube rotation, count primes, countdown, cryptarithm, maze, products, propositional logic, rotten oranges, sudoku, word ladder).
- Panel (b) covers additional families, canonical questions (families listed include AB, ARC-1D, Caesar cipher, complex arithmetic, emoji mystery, family relationships, group anagrams, leg counting, mahjong puzzle, n-queens, palindrome partitioning, polynomial multiplication).
- Parts (b)–(d) continue on following pages (per caption); only (a) and (b) captions are present in this chunk.

**Covers:** Revision round Figure 10 held-out performance; Table 14 canonical + format-varied (rounds r1/r5); Figure 11 (a)–(b) family revision curves
