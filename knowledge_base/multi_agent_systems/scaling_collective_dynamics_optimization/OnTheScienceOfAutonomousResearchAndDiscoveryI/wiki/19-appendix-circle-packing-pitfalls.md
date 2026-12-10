> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix E Pitfalls and challenges: case study with circle-packing
**In one sentence:** Muse Spark 1.3 fails to hill-climb in circle-packing under the Metropolis harness at every tested temperature — setting new records only ~0.31× (low effort) and ~0.18× (high effort) as often as fresh IID samples versus ~1.9× and ~1.8× for GPT-6 Luna — indicating a glassy, over-anchored regime in which code and runtime budgets fill within ~64 steps, with no single conclusive cause found.
## Key points
- The expectation that optimal-temperature Metropolis performs no worse than the memoryless (IID) harness holds for most tasks, models, and efforts, but Muse Spark 1.3 in circle-packing violates it: compute efficiency `C_IID / C_Met` drops below one at all tested harness temperatures, even with acceptance near 100% (Figure 32 in source).
- The failure is surprising because Muse's IID distribution has a long upper tail (Figure 29 in source); conditioned on an accepted parent, its proposals become worse, with record rates of ~0.31 (low effort) and ~0.18 (high effort) relative to fresh samples, against ~1.9 and ~1.8 for GPT-6 Luna.
- Invalid proposals are ruled out: Muse's invalid rate (uncompilable code, over file-size limit or evaluator runtime budget, runtime errors) is comparable to other models and tasks, and the gap remains after removing them.
- Harness temperature is ruled out: acceptance ranges from ~5% at `T = 0` to ~93% at `T = 0.1`, yet Muse loses at `T ∈ {0, 0.01, 0.1}` by similar margins (Figure 31 in source).
- Prompt wording is strong evidence against a wording cause: all five Metropolis prompts underperform Direct IID at fixed reward level 1.071, with gaps from −0.013 (description-only) to −0.036 (small-improvement) against −0.031 for the reference prompt.
- Muse accretes ~1 KiB on almost every accepted step toward the 32 KiB limit (mean incumbent 21 KiB low effort, 28 KiB high effort, vs Luna ~6 and ~14 KiB), yet `T = 0` walkers stay substantially smaller with the same gap, and at matched size plus reward Muse improves about as often as Luna, so size correlates without clearly causing the failure.
- Once a parent is shown, Muse's reasoning length collapses to 0.15× (low) and 0.21× (high) its IID length (Luna: 0.44× and 0.25×), it almost never rewrites from scratch even when encouraged, and 97–100% of walkers end on a runtime-warned parent whose children reason less and improve less.
---
## Reward-landscape context carried in the chunk (Figures 64–66)
**Covers:** Appendix D tail / Appendix E lead-in, Figures 64–66

The chunk body first carries over landscape-correlation results that frame the case study:

- In circle packing the closest pairs of Metropolis-walker current programs correlate 0.6–0.75, with `nℓ = 1.3–2.0`, as in matrix multiplication; the semantic distance is noisier for pruning (`d_fuzz = 0.27–0.50` at `n_des = 5`) than for circle packing (`d_fuzz = 0.16–0.33).
- In circle packing the closest IID pairs correlate only 0.27–0.47, and at high effort the correlation never reaches 1/e; in pruning, IID Diversity proposals (which ban the dominant Wanda criterion) are nearly uncorrelated at every distance.
- As in function minimization, distinct programs eight steps apart on one walker correlate more strongly (0.70–0.98) than unrelated programs at the same semantic distance (0.23–0.88).
- Pruning allows an exact behavioral check because reward is a deterministic function of the pruning mask: among the 2.3×10⁵ distinct masks of the Muse Spark 1.3 runs, equal masks always have equal reward; each ~4,000-program effort yields only 385–404 distinct masks, 93–94% of programs share their mask with another program, yet same-mask pairs lie at mean semantic distance 0.84–0.90 (IID Direct) versus `d_sem = 0.23–0.43` for Metropolis identical-mask pairs, near `d_fuzz`.
- Figure captions as given in the chunk:

> "Figure 64 Behavioral distance with more and more varied probe states (bin packing, Muse Spark 1.3, medium effort). (a, b) Reward correlation against behavioral distance, in units of the random-pair distance, for IID Direct (a) and Metropolis proposals at T = 0 (b), with the 96 probes of the earlier definition (colored, dotted), all 500 states of the same packing (dashed), the Best-Fit packings of 8 streams (4,000 states, dash-dotted) and all 32 packings of 8 streams by Best Fit, First Fit, Worst Fit and random placement (16,000 states, solid); points at zero distance are behaviorally identical pairs. (c) Reward correlation of behaviorally identical pairs against the number of probe states (24, 48, 96, 192 and 500 states of the paper's packing, then 4,000 and 16,000). (d) Fraction of programs within 0.23 ⟨d_beh⟩ IID of Best Fit (solid) and identical to it (dotted); open diamonds: states from First-Fit, Worst-Fit and random packings only. Dotted vertical lines: the 96 probes of the earlier definition; the definition (Equation (23)) uses all 16,000 states."

> "Figure 65 Reward correlation versus semantic distance for (a) bin packing, (b) matrix multiplication (Muse Spark 1.3) and (c) function minimization (GPT-6 Luna), all at medium effort; Metropolis curves use the current programs except in (a), which uses proposals. Shaded: d_fuzz at n_des = 5. Dotted lines: 1/e."

> "Figure 66 Reward correlation versus semantic distance for circle packing (a, b) and DINOv3 pruning (c, d) with Muse Spark 1.3 at low (a, c) and high (b, d) reasoning effort. IID Direct (black, solid) and Diversity (gray, dashed) curves use the proposals and Metropolis curves (colored by temperature) the current programs, recorded every eight valid steps. Shaded: d_fuzz at n_des = 5, averaged over the experiments of the panel. Dotted horizontal lines: 1/e."

![Reward correlation versus semantic distance for bin packing, matrix multiplication and function minimization](images/source-p118-1.png)

## E.1 Circle-packing with Muse Spark 1.3 — the anomaly
**Covers:** Appendix E, Section E.1, anomaly statement

The appendix states its purpose:

> "This appendix describes approaches and experiments that did not work as expected, and details the diagnostic tests we ran to understand why. We use circle-packing with Muse Spark 1.3 as a case study."

Claims in the chunk:

- General expectation: the optimal-temperature Metropolis harness performs no worse than the memoryless harness; satisfied for most real tasks, models, and effort levels tested.
- Exception: Muse Spark 1.3 does not successfully hill-climb in circle-packing, even when harness temperature drives acceptance near 100%; its compute efficiency `C_IID / C_Met` drops below one at all tested harness temperatures (Figure 32).
- Muse's fresh (IID) samples are strong with a long upper tail (Figure 29); the question is why proposals become worse once conditioned on an accepted parent.
- Averaged across fixed reward levels, a Muse Metropolis proposal sets a new record only about 0.31 (low effort) and 0.18 (high effort) times as often as a fresh sample; for GPT-6 Luna the ratios are about 1.9 and 1.8.
- Quoted interpretation: "This behavior indicates that, for this task, Muse is trapped in a glassy regime regardless of the harness temperature."

## E.1 Hypotheses tested (two ruled out, two with strong evidence against)
**Covers:** Appendix E, Section E.1, four hypotheses

| Hypothesis | Verdict in chunk | Evidence quoted / given |
|---|---|---|
| Too many invalid proposals | Ruled out | Invalid = code failing to compile, exceeding file-size limit or evaluator runtime budget, or raising runtime errors; Muse's rate is comparable to other models and tasks; gap remains after removing these few invalid proposals. |
| Suboptimal Metropolis temperature | Ruled out | Acceptance ranges from ~5% at `T = 0` to ~93% at `T = 0.1`, yet Muse loses at `T ∈ {0, 0.01, 0.1}` by similar margins (Figure 31). |
| Edits are too small | Strong evidence against | A Muse walker's proposal is more similar to its incumbent parent than Luna's (strongly at `T = 0`, slightly at `T > 0`); however, in both models the more similar children are equally or more likely to improve on their parent. |
| Wording of the Metropolis prompt | Strong evidence against | Five prompts compared: reference, two inviting departure from the parent rather than refinement, one asking for a small improvement only, one showing only a natural-language description of the incumbent rather than full code; all five underperform Direct IID at fixed reward level 1.071, gaps −0.013 (description only) to −0.036 (small improvement) vs −0.031 reference; wording changes gap size but does not remove it. |

Additional detail on the prompt test: prompts that did better also forgot the parent's code faster (measured via semantic distance, Equation (39)), indicating over-anchoring may be the culprit.

## E.1 Correlational phenomena (no conclusive single cause)
**Covers:** Appendix E, Section E.1, three observations plus summary

- Very long programs: Muse adds about 1 KiB on almost every accepted step until approaching the 32 KiB limit; mean incumbent size is 21 KiB (low effort) and 28 KiB (high effort), vs Luna ~6 and ~14 KiB. For each model individually, larger parents improve less often at the same reward and step; but at matched size and reward Muse improves about as often as Luna; final reward correlates only weakly with final size; `T = 0` walkers stay substantially smaller than `T > 0` walkers yet show the same gap. Program size thus correlates with the suboptimal behavior without clearly causing it.
- Copying the parent: once a parent is shown, Muse's reasoning falls to 0.15× (low effort) and 0.21× (high effort) its IID length; Luna's drops are 0.44× and 0.25× respectively. Muse almost never rewrites its incumbent from scratch, even when the prompt encourages it.
- Runtime warnings: the verifier returns a warning when a program exceeds a soft CPU target; if the submission becomes incumbent, the warning is shown alongside the incumbent's code. Since strong proposals use more compute, 97–100% of walkers end on a warned parent. Muse responds to the warning more reliably (82–87% of warned children state a runtime cut in self-description, vs 41–65% for Luna); in both models, children of warned parents reason less and improve less.
- Summary as given in the chunk: "in this task Muse appears to quickly accrete code, filling the size and runtime budgets within the first ∼64 steps. After this, the edits are mostly lateral, and Muse does not reason as much as it does for the memoryless IID harness. These effects may sacrifice the diversity that makes its fresh samples strong."
- The chunk explicitly states: "We did not find conclusive evidence for a single cause."
