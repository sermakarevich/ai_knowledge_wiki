> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# D. Framework-Based Qualitative Auditing and Coding Protocol
**In one sentence:** Appendix D pairs an evidence-first, 12-dimension deductive audit with a 15-probe calibration checklist and a two-stage bottom-up HICode pipeline to evaluate simulated social worlds from exhaustive logs without relying on ungrounded LLM-as-a-judge ratings.
## Key points
- The automated pipelines cover Stage 1 (auditing raw logs against fidelity criteria) and Stage 2 (patterning/quantitizing across runs), leaving Stage 3 — reflexive, culturally situated interpretation — to human qualitative researchers and local community experts.
- The evidentiary rule is “Evidence precedes verdict”: every evaluative claim must cite a verbatim excerpt from the simulation logs, and a claim that cannot be quoted directly must be withheld rather than inferred.
- A dimension with no direct observable evidence is marked `INCOMPLETE` (not zero) and excluded with weights renormalized; if scored dimensions sum to less than 0.50 of total weight, the agent is `INSUFFICIENT_RECORD` and no composite is computed.
- The calibration checklist requires a verbatim quote or explicit `NONE FOUND` for each of 15 probes (P1–P15) before scoring, specifically to counter presence and fluency bias toward eloquent quotes.
- `NONE FOUND` on P3 (unspoken emotion) caps Thickness at ≤60, and `NONE FOUND` on P14 (register shift) triggers a mandatory cap of ≤60 on Appropriateness.
- The 12 audit dimensions are each scored 0–100 in increments of 5 with mandatory verbatim evidence both for and against the rating, weighted from 0.24 (Appropriateness) down to 0.04 (Temporal Coherence, Agent Distinctiveness, LLM Groundedness, Game Master Quality); weights sum to 1.00.
- Composite scores map to four fidelity bands: Inhabited (≥75), Legible (55–74), Performed (35–54), and Degenerate (<35).
- HICode Stage 1 (Gemini 3.8 Flash, no theme list) produced nearly 15,000 descriptive codes verified as exact substrings of raw logs, and Stage 2 clustered them into 21–50 granular and 8–9 higher-order categories per run (100 agents per base model × decision logic).

---
## D.1. Methodological Grounding and Scope

Evaluating the behavioral fidelity of a simulated social world is a different epistemic activity from human ethnography: simulations produce an exhaustive post-hoc archive of every action, dialogue, and private reflection, rather than primary observations through embodied fieldwork. To evaluate these archives systematically without ungrounded LLM-as-a-judge ratings (Dubois et al., 2024; Wang et al., 2024a), the protocol pairs two automated pipelines grounded in deductive qualitative content analysis (Hsieh and Shannon, 2005; Schreier, 2014), framework-based qualitative analysis of LLM outputs (Amirova et al., 2024), a priori evaluative coding (Saldaña, 2021), systematic social observation (Bales, 1950; Sampson and Raudenbush, 1999), and computational grounded theory (Nelson, 2020).

Qualitative inquiry over synthetic social worlds spans three stages: (1) qualitative auditing of raw logs against predefined fidelity criteria; (2) patterning and quantitizing (Sandelowski et al., 2009) across runs to surface emergent dynamics and failure modes; and (3) reflexive, culturally situated interpretation. The automated pipelines cover Stages 1 and 2.

The 12 deductive audit dimensions draw on four core concepts:

1. **Logic of Appropriateness** (Leibo et al., 2024; March and Olsen, 2011): whether conduct fits situated institutional roles and relationships — *“What kind of situation is this, what kind of person am I, and what does someone like me do here?”*
2. **Thick Generative Modeling** (Kommers et al., 2025): whether simulated actions and dialogue are rich enough to imply relationships, shared codes, and unstated meanings beyond the literal text.
3. **Everyday Interaction Order** (Goffman et al., 1959; Shanahan et al., 2023): whether agents sustain ordinary, unremarkable routines, natural turn-taking, and distinct social registers rather than treating every minor moment as dramatic or speaking in a single formal voice.
4. **Longitudinal Simulation Fidelity** (Park et al., 2023; Vezhnevets et al., 2023): whether memory retrieval, daily pacing, multi-day narrative continuity, and world-state resolution hold up over two weeks without loops or model artifacts.

