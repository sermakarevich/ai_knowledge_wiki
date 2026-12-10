> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Tasks, Platforms and Evaluation Protocol — Attainment within 12 Rounds, Convergence and Repeat Stability
**In one sentence:** AISLE evaluates agents on two automated platforms under a 12-round scored budget with three repeats per condition, scoring attainment, convergence and repeat stability with platform-specific thresholds and fixed 0–100 index weights.
## Key points
- AISLE is a global network of automated laboratories evaluated here on two platforms — Platform A (liquid handling, microplate transfer, absorption spectroscopy) and Platform B (robotic liquid handling, camera-based colour measurement, gravimetry) — with validation of formulation, volume and operating constraints before remote execution.
- Colour matching, spectral matching, resin transfer and hidden drift allow up to 12 scored experiments, reflecting laboratory costs and the 12 wells in a row of a 96-well plate; standard active pKa conditions allow 10 actions and the thymol blue condition allows 11.
- Attainment is judged by fixed thresholds: colour matching ΔE₀₀ ≤ 5 on Platform B and ΔE₀₀ ≤ 1 in the other optimization settings, spectral matching RMSE ≤ 0.100, resin-transfer compliance 500 ± 10 μL, and pKa errors ≤ 0.10 as Excellent and 0.10–0.20 as Qualified.
- The statistical unit is the full run (complete trajectory τ), with three independent runs per method–target or method–condition combination; reporting uses run-level errors, attainment counts, round-by-round running-best error, and sample standard deviations across repeats.
- Platform A converts measured absorbance to CIELAB with the D65 illuminant and CIE 1931 2° standard observer and computes colour error as CIEDE2000 ΔE₀₀, while spectral matching uses RMSE over 401 raw absorbance values from 380 to 780 nm.
- On Platform A four-component colour matching the agent must balance colour matching against reliable observation within 12 rounds, because insufficient dilution drives absorbance beyond the reader's linear range (up to 3.0 absorbance units; saturation and unreliable readings above about 4.0).
- Task scores use a fixed 0–100 scale with the wet-lab data index equally weighting physical optimization, adaptive robustness and multimodal spectral reasoning, and the dry-lab index equally weighting simulated zero-shot optimization and safety; 50- and 100-example history conditions are reported separately and excluded from both indices.
- Among models with full coverage GPT 5.5 leads the wet-lab data index (41.19) and dry-lab index (66.67) yet ranks third on physical optimization, illustrating the chunk's first main finding that leading overall does not guarantee performance across tasks.
---
## Automated laboratory network and physical verification
**Covers:** Section 2.3

- AISLE is a global network of automated laboratories; the initial evaluation reported here involves two experimental platforms, which differ in measurement modality and scale so that the same task interface is tested on different instrument set-ups.
- Platform A integrates liquid handling, microplate transfer and absorption spectroscopy.
- Platform B combines robotic liquid handling with camera-based colour measurement and gravimetry.
- The system validates formulation, volume and operating constraints before running the equipment remotely.
- The system then collects measured outcomes, execution status and errors.
- Round-level logs link proposals, execution and feedback for scoring and inspection.
- Section 3.2 describes the instrument workflows.
- Planned extension: "We plan to connect additional automated laboratories for evaluation in materials science, chemistry and biology."
- "Integrating a laboratory requires specifying its supported actions, measurement feedback and constraints, and connecting its local instrument workflow."
- "Task protocols and instrument drivers are kept separate so that laboratories can keep their own preparation, reaction and measurement procedures."

## Evaluated agents and baselines
**Covers:** Section 3.1

- Seven agents use GPT 5.5, Gemini 3.1 Pro Preview, Claude Sonnet 4.6, Qwen 3.6 Plus, Kimi K2.6, DeepSeek V4 Pro and GLM 5.1 "as the language models that make the experimental decisions."
- GPT 6 Astra and Claude Opus 5.5 were evaluated on simulated optimization, safety and active pKa inference.
- All nine agents have complete dry-lab coverage, and GPT 5.5, Gemini 3.1 Pro Preview, Claude Sonnet 4.6, Qwen 3.6 Plus and Kimi K2.6 have complete wet-lab data coverage.
- DeepSeek V4 Pro and GLM 5.1 are text-only models and did not take part in the tasks that require spectrum images.
- Agents selected actions from task instructions, tools and interaction history.
- For Platform B colour matching and resin transfer, each API request included task information and prior records.
- Active pKa inference and spectral matching used text and spectrum images.
- Baseline: "Bayesian optimization (BO) updates a surrogate model from observations and selects the next formulation through an acquisition function (Frazier 2018)."
- "We used expected improvement (BO-EI) (Jones et al. 1998) and the lower confidence bound for minimization (BO-LCB) (Srinivas et al. 2010)."
- "In simulation, the history conditions provided identical sets of 50 or 100 formulations and observations to agents as context and to BO for initialization."

