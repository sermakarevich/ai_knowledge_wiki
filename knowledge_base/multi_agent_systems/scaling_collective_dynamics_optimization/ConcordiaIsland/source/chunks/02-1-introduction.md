# **1. Introduction**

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