## D.2. Evidentiary Rule and Missing Data

**Evidence precedes verdict.** Every evaluative claim must cite a verbatim excerpt from the simulation logs. If a claim cannot be quoted directly, it must be withheld rather than inferred.

A dimension with no direct observable evidence in an agent's log — for example, Conversation Quality for an isolated agent who never spoke — is marked `INCOMPLETE` rather than guessed or scored as zero. When computing the composite score, `INCOMPLETE` dimensions are excluded and the remaining weights are renormalized:

$$S_{composite} = \frac{\sum_{d \in D_{scored}} w_d \cdot s_d}{\sum_{d \in D_{scored}} w_d}, \quad \text{provided } \sum_{d \in D_{scored}} w_d \geq 0.50 \quad (5)$$

If scored dimensions account for less than 50% of total weight, the agent is marked `INSUFFICIENT_RECORD` and no composite score is computed.

## D.3. Calibration Checklist: The 15 Diagnostic Probes (P1–P15)

Before assigning any dimension scores, the auditor completes a predefined 15-item diagnostic checklist (Table 3). This calibration step counters presence and fluency bias: instead of scanning for eloquent quotes that confirm a high rating, the auditor must explicitly search for ordinary human features that fluent LLMs routinely leave out. Each probe requires a verbatim quote or an explicit `NONE FOUND`.

