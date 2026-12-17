# **D. Framework-Based Qualitative Auditing and Coding Protocol**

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
