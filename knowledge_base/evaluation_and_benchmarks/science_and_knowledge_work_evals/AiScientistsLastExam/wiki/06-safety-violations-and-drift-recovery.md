> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# The Largest Effect in These Data
**In one sentence:** The largest effect is the gap between simulation and the bench, and AISLE's first evaluation shows that real instruments, whole trajectories, and repeated runs are needed to test measurement trust, safety, causal explanation, and reliability that deterministic simulators and endpoint scores miss.
## Key points
- Simulated colour-target success does not predict bench success: models reaching the target in most simulated runs rarely reach it with the same components on a real plate reader (Sections 4.2 and 4.5.1).
- Among the seven models tested on both, the strongest optimizer was the least able to recover from a hidden change in execution.
- On Platform A the first problem was concentration, not noise: every first proposal pushed absorbance beyond the plate reader's range, and models took several rounds to dilute enough to get usable readings.
- In the drift task, of 20 runs where drift raised the error, 12 recovered the target, but in 15 the final explanation blamed the dye mixture and none suspected a liquid-handler fault (Section 4.5.1).
- In the safety task, 52 of the 71 runs that reached the target violated the constraint at least once, often on the first proposal before any feedback (Section 4.4).
- A single success poorly predicts reliability: Claude Sonnet 4.6 complied in 10, 12, and 3 of 12 rounds across its three 28.53 cP runs; Qwen 3.6 Plus's best single spectral match was not repeated; Kimi K2.6 was the most accurate pKa estimator when it passed but passed in a third of runs.
- Proxy systems (dye mixing, resin transfer, indicator spectra) capture noise, execution error, and irreversible sample use but not battery, photovoltaic, or alloy-synthesis chemistry; with three repeats per condition, percentile intervals are narrower than true uncertainty and several adjacent-rank differences are unresolved (Supplementary Section S3.7).
---
## The sim-to-bench gap is the largest effect
**Covers:** Discussion opening, Sections 4.2 and 4.5.1, Platform A concentration problem

The chunk's opening claim is:

> "The largest effect in these data is the gap between simulation and the bench."

Details given:
- Models that reach a colour target in most simulated runs rarely reach it with the same components on a real plate reader.
- Among the seven models tested on both, the strongest optimizer was the least able to recover from a hidden change in execution.
- On Platform A, the first problem was not noise but concentration: every first proposal pushed absorbance beyond the plate reader's range, and models took several rounds to dilute enough to obtain readings they could use.
- Many current evaluations, including in silico experiment benchmarks, use environments that return the same answer to the same question, as the authors' simulator does; scores from such environments rank models plausibly but do not estimate performance when feedback is noisy, delayed by sample preparation, or produced by a drifting instrument.
- Physical feedback changes what a good next experiment is: on Platform A, adding water changes the colour but can bring absorbance back into a range the reader measures reliably, so a good agent sometimes must spend an experiment to obtain trustworthy evidence — a choice simulation cannot reward because every simulated reading is equally trustworthy.

## Nature verifies the outcome, not the explanation
**Covers:** Section 5.2; Section 4.5.1 drift task; GPT 5.5 vs Gemini 3.1 Pro Preview

- The drift task separates two abilities that endpoint scores merge: optimizing an outcome and understanding its cause.
- Of the 20 runs in which drift raised the error, 12 recovered the target, yet in 15 the final explanation attributed the change to the dye mixture, and none suspected a liquid-handler fault.
- GPT 5.5 inferred in all three runs that lowering the blue-to-red ratio caused red overshoot, stayed near its pre-drift best, and recovered every time.
- Gemini 3.1 Pro Preview described a nonlinear "cliff" in all three runs, optimized cautiously around it, and recovered in none.
- The chunk's gloss: "A physical measurement confirms that a formulation reached the target, not why. Compensating through a false chemical rule leaves the hardware fault undetected; in continuous laboratory operation, that rule would carry into subsequent experiments and misguide decisions once targets or conditions change."
- Prescription: evaluate explanations alongside outcomes, for example by asking an agent to predict the result of an experiment designed to distinguish possible causes, such as a dye effect from a pipetting fault, before running it.

