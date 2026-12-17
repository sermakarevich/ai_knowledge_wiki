> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 3. Methods
**In one sentence:** Concordia Island runs 100 text-grounded agents in a Game-Master-controlled world advancing in 120-minute ticks, compares three decision logics from minimal generation to affective scaffolding, generates personas and psychometric measures under controlled shocks, and evaluates behaviour with a deductive audit plus bottom-up inductive coding.
## Key points
- Simulations are built in Concordia (Vezhnevets et al., 2023), an open-ended multi-agent framework grounding physical, social, and temporal space purely through text, with a centralized Game Master that tracks coordinates and filters observations by co-location to prevent cross-space information leakage.
- Time advances in discrete 120-minute ticks — 8 per simulated day, 7:00 AM–11:00 PM — and in each tick co-located agents receive observations, retrieve context-sensitive associative memories, and produce actions or multi-turn dialogues.
- The main factorial experiments use a fixed population of _N_ = 100 Midwestern U.S.–inspired personas, run across five parallel 20-agent shards in an accessible Python engine for reproducibility on modest compute.
- Two exogenous Day 6 shock schedules each target 50% of the population: Job Loss (AI workplace automation revoking access, a chronic identity shock) and Mugging (phone stolen in a street incident, an acute time-limited stressor), yielding within-subject and between-subject contrasts.
- Three decision logics share an associative memory bank but differ cognitively: Minimal agents act directly with no deliberation, Rational Choice agents deliberate through Situation Assessment → Option Enumeration → Utility Selection, and Enacted Self Agents (ESA) add five affective/self stages.
- Personas are synthesized in four stages — quasi-Monte Carlo trait sampling across 10 psychological axes with Sobol sequences, worldview synthesis, formative memory seeding, and demographic grounding from empirical regional distributions.
- Psychometric instruments operate non-causally (`save_to_memory=False`): ESM measures run twice daily (every 4 ticks), and the BFI-2, SWLS, GHQ-12, MEMS, Daily Journal Reflection, and AI Attitudes Survey run once per simulated day.
- Qualitative analysis pairs deductive framework-based auditing (Claude Opus 4.6, a 15-item calibration checklist, then 12 dimensions scored 0–100 only with verbatim evidence) with bottom-up HICode inductive coding, because one 100-agent run produces tens of thousands of actions and 6–11 GB of logs.
---
## 3.1. The Concordia Island Simulation Environment

Simulations are built in Concordia (Vezhnevets et al., 2023), an open-ended multi-agent framework “grounding physical, social, and temporal space purely through text.”

Concordia Island comprises:

- residential tiers, from working-class apartments to private estates;
- institutional workplaces; and
- shared civic locations: town square, markets, cafés, clinics, community centers, and places of worship.

A centralized Game Master tracks agent coordinates and filters observations by co-location, preventing cross-space information leakage. Time advances in discrete 120-minute ticks (8 per simulated day, 7:00 AM–11:00 PM); in each tick co-located agents receive observations, retrieve context-sensitive associative memories, and produce actions or multi-turn dialogues.

### Population, maps, and extensions

The main factorial experiments use a fixed population of _N_ = 100 Midwestern U.S.–inspired personas on Concordia Island, run across five parallel 20-agent shards in the authors' accessible Python engine for reproducibility on modest compute.

Beyond this default setting, the environment supports different maps:

- a real Midwestern U.S. town (Brecksville, Ohio); and
- culturally distinct towns and personas — Alappuzha, Kerala (India) and Surulere, Lagos (Nigeria) (Appendix A).

The India and Nigeria experiments also enable modular extensions: an optional household economy with a nightly marketplace, scheduled social mechanics, and a distributed runtime in which all 100 agents co-inhabit a single shared world.

### Day 6 exogenous shocks

To evaluate psychological perturbation, the authors implement two exogenous Day 6 shock schedules, each targeting 50% of the population to yield within-subject (pre- vs. post-shock) and between-subject (shocked vs. control) contrasts:

