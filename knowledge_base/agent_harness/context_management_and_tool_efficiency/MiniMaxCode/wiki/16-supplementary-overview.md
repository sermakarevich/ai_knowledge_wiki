[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# MiniMax Code: Harness Engineering for Agent — Implementation Details and Perception Experiments
**In one sentence:** This chunk documents the exact reproducibility settings behind the paper — deferred MCP tool/skill catalog freezing rules, the eight-harness comparison configuration, frozen-build browser and computer-use perception ablations with full token ledgers, and the 45-point attention-sensitivity grid plus coordinator–worker pairing protocol.
## Key points
- Tool/skill catalog rule (D.1): user, project, and plugin MCP tools are deferred together when count ≥ 64 or estimated schema tokens exceed `min(27,500, 0.15 × window)` on direct-call turns (`0.15 × window` on PTC turns); native tools stay inline and built-in on-demand tools stay deferred.
- Catalog freezing (D.1): both the MCP tool list/catalog and `<available_skills>` freeze their bytes from the first answered request of each compaction window until compaction or a model/prefix change rebuilds the window; mid-window updates arrive as cumulative user-message notices superseding earlier notices.
- Skill budget (D.1): two core guides keep full descriptions, all enabled skills appear by name, and whole descriptions (≤ 1,024 chars) fill a `min(2% of window, 5,000)`-token budget prioritized by 30-day half-life usage score.
- Eight-harness configuration (D.2): all eight harnesses share the same M4 checkpoint, 230-task specification, task timeouts, frozen verifiers, and scheduler concurrency 250; compaction thresholds were 800k (DeepSeek Harness), 850k–872k (oh-my-pi), 828.4k (MiniMax Code, Hermes), 872k (OpenCode, Codex, Claude Code override), and overflow-retry compaction (pi).
- Browser perception ablation (E.1, WA60, 120 runs/arm, M4, PTC disabled): Compact/Long vs Full/Long cuts raw tokens to 0.730× at identical passes (98/120), and Compact/Short reaches 0.597× with 100/120 passes.
- Computer-use ablation (E.1, 24 tasks × 2 runs/arm, 48 runs/arm): removing batching inflates requests by 51.3% and raw tokens by 54.6%, while removing post-action semantic diffs inflates requests by 11.6% and tokens by 15.8%.
- Mechanism indicators (E.1, Table 23): compact observations shrink per-call `inspect` output from 40.5k to 4.2k characters (0.104×) and total `inspect` output to 0.179×; removing batching halves GUI actions per request (0.527×) and triples explicit `app_state` reads per action (3.154×).
- Attention sensitivity (F.1): every core Bunny comparison (G5/G2, G6/G4, G7/G4, G7/G6) stays strictly below 1.0 across all 45 sensitivity-grid settings at both K = 3 and K = 5.
---
## D. Implementation Details
**Covers:** Appendix D (D.1–D.2, Sections 3.2, 3.4, 6.5)

### D.1 Tool Search and Skill Catalog (Sections 3.2 and 3.4)

> User, project, and plugin MCP tools are deferred together when count 64 or estimated schema tokens exceed min(27,500, 0.15 × window) on direct-call turns (0.15 × window on PTC turns); native tools stay inline and built-in on-demand tools stay deferred. Both the MCP tool list/catalog and `<available_skills>` freeze their bytes from the first answered request of each compaction window until compaction or a model/prefix change rebuilds the window; mid-window tool or skill updates arrive as cumulative user-message notices that supersede earlier notices within the same window. In `<available_skills>`, two core guides keep full descriptions, all enabled skills appear by name, and whole descriptions (≤ 1,024 chars) fill a min(2% of window, 5,000)-token budget prioritized by 30-day half-life usage score.

### D.2 Eight-Harness Configuration (Section 6.5)

- All eight harnesses in Table 15 share the same M4 checkpoint, 230-task specification, task timeouts, frozen verifiers, and scheduler concurrency 250.
- Context windows were 1M tokens (pi declared 1.5M client-side); output caps were 128k (unbounded in Codex).
- Model binding: Claude Code binds subagents to M4; DeepSeek Harness, MiniMax Code, Hermes, OpenCode, and Codex inherit the parent M4 model by default; oh-my-pi routes by role; pi uses extensions.
- Configured compaction thresholds: 800k (DeepSeek Harness), 850k–872k (oh-my-pi), 828.4k (MiniMax Code, Hermes), 872k (OpenCode, Codex, Claude Code override), and overflow-retry compaction (pi).
- Candidate tokens sum M4 gateway uncached input, cache reads, and output across all task attempts per harness (excluding judge and non-M4 auxiliary models).
- Score differences Δ Q report 95% percentile intervals over 10,000 paired task-cluster bootstrap resamples of the 230 tasks; at snapshot capture one trailing task each in MiniMax Code and pi was still running (229/230 completed; once both finished, full 230-task scores are 57.75% and 53.99%, giving Δ Q = −0.43 pt [−3.47, +2.61] vs. Claude Code).

## E. Perception Experiment Details
**Covers:** Appendix E (E.1–E.2, Tables 21–25)

### E.1 Frozen-build ablation tables, mechanism indicators, and cross-family rounds

Setup, verbatim:

> Both ablations run all arms from one frozen build on an M4 checkpoint at max effort with PTC disabled (10,000 task-cluster bootstrap draws, seed 20261112; ratios over all runs including failures).

WA60 factorial (60 × 2 runs/arm; Table 21):

| Observation Instructions | W /120 | Δ pass rate (pp) | Raw-token ratio | η raw gain |
|---|---|---|---|---|
| Full Long | 98 | reference | 1.000 | 1.000 |
| Compact Long | 98 | +0.00 [−5.00, 5.00] | 0.730 [0.644, 0.830] | 1.371 [1.179, 1.595] |
| Full Short | 95 | −2.50 [−8.33, 3.33] | 0.815 [0.643, 1.020] | 1.189 [0.942, 1.495] |
| Compact Short | 100 | +1.67 [−3.33, 6.67] | 0.597 [0.514, 0.674] | 1.710 [1.459, 2.046] |

Table 21 | WA60 2 × 2 browser perception factorial on an M4 checkpoint (120 runs/arm, 95% task-bootstrap CIs).

Computer-use ablation (24-task diagnostic set, 24 × 2 runs/arm; 39 tools in Full and No auto-feedback, 38 without `computer_batch` in No batch; Table 22):

| Measure | Full | No batch | No auto-fb | No batch / Full | No auto-fb / Full |
|---|---|---|---|---|---|
| Platform Binary (of 48) / Partial | 27 / 0.789 | 23 / 0.784 | 27 / 0.814 | −4 [−10, 2] | 0 [−4, 4] |
| Model requests (N) | 8,204 | 12,410 | 9,155 | 1.513 [1.320, 1.738] | 1.116 [1.018, 1.235] |
| Raw tokens (M) | 1,455.54 | 2,249.98 | 1,685.43 | 1.546 [1.298, 1.888] | 1.158 [1.018, 1.344] |
| η raw (per 10 tok) (W) | 18.55 | 10.22 | 16.02 | 0.551 [0.403, 0.726] | 0.864 [0.674, 1.098] |

Table 22 | 24-task computer-use ablation on an M4 checkpoint (48 runs/arm; binary differences and resource ratios with 95% CIs).

Mechanism-level indicators (Table 23, ratios with 95% task-cluster bootstrap intervals):

| Browser use, ratio to Full/Long (120 runs/arm) | Compact/Long | Compact/Short |
|---|---|---|
| Model requests (N) | 1.010 [0.941, 1.079] | 0.932 [0.854, 1.008] |
| Mean input per request | 0.722 [0.671, 0.786] | 0.640 [0.592, 0.679] |
| Total `inspect` output characters | 0.179 [0.149, 0.215] | 0.104 [0.084, 0.126] |
| Total browser result characters | 0.385 [0.338, 0.438] | 0.365 [0.320, 0.414] |

| Computer use, ratio to Full (19 trace-complete tasks) | No batch | No auto-feedback |
|---|---|---|
| GUI actions per model request | 0.527 [0.460, 0.595] | 0.998 [0.846, 1.151] |
| `app_state` reads per GUI action | 3.154 [2.519, 4.156] | 2.004 [1.459, 2.817] |
| Explicit images | 0.850 [0.743, 0.998] | 1.274 [1.067, 1.537] |

Table 23 | Mechanism-level indicator ratios with 95% task-cluster bootstrap intervals.

Supporting prose claims: compact browser observations shrink per-call `inspect` output from 40.5k to 4.2k characters (0.104×); removing computer-use batching halves GUI actions per request (0.527×) and triples explicit `app_state` reads per action (3.154×).

Development rounds (Table 24 — WA60 rounds underlying the M3.1-Flash and M4 browser entries of Table 14; aggregate program-to-full token ratios 0.285 and 0.302 in rounds 7 and 8):

| Round | Model | Full | Compact | Program | Compact / Full token ratio |
|---|---|---|---|---|---|
| 5 / 6 | M3.1-Flash | 47 / 50 | 51 / 44 | 50 / 51 | 0.650 / 0.841 |
| 7 | M3.1-Flash | 50 | 49 | 51 | 0.602 |
| 8 | M4 | 49 | 50 | 49 | 0.641 |

Table 24 | WA60 development rounds (passed tasks out of 60; rounds 7–8 supply the M3.1-Flash and M4 browser raw cells in Table 14).

Cross-family check (DeepSeek-V4.1-Flash-1017 column of Table 14; matched 60×2 WA60 runs in MiniMax Code `0.8.0`, all 360 runs completed): 100/120 passed (full single steps), 96/120 (compact single steps; −3.3 pt, 95% CI [−9.2, 1.7]; raw-token ratio 0.694 [0.596, 0.805], request ratio 0.998, G raw = 1.38 [1.17, 1.64]), and 101/120 (compact + programs; +0.8 pt [−5.0, 6.7]; raw-token ratio 0.427 [0.362, 0.507], request ratio 0.622, G raw = 2.37 [1.94, 2.89]).

### E.2 Exact token ledger

Table 25 reports exact summed request and token components (U: uncached input, R: cache reads, O: output; cache-write counts are zero; evaluator calls 0.01% excluded) across all scheduled runs of the WA60 M4 factorial, the WA60 DeepSeek-V4.1-Flash-1017 cross-family evaluation, and the 24-task M4 desktop ablation.

| Configuration | N | U | R | O | Raw tokens |
|---|---|---|---|---|---|
| Browser Full/Long | 3,985 | 8,658,012 | 325,216,888 | 1,141,186 | 335,016,086 |
| Browser Compact/Long | 4,023 | 4,732,656 | 238,547,148 | 1,115,568 | 244,395,372 |
| Browser Full/Short | 3,593 | 8,903,804 | 263,106,128 | 1,015,549 | 273,025,481 |
| Browser Compact/Short | 3,713 | 4,404,554 | 194,527,760 | 944,641 | 199,876,955 |
| Browser Full (DeepSeek-V4.1-Flash-1017) | 3,407 | 8,139,754 | 239,883,904 | 981,667 | 249,005,325 |
| Browser Compact (DeepSeek-V4.1-Flash-1017) | 3,401 | 4,599,140 | 167,224,820 | 948,418 | 172,772,378 |
| Browser Program (DeepSeek-V4.1-Flash-1017) | 2,119 | 4,861,382 | 100,472,576 | 984,478 | 106,318,436 |
| Computer use Full | 8,204 | 25,435,356 | 1,425,700,616 | 4,406,713 | 1,455,542,685 |
| Computer use No batch | 12,410 | 22,418,518 | 2,223,464,764 | 4,096,406 | 2,249,979,688 |
| Computer use No auto-feedback | 9,155 | 23,375,114 | 1,657,702,040 | 4,356,282 | 1,685,433,436 |

Table 25 | Exact summed token ledger of the perception experiments on M4 and DeepSeek-V4.1-Flash-1017 (including failed/timed-out runs; evaluator calls excluded).

## F. Attention Sensitivity, Reference Rates, and Pairing Protocol
**Covers:** Appendix F (F.1–F.2, Sections 4.2–4.4, Tables 26–28)

### F.1 Sensitivity grid, reference rates, and record fields (Sections 4.2–4.3)

Table 26 evaluates all 10 planned pairwise comparisons from Table 9 across the 45-combination session-switch sensitivity grid (νr ∈ {200, 300, 500} tok/min × νw ∈ {20, 30, 60} tok/min × r̄ ∈ {0, 5, 15, 30, 60} s, i.e., 0–1 min in Eq. (14)). Every core Bunny comparison (G5/G2, G6/G4, G7/G4, G7/G6) stays strictly below 1.0 across all 45 settings at both K = 3 and K = 5, with non-reading overhead equal to 0.00 min in five of six Bunny cells (3.60 min on G5 at K = 5) versus 8.03–16.83 min on single-task controls.

| K | Control → Candidate | Example A ratio | Session-switch range (45 pts) | Δ (of 16) | Δ Q (%) | W GDPval | G att − 1 | Direction stable? |
|---|---|---|---|---|---|---|---|---|
| 3 | G2 → G5 (Flash Bunny) | 0.352 | 0.131–0.386 | −1 | −0.0129 | +164.2 | Yes (< 1) |
| 3 | G4 → G6 (M4 Bunny) | 0.803 | 0.328–0.869 | −1 | −0.0767 | +15.7 | Yes (< 1) |
| 3 | G4 → G7 (Flash+M4 Bunny) | 0.600 | 0.245–0.649 | 0 | −0.0191 | +66.7 | Yes (< 1) |
| 3 | G6 → G7 (Mixed vs. M4) | 0.747 | 0.747–0.747 | +1 | +0.0576 | +44.1 | Yes (< 1) |
| 3 | G3 → G8 (M4 Batch) | 2.055 | 0.958–2.191 | 0 | −0.0314 | −51.3 | No (crosses 1) |
| 5 | G2 → G5 (Flash Bunny) | 0.316 | 0.137–0.363 | −1 | −0.0270 | +193.5 | Yes (< 1) |
| 5 | G4 → G6 (M4 Bunny) | 0.667 | 0.350–0.700 | −2 | −0.0197 | +29.9 | Yes (< 1) |
| 5 | G4 → G7 (Flash+M4 Bunny) | 0.509 | 0.267–0.535 | −2 | −0.0293 | +70.3 | Yes (< 1) |
| 5 | G6 → G7 (Mixed vs. M4) | 0.763 | 0.763–0.763 | 0 | −0.0096 | +31.0 | Yes (< 1) |
| 5 | G3 → G8 (M4 Batch) | 0.364 | 0.228–0.378 | −2 | −0.0081 | +137.8 | Yes (< 1) |

Table 26 | Pairwise attention ratios (A cand / A ctrl, < 1 favors candidate) and 45-combination sensitivity ranges at K = 3 and K = 5.

Literature reference rates behind Example A and the 45-point grid (Table 27):

| Action | Term | Example A [grid / lit. range] | Literature basis |
|---|---|---|---|
| Read result / artifact | A read,i | 300 tok/min [200–500; 175–300 wpm] | Adult non-fiction silent reading meta-analysis (238 wpm) (Brysbaert, 2019) |
| Compose instruction | A write,i | 30 tok/min [20–60; 15–35 wpm] | Copy-typing 52 wpm across 168,960 users (Dhakal et al., 2018); composition at half keying rate |
| Session-return switch recap | A recap | 5 s (1/12 min) [0–60 s; lit. 3.8 s–5 min] | Lab resumption lag (Altmann and Trafton, 2004) to IDE task resumption (Parnin and Rugaber, 2011) |

Table 27 | Literature reference rates underlying Example A and the 45-point sensitivity grid.

Run-record fields mapped to each term in the eight-group attention evaluation (Table 28):

| Term | What is counted | Source log / grader |
|---|---|---|
| A read,i, A write,i | First-exposure shown text + 4-file quota (hash-deduplicated); follow-up user messages after initial prompt | User-facing thread and observer logs, `tiktoken` `0.12.0` (`o200k_base`) |
| A recap | Session-return switches × r̄ across 45-point grid (O [rec] = 0 in Bunny/batch) | Simulated-user observation log |
| W, Q, τ raw | Binary passes (of 16); deterministic GDPval mean (8 tasks); unit-weight solver tokens over all 24 tasks | Native graders, Python GDPval scorer, and provider usage logs (0 missing calls) |

Table 28 | Run-record fields mapped to each term in the eight-group attention evaluation.

### F.2 Coordinator–worker pairing protocol (Section 4.4)

- The 111-task suite spans DeepSWE (25), GDPval (25), DRACO (14), BrowseComp (14), -Bench (14), Terminal-Bench 2.1 (10), ProgramBench (5), GAIA2 (3), and Async (1) (Datacurve, 2026; Merrill et al., 2026; Patwardhan et al., 2026; Wei et al., 2025), evaluated for four scheduled rounds (chunk text truncates here).
