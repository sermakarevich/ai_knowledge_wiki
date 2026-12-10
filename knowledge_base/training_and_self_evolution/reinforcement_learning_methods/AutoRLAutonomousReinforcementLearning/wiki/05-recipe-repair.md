[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Effectiveness of Recipe Repair
**In one sentence:** AutoRL sustains training by repairing a flawed recipe online — fixing grader errors and adding KL regularization to turn a 17.11% deficit into a gain — and by breaking through a later performance plateau with staged reward and exploration interventions.
## Key points
- Starting from 65.53%, AutoRL reaches 73.16% at step 64 (+7.63%) while the static-recipe GRPO run drops to 56.05%, a gap of 17.11%.
- AutoRL first reaches its peak at step 58 and matches it at step 64, showing that an initially workable recipe can become unproductive as learning proceeds.
- Four of the six repair interventions target the training grader: option mapping and multipart-answer handling (step 3), reference splitting and multivalue matching (step 6), LaTeX parsing and degree notation (step 10), and whitespace and unit handling (step 38).
- KL regularization is introduced at coefficient 0.001 at step 22 and raised to 0.01 at step 27, constraining policy drift while grader repairs improve the reward signal.
- Repairs are applied inside the running experiment so model state is preserved, combining complementary grader-signal and policy-constraint fixes, attributed to distinct Proposer roles.
- In the Qwen3-4B plateau study, AutoRL reaches 41.58% at step 180, exceeding its plateau maximum of 29.74% by 11.84% and the best static-recipe result of 31.32% by 10.26%.
- The plateau advantage persists at the common endpoint step 190 (37.89% vs 30.26%), with first post-plateau gain at step 135 (32.89% vs 29.21% at step 130) after the step-129 entropy increase to 0.003.
- Plateau interventions proceed from signal diagnosis (step-101 answer-option binding fix, step-136 reference repairs, step-171 certificate binding fix) to exploration control (entropy 0.001 → 0.002 → 0.003 → 0.004 at steps 108/121/129/153, plus −0.02 anti-loop penalty at step 111).
---
## Repair of a degrading recipe (Figure 3)
**Covers:** Effectiveness of recipe repair; Improving rewards and policy updates

As shown in Figure 3, the two runs initially perform similarly but diverge as training proceeds:

| Run | Start | End (step 64) | Change |
|---|---|---|---|
| AutoRL | 65.53% | 73.16% | +7.63% |
| GRPO (Static Recipe) | — | 56.05% | drops |
| Gap at step 64 | — | — | 17.11% |

- AutoRL first reaches its peak at step 58 and matches it at step 64.
- Claim in chunk: "an initially workable recipe can become unproductive as learning proceeds" and "by monitoring the training state and performing continuous diagnosis and revision before training collapse, AutoRL can sustain effective training and improve resource utilization."

Six interventions summarized in the figure:

| Step | Intervention |
|---|---|
| 3 | Fix option mapping and multipart-answer handling in training grader |
| 6 | Reference splitting and multivalue matching in training grader |
| 10 | LaTeX parsing and degree notation improvements |
| 22 | Introduce KL regularization, coefficient 0.001 |
| 27 | Raise KL coefficient to 0.01 |
| 38 | Whitespace and unit handling |

- Grader repairs improve the learning signal; KL regularization constrains policy drift — "complementary aspects of learning, improving the reward signal while constraining policy updates."
- Both are applied "within the running experiment," correcting "the recipe while preserving the model state from which learning continues."
- Chunk attributes the multi-perspective online correction to "the design of Proposers with distinct roles."

## Performance plateau breakthrough (Qwen3-4B, Figure 4)
**Covers:** Section 3.4 Performance Plateau Breakthrough

Setup: AutoRL vs static-recipe GRPO on Qwen3-4B, same model and same initial training/evaluation settings; Figure 4 shows early gains → prolonged plateau → renewed improvement, with raw evaluations (light lines/markers), smoothed averages (dark curves), intervention dashed lines, COLD resumptions from checkpoints 100 and 135 (taking effect at steps 101 and 136), highest raw accuracy starred, and wall-clock time on the upper axis.

Improvement beyond the plateau:

| Metric | Value |
|---|---|
| AutoRL peak (step 180) | 41.58% |
| Plateau maximum | 29.74% |
| Gain over plateau max | +11.84% |
| Best GRPO (Static Recipe) in interval | 31.32% |
| Peak advantage over GRPO | +10.26% |
| Common endpoint step 190: AutoRL | 37.89% |
| Common endpoint step 190: GRPO | 30.26% |

- "The gain is visible both at the peak and at the end of the comparison, indicating that AutoRL can sustain further improvement after an extended period of stagnation."

Intervention sequence during stagnation:

| Step | Change |
|---|---|
| 0–100 | Configuration unchanged; monitoring and discussion continue; an entropy-adjustment proposal is deferred to gather more evidence |
| 101 | Fix answer-option binding in training grader (COLD resume from checkpoint 100; "TRAIN choice binding") |
| 108 | Set entropy coefficient to 0.001 |
| 111 | Add auxiliary penalty −0.02 for incorrect responses satisfying a strict looping criterion ("Anti-loop reward") |
| 121 | Raise entropy coefficient to 0.002 |
| 129 | Raise entropy coefficient to 0.003 |
| 135 | First gain: 32.89%, exceeding plateau max (vs 29.21% at step 130); step-129 entropy increase is the last applied change before this rise |
| 136 | Repair two training references + target repair (COLD resume from checkpoint 135) |
| 153 | Raise entropy coefficient 0.003 → 0.004 ("Entropy boost") |
| 171 | Proof-certificate refinement of answer-option binding ("Reward repair / Certified choice binding") |

- "The sequence moves from diagnosing the learning signal to adjusting exploration, with each decision informed by the current run."
- Post-plateau reading: "stronger exploration may contribute alongside the earlier reward corrections" and plateau escape "may stem from the cumulative benefits of ongoing interventions from multiple perspectives as training progresses."
- Verbatim summary: "a plateau can serve as a starting point for further research, with training signals, repetitive behaviors, and exploration intensity informing testable, actionable improvements."

## Anomaly handling in long training (setup only; chunk truncated)
**Covers:** Section 3.5 Anomaly Handling in Long Training (opening paragraphs; failure/recovery curves cut off in chunk)

- Goal: automating RL supervision requires handling runtime failures and preserving learning accumulated before interruption.
- Testbed: LongCat-Flash-Lite coding-agent run spanning 352.5 hours (~14.7 days), fully asynchronous across 28 × 8 GPUs with an MoE model; up to 400 interaction turns per coding trajectory in the initial configuration, with tool use and code execution.
- Long interactions plus distributed execution and precision-sensitive MoE computations create "a demanding setting for failure diagnosis and recovery."
- Figure 5 (only its axes/header present in chunk) aligns pass@1 evaluations on SWE-related tasks with failure events and resume checkpoints; step-22 dtype repair / step-23 NaN recovery labels are cut off mid-figure, so no recovery outcomes are recorded on this page.
