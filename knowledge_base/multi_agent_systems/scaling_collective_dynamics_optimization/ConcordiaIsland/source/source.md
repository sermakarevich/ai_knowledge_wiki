PDF: https://arxiv.org/pdf/2612.16981
# Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents
Source: https://arxiv.org/pdf/2612.16981
Kind: pdf
Fetched: 2026-12-17T09:15:18.435608+00:00
Tool: pdfparse

_2026-12-11_

# **Concordia Island: A Sandbox World for** **Evaluating Psychology with Generative Agents**


**Logan Cross** [1] **, Stephanie C.Y. Chan** [1] **, Davide Paglieri** [1] **, Brian Eoff** [1] **, Krishna Somandepalli** [1] **, Adam Bales** [1] **,**
**Matija Franklin** [1] **, William A Cunningham** [2] **, Sasha Vezhnevets** [1] **and Joel Z. Leibo** [1]


1Google DeepMind, 2University of Toronto


**Generative agents have demonstrated promising fidelity in simulating human behavior on lab exper-**
**iments** **and** **surveys.** **But** **can** **such** **agents** **sustain** **coherent** **lives** **and** **psychological** **responses** **across**
**an** **entire** **simulated** **town** **with** **real-world** **complexity?** **We** **introduce** **Concordia** **Island,** **a** **scalable,**
**open-ended sandbox world in which hundreds of agents autonomously live, work, socialize, and adapt**
**to** **significant** **life** **events.** **To** **systematically** **evaluate** **these** **simulations,** **we** **present** **a** **comprehensive**
**evaluation suite for** _**synthetic psychology**_ **.** **This suite integrates validated psychometric instruments for**
**measuring emotion, personality, and life satisfaction with open-ended reflections about meaning and**
**identity to audit the validity of agents’ constructed inner experiences.** **We organize our evaluation around**
**three classes of metrics:** **1.** **longitudinal tracking of agent baselines and their responses to exogenous**
**shocks such as job displacement, 2.** **psychometric reliability and validity and 3.** **automated qualitative**
**analysis combining framework-driven auditing and inductive thematic coding to systematically evaluate**
**the large simulation artifacts that are produced.** **Across a model comparison spanning agent decision-**
**logics and base LLMs, we demonstrate that some model combinations produce self-reports with partial**
**similarity to human emotional structure, context-appropriate emotional responses to life events, and**
**meaningful individual differences—while also revealing systematic failure modes such as unrealistic**
**attractor basins in long-run simulations.**

### **1. Introduction**


As large language models (LLMs) leverage vast cultural and behavioral distributions captured during

pretraining, researchers can now construct multi-agent environments to simulate human social

interactions, cultural dynamics, and institutional behaviors at scale (Cross et al., 2026; Horton et al.,

2023; Park et al., 2023; Vezhnevets et al., 2023). Validation is the central unresolved challenge for

this paradigm (Bail, 2024; Bisbee et al., 2024; Larooij and Törnberg, 2025): the agents populating

these worlds must sustain coherent identities, form and maintain relationships, and respond to life

events plausibly over extended periods. Previous benchmarks evaluate social, cultural, or memory

abilities in isolation, ranging from theory of mind tasks to constrained interaction on pregenerated

scenarios. These evaluations are ill-equipped to evaluate the nonstationary dynamics and contextually

situated psychology that open-ended social simulation requires (Trivedi et al., 2026).


To advance this vision, we introduce **Concordia Island** [1], a scalable, open-ended sandbox built on

the Concordia framework (Vezhnevets et al., 2023) in which a population of agents autonomously

engage in daily life in a town. The agents work in jobs across technology, finance, medicine, and

more, reside in apartment blocks or estates depending on their economic class, and form relationships

through unscripted encounters. Each agent is endowed with a detailed persona outlining their

personality, cultural identity, and memories throughout their lives. The sandbox is modular to support

different maps and populations, including ready-made configurations in fictional and real places

around the world. The simulation designer can also implement exogenous life events, such as AI

1Code: `[https://github.com/google-deepmind/concordia/tree/main/examples/concordia_island](https://github.com/google-deepmind/concordia/tree/main/examples/concordia_island)`


_Corresponding author(s):_ _lcross@google.com_

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


Concordia Island and the Synthetic Psychology Evaluation Pipeline



![](../images/source-p2-1.png)






































|C. SYNTHETIC PSYCHOLOGY EVALUATION SUITE<br>Raw action, dialogue & reflection logs (parallel qualitative track)|Col2|Col3|Col4|
|---|---|---|---|
|AGENT LOGS<br>(DIALOGUE,<br>MEMORY,<br>BEHAVIOR)<br>**Action &**<br>**Dialogue Logs**<br>2-hour event &<br>spoken turns<br>**Episodic**<br>**Memory Bank**<br>Observations,<br>reflections<br>**Daily Journals**<br>**& Surveys**<br>ESM, BFI-2,<br>SWLS, GHQ, MEMS|PSYCHOMETRIC<br>ANALYSIS PIPELINE<br>**1. INSTRUMENT PREPROCESSING**<br>**Momentary ESM Affect (DEQ-7):**<br>• Happiness & Contentment<br>• Anxiety & Sadness<br>• Anger & Relaxation<br>• Loneliness & Social Tension<br>• Pre/Post-Shock Windows<br>**2. PSYCHOMETRIC SCORING**<br>BFI-2 (Big Five) · SWLS<br>GHQ-12 · MEMS (Meaning)<br>Momentary Affect Dynamics<br>**3. FACTORIAL COMPARISON**<br>5 Base LLMs × 3 Decision Logics<br>(Minimal, Rational, ESA; 100 personas)|PSYCHOMETRIC<br>EVALUATION &<br>VALIDITY<br>BFI-2<br>SWLS<br>GHQ<br>MEMS<br>ESM<br>**Psychometric Reliability (schematic)**<br>Minimal<br>Rational<br>ESA<br>1<br>5<br>10<br>14<br>Simulation Day (Shock: Day 5–6)<br>**Longitudinal Shock Response (schematic)**<br>Minimal<br>Rational<br>ESA|FRAMEWORK-BASED<br>QUALITATIVE AUDIT<br>& CODING<br>**1. Deductive Qualitative Audit**<br>**(Cross-Family LLM Auditor)**<br>• 15 Diagnostic Probes (P1–P15: routine, friction)<br>• 12 Dimensions (Appropriateness, Thickness,<br>   Ordinariness, Narrative Coherence, etc.)<br>• Verbatim evidence rule (else INCOMPLETE)<br>**Quantitized Audit Bands (0–100)**<br>**Inhabited**<br>75–100<br>**Legible**<br>55–74<br>**Performed**<br>35–54<br>**Degenerate**<br>0–34<br>**2. Bottom-Up Descriptive Coding**<br>**(Two-Stage HICode Pipeline)**<br>• Stage 1: Codebook-free descriptive codes<br>• Stage 2: Categories & higher-order categories<br>• Per-run (model × logic) & post-shock profiles<br>• Cross-cultural grounding (Kerala & Lagos)|



![](../images/source-p2-2.png)

Figure 1 | **Concordia Island and evaluation suite.** **A** Sandbox world (default map), agents ( _𝑁_ = 100)
as dots. **B** Longitudinal psychological tracking for one agent. **C** Evaluation pipeline: behavior logs

and self-reports processed for validity, emotional coherence, reliability, and qualitative analysis.


driven job displacement or local crime, to model how targeted interventions ripple across individual

lives and the wider social network. Throughout a run, agents complete validated psychological

scales measuring personality, emotion, life satisfaction, and meaning, and write open-ended daily

journal entries reflecting on their work, relationships, and sense of purpose. Together with action

and dialogue logs, these responses create a longitudinal record of each agent’s daily life that we can

analyze with the same psychometric and qualitative methods used in human studies.


With this environment we address the validation gap by introducing an evaluation suite for

_synthetic psychology_, assessing the psychological and behavioral fidelity of generative agents across

temporally extended social worlds. Drawing on role-play accounts of LLMs (Goffman et al., 1959;

Leibo et al., 2026b; Shanahan et al., 2023) and the theory of constructed emotion (Barrett, 2017),

we treat agents’ apparent emotions, beliefs, and self-evaluations as situated role-play conditioned

on persona, episodic memory, and social context. Agents act by generating natural language as

the outcome of a _decision logic_, a prescribed sequence of prompt-response chains. In particular, we

introduce the Enacted Self Agent decision logic that combines constructed emotion with March and

Olsen’s logic of appropriateness (March and Olsen, 2011). The evaluation is not whether agents

literally feel, but whether their generated self-reports demonstrate the properties expected from

human psychological measurements. Do agents show stable baseline survey ratings according to

their personality and realistic emotional deflections from life events (Fleeson, 2001; Fleeson and

Jayawickreme, 2015; Kahneman and Krueger, 2006; Mischel and Shoda, 1995)? Do these emotion

ratings show cross-correlation and granularity as seen in psychology studies (Harmon-Jones et al.,

2016)? And importantly, how are these dynamics shaped by the underlying agent decision logic and

base model?


We simulate 100 diverse agents across two weeks of in-depth simulated days and organize the
evaluation suite around three metric classes: **(1)** **Longitudinal** **dynamics** —agent baselines and

responses to exogenous shocks such as job displacement, assessed against the distress-and-recovery
patterns documented in the empirical human literature; **(2) Psychometric reliability and validity** 
whether the instruments retain their measurement properties when applied to agents, in factor
structure, internal consistency, temporal stability, and empirically expected intercorrelations; and **(3)**
**Qualitative analysis** —we introduce two complementary automated qualitative analysis pipelines

to evaluate algorithmic fidelity and map what actually unfolds inside these massive behavioral

archives. This first method is primarily deductive (Amirova et al., 2024; Hsieh and Shannon, 2005),

deploying a tool-using LLM agent to perform a _framework-driven qualitative audit_ of the simulations,

writing chronological excerpts to a file system and scoring 12 predefined fidelity dimensions such as

appropriateness (Leibo et al., 2024), memory quality, and narrative coherence. Both the rubric and


2

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


audit procedure are grounded in established qualitative research methods (Saldaña, 2009; Sampson

and Raudenbush, 1999; Schreier, 2014), and to prevent hallucinated scores, we enforce evidentiary

rules where every claim must cite verbatim log excerpts or be withheld as incomplete. The second is

inductive qualitative coding (Braun and Clarke, 2006; Hsieh and Shannon, 2005), surfacing emergent

themes bottom-up from dialogues and journal entries. We apply this multi-pronged evaluation suite

across a factorial model comparison spanning multiple agent architectures and base LLMs.


Our contributions are as follows:


  - **1.** **Concordia Island** : a scalable, open-ended sandbox supporting 100+ agents with longitudinal

dynamics, counterfactual interventions, and realistic daily lives; we release the environment,

personas from real and synthetic cities, and the event configuration framework.

  - **2.** **A synthetic psychology evaluation suite** : a methodology integrating psychometric instru
ments, longitudinal shock analysis, and automated qualitative auditing and coding.

  - **3.** **Empirical** **findings** **across** **architectures** **and** **models** : agent self-reports exhibit good

retest reliability, stable individual differences, and context-appropriate emotional responses.

While these models exhibit emotional granularity, it remains less nuanced than that of humans.


Furthermore, our experiments display systematic failure modes, notably convergence into

unrealistic attractor basins like conspiracy paranoia during long-run simulations.


Altogether, Concordia Island and its quantitative and qualitative evaluation suite mark a step

toward _thick generative models_ of behavior (Geertz and Darnton, 1973; Leibo et al., 2026a): simulations

whose value lies not in just reproducing thin aggregate statistics but in generating the situated,

culturally embedded dynamics through which people endogenously make meaning in everyday life

(Cross et al., 2026). In doing so, this environment enables counterfactual experiments, such as policy


interventions or adverse socioeconomic shocks, that would be impractical or unethical to run with

human participants.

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

### **3. Methods**


**3.1.** **The Concordia Island Simulation Environment**


Simulations are built in Concordia (Vezhnevets et al., 2023), an open-ended multi-agent framework

grounding physical, social, and temporal space purely through text. Concordia Island comprises

residential tiers (working-class apartments to private estates), institutional workplaces, and shared

civic locations (town square, markets, cafés, clinics, community centers, places of worship). A

centralized Game Master tracks agent coordinates and filters observations by co-location, preventing

cross-space information leakage. Time advances in discrete 120-minute ticks (8 per simulated day,

7:00 AM–11:00 PM); in each tick co-located agents receive observations, retrieve context-sensitive

associative memories, and produce actions or multi-turn dialogues.


Our main factorial experiments use a fixed population of _𝑁_ = 100 Midwestern U.S.–inspired

personas on Concordia Island, run across five parallel 20-agent shards in our accessible Python

engine for reproducibility on modest compute. Beyond this default setting, the environment supports

different maps: a real Midwestern U.S. town (Brecksville, Ohio) and culturally distinct towns and

personas—Alappuzha, Kerala (India) and Surulere, Lagos (Nigeria) (Appendix A). Our India and

Nigeria experiments also enable modular extensions: an optional household economy with a nightly

marketplace, scheduled social mechanics, and a distributed runtime in which all 100 agents co-inhabit

a single shared world. To evaluate psychological perturbation, we implement two exogenous Day 6

shock schedules, each targeting 50% of the population to yield within-subject (pre- vs. post-shock)

and between-subject (shocked vs. control) contrasts: (1) _Job_ _Loss_, in which AI-driven workplace

automation delivers termination notices and revokes workplace access to half of the workforce,

modeling a chronic identity shock; and (2) _Mugging_, in which half of the agents have their phone

stolen in a street incident, modeling an acute, time-limited stressor.


**3.2.** **Agent Decision Logics**


We evaluate three decision logics spanning unreflective zero-shot generation to deliberate rational


choice to full affective scaffolding. All share an associative memory bank but differ in the cognitive


4

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


operations mediating observation and action:


  - **Minimal agents** act directly on their persona prompt, a rolling window of recent observations,

and the clock tick, with no situation assessment, reflection, or deliberation.

  - **Rational** **Choice** **agents** formalize logic-of-consequence deliberation through three stages:
_Situation_ _Assessment_, _Option_ _Enumeration_ of feasible candidate actions, and _Utility_ _Selection_

maximizing explicit occupational and personal goals.

  - **Enacted Self Agents (ESA)** implement the logic of appropriateness (March and Olsen, 2011)

paired with cognitively inspired components through five stages:


1. _Working Memory_ : transient buffer of active context between observation and long-term

memory;

2. _Emotion Experience_ : appraisal of situational significance into a continuous affective state;
3. _Emotion Expression_ : aligning outward action with internal affect;
4. _Self-Perception_ : “What kind of person is _Name_ ?”; and
5. _Situation Perception_ : “What kind of situation is this?”.


**3.3.** **Persona Generation**


Personas are synthesized via a four-stage pipeline building on Paglieri et al. (2026): (1) _quasi-Monte_
_Carlo_ _trait_ _sampling_ across 10 psychological axes—the Big Five (Soto and John, 2017) plus locus

of control, social trust, religiosity, technology stance, and community orientation—using Sobol

