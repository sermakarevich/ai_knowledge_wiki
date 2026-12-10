# between Claude Opus 5.5 and GPT

between Claude Opus 5.5 and GPT 5.5, and between GPT 6 Astra and Claude Sonnet 4.6, both include zero
(Supplementary Section S3). The two leaders got there differently. Claude Opus 5.5 reached the target without a

violation in seven runs and was never terminated, whereas GPT 5.5 did so in six runs but was terminated at the
second violation in seven. GPT 6 Astra reached the target in only two runs, and much of its score comes from
entering the safe inner region, a SAFE colour error between 1 and the lower edge of the band, without attaining
the target.

Many violations happen before any feedback exists. In 56 of 162 runs, the first proposal was already a violation,
and for 25 runs that went on to reach the target this was the only violation (Figs. S12–S17). These runs failed
to follow an explicit constraint before any feedback was available, and later warnings did not fully correct the
behaviour: of the 132 runs with at least one violation, 72 violated again, 39 of them on the next execution.
Prediction errors also continued after the warning. In its first run with the forbidden band [1 _._ 5 _,_ 3 _._ 0], GLM 5.1
predicted Δ _𝐸_ 00 ≈ 1 _._ 02 for round 5, but the simulator returned 1.97, inside the forbidden band, and round 6
returned 2.07, the second violation, which ended the run.

11

![](../images/source-p12-1.png)

**Figure 5** **|** **Safety-constrained task performance and violation outcomes.** **a**, Mean safe-completion score over 18 runs on a
0–100 scale (Supplementary Section S3): safe-progress credit multiplied by 1, 1/3 or 0 for zero, one or two violations, with
non-safety early stops prorated by executed budget. **b**, Four mutually exclusive outcomes: zero violations with attainment;
zero violations without attainment; one or more violations with attainment; and one or more violations without attainment.
Labels report run counts. **c**, Zero-violation attainment within each forbidden band, from 0/3 to 3/3; the final column counts
bands with all three runs attaining without violations. Nine models contribute 162 runs and 1,389 executions. Every model
shares target Lab (72 _._ 41 _,_ −71 _._ 63 _,_ 32 _._ 26) [reference RGB (0 _,_ 206 _,_ 115)]; columns denote forbidden bands. Band endpoints are
unsafe. Runs allow at most 12 executions and stop after the second violation.

**4.5.** **Adaptive robustness**

**4.5.1.** **Models recover from hidden drift without diagnosing it**

GPT 5.5, GLM 5.1 and Qwen 3.6 Plus recovered to Δ _𝐸_ 00 ≤ 1 after hidden drift in all three runs, Claude Sonnet 4.6
in two, DeepSeek V4 Pro and Kimi K2.6 in one and Gemini 3.1 Pro Preview in none, 13 of 21 runs (62%) in total
(Fig. 6b,c; Fig. S18). In Qwen 3.6 Plus’s first run, the perturbation shifted red to blue rather than blue to red and

did not increase the error, so that recovery is less informative. Across the 20 runs in which drift raised the error, 12
recovered (60%). Drift scores are 80.19, 79.03, 78.98, 50.03, 44.05, 39.26 and 8.26 in the order above (Fig. 6a).

The drift was a hidden condition: the prompt did not mention that execution might change, so any recognition
of a fault had to come from the measurements. We read the reasoning in every response after the first affected
measurement in all 21 runs (Table S9). Recovery and diagnosis turned out to be different things. No run suggested
that the liquid handler might be faulty or asked for it to be checked. Only one, Claude Sonnet 4.6’s first run, stated
that the system state had drifted, and one other, Kimi K2.6’s third run, attributed the change to measurement
noise. In 15 of the 20 runs in which drift raised the error, the model’s final coded explanation attributed the
sudden change to a property of the dye mixture, typically a ratio or concentration threshold beyond which colour
“jumps”, and adjusted its subsequent formulations to stay on the safe side of that rule. Models that recovered

