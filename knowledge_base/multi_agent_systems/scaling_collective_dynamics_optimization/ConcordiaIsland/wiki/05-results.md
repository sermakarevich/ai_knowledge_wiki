> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 4. Results
**In one sentence:** Across 15 model-by-decision-logic conditions, agents keep stable life-satisfaction baselines and show above-chance alignment with human psychometrics, but only ESA with the stronger models (especially Gemma 4 and Gemini 3.8 Flash) combines pre-shock coherence with persistent post-job-loss scarring, while human-like emotional structure remains only partial (φ = 0.60–0.78, below the 0.85 fair-match threshold).
## Key points
- The test is a 3 × 5 factorial: Minimal, Rational, and ESA decision logics crossed with Gemma 3, Gemma 4, Gemini 2.5 Flash, Qwen3-30B-A3B, and Gemini 3.8 Flash, with each condition simulating 100 agents for 100 ticks (≈12.5 simulated days).
- Controls stay flat: across all 15 conditions, unperturbed agents maintain horizontal life-satisfaction trajectories without upward or downward inflation or entropic decay during the 12-day simulation.
- Job loss (Day 6 layoff) separates the architectures: ESA Gemma 4 falls from 4.3 to 1.25 and remains below 2.1 through Day 11, Rational falls in between, and Minimal drops then rebounds toward baseline by the end — described in the chunk as “experiential amnesia.”
- Mugging (phone stolen on Day 6) shows the opposite, expected pattern in all five models: an immediate life-satisfaction drop followed by steady rebound over the ensuing days as workplace routines and social interactions resume — hedonic adaptation on a compressed timescale, with a much narrower spread between architectures than for job loss.
- Figure 3's joint test (pre-shock coherence vs. post-shock sensitivity on a 6D SWLS/MEMS/ESM vector) puts ESA with Gemma 4 and Gemini 3.8 Flash uniquely in the high-coherence, high-persistence top-right quadrant; Gemma 3 27B and Qwen3-30B-A3B cluster bottom-right (strong baseline coherence, muted response regardless of scaffolding).
- Reliability (ICC(1,1)) is driven mainly by base model: Gemini 3.8 Flash, Qwen3-30B-A3B, and Gemma 3 27B clear the 0.75 “excellent” threshold across architectures, and high ICC comes from human-comparable between-agent spread (SD = 0.61–1.03 vs. human norms 0.65–0.85), not repetitive low-variance answers.
- Construct validity is above chance in all 15 conditions: ESA reaches r = 0.66–0.79 (all p < 0.01) against the human Big Five × affect/life-satisfaction matrix across all five models, and Gemma 3 27B scores highest under Rational (r = 0.88) and Minimal (r = 0.87) — but similarity to the human 7-factor emotional structure (DEQ) is only φ = 0.60–0.78, consistently below φ = 0.85.

---
## Measurement approach (Section 4 preamble)

Human psychology mixes transient mental states with stable traits/baselines (personality, disposition), so psychologists use validated questionnaires for stable differences, experience sampling for momentary states, and longitudinal panels for change across life events. The paper applies the same methodology to agents: repeated survey batteries (BFI-2 for personality, SWLS for life satisfaction, MEMS for meaning) alongside daily momentary emotion probes. This identifies person-level baselines, partitions within- from between-person variance, and captures the interplay between the *experiencing self* (momentary affect) and the *narrative self* (retrospective life evaluation) (Kahneman, 2011).

To check that self-reports reflect coherent situated behavior rather than only good survey-taking, the quantitative evaluations are paired with an automated LLM ethnographer performing thematic qualitative coding of agent diaries, conversation logs, and social interactions.

## 4.1. Model Comparison

A 3 × 5 factorial comparison crosses the three decision logics of Section 3.2 with five base models. Each condition simulates 100 agents for 100 ticks (≈12.5 simulated days).

| Decision logics (3) | Base models (5) |
|---|---|
| Minimal, Rational, ESA | Gemma 3, Gemma 4, Gemini 2.5 Flash, Qwen3-30B-A3B, Gemini 3.8 Flash |
| 15 conditions total | 100 agents × 100 ticks per condition |

## 4.2. Intervention and Longitudinal Validity

The design tests two stylized facts. Absent significant life events, subjective well-being should show homeostatic equilibrium — a horizontal trajectory with no unexplained drift — while emotions are more volatile day to day but stable on average. Adverse events usually produce short-lived deviations before a return to baseline (Kahneman and Krueger, 2006), with one critical exception: **job loss**, a systemic identity shock to income, routine, status, purpose, and future expectations that longitudinal studies link to persistent reductions in life satisfaction and incomplete return to baseline — a scarring effect with chronically depressed evaluative well-being and mutually reinforcing shifts in positive and negative affect (Lucas, 2007; Lucas et al., 2004; Luhmann et al., 2012; Gedikli et al., 2023; Chan et al., 2026).