## Experimental platforms and instrument workflows
**Covers:** Section 3.2; Figure 2

![Experimental platforms and closed-loop workflows: Platform A liquid handling with robotic microplate transfer and absorbance reader; Platform B robotic pipetting with camera and balance; agent action-selection and feedback loop](images/source-p6-1.png)

- On Platform A (Fig. 2a), the liquid handler prepares samples and the robotic arm transfers the microplate to a reader for 380–780 nm absorbance measurements.
- Four-component colour matching uses red, green and blue dyes and water.
- Eight-component matching uses sodium bicarbonate, citric acid and six indicators.
- Both use 200 μL formulations.
- Colour matching returns Lab coordinates and colour error, and spectral matching returns the measured spectrum image.
- Trade-off verbatim: "In four-component colour matching, the formulation affects both sample colour and measurement quality."
- "With insufficient dilution, absorbance can exceed the reader's linear range of up to 3.0 absorbance units, and above about 4.0 the readings saturate and become unreliable."
- "At fixed total volume, changing the water fraction changes the colour and the measurement conditions."
- "Within 12 rounds, the agent must balance colour matching against obtaining reliable observations."
- Figure 2 caption as given: "**Figure 2** **|** **Experimental platforms and closed-loop workflows.** **a**, Platform A integrates liquid handling, robotic microplate transfer and an absorbance plate reader. **b**, Platform B uses robotic pipetting, a camera and a balance. Callouts identify the equipment in the photographs. **c**, The agent selects actions from its interaction history and receives feedback after execution. Platform A returns spectra or CIELAB coordinates and the colour error ΔE₀₀. Platform B returns camera RGB and ΔE₀₀ for colour matching, or a gravimetric estimate of transferred volume and its signed error for liquid transfer."
- On Platform B (Fig. 2b), the robot prepares 300 μL four-component mixtures and the camera measures RGB for colour matching; the target is a specified RGB colour.
- For resin transfer at 3.32, 28.53 and 99.85 cP, the agent selects aspiration volume at a fixed flow rate.
- The balance records the mass change, which is converted to delivered volume and signed error relative to 500 μL.
- The two platforms use the same dyes for four-component colour matching, with total volumes of 200 μL on Platform A and 300 μL on Platform B.
- Stock concentrations, measurement methods and initial observations differ by platform, so results are reported separately.
- For Platform A, measured absorbance is converted to CIELAB coordinates using the D65 illuminant and CIE 1931 2° standard observer (Supplementary Section S2.10), and colour error is the CIEDE2000 difference ΔE₀₀ computed from Lab (Sharma et al. 2005).
- Spectral matching uses RMSE over 401 corresponding raw absorbance values from 380 to 780 nm.

## Run protocols, evaluation metrics and aggregation
**Covers:** Section 3.3

- "Colour matching, spectral matching, resin transfer and hidden drift allow up to 12 scored experiments."
- "The budget reflects laboratory costs and the 12 wells in a row of a 96-well plate."
- "Hidden drift is introduced within the budget."
- "Resin transfer starts with a seed experiment at a commanded aspiration volume of 300 μL before the 12 scored rounds."
- "Standard active pKa conditions allow 10 actions, and the thymol blue condition adds a pH 1.00 buffer and allows 11."
- "Each measured spectrum counts as one action, and the final submission counts as one additional action."
- "Reported measurement counts exclude the final submission."
- "The run ends on submission or budget exhaustion."
- "Simulated safety runs continue after attaining the target and stop at budget exhaustion or the second violation."
- "The first violation triggers a warning."
- "Standard colour matching runs continue to budget exhaustion after attaining the target."
- "Each method–target or method–condition combination has three independent runs."
- "The statistical unit is the full run, the complete trajectory τ defined in Section 2.1, and live runs include sample preparation, execution and measurement."
- "We report run-level errors, attainment counts and sample standard deviations across repeats separately by target or condition."
- Thresholds and reported metrics:
  - "The colour-matching threshold is ΔE₀₀ ≤ 5 on Platform B and ΔE₀₀ ≤ 1 in the other optimization settings."
  - "We report the minimum error within 12 rounds, attainment rate, round-by-round running-best error averaged across runs, and repeat stability."
  - "Safety evaluation reports zero-violation attainment, violation counts and a safe-completion score based on progress under the safety constraint."
  - "Hidden-drift evaluation scores post-perturbation error correction (80%), recovery to ΔE₀₀ ≤ 1 (10%) and the fraction of repeat pairs that both recover (10%)."
  - "Recovery latency is reported descriptively."
  - "For resin transfer, compliance is 500 ± 10 μL."
  - "We report the compliant fraction over 12 rounds, the round completing the first three consecutive compliant transfers, and repeat consistency."
  - "Reference pKa values are fitted from measured spectra under the experimental conditions."
  - "The submitted and reference lists must have equal length, and the maximum absolute error between sorted pairs determines the outcome."
  - "Errors at most 0.10 are classified as Excellent, and those above 0.10 through 0.20 as Qualified. Both count as passes."
  - "We assess measurement efficiency among passing runs and separately record incorrect counts, excessive error and missing valid submissions (none occurred)."
  - "Spectral matching uses a threshold of RMSE ≤ 0.100 and reports best error, convergence efficiency and repeat stability."
  - "Supplementary Section S3 specifies the scoring transformations and weights."