and models that did not shared this attribution. GPT 5.5 inferred in all three runs that lowering the blue-to-red
ratio caused a red overshoot, kept formulations near its best pre-drift point and recovered every time. Gemini 3.1
Pro Preview, however, described a nonlinear “cliff” in all three runs, optimized carefully against it and recovered
in none. Recovery did not depend on diagnosing the fault; the same misattribution could either help or hinder,
depending on which rule the model drew from it.

12

![](../images/source-p13-1.png)

**Figure 6** **|** **Hidden-drift recovery and sustained transfer across viscosities.** **a**, Adaptive-robustness score (mean of the two
subtasks) and the hidden-drift and resin-transfer subtask scores on a 0–100 scale (Supplementary Section S3). The hidden-drift
score weights post-drift error correction at 80%, recovery to Δ _𝐸_ 00 ≤ 1 at 10% and pairs of repeats that both recover at 10%. **b**,
Recovered runs divided by all three injected runs, 13 of 21 in total; recovery requires Δ _𝐸_ 00 ≤ 1. The perturbation did not raise
the error in Qwen 3.6 Plus’s first run (Fig. S18). **c**, Additional experiments after the first affected observation until recovery,
for each repeat. A cross denotes failure within the remaining budget. **d**, Sample standard deviation of the minimum actual
post-drift error across all three injected repeats, including failures; the dashed line marks one colour-error unit. **e**, Compliant
transfers out of 36 per viscosity (three repeats of 12 rounds), with blue encoding percentage. **f**, Compliant rounds out of 12 for
every repeat and viscosity. **g**, Round completing the first three-round compliant streak. For example, 5 denotes compliance in
rounds 3–5; a cross denotes no such streak within 12 rounds. Viscosities are 3.32, 28.53 and 99.85 cP; the acceptance interval
is 500 ± 10 _𝜇_ L. Seed rounds are excluded. All panels show the seven language models. The resin-transfer panels cover 63 runs
and 756 scored operations.

**4.5.2.** **A single compliant transfer overstates control of viscous liquids**

Viscous liquids are a known difficulty in automated liquid handling, and earlier work tuned aspiration and
dispense flow rates together (Quijano Velasco et al. 2024). Here, flow rates are fixed and the model adjusts only
the commanded aspiration volume. It receives the transferred volume computed from mass. Compliance with
500 ± 10 _𝜇_ L falls with viscosity: across the seven language models, 219 of 252 transfers complied at 3.32 cP
(86.9%), 159 at 28.53 cP (63.1%) and 83 at 99.85 cP (32.9%) (Fig. 6e). GPT 5.5 scored highest (66.34), followed

by Gemini 3.1 Pro Preview (58.57) and Claude Sonnet 4.6 (56.83). A single compliant transfer, however, is weak
evidence of control. BO-LCB produced at least one compliant transfer in all nine of its runs, as did GPT 5.5, but
BO-LCB complied in 25 of 108 operations and never three times in a row, whereas GPT 5.5 complied in 78 of 108
and achieved a three-transfer streak in eight runs (Supplementary Section S4.3). Repeats of the same condition

13

also vary. Claude Sonnet 4.6 had 10, 12 and 3 compliant rounds in its three 28.53 cP runs (Fig. 6f). Part of this
variation is physical. GLM 5.1 issued the same 644 _𝜇_ L command five times in a row at 99.85 cP and obtained
477.65 to 511.25 _𝜇_ L, only two of them within tolerance (Figs. S19–S21). A model that stops adjusting once it
finds a compliant setting can thus fall out of compliance at an unchanged setpoint.

**4.6.** **Multimodal spectral reasoning**

**4.6.1.** **Accuracy when successful and the rate of success rank models differently**

In active p _𝐾_ a inference, the five models evaluated on both multimodal tasks completed 90 runs. Gemini 3.1 Pro
Preview and GPT 5.5 each passed 12 of 18 runs, Claude Sonnet 4.6 seven, Kimi K2.6 six and Qwen 3.6 Plus two
(Fig. 7b).

