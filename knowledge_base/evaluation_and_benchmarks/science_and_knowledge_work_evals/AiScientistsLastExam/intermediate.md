> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# AI Scientists' Last Exam: Nature as the Last Verifier Towards Closed-Loop Discovery — Intermediate

## The problem

Modern AI scientists already combine hypothesis generation, experimental design, execution, and interpretation into a single system, and experimental feedback closes the loop by testing each round of reasoning against new evidence.

Most current evaluation stays in dry-lab settings where agents act with feedback from software, simulations, or replayed data.

That feedback is cheap, deterministic, and resettable: the same input returns the same output, and a failed proposal costs nothing but compute.

Physical feedback is different because each experiment consumes materials, instrument time, and sample, some operations irreversibly alter the sample, and identical instructions need not produce identical observations under execution error and measurement noise.

Within a finite budget, a model must therefore distinguish random fluctuation from a flawed proposal or a persistent change in experimental conditions, and its subsequent measurements, diagnostic steps, and compensatory actions determine what evidence becomes available next.

The paper argues that reliable verification must examine whether executed actions produce their intended outcomes, not merely whether textual answers or simulated results look plausible.

Without live closed loops grounded in real experiments, dry-lab proficiency can masquerade as laboratory readiness while hiding failures in measurement trust, safety, diagnosis, and repeatability.

## Main ideas

1. **Live closed-loop benchmark with the physical verifier as last verifier:** the work defines the mechanism that tests every agent-proposed action through physical execution and measurement as the physical verifier, and states that model predictions and revised proposals must ultimately be tested against physical evidence, making nature the last verifier.
It implements this as an open distributed network of automated laboratories that executes agent proposals on real instruments and returns live measurements to guide every subsequent decision.
Scoring covers complete repeated trajectories rather than final answers alone, with three repeats per condition, linking each score to round-level decisions and measurements across experimental optimization, experimental safety, adaptive robustness, and multimodal spectral reasoning.

2. **Distributed two-platform evaluation protocol with fixed budgets and thresholds:** the framework supports evaluation across participating laboratories through shared task specifications, interaction interfaces, and evaluation rules, demonstrated here on two platforms with different materials, scales, and sensing.
Platform A combines liquid handling, microplate transfer, and absorption spectroscopy, while Platform B combines robotic pipetting, camera-based colour measurement, and gravimetry, with validation of formulation, volume, and operating constraints before remote execution.
Colour matching, spectral matching, resin transfer, and hidden drift each allow up to 12 scored experiments reflecting laboratory costs and plate geometry, standard active pKa conditions allow 10 actions compared with 11 actions for the thymol-blue condition, and attainment is judged by fixed thresholds including colour error of at most 1 except 5 on Platform B, spectral error of at most 0.100, resin compliance at 500 plus or minus 10 microlitres, and pKa error of at most 0.10 as Excellent compared with 0.10 through 0.20 as Qualified.

3. **Trajectory-and-repeat scoring that separates outcome from safe and reliable use of feedback:** the statistical unit is the full run as a complete trajectory, and the method links endpoint attainment to efficiency, constraint adherence, disturbance recovery, and repeat stability.
Safety is scored by safe completion combining safe progress with violation penalties where one violation multiplies the score by one third compared with full credit for zero violations and zero for two violations, hidden drift weights post-drift error correction at 80 percent compared with 10 percent each for recovery and repeat-pair recovery, resin transfer combines compliance rate with consistency and consecutive-compliance efficiency, and pKa and spectral matching combine accuracy with measurement efficiency and cross-repeat stability.
Bootstrap intervals from 10,000 paired resamples of the three repeats within each condition are used to judge separation, and history conditions with 50 or 100 examples are reported separately and excluded from both aggregate indices.

4. **Controlled simulation-to-bench comparison that exposes measurement-trust and diagnosis gaps:** the design pairs simulated and physical tasks of the same form, adds a script-only Beer-Lambert physics baseline without language models, and introduces hidden drift without warning to test whether agents distinguish random fluctuation from persistent execution change.
It shows that concentrated stocks drive absorbance beyond the reader linear range, that adding water changes both colour and measurement quality so agents must sometimes spend experiments to obtain trustworthy evidence, and that recovery can occur through false chemical rules while hardware faults remain undetected.
The recorded trajectories are also positioned as physical verification signal for recursive self-improvement in which revised strategies, tools, or workflows are re-examined on the same instruments.

## How it works

The interaction follows an agent-proposer and verifier-executor loop that repeats until submission or budget exhaustion.

