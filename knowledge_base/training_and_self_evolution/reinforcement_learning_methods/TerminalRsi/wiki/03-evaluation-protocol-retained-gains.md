> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evaluation Protocol, Retained-Stage Gains, and Training Dynamics
**In one sentence:** Retained RSR/RPR stages lift equal-weight mean success across Terminal-Bench 4.0, 3.0, 2.1 and Hard from 20.68% to 50.58%, with final checkpoint Terminal-RSI-27B at 19.84% / 86.52% / 16.95% / 79.00% under a Mean@3 protocol, while discarded continuations expose cross-suite tradeoffs that favor strict-success monitoring over reward alone.
## Key points
- LHTB filters 120 candidate projects to 46 tasks with reference solutions and hidden tests, using weighted subtask grading and hidden stress cases; the chunk reports mean process reward and strict completion at score 1.00, not the 0.95 near-completion threshold.
- The SWR benchmark derives six variants from each of 500 executable workflows spanning 46 families and six domains, distinct from the 2,400-plus-600 training mixture; SWR100 tests 100 reconstructions against hidden semantic configurations, structural checks, and anti-shortcut checks.
- Evaluation uses three independent runs per retained stage checkpoint per benchmark reporting the arithmetic mean (Mean@3), with temperature 0.60 and top-p = 0.95, at most 8,192 output tokens per turn, 96,000 input tokens per call, up to 100,000 turns, and proactive summarization at 32,000 accumulated tokens.
- RPR-1 improves over RSR-1 by 7.43, 7.49, 10.57, and 15.50 percentage points on Terminal-Bench 2.1, 3.0, 4.0, and Hard, and RSR-2 adds 8.99, 0.71, 0.79, and 6.50 points on those suites, reaching final Terminal-RSI-27B scores of 19.84%, 86.52%, 16.95%, and 79.00%.
- Equal-weight mean success across the four Terminal-Bench suites progresses 20.68%, 34.25%, 44.50%, 48.75%, and 50.58%, leaving a final failure complement of 49.42% versus 79.33% at Base and 65.75% at RSR-1 (reductions of 29.90 and 16.33 points, or 37.70% and 24.83% relative), excluding SWR100 and LHTB and not task-weighted.
- At local step 20, RPR-1 exceeds Direct PPO by 29.22, 12.86, 16.67, and 30.50 percentage points on Terminal-Bench 2.1, 3.0, 4.0, and Hard, while Direct PPO records no Terminal-Bench 4.0 success at steps 5, 10, 15, and 20.
- Cross-suite continuations regress: after retained RPR-1 step 20, Terminal-Bench 4.0 falls from 16.67% to 11.11% at step 35 while 2.1 rises to 78.95%, and ordinary FDR RPR-2 falls from 17.46% at step 6 to 11.11% at step 10 on 4.0, whereas the retained SPR Long-Reward checkpoint reaches 19.84% and 86.52% before losing 2.66, 2.38, and 3.00 points on 3.0, 4.0, and Hard by step 20.
- RPR-1 first-to-last five-observation means rise from 0.11 to 0.16 for dense reward, 0.29 to 0.41 for binary reward, and 50.00 to 84.80 turns, while RPR-2 diverges by setting (FDR: 0.45 to 0.48 dense and 75.80 to 61.40 turns; SPR: 0.50 to 0.53 and 83.80 to 116.80), with a training–inference log-probability gap of 4.66×10<sup>-3</sup> to 4.98×10<sup>-3</sup>.
---
## Benchmarks and evaluation protocol
**Covers:** Evaluation protocol through Section 3.3 (retained stages, checkpoint comparison, and RPR-1/RPR-2 training signals; critic section truncated in chunk).

- LHTB: "filters 120 candidate projects to 46 tasks with reference solutions and hidden tests; broken projects require multi-turn repair across long dependency chains, with weighted subtask grading and hidden stress cases."
- LHTB reporting: "mean process reward and strict completion at score 1.00, not the 0.95 near-completion threshold."
- SWR construction: "derives six variants from each of 500 executable workflows spanning 46 families and six domains; this construction is distinct from our 2,400-plus-600 training mixture."
- SWR100: "tests 100 reconstructions from public input–output examples against hidden semantic configurations, structural checks, and anti-shortcut checks."
- Runs: "Each retained stage checkpoint is evaluated on each benchmark in three independent runs, reporting their arithmetic mean (Mean@3), not pass@3 or a union of solved tasks."
- LHTB notation: "mean strictly completed tasks/46."
- Sampling and limits:

| Setting | Value in chunk |
|---|---|
| Temperature / top-p | 0.60 / 0.95 |
| Max output tokens per turn | 8,192 |
| Max input tokens per call | 96,000 |
| Max turns permitted | 100,000 (subject to benchmark termination and time limits) |
| Proactive summarization trigger | 32,000 accumulated tokens, compressing prior context; "it is not a terminal event" |

