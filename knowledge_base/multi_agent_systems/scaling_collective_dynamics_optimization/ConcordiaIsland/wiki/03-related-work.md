> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 2. Related Work
**In one sentence:** Prior work shows generative agents can sustain believable behavior and reproduce human phenomena in controlled settings, but leaves unanswered whether the individuals behind aggregate outcomes have psychologically coherent, culturally situated lives — the interface Concordia Island is built to study across communities in the United States, Nigeria, and India.

## Key points
- Park et al. (2023) showed that memory, reflection, and planning could sustain believable behavior among 25 agents in Smallville.
- SOTOPIA and successors (Wang et al., 2024b; Zhou et al., 2024) use episodic evaluation — constructed scenarios with assigned social goals — buying controlled measurement at the cost of endogeneity.
- AgentSociety (Piao et al., 2025, 2026), the closest prior work, simulates urban populations over real road networks and points of interest with macroeconomic and social layers, and validates on aggregate outcomes such as polarization, diffusion, or mobility matching prior patterns.
- Concordia Island supports the same class of macro-level experiment as AgentSociety, but is built around whether individuals generating aggregate outcomes have psychologically coherent, culturally situated lives, instantiating populations from communities in the United States, Nigeria, and India and assessing both psychological properties and cultural content cross-culturally.
- Behavioral replication depends heavily on architectural scaffolding rather than base model capability alone (Aher et al., 2023; Cross et al., 2025), even though several studies demonstrate strong predictive fidelity across dozens of pre-registered survey experiments, demographically patterned survey distributions, behavioral economics benchmarks, and held-out questionnaires (Ashokkumar et al., 2026; Argyle et al., 2023; Horton et al., 2023; Park et al., 2024).
- Documented limits include near-ceiling alignment with human moral judgments coupled with collapsed response variance (Dillion et al., 2023), artificially low variance with overconfidence (Bisbee et al., 2024), and unknown distortions from training-data bias (Bail, 2024; Anthis et al., 2025).
- Isolated replication verifies only that an elicited output points in the expected direction on a targeted instrument; it remains silent on psychometric construct validity and on the continuity of the simulated life lived between measurements, both of which the Concordia Island framework addresses.
- LLM-as-judge scoring faces position bias, verbosity bias, self-preference, and weak expert agreement on holistic judgments — acute here because fluency is what language models produce most reliably and what a judge most easily mistakes for social competence — so the authors use a staged protocol requiring quoted evidence, withholding unwarranted judgments, and executable unchanged by a human analyst.

---
## 2.1 Generative agent environments

Park et al. (2023) showed that memory, reflection, and planning could sustain believable behavior among 25 agents in Smallville. Work since has moved into episodic evaluation: SOTOPIA and successors (Wang et al., 2024b; Zhou et al., 2024) place agents in constructed scenarios with assigned social goals, buying controlled measurement at the cost of endogeneity.

Closest to Concordia Island is AgentSociety (Piao et al., 2025, 2026), which simulates urban populations over real road networks and points of interest with macroeconomic and social layers. Its validation operates on aggregate outcomes: a simulation is credited when polarization, diffusion, or mobility matches patterns reported in prior work.

Concordia Island supports the same class of macro-level experiment, but is built around a question those experiments presuppose:

> "whether the individuals generating aggregate outcomes have psychologically coherent, culturally situated lives"

Our target is the interface between individual psychology and culture, thus we instantiate populations from communities in the United States, Nigeria, and India, and assess both psychological properties and the cultural content of what agents say and compare them cross culturally.

| Environment / work | Setup | Validation emphasis | Stated trade-off / gap |
|---|---|---|---|
| Park et al. (2023), Smallville | 25 agents with memory, reflection, and planning | Believable behavior | — |
| SOTOPIA and successors (Wang et al., 2024b; Zhou et al., 2024) | Constructed scenarios with assigned social goals; episodic evaluation | Controlled measurement | At the cost of endogeneity |
| AgentSociety (Piao et al., 2025, 2026) | Urban populations over real road networks and points of interest, with macroeconomic and social layers | Aggregate outcomes: polarization, diffusion, or mobility matching patterns reported in prior work | Presupposes psychologically coherent, culturally situated individuals |
| Concordia Island | Populations from communities in the United States, Nigeria, and India | Psychological properties and cultural content of what agents say, compared cross-culturally; interface between individual psychology and culture | — |

## 2.2 Validating generative agents as models of people

Generative agents can reproduce human experimental phenomena under specific computational conditions, with behavioral replication depending heavily on architectural scaffolding rather than base model capability alone (Aher et al., 2023; Cross et al., 2025).

### Evidence of predictive fidelity

| Study | Finding as reported in this chunk |
|---|---|
| Ashokkumar et al. (2026) | LLMs forecasting human treatment effects across dozens of pre-registered survey experiments |
| Argyle et al. (2023) | Persona backstory conditioning reproducing demographically patterned survey distributions |
| Horton et al. (2023) | Recovers behavioral economics benchmarks |
| Park et al. (2024) | Interview-grounded agents rivaling human test-retest reliability on held-out questionnaires |

### Limits

A parallel literature marks the limits (Anthis et al., 2025):

| Study | Limit as reported in this chunk |
|---|---|
| Dillion et al. (2023) | Near-ceiling alignment with human moral judgments coupled with collapsed response variance |
| Bisbee et al. (2024) | Artificially low variance with overconfidence |
| Bail (2024) | Training-data bias produces unknown distortions |

Crucially, isolated replication or treatment prediction verifies only that an elicited output points in the expected direction on a targeted instrument. It remains silent on psychometric construct validity — whether the instrument operates as a coherent psychological measure — and on the continuity of the simulated life lived between measurements. Our framework addresses both.

## 2.3 LLM-as-judge evaluation

Model-based scoring is now standard, including for agent realism (Liu et al., 2025; Zheng et al., 2023), but its failure modes — position bias, verbosity bias, self-preference, weak expert agreement on holistic judgments (Dubois et al., 2024; Wang et al., 2024a) — are acute here, since fluency is both what language models produce most reliably and what a judge most easily mistakes for social competence.

> "fluency is both what language models produce most reliably and what a judge most easily mistakes for social competence"

We therefore use a staged protocol adapted from qualitative research: each dimension is assessed against quoted evidence, unwarranted judgments are withheld rather than guessed, and the procedure can be executed unchanged by a human analyst.

**Covers:** Section 2. Related Work — 2.1 Generative agent environments, 2.2 Validating generative agents as models of people, 2.3 LLM-as-judge evaluation