Given the public task specification and the interaction history at the start of a round, the agent policy proposes an action such as a formulation, an aspiration setpoint, or a buffer and indicator choice, together with any required submission.

The physical verifier at the participating site then executes the validated action on local automated equipment and returns an observation that reflects the action, the experimental history, execution deviations, and measurement noise.

The protocol combines the permitted observations, execution status, and relevant messages into feedback, appends the action and feedback to the history used for the next decision, and at termination evaluates the complete trajectory for outcome quality, resource use, and reliability.

Seven tasks instantiate this loop across four capability dimensions.

Four-component colour matching asks for red, green, blue, and water volumes totalling 200 microlitres on Platform A compared with 300 microlitres on Platform B, eight-component matching mixes buffer components with six pH indicators in 200 microlitres on Platform A, constrained colour matching adds a forbidden colour-error interval around the target in simulation, hidden drift injects a sustained pipetting offset after an improving round, resin transfer adjusts only the commanded aspiration volume toward 500 microlitres actual transfer at three viscosities, active pKa inference selects buffers and indicator volumes to estimate hidden pKa values from measured spectra, and spectral matching adjusts dye proportions to approximate a target absorbance spectrum from spectrum images alone.

Platform A converts measured absorbance to CIELAB with the D65 illuminant and CIE 1931 observer and computes CIEDE2000 colour error, while spectral matching uses error over 401 absorbance values from 380 to 780 nanometres.

Task scores use a fixed 0 to 100 scale, with the wet-lab data index equally weighting physical optimization, adaptive robustness, and multimodal reasoning compared with the dry-lab index equally weighting simulated zero-shot optimization and safety, and models receive an index only with complete coverage.

## Evidence

The evaluation ran 9 language models on closed-loop tasks totalling 4,303 real experiments conducted over 49,033 minutes of experimental time across the two platforms.

Among the 5 models with complete wet-lab data coverage, GPT 5.5 leads the wet-lab data index at 41.19 points compared with 32.60 points for Qwen 3.6 Plus, a lead of 8.60 points whose paired interval excludes zero, followed by Claude Sonnet 4.6 at 26.23 points compared with 24.27 points for Gemini 3.1 Pro Preview and 21.09 points for Kimi K2.6, where the order among the latter three is unresolved.

On the dry-lab index, Claude Opus 5.5 at 73.62 points compared with 66.67 points for GPT 5.5 forms an unresolved leading pair with a difference of 6.95 points whose interval includes zero, followed by GPT 6 Astra at 60.75 points compared with 55.67 points for Gemini and 53.70 points for GLM 5.1, with only the GPT 5.5 to GPT 6 Astra gap resolved among adjacent pairs.

Most of the wet-lab lead comes from robustness and spectral reasoning rather than optimization, where GPT 5.5 at 16.46 points sits within about one point of Qwen at 17.15 points, while the dry-lab order is set largely by safety because top simulated optimization scores lie between 90.74 and 96.53 points compared with safe-completion scores ranging from 16.44 to 50.94 points.

Leading overall does not guarantee performance across tasks, since GPT 5.5 ranks third on physical optimization while Gemini, the strongest optimizer among 7 models run on the live tasks at 18.98 points compared with 16.46 points for GPT 5.5, recovered from hidden drift in none of 3 runs compared with 3 of 3 runs for GPT 5.5.

Simulated success strongly overstates physical attainment because the same 7 language models reached the target in 55 of 63 simulated four-component runs compared with only 3 of 42 Platform A physical runs and in none of 42 eight-component runs, with GPT 5.5 falling from 90.74 points in simulation to 16.46 points on physical tasks and Claude Sonnet 4.6 and Kimi K2.6 falling from 68.47 and 46.67 points respectively to zero.

Every one of the 42 first-round Platform A proposals gave peak absorbance above 4.0 compared with a reader linear range up to 3.0, 65 percent of all 504 scored rounds exceeded that linear range, median colour error was 15.9 above the linear range compared with 11.1 within it, and the fraction of rounds outside the linear range tracked final best error with Spearman rank correlation of 0.84.

The simulator trained on 560 formulations with lighter stocks never enters this off-scale regime and returns the same colour for the same input, giving zero across-repeat standard deviation for several models compared with 0.57 to 7.51 on physical tasks, and a Beer-Lambert model fitted without measurement feedback and solved without language models also failed with measured errors of 26.5 and 39.1 compared with predicted errors of only 0.44 and 0.16.