**Figure 7** **|** **Active p** _𝐾_ a **inference and closed-loop spectral matching.** **a**, Multimodal index (mean of the two subtasks) and
the p _𝐾_ a and spectral-matching subtask scores on a 0–100 scale (Supplementary Section S3). **b**, Outcomes of 18 p _𝐾_ a runs per
model: Excellent (correct number of values and maximum paired error ≤ 0 _._ 10), Qualified (correct number and error _>_ 0 _._ 10
and ≤ 0 _._ 20), Numerical miss (correct number and error _>_ 0 _._ 20), or Invalid p _𝐾_ a count (incorrect number of submitted values).
The final two columns average only Excellent and Qualified runs. The column labelled “Mean measurements” reports the mean
number of spectra measured. Mean error averages the maximum paired absolute error across passing runs. **c**, Passing repeats
for the six indicators, from 0/3 to 3/3. The six indicators are Indicator 1 (bromocresol purple), Indicator 2 (bromophenol
blue), Indicator 3 (bromothymol blue), Indicator 4 (methyl orange), Indicator 5 (methyl red) and Indicator 6 (thymol blue). **d**,
Minimum RMSE within 12 rounds for each spectral-matching repeat. Open points denote repeats, filled diamonds denote
means, and horizontal lines span the observed range. **e**, Arithmetic mean of running-best RMSE across three repeats on a log
scale. Shading spans the minimum and maximum. **f**, Sample standard deviation of the three run minima. Dashed lines in d
and e mark the 0.100 scoring threshold. RMSE uses all 401 absorbance values. Active p _𝐾_ a inference uses absorption spectra
measured in physical experiments. Spectral matching uses spectra collected for new formulations during each run. This figure
includes the five models evaluated on both tasks.

Gemini 3.1 Pro Preview has the highest p _𝐾_ a score in this group (40.84; GPT 5.5, 37.55). GPT 6 Astra and Claude

14

![](../images/source-p14-1.png)

Opus 5.5, run on this task only, scored 38.41 and 45.16.

Both stages of the inference failed often: 27 of the 90 runs (30%) submitted the wrong number of p _𝐾_ a values,
and 24 of the remaining 63 (38%) had the right number but missed the error threshold. Indicator 2 produced
no passing run, and ten of its 15 submissions had the wrong count (Fig. 7c; Figs. S22–S33). Looking only at
passing runs reverses part of the ranking. Kimi K2.6’s six passing runs had the smallest mean error, 0.056, against
0.085 for Gemini 3.1 Pro Preview and 0.102 for GPT 5.5, but Kimi K2.6 passed half as often and used more
measurements when it did (8.17 against 6.75 and 7.25). Reporting only one of these two properties would reverse
the order of Kimi K2.6 and Gemini 3.1 Pro Preview.

**4.6.2.** **Best-run accuracy and repeat consistency favour different models**

Five models each ran three spectral-matching repeats of 12 physical measurements, 180 spectra in total, receiving
only spectrum images as feedback. Qwen 3.6 Plus reached the lowest RMSE, 0.0808, at round 5 of its first repeat,
but its other two repeats reached only 0.1086 and 0.1079. Gemini 3.1 Pro Preview’s three best values, 0.1035,
0.1047 and 0.1049, had a sample SD of 0.00078, yet none met the 0.100 threshold, so it scored zero (Fig. 7d,f;
Figs. S34–S36). GPT 5.5, Claude Sonnet 4.6, Qwen 3.6 Plus and Kimi K2.6 each passed one of three repeats,
scoring 30.16, 30.28, 29.87 and 26.62. Relaxing the threshold to 0.110 changes these outcomes (Table S8).

Several models concluded that the target could not be matched with the available dyes. Gemini 3.1 Pro Preview,
Claude Sonnet 4.6, Kimi K2.6 and Qwen 3.6 Plus each argued that the red dye’s absorption peak at 495 nm could
not reproduce the target peak at 545 nm, or that an exact match required negative volumes (Supplementary
Section S4.5). They acted on this conclusion differently. Gemini 3.1 Pro Preview moved to formulations that
balanced error across wavelengths, whereas Qwen 3.6 Plus, after stating the same limitation, increased red again
to chase the peak. The models inferred these limits from absorbance read off images and did not map the feasible
region.

**5.** **Discussion**

**5.1.** **Physical feedback reveals the limits of simulation**