## Frontier comparison on Terminal-Bench 4.0 and 2.1
- Verbatim framing: "**Comparison** **with** **reference** **models.** In Figure 4, Terminal-RSI-27B scores 19.84% on Terminal-Bench 4.0" and "On Terminal Bench 2.1, its 86.52% exceeds the listed 85.40% for GPT".
- Chunk's reference-table figures (garbled OCR, ordered as listed): Terminal-Bench 4.0 panel lists GPT-6 Astra, Claude Opus 5, GPT-6 Sol, Claude Haiku 5.5, GPT-5.6 Sol, Terminal-RSI-27B (19.84%), Gemini 3.8 Flash (19.70% in prose), DeepSeek V4 Pro (14.60% in prose), Kimi K3, and DeepSeek V4 Flash 0731; Terminal-Bench 2.1 panel lists values including 89.90%, 87.60%, 87.60%, 87.30%, 86.52%, 85.40%, 85.00%, 83.90%, 78.70%, and 78.70%.
- Figure caption (verbatim): "**Figure** **4:** **Performance** **comparison** **between** **Terminal-RSI-27B** **and** **state-of-the-art** **frontier** **models** **on** **terminal** **agent** **task** **benchmarks.** Blue bars highlight the success rate achieved by our proposed Terminal-RSI-27B model, while gray bars present the corresponding scores of all included reference frontier models."
- Caveat preserved from chunk: "benchmark-specific: GPT-6 Sol is higher on Terminal-Bench 4.0, and Gemini 3.8 Flash is higher on Terminal-Bench 2.1. Reference model scores are quoted directly" under standard evaluation practice (sentence truncated in chunk).

## Retained stages and initialization order (Section 3.2)
- Verbatim claim: "**Both** **rewrite** **and** **refinement** **stages** **improve** **retained** **performance.** Table 2 uses one shared checkpoint across Terminal-Bench 4.0, Terminal-Bench 2.1, Terminal-Bench 3.0 and Terminal-Bench Hard four benchmarks per stage."
- Stage deltas (percentage points, order Terminal-Bench 2.1, 3.0, 4.0, Hard):

| Transition | 2.1 | 3.0 | 4.0 | Hard |
|---|---|---|---|---|
| RPR-1 over RSR-1 | 7.43 | 7.49 | 10.57 | 15.50 |
| RSR-2 adds | 8.99 | 0.71 | 0.79 | 6.50 |

- Final RPR-2 checkpoint "**Terminal-RSI-27B** yields **19.84%** on **Terminal-Bench** **4.0**, **86.52%** on **Terminal-Bench** **2.1**, **16.95%** on **Terminal-Bench** **3.0**, and **79.00%** on **Terminal-Bench** **Hard**."
- Mean progression (verbatim): "**Mean** **success** **advances** **through** **both** **cycles.**" and "Success progresses through 20.68%, 34.25%, 44.50%, 48.75%, and **50.58%**."
- Failure complement: "The final failure complement is 49.42%, versus 79.33% at Base and 65.75% at RSR-1. Computed before rounding, these reductions are **29.90** and **16.33** percentage points, or 37.70% and 24.83% relative to initial failure. This suite mean excludes SWR100 and LHTB and is not task-weighted."

![Mean Success Progression across Terminal-Bench 4.0, 3.0, 2.1, and Hard, rising from 20.68% to 50.58%](images/source-p8-1.png)

- Figure caption (verbatim): "**Figure** **5:** **Mean** **Success** **Progression.** Evaluation across Terminal-Bench 4.0, 3.0, 2.1, and Hard yields an equal-weight success mean rising from 20.68% to **50.58%**. The vertical axis spans 10.00%–60.00%."
- RSR-first vs direct PPO (verbatim): "**RSR-first** **outperforms** **direct** **PPO** **in** **this** **setting.**" with "At local step 20, RPR-1 exceeds Direct PPO by 29.22, 12.86, 16.67, and 30.50 percentage points on Terminal-Bench 2.1, 3.0, 4.0, and Hard. Direct PPO records no Terminal-Bench 4.0 success at steps 5, 10, 15, and 20." The chunk adds "TMax demonstrates direct optimization without SFT on capable bases in another setting [16]."

