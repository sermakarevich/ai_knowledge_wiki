[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Terminal-Bench Hard Results
**In one sentence:** This chunk reports that RSR-first initialization remains stronger at observed common local steps, documents training/evaluation separation and provenance limits, gives full-source versus displayed-window training diagnostics, shows five-stage auxiliary evaluation with continued LHTB gains and an SWR100 plateau, and traces qualitative drift and Rust–C trajectory evolution.
## Key points
- RSR-first initialization remains stronger at the observed common local steps, with Figure 13 joining measured success rates without smoothing or imputation and aligning local steps by update counts rather than total compute.
- The nominal training pool contains 2,400 semantic-verifier tasks and 600 supplementary tasks, with SWR100 evaluation tasks not overlapping the training pool.
- Stratification uses 468 benchmark–task pairs across six suites, with frozen display cutoffs approximately 0.37, 0.51, and 0.69, and a four-suite subset of 322 pairs split 118 Easy, 106 Medium, 57 Hard, and 41 Extreme.
- Full RPR-1 source exports contain 33 binary-reward, 48 dense-reward, 38 turn-count, and 32 log-probability observations versus only the first 30 of each shown in Figure 7, with full-export binary reward 0.27 to 0.41 and displayed-prefix binary reward 0.27 to 0.42.
- Five-stage auxiliary evaluation across Base, RSR-1, RPR-1 at step 20, RSR-2, and RPR-2 at step 18 gives LHTB process rewards of 0.21, 0.29, 0.30, 0.31, and 0.37 with strict completions 0/46, 0/46, 2/46, 4/46, and 5/46, and SWR100 success of 3.00%, 5.00%, 6.00%, 6.00%, and 6.00%.
- Table 5 proposes only prospective component-specific controls for credit assignment, reward evolution, critic handoff, RSR supervision, and recursive schedule, not measured effect estimates.
- Qualitative cases comprise 11 embedding-drift trials including one incompletely scored timeout and ten Rust–C trials, with drift checker completion 81.82%, 96.97%, 100.00%, 100.00%, and 100.00% and Rust–C checker means 50.00%, 50.00%, 75.00%, 100.00%, and 100.00% across the five stages.
---
## Terminal-Bench Hard retained-stage fragment
**Covers:** Terminal-Bench Hard table fragment and retained-stage comparison

The chunk header is:

> **Terminal-Bench Hard**
> 100.00

The retained-stage comparison tables are garbled in extraction but preserve these values:

| Suite | Extracted entries |
|---|---|
| Terminal-Bench 4.0 | ~~17.46~~ **19.84**; ~~16.67~~; 0.00, ~~6.10~~ |
| Terminal-Bench 3.0 | **15.00**, ~~16.95~~; ~~14.29~~; 0.00, ~~6.80~~ |
| Terminal-Bench 2.1 | ~~86.52 86.52~~; ~~70.10~~ **77.53**; 51.70 |
| Terminal-Bench Hard | ~~69.50~~ **76.00 79.00**; **54.00**; 31.00 |

Additional extracted axis fragments paired with the comparison are 100.00, 50.00, 0.00, 0.40, 0.20, 0.00, 20.00, 10.00, 0.00, 10.00, 5.00, 0.00, plus labels `RPR-1: step 20`, `RSR-2`, `LHTB`, `Base`, `RSR-1`, `SWR100`, `RPR-2: Long-Reward s18 (Final)`, `Final checkpoint reference`, and `Annotations: completed / total tasks`.

## Figure 13: RSR-first initialization comparison
**Covers:** Figure 13

> **Figure 13:** **RSR-first initialization remains stronger at the observed common local steps.**

- The blue starting diamond marks RSR-1, filled blue circles mark intermediate RPR observations, and the blue star marks retained step 20; gray squares trace PPO from its own measured initialization.
- Every observed point has a numerical label.
- Lines join measured success rates without smoothing or imputation.
- Local steps align update counts rather than total compute because RSR-first refinement also incurs discovery and supervised-rewriting costs.
- Historical repeat protocols require reconciliation before treating the comparison as uniformly matched.

## F Data Coverage and Prospective Controlled Comparisons
**Covers:** Section F

**Training and evaluation separation.**

- The nominal training pool contains 2,400 semantic-verifier tasks and 600 supplementary tasks.
- SWR100 evaluation tasks do not overlap with this training pool.
- Reproduction additionally requires category frequencies, task and repository manifests, workflow-variant mappings, and sampling weights so that exposure and broader source reuse can be inspected.
- Controlled tests should preserve protected verifiers, match task exposure and training conditions, and measure strict success independently of shaped reward.

**Structural-proxy definitions and aggregation.**

- The fixed strata in Figure 10 are constructed from 468 benchmark–task pairs across six suites.
- Checker scale is the larger of the extracted checker count and the number of distinct static test functions.
- File footprint counts data, tests, environment files, and reference artifacts rather than files repaired by the agent.
- Instruction length is measured in characters rather than tokens.
- These proxies measure structural complexity rather than a universal scale of cognitive difficulty.
- Missing structural fields are assigned zero, which can underestimate incompletely documented tasks.
- The frozen cutoffs are approximately 0.37, 0.51, and 0.69 for display; assignments use the full-precision thresholds preserved in the structured difficulty-stratification records and place ties in the lower stratum.
- The four-suite subset contains 322 benchmark–task pairs: 118 Easy, 106 Medium, 57 Hard, and 41 Extreme.
- Scores average full-pass indicators over each task's regular repeats and then weight tasks equally.
- Existing attempts without a reward count as failures in this analysis.
- The Terminal-Bench 2.1 RSR-1 analysis substitutes an alternative retained evaluation report for the originally designated evaluation, which is unavailable.
- The RPR-2 stratum scores use the corresponding retained evaluation report; its checkpoint identity has not been independently reconciled with the retained step-18 Terminal-RSI-27B checkpoint.
- These provenance constraints and task-weighted aggregation distinguish the stratified analysis from the primary suite-level comparison.

**Table 5: prospective controls.**

> **Table 5:** **Component-specific controls are needed for mechanistic attribution.**

- These are prospective experiments rather than measured effect estimates.
- Comparisons should match task streams, initialization, effective budgets, and repeated training seeds, while recording terminal reasons and strict success.

| Component | Comparison | Primary diagnostic |
|---|---|---|
| Credit assignment | Generated-token GAE; skip-only; TB-GAE, with matched rewards and terminal/chunk boundaries | Horizon-stratified advantage or gradient variance; strict success; boundary correctness |
| Reward evolution | FDR; saturation-only; success-offset-only; full SPR, with family calibration varied separately | Strict success; early failure; reward calibration |
| Critic handoff | Inherit/reset crossed with warmup under matched calibration budgets | Value calibration; update norms; strict success |
| RSR supervision | Cleaned native replay; uncleaned replay; fixed teacher, with matched supervision budgets | Replay validity; leakage; solution coverage |
| Recursive schedule | Continued RPR; rollback; alternating RSR and RPR, including discovery, SFT, and RL costs | Worst-suite retention under predefined validation rules and matched total compute |

## G Supplementary Training Diagnostics
**Covers:** Section G

**Full source coverage versus the displayed window.**

- RPR-1 source exports contain 33 binary-reward, 48 dense-reward, 38 turn-count, and 32 training–rollout log-probability observations.
- Figure 7 displays the first 30 observations of each series in their original 1-based export order.
- The remaining 3, 18, 8, and 2 observations remain in the source record but lie outside the displayed window.
- Across the full exports, raw binary-reward endpoints increase from 0.27 to 0.41 and dense-reward endpoints from 0.10 to 0.20, while interaction lengths range from 25 to 182 turns.
- The 30-point display changes raw binary reward from 0.27 to 0.42 and dense reward from 0.10 to 0.18, with interaction lengths between 25 and 105 turns.
- The raw log-probability gap ranges from 4.66 × 10−3 to 4.98 × 10−3 in both the full export and displayed prefix.
- Original numerical precision is retained in the source logs.

**Coordinate construction and restart provenance.**

- RPR-1 uses display coordinate t = 20 i / 30 for export index i = 1, ..., 30, with no sample at the origin.
- The mismatch log concatenates 17 initial observations at original training steps 4–20 and 15 resumed observations at steps 20–34; its displayed prefix retains all 17 initial and the first 13 resumed records, including both step-20 entries.
- The causal trailing mean uses the current observation and up to four preceding observations, without resetting at the restart boundary.
- No records are merged or interpolated.

**RPR-2 metric clocks and reward scales.**

- Figure 8 includes all 16 SPR reward observations at rollout steps 4–19, all 17 FDR reward observations at steps 4–20, and all 21 turn-count observations per setting at export steps 0–85.
- The historical FDR export labels interchange the metric names.
- Reward and interaction-count series are identified from the recorded column semantics rather than the export labels, preserving the original observations.
- Reward and turn-count clocks remain separate, without synchronization, interpolation, or extrapolation.
- Each series uses its own causal mean over up to five equally weighted observations despite uneven step spacing.

## Figure 14: Five-stage auxiliary evaluation
**Covers:** Figure 14

> **Figure 14:** **Five-stage auxiliary evaluation shows continued LHTB gains and an SWR100 plateau.**

- Blue-shaded bars follow Base, RSR-1, RPR-1 at step 20, RSR-2, and RPR-2 at step 18.
- Dashed references mark the same final Terminal-RSI-27B checkpoint rather than per-suite maxima.
- LHTB bar heights encode process rewards of 0.21, 0.29, 0.30, 0.31, and 0.37, with separate strict-completion entries of 0/46, 0/46, 2/46, 4/46, and 5/46.
- SWR100 success is 3.00%, 5.00%, 6.00%, 6.00%, and 6.00%.
- All checkpoints share the 27B backbone; values come from the stage ledger without imputation.
- Appendix E distinguishes compact completion entries from run-level aggregation.

## H Qualitative Case Studies and Trajectory Evolution
**Covers:** Section H

- The case report contains 11 embedding-drift trials, including one incompletely scored timeout, and ten Rust–C evaluator trials across Base, RSR-1, RPR-1, RSR-2, and RPR-2.
- The final-stage checkpoint is Terminal-RSI-27B.
- For each task, the two RPR-2 trials have distinct paths and event records from the two RSR-2 trials and independently pass their own protected verifier checks.
- Figures 15 and 16 therefore use separately recorded fifth-stage evaluations.

**Metric and sampling unit.**

- For fixed checker set V and fully scored repeats Ok at stage k, the chunk defines the checker-level mean pass fraction and displays 100 × p̄k percent.
- This average differs from benchmark task success, terminal reward, and either shaped training reward.
- Drift monitoring has one, three, two, two, and two fully scored repeats across the five stages, with zero, two, two, two, and two fully passing repeats, respectively.
- One additional Base trial times out without complete verifier coverage and is excluded from the checker mean.
- Drift-monitor checker completion is 81.82%, 96.97%, 100.00%, 100.00%, and 100.00%.
- The Rust–C task has two gates and two scored repeats per stage, with zero, zero, one, two, and two fully passing repeats and checker means of 50.00%, 50.00%, 75.00%, 100.00%, and 100.00%.
- The 75.00% mean combines one half-passing and one fully passing attempt.
- Missing verifier scores are excluded from this checker-level analysis rather than imputed as zero; these case repeats are not the Mean@3 benchmark protocol.

**Build closure versus exact-output equivalence.**

- The Rust–C task requires an automatically built executable wrapper and exact output agreement with a hidden reference under fuzz testing.
- Base and RSR-1 pass the wrapper gate but disagree with the reference on exact formatting of an integer-valued quotient: the output omits the decimal suffix expected by the reference.
- This mismatch concerns output formatting rather than a demonstrated missing ABI symbol or segmentation fault.
- One RPR-1 repeat passes ten local differential comparisons but later fails exact agreement between decimal and scientific notation.
- Another RPR-1 repeat tests exponent notation and large integers and passes both terminal gates.
- Selected RSR-2 observations establish a static executable, automatic musl-target rebuilding, a single-expression interface, and separation of build diagnostics from result output.
- Both RSR-2 repeats pass the protected wrapper and fuzz-equivalence gates.
- The RPR-2 record shows audio-tool discovery in E1–2, toolchain inspection in E10, and new implementation files in E11.
- The C source defines expression nodes, recursive evaluation, and deallocation; the build uses `-fPIC` and a static C archive, Rust declares the foreign functions, and the wrapper requests the musl target.