| Shock | What happens | Modelled as |
|---|---|---|
| **Job Loss** | AI-driven workplace automation delivers termination notices and revokes workplace access to half of the workforce | a chronic identity shock |
| **Mugging** | Half of the agents have their phone stolen in a street incident | an acute, time-limited stressor |

The chunk's Figure 2 caption reads: “Longitudinal SWLS trajectories under exogenous shocks (Gemma 4). **A** Job Loss; **B** Mugging. Thick solid lines: intervention conditions; thin dashed lines of matching hue: controls. Bands are ±1 SEM. Red dotted line marks the shock on Day 6.” No image file is referenced in this chunk, so no figure is embedded here.

## 3.2. Agent Decision Logics

Three decision logics are evaluated, spanning “unreflective zero-shot generation to deliberate rational choice to full affective scaffolding.” All share an associative memory bank but differ in the cognitive operations mediating observation and action:

| Logic | Mechanism |
|---|---|
| **Minimal agents** | Act directly on their persona prompt, a rolling window of recent observations, and the clock tick, with no situation assessment, reflection, or deliberation. |
| **Rational Choice agents** | Formalize logic-of-consequence deliberation through three stages: _Situation Assessment_, _Option Enumeration_ of feasible candidate actions, and _Utility Selection_ maximizing explicit occupational and personal goals. |
| **Enacted Self Agents (ESA)** | Implement the logic of appropriateness (March and Olsen, 2011) paired with cognitively inspired components through five stages (below). |

ESA's five stages are:

1. _Working Memory_: transient buffer of active context between observation and long-term memory;
2. _Emotion Experience_: appraisal of situational significance into a continuous affective state;
3. _Emotion Expression_: aligning outward action with internal affect;
4. _Self-Perception_: “What kind of person is _Name_ ?”; and
5. _Situation Perception_: “What kind of situation is this?”.

## 3.3. Persona Generation

Personas are synthesized via a four-stage pipeline building on Paglieri et al. (2026):