## Training dynamics and checkpoint comparison (Section 3.3)
- Shared-checkpoint rule (verbatim): "**Shared-checkpoint** **retention** **balances** **nonmonotonic,** **benchmark-dependent** **changes.**" with "Figure 6 includes all 30 observations per Terminal-Bench suite: Direct PPO, the discarded RPR-1 continuation, ordinary RPR-2, and Long-Reward RPR-2 through step 20. The phase-ordinal axis aligns local steps without merging branches or equating total compute. All final results use the same checkpoint."
- Caption (verbatim): "**Figure** **6:** **Retained** **gains** **coexist** **with** **benchmark-dependent** **regressions.** Diamonds denote RSR, stars retained RPR, and gray branches discarded alternatives; the larger final star marks Terminal-RSI-27B at RPR-2 step 18. Values are success (%): retained stages use Mean@3, while the separate PPO control retains its historical protocol (Appendix E). Lower panels begin at 40.00% and 25.00%. Stage spacing is ordinal, not equal compute."
- Tradeoffs (verbatim heading: "**Continuations** **expose** **cross-suite** **tradeoffs.**"):
  - "After retained RPR-1 step 20, Terminal-Bench 4.0 falls from 16.67% to 11.11% at step 35, while Terminal-Bench 2.1 rises to 78.95%."
  - "Ordinary FDR RPR-2, initialized from RSR-2, falls from 17.46% at step 6 to 11.11% at step 10 on Terminal-Bench 4.0."
  - "The retained SPR Long-Reward checkpoint instead reaches 19.84%, up 5.55 points from its step 6, and 86.52% on Terminal-Bench 2.1."
  - "At step 18 it exceeds ordinary RPR-2 on three suites but scores 0.19 points lower on Terminal-Bench 3.0."
  - "Long-Reward also regresses: continuing to step 20 preserves Terminal-Bench 2.1 but loses 2.66, 2.38, and 3.00 points on Terminal-Bench 3.0, 4.0, and Hard."
  - "These tradeoffs favor cross-suite strict-success monitoring over reward alone."
- Clocks (verbatim heading: "**Training** **signals** **retain** **distinct** **clocks.**"): "RPR-1 displays the first 30 observations per metric at t = 20 i/30, i = 1, ..., 30, with no origin sample. Training traces use causal means of up to five observations without resetting at the mismatch-log restart. RPR-2 retains all reward and turn observations on separate native clocks; Appendix G gives coverage and provenance."

## RPR-1 and RPR-2 reward, length, and critic signals
- RPR-1 (verbatim heading: "**RPR-1** **gains** **accompany** **longer** **interaction.**"): "The first and last five-observation means rise from 0.11 to 0.16 for dense reward, 0.29 to 0.41 for binary reward, and 50.00 to 84.80 turns (Figure 7). These concurrent trends confirm that the policy undertakes progressively thorough multi-turn repairs, reflecting an end-to-end synergy across heterogeneous task regimes."
- Figure 7 caption (verbatim): "**Figure** **7:** **Dense** **and** **binary** **rewards** **rise** **over** **the** **displayed** **RPR-1** **window.** Interaction length varies and train–inference mismatch remains nonzero. Pale traces show raw observations; dark traces show causal means of up to five observations."
- Mismatch: "The absolute training–inference log-probability gap ranges from 4.66×10<sup>-3</sup> to 4.98×10<sup>-3</sup>. The minimal training–inference log-probability discrepancy confirms that the asynchronous pipeline operates within a well-regulated off-policy regime, while moving averages highlight steady, non-oscillating optimization dynamics."
- RPR-2 divergence (verbatim heading: "**RPR-2** **reward** **and** **interaction** **trends** **diverge** **across** **settings.**"): "Under FDR, first-to-last five observation means change from 0.45 to 0.48 for dense reward and 75.80 to 61.40 turns; under SPR, they change from 0.50 to 0.53 and 83.80 to 116.80, respectively. These net trends retain separate clocks and different reward scales. Length alone identifies neither better exploration nor repeated-check exploitation. Fixed-trajectory rescoring directly tests reward allocation (Section 3.4)."

![RPR-2 reward rises under both SPR and FDR settings while interaction length diverges](images/source-p10-1.png)

![RPR-2 interaction-turns panel with separate native clocks for SPR and FDR branches](images/source-p10-2.png)

- Figure 8 caption (verbatim): "**Figure** **8:** **RPR-2** **reward** **rises** **under** **both** **settings,** **while** **interaction** **length** **diverges.** Blue solid curves denote SPR; dark-gray dashed curves denote the FDR branch. Pale traces show raw observations and emphasized curves causal means of up to five observations. Reward and turn panels retain distinct native clocks; different shaping scales are not comparable strict-success rates."
- Critic handoff (chunk truncates mid-sentence): "**Critic** **preparation** **and** **recursive** **handoff.** Explained variance is EV = 1 − Var(G − Vφ)/Var(G), distinct from squared correlation. Figure 9 contains 18 Warm-Up, 17 RPR-1, and 16 RPR-2 observations. Warm-Up rises from" — no further content is present in this chunk.
