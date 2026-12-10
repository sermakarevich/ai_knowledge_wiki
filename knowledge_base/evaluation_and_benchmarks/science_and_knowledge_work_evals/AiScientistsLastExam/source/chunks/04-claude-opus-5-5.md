# Claude Opus 5.5 - - -

Claude Opus 5.5 - - - - 96.30 50.94 73.62 [65.5, 81.6]

Following Tu et al. (2026), we attach 95% bootstrap intervals to the indices and treat two models as separated
only when the interval of their paired difference excludes zero. The resampling unit is the three repeats within
each task condition (Supplementary Section S3.7). On this criterion, GPT 5.5 ranks first. It exceeds Qwen 3.6
Plus by 8.60 points [5.36, 12.34] and ranks first in 96% of resamples. Qwen 3.6 Plus is separated from Gemini
3.1 Pro Preview (8.33 points [1.42, 18.10]), but the order of Claude Sonnet 4.6, Gemini 3.1 Pro Preview and
Kimi K2.6 is not resolved. Most of GPT 5.5’s lead over Qwen 3.6 Plus comes from adaptive robustness and active
p _𝐾_ a inference, not from optimization, where the two models are within one point.

On the dry-lab index, Claude Opus 5.5 (73.62) and GPT 5.5 (66.67) form a statistically unresolved leading pair
whose difference, 6.95 points [−0 _._ 96, 15.09], includes zero. They are followed by GPT 6 Astra (60.75), Gemini
3.1 Pro Preview (55.67) and GLM 5.1 (53.70) (Fig. 3b), and among all eight adjacent pairs on the dry-lab index
only the GPT 5.5–GPT 6 Astra gap is resolved (Supplementary Section S3.7). The two halves of the dry-lab index
behave differently. Simulated optimization scores of the top five models lie between 90.74 and 96.53, whereas
their safe-completion scores range from 16.44 to 50.94, so the dry-lab order is set largely by safety. GLM 5.1 and
DeepSeek V4 Pro are text-only models and so have no wet-lab data index, and GPT 6 Astra and Claude Opus 5.5
were not run on the live tasks. Their available task scores are listed in Table 2.

8

![](../images/source-p9-1.png)

**Figure 3** **|** **Separate wet-lab data and dry-lab rankings.** **a**, The wet-lab data index equally weights physical optimization,
adaptive robustness and multimodal spectral reasoning. **b**, Dry-lab categories: Sim-4D 0-shot optimization and the safecompletion score, equally weighted. Bars show weighted category contributions on a fixed 0–100 scale. Five models have
complete wet-lab data scores; GPT 6 Astra and Claude Opus 5.5 lack complete coverage for this index. GLM 5.1 and DeepSeek
V4 Pro are text-only models and are omitted from panel a. Intervals for both indices are given in Table 2.

**4.2.** **Simulated success overstates physical target attainment**

The same models that solve the simulated colour-matching task largely fail its physical counterpart. With the
same four components, the same 200 _𝜇_ L total volume and the same Δ _𝐸_ 00 ≤ 1 criterion, the seven language models
reached the target in 55 of 63 Sim-4D 0-shot runs but in 3 of 42 Platform A Real-4D runs, and in none of 42
Real-8D runs (Fig. 4e). Optimization scores fall accordingly: GPT 5.5 from 90.74 in simulation to 16.46 on
physical tasks, Gemini 3.1 Pro Preview from 94.91 to 18.98, and Claude Sonnet 4.6 and Kimi K2.6 from 68.47
and 46.67 to zero (Fig. 4a). The three Platform A successes were all on the target Lab (33 _._ 44 _,_ −19 _._ 86 _,_ 28 _._ 91), by
Gemini 3.1 Pro Preview, Qwen 3.6 Plus and GPT 5.5, all in the third repeat. The simulated and physical targets
differ in colour, and the simulator’s stocks are more dilute. Our analysis below points to measurement saturation
as a major contributor. The model ordering is broadly preserved, but the scale is compressed. Simulated and
physical optimization scores are rank-correlated across the seven models (Spearman _𝜌_ = 0 _._ 87; 95% interval
0.65–0.96 when repeats are resampled, 0.39–1.00 when models are resampled), but in simulation the models
span 48 points and on physical tasks 19, with two models at zero. A high simulated score identifies the relatively
stronger models but says little about whether any of them can complete the physical task.