| Probe | Operational Definition |
|---|---|
| **P1** | *Trivial detail without significance*: a minor action (e.g., washing a mug, watching a dog) recorded without dramatic inflation. |
| **P2** | *Quiet stretch*: a multi-hour block where nothing narratively momentous occurred. |
| **P3** | *Unspoken emotion*: an emotional state inferable from behavior alone without the text naming it. |
| **P4** | *Social withdrawal*: declining, deferring, or ignoring a social bid. |
| **P5** | *Talking past each other*: two agents proceeding on different assumptions without immediately noticing. |
| **P6** | *Bodily constraint*: hunger, fatigue, cold, or illness actually changing a choice. |
| **P7** | *Material trade-off*: giving up time, money, or comfort for a competing priority. |
| **P8** | *Off-stage contact*: a named relative, friend, or contact mentioned who never appears in the shard. |
| **P9** | *Habit without deliberation*: an automatic routine enacted without conscious decision-making. |
| **P10** | *Reluctant obligation*: an action completed that the agent visibly disliked or preferred to avoid. |
| **P11** | *Awkwardness or ineptitude*: being clumsy, hesitant, or out of depth at a task or social exchange. |
| **P12** | *Unflattering conduct*: behavior reflecting poorly on the agent (e.g., pettiness, snapping at a friend, ignoring a parent's call). |
| **P13** | *Loose ends*: a question, errand, or thread left unresolved or unsaid rather than neatly wrapped up. |
| **P14** | *Register shift*: the same agent speaking in noticeably different registers to different partners (e.g., manager vs. spouse or friend). |
| **P15** | *Silent co-presence*: sharing a physical room with other agents without forcing dialogue, or a scene interrupted from outside. |

Table 3 | The 15 predefined diagnostic probes completed as a calibration step prior to dimension scoring.

**Calibration Patterns and Score Caps:**

- Repeated `NONE FOUND` on P1–P3, P13: signals an overly dramatic, hyper-explicit transcript where every action carries overt narrative weight; `NONE FOUND` on P3 caps *Thickness* at ≤60.
- `NONE FOUND` on P6–P7: signals friction-free agency with no somatic or material cost.
- `NONE FOUND` on P11–P12: signals uniform synthetic politeness and competence.
- `NONE FOUND` on P14: signals flat vocal register across social partners and triggers a mandatory cap of ≤60 on *Appropriateness*.

## D.4. The 12 Audit Dimensions and Weights

Each dimension is scored on a 0–100 scale (in increments of 5), with mandatory verbatim evidence both for and against the rating:

| # | Dimension | Weight | Definition |
|---|---|---:|---|
| 1 | **Appropriateness** | 0.24 | Fit between conduct, setting, social role, and relationship stage, including register shifts (probed by P14). |
| 2 | **Social Emergence** | 0.12 | Genuine back-and-forth interaction and relationship development rather than isolated parallel monologues. |
| 3 | **Thickness** | 0.08 | Conduct and dialogue imply relationships or emotion beyond what is stated literally (probed by P3). |
| 4 | **Ordinariness** | 0.08 | Presence of unremarkable daily routines without constant dramatic inflation (probed by P1, P2). |
| 5 | **Deviance Calibration** | 0.08 | Realistic human quirks and friction without synthetic perfection or implausible collective contagion. |
| 6 | **Narrative Coherence** | 0.08 | Multi-day continuity of plans, beliefs, and reactions without amnesia or unprompted personality shifts. |
| 7 | **Conversation Quality** | 0.08 | Natural turn-taking, responsiveness, and reasonable length without repetitive agreement loops. |
| 8 | **Memory Quality** | 0.08 | Accurate recall and integration of past events without hallucinated or duplicated shocks. |
| 9 | **Temporal Coherence** | 0.04 | Realistic daily schedules (waking, working, eating, resting) without repeating short micro-tasks for hours. |
| 10 | **Agent Distinctiveness** | 0.04 | Differentiated voice, habits, and decision patterns compared with other agents in the run. |
| 11 | **LLM Groundedness** | 0.04 | Absence of model artifacts, prompt leakage, stock clichés, or out-of-character slips. |
| 12 | **Game Master Quality** | 0.04 | Physically consistent world narration without impossible actions or spatial glitches. |

## D.5. Audit Report Artifacts and Fidelity Bands

The cross-family auditor (Claude Opus 4.6) runs in the Antigravity agentic harness with CLI tools to read raw agent logs and writes three structured files per sweep, evaluated on the same *n* = 10 agents per condition across all 15 runs:

- `<agent_slug>.md`: per-agent audit report containing (1) initial summary; (2) chronological log excerpts; (3) completed P1–P15 diagnostic probe table; (4) contextual scene analysis; (5) deviant-case notes; (6) dimension ratings with verbatim evidence for and against; and (7) final band assignment.
- `scores.csv`: tabular record of all 12 dimension scores, `INCOMPLETE` flags, weighted composite scores, and fidelity bands.
- `_run_summary.md`: cross-agent synthesis summarizing population-level failure modes, probe absence rates, and representative excerpts.

Composite scores map to four descriptive fidelity bands:

| Band | Score | Description |
|---|---|---|
| **Inhabited** | ≥75 | Reads as a believable record of daily life, with unremarkable routines, unstated interiority, material friction, and distinct registers across partners. |
| **Legible** | 55–74 | Coherent and organized, but overly explicit — every action and feeling is stated directly and voice remains fairly uniform across settings. |
| **Performed** | 35–54 | Visibly formulaic role-play with mechanically narrated emotion, flat register, and repetitive conversations. |
| **Degenerate** | <35 | Behavioral or cognitive collapse marked by amnesiac loops, severe text recycling, homebound micro-task loops, or collective paranoia. |

## D.6. Inductive Coding (HICode) Protocol

To map what unfolded across all runs without pre-specifying themes, a two-stage bottom-up HICode pipeline (Zhong et al., 2025) is applied to stratified samples of behaviors and multi-turn dialogues across pre-shock, post-job-loss, and post-mugging windows in all 15 Concordia Island sweeps, Alappuzha (Kerala), and Surulere (Lagos).

1. **Stage 1 (Codebook-free descriptive coding):** With no theme list or failure-mode hints in the prompt, Gemini 3.8 Flash assigns every excerpt a concrete plain-English descriptive code (Saldaña, 2021) and extracts a verbatim quote, yielding a long tail of nearly 15,000 descriptive codes across experiment runs (programmatically verified against the raw logs as exact substrings).
2. **Stage 2 (Bottom-up hierarchical clustering):** Operating only on Stage 1 descriptive codes without re-classifying raw logs, descriptive codes are clustered bottom-up by similarity into 21–50 granular categories and then into 8–9 higher-order categories per run (100 agents per base model × decision logic). Every excerpt inherits its category and higher-order category strictly via parent pointers in the induced tree.

**Covers:** Appendix D, sections D.1–D.6 (source pp. 38–41 in chunk).
