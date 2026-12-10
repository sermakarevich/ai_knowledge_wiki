> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Attention Cost Model: A_read + A_write
**In one sentence:** User attention is formalized as task-booked reading plus writing (with run-once recap), and Bunny coordination cuts that attention to ~0.3–0.8× single-task controls while holding quality, with flat cross-concurrency scaling.
## Key points
- Attention denominator books `A_read,i + A_write,i` to the task served, books recap once per run to no single task, and splits a cross-task relay into recap in the source task plus writing in the target task.
- Eight-group evaluation runs 16 conditions (K = 3 and K = 5, reported separately without cross-K pooling) in MiniMax Code `0.8.0` with M4 checkpoints (Medium/High) and fixed M3.1-Flash endpoints (Medium/High), each executing the same 24-task suite for 384 native task evaluations.
- Bunny attention reduction holds across all 45 sensitivity settings with zero sign reversals: at K = 3 Example A gives 0.352× for G5/G2, 0.803× for G6/G4, and 0.600× for G7/G4; at K = 5 it widens to 0.316×, 0.667×, and 0.509×.
- Cross-K scaling stays flat under Bunny (A_K=5 / A_K=3 of 1.300× G5, 0.893× G6, 0.912× G7) while single-task controls climb (1.445× G2, 2.392× G3); shared-session batching G8 swings from 2.055× G3 at K = 3 to 0.364× at K = 5.
- Quality holds close: 217/256 binary passes (84.8%) and 0.8136 GDPval average across all 128 runs, with G7 matching G4 at K = 3 (14/16 passes, 0.8380 vs. 0.8571 GDPval), but Flash Bunny G5 spends 2.00×–2.27× G2 solver tokens and ~90% of multi-session tokens stay on M4 High in G7.
- Coordinator choice is sensitive because workers consume ~90% of tokens while the ~10% coordinator governs constraint recognition, decomposition, verification, and reporting; M4 Medium leads Flash alternatives overall (73.2 vs. 69.6 and 65.1) and M4 + Flash pairings cut price-weighted cost to 0.23×–0.28× (DeepSeek workers) or 0.37×–0.45× (M3.1-Flash workers).
---
## Attention denominator and booking rule
**Covers:** Eq. (6) denominator and Figure 18 (p. 25)

The chunk's equations are partly garbled in extraction, but the booking rule is stated verbatim:

> "Reading and writing are booked to the task they serve; recap belongs to no single task and is booked once for the run; a cross-task relay splits into recap in the source task and writing in the target task (schematic; box sizes are not durations)."

Additional verbatim notes from the chunk:

- "Illustrative diagram: box sizes are schematic, not durations."
- "Waiting for the system and idle time are not part of A."

## Eight-group benchmark evaluation — design and controls
**Covers:** Section 4.3, design paragraph (pp. 25–26)

Design as stated in the chunk:

- Two concurrency caps, K = 3 and K = 5 (16 conditions total, reported separately without cross-K pooling), in MiniMax Code `0.8.0` with M4 checkpoints (Medium and High reasoning effort) and fixed M3.1-Flash endpoints (Medium and High effort).
- Same 24-task suite per condition: 16 binary-acceptance tasks (Terminal-Bench 2.1, SWE-bench Verified, LiveSQLBench, and OfficeQA from OfficeQA Pro) plus 8 continuous-score GDPval tasks, for 384 native task evaluations (Figure 19).
- Groups: G1 (Flash Medium), G2 (Flash High), G3 (M4 Medium), G4 (M4 High) single-task controls; G5 (Flash coordinator + Flash workers, paired against G2); G6 (M4 coordinator + M4 workers, paired against G4); G7 (Flash coordinator + M4 High workers, paired against G4 and G6); G8 batches tasks into one shared-context M4 session (paired against G3).
- Four controls hold across all 16 conditions: mount-isolated GDPval artifact resolution from coordinator preview paths back to sandbox files; locked static rubric denominators with deterministic Python grading across all 128 GDPval runs; per-task 4-file observer quotas with hash deduplication; and single-task retry on transient infrastructure faults (zero missing solver-usage calls across all 16 conditions; single run per condition with a fixed simulated user and no pre-registered non-inferiority margin).

