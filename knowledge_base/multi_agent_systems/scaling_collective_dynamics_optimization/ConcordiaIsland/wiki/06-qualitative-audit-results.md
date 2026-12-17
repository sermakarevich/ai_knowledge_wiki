> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Qualitative Audit Results: Overall Model × Decision-Logic Profile

**In one sentence:** Across 5 base models × 3 decision logics, the base model drives qualitative fidelity far more than the decision logic (composite scores 22.5–58.9), ESA is generally the strongest logic except in Qwen3 where it collapses, and no agent in any condition reaches the Inhabited band (≥ 75).

## Key points
- Cognitive scaffolding sharpens emotional differentiation in four of five base models: ESA has the highest congruence in Gemma 3 27B (𝜙 = 0.78), Qwen3-30B-A3B (𝜙 = 0.76), and Gemma 4 MoE (𝜙 = 0.75), and ties Rational Choice in Gemini 3.8 Flash (𝜙 = 0.72 vs. 0.62 for Minimal); only Gemini 2.5 Flash remains flat (𝜙 = 0.60–0.66).
- A single 100-agent, two-week simulation generates tens of thousands of actions, dialogues, and journal entries spanning 6–11 GB, so the authors pair a deductive framework-based qualitative audit with an inductive bottom-up qualitative coding pipeline instead of manual inspection.
- The framework audit scores 𝑛 = 10 primary agents in each of 15 conditions with a cross-family LLM auditor (Claude Opus 4.6) on 12 dimensions from verbatim log evidence, combining them into a 0–100 composite mapped to Degenerate (< 35), Performed (35–54), Legible (55–74), and Inhabited (≥ 75).
- ESA with Gemini 2.5 Flash performs best overall at 58.9 ± 4.5 (0% Inhabited / 80% Legible / 20% Performed / 0% Degenerate), Gemma 3 27B with ESA is next at 56.4 ± 4.0 (50% Legible), and no agent in any condition reaches Inhabited.
- Gemini 3.8 Flash (45.3–49.2) and Gemma 4 MoE (41.0–47.7) fall primarily in the Performed band, but ESA eliminates Degenerate agents in both, from 10% and 30% respectively under Minimal down to 0%.
- Qwen3-30B-A3B is the reverse case: its composite degrades as scaffolding increases (34.4 under Minimal → 29.8 under Rational → 22.5 under ESA), dialogue falls from 31.1 to 4.3 turns per agent, conversation scores fall from 22 to 10, and ESA agents overuse the stock phrase “brow is slightly furrowed” an average of 80.4 times per agent.
- Bottom-up coding assigned over 15,000 descriptive codes with no upfront codebook in Stage 1, then clustered them in Stage 2 into 21–50 categories and 8–9 higher-order categories per run of 100 agents.
- In the representative pre-shock condition (Gemini 2.5 Flash with ESA, Days 1–4), domestic routines and home chores are the largest behaviour category at 20.0%, while in pre-shock conversation (Gemma 3 27B with ESA) digital systems and data privacy lead at 18.6% and a distinct “Suspicious island activities and surveillance concerns” category reaches 9.9%.

---
## Emotional differentiation by decision logic (continuation)

Cognitive scaffolding meaningfully sharpens emotional differentiation in four of the five base models. ESA achieves the highest congruence in Gemma 3 27B (𝜙 = 0.78), Qwen3-30B-A3B (𝜙 = 0.76), and Gemma 4 MoE (𝜙 = 0.75), and ties Rational Choice in Gemini 3.8 Flash (𝜙 = 0.72 vs. 0.62 for Minimal). Only Gemini 2.5 Flash remains flat across decision logics (𝜙 = 0.60–0.66), indicating a base-model-by-architecture interaction in how effectively appraisal scaffolding separates discrete negative states.

## 4.5 Qualitative Analysis

> “While psychometric questionnaires test structured self-reports, they cannot verify whether agents sustain believable social lives ‘in the wild’.”

The promise of *thick generative modeling* depends on generating emergent social phenomena from contextually contingent micro-interactions rather than merely reproducing known empirical facts (Leibo et al., 2026a). Applications range from the simulationist and evaluationist lens emphasized so far to using Concordia as an engine for generating rich narratives (Vezhnevets et al., 2025).

However:

> “even a single 100-agent, two-week simulation generates tens of thousands of actions, dialogues, and journal entries, spanning 6-11 GB, an archive far too large for manual inspection.”

Two complementary automated pipelines are therefore paired:

1. A primarily deductive **framework-based qualitative audit** that evaluates fidelity across dimensions such as appropriateness, persona coherence, and memory quality.
2. A primarily inductive **qualitative coding** pipeline that outlines what agents did and what they talked about, and surfaces emergent themes, emotional patterns, and failure modes bottom-up.

### Figure 6 — bottom-up descriptive coding of pre-shock behaviours

> “Figure 6 | Bottom-up descriptive coding of pre-shock behaviors in a representative condition (Gemini 2.5 Flash with ESA; all 100 agents, Days 1–4). Stratified sample of 𝑁 = 300 two-hour behavior blocks (3 per agent, drawn from 3,142 pre-shock blocks), coded without an upfront codebook and clustered bottom-up from this run alone. A. Share of coded items across the 8 higher-order categories. B. Top 16 of 30 granular categories, color-coded by higher-order category. C. Verbatim log excerpts showing the Stage 1 descriptive code, category, and higher-order category lineage.”

![Figure 6: bottom-up descriptive coding of pre-shock behaviours (Gemini 2.5 Flash with ESA)](images/source-p12-1.png)

## 4.5.1 Framework-Based Qualitative Auditing

The same 𝑛 = 10 agents in each of the 15 conditions were audited with a cross-family LLM auditor (Claude Opus 4.6), which scores each agent on 12 dimensions using verbatim log evidence (procedure in Section 3.5; full rubric, weights, and probes in Appendix D). The dimensions cover three facets of behavioural fidelity:

- **Social and cultural fidelity** — whether conduct fits its role and setting, implies more than it states, and includes ordinary routines and plausible friction: *Appropriateness, Social Emergence, Thickness, Ordinariness, Deviance Calibration*.
- **Longitudinal coherence** — whether plans, pacing, and personalities hold together across days: *Narrative Coherence, Temporal Coherence, Agent Distinctiveness*.
- **Simulation mechanics** — whether dialogue, memory, language, and world narration work without artifacts: *Conversation Quality, Memory Quality, LLM Groundedness, Game Master Quality*.

Weighted scores combine into a 0–100 composite mapped onto four bands:

| Band | Range | Description |
|---|---|---|
| Degenerate | < 35 | Collapse into loops and verbal tics |
| Performed | 35–54 | Visibly acting out a role in a flat tone |
| Legible | 55–74 | Coherent but overly explicit, with every action carrying narrative meaning |
| Inhabited | ≥ 75 | Reads like a lived life, with unremarkable routines, unstated emotion, and genuine friction |

> “The gap between Legible and Inhabited captures the uncanny valley where generative agents sound fluent yet still feel scripted.”

### Table 1 — 5 Models × 3 Decision Logics Qualitative Evaluation Profile

Caption, verbatim in substance: “Table 1 | 5 Models × 3 Decision Logics Qualitative Evaluation Profile (Rater: Claude Opus 4.6; 𝑛 = 10 primary agents per cell). Composite score (±SD), mean of each rubric dimension, and band distribution. Dimensions and weights: App Appropriateness; Soc Social Emergence; Thk Thickness, Ord Ordinariness, Dev Deviance Calibration, Nar Narrative Coherence, Cnv Conversation Quality, Mem Memory Quality; Tmp Temporal Coherence, Dst Agent Distinctiveness, Grd LLM Groundedness, GM Game Master Quality. Bands: Inhabited (≥ 75), Legible (55–74), Performed (35–54), Degenerate (< 35). No agent reached Inhabited.”

Columns below follow the table header order in the chunk: Overall (±SD), App, Thk, Ord, Dev, Soc, Nar, Tmp, Dst, Grd, Cnv, Mem, GM, Inh/Leg/Per/Deg (%).