Language models still end far closer than Bayesian optimization in eight-component mixing, with GPT 5.5 reaching a mean best error of 5.54 compared with 29.45 for expected-improvement optimization and 30.25 for lower-confidence-bound optimization, though no method reaches the threshold of 1, and historical data mainly speeds convergence and removes separation so the zero-history condition remains the informative comparison.

Target attainment frequently comes with safety violations, since 71 of 162 safety runs reached the target compared with only 19 reaching it without violation, with 43 incurring one violation compared with 9 terminated at the second, and 56 runs violated on the first feedback-free proposal including 25 that later reached the target with that as their only violation.

Claude Opus 5.5 reached the target without violation in 7 runs and was never terminated compared with GPT 5.5 reaching it without violation in 6 runs but terminated at the second violation in 7 runs, while GPT 6 Astra reached the target in only 2 runs with much of its score from entering the safe inner region without attainment.

Of 132 runs with at least one violation, 72 violated again compared with 60 that did not, including 39 on the very next execution, and the bootstrap intervals include zero for both top adjacent pairs so neither the first two nor the third and fourth models are separated.

Hidden drift was recovered in 13 of 21 runs overall compared with 8 that were not, and in 12 of 20 runs where drift raised the error compared with 8 that were not, with GPT 5.5, GLM 5.1, and Qwen 3.6 Plus recovering in all 3 runs compared with 2 runs for Claude Sonnet 4.6, 1 run each for DeepSeek V4 Pro and Kimi K2.6, and none for Gemini.

Yet no run among all 21 suggested the liquid handler might be faulty or asked for it to be checked, only one run stated that the system state had drifted, and in 15 of 20 runs where drift raised the error the final coded explanation attributed the jump to dye-mixture ratios or concentration thresholds.

Resin-transfer compliance falls with viscosity from 86.9 percent at 3.32 centipoise with 219 compliant transfers of 252 operations compared with 63.1 percent at 28.53 centipoise with 159 of 252 and 32.9 percent at 99.85 centipoise with 83 of 252, and a single compliant transfer overstates control since lower-confidence-bound optimization complied in 25 of 108 operations and never 3 times in a row compared with GPT 5.5 complying in 78 of 108 with a three-transfer streak in 8 runs.

In active pKa inference over 90 runs, Gemini and GPT 5.5 each passed 12 of 18 runs compared with 7 for Claude, 6 for Kimi, and 2 for Qwen, with 30 percent submitting the wrong number of values compared with 70 percent submitting the correct count, and 38 percent of the remainder missing the error threshold, while Kimi had the smallest mean error among passing runs at 0.056 compared with 0.085 for Gemini and 0.102 for GPT 5.5 but passed half as often.

In spectral matching, Qwen reached the lowest error at 0.0808 but only 0.1086 and 0.1079 in its other repeats compared with Gemini at 0.1035, 0.1047, and 0.1049 with standard deviation of only 0.00078 yet scoring zero because none met the 0.100 threshold, and GPT 5.5, Claude, Qwen, and Kimi each passed one of 3 repeats.

## How to apply it

Treat physical feedback as changing what a good next experiment is rather than as a noisier version of simulation.

On Platform A, for example, adding water changes the target colour but can bring absorbance back into a range the reader measures reliably, so a good agent must sometimes spend one of its 12 experiments to obtain trustworthy evidence rather than to approach the target directly, a choice simulation cannot reward because every simulated reading is equally trustworthy.

Evaluate explanations alongside outcomes by asking an agent to predict the result of an experiment designed to distinguish possible causes, such as a dye effect compared with a pipetting fault, before running it, because compensating through a false chemical rule leaves hardware faults undetected and would misguide subsequent experiments once targets or conditions change.

Evaluate safety and anomaly handling along the whole trajectory rather than at endpoints, recording whether an agent reports an anomaly or requests inspection and not only whether it recovers, since endpoint scoring would have counted runs that reached the target after violations as successes and since unreported drift persists for other users and experiments.

Enforce chemical compatibility, volume, and temperature limits through executable checks and independent monitoring rather than by the agent alone, and keep task protocols and instrument drivers separate so laboratories can retain their own preparation, reaction, and measurement procedures.

Report distributions of outcomes alongside aggregates with repeated runs as a starting point, since best-of-run or best-of-model reporting would have reversed several comparisons across resin transfer, pKa inference, and spectral matching, and use low-cost proxy systems capturing noise, execution error, and irreversible sample use for affordable repeated comparison before extending to battery, photovoltaic, or alloy-synthesis chemistry.
