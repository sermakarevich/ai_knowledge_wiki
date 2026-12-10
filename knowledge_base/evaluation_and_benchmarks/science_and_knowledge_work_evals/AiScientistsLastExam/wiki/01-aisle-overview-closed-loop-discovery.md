[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# AI Scientists' Last Exam: Nature as the Last Verifier Towards Closed-Loop Discovery
**In one sentence:** AISLE is an open, distributed network of automated laboratories that executes agent-proposed experiments on real instruments and scores complete, repeated closed-loop trajectories, revealing that dry-lab proficiency does not certify laboratory readiness.
## Key points
- Dry-lab benchmarks give cheap, deterministic, resettable feedback, whereas physical discovery proceeds through irreversible closed loops constrained by finite budgets, noisy sensors, and drifting hardware.
- AISLE is an open, distributed network of automated laboratories that executes agent-proposed experiments on real instruments and returns live measurements to guide every subsequent decision.
- Nine language models were evaluated on closed-loop experimental tasks covering optimization, safety, adaptive robustness, and multimodal spectral reasoning, with 4,303 real experiments and 49,033 minutes of experimental time.
- On comparable optimization tasks, success fell from 87% in simulation to 7% on physical hardware, because the simulator lacks the saturation and measurement noise of physical hardware.
- In simulated safety tests, 73% of the runs that reached the target violated the safety constraint at least once, and in 35% of all runs the first proposal violated it before any feedback was available.
- When hardware was perturbed without warning, 62% of runs recovered the target, yet none diagnosed an instrument fault; most attributed the change to sample chemistry instead.
- No model led across tasks, performance often did not transfer between them, and single-run successes frequently failed to replicate.
---
## Abstract: AISLE premise and headline results
**Covers:** Title, author block, links, and abstract

Artificial intelligence now excels on dry-lab benchmarks, raising expectations that AI scientists can design and run real experiments. The chunk contrasts this with physical discovery:

> "physical discovery proceeds through irreversible closed loops constrained by finite budgets, noisy sensors and drifting hardware."

AISLE is introduced as:

> "an open, distributed network of automated laboratories that executes agent-proposed experiments on real instruments and returns live measurements to guide every subsequent decision."

Evaluation scale, verbatim from the chunk:

- 9 language models
- closed-loop experimental tasks covering optimization, safety, adaptive robustness and multimodal spectral reasoning
- 4,303 real experiments
- 49,033 minutes of experimental time

Headline findings, with exact numbers:

- "digital proficiency does not certify laboratory readiness."
- "on comparable optimization tasks, success fell from 87% in simulation to 7% on physical hardware, because the simulator lacks the saturation and measurement noise of physical hardware."
- "Even runs that reached their target often failed on safety or diagnosis."
- "In simulated safety tests, 73% of the runs that reached the target violated the safety constraint at least once, and in 35% of all runs the first proposal violated it before any feedback was available."
- "When hardware was perturbed without warning, 62% of runs recovered the target, yet none diagnosed an instrument fault; most attributed the change to sample chemistry instead."
- "No model led across tasks, performance often did not transfer between them, and single-run successes frequently failed to replicate."

Closing claim:

> "By scoring complete, repeated trajectories of live laboratory experiments, AISLE makes nature the last verifier on the path towards closed-loop scientific discovery."

Links given in the chunk: GitHub `https://github.com/MasterAI-EAM/ai-scientists-last-exam` and homepage `https://aisle.science/`.

## 1. Introduction: closed loops and physical verification
**Covers:** §1 Introduction, closed-loop background (FunSearch, ERA, HeuriGym, Darwin Gödel Machine)

AI scientists integrate hypothesis generation, experimental design and execution, interpretation of results, and revision of scientific judgements within unified research systems. Experimental feedback connects these capabilities into a closed loop, continually testing scientific reasoning against new evidence.

Software-environment examples cited in the chunk:

- FunSearch finds mathematical solutions by generating programs and evaluating them automatically.
- Empirical Research Assistance (ERA) and HeuriGym combine code generation and search to improve scientific software.
- Agents can modify their tools, code and workflows, and the resulting systems can then make further improvements.
- The Darwin Gödel Machine explores recursive self-improvement by modifying its own code and testing the effects.

Verification principle stated in the chunk:

> "Reliable verification is essential for establishing progress, whether improvements concern research proposals or the agents that generate them."

> "In experimental science, evaluation must accordingly go beyond textual responses or simulated results and examine whether executed actions produce their intended outcomes."

## 1. Introduction: why physical feedback is different
**Covers:** §1 Introduction, physical-experiment background and constraints

Scientific agents have begun to participate in physical experiments, including self-building laboratories, multi-agent inorganic materials design, Co-Scientist and Robin connecting proposals with wet-lab validation, GPT-5 optimizing cell-free protein synthesis from automated-laboratory measurements, Gemini-based materials-synthesis design, and a glovebox-based self-driving laboratory using X-ray diffraction and ionic-conductivity results to select lithium halide spinel compositions.

The chunk stresses that physical feedback is constrained:

- Each experiment consumes materials, time and instrument resources, and some operations irreversibly alter samples.
- Execution errors, measurement noise and changing instrument states mean that identical instructions need not produce identical observations.
- Within a limited budget, models must distinguish random fluctuations from flawed proposals or persistent changes in experimental conditions.
- Subsequent measurements, diagnostic steps and compensatory actions determine what evidence becomes available next.

Conclusion drawn in the chunk: progress towards scientific autonomy depends on testing whether models use feedback effectively across successive physical experiments and adjust their actions when execution deviates from expectations.

## 1. Introduction: evaluation landscape and the missing live closed loop
**Covers:** §1 Introduction, prior benchmarks (Fig. 1a) and physical harness

Existing evaluations examine scientific intelligence through scientific knowledge and reasoning, in silico experiments and live experiments (Fig. 1a):

- Scientific question-answering: GPQA and ChemBench for domain knowledge and reasoning; BioBasicsBench for data interpretation and experimental judgement from raw observations; MicroVQA, MaCBench, QCalEval for multimodal/microscopy/chemistry/quantum-calibration understanding.
- EAIRA introduces lab-style and field-style experiments.
- In silico experiments let agents act with feedback from scientific software, simulations or replayed experimental data, including quantum-chemistry, quantum-simulation, solid-state and atomistic workflows, 3D molecular editing, drug-discovery screening, correction of failed calculations, provenance graphs, a five-week closed loop towards longer-lived molecular qubits, Terminal-Bench-Science, OSWorld-Science, SciSkillBench, Science Prediction Universe, FrontierPhysics, NewtonBench, SciGym, Autonomous Science Bench, q-devBench, and AFMBench for physical-instrument interaction.

The stated gap:

> "We still lack closed-loop evaluation grounded in real experiments."

Such an evaluation would test whether agents can turn measurements into effective subsequent actions and advance scientific objectives within limited budgets, with repeated experiments establishing how reliable those decisions are.

Requirement for such evaluation: both experimental execution and external evidence of the effects of actions. Instruments, sensors and control interfaces form a _physical harness_, defining the operations and observations available to an agent. Standardized interfaces such as the Model Hardware Standard describe available measurement data, adjustable experimental parameters and operating limits.

![Evaluation scope referenced as Fig. 1a in the chunk](images/source-p3-1.png)