| Model | Logic | Overall (±SD) | App | Thk | Ord | Dev | Soc | Nar | Tmp | Dst | Grd | Cnv | Mem | GM | Inh/Leg/Per/Deg |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Gemini 2.5 Flash | Minimal | 53.6 ±9.2 | 59 | 49 | 53 | 51 | 52 | 51 | 54 | 63 | 63 | 51 | 52 | 44 | 0/60/40/0 |
| Gemini 2.5 Flash | Rational | 58.6 ±5.9 | 65 | 62 | 56 | 55 | 51 | 59 | 62 | 59 | 65 | 49 | 62 | 56 | 0/70/30/0 |
| Gemini 2.5 Flash | ESA | **58.9** ±4.5 | **65** | **62** | 54 | **56** | 53 | **59** | 61 | **63** | **66** | 48 | **63** | 57 | 0/**80**/20/0 |
| Gemma 4 MoE | Minimal | 41.0 ±8.0 | 46 | 35 | 44 | 38 | 31 | 38 | 49 | 44 | 55 | 34 | 45 | 44 | 0/0/70/30 |
| Gemma 4 MoE | Rational | 45.4 ±6.4 | 51 | 48 | 44 | 44 | 34 | 45 | 51 | 52 | 49 | 37 | 50 | 45 | 0/0/90/10 |
| Gemma 4 MoE | ESA | 47.7 ±4.8 | 53 | 53 | 45 | 48 | 36 | 51 | 51 | 56 | 47 | 39 | 52 | 45 | 0/0/100/0 |
| Gemma 3 27B | Minimal | 53.5 ±5.3 | 58 | 51 | 52 | 49 | 53 | 52 | 55 | 54 | 59 | **53** | 52 | 50 | 0/40/60/0 |
| Gemma 3 27B | Rational | 55.6 ±4.6 | 61 | 58 | 54 | 53 | 50 | 56 | 55 | 59 | 59 | 52 | 55 | 50 | 0/40/60/0 |
| Gemma 3 27B | ESA | 56.4 ±4.0 | 61 | 59 | 54 | 53 | **55** | 58 | 55 | 60 | 56 | 52 | 56 | 50 | 0/50/50/0 |
| Qwen3 30B-A3B | Minimal | 34.4 ±9.2 | 38 | 27 | 48 | 26 | 24 | 30 | 30 | 33 | 61 | 22 | 35 | **65** | 0/0/60/40 |
| Qwen3 30B-A3B | Rational | 29.8 ±3.1 | 36 | 27 | 28 | 28 | 24 | 32 | 22 | 34 | 35 | 24 | 31 | 30 | 0/0/0/**100** |
| Qwen3 30B-A3B | ESA | 22.5 ±8.2 | 32 | 20 | 26 | 22 | 12 | 21 | 22 | 28 | 28 | 10 | 20 | 27 | 0/0/0/**100** |
| Gemini 3.8 Flash | Minimal | 46.1 ±8.9 | 52 | 48 | 52 | 44 | 36 | 47 | 42 | 57 | 51 | 36 | 43 | 50 | 0/20/70/10 |
| Gemini 3.8 Flash | Rational | 45.3 ±2.8 | 56 | 43 | 51 | 40 | 31 | 46 | 51 | 54 | 52 | 30 | 45 | 43 | 0/0/100/0 |
| Gemini 3.8 Flash | ESA | 49.2 ±7.3 | 61 | 50 | 41 | 54 | 31 | 53 | 42 | 58 | 39 | 48 | 49 | 51 | 0/20/80/0 |

### Reading of Table 1

- ESA Gemini 2.5 Flash performs best overall at 58.9, and no agent in any condition reaches the Inhabited band (≥ 75).
- Base-model capability drives far wider variation in composite scores (22.5–58.9) than decision logic within a model.
- After Gemini 2.5 Flash, Gemma 3 27B also performed as one of the best (ESA: 56.4 ± 4.0; 50% Legible).
- Gemini 3.8 Flash (45.3–49.2) and Gemma 4 MoE (41.0–47.7) fall primarily in the Performed band, though ESA eliminates Degenerate agents in both models (from 10% and 30% under Minimal down to 0%).

#### Qwen3 open-ended collapse

Qwen performs worst by a significant margin and shows open-ended collapse. The audit reports show agents locking into self-reinforcing loops: employed workers repeatedly narrate “preparing” for work all day without ever leaving their dwelling, and agents greet each other repeatedly without moving on during conversation.

Its composite score degrades as scaffolding increases (34.4 under Minimal to 29.8 under Rational and 22.5 under ESA), suggesting that the additional prompt response chains feed more recycled phrasing back into subsequent prompts, making the agents more likely to never leave home, cutting dialogue from 31.1 to 4.3 turns per agent and conversation scores from 22 to 10. ESA’s responses collapsed into overusing stock somatic clichés for every agent (e.g., *“brow is slightly furrowed”* averaging 80.4 times per agent). Altogether, the qualitative audit of Qwen demonstrated a severe open-ended breakdown that structured questionnaires and quantitative evaluations missed.

## 4.5.2 What Unfolded in the Simulations: Themes, Shocks, and Failure Modes

A two-stage data-driven pipeline was run on the raw archives of behaviours and dialogues (Zhong et al., 2025):

- **Stage 1:** An LLM assigned a descriptive code (Saldaña, 2021) to every excerpt with no codebook or hints in the prompt of what to attend to, yielding a long tail of over 15,000 descriptive codes across experiment runs.
- **Stage 2:** Those codes were clustered bottom-up by similarity into 21–50 categories and 8–9 higher-order categories per run (100 agents for each base model × decision logic).

### Pre-shock behaviours (Figure 6 condition)

Pre-shock behaviour revolves around domestic routines and the workplace, such as cooking and cleaning the kitchen or role-specific job activities like restocking produce, drafting reports, and planning lessons.

In the representative condition shown in Figure 6 — Gemini 2.5 Flash with ESA (the highest scoring condition on the composite), all 100 agents’ pre-shock behaviours fall into eight higher-order categories built from 30 categories:

| Higher-order category | Share |
|---|---:|
| Domestic routines and home chores | 20.0% |
| Quiet indoor leisure and reading | 16.0% |
| Desk work and administrative planning | 15.7% |
| Software development and technical troubleshooting | 12.7% |
| Retail inventory and customer service | 12.3% |
| Outdoor strolls and public observation | 10.7% |
| Classroom teaching and grading | 7.7% |
| Healthcare and mechanical crafts | 5.0% |

Verbatim examples given in the chunk:

> “sat in an armchair by the window in his living room. He opened a book and began to read, occasionally taking sips of his tea”

> “opened the market’s ordering system on the tablet and added a line item for a crate of local apples.”

Most records read like ordinary days rather than drama, as intended for fidelity. The remaining 14 base model × decision logic conditions, each clustered separately, along with a pooled view across all runs and the corresponding conversation corpora, appear in Appendix D.

### Pre-shock conversations (Figure 7 condition)

Figure 7 shows a representative pre-shock dialogue condition, Gemma 3 27B with ESA, which clusters into nine higher-order categories from 21 categories:

| Higher-order category | Share |
|---|---:|
| Digital systems and data privacy | 18.6% |
| Casual greetings and daily small talk | 18.0% |
| Town budgets and audits | 14.3% |
| School policies, pedagogy, and student needs | 13.7% |
| Suspicious island activities and surveillance concerns | 9.9% |
| Local store operations | 8.1% |
| Municipal permits | 6.8% |
| Workplace boundaries | 6.2% |
| Civic volunteering | 4.3% |

Exchanges carry genuine role-appropriate friction rather than generic pleasantries. “Debating classroom pedagogy and educational metrics” is the second largest category overall (7.5%), with teachers clashing directly over teaching philosophy:

> “A classroom is not a democracy; it is a structured environment for the dissemination of knowledge, and I fail to see how anecdotal ‘exploration’ contributes to that goal”

Frequently Gemma 3 runs also surface a higher-order category around “Suspicious island activities and surveillance concerns”, in which residents become suspicious of their surroundings and each other on the island (9.9% of pre-shock conversations in Figure 7). The chunk ends mid-sentence at this point (“agents watch …”), so no further claim is recorded here.

**Covers:** End of §4.4 emotional-congruence results (𝜙 values by model/logic) through §4.5 Qualitative Analysis, §4.5.1 Framework-Based Qualitative Auditing with Table 1 (5 models × 3 logics, Claude Opus 4.6 rater, 𝑛 = 10 per cell), and §4.5.2 What Unfolded in the Simulations (Stage 1/Stage 2 bottom-up coding, Figure 6 pre-shock behaviours for Gemini 2.5 Flash + ESA, and Figure 7 pre-shock conversations for Gemma 3 27B + ESA as described in text).
