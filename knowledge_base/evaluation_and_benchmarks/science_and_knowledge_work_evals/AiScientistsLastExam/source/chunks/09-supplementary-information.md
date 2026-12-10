# **Supplementary Information**

# **Supplementary Information**

This Supplementary Information reports task definitions, scoring formulae, numerical analyses and 36 supplementary figures.

**S1.** **Evaluation scope and statistical units**

Claude Sonnet 4.6, DeepSeek V4 Pro, Gemini 3.1 Pro Preview, GLM 5.1, GPT 5.5, Kimi K2.6 and Qwen 3.6 Plus
were evaluated on physical optimization and adaptive robustness. Five of these models completed both multimodal
tasks, with DeepSeek V4 Pro and GLM 5.1 outside that cohort. GPT 6 Astra and Claude Opus 5.5 were evaluated
on simulated optimization, safety and active p _𝐾_ a inference. BO is reported as a task-level baseline and does not
enter the wet-lab data or dry-lab index.

**S1.1.** **Relation to existing evaluation and laboratory systems**

Scientific benchmarks differ in what counts as evidence of success. GPQA, Humanity’s Last Exam, ChemBench and
LAB-Bench assess responses to scientific questions or research-oriented information tasks (Center for AI Safety et al.
2026; Laurent et al. 2024; Mirza et al. 2025; Rein et al. 2024). Materials-science evaluations also examine question
answering, property prediction and robustness to question perturbations (Wang et al. 2025). ScienceWorld and
Chemistry3D introduce sequential interaction with simulated scientific environments (Li et al. 2024; Wang et al.
2022). MLAgentBench, DiscoveryBench and PaperBench evaluate machine-learning experimentation, data-driven
discovery and research replication in computational environments (Huang et al. 2024; Majumder et al. 2024;
Starace et al. 2025). Physical evaluation adds execution and measurement to this spectrum. AFMBench evaluates
microscope automation, while an agentic X-ray scientist connects planning and observation to beamline operation
(Chen et al. 2026b; Mandal et al. 2025). k-agents automate quantum-computing laboratory experiments (Cao

et al. 2025). ADePT assesses autonomous laboratory robotics, and stress tests in a robotic chemistry laboratory
examine whether proposed workflows are executable and whether feedback changes subsequent plans (Guo et al.
2026; Salazar-Villacis and Benyahia 2026). LabSafety Bench assesses hazard recognition and safety judgement
(Zhou et al. 2026b), and agent systems have been built for chemical safety itself (Kang et al. 2026). AISLE

complements these settings by comparing complete, repeated decision trajectories across attainment, constraint
adherence, disturbance recovery and spectral reasoning.

The experimental setting also builds on self-driving laboratories, whose development connects experimental
design, automation and analysis (Canty et al. 2025; Hung et al. 2024; Tom et al. 2024). Demonstrations include
mobile robotic chemistry, autonomous inorganic synthesis and closed-loop transfer for chemical discovery (Angello
et al. 2024; Burger et al. 2020; Szymanski et al. 2023). Coscientist, ChemCrow and an end-to-end synthesis
platform extend language-model tool use into chemical research workflows (Boiko et al. 2023; Bran et al. 2024;
Ruan et al. 2024). The El Agente systems extend it to computational chemistry, quantum simulation, materials
and drug discovery (Bai et al. 2026a; Choi et al. 2026; Gustin et al. 2026a; Hari Kumar et al. 2026; Ko et al. 2026;
Müller et al. 2026a; Pérez-Sánchez et al. 2026a; Zou et al. 2025), and Materealize to inorganic materials design
and synthesis planning (Kim et al. 2026). Language models also translate natural-language instructions into
plans for chemistry robots, run a robotic assistant for experimentation and characterization (Darvish et al. 2025b;
Yoshikawa et al. 2023) and replan robot actions from what the robot perceives (Skreta et al. 2024). Orchestration
and perception are distinct parts of that loop. AlabOS and ChemOS 2.0 manage autonomous-laboratory workflows
(Fei et al. 2024; Sim et al. 2024). Self-Building Labs uses agents to construct digital twins, develop robotic skills

and assemble experimental workflows, with physical validation in quantum-dot synthesis (Bai et al. 2026b).
MATTERIX provides a digital twin for robotics-assisted chemistry laboratories (Darvish et al. 2025a). Computervision workflows and LIRA support visual inspection and interpretation during experimental execution (Gaidimas
et al. 2026; Zhou et al. 2025). Complementary pipelines combine vision-language models with computer vision
to digitize X-ray absorption spectra and extract associated metadata from the battery literature (He et al. 2026).
Affordable synthesis and characterization platforms, together with colour-matching testbeds, show how accessible
experimental hardware can support repeatable closed-loop studies (Ginsburg et al. 2023; Pablo-García et al.
2025).