![Attention routing in K independent task sessions (left) versus Bunny's single coordinator conversation (right; schematic)](images/source-p26-1.png)

![Attention routing schematic, second panel](images/source-p26-2.png)

> "Figure 19 | Attention routing in K independent task sessions (left) versus Bunny's single coordinator conversation (right; schematic)."

## Results at K = 3 and K = 5
**Covers:** Section 4.3, results paragraph, Figure 20 and Table 9 (pp. 26–27)

Verbatim headline results:

> "Figure 20 and Table 9 report all 16 conditions (full 45-point grid in Appendix F.1, Table 26)."

> "First, Bunny's attention reduction holds across all 45 sensitivity settings with zero sign reversals."

Example A converted-attention numbers (300 tok/min read, 30 tok/min write, 5 s return):

- K = 3: 0.352× for G5/G2 (60.01 vs. 170.71 min, G_att − 1 = +164.2%), 0.803× for G6/G4 (152.75 vs. 190.33 min, +15.7%), and 0.600× for G7/G4 (114.15 vs. 190.33 min, +66.7%).
- K = 5: 0.316× for G5/G2 (78.04 vs. 246.68 min, +193.5%), 0.667× for G6/G4 (136.34 vs. 204.43 min, +29.9%), and 0.509× for G7/G4 (104.06 vs. 204.43 min, +70.3%), with G7 also below full-M4 G6 (0.747× and 0.763×).
- Shared-session batching G8 swings: 2.055× G3 at K = 3 (78,781 vs. 35,927 first-read tokens) when per-task outputs concatenate verbosely, then 0.364× at K = 5 (33,413 tokens) when five tasks compress into one shared summary.

> "Second, cross-K scaling stays flat under Bunny."

- Raising concurrency from K = 3 to K = 5 yields A_K=5 / A_K=3 of 1.300× (G5), 0.893× (G6), and 0.912× (G7), whereas single-task controls G2 and G3 climb to 1.445× and 2.392×.

> "Third, quality holds close while raw solver tokens expose role asymmetry."

- Binary passes total 217/256 (84.8%) and GDPval averages 0.8136 across all 128 runs.
- At K = 3, G7 matches G4 at 14/16 binary passes with 0.8380 vs. 0.8571 GDPval, while G6's single-run 8-task GDPval dip to 0.7804 reflects small-sample variance without paired intervals and recovers to 0.8124 at K = 5, where all Bunny arms score 13/16 and 0.8028–0.8138 GDPval.
- Flash Bunny G5 spends 2.00×–2.27× G2's solver tokens, and while G7 shortens user-facing summaries, leaving ~90% of multi-session tokens on M4 High fails to lower monetary cost and risks weaker coordinator judgment — motivating the role-flipped evaluation in Section 4.4.

Table 9 as given in the chunk (K, Group, Binary of 16, GDPval Q 8 tasks, Example A min, Write+sw min, E tasks/h, First-read tokens, Raw tau Mtok, Raw tau / W):

| K | Group | Binary | GDPval | Example A | Write+sw | E | First-read | Raw tau | Raw/W |
|---|---|---|---|---|---|---|---|---|---|
| 3 | G1 (Single, Flash Med) | 12 | 0.7127 | 206.73 | 12.84 | 3.483 | 58,168 | 42.31 | 3.53 |
| 3 | G2 (Single, Flash High) | 14 | 0.8409 | 170.71 | 15.08 | 4.921 | 46,688 | 46.55 | 3.33 |
| 3 | G3 (Single, M4 Med) | 15 | 0.8200 | 127.79 | 8.03 | 7.043 | 35,927 | 33.61 | 2.24 |
| 3 | G4 (Single, M4 High) | 14 | 0.8571 | 190.33 | 14.50 | 4.413 | 52,748 | 52.55 | 3.75 |
| 3 | G5 (Bunny, Flash) | 13 | 0.8280 | 60.01 | 0.00 | 12.998 | 18,003 | 93.23 | 7.17 |
| 3 | G6 (Bunny, M4) | 13 | 0.7804 | 152.75 | 0.00 | 5.106 | 45,825 | 58.75 | 4.52 |
| 3 | G7 (Bunny, Flash+M4 High) | 14 | 0.8380 | 114.15 | 0.00 | 7.359 | 34,246 | 63.64 | 4.55 |
| 3 | G8 (Batch, M4) | 15 | 0.7886 | 262.60 | 0.00 | 3.427 | 78,781 | 39.49 | 2.63 |
| 5 | G1 (Single, Flash Med) | 11 | 0.8195 | 176.12 | 13.37 | 3.747 | 48,825 | 52.32 | 4.76 |
| 5 | G2 (Single, Flash High) | 14 | 0.8408 | 246.68 | 16.83 | 3.405 | 68,954 | 67.58 | 4.83 |
| 5 | G3 (Single, M4 Med) | 15 | 0.8191 | 305.67 | 11.70 | 2.944 | 88,191 | 33.26 | 2.22 |
| 5 | G4 (Single, M4 High) | 15 | 0.8321 | 204.43 | 9.75 | 4.402 | 58,404 | 49.27 | 3.28 |
| 5 | G5 (Bunny, Flash) | 13 | 0.8138 | 78.04 | 3.60 | 9.995 | 22,333 | 153.12 | 11.78 |
| 5 | G6 (Bunny, M4) | 13 | 0.8124 | 136.34 | 0.00 | 5.721 | 40,902 | 70.66 | 5.44 |
| 5 | G7 (Bunny, Flash+M4 High) | 13 | 0.8028 | 104.06 | 0.00 | 7.496 | 31,219 | 53.95 | 4.15 |
| 5 | G8 (Batch, M4) | 13 | 0.8110 | 111.38 | 0.00 | 7.003 | 33,413 | 33.17 | 2.55 |

Table notes verbatim: Example uses 300 tok/min read, 30 tok/min write, and 5 s return; Write+sw is A − O[vis]/300.

![Planned pairwise attention ratios at K = 3](images/source-p27-1.png)

![Planned pairwise attention ratios at K = 5](images/source-p27-2.png)

> "Figure 20 | Planned pairwise attention ratios (A_cand / A_ctrl, < 1 favors candidate) at K = 3 (left) and K = 5 (right) on the 24-task suite (MiniMax Code 0.8.0, M4 and M3.1-Flash), showing Example A points and 45-setting sensitivity bars."

## Cost-efficient model pairing and operating regimes
**Covers:** Section 4.4 start (pp. 27–28)

Role asymmetry as stated:

> "Across delegated workflows, workers consume roughly 90% of total tokens on bounded exploration and execution, whereas the coordinator consumes roughly 10% yet governs implicit-constraint recognition, unambiguous task decomposition, deliverable verification against acceptance criteria, and status reporting that separates verified results from open issues."

> "Because those cross-task judgments cannot be delegated further, they depend directly on the coordinator model's own capability."

Coordinator evaluation (59-task product suite, three-dimension behavioral rubric; Figure 21):

- Holding DeepSeek-V4.1-Flash-1017 High fixed as worker across 68 matched evaluations, M4 Medium leads DeepSeek-V4.1-Flash-1017 High and M3.1-Flash High overall (73.2 vs. 69.6 and 65.1) and on every dimension: requirements interpretation (75.3 vs. 71.7 and 67.9), delegation and verification (75.6 vs. 70.8 and 64.3), and status reporting (68.4 vs. 66.1 and 62.6).
- Replicating with first-party M3.1-Flash High fixed as worker across 69 matched evaluations: M4 High (73.1) and M4 Medium (72.9) outperform M3.1-Flash High (65.3) by +7.6 to +7.8 points overall, led by requirements interpretation (78.7 and 76.5 vs. 68.6) and delegation and verification (72.0 and 74.3 vs. 61.1; status reporting 67.8 and 67.5 vs. 65.8), with M4 Medium tracking M4 High within 2.3 pt on every dimension at lower cost.

Worker evaluation and cost–quality (Figure 22 and Table 10; 111 engineering and knowledge-work tasks; four scheduled rounds per task):

- Shifting roughly 90% of delegated tokens onto Flash workers while keeping M4 on coordination cuts price-weighted cost to 0.23×–0.28× the M4 High + M4 Medium pairing on DeepSeek-V4.1-Flash-1017 and 0.37×–0.45× on M3.1-Flash under API list pricing with DeepSeek peak rates (55%–77% lower cost), while retaining high coordinator behavioral rubric scores (72.9–73.9 on the four M4 + Flash arms versus 72.6 on M4 High + M4 Medium).
- With an M4 High coordinator, benchmark means are 0.688–0.689 (0.676–0.681 on M4 Medium), compared with 0.700 for M4 High + M4 Medium; these point estimates do not establish equivalence.
- Reversing roles — DeepSeek-V4.1-Flash-1017 High coordinator with M4 High workers, analogous to G7's direction — leaves over 94% of tokens on M4 High, raising cost above M4 High + M4 Medium (1.08×) while dropping benchmark quality (0.654) and behavioral rubric (68.0).
