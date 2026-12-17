# **Overall** **Model** **Logic** **Overall** **Inh/Leg/** **App**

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