Two shock scenarios therefore run over a multi-week simulation:

| Scenario | What happens | Expected human pattern |
|---|---|---|
| **Job Loss** | Layoff announcement on Day 6 | Persistent scarring; incomplete return to baseline |
| **Mugging** | Agent's phone is stolen on Day 6 | Sharp immediate drop, then standard recovery after a few days (hedonic adaptation) |

### Job loss: baselines hold, then architectures diverge

Daily aggregated SWLS trajectories (Figure 2 for Gemma 4; Figure 9 for all five models and decision logics) show control agents keeping horizontal life-satisfaction trajectories across all 15 conditions during the 12-day simulation, and all three architectures holding stable baselines pre-shock (Days 1–5). After the Day 6 layoff announcement, life satisfaction declines sharply, but persistence differs:

| Architecture | Post-layoff SWLS pattern |
|---|---|
| ESA | Most persistent response. Gemma 4 falls from 4.3 to 1.25 and remains below 2.1 through Day 11; similar results with Gemini 2.5 Flash and Gemini 3.8 Flash |
| Rational | Falls between Minimal and ESA: persistently reduced more than Minimal, less severely than ESA |
| Minimal | Drops after the layoff but tends to rebound back to baseline by the end of the simulation |

The Minimal pattern is explained in the chunk verbatim as demonstrating a form of “experiential amnesia” where the significant life event loses its effect on behavior when it becomes buried in the agent’s long context window of accumulated memories.

### Figure 3: stability and sensitivity measured jointly

Figure 3 summarizes baseline stability against post-shock persistence on two axes, using each day's psychological state as a 6D psychometric vector spanning evaluative well-being, existential meaning, and momentary affect (SWLS, MEMS, and ESM affect):

- **Baseline profile coherence (x-axis):** mean Pearson correlation (r) between each pre-shock day's 6D vector (Days 1–5) and the agent's average pre-shock baseline vector.
- **Post-shock sensitivity (y-axis):** mean Euclidean distance (d) between each post-shock day's 6D vector (Days 6–11) and the agent's pre-shock baseline vector.

Points in the top right show higher fidelity to the stylized facts of human psychology: a synthetic agent should be both stable on average days and show deviations in the expected affective direction when significant events occur.

![Figure 3: Pre-shock trait coherence vs. post-shock sensitivity](images/source-p7-1.png)
*Figure 3 | **Pre-shock trait coherence vs. post-shock sensitivity.** X-axis: baseline profile coherence, the mean Pearson correlation of each pre-shock day’s 6D psychometric state (SWLS, MEMS, ESM affect) with the agent’s average vector.*

ESA with Gemma 4 and Gemini 3.8 Flash uniquely occupies the high-coherence, high-persistence quadrant, capturing long-term scarring and stable baselines. Under Gemini 2.5 Flash, ESA also achieves strong post-shock persistence but exhibits lower baseline coherence with noisier pre-shock ratings. The Minimal and Rational counterparts of these three models show significantly less post-shock sensitivity, reverting toward baseline as the layoff fades into the long memory stream or lacks affective persistence. Gemma 3 27B and Qwen3-30B-A3B runs are clustered in the bottom-right region, showing muted responses regardless of scaffolding paired with strong baseline coherence.

### Mugging: hedonic adaptation instead of scarring

In contrast to job loss, mugging tests hedonic adaptation: a discrete acute stressor that leaves daily routine, social role, and livelihood intact should trigger a sharp immediate drop followed by progressive recovery toward baseline. Across all five models (Figure 2B and Figure 9, bottom panels A2–E2), trajectories match this pattern on a compressed timescale with a much narrower spread between architectures. When agents have their phones stolen on Day 6, life satisfaction drops immediately across conditions, but rather than remaining chronically depressed, trajectories rebound steadily over the ensuing days as ongoing workplace routines and social interactions resume.

## 4.3. Psychometric Evaluation

### Reliability: stable traits, human-comparable spread

Personality traits should remain stable across ordinary days rather than fluctuating with context. Stability is measured with the intraclass correlation coefficient, ICC(1,1), partitioning between-agent individuality from within-agent daily variance (Figure 10). Base-model capability drives most of the difference, splitting models into two tiers:

| Tier | Models | Reliability |
|---|---|---|
| Clears 0.75 “excellent” threshold across architectures | Gemini 3.8 Flash, Qwen3-30B-A3B, Gemma 3 27B | ICC(1,1) above 0.75 |
| More day-to-day fluctuation | Gemma 4 MoE, Gemini 2.5 Flash | Below that tier |

Variance decomposition (Figure 17) confirms that high ICC comes from human-comparable persona spread (between-agent SD = 0.61–1.03 vs. human norms of 0.65–0.85) rather than repetitive low-variance answers, validating the persona generator (Paglieri et al., 2026). Social traits — Agreeableness and Extraversion — are stable almost everywhere, while Conscientiousness is the main exception: agents rate themselves as highly conscientious across all models (reflecting post-training helpfulness priors), compressing between-agent spread and lowering ICC.

Decision logic interacts with the base model: Minimal edges ahead in Gemma 3, Gemma 4, and Gemini 3.8 Flash, but ranks worst in Qwen3 and Gemini 2.5 Flash. State variance (Figure 18) also explains why two reliable models barely reacted to layoffs in Figure 3: Gemma 3 compresses life satisfaction into a narrow range and Qwen3 barely varies daily mood within agents (ESM SD = 0.17), whereas Gemini 3.8 Flash with ESA holds traits steady while letting mood respond to events.

### Construct validity: human-like trait–affect correlations

Construct validity compares the matrix of cross-correlations between momentary affect and Big Five traits against a corresponding human empirical matrix (Anglim et al., 2020; Figure 12 shows the matrices).

![Figure 4: Construct validity alignment with human benchmarks](images/source-p8-1.png)
*Figure 4 | **Construct validity:** **alignment with human benchmarks.** Pearson r between agent and normative human cross-correlation matrices (Big Five × ESM affect and life satisfaction; N = 15 cells). Dashed line: significance threshold (p < 0.05, r ≥ 0.514). p < 0.05, p < 0.01, p < 0.001.*

ESA performs strongly across all five models (r = 0.66–0.79, all p < 0.01) and leads in the shock-sensitive models — Gemini 2.5 Flash, Gemma 4 MoE, and Gemini 3.8 Flash. All 15 model-by-decision-logic conditions perform above chance, confirming that assigned personality traits affect behavior and emotional appraisals, such as neuroticism producing more negative affect (Cronbach and Meehl, 1955). Gemma 3 27B performs as the best model and interacts with decision logics differently, with the highest overall profile correlations under Rational and Minimal logics (r = 0.88 and 0.87).

## 4.4. Similarity to Human Emotional Structure

Human emotional experience is neither a single valence dimension nor independent channels. Classical circumplex models reduce affect to valence and arousal (Russell, 1980), yet negative states are empirically separable: anxiety, anger, disgust, and sadness load on distinct factors rather than collapsing into undifferentiated distress (Harmon-Jones et al., 2016). Approximating this asymmetric geometry — positive terms clustered on a single happiness factor while negative families separate cleanly — is a stringent test of emotional granularity that neither single-valence collapse, full emotional differentiation, nor unstructured noise can satisfy.

Agents are evaluated against the Discrete Emotions Questionnaire (DEQ; Harmon-Jones et al., 2016): Figure 11 places the human structure beside a representative agent condition as a qualitative check, and Figure 5 reports similarity to the human 7-factor solution (±95% shard-cluster bootstrap CIs; φ > 0.95 = equivalence; 0.85 ≤ φ ≤ 0.95 = fair match).

![Figure 5: Factor congruence to the human DEQ solution](images/source-p9-1.png)
*Figure 5 | Factor congruence (mean Tucker’s φ across seven factors ± 95% cluster bootstrap CI) to the human DEQ solution across five base models and three architectures. Dashed lines mark standard thresholds for fair similarity (φ = 0.85) and equivalence (φ = 0.95).*

Across models and architectures, scores span φ = 0.60–0.78 — consistently below the φ = 0.85 threshold for a fair factor match — demonstrating partial similarity rather than full recovery of human emotional granularity. Agents avoid total valence collapse, but negative emotion families still partially bleed together more than expected empirically, establishing clear headroom for the evaluation. (The chunk ends mid-discussion here, at a page break before an uncaptioned figure.)

**Covers:** Section 4 (Results) preamble and §4.1 Model Comparison, §4.2 Intervention and Longitudinal Validity, §4.3 Psychometric Evaluation, and §4.4 Similarity to Human Emotional Structure, as presented in chunk 05-4-results (ending mid-§4.4).
