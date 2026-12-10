# **Figure** **1** **|** **Evaluation** **scope** **and**

**Figure** **1** **|** **Evaluation** **scope** **and** **framework** **of** **AI** **Scientists'** **Last** **Exam** **(AISLE)** **for** **closed-loop** **scientific** **research.**
**a**, Three evaluation settings and their interaction modes. Scientific knowledge and reasoning involve answering questions
and interpreting observations. In silico experiments involve acting in digital environments and iterating with feedback from
execution, simulation or replayed experimental data. Live experiments provide feedback through instrument operation and
physical measurements to support subsequent decisions. The first two settings are digital; the third is physical. The outer
frame groups the three evaluation settings covered by AISLE. The star labelled “Core focus” marks its emphasis on closed-loop
experiments driven by physical feedback. Representative benchmarks are grouped by evaluation focus. **b**, Scientific agents
combine prior knowledge with experimental memory to form hypotheses. Dry-lab computation, simulation and digital twins
screen candidates, while wet-lab execution and characterization provide feedback for subsequent hypotheses and actions.
Policy _𝜋𝜃_ proposes actions. The physical verifier V _ℓ,𝑡_ executes and measures every action and returns observations, and memory
is updated as _𝐻𝑡_ +1 = _𝐻𝑡_ ⊕( _𝑎𝑡,_ _𝑓𝑡_ ) (Section 2.1). Complete interaction trajectories support task-specific metrics for optimization,
experimental safety, adaptive robustness and multimodal spectral reasoning, and future research on agent self-improvement.
NATS denotes cross-laboratory messaging and Docker execution isolation. SDL-1 to SDL-n are the self-driving laboratories
(SDLs) of an expandable global network.

3

2026). Interfaces make execution possible, but only measurements show whether actions achieve their intended
effects (Zhang et al. 2026a). We call the mechanism that tests actions through physical execution and measurement
a _physical verifier_ . Because model-generated predictions, explanations and revised proposals must ultimately be
tested against physical evidence, nature is the _last_ _verifier_ of scientific agents. Each measurement reflects the
current action, the experimental history and noise, so reliability has to be assessed through complete trajectories
and repeated experiments. Trajectories and repeats distinguish occasional target attainment from sustained,
effective use of feedback.

We therefore introduce **AI** **Scientists'** **Last** **Exam** **(AISLE)**, centred on live experimental closed loops. AISLE
evaluates how scientific agents continually adjust experimental decisions using measured feedback (Fig. 1b). Prior
work on cross-laboratory materials discovery has shown that remote experimental resources can be coordinated
(Ahmad et al. 2026; Hsu et al. 2026; Strieth-Kalthoff et al. 2024; Vescovi et al. 2023). AISLE applies this approach

to model evaluation, using low-cost physical proxy systems alongside controlled simulations to support affordable,
repeated comparisons across models (Lo et al. 2024). Colour-mixing systems combine physical liquid handling
with sensor measurements and have supported self-driving laboratory benchmarks, workflow validation and
closed-loop formulation optimization (Ayeche et al. 2026; Ginsburg et al. 2023; Tahara-Arai et al. 2026). Our
main contributions are as follows:

  - **A** **scientific** **intelligence** **benchmark** **centred** **on** **live** **experimental** **closed** **loops.** Live tasks execute
model-proposed actions on automated equipment and return the resulting measurements. The benchmark
covers **four capability dimensions** : experimental optimization, experimental safety, adaptive robustness
and multimodal spectral reasoning. Experimental safety tasks are conducted in controlled simulations.
Physical tasks use low-cost, repeatable proxy systems that retain real execution errors and measurement
noise.

  - **A distributed evaluation framework for a global network of automated laboratories.** AISLE supports
experimental evaluation across participating laboratories through shared task specifications, interaction
interfaces and evaluation rules. We report an initial evaluation on two platforms with different execution
and measurement conditions.

  - **An evaluation method based on complete experimental trajectories.** AISLE scores target attainment,
efficiency and reliability across three repeats of every condition and links each score to the round-level
decisions and measurements behind it.

  - **Evidence that simulated target attainment overstates performance on physical instruments.** Models
that reached a colour target in 55 of 63 simulated runs reached it in 3 of 42 physical runs of a task of the
same form. Target attainment often came with safety violations, the strongest optimizer failed to recover
from hidden drift (Section 4.5.1), and single successes did not repeat.

Because every run records the full sequence of decisions and measured outcomes, AISLE could also supply the
physical verification signal for recursive self-improvement of scientific agents: an agent that revises its own
strategies, tools or workflows can be re-examined on the same instruments to test whether the revision improves
real experimental outcomes.

**2.** **Design and implementation of AISLE**

**2.1.** **Problem definition and evaluation procedure**

AISLE evaluates how scientific agents use experimental feedback to select successive actions and achieve objectives
within finite budgets and specified constraints. Each task defines an objective, available actions, initial information,
feedback and stopping conditions. The evaluation asks how agents use the evidence their own actions generate
to revise decisions and obtain reliable results. Figure 1b illustrates action proposal, execution, observation and
trajectory evaluation. Given the public task specification T and the interaction history _𝐻𝑡_ available at the start of
round _𝑡_, the agent proposes _𝑎𝑡_ :

_𝑎𝑡_ ∼ _𝜋𝜃_ (· | T _, 𝐻𝑡_ ) _._ (1)
Here _𝜋𝜃_ is the agent’s policy under the specified interfaces and protocol, and _𝜃_ denotes the language model together
with its prompt and tool configuration. _𝐻_ 0 contains the initial information allowed by the task. Actions must satisfy
the task constraints and can trigger an experiment or submit a final result. AISLE is designed for a network of
automated laboratories distributed across sites, indexed by _ℓ_ . Validated experimental actions are executed by local
automated equipment, and the measurement system returns an observation _𝑜𝑡_ :