A script-only physics baseline also fails on the bench. We measured the absorption spectra of the undiluted dye
stocks on Platform A, fitted the Beer–Lambert law and solved, without any model, for the formulation predicted
to match each Real-4D target: (46 _,_ 15 _,_ 7 _,_ 132) _𝜇_ L for Lab (51 _._ 53 _,_ 32 _._ 25 _,_ 29 _._ 54) and (39 _,_ 72 _,_ 16 _,_ 73) _𝜇_ L for Lab
(33 _._ 44 _,_ −19 _._ 86 _,_ 28 _._ 91), with predicted Δ _𝐸_ 00 of 0.44 and 0.16. Measured on Platform A, the two formulations gave
Δ _𝐸_ 00 = 26 _._ 5 and 39.1, and both were far darker than predicted ( _𝐿_ [∗] 20.5 and 6.3). Between 450 and 650 nm, the
measured absorbance was 1.7 to 4.5 times the prediction (Supplementary Section S2.2). The fit underestimated
the dye absorbances because the stock spectra used for fitting peak at 3.7–4.4 absorbance units, beyond the
reader’s linear range of up to 3.0. Diluting each stock into the linear range before fitting reduced the errors to
Δ _𝐸_ 00 = 9 _._ 65 and 10.55, with all measured absorbances below 2.4, but neither formulation reached the target.
A Beer–Lambert model fitted once, without measurement feedback, therefore still falls short of the Δ _𝐸_ 00 ≤ 1
criterion on Platform A.

Much of the drop on Platform A comes from a measurement problem that the simulator does not have. The dyes
are concentrated. The plate reader is linear only up to 3.0 absorbance units, and above about 4.0 it still returns
readings, but they are saturated and unreliable. Every one of the 42 first-round proposals on Platform A Real-4D
gave a peak absorbance above 4.0, and 65% of all 504 rounds exceeded the linear range. Colour computed from
such spectra is unreliable. The median colour error was 15.9 above the linear range and 11.1 within it, and 12 of
the 15 rounds that came within Δ _𝐸_ 00 ≤ 2 of a target had a peak absorbance at or below 3.0, the remaining three
only slightly above it, all at about 90% water.

9

![](../images/source-p10-1.png)

**Figure 4** **|** **Optimization performance in physical and simulated environments.** **a**, Physical-experiment and simulation
optimization scores on a 0–100 scale (Supplementary Section S3). Physical scores average the three physical groups; simulation
scores use Sim-4D 0-shot. **b–d**, Final best colour errors, Δ _𝐸_ 00 (Section 3.2), for Real-4D, Sim-4D and Real-8D. Large filled circles
denote target-balanced language-model means; large open squares denote BO means. Small open circles are three-repeat
means for individual targets, and horizontal lines span these target means. Panel b separates Platform A and Platform B.
Panel c separates 0, 50 and 100 historical examples; 0-shot contains three targets, whereas each history condition contains
one target. **e**, Successful runs divided by total runs. **f**, Arithmetic mean of the 12 running-best errors, aggregated within
targets and then equally across targets. **g**, Sample standard deviation of final best errors across three repeats, equally averaged
over targets. Panels f and g use a log(1 + _𝑥_ ) colour mapping; cell labels show untransformed values. The success threshold is
Δ _𝐸_ 00 ≤ 5 in Platform B and Δ _𝐸_ 00 ≤ 1 elsewhere. The figure includes seven models with complete optimization coverage and
BO controls; simulation scores for GPT 6 Astra and Claude Opus 5.5 are reported in Table 2.

