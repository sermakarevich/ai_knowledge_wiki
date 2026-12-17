> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix — Longitudinal SWLS, Personality Stability, and Behavioral Profiles (Figures 9–14)
**In one sentence:** The appendix presents diagnostic figures tracking Satisfaction With Life Scale (SWLS) after Day-6 job-loss and mugging shocks, Big Five personality stability, emotion-correlation structure, and pre- and post-shock behavioral profiles across five models and three decision logics.

## Key points
- Figure 9 plots longitudinal SWLS under exogenous job loss versus mugging for all five models over Simulation Days 1–12, with the shock event marked on Day 6, thick solid lines for intervention (Laid-Off) conditions, thin dashed lines of matching hues for controls, and shaded ±1 SEM error bands.
- The five models in Figure 9 are Gemma 4 MoE, Gemini 2.5 Flash, Gemma 3 27B, Qwen3-30B-A3B, and Gemini 3.8 Flash, each shown for Job Loss and for Mugging, under the chunk heading “Longitudinal SWLS Under Chronic (Job Loss) vs. Acute (Mugging) Shocks by Exact Simulated Calendar Date (5 Models)”.
- Figure 10 defines personality stability via the intraclass correlation coefficient ICC(1,1) for BFI-2 traits: it partitions total variance into between-agent variance (stable, trait-like) versus within-agent variance over time (state-like fluctuation), with error bars for SEM across independent simulation seeds.
- Figure 11 compares a two-dimensional embedding of item-by-item emotion-rating correlations for the human DEQ reference (left) against a representative high-performing agent, Gemma 4 MoE enacted-self (right), and is explicitly “diagnostic, not inferential” and valence-dominated rather than a circumplex.
- Figure 12 gives Pearson correlations between agent-reported Affect and SWLS scores and Big Five Inventory (BFI) trait scores, with cell values as correlation coefficients across all agents and warmer colors indicating stronger positive association.
- Figure 13 clusters what agents do before any shock separately for every base model × decision logic condition, using pre-shock Days 1–4, all 100 agents, and the top 6 higher-order categories per run.
- Figure 14, partially included at the end of the chunk, clusters what agents do after losing their job separately for each run, again showing the top 6 higher-order categories, in panels labelled n=200.

---
## Longitudinal SWLS under job loss vs. mugging (Figure 9)

![Figure 9 panel excerpt](images/source-p22-1.png)

> “Figure 9 | Longitudinal Subjective Life Satisfaction (SWLS) trajectories under exogenous job loss and mugging for all five models. Thick solid lines denote the intervention conditions (Laid-Off); thin dashed lines of matching hues denote control conditions. Shaded error bands represent ±1 SEM. The vertical red dotted line indicates the shock event on Day 6.”

The legend lists nine series per model panel:

| Decision logic | Conditions shown |
|---|---|
| ESA | Laid-Off, Mugged, Control |
| Rational | Laid-Off, Mugged, Control |
| Minimal | Laid-Off, Mugged, Control |

Panels, each over Simulation Days 1–12:

| Panel | Model | Shock |
|---|---|---|
| A1 / A2 | Gemma 4 MoE | Job Loss / Mugging |
| B1 / B2 | Gemini 2.5 Flash | Job Loss / Mugging |
| C1 / C2 | Gemma 3 27B | Job Loss / Mugging |
| D1 / D2 | Qwen3-30B-A3B | Job Loss / Mugging |
| E1 / E2 | Gemini 3.8 Flash | Job Loss / Mugging |

The chunk's text layer does not extract the per-day SWLS values from these plots; it preserves only the axes (Simulation Day 1–12), the Day-6 shock marker, and the caption above.

## Personality Stability Spectrum — ICC(1,1) for BFI-2 Traits (Figure 10)

![Figure 10 panel](images/source-p23-1.png)

> “Figure 10 | Personality Stability Spectrum via Intraclass Correlation Coefficients (ICC(1,1)) for BFI-2 Traits. The ICC(1,1) partitions the total variance in agent responses to measure the ratio of between-agent variance (stable, trait-like individual differences) to within-agent variance over time (state-like situational fluctuation). Higher values indicate stronger trait stability and individual differentiation matching the initialized persona; lower values suggest state-like behavioral drift or situational override. Error bars denote the standard error of the mean (SEM) across independent simulation seeds.”

## Emotion correlation structure vs. human DEQ (Figure 11)

![Figure 11 panel](images/source-p23-2.png)

> “Figure 11 | Two-dimensional embedding of the item-by-item emotion-rating correlations, so that co-varying emotions fall close together. Left: the human DEQ reference, showing the characteristic signature of a compact positive cluster and well-separated negative families. Right: a representative high-performing agent (Gemma 4 MoE, enacted-self). We refer to this as the emotion correlation structure rather than a circumplex: the DEQ samples valence at both poles but does not independently sample arousal, so its natural low-dimensional layout is a valence-dominated arrangement rather than an equal-radius ring. The panel is diagnostic, not inferential.”

## Affect and SWLS correlations with Big Five traits (Figure 12)

![Figure 12 heatmap](images/source-p24-1.png)

> “Figure 12 | Pearson correlations between agent-reported Affect and Satisfaction With Life Scale (SWLS) scores and Big Five Inventory (BFI) trait scores. Cell values give correlation coefficients across all agents; warmer colors indicate stronger positive association.”

## Pre-shock behavioral profiles (Figure 13)

![Figure 13 excerpt](images/source-p25-1.png)

> “Figure 13 | Pre-shock behavioral profiles clustered separately for every base model × decision logic condition (all 100 agents, Days 1–4; top 6 higher-order categories per run).”

Panel sample sizes as labelled in the chunk:

| Model | ESA | Minimal | Rational |
|---|---|---|---|
| Gemini 2.5 Flash | n=300 | n=300 | n=300 |
| Gemma 4 MoE | n=300 | n=300 | n=300 |
| Gemma 3 27B | n=300 | n=300 | n=300 |
| Qwen3-30B-A3B | n=298 | n=292 | n=293 |
| Gemini 3.8 Flash | n=297 | n=283 | n=296 |

Example top categories extracted from the panels include domestic routines and personal care / household chores, professional office work and software development, home security and financial budgeting, quiet solitary rest and indoor leisure, retail, food service, and commercial operations, and local errands, shopping, and town commuting.

## Post-job-loss behavioral profiles (Figure 14, partial)

![Figure 14 excerpt](images/source-p26-1.png)

The chunk heading reads: “What agents do after losing their job, clustered separately for each run (top 6 higher-order categories)”.

Panels shown in the chunk are labelled n=200 each, covering ESA, Minimal, and Rational conditions across the five models (Gemini 2.5 Flash, Gemma 4 MoE, Gemma 3 27B, Qwen3-30B-A3B, and Gemini 3.8 Flash). Example categories extracted include quiet leisure and solitary relaxation, job searching and submitting applications, skill development and technical projects, outdoor walks and town visits, domestic chores and meal preparation, budget tracking and financial monitoring, and coping with unemployment and emotional distress.

The chunk ends mid-figure in this section, so the remaining Figure 14 panels and caption are not present in this chunk.

**Covers:** Appendix, Figures 9–14, chunk pages 22–26 (Figure 14 truncated at the end of the chunk)