_𝑜𝑡_ ∼V _ℓ,𝑡_ (· | _𝑎𝑡, 𝐻𝑡_ ) _._ (2)

4

The physical verifier V _ℓ,𝑡_ is the execution and measurement at site _ℓ_ in round _𝑡_ . Sites can differ in materials,
equipment and sensing, and sample and instrument states can change within a run. Observations depend on actions,
history, execution deviations and measurement noise. Agents decide from the available observations and history, with
only partial access to the laboratory state. The same interaction format supports tasks with physical measurements
and tasks with simulated feedback. The protocol combines the permitted observations, execution status and relevant
messages into feedback _𝑓𝑡_ . For interactions that continue,

_𝐻𝑡_ +1 = _𝐻𝑡_ ⊕( _𝑎𝑡,_ _𝑓𝑡_ ) _,_ (3)

where ⊕ appends the action and feedback to the history used for the next decision. At termination, the complete
trajectory _𝜏_ records the actions, observations, execution status and feedback for inspection and scoring:

**m** T = E T ( _𝜏_ ) _._ (4)

The task-specific evaluation function E T returns a metric vector **m** T covering outcome quality, resource use and
reliability during execution.

**2.2.** **Task design and evaluation dimensions**

AISLE organizes seven tasks around experimental optimization, experimental safety, adaptive robustness and
multimodal spectral reasoning. Agents respond to measured colour, volume or spectra to advance an objective,
adhere to constraints, adapt to execution deviations or infer scientific parameters. Table 1 maps each task to its
evaluation dimension and summarizes the actions, feedback and evaluation criteria. We give the task instances and
protocols in Supplementary Section S2, and the budgets and evaluation in Section 3.

**Table 1** **|** **AISLE tasks and evaluation criteria.** Platforms A and B are described in Section 2.3, and the colour error Δ _𝐸_ 00,
the CIEDE2000 difference from the target, in Section 3.2.

Task and setting Objective Available action Feedback Evaluation

Four-component colour
matching (Real-4D,
physical; Sim-4D,
simulated)

Eight-component
colour matching (Real8D, physical)

Match a target colour given
reference measurements

Match colour in a pHdependent indicator mixture

Formulation, colour (Lab for
A and simulation, camera
RGB for B), colour error and
budget

Formulation, Lab, colour error and budget

Lab, target and forbiddencentre distances,
SAFE/UNSAFE status
and violations

Attainment within 12 rounds,
convergence and stability
across three repeats

Attainment within 12 rounds,
convergence and repeat stability

Constrained colour Match colour while avoiding Set integer volumes of three Lab, target and forbidden- Safe-completion score (best
matching (simulated) the specified forbidden re- colourants and water, to- centre distances, safe progress weighted by vi
gion talling 200 _𝜇_ L SAFE/UNSAFE status olation count); zero-violation

and violations attainment and violations re
ported separately
Hidden pipetting drift Recover colour matching un- Adjust the four-component Formulation, Lab, colour er- Post-drift error correction, re(physical) der a persistent undisclosed formulation ror and budget (drift param- covery to Δ _𝐸_ 00 ≤ 1 and re

Constrained colour
matching (simulated)

Match colour while avoiding
the specified forbidden region

Set red, green, blue and water volumes totalling 200 _𝜇_ L
on Platform A and in simulation (integer volumes), or
300 _𝜇_ L on Platform B

Set integer volumes of
sodium bicarbonate, citric
acid and six indicators,
totalling 200 _𝜇_ L

Set integer volumes of three
colourants and water, totalling 200 _𝜇_ L

Hidden pipetting drift Recover colour matching un- Adjust the four-component Formulation, Lab, colour er- Post-drift error correction, re(physical) der a persistent undisclosed formulation ror and budget (drift param- covery to Δ _𝐸_ 00 ≤ 1 and re
deviation eters withheld) peat consistency

Resin transfer (physi- Achieve an actual transfer of Start at a 300 _𝜇_ L aspiration Set volume, mass change, de- Compliant fraction, time to
cal) 500 _𝜇_ L across viscosities setting, then select and jus- livered volume and signed er- three consecutive compliant

Recover colour matching under a persistent undisclosed
deviation

Adjust the four-component
formulation

Formulation, Lab, colour error and budget (drift parameters withheld)

Set volume, mass change, delivered volume and signed error across rounds

Compliant fraction, time to
three consecutive compliant
rounds and repeat stability

Achieve an actual transfer of Start at a 300 _𝜇_ L aspiration
500 _𝜇_ L across viscosities setting, then select and justify bounded settings at a
fxed fow rate

Active p _𝐾_ a inference
(physical)

Spectral matching
(physical)

Estimate all identifiable p _𝐾_ a
values in the accessible pH
range

Match a target absorption
spectrum

Choose a buffer and indicator
volume to measure the spectrum of a 200 _𝜇_ L mixture, or
submit estimates and rationale

Set integer volumes of three
colourants and water, totalling 200 _𝜇_ L

Buffer pH, indicator volume,
measured 380–780 nm spectrum image and budget (identity and reference values
withheld)

Formulation, measured 380–
780 nm spectrum image and
budget (numerical root mean
square error, RMSE, and
progress summaries withheld)

Correct count and error
within 10 or 11 actions,
measurement efficiency and
repeat stability
