# **2. Related Work**

### **2. Related Work**


**2.1.** **Generative agent environments**

Park et al. (2023) showed that memory, reflection, and planning could sustain believable behavior

among 25 agents in Smallville. Work since has moved into episodic evaluation: SOTOPIA and

successors (Wang et al., 2024b; Zhou et al., 2024) place agents in constructed scenarios with assigned

social goals, buying controlled measurement at the cost of endogeneity. Closest to ours is AgentSociety

(Piao et al., 2025, 2026), which simulates urban populations over real road networks and points


of interest with macroeconomic and social layers. Its validation operates on aggregate outcomes: a

simulation is credited when polarization, diffusion, or mobility matches patterns reported in prior

work. Concordia Island supports the same class of macro-level experiment, but is built around a

question those experiments presuppose—whether the individuals generating aggregate outcomes

have psychologically coherent, culturally situated lives. Our target is the interface between individual

psychology and culture, thus we instantiate populations from communities in the United States,

Nigeria, and India, and assess both psychological properties and the cultural content of what agents

say and compare them cross culturally.


**2.2.** **Validating generative agents as models of people**

Generative agents can reproduce human experimental phenomena under specific computational

conditions, with behavioral replication depending heavily on architectural scaffolding rather than

base model capability alone (Aher et al., 2023; Cross et al., 2025). Several studies demonstrate strong

predictive fidelity: Ashokkumar et al. (2026) show LLMs forecasting human treatment effects across

dozens of pre-registered survey experiments; Argyle et al. (2023) show persona backstory conditioning


3

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


reproducing demographically patterned survey distributions; Horton et al. (2023) recovers behavioral

economics benchmarks; and Park et al. (2024) construct interview-grounded agents rivaling human

test-retest reliability on held-out questionnaires. A parallel literature marks the limits (Anthis

et al., 2025): Dillion et al. (2023) find near-ceiling alignment with human moral judgments coupled

with collapsed response variance; Bisbee et al. (2024) likewise report artificially low variance with

overconfidence; Bail (2024) cautions that training-data bias produces unknown distortions.


Crucially, isolated replication or treatment prediction verifies only that an elicited output points in

the expected direction on a targeted instrument. It remains silent on psychometric construct validity—

whether the instrument operates as a coherent psychological measure—and on the continuity of the

simulated life lived between measurements. Our framework addresses both.


**2.3.** **LLM-as-judge evaluation**

Model-based scoring is now standard, including for agent realism (Liu et al., 2025; Zheng et al.,

2023), but its failure modes—position bias, verbosity bias, self-preference, weak expert agreement

on holistic judgments (Dubois et al., 2024; Wang et al., 2024a)—are acute here, since fluency is

both what language models produce most reliably and what a judge most easily mistakes for social

competence. We therefore use a staged protocol adapted from qualitative research: each dimension

is assessed against quoted evidence, unwarranted judgments are withheld rather than guessed, and

the procedure can be executed unchanged by a human analyst.