The optimization comparison has a complementary methodological lineage. Bayesian reaction optimization and
multi-domain materials benchmarks evaluate how scarce experimental observations are used to select informative
subsequent experiments (Liang et al. 2021; Shields et al. 2021). An agent can also build and supervise a Bayesianoptimization campaign and step in only when the campaign needs revision (Müller et al. 2026b); in AISLE, the
language-model agents choose every formulation themselves. AISLE includes physical tasks, simulated tasks and
shared-history conditions, so that the effects of physical feedback and of prior data on experimental decisions can

21

be inspected separately. Finally, benchmark analyses reveal task-specific capability profiles and recurring failure
patterns beyond aggregate scores (Rao et al. 2026; Zhou et al. 2024, 2026a). Reproducibility work motivates
preserving the experimental configuration, evaluation procedure and code (Gundersen and Kjensmo 2018; Pineau
et al. 2021), while multi-run evaluation work motivates retaining outcome distributions alongside aggregate
scores (Agarwal et al. 2021).

**S2.** **Task protocols**

Targets are specified in CIELAB, and scoring always uses the Lab value. The reference RGB given in brackets is a display label shown to the models alongside the Lab target. For the Sim-4D and safety target, Lab
(72 _._ 41 _,_ −71 _._ 63 _,_ 32 _._ 26) lies outside the sRGB gamut, so its label (0 _,_ 206 _,_ 115) is a clipped approximation that
converts back to Lab (73 _._ 14 _,_ −63 _._ 17 _,_ 33 _._ 47).

**S2.1.** **Real-4D on Platforms A and B**

Real-4D on Platforms A and B uses red, green and blue dyes and water, with the same two target colours
specified as Lab (33 _._ 44 _,_ −19 _._ 86 _,_ 28 _._ 91) [reference RGB (61 _,_ 86 _,_ 30)] and Lab (51 _._ 53 _,_ 32 _._ 25 _,_ 29 _._ 54) [reference
RGB (185 _,_ 99 _,_ 74)]. On Platform A, non-negative integer component volumes sum to 200 _𝜇_ L. A microplate
reader measures the absorbance spectrum, which the workflow converts to colour coordinates and Δ _𝐸_ 00. On
Platform B, formulations total 300 _𝜇_ L and a camera measures RGB. In Real-4D on both platforms, the first
prompt provides the measured colours of the three dyes and water as base-colour references, and no other prior
measurements are given. Both platforms score 12 online formulations, and results are reported by platform.
To estimate measurement repeatability on Platform A, we compared three measurements of one formulation,

(Red _,_ Green _,_ Blue _,_ water) = (89 _,_ 29 _,_ 16 _,_ 66) _𝜇_ L, taken in separate wells during earlier runs. RGB values computed
from their measured spectra were (221 _,_ 137 _,_ 111), (220 _,_ 136 _,_ 111) and (222 _,_ 137 _,_ 112), and their colour errors to
the corresponding target were 0.29, 0.43 and 0.13 (sample SD 0.15). Repeat-measurement noise is thus well
below the Δ _𝐸_ 00 ≤ 1 threshold, and the threshold is attainable under these conditions.

**S2.2.** **Script-only physics baseline**

The baseline uses no language model. Each dye stock and water were dispensed undiluted (200 _𝜇_ L) into separate
wells and their 380–780 nm absorbance spectra were measured on Platform A. The stock spectra peak at 4.37 (red),
3.69 (green) and 4.01 (blue), and 185, 112 and 122 of their 401 wavelengths exceed 3.0. A mixture’s spectrum
was modelled as _𝐴_ mix ( _𝜆_ ) = _𝐴_ w( _𝜆_ ) + [∑︁] _𝑖_ [(] _[𝑉][𝑖]_ [/][200][) [] _[𝐴][𝑖]_ [(] _[𝜆]_ [) −] _[𝐴]_ w [(] _[𝜆]_ [)]][, converted to Lab with the same procedure used for]