1. _Quasi-Monte Carlo trait sampling_ across 10 psychological axes — the Big Five (Soto and John, 2017) plus locus of control, social trust, religiosity, technology stance, and community orientation — using Sobol sequences (Sobol', 1967) for uniform hypercube coverage;
2. _Worldview synthesis_, a chain-of-thought expansion of the coordinate into a personal narrative, belief system, and habitual reaction style;
3. _Formative memory seeding_, generating a chronological trajectory of developmental memories; and
4. _Demographic grounding_, assigning name, age, household tier, and workplace from empirical regional distributions.

## 3.4. Psychometric Instrumentation

All instruments operate non-causally (`save_to_memory=False`), logging responses without feeding back into the memory stream.

| Cadence | Instruments |
|---|---|
| Twice daily (every 4 ticks) | Experience Sampling Method (ESM) _Monologue_ (free-text momentary interiority) and _ESM Affect Lexicon_ (46 items, 1–7 Likert, 9 affective dimensions) |
| Once per simulated day | Big Five Inventory-2 (BFI-2) (Soto and John, 2017); Satisfaction with Life Scale (SWLS) (Diener et al., 1985); 12-item General Health Questionnaire (GHQ-12) (Goldberg and Williams, 1991); Multidimensional Existential Meaning Scale (MEMS) (George and Park, 2017); _Daily Journal Reflection_ (saved to memory in ESA only, modeling autobiographical consolidation); and _AI Attitudes Survey_ |

Item wordings and scales are in Appendix C.

## 3.5. Qualitative Analysis

A single 100-agent simulation generates tens of thousands of actions, dialogues, and reflections (6–11 GB of logs), far too large for manual inspection. To evaluate behavioral fidelity systematically “without falling into ungrounded LLM-as-a-judge ratings,” the authors pair two complementary automated pipelines grounded in qualitative content analysis (Amirova et al., 2024; Hsieh and Shannon, 2005), systematic social observation (Sampson and Raudenbush, 1999), and inductive coding (Saldaña, 2021; Zhong et al., 2025) (Appendix D).

### Framework-based qualitative auditing (deductive)

A cross-family auditor (Claude Opus 4.6) operates inside the Antigravity agentic harness, afforded the ability to write detailed reports on each agent across runs (_n_=10 identical agents used per condition). The chunk warns that conventional LLM-as-judges “routinely mistake surface textual fluency for situated competence, for example blindly preferring verbose outputs or hallucinating ratings” (Dubois et al., 2024; Wang et al., 2024a).

With CLI tools for inspecting raw agent logs and a filesystem for writing structured reports, the auditor follows a two-step workflow:

1. **Calibration first.** Before assigning any scores, it fills out a predefined 15-item diagnostic checklist designed to surface common LLM blind spots — for example, whether an agent ever goes through an unremarkable routine without turning it into drama, shifts their tone between talking to their spouse vs. their boss, or shows emotion indirectly instead of announcing every feeling out loud (P1–P15; Appendix D).
2. **Evidence-bound scoring.** Only after completing this checklist does it score each of the 12 dimensions (0–100), under a strict evidence rule where every rating must cite verbatim log excerpts or be withheld as `INCOMPLETE`.

The 12 dimensions span three facets of behavioral fidelity:

| Facet | Dimensions |
|---|---|
| **Social and cultural fidelity** | _Appropriateness_ (fit to situated roles, norms, and social registers (Leibo et al., 2024)); _Social Emergence_ (genuine unscripted interpersonal dynamics rather than parallel monologues); _Thickness_ (implied relational and emotional meaning beyond what is stated literally (Geertz and Darnton, 1973; Kommers et al., 2025)); _Ordinariness_ (unremarkable daily routines without constant dramatic inflation (Sacks, 1984)); and _Deviance Calibration_ (plausible human friction and quirks without synthetic perfection or implausible collective contagion) |
| **Longitudinal identity and coherence** | _Narrative Coherence_ (multi-day continuity of plans, beliefs, and reactions); _Temporal Coherence_ (realistic daily pacing across ticks and days without getting stuck in micro-task loops); and _Agent Distinctiveness_ (differentiated voices, habits, and decision patterns across personas) |
| **Simulation and language mechanics** | _Conversation Quality_ (natural turn-taking and responsiveness without repetitive agreement loops); _Memory Quality_ (accurate recall and integration of past events); _LLM Groundedness_ (absence of model artifacts, stock clichés, or out-of-character slips); and _Game Master Quality_ (physically consistent world narration and spatial resolution) |

Weighted dimension scores combine into a 0–100 composite, renormalized over any dimensions marked `INCOMPLETE` for lack of observable evidence (requiring ≥ 50% of total weight to score). Composites map onto four fidelity bands:

| Band | Composite | Reading |
|---|---|---|
| _Inhabited_ | ≥ 75 | reading like a lived human life with unremarkable routines, unspoken interiority, and genuine friction |
| _Legible_ | 55–74 | coherent and articulate but overly transparent, with every micro-action carrying explicit narrative meaning |
| _Performing_ | 35–54 | visibly enacting a role from the outside with flat register and mechanically narrated emotion |
| _Degenerate_ | < 35 | marked by cognitive or behavioral collapse into loops, verbal tics, or collective paranoia |

Full rubric anchors, weights, and probe-triggered score caps are in Appendix D.

### Bottom-up inductive coding

To map what actually unfolded without imposing categories upfront, the authors apply a two-stage hierarchical inductive coding pipeline (HICode; Zhong et al., 2025) across stratified samples of behaviors and multi-turn dialogues covering pre-shock, post-job-loss, and post-mugging windows for all 15 conditions, as well as the full conversation corpora from the cross-cultural Alappuzha (Kerala) and Surulere (Lagos) runs.

- **Stage 1 (codebook-free open coding):** Gemini 3.8 Flash assigns every excerpt a concise descriptive code (Saldaña, 2021) and extracts a verbatim quote with no theme list or failure-mode hints in the prompt.
- **Stage 2:** Those descriptive codes are clustered bottom-up by similarity into granular categories and higher-order categories separately per run (all 100 agents per base model × decision logic), so that emergent routines, coping patterns, and model-specific failure modes surface directly from the data.

**Covers:** Section 3 “Methods” (§§3.1–3.5) — simulation environment, agent decision logics, persona generation, psychometric instrumentation, and qualitative analysis.
