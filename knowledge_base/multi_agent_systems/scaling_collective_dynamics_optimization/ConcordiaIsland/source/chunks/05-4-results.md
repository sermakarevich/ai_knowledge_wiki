# **4. Results**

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