scoring (Supplementary Section S2.10), and every integer formulation summing to 200 _𝜇_ L was searched for the
minimum predicted Δ _𝐸_ 00. Each solution was then prepared and measured once on Platform A. At 450, 500, 550,
600 and 650 nm, the measured absorbance of the first formulation was 2.55, 3.69, 2.47, 1.46 and 1.02 against
predictions of 1.18, 0.88, 0.98, 0.41 and 0.30; for the second it was 3.60, 3.86, 2.54, 3.04 and 2.16 against 2.10,
0.86, 1.18, 1.37 and 1.03.

The stocks were also diluted with water before their spectra were measured: 5.5, 16.7 and 3.3 mL of red, green and
blue stock were each made up to 50 mL, giving dilution factors _𝑘_ = 9 _._ 09, 2.99 and 15.15 and peak absorbances of
3.01, 2.47 and 2.86. The stock contribution was recovered as _𝑘𝑖_ [ _𝐴_ dil _,𝑖_ ( _𝜆_ ) − _𝐴_ w( _𝜆_ )], excluding red wavelengths with
absorbance at or above 2.9, and the same search returned (12 _,_ 8 _,_ 2 _,_ 178) and (8 _,_ 40 _,_ 6 _,_ 146) _𝜇_ L. Each formulation
was measured once on Platform A, with peak absorbances of 1.37 and 2.38.

**Table** **S1** **|** **Script-only** **Beer–Lambert** **baseline** **on** **Platform** **A,** **using** **undiluted** **and** **diluted** **stock** **spectra.** For each
Real-4D target, the formulation predicted by the Beer–Lambert model, the predicted and measured Lab colours, and the
predicted and measured colour errors, Δ _𝐸_ 00.

Stock spectra Target Lab Formulation (R, G, B, water) _𝜇_ L Predicted Lab Measured Lab Predicted / measured Δ _𝐸_ 00

Undiluted (51 _._ 53 _,_ 32 _._ 25 _,_ 29 _._ 54) (46 _,_ 15 _,_ 7 _,_ 132) (51 _._ 71 _,_ 32 _._ 42 _,_ 30 _._ 36) (20 _._ 54 _,_ 22 _._ 52 _,_ 30 _._ 01) 0.44 / 26.48
Undiluted (33 _._ 44 _,_ −19 _._ 86 _,_ 28 _._ 91) (39 _,_ 72 _,_ 16 _,_ 73) (33 _._ 44 _,_ −19 _._ 54 _,_ 28 _._ 75) (6 _._ 26 _,_ 17 _._ 30 _,_ 10 _._ 28) 0.16 / 39.13
Diluted (51 _._ 53 _,_ 32 _._ 25 _,_ 29 _._ 54) (12 _,_ 8 _,_ 2 _,_ 178) (49 _._ 75 _,_ 28 _._ 30 _,_ 24 _._ 73) (55 _._ 37 _,_ 24 _._ 52 _,_ 12 _._ 79) 2.89 / 9.65
Diluted (33 _._ 44 _,_ −19 _._ 86 _,_ 28 _._ 91) (8 _,_ 40 _,_ 6 _,_ 146) (33 _._ 66 _,_ −20 _._ 68 _,_ 28 _._ 76) (43 _._ 87 _,_ −30 _._ 03 _,_ 27 _._ 14) 0.52 / 10.55

**S2.3.** **Sim-4D and history-augmented conditions**

Sim-4D formulations have a total volume of 200 _𝜇_ L. We measured the colours of 560 formulations on a 15 _𝜇_ L grid
over the fixed-volume composition simplex and used these data to train three LightGBM regressors that predict
the CIELAB channels from the four component volumes (Ke et al. 2017). The 0-shot targets are sim_74 with Lab
(72 _._ 41 _,_ −71 _._ 63 _,_ 32 _._ 26) [reference RGB (0 _,_ 206 _,_ 115)], sim_235 with Lab (64 _._ 69 _,_ −30 _._ 37 _,_ 8 _._ 42) [reference RGB

22

(96 _,_ 171 _,_ 140)] and sim_342 with Lab (70 _._ 58 _,_ 29 _._ 75 _,_ 1 _._ 30) [reference RGB (225 _,_ 152 _,_ 171)]. The 50-shot and
100-shot conditions both use sim_74, with the 50-example set comprising the first 50 records of the 100-example
set. At each history size, all three repeats of the seven language models and both BO methods use the same history
set. As in Real-4D, the first prompt in every Sim-4D condition provides the measured colours of the three dyes
and water as base-colour references. Language models receive the history records before the first decision and
with each feedback message, while BO uses them to initialize its surrogate model. Each run evaluates 12 new
formulations, and its running-best colour error is computed from these 12 online observations.

**S2.4.** **Real-8D pH-dependent colour formulations**