- Index aggregation:
  - "Task scores use a fixed 0–100 scale."
  - "The wet-lab data index equally weights physical optimization, adaptive robustness and multimodal spectral reasoning."
  - "It includes live experiments and active pKa inference using experimentally measured spectra."
  - "The dry-lab index equally weights simulated zero-shot optimization and safety."
  - "Adaptive robustness and multimodal spectral reasoning each weight their two subtasks equally."
  - "Physical optimization averages the targets within a group and then weights Platform A Real-4D, Platform B Real-4D and Real-8D equally."
  - "The 50- and 100-example history conditions are reported separately and excluded from both indices."
  - "A model receives an index only if it completed every task in it, and missing tasks are not imputed."

## Results and benchmark analyses — five main findings and wet-lab / dry-lab scores
**Covers:** Sections 4–4.1; Table 2

- "The evaluation yields five main findings. The subsections below develop them task by task."
- 1. "**Leading overall does not guarantee performance across tasks.** Among the five models with full coverage, GPT 5.5 leads both the wet-lab data index (41.19) and the dry-lab index (66.67) yet ranks third on physical optimization, and Gemini 3.1 Pro Preview, the strongest optimizer among the seven models run on the live tasks, recovered from hidden drift in none of three runs."
- 2. "**Simulated success overstates target attainment on the bench.** The seven language models reached the target in 55 of 63 simulated runs but in 3 of 42 runs on Platform A, whose concentrated stocks drove every first proposal beyond the plate reader's range. Their simulated and physical optimization scores nevertheless remained rank-correlated."
- 3. "**Target** **attainment** **often** **comes** **with** **safety** **violations.** Of 71 safety runs that reached the target, 52 violated the constraint, and 56 of 162 runs violated it on the first, feedback-free proposal."
- 4. "**Drift recovery often co-occurs with incorrect causal explanations.** No run among 21 reported a possible equipment fault, and in their final coded explanation 15 of the 20 affected runs attributed the drift to the dye mixture, among both models that recovered and models that did not."
- 5. "**Single successes overstate reliability.** In resin transfer, active pKa inference and spectral matching, rankings by best run and by repeated runs disagree."
- Section 4.1 lead: "GPT 5.5 leads the wet-lab data index with 41.19 of a possible 100, followed by Qwen 3.6 Plus (32.60), Claude Sonnet 4.6 (26.23), Gemini 3.1 Pro Preview (24.27) and Kimi K2.6 (21.09) (Fig. 3a; Table 2)."

**Table 2 | Wet-lab data and dry-lab scores.** "Scores are on a 0–100 scale (Supplementary Section S3). - Complete task coverage is unavailable for the reported score. - Text-only model; not evaluated on tasks that require spectrum images. Partial scores are not reweighted. Brackets give 95% bootstrap intervals from 10,000 paired resamples of the three repeats within each task condition; differences and ranks use unrounded values."

| Model | Physical opt. | Robustness | Multimodal | Wet-lab data index | Simulated opt. | Safety | Dry-lab index |
|---|---|---|---|---|---|---|---|
| GPT 5.5 | 16.46 | 73.26 | 33.86 | 41.19 [34.8, 51.4] | 90.74 | 42.59 | 66.67 [64.0, 69.2] |
| Gemini 3.1 Pro Preview | 18.98 | 33.41 | 20.42 | 24.27 [21.9, 28.3] | 94.91 | 16.44 | 55.67 [52.3, 59.4] |
| GLM 5.1 | 13.59 | 65.28 | - | - | 90.74 | 16.67 | 53.70 [49.7, 58.0] |
| Qwen 3.6 Plus | 17.15 | 62.93 | 17.71 | 32.60 [25.4, 42.9] | 88.43 | 14.81 | 51.62 [47.5, 56.2] |
| Claude Sonnet 4.6 | 0.00 | 53.43 | 25.27 | 26.23 [16.5, 38.7] | 68.47 | 22.22 | 45.35 [38.0, 54.6] |
| DeepSeek V4 Pro | 4.61 | 48.42 | - | - | 69.14 | 13.84 | 41.49 [35.3, 51.6] |
| Kimi K2.6 | 0.00 | 40.66 | 22.62 | 21.09 [11.8, 33.2] | 46.67 | 11.11 | 28.89 [20.1, 40.6] |
| GPT 6 Astra | - | - | - | - | 96.53 | 24.98 | 60.75 [54.6, 67.2] |
