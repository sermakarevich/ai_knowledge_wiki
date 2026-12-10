> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Baseline Comparison: Base vs SFT vs Single-step RL vs Multistep
**In one sentence:** Development-score plots (Figure 11c–d) and Table 16 compare Base, SFT, Single-step RL and Multistep RL across revision rounds, while Appendix C.3–C.4 adds composition-prompt RL, harder-task RL, and later-round-state training variants that do not improve repeated revision.
## Key points
- Figure 11c plots retained harness score (dev-25) over revision rounds 0–5 for original families with format-varied questions, with shading showing the minimum-to-maximum range across repeated runs within each family.
- Figure 11d plots additional families with format-varied questions with one run per method and family, using the same axes and method colors as parts (a)–(c).
- Both extra training variants start from SFT with G = 8, learning rate 10−6, and no KL penalty, but use 20 contexts per update versus 40 in the main RL run (Table 15).
- Composition-prompt RL drops from 12 to 7 structurally composed harnesses among 40 probe draws between checkpoints while mean score rises slightly, suggesting task reward can favor interpreter loops even when the prompt requests helper tools.
- Harder-task RL uses reward Eq. (9) with a 0.15 structural-composition bonus, but no recorded rollout passes the screen, so the run measures only the harder pool plus revised validity terms.
- Harder-task RL scores 0.600/0.595 on single-step format-varied held-out versus 0.576 and 0.506 for the two Single-step RL evaluation runs, but finishes below Single-step RL after repeated revision on both development formats.
- A fixed later-round-state run (465 SFT revision contexts; checkpoint 16 of 22 updates) reaches round-five development score 0.615 versus 0.660 for Single-step RL (paired difference −0.045 ± 0.048 across twelve families), providing no evidence that fixed later-round states improve repeated revision.
---
## Figure 11 development scores by family
**Covers:** Figure 11c–d, pages 26–28

Methods compared: Base, SFT, Single-step RL, Multistep RL, Seed. Y-axis: `Retained harness score (dev-25)`. X-axis: `Revision round` 0–5.

Figure 11c caption (verbatim):

> Figure 11: Development scores by family (continued). (c) Original families, format-varied questions. Shading shows the minimum-to-maximum range across repeated runs within each family.

Families shown in (c): Basic arithmetic, CodeIO, Color cube rotation, Count primes, Countdown, Maze, Propositional logic, Rotten oranges, Simple geometry, Sudoku, Tower of hanoi, Word ladder.

Figure 11d caption (verbatim):

> Figure 11: Development scores by family (continued). (d) Additional families, format-varied questions, with one run per method and family. Axes and method colors match parts (a)–(c).

Families shown in (d): AB, ARC-1D, Caesar cipher, Complex arithmetic, Emoji mystery, relationships, Group anagrams, Leg counting, Mahjong puzzle, n-queens, Palindrome partitioning, Polynomial multiplication.

## Training variants (C.3)
**Covers:** Appendix C.3, Table 15, Eq. (9)

> Composition-prompt RL requests helper tools, while harder-task training changes the training pool and reward (Table 15). Both start from SFT and use G = 8, a learning rate of 10−6 , and no KL penalty, as in the main run. Because data, prompts, and reward terms can change together across configurations, each comparison measures the effect of the full configuration.

Table 15: Additional training configurations. Both variants use 20 contexts per update, compared with 40 in the main RL run.

| Setting | Composition-prompt RL | Harder-task RL |
|---|---|---|
| Training pool | 600 contexts combining low-scoring cases from the single-step RL pool (Appendix B.3) with additional data; includes 100 maze and 100 sokoban contexts | 694 contexts from seven families listed below |
| Prompt | Helper-composition directive | Canonical questions without a composition directive |
| Reward | Eq. (6) | Eq. (9), with revised validity terms and a structural-composition bonus |
| Training updates | 16 | 14 |
| Evaluated checkpoints | 10 and 16 | 14 |

> The harder-task pool contains sokoban, modulo_grid, ab, leg_counting, rotten_oranges, codeio, and simple_geometry. Prompt texts appear in Appendix E.3.