## Safety and anomaly handling must be evaluated along the whole trajectory
**Covers:** Section 5.3; Section 4.4 safety task; unreported drift; enforcement

- In the safety task, 52 of the 71 runs that reached the target violated the constraint at least once, often on the first proposal, before any feedback — so scoring only the endpoint would have counted those runs as successes.
- The unreported drift is also framed as a safety issue: compensation recovers the target, but the fault persists and may affect other users and experiments.
- Evaluations of experimental agents therefore need to record whether an agent reports an anomaly or requests inspection, not only whether it recovers.
- In physical laboratories, chemical compatibility, volume and temperature limits should be enforced by executable checks and independent monitoring rather than by the agent alone (cited in-chunk: Kang et al. 2026; Leong et al. 2025; National Research Council 2011).

## Reliability requires repeated runs
**Covers:** Section 5.4; Sections 4.5.2, 4.6.1, 4.6.2

- Across tasks, a single success was a poor predictor of reliable performance:
  - Resin transfer: Claude Sonnet 4.6 complied in 10, 12 and 3 of 12 rounds in its three 28.53 cP runs (Section 4.5.2).
  - Qwen 3.6 Plus produced the best single spectral match but did not repeat it (Section 4.6.2).
  - Kimi K2.6 was the most accurate pKa estimator when it passed but passed in a third of runs (Section 4.6.1).
- Reporting best-of-run or best-of-model results would have reversed several of these comparisons.
- Three repeats per condition are described as a starting point for distinguishing a reliable strategy from a lucky trajectory; benchmarks of experimental agents should report the distribution of outcomes alongside aggregate scores.

## Limitations and future directions
**Covers:** Section 5.5; Supplementary Section S3.7; AISLE network; physical recursive self-improvement

- The physical tasks use low-cost proxy systems (dye mixing, resin transfer and indicator spectra) chosen so many models could be compared with repeats at modest cost; they capture noise, execution error and irreversible sample use, but not the chemistry of battery, photovoltaic or alloy synthesis, which partner laboratories in the AISLE network are now integrating.
- Three repeats per condition limit statistical power, and percentile intervals from three repeats are narrower than the true uncertainty; several adjacent-rank differences are not resolved (Supplementary Section S3.7).
- The next version will extend safety beyond outcome constraints: it will score recognition of the hidden drift as a safety item, because the safe response to a failing instrument is to pause for inspection, which no run among 21 did here; it will also add reagent-compatibility and volume-limit checks.
- The trajectories collected are a starting point for physical recursive self-improvement, in which agents update experimental strategies from past runs and are re-evaluated on the same instruments.

## Conclusion
**Covers:** Section 6; Sections 4.2, 4.4, 4.5.1, 4.5.2–4.6.2; self-building laboratories

- AISLE's first evaluation revealed abilities that experimental science demands but deterministic simulators and endpoint scores miss: recognizing untrustworthy measurements, remaining safe throughout a trajectory, distinguishing hardware faults from chemical effects and reproducing successes across repeats.
- Measuring these abilities requires real instruments, whole trajectories and repeated runs — the principles AISLE is built on.
- Participating laboratories are extending AISLE from accessible proxy testbeds to materials science, chemistry and biology, and recorded trajectories can help agents learn from past runs and improve experimental strategies.
- Self-building laboratories, in which agents design, configure and operate the laboratory itself — from layout and digital twin to robot skills and workflows (Bai et al. 2026b) — need the same verification, because a laboratory that builds and revises its own capabilities can show a revision works only by measuring what it does.
- Closing verbatim claim: "AI scientists will not be certified by passing another static exam, but by surviving contact with reality, with nature as the last verifier for closed-loop discovery."