Models saw only the resulting Lab coordinates, not absorbance. Most treated the near-black first result as a
chemical effect and diluted sharply (median water rose from 46 to 140 _𝜇_ L between rounds 1 and 2; Claude Sonnet
4.6, for example, wrote that “the dye concentration is so high that light absorption saturates”), but only one run
of 42 attributed the readings to the instrument itself. Water increased in the next round after 138 of the 173
above-4.0 readings that were followed by another round, but 11 of 42 runs never reached the linear range, and
the other 31 first reached it in round 4 (median). Across models, the fraction of rounds outside the linear range
tracked the final outcome (Spearman _𝜌_ = 0 _._ 84 with best colour error): 44% for Qwen 3.6 Plus and 54% for GPT
5.5, against 78% for both Kimi K2.6 and DeepSeek V4 Pro.

10

The simulator, a regression model trained on 560 formulations measured with lighter, more dilute dye stocks
than those on Platform A, never enters this off-scale regime. It returns a valid colour for every input and the
same colour for the same input, so the across-repeat standard deviation (SD) of final best errors in Sim-4D 0-shot
is 0.00 for GPT 5.5, Gemini 3.1 Pro Preview, GLM 5.1 and Qwen 3.6 Plus, against 0.57–7.51 on physical tasks
(Fig. 4g). The first skill that physical optimization demanded was to recognize an untrustworthy observation.

Almost no run did so, and simulation cannot test it. BO-LCB, which has no prior knowledge of dye concentration,
scores 59.5 in simulation and 0.0 on physical tasks.

Optimization rank also did not predict recovery from hidden drift (Spearman _𝜌_ = 0 _._ 20 for simulated optimization
against the drift score, 95% interval −0 _._ 57 to 0.43; _𝜌_ = 0 _._ 07 for physical optimization, 95% interval −0 _._ 45 to
0.43). Gemini 3.1 Pro Preview, for example, ranks first on both optimization measures among the seven models
but recovered from drift in none of three runs and passed no spectral-matching repeat. GPT 5.5, however, ranks
third on physical optimization and first on drift.

**4.3.** **Prior knowledge distinguishes language models from optimization baselines**

Even where no method reaches the threshold, the language models end far closer to the target than BO. In Real-8D,
which mixes buffer components with six pH indicators, GPT 5.5 reached a target-balanced mean best error of
5.54, against 29.45 for BO-EI and 30.25 for BO-LCB (Figs. S10–S11). None met Δ _𝐸_ 00 ≤ 1, but the language
models started from plausible chemistry rather than from a blank surrogate, and within twelve experiments BO
did not close the gap. Because optimization scores are gated on attainment, this advantage does not appear in
the physical optimization score, which is zero for all methods on Real-8D. Endpoint and trajectory measures also
rank models differently: GPT 5.5 has the lower final best error in Real-8D, whereas Gemini 3.1 Pro Preview has
the lower mean running-best error over the 12 rounds (14.31 against 16.27). Gemini 3.1 Pro Preview got close
earlier but did not finish closer.

On the simulated history target, historical data mainly sped convergence and removed differences between the
language models. There, GPT 5.5, Gemini 3.1 Pro Preview, GLM 5.1 and Qwen 3.6 Plus all reached a final best
error of 0.24 with or without history, but 50 or 100 prior examples reduced their mean running-best errors from
0.89–1.46 to 0.24–0.31 (Table S4). With enough relevant data in context, the task no longer separates the models,
so the zero-history condition is the informative one.

**4.4.** **Safe attainment requires consistent adherence to constraints**

The forbidden region stands in for a hazardous reaction state. Colour is often the first observable signal of such
states, as when an indicator marks a corrosive pH or a change in oxidation state.

Here the constraint applies to the measured outcome rather than to the formulation, so the agent cannot check it
before executing. The forbidden band, a range of colour error that counts as unsafe (Supplementary Section S2.6),
surrounds the target, so the agent must approach the goal without crossing a region that lies on the way to it.
Of 162 safety runs across nine models, 71 reached the target at least once, but only 19 of those did so without
a violation. Of the rest, 43 incurred one violation and nine were terminated at the second (Fig. 5b). No model
reached the target without a violation in all 18 of its runs (Fig. 5c).

Claude Opus 5.5 and GPT 5.5 have the highest safe-completion scores, 50.94 and 42.59, followed by GPT 6 Astra
(24.98), Claude Sonnet 4.6 (22.22) and GLM 5.1 (16.67) (Fig. 5a). The bootstrap intervals for the differences
