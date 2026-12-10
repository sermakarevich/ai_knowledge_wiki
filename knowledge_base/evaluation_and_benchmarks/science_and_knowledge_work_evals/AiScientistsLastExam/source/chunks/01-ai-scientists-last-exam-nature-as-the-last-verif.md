# **AI Scientists' Last Exam: Nature as the Last Verifier** **Towards Closed-Loop Discovery**

## **AI Scientists' Last Exam: Nature as the Last Verifier** **Towards Closed-Loop Discovery**

**Gan** **Zhang** **[1,†]** **,** **Xu** **Huang** **[2,†]** **,** **Hubert** **He** **[3,†]** **,** **JiaEn** **Yee** **[4]** **,** **Taoyuze** **Lv** **[1]** **,** **Sen** **Yang** **[1]** **,** **Han** **Hao** **[5]** **,** **Suman** **Raj** **[6,7]** **,** **Bin** **Cao** **[8]** **,**
**Zijian** **Zhang** **[5,9]** **,** **Bram** **Hoex** **[3]** **,** **David** **Ming** **Segura** **[10]** **,** **Gabriel** **Gibberd** **[10]** **,** **Huichi** **Zhou** **[8]** **,** **Matthew** **Hart** **[10]** **,** **Qibin** **Sun** **[1]** **,**
**Shixiang** **Tang** **[11]** **,** **Wenjie** **Zhang** **[3]** **,** **Yan** **Song** **[8]** **,** **Yang** **Cao** **[5]** **,** **Yingheng** **Wang** **[12]** **,** **Yuchen** **Zeng** **[13]** **,** **Qianxiao** **Li** **[14]** **,** **Tianyu**
**Shi** **[15]** **,** **Kedar** **Hippalgaonkar** **[16]** **,** **Tomasz** **Bednarz** **[17]** **,** **Anton** **van** **den** **Hengel** **[18]** **,** **Jun** **Wang** **[8]** **,** **Carla** **P.** **Gomes** **[12]** **,** **Tonio**
**Buonassisi** **[19,20]** **,** **Gerbrand** **Ceder** **[2]** **,** **Philip** **Torr** **[11]** **,** **Jessica** **Yajie** **Jiang** **[3,*]** **,** **Varinia** **Bernales** **[5,21,*]** **,** **Dong** **Gong** **[3,*]** **,** **Zekun**
**Ren** **[4,*]** **, Alán Aspuru-Guzik** **[5,9,17,21,22,*]** **, Ian Foster** **[6,7,*]** **, Philippe Schwaller** **[10,*]** **, Tong Xie** **[1,3,*]**

1GreenDynamics; 2University of California, Berkeley (UCB); 3University of New South Wales(UNSW); 4Berkeley Education Alliance for
Research in Singapore (BEARS); [5] University of Toronto; [6] University of Chicago (UChicago); [7] Argonne National Laboratory (ANL); [8] University
College London (UCL); [9] Vector Institute for Artificial Intelligence; [10] École Polytechnique Fédérale de Lausanne (EPFL); [11] University of
Oxford; [12] Cornell University; [13] Microsoft Research; [14] National University of Singapore (NUS); [15] McGill University; [16] Nanyang Technological
University; [17] NVIDIA; [18] Australian Institute for Machine Learning (AIML), Adelaide University; [19] Massachusetts Institute of Technology
(MIT); [20] Swiss Center for Electronics and Microtechnology (CSEM); [21] Acceleration Consortium, University of Toronto; [22] Canadian Institute

