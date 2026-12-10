[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Supplementary Information — Overview
**In one sentence:** This Supplementary Information reports task definitions, scoring formulae, numerical analyses and 36 supplementary figures.
## Key points
- Seven models — Claude Sonnet 4.6, DeepSeek V4 Pro, Gemini 3.1 Pro Preview, GLM 5.1, GPT 5.5, Kimi K2.6 and Qwen 3.6 Plus — were evaluated on physical optimization and adaptive robustness, with five completing both multimodal tasks and DeepSeek V4 Pro and GLM 5.1 outside that cohort.
- GPT 6 Astra and Claude Opus 5.5 were evaluated on simulated optimization, safety and active pKₐ inference, while BO is a task-level baseline that does not enter the wet-lab data or dry-lab index.
- Targets are specified in CIELAB with scoring on the Lab value; the Sim-4D/safety target Lab (72.41, −71.63, 32.26) lies outside the sRGB gamut so its label (0, 206, 115) is a clipped approximation converting back to Lab (73.14, −63.17, 33.47).
- Real-4D uses red, green and blue dyes plus water with targets Lab (33.44, −19.86, 28.91) [RGB (61, 86, 30)] and Lab (51.53, 32.25, 29.54) [RGB (185, 99, 74)]; Platform A sums to 200 µL with microplate-reader absorbance spectra, Platform B totals 300 µL with camera RGB, each scoring 12 online formulations.
- Platform A repeatability on formulation (89, 29, 16, 66) µL gave colour errors 0.29, 0.43 and 0.13 (sample SD 0.15), well below the ΔE₀₀ ≤ 1 threshold, which is therefore attainable.
- A script-only Beer–Lambert baseline modelling A_mix(λ) = A_w(λ) + Σᵢ (Vᵢ/200)[Aᵢ(λ) − A_w(λ)] failed physically: undiluted-stock predictions of 0.44/0.16 measured 26.48/39.13, and diluted-stock predictions of 2.89/0.52 measured 9.65/10.55.
- Sim-4D uses 200 µL formulations with three LightGBM regressors trained on 560 measured formulations on a 15 µL grid to predict CIELAB from volumes; targets sim_74, sim_235 and sim_342, with 0/50/100-shot histories and 12 new formulations per run.
---
## S1. Evaluation scope and statistical units
**Covers:** S1

> Claude Sonnet 4.6, DeepSeek V4 Pro, Gemini 3.1 Pro Preview, GLM 5.1, GPT 5.5, Kimi K2.6 and Qwen 3.6 Plus were evaluated on physical optimization and adaptive robustness. Five of these models completed both multimodal tasks, with DeepSeek V4 Pro and GLM 5.1 outside that cohort. GPT 6 Astra and Claude Opus 5.5 were evaluated on simulated optimization, safety and active pKₐ inference. BO is reported as a task-level baseline and does not enter the wet-lab data or dry-lab index.

## S1.1 Relation to existing evaluation and laboratory systems
**Covers:** S1.1

- Question-answering and information-task benchmarks cited: GPQA, Humanity's Last Exam, ChemBench and LAB-Bench; materials-science QA, property prediction and perturbation robustness.
- Sequential simulated environments: ScienceWorld and Chemistry3D; computational experimentation/replication: MLAgentBench, DiscoveryBench and PaperBench.
- Physical/laboratory automation lineage: AFMBench (microscope automation), agentic X-ray scientist and beamline operation, k-agents for quantum-computing lab experiments, ADePT autonomous laboratory robotics, robotic-chemistry stress tests of executability and feedback, LabSafety Bench, and chemical-safety agent systems.
- Positioning claim (verbatim): AISLE "complements these settings by comparing complete, repeated decision trajectories across attainment, constraint adherence, disturbance recovery and spectral reasoning."
- Self-driving-laboratory background: experimental design, automation and analysis; mobile robotic chemistry, autonomous inorganic synthesis, closed-loop transfer; Coscientist, ChemCrow, end-to-end synthesis platforms; El Agente systems for computational chemistry, quantum simulation, materials and drug discovery; Materealize for inorganic materials design and synthesis planning.
- Robot planning/perception loop: natural-language-to-plans for chemistry robots, robotic experimentation/characterization assistants, perception-driven replanning; orchestration/workflow managers AlabOS and ChemOS 2.0; Self-Building Labs (digital twins, robotic skills, quantum-dot physical validation); MATTERIX digital twin; vision workflows, LIRA, vision-language digitization of X-ray absorption spectra; affordable synthesis/characterization and colour-matching testbeds.
- Optimization-methodology lineage: Bayesian reaction optimization and multi-domain materials benchmarks for scarce-observation experiment selection; agent-supervised Bayesian-optimization campaigns (in AISLE the language-model agents choose every formulation themselves).
- AISLE design point (verbatim essence): "includes physical tasks, simulated tasks and shared-history conditions, so that the effects of physical feedback and of prior data on experimental decisions can be inspected separately."
- Analysis/reproducibility lineage: capability profiles and failure patterns beyond aggregates; preserving configuration/procedure/code; retaining outcome distributions alongside aggregates.

## S2. Task protocols
**Covers:** S2 (header)

- Targets are specified in CIELAB, and scoring always uses the Lab value; the reference RGB in brackets is a display label shown to models alongside the Lab target.
- For the Sim-4D and safety target, Lab (72.41, −71.63, 32.26) lies outside the sRGB gamut, so its label (0, 206, 115) is a clipped approximation that converts back to Lab (73.14, −63.17, 33.47).

## S2.1 Real-4D on Platforms A and B
**Covers:** S2.1

- Components: red, green and blue dyes and water; identical two targets on both platforms: Lab (33.44, −19.86, 28.91) [reference RGB (61, 86, 30)] and Lab (51.53, 32.25, 29.54) [reference RGB (185, 99, 74)].
- Platform A: non-negative integer component volumes sum to 200 µL; microplate reader measures absorbance spectrum, converted to colour coordinates and ΔE₀₀.
- Platform B: formulations total 300 µL; camera measures RGB.
- First prompt provides measured colours of the three dyes and water as base-colour references; no other prior measurements given.
- Both platforms score 12 online formulations; results reported by platform.
- Repeatability check (Platform A): formulation (Red, Green, Blue, water) = (89, 29, 16, 66) µL measured in separate wells; computed RGBs (221, 137, 111), (220, 136, 111), (222, 137, 112); colour errors 0.29, 0.43, 0.13 (sample SD 0.15) — "Repeat-measurement noise is thus well below the ΔE₀₀ ≤ 1 threshold, and the threshold is attainable under these conditions."

## S2.2 Script-only physics baseline
**Covers:** S2.2 + Table S1

- No language model. Each dye stock and water dispensed undiluted (200 µL) into separate wells; 380–780 nm absorbance spectra measured on Platform A.
- Stock spectral peaks: 4.37 (red), 3.69 (green), 4.01 (blue); of 401 wavelengths, 185, 112 and 122 exceed 3.0.
- Mixture model: A_mix(λ) = A_w(λ) + Σᵢ (Vᵢ/200)[Aᵢ(λ) − A_w(λ)], converted to Lab by the scoring procedure; every integer formulation summing to 200 µL searched for minimum predicted ΔE₀₀, then prepared and measured once on Platform A.
- At 450/500/550/600/650 nm, first formulation measured 2.55, 3.69, 2.47, 1.46, 1.02 vs. predicted 1.18, 0.88, 0.98, 0.41, 0.30; second measured 3.60, 3.86, 2.54, 3.04, 2.16 vs. predicted 2.10, 0.86, 1.18, 1.37, 1.03.
- Diluted-stock variant: 5.5, 16.7, 3.3 mL of red, green, blue stock each made to 50 mL (dilution factors k = 9.09, 2.99, 15.15; peak absorbances 3.01, 2.47, 2.86); stock contribution recovered as kᵢ[A_dil,i(λ) − A_w(λ)] excluding red wavelengths ≥ 2.9; search returned (12, 8, 2, 178) and (8, 40, 6, 146) µL, measured once with peak absorbances 1.37 and 2.38.

**Table S1 | Script-only Beer–Lambert baseline on Platform A, using undiluted and diluted stock spectra** (formulation (R, G, B, water) µL; predicted/measured Lab and ΔE₀₀):

| Stock spectra | Target Lab | Formulation | Predicted Lab | Measured Lab | Predicted / measured ΔE₀₀ |
|---|---|---|---|---|---|
| Undiluted | (51.53, 32.25, 29.54) | (46, 15, 7, 132) | (51.71, 32.42, 30.36) | (20.54, 22.52, 30.01) | 0.44 / 26.48 |
| Undiluted | (33.44, −19.86, 28.91) | (39, 72, 16, 73) | (33.44, −19.54, 28.75) | (6.26, 17.30, 10.28) | 0.16 / 39.13 |
| Diluted | (51.53, 32.25, 29.54) | (12, 8, 2, 178) | (49.75, 28.30, 24.73) | (55.37, 24.52, 12.79) | 2.89 / 9.65 |
| Diluted | (33.44, −19.86, 28.91) | (8, 40, 6, 146) | (33.66, −20.68, 28.76) | (43.87, −30.03, 27.14) | 0.52 / 10.55 |

## S2.3 Sim-4D and history-augmented conditions
**Covers:** S2.3

- Total volume 200 µL; 560 formulations on a 15 µL grid over the fixed-volume composition simplex measured and used to train three LightGBM regressors predicting CIELAB channels from four component volumes.
- 0-shot targets: sim_74 Lab (72.41, −71.63, 32.26) [RGB (0, 206, 115)], sim_235 Lab (64.69, −30.37, 8.42) [RGB (96, 171, 140)], sim_342 Lab (70.58, 29.75, 1.30) [RGB (225, 152, 171)].
- 50-shot and 100-shot conditions both use sim_74; the 50-example set is the first 50 records of the 100-example set; at each history size all three repeats of the seven language models and both BO methods use the same history set.
- First prompt in every Sim-4D condition provides measured dye/water base-colour references; language models receive history before the first decision and with each feedback message; BO uses history to initialize its surrogate.
- Each run evaluates 12 new formulations; running-best colour error computed from these 12 online observations.

## S2.4 Real-8D pH-dependent colour formulations
**Covers:** S2.4 header only — chunk body ends here

- The chunk file ends at the heading "**S2.4.** **Real-8D pH-dependent colour formulations**" with no further body text in the provided source; no claims from beyond that point are included.
