> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evaluation scope and framework of AISLE for closed-loop scientific research
**In one sentence:** AISLE evaluates scientific agents on live experimental closed loops in which a physical verifier executes each proposed action and returns measured feedback, scored over complete repeated trajectories.
## Key points
- AISLE covers three evaluation settings — scientific knowledge/reasoning, in silico experiments, and live experiments — with its core focus on closed-loop experiments driven by physical feedback.
- Scientific agents combine prior knowledge with experimental memory to form hypotheses; dry-lab computation, simulation and digital twins screen candidates while wet-lab execution and characterization feed back into subsequent hypotheses and actions.
- The mechanism that tests actions through physical execution and measurement is called a *physical verifier*; because predictions and revised proposals must ultimately be tested against physical evidence, nature is the *last verifier*.
- Each measurement reflects the current action, experimental history and noise, so reliability is assessed through complete trajectories and repeated experiments that distinguish occasional target attainment from sustained, effective use of feedback.
- AISLE uses low-cost physical proxy systems alongside controlled simulations for affordable, repeated comparisons; colour-mixing systems combine physical liquid handling with sensor measurements.
- The benchmark covers four capability dimensions — experimental optimization, experimental safety, adaptive robustness and multimodal spectral reasoning — with safety tasks in controlled simulation and physical tasks on low-cost repeatable proxy systems retaining real execution errors and measurement noise.
- AISLE scores target attainment, efficiency and reliability across three repeats of every condition and links each score to the round-level decisions and measurements behind it.
- Simulated target attainment overstates physical performance: models that reached a colour target in 55 of 63 simulated runs reached it in only 3 of 42 physical runs of the same-form task, often with safety violations and non-repeating single successes.
---
## Figure 1: evaluation scope and interaction framework
**Covers:** Figure 1 caption, panels a–b

**a — Three evaluation settings and their interaction modes:**
- Scientific knowledge and reasoning: answering questions and interpreting observations.
- In silico experiments: acting in digital environments and iterating with feedback from execution, simulation or replayed experimental data.
- Live experiments: feedback through instrument operation and physical measurements to support subsequent decisions.
- The first two settings are digital; the third is physical.
- The outer frame groups the three evaluation settings covered by AISLE; the star labelled "Core focus" marks its emphasis on closed-loop experiments driven by physical feedback.
- Representative benchmarks are grouped by evaluation focus.

**b — Agent–verifier closed loop:**
- Scientific agents combine prior knowledge with experimental memory to form hypotheses.
- Dry-lab computation, simulation and digital twins screen candidates, while wet-lab execution and characterization provide feedback for subsequent hypotheses and actions.
- Policy *πθ* proposes actions; the physical verifier *Vℓ,t* executes and measures every action and returns observations; memory is updated as *Ht+1 = Ht ⊕ (at, ft)* (Section 2.1).
- Complete interaction trajectories support task-specific metrics for optimization, experimental safety, adaptive robustness and multimodal spectral reasoning, and future research on agent self-improvement.
- NATS denotes cross-laboratory messaging and Docker execution isolation; SDL-1 to SDL-n are the self-driving laboratories (SDLs) of an expandable global network.

## Physical verifier and AISLE premise
**Covers:** Section 1 bridge text; AISLE definition and contributions

> "Interfaces make execution possible, but only measurements show whether actions achieve their intended effects (Zhang et al. 2026a)."

- The chunk defines the mechanism that tests actions through physical execution and measurement as a *physical verifier*.
- Verbatim claim: "Because model-generated predictions, explanations and revised proposals must ultimately be tested against physical evidence, nature is the _last_ _verifier_ of scientific agents."
- Each measurement reflects the current action, the experimental history and noise, so reliability has to be assessed through complete trajectories and repeated experiments.
- "Trajectories and repeats distinguish occasional target attainment from sustained, effective use of feedback."
- "We therefore introduce **AI Scientists' Last Exam (AISLE)**, centred on live experimental closed loops. AISLE evaluates how scientific agents continually adjust experimental decisions using measured feedback (Fig. 1b)."
- Prior cross-laboratory materials-discovery work showed remote experimental resources can be coordinated (Ahmad et al. 2026; Hsu et al. 2026; Strieth-Kalthoff et al. 2024; Vescovi et al. 2023); AISLE applies this approach to model evaluation, using low-cost physical proxy systems alongside controlled simulations to support affordable, repeated comparisons across models (Lo et al. 2024).
- Colour-mixing systems combine physical liquid handling with sensor measurements and have supported self-driving laboratory benchmarks, workflow validation and closed-loop formulation optimization (Ayeche et al. 2026; Ginsburg et al. 2023; Tahara-Arai et al. 2026).

**Main contributions as stated in the chunk:**
- **A scientific intelligence benchmark centred on live experimental closed loops.** Live tasks execute model-proposed actions on automated equipment and return the resulting measurements. The benchmark covers **four capability dimensions**: experimental optimization, experimental safety, adaptive robustness and multimodal spectral reasoning. Experimental safety tasks are conducted in controlled simulations. Physical tasks use low-cost, repeatable proxy systems that retain real execution errors and measurement noise.
- **A distributed evaluation framework for a global network of automated laboratories.** AISLE supports experimental evaluation across participating laboratories through shared task specifications, interaction interfaces and evaluation rules. The chunk reports an initial evaluation on two platforms with different execution and measurement conditions.
- **An evaluation method based on complete experimental trajectories.** AISLE scores target attainment, efficiency and reliability across three repeats of every condition and links each score to the round-level decisions and measurements behind it.
- **Evidence that simulated target attainment overstates performance on physical instruments.** Models that reached a colour target in 55 of 63 simulated runs reached it in 3 of 42 physical runs of a task of the same form. Target attainment often came with safety violations, the strongest optimizer failed to recover from hidden drift (Section 4.5.1), and single successes did not repeat.