for Advanced Research (CIFAR)

         - [GitHub](https://github.com/MasterAI-EAM/ai-scientists-last-exam)         - [Homepage](https://aisle.science/)

**Artificial intelligence (AI) now excels on dry-labbenchmarks,** **raising expectations that AI scientists can**
**design and run real experiments.** **Yet such benchmarks provide cheap, deterministic, resettable feedback,**
**whereas physical discovery proceeds through irreversible closed loops constrained by finite budgets, noisy**
**sensors and drifting hardware.** **Here we introduce AI Scientists' Last Exam (AISLE), an open, distributed**
**network of automated laboratories that executes agent-proposed experiments on real instruments and**
**returns live measurements to guide every subsequent decision.** **We evaluated nine language models on**
**closed-loop experimental tasks covering optimization, safety, adaptive robustness and multimodal spectral**
**reasoning,** **with** **4,303** **real** **experiments** **and** **49,033** **minutes** **of** **experimental** **time.** **We** **find** **that** **digital**
**proficiency does not certify laboratory readiness.** **Models faced a steep sim-to-bench gap:** **on comparable**
**optimization tasks, success fell from 87% in simulation to 7% on physical hardware, because the simulator**
**lacks the saturation and measurement noise of physical hardware.** **Even runs that reached their target often**
**failed on safety or diagnosis.** **In simulated safety tests, 73% of the runs that reached the target violated**
**the safety constraint at least once, and in 35% of all runs the first proposal violated it before any feedback**
**was available.** **When hardware was perturbed without warning, 62% of runs recovered the target, yet none**
**diagnosed** **an** **instrument** **fault;** **most** **attributed** **the** **change** **to** **sample** **chemistry** **instead.** **No** **model** **led**
**across tasks, performance often did not transfer between them, and single-run successes frequently failed**
**to replicate.** **By scoring complete, repeated trajectories of live laboratory experiments, AISLE makes nature**
**the last verifier on the path towards closed-loop scientific discovery.**

**1.** **Introduction**

AI scientists integrate hypothesis generation, experimental design and execution, interpretation of results, and
revision of scientific judgements within unified research systems (Feng et al. 2026; King 2026). Experimental
feedback connects these capabilities into a closed loop, continually testing scientific reasoning against new evidence
(Tom et al. 2024). In software environments, FunSearch finds mathematical solutions by generating programs and

evaluating them automatically. Empirical Research Assistance (ERA) and HeuriGym combine code generation and

_†These authors contributed equally._ _*Corresponding authors._ _AISLE team contact:_ _[aisle.science@gmail.com.](mailto:aisle.science@gmail.com)_ 1

search to improve scientific software (Aygün et al. 2026; Chen et al. 2026a; Romera-Paredes et al. 2024). Agents
can also modify their tools, code and workflows, and the resulting systems can then make further improvements
(Cao et al. 2026a; Huang et al. 2025a; Zhang et al. 2026b). The Darwin Gödel Machine explores this path

towards recursive self-improvement by modifying its own code and testing the effects (Zhang et al. 2025). Reliable
verification is essential for establishing progress, whether improvements concern research proposals or the agents
that generate them (Aspuru-Guzik and Bernales 2026). In experimental science, evaluation must accordingly
go beyond textual responses or simulated results and examine whether executed actions produce their intended
outcomes.

Scientific agents have begun to participate in physical experiments (Cao et al. 2025; Darvish et al. 2025b; Müller
et al. 2026b; Yoshikawa et al. 2023). Self-building laboratories go further. With a scientific goal, agents design
the laboratory layout, its digital twin, robot skills, and experimental workflows, then validate them by running
experiments (Bai et al. 2026b). Multi-agent systems also carry inorganic materials design through synthesizability
prediction to synthesis planning (Kim et al. 2026). Co-Scientist and Robin connect AI-generated research proposals
with wet-lab validation (Ghareeb et al. 2026; Gottweis et al. 2026). GPT-5 has used measurements from an
automated laboratory to optimize cell-free protein synthesis (Smith et al. 2026). Gemini-based systems have
also been applied to experimental design for materials synthesis (Schmidgall et al. 2026). In a glovebox-based
self-driving laboratory for air-sensitive solid-state synthesis, language-model agents used X-ray diffraction and ionicconductivity results to guide the selection of lithium halide spinel compositions (Fei et al. 2026). Physical feedback,
however, is neither unlimited nor a noise-free account of an action’s effects. Each experiment consumes materials,
time and instrument resources, and some operations irreversibly alter samples. Execution errors, measurement
noise and changing instrument states mean that identical instructions need not produce identical observations
(Fang et al. 2026; Klimesch et al. 2026). Within a limited budget, models must distinguish random fluctuations from

flawed proposals or persistent changes in experimental conditions. Their subsequent measurements, diagnostic
steps and compensatory actions determine what evidence becomes available next. Progress towards scientific
autonomy thus depends on testing whether models use feedback effectively across successive physical experiments
and adjust their actions when execution deviates from expectations.

Existing evaluations examine scientific intelligence through scientific knowledge and reasoning, in silico experiments and live experiments (Fig. 1a). Scientific question-answering benchmarks such as GPQA and ChemBench
assess domain knowledge and reasoning (Mirza et al. 2025; Rein et al. 2024). BioBasicsBench uses raw experimental observations to assess data interpretation and experimental judgement (OpenAI 2026). MicroVQA
assesses multimodal scientific understanding and reasoning in microscopy, MaCBench in chemistry and materials
research and QCalEval in the reading of quantum-calibration plots (Alampara et al. 2025; Burgess et al. 2025;
Cao et al. 2026b). EAIRA introduces lab-style and field-style experiments (Cappello et al. 2026). In silico experiments also let agents act and use feedback from scientific software, simulations or replayed experimental
data (Pérez-Sánchez et al. 2026b; Zhang et al. 2026b). Agents of this kind turn natural-language requests into
executed quantum-chemistry, quantum-simulation, solid-state and atomistic workflows, edit molecular structures
in three dimensions and run drug-discovery screening campaigns, and they correct failed calculations from the
errors the software returns (Aspuru-Guzik and Bernales 2025; Choi et al. 2026; Gustin et al. 2026a; Hari Kumar
et al. 2026; Ko et al. 2026; Müller et al. 2026a; Pérez-Sánchez et al. 2026a; Zou et al. 2025). Typed execution
graphs record the provenance of each of their steps (Bai et al. 2026a), and a team of supervised agents has
run a five-week closed loop of predictions and calculations towards longer-lived molecular qubits (Gustin et al.
2026b). Terminal-Bench-Science addresses scientific computing workflows, OSWorld-Science scientific software
operation and SciSkillBench research task execution (Dai et al. 2026; Huang et al. 2025b; Terminal-Bench-Science
Team 2026). Science Prediction Universe (SPU) allows agents to use computational tools to predict hidden
experimental outcomes, without returning the target measurements during a run (Tu et al. 2026). FrontierPhysics
extends evaluation to end-to-end physics research, assessing research quality through outcome verification and
expert-designed criteria (You et al. 2026). NewtonBench assesses scientific law discovery through interactive
experimentation, whereas SciGym evaluates scientific discovery in simulated systems (Duan et al. 2025; Zheng
et al. 2025). Autonomous Science Bench uses experimental data replay or simulation to evaluate experiment
selection and model learning under limited budgets (Wen and Liu 2026). q-devBench reconstructs real experimental tasks as virtual instruments, enabling reproducible evaluation of instrument-centred agents (Cai et al.
2026). AFMBench extends evaluation to interaction with physical instruments (Mandal et al. 2025). We still lack
closed-loop evaluation grounded in real experiments. Such an evaluation would test whether agents can turn
measurements into effective subsequent actions and advance scientific objectives within limited budgets, and
repeated experiments would establish how reliable those decisions are.

Such evaluation requires both experimental execution and external evidence of the effects of actions. Instruments,
sensors and control interfaces form a _physical harness_, defining the operations and observations available to an agent
(Ren et al. 2026). Standardized interfaces such as the Model Hardware Standard describe available measurement

data, adjustable experimental parameters and operating limits, enabling models to access instruments (Anthropic

2

![](../images/source-p3-1.png)