> Composition-prompt RL produces fewer structurally composed harnesses at the later checkpoint, decreasing from 12 to 7 among 40 probe draws as the mean score increases slightly (Table 17). The score increase suggests that task reward can favor interpreter loops even when the prompt requests helper tools.

> The harder-task pool contains families with room to improve over the fixed tool-loop harness and low expected scores for constant answers.

Harder-task reward (verbatim):

> rhard = 0.05 1[loaded] + 0.10 ρrun + J(h′ ; Q) + 0.15 C(h′ ),                              (9)

> where Q is the scoring set, ρrun is the fraction of trials that complete, and C(h′ ) indicates whether the harness passes the structural composition screen. No recorded rollout passes the screen. The run therefore measures the combined effect of the harder pool and revised validity terms, with no reward from the composition bonus.

Single-step vs multistep comparison (verbatim):

> Harder-task RL scores above both evaluation runs of Single-step RL on the format-varied families (0.600 versus 0.576 and 0.506; Table 16), and composition-prompt RL exceeds the main run at its update-16 checkpoint (0.599). Harder-task RL finishes below Single-step RL after repeated revision on both development formats. Its nineteen-family evaluation includes training families and therefore measures a mixture of seen and unseen tasks.

## Later-round training states
**Covers:** Appendix C.3, fixed-pool run

> Later-round training states. A separate run uses a fixed pool of 465 contexts from SFT revision sequences, comprising 240 first-round contexts, 155 later-round contexts, and 70 from revision runs that remain at the seed. Training starts from SFT, follows Appendix B.3, and runs for 22 updates; we evaluate checkpoint 16. The multistep run in Appendix B.4 refreshes states between phases.

> The checkpoint reaches a round-five development score of 0.615, compared with 0.660 for Single-step RL, a paired difference of −0.045 ± 0.048 across twelve families. Gains over rounds 2 through 5 are similar, providing no evidence that the fixed later-round states improve repeated revision.

## Harness composition audit (C.4)
**Covers:** Appendix C.4 introduction

> We audit generated harnesses for two properties: structural composition, where helpers are integrated into the solver's tool loop, and functional composition, where a helper contributes to the answer. Table 17 reports both rates by evaluation group.

> On the eleven-family format-varied set, the composition directive increases the composition-prompt model's score but lowers Single-step RL's score (Table 18). In five-family probes, the composition-reward checkpoints also score lower with the directive.

## Training variants under single-step and multistep evaluation (Table 16)
**Covers:** Table 16

Table 16 caption (verbatim):

> Table 16: Training variants under single-step and multistep evaluation. Single-step columns average all eight proposals on 75 held-out instances per family. Round 5 columns report the best proposal over five rounds on 25 development instances per family, using the original twelve-family sets.

| Method | Single-step (75 held-out) Format-varied | Single-step (75 held-out) 19-family set | Round 5 (25 development) Canonical | Round 5 (25 development) Format-varied |
|---|---|---|---|---|
| Base | — | 0.304 | 0.496 | 0.398 |
| SFT | 0.463 | 0.400 | 0.645 | 0.625 |
| Single-step RL | 0.506 | 0.501 | 0.660 | 0.649 |
| Single-step RL (later) | — | 0.526 | — | — |
| Multistep RL | — | 0.534 | 0.637 | 0.618 |
| Composition-prompt RL (update 10) | 0.526 | 0.496 | — | — |
| Composition-prompt RL (update 16) | 0.599 | — | — | — |
| Harder-task RL (update 14) | 0.600 / 0.595 | 0.561 | 0.640 | 0.643 |
| Teacher (35B) | 0.551 | 0.471 | — | — |

Table 16 notes (verbatim):

> Single-step format-varied results cover eleven families and use the same feedback reports as the main single-step comparison. SFT and Single-step RL values in this column come from a second evaluation run; the main run gives 0.415 and 0.576 (Table 11). Replicate scores are separated by a slash. The nineteen-family set includes families used in harder-task training. Blank cells were not evaluated.

**Covers:** Baseline comparison: base vs SFT vs single-step RL vs multistep