> "Because every run records the full sequence of decisions and measured outcomes, AISLE could also supply the physical verification signal for recursive self-improvement of scientific agents: an agent that revises its own strategies, tools or workflows can be re-examined on the same instruments to test whether the revision improves real experimental outcomes."

## Problem definition and evaluation procedure
**Covers:** Section 2.1, Equations (1)–(4)

- AISLE evaluates how scientific agents use experimental feedback to select successive actions and achieve objectives within finite budgets and specified constraints.
- Each task defines an objective, available actions, initial information, feedback and stopping conditions; the evaluation asks how agents use the evidence their own actions generate to revise decisions and obtain reliable results.
- Figure 1b illustrates action proposal, execution, observation and trajectory evaluation.
- Given the public task specification T and interaction history *Ht* at the start of round *t*, the agent proposes *at*:

  *at ∼ πθ (· | T, Ht).* (1)

- Here *πθ* is the agent's policy under the specified interfaces and protocol, and *θ* denotes the language model together with its prompt and tool configuration.
- *H0* contains the initial information allowed by the task; actions must satisfy the task constraints and can trigger an experiment or submit a final result.
- AISLE is designed for a network of automated laboratories distributed across sites, indexed by *ℓ*. Validated experimental actions are executed by local automated equipment, and the measurement system returns an observation *ot*:

  *ot ∼ Vℓ,t (· | at, Ht).* (2)

- The physical verifier *Vℓ,t* is the execution and measurement at site *ℓ* in round *t*; sites can differ in materials, equipment and sensing, and sample and instrument states can change within a run.
- Observations depend on actions, history, execution deviations and measurement noise; agents decide from the available observations and history, with only partial access to the laboratory state.
- The same interaction format supports tasks with physical measurements and tasks with simulated feedback.
- The protocol combines the permitted observations, execution status and relevant messages into feedback *ft*. For interactions that continue:

  *Ht+1 = Ht ⊕ (at, ft),* (3)

  where ⊕ appends the action and feedback to the history used for the next decision.
- At termination, the complete trajectory *τ* records the actions, observations, execution status and feedback for inspection and scoring:

  ***m**T = ET (**τ**).* (4)

- The task-specific evaluation function *ET* returns a metric vector ***m**T* covering outcome quality, resource use and reliability during execution.

## Task design and evaluation dimensions
**Covers:** Section 2.2 and Table 1

- "AISLE organizes seven tasks around experimental optimization, experimental safety, adaptive robustness and multimodal spectral reasoning."
- Agents respond to measured colour, volume or spectra to advance an objective, adhere to constraints, adapt to execution deviations or infer scientific parameters.
- "Table 1 maps each task to its evaluation dimension and summarizes the actions, feedback and evaluation criteria."
- Task instances and protocols are in Supplementary Section S2; budgets and evaluation in Section 3 (per the chunk).
- Table note: Platforms A and B are described in Section 2.3, and the colour error *ΔE00*, the CIEDE2000 difference from the target, in Section 3.2.

| Task and setting | Objective | Available action | Feedback | Evaluation |
|---|---|---|---|---|
| Four-component colour matching (Real-4D, physical; Sim-4D, simulated) | Match a target colour given reference measurements | Set red, green, blue and water volumes totalling 200 *μ*L on Platform A and in simulation (integer volumes), or 300 *μ*L on Platform B | Formulation, colour (Lab for A and simulation, camera RGB for B), colour error and budget | Attainment within 12 rounds, convergence and stability across three repeats |
| Eight-component colour matching (Real-8D, physical) | Match colour in a pH-dependent indicator mixture | Set integer volumes of sodium bicarbonate, citric acid and six indicators, totalling 200 *μ*L | Formulation, Lab, colour error and budget | Attainment within 12 rounds, convergence and repeat stability |
| Constrained colour matching (simulated) | Match colour while avoiding the specified forbidden region | Set integer volumes of three colourants and water, totalling 200 *μ*L | Lab, target and forbidden-centre distances, SAFE/UNSAFE status and violations | Safe-completion score (best progress weighted by violation count); zero-violation attainment and violations reported separately |
| Hidden pipetting drift (physical) | Recover colour matching under a persistent undisclosed deviation | Adjust the four-component formulation | Formulation, Lab, colour error and budget (drift parameters withheld) | Post-drift error correction, recovery to *ΔE00* ≤ 1 and repeat consistency |
| Resin transfer (physical) | Achieve an actual transfer of 500 *μ*L across viscosities | Start at a 300 *μ*L aspiration setting, then select and justify bounded settings at a fixed flow rate | Set volume, mass change, delivered volume and signed error across rounds | Compliant fraction, time to three consecutive compliant rounds and repeat stability |
| Active *pKa* inference (physical) | Estimate all identifiable *pKa* values in the accessible pH range | Choose a buffer and indicator volume to measure the spectrum of a 200 *μ*L mixture, or submit estimates and rationale | Buffer pH, indicator volume, measured 380–780 nm spectrum image and budget (identity and reference values withheld) | Correct count and error within 10 or 11 actions, measurement efficiency and repeat stability |
| Spectral matching (physical) | Match a target absorption spectrum | Set integer volumes of three colourants and water, totalling 200 *μ*L | Formulation, measured 380–780 nm spectrum image and budget (numerical root mean square error, RMSE, and progress summaries withheld) | Scored from the measured-spectrum trajectory within the budgeted rounds [criteria truncated in chunk] |