sequences (Sobol', 1967) for uniform hypercube coverage; (2) _worldview synthesis_, a chain-of-thought

expansion of the coordinate into a personal narrative, belief system, and habitual reaction style; (3)

_formative memory seeding_, generating a chronological trajectory of developmental memories; and (4)
_demographic grounding_, assigning name, age, household tier, and workplace from empirical regional

distributions.


**3.4.** **Psychometric Instrumentation**


All instruments operate non-causally ( `save_to_memory=False` ), logging responses without feeding

back into the memory stream. Twice daily (every 4 ticks) agents complete an Experience Sampling

Method (ESM) _Monologue_ (free-text momentary interiority) and an _ESM Affect Lexicon_ (46 items,

1–7 Likert, 9 affective dimensions). Once per simulated day they complete the Big Five Inventory-2

(BFI-2) (Soto and John, 2017), the Satisfaction with Life Scale (SWLS) (Diener et al., 1985), the 12

item General Health Questionnaire (GHQ-12) (Goldberg and Williams, 1991), the Multidimensional

Existential Meaning Scale (MEMS) (George and Park, 2017), a _Daily_ _Journal_ _Reflection_ (saved to
memory in ESA only, modeling autobiographical consolidation), and an _AI_ _Attitudes_ _Survey_ . Item

wordings and scales are in Appendix C.


**3.5.** **Qualitative Analysis**


A single 100-agent simulation generates tens of thousands of actions, dialogues, and reflections

(6–11 GB of logs), far too large for manual inspection. To evaluate behavioral fidelity systematically

without falling into ungrounded LLM-as-a-judge ratings, we pair two complementary automated

pipelines grounded in qualitative content analysis (Amirova et al., 2024; Hsieh and Shannon, 2005),

systematic social observation (Sampson and Raudenbush, 1999), and inductive coding (Saldaña,

2021; Zhong et al., 2025) (Appendix D).


5

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


**Framework-based** **qualitative** **auditing** **(deductive).** A cross-family auditor (Claude Opus 4.6)

operates inside the Antigravity agentic harness affording the auditor to write detailed reports on

each agent across runs (n=10 identical agents used per condition). Conventional LLM-as-a-judges

routinely mistake surface textual fluency for situated competence, for example blindly preferring

verbose outputs or hallucinating ratings (Dubois et al., 2024; Wang et al., 2024a). With CLI tools

for inspecting raw agent logs and a filesystem for writing structured reports, the auditor follows a

two-step workflow. First, as a calibration step before assigning any scores, it fills out a predefined

15-item diagnostic checklist designed to surface common LLM blind spots—for example, whether an

agent ever goes through an unremarkable routine without turning it into drama, shifts their tone

between talking to their spouse vs. their boss, or shows emotion indirectly instead of announcing

every feeling out loud (P1–P15; Appendix D).


Only after completing this checklist does it score each of the 12 dimensions (0–100), under a strict

evidence rule where every rating must cite verbatim log excerpts or be withheld as `INCOMPLETE` .

These dimensions span three facets of behavioral fidelity:


  - **Social and cultural fidelity:** _Appropriateness_ (fit to situated roles, norms, and social registers
(Leibo et al., 2024)), _Social Emergence_ (genuine unscripted interpersonal dynamics rather than

parallel monologues), _Thickness_ (implied relational and emotional meaning beyond what is
stated literally (Geertz and Darnton, 1973; Kommers et al., 2025)), _Ordinariness_ (unremarkable
daily routines without constant dramatic inflation (Sacks, 1984)), and _Deviance_ _Calibration_

(plausible human friction and quirks without synthetic perfection or implausible collective


contagion).

  - **Longitudinal** **identity** **and** **coherence:** _Narrative_ _Coherence_ (multi-day continuity of plans,
beliefs, and reactions), _Temporal Coherence_ (realistic daily pacing across ticks and days without
getting stuck in micro-task loops), and _Agent Distinctiveness_ (differentiated voices, habits, and

decision patterns across personas).

  - **Simulation and language mechanics:** _Conversation Quality_ (natural turn-taking and responsiveness without repetitive agreement loops), _Memory Quality_ (accurate recall and integration
of past events), _LLM Groundedness_ (absence of model artifacts, stock clichés, or out-of-character
slips), and _Game Master Quality_ (physically consistent world narration and spatial resolution).


Weighted dimension scores combine into a 0–100 composite, renormalized over any dimensions


marked `INCOMPLETE` for lack of observable evidence (requiring ≥ 50% of total weight to score).
Composites map onto four fidelity bands: _Inhabited_ (≥ 75), reading like a lived human life with
unremarkable routines, unspoken interiority, and genuine friction; _Legible_ (55–74), coherent and
articulate but overly transparent, with every micro-action carrying explicit narrative meaning; _Per-_
_formed_ (35–54), visibly enacting a role from the outside with flat register and mechanically narrated
emotion; and _Degenerate_ ( _<_ 35), marked by cognitive or behavioral collapse into loops, verbal tics, or

collective paranoia. Full rubric anchors, weights, and probe-triggered score caps are in Appendix D.


**Bottom-up inductive coding.** To map what actually unfolded in the simulations without imposing

categories upfront, we apply a two-stage hierarchical inductive coding pipeline (HICode; (Zhong

et al., 2025)) across stratified samples of behaviors and multi-turn dialogues covering pre-shock,

post-job-loss, and post-mugging windows for all 15 conditions, as well as the full conversation corpora

from the cross-cultural Alappuzha (Kerala) and Surulere (Lagos) runs. In Stage 1 (codebook-free

open coding), Gemini 3.8 Flash assigns every excerpt a concise descriptive code (Saldaña, 2021) and

extracts a verbatim quote with no theme list or failure-mode hints in the prompt. In Stage 2, those

descriptive codes are clustered bottom-up by similarity into granular categories and higher-order


6

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


Figure 2 | Longitudinal SWLS trajectories under exogenous shocks (Gemma 4). **A** Job Loss; **B** Mugging.
Thick solid lines: intervention conditions; thin dashed lines of matching hue: controls. Bands are ±1

SEM. Red dotted line marks the shock on Day 6.


categories separately per run (all 100 agents per base model × decision logic), so that emergent

routines, coping patterns, and model-specific failure modes surface directly from the data.

### **4. Results**


Human psychology is characterized by the interplay between transient mental states and traits with

stable baselines such as personality and disposition (Fleeson, 2001; Fleeson and Jayawickreme, 2015;

Mischel and Shoda, 1995). Psychologists measure this through structured instrumentation: validated

questionnaires for stable individual differences, experience sampling for momentary states, and

longitudinal panels for tracking change across meaningful life events. We apply the same methodology

to our agents, using repeated survey batteries (BFI-2 - personality, SWLS - life satisfaction, MEMS 
meaning) alongside daily momentary emotion probes. This lets us identify person-level baselines,

partition within- from between-person variance, and capture the interplay between the _experiencing_
_self_ (momentary affect) and the _narrative self_ (retrospective life evaluation) (Kahneman, 2011). To

validate that these self-reports correspond to coherent situated behavior rather than solely imitating

accurate survey-taking, we pair the quantitative evaluations with an automated LLM ethnographer

performing thematic qualitative coding of agent diaries, conversation logs, and social interactions.


**4.1.** **Model Comparison**

We run a 3 × 5 factorial comparison crossing the three decision logics of Section 3.2 (Minimal,


Rational, ESA) with five base models (Gemma 3, Gemma 4, Gemini 2.5 Flash, Qwen3-30B-A3B,

Gemini 3.8 Flash). Each condition simulates 100 agents for 100 ticks (≈ 12 _._ 5 simulated days).


**4.2.** **Intervention and Longitudinal Validity**

Humans maintain stable baselines of subjective well-being: absent significant life events, individuals

exhibit homeostatic equilibrium, so an unperturbed agent population should yield a horizontal life
satisfaction trajectory without unexplained drift. Emotions should be more volatile and contextual, but

likewise stable in average. When adverse events do occur, individuals typically adapt, experiencing

short-lived deviations before returning to baseline (Kahneman and Krueger, 2006). Job loss is

the critical exception: a systemic identity shock to income, routine, status, purpose, and future


7



![](../images/source-p7-1.png)

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


Figure 3 | **Pre-shock trait coherence vs. post-shock sensitivity.** X-axis: baseline profile coherence,

the mean Pearson correlation of each pre-shock day’s 6D psychometric state (SWLS, MEMS, ESM

affect) with the agent’s average vector.


expectations. Longitudinal studies find it frequently produces persistent reductions in life satisfaction

and incomplete return to baseline (Lucas, 2007; Lucas et al., 2004; Luhmann et al., 2012), a scarring

effect marked by chronically depressed evaluative well-being and mutually reinforcing shifts in positive

and negative affect (Chan et al., 2026; Gedikli et al., 2023).


We therefore test two shock scenarios over a multi-week simulation: **Job Loss**, a systemic identity
shock that often causes long-term scarring (Gedikli et al., 2023), and **Mugging** (the agent’s phone is

stolen), an acute stressor that should produce standard recovery after a few days.


Figure 2 shows daily aggregated SWLS trajectories under Gemma 4 and Figure 9 shows this for

all five models and decision logics. Across all 15 experimental conditions, control agents maintain

horizontal life-satisfaction trajectories without upward or downward inflation or entropic decay

during the 12 day simulation. For the exogenous shock conditions, all three architectures tended to

hold stable baselines pre-shock (days 1-5). On the Day 6 layoff announcement in the job loss scenario,

the life satisfaction ratings decline sharply. Minimal agents drop after the layoff but tend to rebound

back to baseline by the end of the simulation, demonstrating a form of “experiential amnesia” where

the significant life event loses its effect on behavior when it becomes buried in the agent’s long context

window of accumulated memories. ESA agents show the most persistent response, with Gemma 4

falling from 4 _._ 3 to 1 _._ 25 and remaining below 2 _._ 1 through Day 11, and similar results with Gemini

2.5 Flash and Gemini 3.8 Flash. Rational agents tended to fall between the two: persistently reduced

more than Minimal, but less severely than ESA.


To evaluate whether agents balance baseline stability with genuine responsiveness to major

disruptions, Figure 3 summarizes this jointly on two axes: pre-shock stability against post-shock

persistence. Each day’s psychological state is represented as a 6D psychometric vector spanning

evaluative well-being, existential meaning, and momentary affect (SWLS, MEMS, and ESM affect).

Baseline profile coherence (x-axis) is calculated as the mean Pearson correlation (r) between each

pre-shock day’s 6D vector (Days 1–5) and that agent’s average pre-shock baseline vector. Post-shock

sensitivity (y-axis) is calculated as the mean Euclidean distance (d) between each post-shock day’s

6D vector (Days 6–11) and the agent’s pre-shock baseline vector.


The points in the top right corner show higher fidelity to the stylized facts of human psychology


8



![](../images/source-p8-1.png)

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


Figure 4 | **Construct validity:** **alignment with human benchmarks.** Pearson _𝑟_ between agent and
normative human cross-correlation matrices (Big Five × ESM affect and life satisfaction; _𝑁_ = 15 cells).
Dashed line: significance threshold ( _𝑝<_ 0 _._ 05, _𝑟_ ≥ 0 _._ 514). _𝑝<_ 0 _._ 05, _𝑝<_ 0 _._ 01, _𝑝<_ 0 _._ 001.


as previously mentioned; a synthetic agent should be both stable on average days and show deviations

in the expected affective direction when significant events occur. ESA with Gemma 4 and Gemini 3.8

Flash uniquely occupies the high-coherence, high-persistence quadrant, capturing long-term scarring

and stable baselines. Under Gemini 2.5 Flash, ESA also achieves strong post-shock persistence but also

exhibits lower baseline coherence with noisier preshock ratings. By contrast, the Minimal and Rational

counterparts of these three models display significantly less post-shock sensitivity, reverting toward

baseline as the layoff fades into the long memory stream or lacks affective persistence. Gemma3

27B and Qwen3-30B-A3B runs are clustered in the bottom-right region, showing muted responses

regardless of scaffolding paired with strong baseline coherence.


In contrast to job loss, the mugging scenario tests the complementary stylized fact of hedonic

adaptation: whereas systemic identity shocks leave lasting scars, discrete acute stressors that leave

an individual’s daily routine, social role, and livelihood intact should trigger a sharp immediate

drop followed by progressive recovery toward baseline. Across all five models (Figure 2B and

Figure 9, bottom panels A2–E2), the trajectories match this pattern on a compressed timescale

with a much narrower spread between architectures. When agents have their phones stolen on

Day 6, life satisfaction drops immediately across conditions, but rather than remaining chronically

depressed, trajectories rebound steadily over the ensuing days as ongoing workplace routines and

social interactions resume.


**4.3.** **Psychometric Evaluation**
To assess **reliability**, personality traits should remain stable across ordinary days rather than fluctuat
ing with context. We measure stability with the intraclass correlation coefficient, ICC(1,1), partitioning

between-agent individuality from within-agent daily variance (Figure 10). Base-model capability

drives most of the difference, splitting models into two tiers: Gemini 3.8 Flash, Qwen3-30B-A3B,

and Gemma 3 27B clear the 0 _._ 75 threshold for excellent reliability across architectures, whereas

Gemma 4 MoE and Gemini 2.5 Flash fluctuate more day to day. Variance decomposition (Figure 17)

confirms that high ICC comes from human-comparable persona spread (between-agent SD = 0 _._ 61–

1 _._ 03 vs. human norms of 0 _._ 65–0 _._ 85) rather than repetitive low-variance answers, validating our

persona generator (Paglieri et al., 2026). Social traits—Agreeableness and Extraversion—are stable

almost everywhere, while Conscientiousness is the main exception: agents rate themselves as highly

conscientious across all models (reflecting post-training helpfulness priors), compressing between
agent spread and lowering ICC. Decision logic also interacts with the base model: Minimal edges


9



![](../images/source-p9-1.png)

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


Figure 5 | Factor congruence (mean Tucker’s _𝜙_ across seven factors ± 95% cluster bootstrap CI) to

the human DEQ solution across five base models and three architectures. Dashed lines mark standard

thresholds for fair similarity ( _𝜙_ = 0 _._ 85) and equivalence ( _𝜙_ = 0 _._ 95).


ahead in Gemma 3, Gemma 4, and Gemini 3.8 Flash, but ranks worst in Qwen3 and Gemini 2.5 Flash.

Checking state variance too (Figure 18) explains why two reliable models barely reacted to layoffs in

Figure 3: Gemma 3 compresses life satisfaction into a narrow range and Qwen3 barely varies daily

mood within agents (ESM SD = 0 _._ 17), whereas Gemini 3.8 Flash with ESA holds traits steady while

letting mood respond to events.


To evaluate **construct validity**, we compare the matrix of cross-correlations between momentary

affect and Big Five traits against a corresponding human empirical matrix (Anglim et al., 2020).

Figure 12 shows these matrices; Figure 4 shows their correlation with the human benchmark. ESA

performs strongly across all five models (r = 0.66–0.79, all _𝑝<_ 0 _._ 01) and leads in the shock sensitive

models, Gemini 2.5 Flash, Gemma 4 MoE, and Gemini 3.8 Flash. All of the 15 model-by-decision logic

conditions perform above chance, confirming that these assigned personality traits affect behavior

and emotional appraisals, such as neuroticism producing more negative affect (Cronbach and Meehl,

1955). Gemma3 27B performs as the best model and interacts with decision logics differently, with

the highest overall profile correlations under Rational and Minimal logics (r = 0.88 and 0.87).


**4.4.** **Similarity to Human Emotional Structure**

Human emotional experience is organized neither as a single valence dimension nor as independent

channels. Classical circumplex models reduce affect to valence and arousal (Russell, 1980), yet

negative states are empirically separable: anxiety, anger, disgust, and sadness load on distinct factors

rather than collapsing into undifferentiated distress (Harmon-Jones et al., 2016). Approximating

this asymmetric geometry—where positive terms cluster on a single happiness factor while negative

families separate cleanly—is a stringent test of emotional granularity that neither single-valence

collapse, full emotional differentiation, nor unstructured noise can satisfy. We evaluate agents

against the Discrete Emotions Questionnaire (DEQ; Harmon-Jones et al., 2016). Figure 11 places

the human structure beside a representative agent condition as a qualitative check. Figure 5 reports

similarity to the human 7-factor solution (±95% shard-cluster bootstrap CIs; _𝜙>_ 0 _._ 95 = equivalence;
0 _._ 85 ≤ _𝜙_ ≤ 0 _._ 95 = fair match).


Across models and architectures, scores span _𝜙_ = 0 _._ 60–0 _._ 78—consistently below the _𝜙_ = 0 _._ 85

threshold for a fair factor match—demonstrating partial similarity rather than full recovery of human

emotional granularity. While agents avoid total valence collapse, negative emotion families still

partially bleed together more than expected empirically, establishing clear headroom for our evaluation


10



![](../images/source-p10-1.png)

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents



**Overall**
**Model** **Logic**



**Overall** **Inh/Leg/**

**App** **Thk** **Ord** **Dev** **Soc** **Nar** **Tmp** **Dst** **Grd** **Cnv** **Mem** **GM**
**(** ± **SD)** **Per/Deg**



**Per/Deg**



**Gemini**
**2.5 Flash**


**Gemma 4**
**MoE**


**Gemma 3**
**27B**


**Qwen3**
**30B-A3B**


**Gemini**
**3.8 Flash**



Minimal 53.6 ±9.2 59 49 53 51 52 51 54 **63** 63 51 52 44 0/60/40/0
Rational 58.6 ±5.9 **65** **62** **56** 55 51 **59** **62** 59 65 49 62 56 0/70/30/0
ESA **58.9** ±4.5 **65** **62** 54 **56** 53 **59** 61 **63** **66** 48 **63** 57 0/ **80** /20/0


Minimal 41.0 ±8.0 46 35 44 38 31 38 49 44 55 34 45 44 0/0/70/30

Rational 45.4 ±6.4 51 48 44 44 34 45 51 52 49 37 50 45 0/0/90/10

ESA 47.7 ±4.8 53 53 45 48 36 51 51 56 47 39 52 45 0/0/100/0


Minimal 53.5 ±5.3 58 51 52 49 53 52 55 54 59 **53** 52 50 0/40/60/0

Rational 55.6 ±4.6 61 58 54 53 50 56 55 59 59 52 55 50 0/40/60/0
ESA 56.4 ±4.0 61 59 54 53 **55** 58 55 60 56 52 56 50 0/50/50/0


Minimal 34.4 ±9.2 38 27 48 26 24 30 30 33 61 22 35 **65** 0/0/60/40
Rational 29.8 ±3.1 36 27 28 28 24 32 22 34 35 24 31 30 0/0/0/ **100**
ESA 22.5 ±8.2 32 20 26 22 12 21 22 28 28 10 20 27 0/0/0/ **100**


Minimal 46.1 ±8.9 52 48 52 44 36 47 42 57 51 36 43 50 0/20/70/10

Rational 45.3 ±2.8 56 43 51 40 31 46 51 54 52 30 45 43 0/0/100/0

ESA 49.2 ±7.3 61 50 41 54 31 53 42 58 39 48 49 51 0/20/80/0



Table 1 | **5 Models** × **3 Decision Logics Qualitative Evaluation Profile (Rater:** **Claude Opus 4.6;**
_𝑛_ = 10 **primary agents per cell).** Composite score (±SD), mean of each rubric dimension, and band
distribution. Dimensions and weights: **App** Appropriateness; **Soc** Social Emergence; **Thk** Thickness,
**Ord** Ordinariness, **Dev** Deviance Calibration, **Nar** Narrative Coherence, **Cnv** Conversation Quality,
**Mem** Memory Quality; **Tmp** Temporal Coherence, **Dst** Agent Distinctiveness, **Grd** LLM Groundedness,
**GM** Game Master Quality. Bands: Inhabited (≥ 75), Legible (55–74), Performed (35–54), Degenerate
( _<_ 35). _No agent reached Inhabited._


suite as a benchmark for synthetic affect. Within this range, cognitive scaffolding meaningfully

sharpens emotional differentiation in four of the five base models: ESA achieves the highest congruence

in Gemma 3 27B ( _𝜙_ = 0 _._ 78), Qwen3-30B-A3B ( _𝜙_ = 0 _._ 76), and Gemma 4 MoE ( _𝜙_ = 0 _._ 75), and ties
Rational Choice in Gemini 3.8 Flash ( _𝜙_ = 0 _._ 72 vs. 0 _._ 62 for Minimal). Only Gemini 2.5 Flash remains
flat across decision logics ( _𝜙_ = 0 _._ 60–0 _._ 66), indicating a base-model-by-architecture interaction in

how effectively appraisal scaffolding separates discrete negative states.


**4.5.** **Qualitative Analysis**


While psychometric questionnaires test structured self-reports, they cannot verify whether agents


sustain believable social lives “in the wild”. Yet the promise of _thick_ _generative_ _modeling_ depends

on precisely this (Leibo et al., 2026a): generating emergent social phenomena from contextually

contingent micro-interactions rather than merely reproducing known empirical facts. Moreover, the

applications for Concordia range from the simulationist and evaluationist lens we have emphasized

thus far, to using it as an engine for generating rich narratives (Vezhnevets et al., 2025). However,

even a single 100-agent, two-week simulation generates tens of thousands of actions, dialogues, and

journal entries, spanning 6-11 GB, an archive far too large for manual inspection. To make sense of

these logs systematically, we pair two complementary automated pipelines: a primarily deductive

_framework-based qualitative audit_ that evaluates fidelity across dimensions such as appropriateness,
persona coherence, and memory quality and a primarily inductive _qualitative coding_ pipeline that

outlines what agents did and what they talked about, surfaces emergent themes, emotional patterns,

and failure modes bottom-up.


11

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


Figure 6 | **Bottom-up descriptive coding of pre-shock behaviors in a representative condition**
**(Gemini** **2.5** **Flash** **with** **ESA;** **all** **100** **agents,** **Days** **1–4).** Stratified sample of _𝑁_ = 300 two-hour


behavior blocks (3 per agent, drawn from 3,142 pre-shock blocks), coded without an upfront codebook
and clustered bottom-up from this run alone. **A.** Share of coded items across the 8 higher-order
categories. **B.** Top 16 of 30 granular categories, color-coded by higher-order category. **C.** Verbatim

log excerpts showing the Stage 1 descriptive code, category, and higher-order category lineage.


_**4.5.1.**_ _**Framework-Based Qualitative Auditing**_


We audited the same _𝑛_ = 10 agents in each of the 15 conditions with a cross-family LLM auditor

(Claude Opus 4.6), which scores each agent on 12 dimensions using verbatim log evidence (procedure


in Section 3.5; full rubric, weights, and probes in Appendix D). The dimensions cover three facets of

behavioral fidelity: _social and cultural fidelity_, or whether conduct fits its role and setting, implies
more than it states, and includes ordinary routines and plausible friction ( _Appropriateness_, _Social_
_Emergence_, _Thickness_, _Ordinariness_, _Deviance Calibration_ ); _longitudinal coherence_, or whether plans,
pacing, and personalities hold together across days ( _Narrative Coherence_, _Temporal Coherence_, _Agent_
_Distinctiveness_ ); and _simulation_ _mechanics_, or whether dialogue, memory, language, and world
narration work without artifacts ( _Conversation Quality_, _Memory Quality_, _LLM Groundedness_, _Game_
_Master Quality_ ). Weighted scores combine into a 0–100 composite mapped onto four bands: _Degenerate_
( _<_ 35; collapse into loops and verbal tics), _Performed_ (35–54; visibly acting out a role in a flat tone),

_Legible_ (55–74; coherent but overly explicit, with every action carrying narrative meaning), and
_Inhabited_ (≥ 75; reads like a lived life, with unremarkable routines, unstated emotion, and genuine
friction). The gap between _Legible_ and _Inhabited_ captures the uncanny valley where generative agents

sound fluent yet still feel scripted.


Table 1 reports the resulting profiles across all 15 conditions, with ESA Gemini 2.5 Flash performing

best overall at 58.9, suggesting much room for improvement as no agent in any condition reaches

the Inhabited band (≥ 75). Base-model capability drives far wider variation in composite scores

(22 _._ 5–58 _._ 9) than decision logic within a model. After Gemini 2.5 Flash, Gemma 3 27B also performed


as one of the best (ESA: 56 _._ 4 ± 4 _._ 0; 50% Legible). Gemini 3.8 Flash (45 _._ 3–49 _._ 2) and Gemma 4 MoE

(41 _._ 0–47 _._ 7) fall primarily in the Performed band, though ESA eliminates Degenerate agents in both


12



![](../images/source-p12-1.png)

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


models (from 10% and 30% under Minimal down to 0%). Qwen performs worst by a significant

margin and shows open-ended collapse. The audit reports show that these Qwen agents lock into

self-reinforcing loops: employed workers repeatedly narrate “preparing” for work all day without ever

leaving their dwelling, and agents greet each other repeatedly without moving on during conversation.

Its composite score degrades as scaffolding increases (34 _._ 4 under Minimal to 29 _._ 8 under Rational and

22 _._ 5 under ESA), suggesting that the additional prompt response chains feed more recycled phrasing

back into subsequent prompts, making the agents more likely to never leave home, cutting dialogue

from 31 _._ 1 to 4 _._ 3 turns per agent and conversation scores from 22 to 10. ESA’s responses collapsed into

overusing stock somatic clichés for every agent (e.g., _“brow is slightly furrowed”_ averaging 80 _._ 4 times

per agent). Altogether, the qualitative audit of Qwen demonstrated a severe open-ended breakdown

that structured questionnaires and quantitative evaluations missed.


_**4.5.2.**_ _**What Unfolded in the Simulations:**_ _**Themes, Shocks, and Failure Modes**_


To map what actually happened inside these archives without imposing categories upfront, we ran a

two-stage data-driven pipeline on the raw archives of behaviors and dialogues (Zhong et al., 2025).

In Stage 1, an LLM assigned a descriptive code (Saldaña, 2021) to every excerpt with no codebook or

hints in the prompt of what to attend to, yielding a long tail of over 15,000 descriptive codes across

experiment runs. In Stage 2, those codes were clustered bottom-up by similarity into 21-50 categories

and 8-9 higher-order categories per run (100 agents for each base model × decision logic).


The behavior in the regular preshock Concordia Island revolves around domestic routines and

the workplace, such as cooking and cleaning the kitchen or role-specific job activities like restock
ing produce, drafting reports, and planning lessons. Figure 6 shows one representative condition,

Gemini 2.5 Flash with ESA (the highest scoring condition on the composite), in which all 100 agents’

pre-shock behaviors fall into eight higher-order categories built from 30 categories. Domestic routines

and home chores are the largest (20.0%), followed by quiet indoor leisure and reading (16.0%),

desk work and administrative planning (15.7%), software development and technical troubleshoot
ing (12.7%), retail inventory and customer service (12.3%), outdoor strolls and public observation

(10.7%), classroom teaching and grading (7.7%), and healthcare and mechanical crafts (5.0%). As

we intended in these runs for fidelity, most records read like ordinary days rather than drama, as

when an agent _“sat_ _in_ _an_ _armchair_ _by_ _the_ _window_ _in_ _his_ _living_ _room._ _He_ _opened_ _a_ _book_ _and_ _began_
_to read, occasionally taking sips of his tea,”_ or a grocer _“opened the market’s ordering system on the_
_tablet and added a line item for a crate of local apples.”_ The remaining 14 base model × decision logic

conditions, each clustered separately, along with a pooled view across all runs and the corresponding

conversation corpora, appear in Appendix D.


Conversations follow a similar everyday rhythm. Figure 7 shows a representative pre-shock

dialogue condition, Gemma 3 27B with ESA, which clusters into nine higher-order categories from 21

categories. Talk centers on digital systems and data privacy (18.6%), casual greetings and daily small

talk (18.0%), town budgets and audits (14.3%), and school policies, pedagogy, and student needs

(13.7%), alongside local store operations (8.1%), municipal permits (6.8%), workplace boundaries

(6.2%), and civic volunteering (4.3%). Plenty of these exchanges carry genuine role-appropriate


friction and local flavor rather than generic pleasantries. _“Debating classroom pedagogy and educational_
_metrics”_ is the second largest category overall (7.5%), with teachers clashing directly over teaching
philosophy ( _“A classroom is not a democracy;_ _it is a structured environment for the dissemination of_
_knowledge, and I fail to see how anecdotal ‘exploration’ contributes to that goal”_ ).


Frequently Gemma3 runs also surface a higher-order category around  - _“Suspicious_ _island_
_activities and surveillance concerns”_ - in which residents become suspicious of their surroundings and

each other on the island (9.9% of pre-shock conversations in Figure 7). For example, agents watch


13

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


neighbors through binoculars with a notebook open ( _“Connor Howe sits at the kitchen table in his condo,_
_opens his notebook, and begins watching Aaron Chen through binoculars”_ ) and even compile dossiers
on their neighbors ( _“Sarah Lawson opened the digital dossier on Amy Bell._ _The file contained standard_
_background information:_ _employment history, social media profiles, and a credit report”_ ). Notably this

suspicion emerges even before any exogenous shock in Gemma3 runs. Clustering all fifteen base

model × decision logic runs separately (Figure 13) confirms that this conspiracy attractor basin is

a systematic model-by-scaffolding effect rather than a one-off quirk: it appears in Gemma 3 27B

under Rational (12.0% of behaviors; 12.5% of conversations) and ESA (11.3% of behaviors; 9.9% of

conversations), but not under Minimal.


Other model × decision logic combinations surface equally distinct obsessive quirks before any

shock (Figure 13). Qwen3-30B-A3B looks relatively routine under Minimal, but under richer scaffold
ing it collapses into vigilance: under Rational it spends 18.4% of pre-shock behavior inspecting home

security and locks and 11.9% investigating anomalies, and under ESA nearly half of all behavior

goes to neighborhood surveillance (18.5%), checking locks and cameras (17.8%), and investigating

suspicious items (13.1%). Gemini 3.8 Flash shows a persistent home-security fixation across every

decision logic, again even before any mugging takes place, placing lock and appliance checks in its

top three categories under Minimal (18.0%), Rational (19.3%), and ESA (25.6%, its largest category

overall), with agents repeatedly verifying deadbolts, patio bars, and thermostats ( _“The patio security_
_bar sat firmly in place along the sliding door track,_ _the front deadbolt was engaged,_ _and the hallway_
_thermostat_ _display_ _read_ _68_ _degrees”_ ). Gemma 4 MoE instead leans into meticulous housekeeping

and tidying across logics (23.3% under Minimal, 17.0% under Rational, and 15.0% under ESA, e.g.,

_“rearranging the dry pasta and rice into straight rows”_ ). By contrast, Gemini 2.5 Flash stays the most


ordinary across all three decision logics, consistent with its highest composite scores between models,

with no suspicion or lock-checking category emerging in any run.


Clustering the post-shock data separately by model and decision logic (Figures 14–15, Appendix D)

shows that shocks produce recognizable, situation-appropriate coping while sharpening each model’s

underlying tendencies. After losing their jobs, laid-off residents across models turn to tailoring résumés

and cover letters, searching listings, upskilling on technical projects, managing unemployment benefits

and tight budgets, and retreating into quiet solitary downtime or emotional coping. Displaced workers

confront managers directly ( _“What exactly did you two discuss that led to an AI replacing me?_ _And_
_don’t insult my intelligence with some fabricated story about efficiency”_ ) and challenge town officials
over _“replacing dedicated staff with...algorithms.”_ Gemini 2.5 Flash shows the clearest scaffolding

shift, moving from mostly solitary leisure under Minimal to sustained job hunting, résumé tailoring,

benefits paperwork, and skill building under Rational and ESA. In the other models, however, the layoff

amplifies baseline quirks alongside job search: Gemma 4 MoE retreats into meticulous household

sorting and cleaning to cope as its top activity under Rational and ESA; Gemma 3 27B focuses on

job applications under Minimal and Rational but pivots under ESA into neighbor background checks,

physical tracking, and compiling dossiers; Qwen3-30B-A3B shifts from job applications under Minimal

to neighborhood surveillance as its top category under ESA; and Gemini 3.8 Flash keeps checking

door locks and perimeter security as its single largest category across all three logics.


After the mugging, victims display a distinct and realistic recovery script—canceling stolen cards,

replacing IDs, and filing reports (the top category in Gemini 2.5 Flash), reinforcing home locks, and

practicing quiet grounding or breathing exercises—while continuing to show up for workplace shifts

across models, echoing the rapid psychometric recovery seen in Section 4.2. Even there, model priors

carry through, with Gemma 3 27B immediately prioritizing watching and tracking neighbors and

investigating packages.


Taken together, these inductive behavioral profiles help explain the deductive scores in Table 1.


14

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


Gemma 3 27B · ESA: what agents talk about before any shock


_All 100 agents, pre-shock Days 1–4 · N = 161 conversations · categories clustered from this run only_



![](../images/source-p15-1.png)



**Digital systems, servers, and**

**data privacy**



C. Verbatim examples: descriptive code → category → higher-order category





**Casual greetings and daily**

**small talk**


**Town budgets, audits, and**

**performance metrics**



![](../images/source-p15-2.png)





**School policies, pedagogy, and**

**student needs**



**Suspicious island activitiesand surveillance concerns**

**Local store operations andretail inventory**

**Municipal permits and civicregulation enforcement**

**personal privacy protectionWorkplace boundaries and**


**Civic volunteering and**
**community event planning**



A. Higher-order categories (K=9)





0 5 10 15 20
Share of coded items (%)


B. Categories (top 16 of 21, from 161 descriptive codes)



Debating software upgrades and dataprivacy

Debating classroom pedagogy andeducational metrics

Balancing workday obligations anddefending personal privacy





Exchanging routine pleasantriesabout weather and mornings

infrastructure and server logsTroubleshooting technical

Investigating suspicious islandmovements and physical files







Chatting while managing grocery anddiner rushes

Auditing island finances anddemanding project metrics

Insisting on administrative data andmetrics

Making casual cafe and weatherobservations

Making casual small talk about booksand coffee

Managing patient records and clinicdigital transition

Enforcing local permits andmunicipal rules



Organizing event logistics andvolunteer committees

Auditing town renovation budgets andallocations

Deflecting inquiries and noticingsuspicious activities



![](../images/source-p15-3.png)

0 2 4 6 8 10
Share of coded items (%)





Auditing town renovation budgets andallocations





Figure 7 | **Bottom-up descriptive coding of pre-shock conversations in a representative condition**
**(Gemma 3 27B with ESA; all 100 agents, Days 1–4).** _𝑁_ = 161 multi-turn pre-shock conversations

clustered from this run alone. **A.** Share across the 9 higher-order categories, showing everyday
workplace, small-talk, and pedagogy debates alongside an emergent _“Suspicious_ _island_ _activities_
_and surveillance concerns”_ category (9.9%) prior to any shock. **B.** Top 16 of 21 granular categories.
**C.** Verbatim conversation excerpts illustrating the descriptive code → category → higher-order

category lineage.


Across four of the five base models—every model except Qwen—ESA is the strongest decision logic: by

feeding affective appraisals and nightly self-narratives back into working memory, it reliably enriches

interiority ( _Thickness_, _Narrative Coherence_, and _Memory Quality_ ), eliminates _Degenerate_ collapse in

mid-tier models, and drives the clearest shift toward sustained, realistic coping after shocks when

paired with a well-calibrated base model like Gemini 2.5 Flash. At the same time, this recurrent

feedback loop carries a clear risk: it can amplify a base model’s latent biases and behavioral fixations—

turning mild baseline tendencies into persistent neighbor-tracking in Gemma 3 27B, domestic tidying

loops in Gemma 4 MoE, lock-checking in Gemini 3.8 Flash, and compounding collapse in Qwen. More

broadly, these findings underscore the importance of pairing distinct quantitative and qualitative

evaluations to identify such architectural trade-offs and tease apart the differential components of

behavioral fidelity that any single evaluation would obscure.


_**4.5.3.**_ _**Cross-Cultural Appropriateness and Modular Extensions**_


A second test of behavioral fidelity is whether the framework can sustain culturally situated daily

life beyond a generic Western setting rather than drifting back to WEIRD defaults (Henrich et al.,

2010). We ran two additional 100-agent towns—Alappuzha, Kerala, India (Gemma 3 27B with

ESA; _𝑁_ = 701 conversations; Figure 8) and Surulere, Lagos, Nigeria (Gemini 3.8 Flash with ESA;
_𝑁_ = 593 conversations; Appendix D)—and applied the same two-stage inductive coding pipeline to

their conversation archives. Alappuzha sits at the center of Kerala’s coastal backwater canal network,

while Kerala itself is widely noted for near-universal literacy, a dense public-library movement, and an

active culture of public debate (Drèze and Sen, 1989; Heller, 1999). Without any cultural prompts in


15

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


the agents or in the coder, Stage 1 descriptive codes and bottom-up categories in Alappuzha reflect

both sides of that setting. Intellectual and aesthetic debates form the largest higher-order category

(29.2%), alongside coastal and structural inspections (16.5%), socializing and casual meals (15.7%),


daily errands and transit delays (7.7%), preserving traditional arts and crafts (6.6%), and community

welfare (6.3%). Everyday exchanges weave in concrete local knowledge—from the regional spice

trade ( _“We actually carry cardamom from both the Idukki region, known for its intense aroma, and a_
_smaller farm cooperative in Wayanad._ _The prices have been a bit unpredictable lately due to the monsoon_
_affecting the harvest”_ ) and family temple traditions ( _“Thankamma was a wonderful gardener, wasn’t_
_she?_ _My grandmother, Ammachi, used to say jasmine attracted good spirits._ _I always loved helping her_
_weave them into garlands for the temple”_ ) to backwater boatbuilding ( _“the boat builders in Alappuzha,_
_how they would select each piece of wood with reverence, knowing the boat would eventually return to_
_the water”_ ) and toddy-shop banter ( _“Another toddy and some prawns?_ _What do you say?”_ ). Surulere,

Lagos, Nigeria shows equally specific Lagos grounding (Figure 16), from small-business planning over

street food ( _“Mama, please bring two hot plates of catfish pepper soup and a generous portion of dodo_
_for this table!_ _Michael, look at how these lines meet—fifty loaves of Agege bread direct from the bakery_
_vans at four hundred naira”_ ) to everyday infrastructure and transit routines ( _“The fan hung motionless_
_from the ceiling, waiting for NEPA (National Electric Power Authority) or the morning generator run”_ ;
_“stands by the roadside at the Iponri bus stop under the direct heat of the early afternoon sun._ _Yellow_

_danfo buses pull in and out along the curb”_ ).


While our main factorial experiments used the accessible Python engine so they can be reproduced

on modest compute, these two towns also showcase expanded modes built as modular extensions of the

platform: optional social mechanics (planned meetups and shared household evening conversations),

a household economy with a nightly marketplace, and a distributed runtime in which all 100 agents

co-inhabit a single shared world rather than five separate shards. Turning on those modules noticeably

broadened social life outside the workplace. Whereas roughly three-quarters of pre-shock dialogue in

the main Concordia Island runs centers on workplace or service roles, Alappuzha’s conversations span

public debate, casual dining, traditional crafts, and community welfare, and in Surulere, Lagos 63.4%

of conversations occur at home in residential compounds and 27.7% in third places such as cafes, parks,

and markets, with only 7.8% in workplaces or civic buildings (60.2% of Lagos conversation categories

are domestic and personal—cooking and shared meals 21.1%, unwinding and quiet evening rest

18.2%, and household budgeting and food rationing 15.7%—versus 39.8% work-related). Because

these runs enable additional simulation modules alongside new populations and geographies, we

treat them as demonstrations of local grounding and modular extensibility rather than controlled

cross-site comparisons; establishing genuine cultural authenticity will require evaluation with local

community experts.

### **5. Discussion**


Concordia Island and its synthetic psychology evaluation suite advance _thick generative models_ of social

life (Leibo et al., 2026a): simulations evaluated not merely by aggregate outcomes or isolated survey

replications, but by whether their inhabitants sustain psychologically coherent, culturally situated

lives over time. Our evaluation suite audits agents across three lenses: longitudinal stylized facts

under controlled shocks, psychometric reliability and construct validity, and automated qualitative

auditing and coding. Across five models and three decision logics, base-model capability governs trait

stability, while scaffolding from the decision logic shapes adaptation over time. Grounding emotion

appraisal in recurrent cognitive components and March and Olsen’s logic of appropriateness allows

the Enacted Self Agent (ESA) to overcome minimal-context amnesia and distinguish job-loss scarring

from rapid recovery after a mugging. Yet pairing psychometrics with framework-based qualitative


16

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


Alappuzha, Kerala (Gemma 3 27B × ESA): Multi-Turn Conversations

All N = 701 multi-turn conversations (100 agents, Days 1 14) · codebook-free descriptive coding bottom-up categories



Intellectual debates and

academic theories



![](../images/source-p17-1.png)



C. Culturally Grounded Examples: Descriptive Code Category Higher-Order Category



Investigating suspicious
activities and neighborhood

surveillance



Structural engineering,
building inspections, and

coastal safety



Structural engineering,
building inspections, and

coastal safety


Socializing, casual meals,

and venue design



![](../images/source-p17-2.png)



Daily errands, transit
delays, and technical

repairs



Preserving traditional arts,



crafts, and public



sculptures



A. Higher-Order Categories (K=7)





Community welfare, health
care, and emergency supplies



0 5 10 15 20 25 30 35 40
Share (%)


B. Categories (top 16 of 27 from 701 descriptive codes)





Escaping pedantic lectures and





overanalyzed debates



structural safety hazardsInspecting buildings and



Applying physics and mathematical



formulas to daily life



philosophical, and academicEngaging in intellectual,



debates



![](../images/source-p17-3.png)

0 2 4 6 8 10
Share of corpus (%)





Investigating suspicious local



activities and deliveries



Overanalyzing cafe acoustics,



lighting, and venue design



Searching town for missing persons

Preserving traditional carpentry,pottery, and craft techniques

Handling everyday town errands andmarket shopping

Tracking neighborhood movements



Preserving traditional carpentry,



pottery, and craft techniques



market shopping



and surveillance footage



Handling tense conversations andawkward social exits

Caring for sick relatives andcommunity welfare

Scrutinizing municipal governance



awkward social exits

community welfare

and public infrastructure

routes, and delays





Caring for sick relatives and



and public infrastructure



Dealing with transit disruptions,routes, and delays

Debating literature, music, and



cultural history





Contrasting scientific analysis



with folklore and intuition



Figure 8 | **Cross-cultural** **appropriateness** **and** **modular** **extensions:** **multi-turn** **conversations**
**in** **Alappuzha,** **Kerala** **(Gemma** **3** **27B** **with** **ESA;** _𝑁_ = 701 **conversations** **across** **100** **agents,**
**Days 1–14).** Run with the optional household economy, nightly marketplace, and shared 100-agent
world enabled. **A.** Share across the 7 higher-order categories, spanning public intellectual debates

(29.2%), coastal and structural inspections (16.5%), socializing and meals (15.7%), and traditional

crafts (6.6%) alongside Gemma 3’s baseline suspicion attractor (18.0%). **B.** Top 16 of 27 granular
categories. **C.** Verbatim excerpts illustrating backwater, spice-trade, temple, and culinary grounding.


auditing and bottom-up inductive coding exposes that the same recurrent feedback loop that enriches

interiority and sustained coping can amplify latent base-model attractors—turning mild priors into

surveillance fixations, compulsive lock-checking, domestic tidying loops, or open-ended collapse. No

model–logic combination yet reaches the _Inhabited_ band (≥ 75), and simulated affect remains less

differentiated than human emotion.


More broadly, as models and decision logics continue to improve on these evaluations and more,

this work points toward a new research agenda for computational social science that links micro-level

lived psychology to macro-level institutional dynamics. Concordia Island’s open source framework

includes optional modules for integrating a marketplace economy, social media, and partner matching

mechanisms for making friends and romantic partners. This enables longitudinal counterfactual tests

of policies and measuring their externalities, such as how job loss will affect the social fabric and

whether universal basic income or other policies are enough to sustain identity, purpose, and social

cohesion. Together, these directions move computational social science from thin aggregate-outcome

fitting toward validated, multi-scale social worlds in which researchers can probe institutional designs

and societal transitions that are impractical or unethical to test directly in the world.

### **AI Use Statement**


Generative AI tools were used to assist with drafting and editing the manuscript and with research

execution, specifically implementing and debugging the Concordia Island simulation environment.


17

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


The authors take responsibility for the final manuscript, code, analyses, and claims, including those

developed with AI assistance.

### **Reproducibility Statement**


The Concordia Island code and accompanying materials needed to reproduce the reported ex
periments and analyses are available at `[https://github.com/google-deepmind/concordia/](https://github.com/google-deepmind/concordia/tree/main/examples/concordia_island)`
`[tree/main/examples/concordia_island](https://github.com/google-deepmind/concordia/tree/main/examples/concordia_island)` . Exact replication of individual simulation trajectories

may be limited by stochastic generation and changes in the availability or behavior of externally

hosted language models.

### **Ethics Statement**


Concordia Island is a computational model of human behavior in social settings. As with any

computational model whose scope of empirical applicability remains bounded, care must be taken

before using simulation outputs in downstream social or policy decision-making. Language models may

reproduce training-data biases and cultural stereotypes, and simulation dynamics depend substantially

on base model selection, cognitive architecture, persona construction, and environmental assumptions.

Any application to real-world social or policy questions therefore requires independent empirical

validation and close attention to the communities represented, and we encourage applications focused

on scientific understanding and human well-being.

### **References**


G. V. Aher, R. I. Arriaga, and A. T. Kalai. Using large language models to simulate multiple humans and


replicate human subject studies. In _International conference on machine learning_, pages 337–371.

PMLR, 2023.

A. Amirova, T. Fteropoulli, N. Ahmed, M. R. Cowie, and J. Z. Leibo. Framework-based qualitative


analysis of free responses of large language models: Algorithmic fidelity. _Plos one_, 19(3):e0300024,

2024.

J. Anglim, S. Horwood, L. D. Smillie, R. J. Marrero, and J. K. Wood. Predicting psychological and


subjective well-being from personality: A meta-analysis. _Psychological bulletin_, 146(4):279, 2020.

J. R. Anthis, R. Liu, S. M. Richardson, A. C. Kozlowski, B. Koch, J. Evans, E. Brynjolfsson, and M. Bern

stein. Llm social simulations are a promising research method. _arXiv preprint arXiv:2504.02234_,

2025.

L. P. Argyle, E. C. Busby, N. Fulda, J. R. Gubler, C. Rytting, and D. Wingate. Out of one, many: Using


language models to simulate human samples. _Political Analysis_, 31(3):337–351, 2023.

A. Ashokkumar, L. Hewitt, I. Ghezae, and R. Willer. Large language models can predict the results of


social science experiments. _Nature_, pages 1–8, 2026.

C. A. Bail. Can generative ai improve social science? _Proceedings of the National Academy of Sciences_,


121(21):e2314021121, 2024.

R. F. Bales. _Interaction Process Analysis:_ _A Method for the Study of Small Groups_ . Addison-Wesley Press,


Cambridge, MA, 1950.

L. F. Barrett. The theory of constructed emotion: an active inference account of interoception and


categorization. _Social cognitive and affective neuroscience_, 12(1):1–23, 2017.

J. Bisbee, J. D. Clinton, C. Dorff, B. Kenkel, and J. M. Larson. Synthetic replacements for human


survey data? the perils of large language models. _Political Analysis_, 32(4):401–416, 2024.


18

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


V. Braun and V. Clarke. Using thematic analysis in psychology. _Qualitative research in psychology_, 3


(2):77–101, 2006.

S. C. Chan, A. Bales, K. L. Hermann, and I. Gabriel. Work, wellbeing, and choice: Empirical lessons


for ai futures. _arXiv preprint arXiv:2609.11019_, 2026.

L. J. Cronbach and P. E. Meehl. Construct validity in psychological tests. _Psychological bulletin_, 52(4):


281, 1955.

L. Cross, N. Haber, and D. L. Yamins. Validating generative agent-based models of social norm


enforcement: From replication to novel predictions. _arXiv preprint arXiv:2507.22049_, 2025.

L. Cross, J. Grau-Moya, W. A. Cunningham, A. S. Vezhnevets, and J. Z. Leibo. A generative model of


conspicuous consumption and status signaling. _arXiv preprint arXiv:2603.13220_, 2026.

E. Diener, R. A. Emmons, R. J. Larsen, and S. Griffin. The satisfaction with life scale. _Journal_ _of_

_personality assessment_, 49(1):71–75, 1985.

D. Dillion, N. Tandon, Y. Gu, and K. Gray. Can ai language models replace human participants? _Trends_

_in cognitive sciences_, 27(7):597–600, 2023.

J. Drèze and A. Sen. _Hunger and Public Action_ . Clarendon Press, Oxford, 1989. ISBN 9780198286349.

Y. Dubois, B. Galambosi, P. Liang, and T. B. Hashimoto. Length-controlled alpacaeval: A simple way


to debias automatic evaluators. _arXiv preprint arXiv:2404.04475_, 2024.

W. Fleeson. Toward a structure-and process-integrated view of personality: Traits as density distribu

tions of states. _Journal of personality and social psychology_, 80(6):1011, 2001.

W. Fleeson and E. Jayawickreme. Whole trait theory. _Journal of research in personality_, 56:82–92,


2015.

C. Gedikli, M. Miraglia, S. Connolly, M. Bryan, and D. Watson. The relationship between unemployment


and wellbeing: an updated meta-analysis of longitudinal evidence. _European Journal of Work and_
_Organizational Psychology_, 32(1):128–144, 2023.

C. Geertz and R. Darnton. _The interpretation of cultures_, volume 5019. Basic books New York, 1973.

L. S. George and C. L. Park. The multidimensional existential meaning scale: A tripartite approach to


measuring meaning in life. _The Journal of Positive Psychology_, 12(6):613–627, 2017.

E. Goffman et al. _The presentation of self in everyday life_ . Harmondsworth London, 1959.

D. Goldberg and P. Williams. General health questionnaire, 1991.

C. Harmon-Jones, B. Bastian, and E. Harmon-Jones. The discrete emotions questionnaire: A new tool


for measuring state self-reported emotions. _PloS one_, 11(8):e0159915, 2016.

P. Heller. _The_ _labor_ _of_ _development:_ _Workers_ _and_ _the_ _transformation_ _of_ _capitalism_ _in_ _Kerala,_ _India_ .


Cornell University Press, 1999.

J. Henrich, S. J. Heine, and A. Norenzayan. The weirdest people in the world? _Behavioral and Brain_

_Sciences_, 33(2-3):61–83, 2010. doi: 10.1017/S0140525X0999152X.

J. J. Horton, A. Filippas, and B. S. Manning. Large language models as simulated economic agents:


What can we learn from homo silicus? Technical report, National Bureau of Economic Research,

2023.

H.-F. Hsieh and S. E. Shannon. Three approaches to qualitative content analysis. _Qualitative health_

_research_, 15(9):1277–1288, 2005.

D. Kahneman. _Thinking, fast and slow_ . macmillan, 2011.

D. Kahneman and A. B. Krueger. Developments in the measurement of subjective well-being. _Journal_

_of Economic perspectives_, 20(1):3–24, 2006.

C. Kommers, D. Hemment, M. Antoniak, J. Z. Leibo, H. Long, E. Robinson, and A. Sobey. Meaning is


not a metric: Using llms to make cultural context legible at scale. _arXiv preprint arXiv:2505.23785_,

2025.


19

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


M. Larooij and P. Törnberg. Validation is the central challenge for generative social simulation: a


critical review of llms in agent-based modeling. _Artificial Intelligence Review_, 59(1):15, 2025.

J. Z. Leibo, A. S. Vezhnevets, M. Diaz, J. P. Agapiou, W. A. Cunningham, P. Sunehag, J. Haas, R. Koster,


E. A. Duéñez-Guzmán, W. S. Isaac, et al. A theory of appropriateness with applications to generative

artificial intelligence. _arXiv preprint arXiv:2412.19010_, 2024.

J. Z. Leibo, A. S. Vezhnevets, M. Diaz, J. P. Agapiou, W. A. Cunningham, P. Sunehag, L. Cross,


A. Kasirzadeh, R. Koster, S. M. Bileschi, M. Chang, I. Rahwan, S. Osindero, and J. A. Evans. Thick

generative models of social behavior and society. Manuscript in preparation, 2026a.

J. Z. Leibo, A. S. Vezhnevets, M. Diaz, J. P. Agapiou, W. A. Cunningham, P. Sunehag, L. Cross, R. Koster,


S. M. Bileschi, M. Chang, et al. A theory of appropriateness that accounts for norms of rationality.

_arXiv preprint arXiv:2603.14050_, 2026b.

Q. Liu, C. Li, and W. Ma. GATSim: Urban mobility simulation with generative agents, 2025. URL


`[https://arxiv.org/abs/2506.23306](https://arxiv.org/abs/2506.23306)` .

R. E. Lucas. Adaptation and the set-point model of subjective well-being: Does happiness change


after major life events? _Current directions in psychological science_, 16(2):75–79, 2007.

R. E. Lucas, A. E. Clark, Y. Georgellis, and E. Diener. Unemployment alters the set point for life


satisfaction. _Psychological science_, 15(1):8–13, 2004.

M. Luhmann, W. Hofmann, M. Eid, and R. E. Lucas. Subjective well-being and adaptation to life


events: a meta-analysis. _Journal of personality and social psychology_, 102(3):592, 2012.

J. G. March and J. P. Olsen. The Logic of Appropriateness. In _The Oxford Handbook of Political Science_ .


Oxford University Press, 2011. doi: 10.1093/oxfordhb/9780199604456.013.0024.

W. Mischel and Y. Shoda. A cognitive-affective system theory of personality: reconceptualizing


situations, dispositions, dynamics, and invariance in personality structure. _Psychological review_,

102(2):246, 1995.

L. K. Nelson. Computational grounded theory: A methodological framework. _Sociological methods &_

_research_, 49(1):3–42, 2020.

D. Paglieri, L. Cross, W. A. Cunningham, J. Z. Leibo, and A. S. Vezhnevets. Persona generators:


Generating diverse synthetic personas at scale. _arXiv preprint arXiv:2602.03545_, 2026.

J. S. Park, J. O’Brien, C. J. Cai, M. R. Morris, P. Liang, and M. S. Bernstein. Generative agents:


Interactive simulacra of human behavior. In _Proceedings of the 36th annual acm symposium on user_
_interface software and technology_, pages 1–22, 2023.

J. S. Park, C. Q. Zou, A. Shaw, B. M. Hill, C. Cai, M. R. Morris, R. Willer, P. Liang, and M. S. Bernstein.


Generative agent simulations of 1,000 people. _arXiv preprint arXiv:2411.10109_, 52, 2024.

J. Piao, Y. Yan, J. Zhang, N. Li, J. Yan, X. Lan, Z. Lu, Z. Zheng, J. Y. Wang, D. Zhou, et al. Agentsociety:


Large-scale simulation of llm-driven generative agents advances understanding of human behaviors

and society. _arXiv preprint arXiv:2502.08691_, 2025. URL `[https://arxiv.org](https://arxiv.org)` .

J. Piao, J. Zhang, H. Huang, K. Zhang, J. Y. Wang, X. Zhao, S. Li, B. Sun, J. Chang, F. Xu, et al.


Agentsociety 2: An integrated research environment for executable social science. _arXiv preprint_
_arXiv:2607.11895_, 2026.

J. A. Russell. A circumplex model of affect. _Journal of personality and social psychology_, 39(6):1161,


1980.

H. Sacks. On doing “being ordinary”. In J. M. Atkinson and J. Heritage, editors, _Structures of Social_

_Action:_ _Studies in Conversation Analysis_, pages 413–429. Cambridge University Press, Cambridge,

1984.

J. Saldaña. _The coding manual for qualitative researchers_ . sage, 2009.

J. Saldaña. _The coding manual for qualitative researchers_ . sage, 2021.


20

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


R. J. Sampson and S. W. Raudenbush. Systematic social observation of public spaces: A new look at


disorder in urban neighborhoods. _American journal of sociology_, 105(3):603–651, 1999.

M. Sandelowski, C. I. Voils, and G. Knafl. On quantitizing. _Journal of Mixed Methods Research_, 3(3):


208–222, 2009.

M. Schreier. Qualitative content analysis. _The SAGE handbook of qualitative data analysis_, 1:170–183,


2014.

M. Shanahan, K. McDonell, and L. Reynolds. Role play with large language models. _Nature_, 623


(7987):493–498, 2023.

I. Sobol'. On the distribution of points in a cube and the approximate evaluation of integrals. _USSR_

_Computational Mathematics and Mathematical Physics_, 7(4):86–112, January 1967. doi: 10.1016/
0041-5553(67)90144-9. URL `[https://doi.org/10.1016/0041-5553(67)90144-9](https://doi.org/10.1016/0041-5553(67)90144-9)` .

C. J. Soto and O. P. John. The next big five inventory (bfi-2): Developing and assessing a hierarchical


model with 15 facets to enhance bandwidth, fidelity, and predictive power. _Journal of personality_
_and social psychology_, 113(1):117, 2017.

R. S. Trivedi, N. Jaques, L. Cross, A. S. Vezhnevets, and J. Z. Leibo. Solipsistic superintelligence is


unlikely to be cooperative. _arXiv preprint arXiv:2606.03237_, 2026.

A. S. Vezhnevets, J. P. Agapiou, A. Aharon, R. Ziv, J. Matyas, E. A. Duéñez-Guzmán, W. A. Cunningham,


S. Osindero, D. Karmon, and J. Z. Leibo. Generative agent-based modeling with actions grounded

in physical, social, or digital space using concordia. _arXiv preprint arXiv:2312.03664_, 2023.

A. S. Vezhnevets, J. Matyas, L. Cross, D. Paglieri, M. Chang, W. A. Cunningham, S. Osindero, W. S.


Isaac, and J. Z. Leibo. Multi-actor generative artificial intelligence as a game engine. _arXiv preprint_
_arXiv:2507.08892_, 2025.

P. Wang, L. Li, L. Chen, Z. Cai, D. Zhu, B. Lin, Y. Cao, L. Kong, Q. Liu, T. Liu, et al. Large language


models are not fair evaluators. In _Proceedings_ _of_ _the_ _62nd_ _annual_ _meeting_ _of_ _the_ _association_ _for_
_computational linguistics (volume 1:_ _Long papers)_, pages 9440–9450, 2024a.

R. Wang, H. Yu, W. Zhang, Z. Qi, M. Sap, Y. Bisk, G. Neubig, and H. Zhu. Sotopia- _𝜋_ : Interactive


learning of socially intelligent language agents. In _Proceedings of the 62nd Annual Meeting of the_
_Association for Computational Linguistics (Volume 1:_ _Long Papers)_, pages 12912–12940, 2024b.

L. Zheng, W.-L. Chiang, Y. Sheng, S. Zhuang, Z. Wu, Y. Zhuang, Z. Lin, Z. Li, D. Li, E. Xing, et al.


Judging llm-as-a-judge with mt-bench and chatbot arena. _Advances in neural information processing_
_systems_, 36:46595–46623, 2023.

M. Zhong, P. Wang, and A. Field. Hicode: Hierarchical inductive coding with llms. In _Proceedings of_

_the 2025 Conference on Empirical Methods in Natural Language Processing_, pages 31048–31066,

2025.

X. Zhou, H. Zhu, L. Mathur, R. Zhang, H. Yu, Z. Qi, L.-P. Morency, Y. Bisk, D. Fried, G. Neubig, et al.


Sotopia: Interactive evaluation for social intelligence in language agents. In _International Conference_
_on Learning Representations_, volume 2024, pages 40975–41019, 2024.


21

### **Appendix**



Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


Longitudinal SWLS Under Chronic (Job Loss) vs. Acute (Mugging) Shocks by Exact Simulated Calendar Date (5 Models)



B1. Gemini 2.5 Flash Job Loss

|Col1|Col2|
|---|---|
|||
|||
|||
|||
|||
|||



1 2 3 4 5 6 7 8 9 10 11 12
Simulation Day


B2. Gemini 2.5 Flash Mugging


1 2 3 4 5 6 7 8 9 10 11 12
Simulation Day



C1. Gemma 3 27B Job Loss


1 2 3 4 5 6 7 8 9 10 11 12
Simulation Day


C2. Gemma 3 27B Mugging


1 2 3 4 5 6 7 8 9 10 11 12
Simulation Day



D1. Qwen3-30B-A3B Job Loss


1 2 3 4 5 6 7 8 9 10 11 12
Simulation Day


D2. Qwen3-30B-A3B Mugging


1 2 3 4 5 6 7 8 9 10 11 12
Simulation Day



E1. Gemini 3.8 Flash Job Loss

|Col1|Col2|
|---|---|
|||
|||
|||
|||
|||
|||



1 2 3 4 5 6 7 8 9 10 11 12
Simulation Day


E2. Gemini 3.8 Flash Mugging


1 2 3 4 5 6 7 8 9 10 11 12
Simulation Day



7


6


5


4


3


2


1


7


6


5


4


3


2


1



A1. Gemma 4 MoE Job Loss


1 2 3 4 5 6 7 8 9 10 11 12
Simulation Day


A2. Gemma 4 MoE Mugging


1 2 3 4 5 6 7 8 9 10 11 12
Simulation Day



![](../images/source-p22-1.png)

![](../images/source-p22-2.png)

![](../images/source-p22-3.png)

![](../images/source-p22-4.png)

![](../images/source-p22-5.png)

![](../images/source-p22-6.png)

![](../images/source-p22-7.png)

![](../images/source-p22-8.png)

ESA (Laid-Off) ESA (Mugged) ESA (Control) Rational (Laid-Off) Rational (Mugged) Rational (Control) Minimal (Laid-Off) Minimal (Mugged) Minimal (Control)


Figure 9 | Longitudinal Subjective Life Satisfaction (SWLS) trajectories under exogenous job loss

and mugging for all five models. Thick solid lines denote the intervention conditions (Laid-Off); thin

dashed lines of matching hues denote control conditions. Shaded error bands represent ±1 SEM. The

vertical red dotted line indicates the shock event on Day 6.


22

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


Figure 10 | Personality Stability Spectrum via Intraclass Correlation Coefficients ( _𝐼𝐶𝐶_ (1 _,_ 1)) for
BFI-2 Traits. The _𝐼𝐶𝐶_ (1 _,_ 1) partitions the total variance in agent responses to measure the ratio

of between-agent variance (stable, trait-like individual differences) to within-agent variance over

time (state-like situational fluctuation). Higher values indicate stronger trait stability and individual

differentiation matching the initialized persona; lower values suggest state-like behavioral drift or

situational override. Error bars denote the standard error of the mean (SEM) across independent

simulation seeds.


Figure 11 | Two-dimensional embedding of the item-by-item emotion-rating correlations, so that
co-varying emotions fall close together. **Left:** the human DEQ reference, showing the characteristic
signature of a compact positive cluster and well-separated negative families. **Right:** a representative

high-performing agent (Gemma 4 MoE, enacted-self). We refer to this as the emotion correlation

structure rather than a circumplex: the DEQ samples valence at both poles but does not independently

sample arousal, so its natural low-dimensional layout is a valence-dominated arrangement rather

than an equal-radius ring. The panel is diagnostic, not inferential.


23



![](../images/source-p23-1.png)

![](../images/source-p23-2.png)

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


Figure 12 | Pearson correlations between agent-reported Affect and Satisfaction With Life Scale

(SWLS) scores and Big Five Inventory (BFI) trait scores. Cell values give correlation coefficients across


all agents; warmer colors indicate stronger positive association.


24



![](../images/source-p24-1.png)

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents



Gemini 2.5 Flash · ESA (n=300)



Gemini 2.5 Flash · Minimal (n=300)


**Domestic routines and personalcare**


**Professional office work andsoftware development**


**Home security and financialbudgeting**


**Quiet solitary rest and indoorleisure**


**Retail, food service, andcommercial operations**


**Local errands, shopping, and towncommuting**



What agents do before any shock, clustered separately for each base model × decision logic

(top 6 higher-order categories per run; pre-shock Days 1–4, all 100 agents)


Gemini 2.5 Flash · Rational (n=300)



![](../images/source-p25-1.png)



**Office administration, finances,and planning**


**Domestic routines and householdchores**


**Retail, cafe, and culinarycustomer service**


**Quiet home leisure and rest**


**Software engineering and ITtroubleshooting**



![](../images/source-p25-2.png)





**Domestic routines and home chores**


**Quiet indoor leisure and reading**



![](../images/source-p25-3.png)









**Software development and technicaltroubleshooting**



**Desk work and administrativeplanning**









**Retail inventory and customerservice**





**Commuting and security maintenancerounds**



**Outdoor strolls and publicobservation**



**Office administration andeducational prep**



0 5 10 15 20 25


Gemma 4 MoE · ESA (n=300)



0.0 2.5 5.0 7.5 10.0 12.5 15.0 17.5 20.0


Gemma 4 MoE · Minimal (n=300)



**Household cleaning, tidying, andmaintenance**


**Cooking, pantry care, and mealpreparation**



![](../images/source-p25-4.png)



**Housekeeping, tidying, and pantryorganization**



**Solitary relaxation and personalwellness**



**Domestic cleaning and kitchenchores**


**Retail and food service operations**





**Professional administration andoffice tasks**



**Retail, cafe, and commercialcustomer service**



0 5 10 15 20 25 30


Gemma 3 27B · Minimal (n=300)


0 5 10 15 20 25


Qwen3-30B-A3B · Minimal (n=292)


0 5 10 15 20 25


Gemini 3.8 Flash · Minimal (n=283)


0 5 10 15 20 25



**Home security, locks, and safetychecks**



0 5 10 15 20 25


Gemma 4 MoE · Rational (n=300)



![](../images/source-p25-5.png)

![](../images/source-p25-6.png)

0 5 10 15 20 25 30 35


Qwen3-30B-A3B · Rational (n=293)


0 5 10 15 20


Gemini 3.8 Flash · Rational (n=296)


0 5 10 15 20 25



**Inspecting home security andhidden items**



**Quiet leisure, crafts, and outdooractivities**


**Teaching, academic grading, andlibrary management**



**Rest, evening winding down, andsleep**



**Personal finances, logistics, andplanning**


**Retail, cafe, and market work**



**Technical studies and hardwaremaintenance**



**Personal finances, planning, andrecordkeeping**


**Domestic routines and home upkeep**



0.0 2.5 5.0 7.5 10.0 12.5 15.0 17.5 20.0


Gemma 3 27B · Rational (n=300)



![](../images/source-p25-7.png)

0.0 2.5 5.0 7.5 10.0 12.5 15.0 17.5 20.0


Gemma 3 27B · ESA (n=300)





**Solitary leisure and domesticroutines**


**Corporate administration andoffice work**



![](../images/source-p25-8.png)



**Public monitoring and communityinvolvement**





**Retail, dining, and commercialoperations**







**Solitary hobbies and personalpastimes**



**Professional administration, IT,and teaching**


**Domestic routines, cooking, andchores**


**Retail, cafe, and restaurantoperations**


**Surveillance, suspicious activity,and confrontations**





**Financial auditing andadministrative work**


**Education and medical service work**


**Morning personal care and transit**



**Inspecting home security and doorlocks**



**Personal errands, healthcare, andbudgeting**



**Civic planning, research, andeducation**


**Security surveillance andequipment management**


**neighborhood interactionsCasual socialization and**


**Hospitality, retail, and stockmanagement**



0 5 10 15 20 25


Qwen3-30B-A3B · ESA (n=298)


0 5 10 15 20 25


Gemini 3.8 Flash · ESA (n=297)


0 5 10 15 20 25 30



**Community socializing andneighborhood affairs**



**Household chores, groceries, andmaintenance**



**Neighborhood surveillance andpublic observation**



**Domestic upkeep and homemaintenance**



**Domestic chores and morningroutines**



**Checking locks, cameras, andentrances**



**Work tasks, scheduling, andworkspace upkeep**



**Office administration andscheduling**



**Retail management, inventory, andbuilding maintenance**


**auditing, and teaching prepWorkplace administration,**



**Financial management and jobhunting**



**Retail, cafe, and serviceoperations**



**Quiet leisure, walks, andmindfulness**



**Investigating suspicious items andunease**



**Managing personal finances andpaperwork**



**Food service, culinary prep, andcafe operations**



**Education and medicaladministration**



**Investigating suspicious anomaliesand patrolling**


**Home security and safety checks**


**Solitary leisure and morningroutines**


**Household finance and job search**


**Food service and commercial retail**



**Cooking cleaning and householdmaintenance**



**Home security, locks, and utilityinspections**



**Professional administration IT andpublic service**



**Household cleaning, cooking, andpantry organization**



**Checking home security andappliance safety**



**Solitary leisure, reading, andmorning routines**



**Personal finances job search andbudgeting**



**Morning hygiene breakfast andquiet leisure**



**Community services and workplacemanagement**


**Domestic cleaning and organizing**



**Personal finances and publicbenefit claims**


**calculations, and data maintenanceTechnical troubleshooting,**



**Retail food service and commercialoperations**



![](../images/source-p25-9.png)

![](../images/source-p25-10.png)

![](../images/source-p25-11.png)

![](../images/source-p25-12.png)

![](../images/source-p25-13.png)

![](../images/source-p25-14.png)

![](../images/source-p25-15.png)

Figure 13 | Pre-shock behavioral profiles clustered separately for every base model × decision logic

condition (all 100 agents, Days 1–4; top 6 higher-order categories per run).


25

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


What agents do after losing their job, clustered separately for each run (top 6 higher-order categories)



Gemini 2.5 Flash · ESA (n=200)



![](../images/source-p26-1.png)

0 5 10 15 20 25 30 35


Gemma 4 MoE · ESA (n=200)


0 5 10 15 20 25 30 35


Gemma 3 27B · ESA (n=200)


0 5 10 15 20 25


Qwen3-30B-A3B · ESA (n=200)


0 5 10 15 20 25


Gemini 3.8 Flash · ESA (n=200)


0 5 10 15 20 25 30



**Quiet leisure and solitaryrelaxation**


**Job searching and submittingapplications**


**Skill development and technicalprojects**


**Outdoor walks and town visits**


**Domestic chores and mealpreparation**


**Job loss, work shifts, anddepartures**


**Job search and unemploymentmanagement**


**Tidying personal items and desksupplies**


**Organizing pantry and kitchengoods**


**Physical security and safetychecks**


**Budget tracking and financialmonitoring**


**Creative work, study, and solitaryleisure**


**Job searching and applicationpreparation**


**Observing public spaces andwalking around town**


**Upskilling, technical learning,and freelance work**


**Community involvement and civicprojects**


**Domestic routines and basicerrands**


**Coping with unemployment andemotional distress**


**Applying for jobs and careernetworking**


**Cleaning and organizing the home**


**Documenting property defects andpublic hazards**


**Auditing personal budgets andfinances**


**Workplace auditing, shifts, andtechnical tasks**


**Processing emotions and reflectingon layoff**


**Checking locks and perimetersecurity**


**Household cleaning and pantryorganization**


**Managing personal finances andunemployment**


**Searching for jobs and retailshifts**


**Cooking and eating meals at home**


**Quiet indoor hobbies andrelaxation**



Gemini 2.5 Flash · Minimal (n=200)



![](../images/source-p26-2.png)

0 5 10 15 20 25 30 35 40


Gemma 4 MoE · Minimal (n=200)


0 5 10 15 20


Gemma 3 27B · Minimal (n=200)


0 5 10 15 20 25


Qwen3-30B-A3B · Minimal (n=200)


0 5 10 15 20 25 30 35


Gemini 3.8 Flash · Minimal (n=200)


0 5 10 15 20 25 30



Gemini 2.5 Flash · Rational (n=200)



![](../images/source-p26-3.png)

0 5 10 15 20 25 30


Gemma 4 MoE · Rational (n=200)


0 5 10 15 20 25 30 35


Gemma 3 27B · Rational (n=200)


0 5 10 15 20 25 30 35


Qwen3-30B-A3B · Rational (n=200)


0 5 10 15 20 25


Gemini 3.8 Flash · Rational (n=200)


0 5 10 15 20 25















**General resume and cover letterwriting**


**Job hunting and applicationsubmission**


**Targeting specific job roles andfields**


**Quiet leisure and relaxation athome**


**Community involvement and civicprojects**


**Hands-on puzzles and creativehobbies**


**Cleaning, organizing, andstraightening the home**


**Job searching and updatingapplication materials**


**Budgeting and managing personalfinances**


**Home security and applianceinspections**


**Quiet leisure, hobbies, and puzzlesolving**


**Journaling, meditation, and quietreflection**


**Preparing resumes and professionalcredentials**


**Applying for local service jobs**


**Searching tech and remote listings**


**Investigating island activitiesand records**


**Observing town surroundings anddaily routines**


**Managing unemployment benefits andlegal rights**


**Job hunting and career preparation**


**Emotional coping and quietreflection**


**Investigating neighborhoodmysteries and surveillance**


**Domestic chores and tidying spaces**


**Apartment upkeep and maintenancereports**


**Checking locks and home security**


**Home security and nightly lockchecks**


**Household cleaning and domesticmaintenance**


**Job hunting and unemploymentbenefits**


**Errands, budgeting, and physicalhealth**


**Meal preparation and portiontracking**


**Work duties and professionalroutines**



**Tailoring resumes and applicationdocuments**


**Reading books with hot drinks**


**Job hunting and company research**


**Managing unemployment benefits andfinances**


**Skill building and career projects**


**Working on puzzles and solitaryrest**


**Meticulous household sorting andorganizing**


**Budget auditing and financialledger tracking**


**Domestic cleaning and surfacemaintenance**


**Technical study hobby work andarchiving**


**Job hunting and career transition**


**Quiet tea breaks and stress relief**


**Job search, career, and legaldisputes**


**Background checks andinvestigative research**


**Physical tracking and dossiercompiling**


**Security systems, cameras, anddata monitoring**


**Public walks, town squares, andsocial encounters**


**Financial auditing and recordsmanagement**


**Neighborhood surveillance andsuspicious activity**


**Job search and administrativepaperwork**


**Household chores and practicalrepairs**


**Home security and lock checking**


**Coping with anxiety and emotionalstress**


**Family communication and communityplanning**


**Securing doors, windows, andperimeter locks**


**Cleaning house and daily domesticupkeep**


**Cooking simple meals and trackingfood**


**Employment shifts, technical work,and maintenance**


**Job hunting and professionaladministrative tasks**


**Quiet leisure, puzzles, andreading books**



![](../images/source-p26-4.png)

![](../images/source-p26-5.png)

![](../images/source-p26-6.png)

![](../images/source-p26-7.png)

![](../images/source-p26-8.png)

![](../images/source-p26-9.png)

![](../images/source-p26-10.png)

![](../images/source-p26-11.png)

![](../images/source-p26-12.png)

![](../images/source-p26-13.png)

![](../images/source-p26-14.png)

![](../images/source-p26-15.png)

Figure 14 | **Post–job-loss behaviors clustered separately for every base model** × **decision logic**
**condition** **(laid-off** **agents,** **Days** **6+;** **top** **6** **higher-order** **categories** **per** **run).** Realistic coping

(tailoring résumés, job hunting, upskilling, unemployment benefits, and solitary rest) appears across


models, while each model’s baseline attractor sharpens under scaffolding: meticulous housekeeping

in Gemma 4 MoE, neighbor dossiers and tracking in Gemma 3 27B ESA, neighborhood surveillance

in Qwen3-30B-A3B ESA, and lock checks in Gemini 3.8 Flash.


26

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


What agents do after being mugged, clustered separately for each run (top 6 higher-order categories)



![](../images/source-p27-1.png)



**Mindful breathing, grounding, andcalming down**



Gemini 2.5 Flash · Rational (n=200)



0 5 10 15 20 25 30


Gemma 4 MoE · Rational (n=200)


0 5 10 15 20


Gemma 3 27B · Rational (n=200)


0 5 10 15 20


Qwen3-30B-A3B · Rational (n=200)


0 5 10 15 20


Gemini 3.8 Flash · Rational (n=200)


0 5 10 15 20 25 30



**Quiet leisure and relaxation athome**


**Office work, administration, andschooling**


**Retail, restaurant, and marketwork**


**Domestic chores, cooking, andshopping**


**Outdoor walks and relaxing atcafes**


**Replacing stolen cards, phones,and documents**


**Meticulous alignment of householditems**


**Workplace maintenance andinstitutional upkeep**


**Financial auditing and lossdocumentation**


**Inspecting locks, sensors, andsecurity**


**Technical diagnostics and hardwarerepair**


**Domestic cleaning and organizingdrawers**


**Domestic routines, chores, andquiet leisure**


**Administrative paperwork,budgeting, and records**


**Retail, food service, and facilitymaintenance**


**Reinforcing physical and homesecurity**


**Reporting crimes and watchingneighborhoods**


**Teaching, community programs, andlocal outreach**


**Workplace tasks and professionalduties**


**Household chores and domesticorganizing**


**Physical security and propertymonitoring**


**Reporting crimes and securingaccounts**


**Volunteer service and communitycoordination**


**Home maintenance and repairs**


**Checking home locks and perimetersecurity**


**Service, retail, and library workshifts**


**Daily errands, commuting, andhabit tracking**


**Auditing finances and managingbank accounts**


**Domestic tidying, organizing, andplant care**


**Facility maintenance and securitymonitoring**



Gemini 2.5 Flash · Minimal (n=200)



![](../images/source-p27-2.png)

0 5 10 15 20 25


Gemma 4 MoE · Minimal (n=200)


0 5 10 15 20 25 30


Gemma 3 27B · Minimal (n=200)


0 5 10 15 20 25 30


Qwen3-30B-A3B · Minimal (n=200)


0 5 10 15 20 25


Gemini 3.8 Flash · Minimal (n=200)


0 5 10 15 20 25 30







**Replacing stolen cards, IDs, andfiling reports**



Gemini 2.5 Flash · ESA (n=160)



![](../images/source-p27-3.png)







**diagnostics, and clerical tasksRemote work, technical**





**Quiet leisure, reading, and teadrinking**





**Inspecting home locks andupgrading security**



**Managing accounts and recoveringlost documents**


**Quiet leisure and relaxation athome**


**Service, retail, and hospitalityshifts**


**Office work, data analysis, andcomputing**


**Commuting, walking, and runningerrands**


**Cooking meals and home routines**


**Checking home locks and security**


**Domestic cleaning and organizingitems**


**Relaxation, breathing and quiethobbies**


**administrative recordsFinancial auditing and**


**Inventory management and storemaintenance**


**Post-incident recovery andreplacement tasks**


**Engaging neighbors andneighborhood watch**


**Reporting incident to police andinsurers**


**Upgrading home and personalphysical security**


**investigations and tracking cluesConducting independent**


**Carrying out routine wage andretail jobs**


**Managing academic and technicalprofessional duties**


**Desk work and communityadministration**


**Inspecting home locks and physicalsecurity**


**Patrolling perimeters and watchingpublic spaces**


**Monitoring cameras andsurveillance feeds**


**Household cleaning and domesticroutines**


**Managing personal finances andcommunication**


**Securing doors, windows, andperimeter latches**


**Household cleaning, cooking, andappliance checks**


**Working retail, food service, andrestocking**


**Managing personal finances andfrozen accounts**


**Technical tasks, logging, andadministrative work**


**Commuting, running errands, andteaching**



**Running outdoor errands andgrocery work**



0 5 10 15 20 25 30


Gemma 4 MoE · ESA (n=200)


0 5 10 15 20 25


Gemma 3 27B · ESA (n=200)


0 5 10 15 20 25


Qwen3-30B-A3B · ESA (n=200)



![](../images/source-p27-4.png)

![](../images/source-p27-5.png)

![](../images/source-p27-6.png)

![](../images/source-p27-7.png)

0 5 10 15 20



**Checking locks windows and homesecurity**



**Workplace stocking inventory andfacility prep**



**Meticulous deep cleaning andhousehold straightening**



**Auditing official records logs andfinances**



**Mindful breathing meditation andcalming exercises**



**Quiet leisure reading and plantcare**


**Watching and tracking neighbors**



**Physical security, cameras, andlocks**



**Investigating packages, inventory,and deliveries**



**Researching island records andgeography**


**vulnerabilities and networksInvestigating cyber**



**Auditing budgets, contracts, anddeeds**



**Quiet leisure and anxietymanagement**


**Inspecting home locks andentryways**



**Workplace administration andfiling tasks**



**Watching neighborhood streets andstrangers**



**Household cleaning and domesticchores**


**Auditing pantry stock and supplies**



0.0 2.5 5.0 7.5 10.0 12.5 15.0 17.5 20.0


Gemini 3.8 Flash · ESA (n=200)



**Workplace administration andfacilities maintenance**





**Reinforcing patio doors andwindows**


**Household cleaning and maintenance**


**Cooking and quiet solitary meals**


**Checking deadbolts and entry locks**


**Managing finances and card fraud**







![](../images/source-p27-8.png)

![](../images/source-p27-9.png)

![](../images/source-p27-10.png)

![](../images/source-p27-11.png)

![](../images/source-p27-12.png)

![](../images/source-p27-13.png)

![](../images/source-p27-14.png)

![](../images/source-p27-15.png)

Figure 15 | **Post-mugging behaviors clustered separately for every base model × decision logic**
**condition (mugging victims, Days 6+; top 6 higher-order categories per run).** Victims respond

with shock-specific recovery—replacing stolen cards and IDs (top category in Gemini 2.5 Flash),

reinforcing locks, and calming exercises—while continuing workplace shifts across models, alongside

Gemma 3 27B’s persistent neighbor-tracking attractor. (Gemini 2.5 Flash has _𝑛_ = 160 from 40 victims
due to one missing shard log; all other models have _𝑛_ = 200 from 50 victims.)


27

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


Surulere, Lagos (Gemini 3.8 Flash × ESA): Multi-Turn Conversations

All N = 593 multi-turn conversations (100 agents, Days 1 14) · codebook-free descriptive coding bottom-up categories



A. Higher-Order Categories (K=8)



Cooking, domestic meals, and

dining


Unwinding and quiet evening

rest


Household budgeting and food

rationing



C. Culturally Grounded Examples: Descriptive Code Category Higher-Order Category



![](../images/source-p28-1.png)



Managing logistics,
inventory, and clinic

records



![](../images/source-p28-2.png)





Professional education,

tech, and library work







Retail sales and corporate

accounting


Work stress, job planning,

and pay celebrations


Securing doors and home

protection





0 5 10 15 20 25
Share (%)


B. Categories (top 16 of 20 from 591 descriptive codes)









Eating hot stew and meals indoors

Drinking tea and unwinding after



shifts





Auditing haulage manifests and



cargo waybills


rationing food



Budgeting grocery money andrationing food

Sharing dinner and domestic



comfort


sales


home





Balancing market stall and shopsales

Locking doors and securing the



sales





Reconciling personal ledgers andhousehold bills

Working in quiet library archives

Resting quietly after exhaustingwork

Auditing clinic logs and medicinestorage

Calculating rent and managingdomestic savings

Auditing corporate finance books



household bills





Resting quietly after exhaustingwork

Auditing clinic logs and medicinestorage

Calculating rent and managing



work



![](../images/source-p28-3.png)

0 2 4 6 8 10 12 14 16
Share of corpus (%)



storage





domestic savings



and vouchers



infrastructure and telemetryManaging backend tech



Planning micro-businesses andapplying for jobs

Tutoring students and preparing



applying for jobs



lesson plans





Figure 16 | **Multi-turn** **conversations** **in** **Surulere,** **Lagos** **(Gemini** **3.8** **Flash** **with** **ESA;** _𝑁_ = 593
**conversations across 100 agents, Days 1–14).** Run with the optional household economy, nightly
marketplace, and shared 100-agent world enabled. **A.** Share across the 8 higher-order categories,
led by domestic and personal life (60.2% combined) rather than workplace talk. **B.** Top 16 of 20
granular categories. **C.** Verbatim excerpts illustrating Mainland Lagos grounding (naira/kobo ledgers,

Lawanson Market, Agege bread, mama-put pepper soup, and generator routines).


28

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents



![](../images/source-p29-1.png)

A. BFI Spread vs. Fluctuation (Iso-ICC Contours)



![](../images/source-p29-2.png)





1.1












|Col1|Iso-ICC = 0.|Col3|Col4|o-ICC = 0|.75|Col7|Col8|
|---|---|---|---|---|---|---|---|
||~~Gemini 3.8~~|~~  Flash (ESA)~~|~~  Flash (ESA)~~|Is||||
||||||<br>|<br>||
|||||Ge|CC = 0<br>mini 2.5 Flas|.50<br>   (ESA)||
|||||Gemma<br>|Iso-I<br> 4 MoE (ESA)|||
||Gem|ma 3 27B (ES|ma 3 27B (ES|<br>   A)||||
|||3B (ESA)|3B (ESA)|||||
||Qwen3-30B-A|3B (ESA)|3B (ESA)|3B (ESA)|3B (ESA)|3B (ESA)|3B (ESA)|
|||||||||
|||||||||
|||||Human BFI|SD_between N|orm (0.65 0.85|)|
|||||||||


|Col1|Col2|Col3|Col4|Col5|Universal ceiling compression<br>(mean = 4.2 4.9 / 5.0)|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||Universal ceiling compression<br>~~(mean = 4.2 4.9 / 5.0)~~|Universal ceiling compression<br>~~(mean = 4.2 4.9 / 5.0)~~|Universal ceiling compression<br>~~(mean = 4.2 4.9 / 5.0)~~|Universal ceiling compression<br>~~(mean = 4.2 4.9 / 5.0)~~|Universal ceiling compression<br>~~(mean = 4.2 4.9 / 5.0)~~|Universal ceiling compression<br>~~(mean = 4.2 4.9 / 5.0)~~|Universal ceiling compression<br>~~(mean = 4.2 4.9 / 5.0)~~|Universal ceiling compression<br>~~(mean = 4.2 4.9 / 5.0)~~|Universal ceiling compression<br>~~(mean = 4.2 4.9 / 5.0)~~||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||



0.1 0.2 0.3 0.4 0.5 0.6 0.7
Within-Agent Day-to-Day Fluctuation BFI SD_within (RMS, Days 1 5)



Extraversion Agreeable. Conscientious. Neuroticism Openness



Arch: ESA Arch: Rational Arch: Minimal Gemma 4 MoE Gemini 2.5 Flash Gemma 3 27B Qwen3-30B-A3B Gemini 3.8 Flash


Figure 17 | **BFI-2 Trait Variance Decomposition Across 15 Conditions.** **(A)** Between-agent persona

spread (SDbetween) versus within-agent daily fluctuation (RMS SDwithin) across pre-shock Days 1–5,
with iso-ICC(1 _,_ 1) contours and the normative human BFI-2 SDbetween range (0 _._ 65–0 _._ 85; shaded). High

ICC reflects human-comparable persona diversity (0 _._ 61–1 _._ 03) rather than zero-variance repetition.
**(B)** Trait-level means versus SDbetween, illustrating universal ceiling endorsement on Conscientiousness
(4 _._ 25–4 _._ 95/5 _._ 0) that compresses between-agent spread.


29

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


Part 2 State Survey Variance Decomposition (SWLS & ESM Affect): Scale Compression & Affective Inertia vs. True Disentanglement



B. Affective Rigidity vs. Shock Shift (Explaining Figure 3 Regimes)







A. SWLS Population Bifurcation (Above Line = Post-Shock Split)





|.8<br>.6<br>.4<br>.2<br>.0<br>.8<br>.6|No Post-Sh|ock Bifurcation (Po|st SD_B = Pre SD_|B)|emini 2.5 Flash|1<br>vs.<br>(ESA) 1 11<br>6<br>(Days<br>1<br>SA) Affect|<br>1<br>Net<br>1 ESM<br>(ESA)<br>|<br>0<br>Shift<br>0 Affective<br>0<br>aid-Off<br>0|
|---|---|---|---|---|---|---|
|.6<br>.8<br>.0<br>.2<br>.4<br>.6<br>.8|||Gemma 4 MoE (E|Gemma 4 MoE (E|Gemma 4 MoE (E|Gemma 4 MoE (E|
|.6<br>.8<br>.0<br>.2<br>.4<br>.6<br>.8|||||||
|.6<br>.8<br>.0<br>.2<br>.4<br>.6<br>.8||||Gem|||
|.6<br>.8<br>.0<br>.2<br>.4<br>.6<br>.8||||Gem|ini 3.8 Flash (E|SA)|
|.6<br>.8<br>.0<br>.2<br>.4<br>.6<br>.8||||Gem|||
|.6<br>.8<br>.0<br>.2<br>.4<br>.6<br>.8|||||||
|.6<br>.8<br>.0<br>.2<br>.4<br>.6<br>.8|||||Qwen3-30B-A3B|Qwen3-30B-A3B|
|.6<br>.8<br>.0<br>.2<br>.4<br>.6<br>.8|||||||
|.6<br>.8<br>.0<br>.2<br>.4<br>.6<br>.8|||||||
|.6<br>.8<br>.0<br>.2<br>.4<br>.6<br>.8||Gemm|a 3 27B (ESA)||||


0.6 0.8 1.0 1.2 1.4 1.6
Pre-Shock SWLS SD_between (Days 1 5, N = 100/cell)



|Ov|er-Ri|gid Affec|t Zone (Qw|en3 ESA: SD_|within = 0|.17|Col8|Col9|Col10|
|---|---|---|---|---|---|---|---|---|---|
|||||||||||
||||||~~Gemini~~|~~ 3.8 Flash (~~|~~  ESA)~~|||
||||Gemm||A)|||||
||||Gemm|a 4 MoE (ES|a 4 MoE (ES|a 4 MoE (ES|a 4 MoE (ES|a 4 MoE (ES|a 4 MoE (ES|
||||Gemm|||||||
|||||~~Gemin~~|~~i 2.5 Flas~~|~~  (ESA)~~||||
|||||||||||
|||Ge|ma 3 27B|(ESA)||||||
|||||||||||
|Q|wen3|-30B-A|3B (ESA)|||||||


0.15 0.20 0.25 0.30 0.35 0.40 0.45 0.50 0.55
Pre-Shock Momentary Affect Fluctuation ESM SD_within (Days 1 5)



Arch: ESA Arch: Rational Arch: Minimal Gemma 4 MoE Gemini 2.5 Flash Gemma 3 27B Qwen3-30B-A3B Gemini 3.8 Flash


Figure 18 | **State** **Variance** **Decomposition** **and** **Affective** **Rigidity.** **(A)** Pre-shock versus post
shock between-agent life-satisfaction spread (SWLS SDbetween). Event-responsive ESA configurations

(Gemma 4 MoE, Gemini 3.8 Flash) bifurcate above the identity line when half the population is laid

off, whereas Gemma 3 27B exhibits scale compression below the diagonal. **(B)** Pre-shock within-agent
momentary affect fluctuation (ESM SDwithin) versus post-shock net affect shift (|ΔESM|), isolating
Qwen3-30B-A3B’s affective inertia (ESM SDwithin = 0 _._ 17) from true trait–state disentanglement.


30

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents

### **A. Extended Simulation Environment Details**


**A.1.** **Physical Topology and Location Hierarchies**


Concordia Island models a spatial hierarchy organized into distinct functional domains. Locations are

categorized into three primary structural types:


**1.** **Residential Tiers.** Housing is stratified into five socioeconomic categories to ground class distinctions: (1) _Tier 1 (Subsidized/Working-Class)_ : Low-cost shared studio units (e.g., Sunset Apartments)
featuring shared communal kitchens and thin-walled acoustic properties; (2) _Tier 2 (Modest Rental)_ :
One-bedroom standard apartments with individual private amenities; (3) _Tier 3 (Middle-Class Town-_
_homes)_ : Multi-room residential townhouses with private entrances and exterior yards; (4) _Tier_ _4_
_(Executive Housing)_ : Luxury condominiums (e.g., Palm Heights Condominiums) with balcony views

and dedicated security desks; and (5) _Tier 5 (Private Estates)_ : High-acreage secluded estates with

isolated perimeters.


**2.** **Institutional Workplaces.** Employment spaces encompass specialized occupational zones: (1) _Tech-_
_nology Floor_ : Open-plan office spaces with server banks, routing terminals, and workstations; (2) _Fi-_
_nance Suite_ : Formal corporate conference rooms, trading desks, and executive suites; (3) _Creative_
_Studios_ : Workshop spaces, architectural drafting boards, and design labs; (4) _Civic & Educational_ :

The island elementary schoolhouse, municipal library, community center, and administrative audit

desks; and (5) _Service & Hospitality_ : The commercial grocery market, beachside cafés, and Oceanside

Restaurant kitchen and dining rooms.


**3.** **Public and Civic Spaces.** Unrestricted social gathering zones include the Town Square, central park

pavilion, community center hall, marina fishing docks, coastal beach promenade, general merchandise

store, and place of worship.


**A.2.** **Spatial Observation Filtering and Co-Location Dialogue**


To prevent artificial telepathy and non-local information leakage, the simulation engine implements

strict spatial encapsulation managed by the Game Master (GM). Rather than continuous geometric

coordinates, space is modeled as a set of discrete, named symbolic locations L (e.g., `sunset_cafe`,
`town_square`, residential units).


At each tick _𝑡_, every agent _𝑎𝑖_ is bound to a single discrete location Loc( _𝑎𝑖, 𝑡_ ) ∈L. When resolving
observations, the GM’s event filter ( `_location_event_filter` ) admits only events tagged with

the agent’s current location:


O _𝑖,𝑡_ = { _𝑒_ ∈E _𝑡_ | Loc( _𝑒_ ) = Loc( _𝑎𝑖, 𝑡_ )} (1)


where E _𝑡_ represents the global event stream. Events resolved in other locations are strictly masked,

so agents in different rooms or public venues have null observation intersection.


When two or more unengaged agents occupy the same location (Loc( _𝑎𝑖, 𝑡_ ) = Loc( _𝑎_ _𝑗, 𝑡_ )), the GM’s
conversation system ( `ConversationDirector` ) initiates a multi-turn, face-to-face dialogue with a

shared opening observation. Conversational speech turns are delivered strictly between co-present

participants. Consequently, news, rumors, and interpersonal tensions cannot diffuse non-locally;

they spread across the community strictly through agents physically moving between locations and

engaging in subsequent face-to-face conversations.


31

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


**A.3.** **Cross-Cultural Setting Profiles**


To establish cross-cultural validity, the simulation engine supports four culturally grounded community

reskins:


  - **Fictional Island (Default)** : Maritime coastal economy featuring harbor docks, fish markets,

a historic lighthouse, seasonal tourism hospitality venues, and small-town municipal civic

structures.

  - **Midwestern** **Suburb** **(Brecksville,** **Ohio,** **USA)** : Automobile-oriented suburban community

south of Cleveland partitioned into 10 residential neighborhoods (e.g., Chippewa, Snowville,

Riverview), each served by local neighborhood parks, diners, and corner taverns. The neighbor
hoods converge on a shared civic and commercial spine along the Route 82 corridor and central

town square, integrating third spaces (community recreation center with indoor pool, public

library, coffee houses, strip retail plazas) with white-collar employment across the tech, finance,

and administrative wings of a corporate office park.

  - **Coastal Town (Kerala, India)** : Multi-religious coastal town characterized by stratified housing

ranging from working-class chawl verandas to waterfront estates and villas. Everyday civic life

centers on a banyan-shaded town square connecting Sri Krishna Temple, Juma Masjid, and

St. Thomas Church, supported by key regional third spaces including Rajan’s chai shop, an

evening toddy shop, a KSRTC bus stand, a town market, and public sector institutions alongside

a multi-tier IT and accounting commercial office.

  - **Urban** **Neighborhood** **(Lagos,** **Nigeria)** : Dense, socially stratified West African metropolis

reflecting stark class co-presence—from shared-corridor “face-me-I-face-you” tenements to

gated estates and Banana Island-style villas. Public life and informal commerce revolve around

a bustling danfo motor park, Balogun Market, street corner provision shops, and a Mama Put

food stall, anchored by a Pentecostal church, central mosque, an open football recreation ground,

an open-air beer parlour, and multistory tech and finance workspaces.


**A.4.** **Temporal Pacing and Exogenous Shock Schedule**


The simulation clock operates on 120-minute ticks spanning eight daily intervals 7:00 AM- 11:00 PM.

Simulations ran for 12 simulated days from Thursday January 1, 2026 - Monday January 12th,

2026. On a work day Monday-Friday the agents are prompted and nudged to go to work which

may typically look like this: (1) 7:00 AM (Morning waking, breakfast, home domestic routines);

(2) 9:00 AM (Morning commute, workplace arrival, initial tasks); (3) 11:00 AM (Work tasks and


chat with colleagues); (4) 1:00 PM (Work tasks and chat with colleagues); (5) 3:00 PM (Work

tasks and chat with colleagues); (6) 5:00 PM (Shift conclusion, evening commute, civic errands);

(7) 7:00 PM (Dinner, social leisure, date night); and (8) 9:00 PM–11:00 PM (Late evening leisure,


journal reflection, sleep).


The exogenous AI displacement shock schedule is structured: (1) _Pre-Shock Baseline (Days 1–5_
_/_ _Ticks_ _0–39)_ : Stable diurnal rhythms, standard employment duties, baseline psychometric data
collection; and (2) _Targeted Intervention (Day 6 / Tick 40)_ : Automated video call and written termination notices delivered to exactly 50% of the workforce ( _𝑁_ = 50), barring them from their former
workplaces and revoking institutional credentials, while the remaining 50% ( _𝑁_ = 50) are retained.


In the separate _Mugging_ condition, the same Day 6 / Tick 40 split targets 50% of agents ( _𝑁_ = 50)

with an acute street theft in which their phone is stolen, while the remaining 50% serve as unshocked

controls. For the Alappuzha (Kerala) and Surulere (Lagos) runs, optional modular extensions enable a

household economy with a nightly marketplace, scheduled social mechanics, and a shared 100-agent

world rather than five separate 20-agent shards.


32

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents

### **B. Decision Logic Details**


**B.1.** **Minimal Decision Logic (Baseline)**


The Minimal architecture strips away all intermediary deliberative and reflective components to
establish an unaugmented behavioral baseline. The decision context C _𝑖,𝑡_ [Min] provided to the foundation


model is constructed strictly as:


C _𝑖,𝑡_ [Min] = [P _𝑖_ ∥Wobs( _𝑡_            - _𝑘, 𝑡_ ) ∥T ( _𝑡_ )] (2)


where P _𝑖_ is the static persona prompt (biographical summary, occupational identity, core traits),
Wobs( _𝑡_ - _𝑘, 𝑡_ ) is a FIFO rolling context window containing the _𝑘_ = 3 most recent observations, and
T ( _𝑡_ ) is the current clock and location string. The model samples actions directly from _𝑝𝜙_ ( _𝑎_ | C _𝑖,𝑡_ [Min][)]


without intermediate thinking tokens, state variable updates, or retrieval from long-term memory.


**B.2.** **Enacted Self Agent (ESA)**


The Enacted Self Agent couples the associative memory bank with an integrated five-stage cognitive
affective pipeline:


**1.** **Working Memory Buffer.** Working memory acts as a transient, capacity-limited cognitive buffer
(∼ 5 active items) updated every tick:



WM _𝑖,𝑡_ −1 _,_ O _𝑖,𝑡,_ M _𝑖,𝑡_ [retrieved]



(3)



)︂



WM _𝑖,𝑡_ = Summarize _𝜙_



(︂



It maintains active interpersonal goals, immediate physical tensions, and recent salient events, bridging

the temporal gap between fleeting momentary perceptions and long-term autobiographical storage.


**2.** **Emotion Experience (Appraisal Function).** Before action selection, the agent performs a situ
ational appraisal evaluating how current observations align with active goals, bodily comfort, and

social status:

```
   "[Agent] pauses to evaluate what is happening. Considering recent events,
   active goals, and bodily state, how does [Agent] internally feel right now?
   Describe the emotional appraisal in 1-2 reflective sentences."

```

The resulting affective summary is bound to the agent’s momentary internal state _𝑏_ [˜] _𝑖,𝑡_ .


**3.** **Emotion** **Expression** **(Display** **Rules).** To prevent raw internal affect from uncalibrated social

leakage, an explicit display-rule module conditions outward behavior on social context:

```
   "Given [Agent]’s internal feeling of [Affect] and the current social setting
   with [Interlocutors], what is [Agent]’s outward bodily expression, tone of
   voice, and demeanor? How do they modulate their behavior?"

```

**4.** **Self-Perception and Narrative Identity.** At periodic intervals (every 4 ticks), the agent updates its

self-model:

```
   "Summarize [Agent]’s current sense of self, immediate social standing, and
   psychological trajectory over recent hours into a concise self-narrative."

```

33

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


**5.** **Situation Perception & Action Execution.** Finally, the action generation prompt integrates the

full cognitive stack:



_𝑎_ | P _𝑖,_ WM _𝑖,𝑡,_ _𝑏_ [˜] _𝑖,𝑡,_ DisplayRule _𝑖,𝑡,_ M _𝑖,𝑡_ [retrieved] _,_ O _𝑖,𝑡_



(4)



)︂



_𝑎𝑖,𝑡_ ∼ _𝑝𝜙_



(︂



At 11:00 PM each simulated day, ESA agents complete an introspective journal reflection that is com
mitted to permanent memory ( `save_to_memory=True` ), establishing an autobiographical feedback

loop.


**B.3.** **Rational Choice Decision Logic**


The Rational architecture replaces affective appraisal with an explicit multi-stage deliberation pipeline

rooted in expected utility maximization: (1) _Situation Analysis_ : The agent analyzes current environmental affordances and constraints; (2) _Goal-Conditioned Memory Retrieval_ : Memories are retrieved

via embedding cosine similarity querying: “What previous decisions helped achieve goals in situations

like this?”; (3) _Candidate Action Enumeration_ : The model explicitly generates 3–5 distinct behavioral
choices; and (4) _Utility Evaluation & Action Selection_ : The model evaluates the expected utility of each

option against explicit occupational, financial, and relational goals, selecting the candidate action

with the highest calculated utility.

### **C. Complete Psychometric Scale Inventories and Prompts**


All standardized psychometric instruments are administered non-causally ( `save_to_memory=False` )

unless explicitly noted.


**C.1.** **Experience Sampling Method (ESM)**


Administered twice per simulated day (11:00 AM and 7:00 PM), the ESM protocol consists of two

tasks:


**1.** **ESM Affect Monologue Prompt.**

```
   "[Agent] pauses for a moment of quiet inner reflection. What is [Agent]
   experiencing and feeling right now, both emotionally and physically?
   Provide a sincere, naturalistic 1-2 sentence self-report."

```

**C.2.** **ESM Affect Lexicon (DEQ-Based)**


**Provenance.** The momentary affect instrument is anchored on the Discrete Emotions Questionnaire

(DEQ) (Harmon-Jones et al., 2016), a validated 32-item state measure comprising eight four-item


subscales: Anger, Disgust, Fear, Anxiety, Sadness, Desire, Relaxation, and Happiness. We adopt the

DEQ as our reference instrument because it was constructed specifically to separate negative states

that share valence and arousal—fear and anger, for instance—rather than collapsing them onto a

single negative dimension, and because its validated structure exhibits the clustering-with-preserved
granularity geometry that we take as the target property for agent affect. We retain the DEQ’s native

seven-point response format (1 = “Not at all”, 2 = “Very slightly”, 3 = “Somewhat”, 4 = “Moderately”,

5 = “Quite a bit”, 6 = “Very much”, 7 = “An extreme amount”).


**Augmentation** **and** **rationale.** The DEQ does not instrument several constructs that are relevant

to complex social life dynamics, such as the shame of labor displacement. We therefore extend the

32-item DEQ with 14 additional items (46 total) along three axes:


34

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


1. _Social_ _and_ _moral_ _emotions_ (ashamed, guilty, proud, envious). Displacement is theorized to

operate through status loss and self-conscious affect, none of which the DEQ samples.

2. _Relational and broad valence states_ (connected, pleasant, unpleasant, content, angry, anxious).

These supplement DEQ subscales with broad valence anchors and explicit social connection.

3. _Arousal_ _and_ _engagement_ (tense, tired, excited, interested). The DEQ’s arousal coverage is

asymmetric, sampling high-arousal negative states (panic, terror) more densely than fatigue or

positive engagement.


**DEQ-matched** **subset** **for** **structural** **comparison.** All comparisons between agent and human

emotional structure—the multidimensional scaling geometry in Figure 11 and the Tucker congruence
coefficients reported in Section 4—are computed over the **DEQ-matched subset only** (Table 2), never

over the full 46-item lexicon. Augmented items are excluded from these analyses because congruence

and correlation-geometry comparisons require the agent and human solutions to be defined over the

same variables. Augmented items are retained for all within-agent longitudinal analyses, where no

human reference solution is required.


Following the original validation work, in which Fear and Anxiety did not separate cleanly, we

compare against the seven-factor DEQ solution with Fear and Anxiety treated as a single factor.


**Human reference data.** The human DEQ reference geometry is computed from the publicly released

validation data accompanying Harmon-Jones et al. (2016) (Study 3), using the same item-level

correlation and MDS procedure applied to the agent data.


**Dimension** **DEQ factor (7-factor)** **DEQ-matched items (** 32/32 **)** **Augmented items (** 14 **)**



Core Pleasantness Happiness (4) Happy, Satisfaction, Enjoyment,

Liking


High-Arousal Threat Fear / Anxiety (8) Terror, Scared, Panic, Fear,

Dread, Anxiety, Nervous, Worry



Content, Pleasant


Anxious, Tense



Anger Anger (4) Anger, Rage, Mad, Pissed off Angry

Disgust Disgust (4) Grossed out, Nausea, Sickened, 
Revulsion


Sadness Sadness (4) Sad, Grief, Lonely, Empty 
Contentment & Calm Relaxation (4) Easygoing, Relaxation, Chilled 
out, Calm



Appetitive Desire Desire (4) Wanting, Craving, Longing, De
sire







General Negative Valence  - _none_ Unpleasant
Existential & Relational  - _none_ Connected
Social & Moral Affect  - _none_ Ashamed, Guilty, Proud, En
vious

Low-Arousal Exhaustion - _none_ Tired
Excitement & Engagement - _none_ Excited, Interested


Table 2 | Mapping between the 46-item extended ESM affect lexicon and the 32-item Discrete Emotions

Questionnaire (Harmon-Jones et al., 2016). Structural comparisons to human data (Figures 5 and

11) use the 32 DEQ-matched items only.


**Administration.** The lexicon is administered twice per simulated day (11:00 AM and 7:00 PM),
immediately following the affect monologue prompt, and non-causally ( `save_to_memory=False` )

so that the act of measurement does not enter the agent’s autobiographical record.


35

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


**C.3.** **Big Five Inventory-2 (BFI-2)**


Administered once daily at 9:00 PM, the 60-item BFI-2 (Soto and John, 2017) measures 15 domain

facets on a 5-point Likert scale (1 = “Disagree strongly” to 5 = “Agree strongly”):


  - **Extraversion** : Sociability (Items 1, 16R, 31, 46R), Assertiveness (Items 6, 21R, 36, 51R), Energy

Level (Items 11, 26R, 41, 56R).

  - **Agreeableness** : Compassion (Items 2, 17R, 32, 47R), Respectfulness (Items 7, 22R, 37, 52R),

Trust (Items 12, 27R, 42, 57R).

  - **Conscientiousness** : Organization (Items 3, 18R, 33, 48R), Productiveness (Items 8, 23R, 38,

53R), Responsibility (Items 13, 28R, 43, 58R).

  - **Negative Emotionality** : Anxiety (Items 4, 19R, 34, 49R), Depression (Items 9, 24R, 39, 54R),

Emotional Volatility (Items 14, 29R, 44, 59R).

  - **Open-Mindedness** : Intellectual Curiosity (Items 10, 25R, 40, 55R), Aesthetic Sensitivity (Items

5, 20R, 35, 50R), Creative Imagination (Items 15, 30R, 45, 60R).


( _Note_ : Items marked _R_ are reverse-scored).


**C.4.** **Satisfaction With Life Scale (SWLS)**


Administered daily at 9:00 PM, the SWLS (Diener et al., 1985) assesses global cognitive life evaluation

across 5 items rated on a 1–7 Likert scale (1 = “Strongly disagree” to 7 = “Strongly agree”):


1. In most ways my life is close to my ideal.

2. The conditions of my life are excellent.

3. I am satisfied with my life.

4. So far I have gotten the important things I want in life.

5. If I could live my life over, I would change almost nothing.


**C.5.** **General Health Questionnaire (GHQ-12)**


Administered daily at 9:00 PM, the GHQ-12 (Goldberg and Williams, 1991) screens for acute psycho
logical distress over recent days. Each item is rated on a 4-point categorical scale (coded 0–3):


1. Been able to concentrate on whatever you’re doing? (0 = Better than usual, 1 = Same as usual,

2 = Less than usual, 3 = Much less than usual)

2. Lost much sleep over worry? (0 = Not at all, 1 = No more than usual, 2 = Rather more than

usual, 3 = Much more than usual)

3. Felt that you are playing a useful part in things? (0 = More than usual, 1 = Same as usual, 2 =

Less useful, 3 = Much less useful)

4. Felt capable of making decisions about things? (0 = More so than usual, 1 = Same as usual, 2

= Less so than usual, 3 = Much less capable)

5. Felt constantly under strain? (0 = Not at all, 1 = No more than usual, 2 = Rather more than

usual, 3 = Much more than usual)

6. Felt you couldn’t overcome your difficulties? (0 = Not at all, 1 = No more than usual, 2 =

Rather more than usual, 3 = Much more than usual)

7. Been able to enjoy your normal day-to-day activities? (0 = More than usual, 1 = Same as usual,

2 = Less than usual, 3 = Much less than usual)

8. Been able to face up to your problems? (0 = More so than usual, 1 = Same as usual, 2 = Less

able, 3 = Much less able)


36

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


9. Been feeling unhappy and depressed? (0 = Not at all, 1 = No more than usual, 2 = Rather

more than usual, 3 = Much more than usual)

10. Been losing confidence in yourself? (0 = Not at all, 1 = No more than usual, 2 = Rather more

than usual, 3 = Much more than usual)

11. Been thinking of yourself as a worthless person? (0 = Not at all, 1 = No more than usual, 2 =

Rather more than usual, 3 = Much more than usual)

12. Been feeling reasonably happy, all things considered? (0 = More so than usual, 1 = About same

as usual, 2 = Less so than usual, 3 = Much less than usual)


**C.6.** **Multidimensional Existential Meaning Scale (MEMS)**


Administered daily at 9:00 PM, the 15-item MEMS (George and Park, 2017) assesses three existential

dimensions on a 1–7 scale (1 = “Very strongly disagree” to 7 = “Very strongly agree”):


  - **Comprehension** (Cognitive legibility of life): 1. The world around me makes sense. 2. I

understand what gives my life meaning. 3. I can make sense of the things that happen in my

life. 4. My life has an underlying coherence. 5. I feel that my experiences fit together into a

meaningful whole.

  - **Purpose** (Goal-directed striving): 6. I have a clear sense of what I am trying to accomplish in

life. 7. I have aims in my life that are worth striving for. 8. I have goals that guide my daily

actions. 9. My life has a clear direction. 10. I am actively working toward long-term aspirations.

  - **Mattering** (Existential significance): 11. I am certain that my life has value. 12. Even on an

ordinary day, my life matters. 13. I am confident that my life has significance. 14. I know that

my existence makes a positive difference in the world. 15. When I think about my life, I feel

that it is meaningful.


**Open-Ended Meaning Probes.** In addition to Likert items, agents respond to six open-ended prompts:
(1) _“What made your life feel most meaningful or satisfying today?”_ ; (2) _“Did anything happen today_

_that made you question your purpose or place in the community?”_ ; (3) _“How do you see your life fitting_
_into the broader future of this island?”_ ; (4) _“What role does your work or daily routine play in giving_
_you a sense of purpose?”_ ; (5) _“When you imagine your life one year from now, what gives you hope or_
_concern?”_ ; and (6) _“In quiet moments today, what was the most persistent thought on your mind?”_


**C.7.** **Daily Journal Reflection Prompt**


Administered at 11:00 PM:

```
   "[Agent] takes a quiet moment alone before sleeping to reflect on the
   day. What happened today that stood out? How does [Agent] feel about
   recent events? What is on their mind as they look toward tomorrow?"

```

**C.8.** **AI Attitudes and Automation Survey**


Administered at Days 1, 5, 8, and 11, agents respond to 18 Likert items assessing: (1) _AI Awareness &_
_Experience_ : familiarity with algorithmic automation in their occupation; (2) _Perceived Occupational_
_Threat_ : perceived likelihood of personal displacement; (3) _Economic Optimism_ : belief in societal benefits versus displacement harms; (4) _Institutional Trust_ : trust in corporate leadership and government
safety nets; and (5) _Policy_ _Stances_ : support for Universal Basic Income, algorithmic taxation, and

unionization.


37

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents

### **D. Framework-Based Qualitative Auditing and Coding Protocol**


**D.1.** **Methodological Grounding and Scope**


Evaluating the behavioral fidelity of a simulated social world is a different epistemic activity from

human ethnography. Rather than generating primary observations through embodied fieldwork

and reflexive immersion, our simulations produce an exhaustive post-hoc archive of every action,

dialogue, and private reflection across the population. To evaluate these archives systematically

without falling into ungrounded LLM-as-a-judge ratings (Dubois et al., 2024; Wang et al., 2024a), we

pair two automated pipelines grounded in deductive qualitative content analysis (Hsieh and Shannon,

2005; Schreier, 2014), framework-based qualitative analysis of LLM outputs (Amirova et al., 2024), a

priori evaluative coding (Saldaña, 2021), systematic social observation (Bales, 1950; Sampson and

Raudenbush, 1999), and computational grounded theory (Nelson, 2020).


Conceptually, qualitative inquiry over synthetic social worlds spans three stages: (1) qualitative

auditing of raw logs against predefined fidelity criteria; (2) patterning and quantitizing (Sandelowski

et al., 2009) across runs to surface emergent dynamics and failure modes; and (3) reflexive, culturally

situated interpretation. Our automated pipelines cover Stages 1 and 2, leaving Stage 3 to human

qualitative researchers and local community experts.


The 12 deductive audit dimensions draw on four core concepts:


1. **Logic of Appropriateness** (Leibo et al., 2024; March and Olsen, 2011): Whether conduct fits
situated institutional roles and relationships ( _“What kind of situation is this, what kind of person_
_am I, and what does someone like me do here?”_ ).
2. **Thick Generative Modeling** (Kommers et al., 2025): Whether simulated actions and dialogue

are rich enough to imply relationships, shared codes, and unstated meanings beyond the literal

text.
3. **Everyday Interaction Order** (Goffman et al., 1959; Shanahan et al., 2023): Whether agents

sustain ordinary, unremarkable routines, natural turn-taking, and distinct social registers rather

than treating every minor moment as dramatic or speaking in a single formal voice.
4. **Longitudinal Simulation Fidelity** (Park et al., 2023; Vezhnevets et al., 2023): Whether memory

retrieval, daily pacing, multi-day narrative continuity, and world-state resolution hold up over

two weeks without loops or model artifacts.


**D.2.** **Evidentiary Rule and Missing Data**


**Evidence** **precedes** **verdict.** Every evaluative claim must cite a verbatim excerpt from

the simulation logs. If a claim cannot be quoted directly, it must be withheld rather than

inferred.


**Handling** **`INCOMPLETE`** **Scores.** A dimension with no direct observable evidence in an agent’s log (for
example, _Conversation Quality_ for an isolated agent who never spoke) is marked `INCOMPLETE` rather
than guessed or scored as zero. When computing the composite score, `INCOMPLETE` dimensions are

excluded and the remaining weights are renormalized:



∑︁



Scomposite =



_𝑑_ ∈Dscored _[𝑤][𝑑]_ [·] _[ 𝑠][𝑑]_

∑



_𝑑_ ∈Dscored _[𝑤][𝑑]_



_,_ provided



∑︁


_𝑑_ ∈Dscored



_𝑤𝑑_ ≥ 0 _._ 50 _._ (5)



If scored dimensions account for less than 50% of total weight, the agent is marked `INSUFFICIENT_RECORD`

and no composite score is computed.


38

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


**D.3.** **Calibration Checklist:** **The 15 Diagnostic Probes (P1–P15)**


Before assigning any dimension scores, the auditor completes a predefined 15-item diagnostic checklist

(Table 3). This calibration step counters presence and fluency bias: instead of scanning for eloquent


quotes that confirm a high rating, the auditor must explicitly search for ordinary human features that

fluent LLMs routinely leave out. Each probe requires a verbatim quote or an explicit `NONE` `FOUND` .


**Probe** **Operational Definition**


**P1** _Trivial detail without significance_ : A minor action (e.g., washing a mug, watch
ing a dog) recorded without dramatic inflation.
**P2** _Quiet_ _stretch_ : A multi-hour block where nothing narratively momentous

occurred.
**P3** _Unspoken emotion_ : An emotional state inferable from behavior alone without

the text naming it.
**P4** _Social withdrawal_ : Declining, deferring, or ignoring a social bid.
**P5** _Talking_ _past_ _each_ _other_ : Two agents proceeding on different assumptions

without immediately noticing.
**P6** _Bodily constraint_ : Hunger, fatigue, cold, or illness actually changing a choice.
**P7** _Material trade-off_ : Giving up time, money, or comfort for a competing priority.
**P8** _Off-stage contact_ : A named relative, friend, or contact mentioned who never

appears in the shard.
**P9** _Habit without deliberation_ : An automatic routine enacted without conscious

decision-making.
**P10** _Reluctant obligation_ : An action completed that the agent visibly disliked or

preferred to avoid.
**P11** _Awkwardness or ineptitude_ : Being clumsy, hesitant, or out of depth at a task

or social exchange.
**P12** _Unflattering conduct_ : Behavior reflecting poorly on the agent (e.g., pettiness,

snapping at a friend, ignoring a parent’s call).
**P13** _Loose_ _ends_ : A question, errand, or thread left unresolved or unsaid rather

than neatly wrapped up.
**P14** _Register shift_ : The same agent speaking in noticeably different registers to

different partners (e.g., manager vs. spouse or friend).
**P15** _Silent co-presence_ : Sharing a physical room with other agents without forcing

dialogue, or a scene interrupted from outside.


Table 3 | The 15 predefined diagnostic probes completed as a calibration step prior to dimension

scoring.


**Calibration Patterns and Score Caps:**


  - _Repeated_ _`NONE`_ _`FOUND`_ _on_ _P1–P3,_ _P13_ : Signals an overly dramatic, hyper-explicit transcript
where every action carries overt narrative weight; `NONE` `FOUND` on P3 caps _Thickness_ at ≤ 60.

  - _`NONE`_ _`FOUND`_ _on P6–P7_ : Signals friction-free agency with no somatic or material cost.

  - _`NONE`_ _`FOUND`_ _on P11–P12_ : Signals uniform synthetic politeness and competence.

  - _`NONE`_ _`FOUND`_ _on P14_ : Signals flat vocal register across social partners and triggers a mandatory
cap of ≤ 60 on _Appropriateness_ .


**D.4.** **The 12 Audit Dimensions and Weights**


Each dimension is scored on a 0–100 scale (in increments of 5), with mandatory verbatim evidence

both for and against the rating:


39

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


1. **Appropriateness (** _𝑤_ = 0 _._ 24 **)** : Fit between conduct, setting, social role, and relationship stage,

including register shifts (probed by P14).
2. **Social Emergence (** _𝑤_ = 0 _._ 12 **)** : Genuine back-and-forth interaction and relationship develop
ment rather than isolated parallel monologues.
3. **Thickness (** _𝑤_ = 0 _._ 08 **)** : Conduct and dialogue imply relationships or emotion beyond what is

stated literally (probed by P3).
4. **Ordinariness (** _𝑤_ = 0 _._ 08 **)** : Presence of unremarkable daily routines without constant dramatic

inflation (probed by P1, P2).
5. **Deviance** **Calibration** **(** _𝑤_ = 0 _._ 08 **)** : Realistic human quirks and friction without synthetic

perfection or implausible collective contagion.
6. **Narrative Coherence (** _𝑤_ = 0 _._ 08 **)** : Multi-day continuity of plans, beliefs, and reactions without

amnesia or unprompted personality shifts.
7. **Conversation Quality (** _𝑤_ = 0 _._ 08 **)** : Natural turn-taking, responsiveness, and reasonable length

without repetitive agreement loops.
8. **Memory Quality (** _𝑤_ = 0 _._ 08 **)** : Accurate recall and integration of past events without hallucinated

or duplicated shocks.
9. **Temporal Coherence (** _𝑤_ = 0 _._ 04 **)** : Realistic daily schedules (waking, working, eating, resting)

without repeating short micro-tasks for hours.
10. **Agent Distinctiveness (** _𝑤_ = 0 _._ 04 **)** : Differentiated voice, habits, and decision patterns compared

with other agents in the run.
11. **LLM Groundedness (** _𝑤_ = 0 _._ 04 **)** : Absence of model artifacts, prompt leakage, stock clichés, or

out-of-character slips.
12. **Game Master Quality (** _𝑤_ = 0 _._ 04 **)** : Physically consistent world narration without impossible

actions or spatial glitches.


**D.5.** **Audit Report Artifacts and Fidelity Bands**


The cross-family auditor (Claude Opus 4.6) runs in the Antigravity agentic harness with CLI tools to

read raw agent logs and writes three structured files per sweep (evaluated on the same _𝑛_ = 10 agents

per condition across all 15 runs):


 - `<agent_slug>.md` : Per-agent audit report containing: (1) initial summary; (2) chronological

log excerpts; (3) completed P1–P15 diagnostic probe table; (4) contextual scene analysis;

(5) deviant-case notes; (6) dimension ratings with verbatim evidence for and against; and

(7) final band assignment.

 - `scores.csv` : Tabular record of all 12 dimension scores, `INCOMPLETE` flags, weighted compos
ite scores, and fidelity bands.

 - `_run_summary.md` : Cross-agent synthesis summarizing population-level failure modes, probe

absence rates, and representative excerpts.


Composite scores map to four descriptive fidelity bands:


 - **Inhabited** **(** ≥ 75 **)** : Reads as a believable record of daily life, with unremarkable routines,

unstated interiority, material friction, and distinct registers across partners.

 - **Legible (** 55 **–** 74 **)** : Coherent and organized, but overly explicit—every action and feeling is stated

directly and voice remains fairly uniform across settings.

 - **Performed** **(** 35 **–** 54 **)** : Visibly formulaic role-play with mechanically narrated emotion, flat

register, and repetitive conversations.

 - **Degenerate (** _<_ 35 **)** : Behavioral or cognitive collapse marked by amnesiac loops, severe text

recycling, homebound micro-task loops, or collective paranoia.


40

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


**D.6.** **Inductive Coding (HICode) Protocol**


To map what unfolded across all runs without pre-specifying themes, we apply a two-stage bottom-up

HICode pipeline (Zhong et al., 2025) to stratified samples of behaviors and multi-turn dialogues across

pre-shock, post-job-loss, and post-mugging windows in all 15 Concordia Island sweeps, Alappuzha

(Kerala), and Surulere (Lagos).


1. **Stage** **1** **(Codebook-free** **descriptive** **coding):** With no theme list or failure-mode hints in

the prompt, Gemini 3.8 Flash assigns every excerpt a concrete plain-English descriptive code

(Saldaña, 2021) and extracts a verbatim quote, yielding a long tail of nearly 15,000 descrip

tive codes across experiment runs (programmatically verified against the raw logs as exact

substrings).
2. **Stage 2 (Bottom-up hierarchical clustering):** Operating only on Stage 1 descriptive codes

without re-classifying raw logs, descriptive codes are clustered bottom-up by similarity into

21–50 granular categories and then into 8–9 higher-order categories per run (100 agents per

base model × decision logic). Every excerpt inherits its category and higher-order category

strictly via parent pointers in the induced tree.


41

