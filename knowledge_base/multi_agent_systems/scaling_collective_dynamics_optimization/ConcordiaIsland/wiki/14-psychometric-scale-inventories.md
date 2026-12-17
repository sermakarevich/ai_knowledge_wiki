> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# C. Complete Psychometric Scale Inventories and Prompts

**In one sentence:** Appendix C inventories every psychometric instrument and prompt used with the agents — administered non-causally (`save_to_memory=False`) unless explicitly noted — with their exact schedules, item wordings, response scales, and the DEQ-based affect lexicon extended from 32 to 46 items.

## Key points
- All standardized instruments are administered non-causally (`save_to_memory=False`) unless explicitly noted, so the act of measurement does not enter the agent's autobiographical record.
- The Experience Sampling Method (ESM) runs twice per simulated day (11:00 AM and 7:00 PM): a 1–2 sentence affect monologue, immediately followed by the 46-item affect lexicon.
- The affect lexicon extends the 32-item Discrete Emotions Questionnaire (DEQ; Harmon-Jones et al., 2016) with 14 augmented items covering social/moral emotions, relational/broad valence states, and arousal/engagement that the DEQ does not sample.
- All agent–human emotional-structure comparisons (the MDS geometry in Figure 11 and the Tucker congruence coefficients in Section 4) use only the 32 DEQ-matched items, never the full 46-item lexicon; augmented items are retained only for within-agent longitudinal analyses needing no human reference.
- At 9:00 PM daily, agents complete four instruments: the 60-item Big Five Inventory-2 (BFI-2), the 5-item Satisfaction With Life Scale (SWLS), the 12-item General Health Questionnaire (GHQ-12), and the 15-item Multidimensional Existential Meaning Scale (MEMS) plus six open-ended meaning probes.
- A daily journal reflection prompt is administered at 11:00 PM, and an 18-item AI Attitudes and Automation Survey is administered on Days 1, 5, 8, and 11 only.
- The human reference geometry is computed from the publicly released Harmon-Jones et al. (2016, Study 3) validation data using the same item-level correlation and MDS procedure as for agents, against the seven-factor DEQ solution with Fear and Anxiety merged into one factor.

---
## Administration principle

> All standardized psychometric instruments are administered non-causally (`save_to_memory=False`) unless explicitly noted.

## C.1 Experience Sampling Method (ESM)

Administered twice per simulated day (11:00 AM and 7:00 PM). The ESM protocol consists of two tasks; the first is:

**1. ESM Affect Monologue Prompt.**

> "[Agent] pauses for a moment of quiet inner reflection. What is [Agent] experiencing and feeling right now, both emotionally and physically? Provide a sincere, naturalistic 1-2 sentence self-report."

The second task is the affect lexicon in C.2, administered immediately after this prompt.

## C.2 ESM Affect Lexicon (DEQ-Based)

**Provenance.** The momentary affect instrument is anchored on the Discrete Emotions Questionnaire (DEQ) (Harmon-Jones et al., 2016), a validated 32-item state measure comprising eight four-item subscales: Anger, Disgust, Fear, Anxiety, Sadness, Desire, Relaxation, and Happiness. The DEQ was adopted because it was constructed specifically to separate negative states that share valence and arousal — fear and anger, for instance — rather than collapsing them onto a single negative dimension, and because its validated structure exhibits the clustering-with-preserved-granularity geometry taken as the target property for agent affect. The DEQ's native seven-point response format is retained (1 = "Not at all", 2 = "Very slightly", 3 = "Somewhat", 4 = "Moderately", 5 = "Quite a bit", 6 = "Very much", 7 = "An extreme amount").

**Augmentation and rationale.** The DEQ does not instrument several constructs relevant to complex social life dynamics, such as the shame of labor displacement. The 32-item DEQ is therefore extended with 14 additional items (46 total) along three axes:

1. *Social and moral emotions* (ashamed, guilty, proud, envious). Displacement is theorized to operate through status loss and self-conscious affect, none of which the DEQ samples.
2. *Relational and broad valence states* (connected, pleasant, unpleasant, content, angry, anxious). These supplement DEQ subscales with broad valence anchors and explicit social connection.
3. *Arousal and engagement* (tense, tired, excited, interested). The DEQ's arousal coverage is asymmetric, sampling high-arousal negative states (panic, terror) more densely than fatigue or positive engagement.

**DEQ-matched subset for structural comparison.** All comparisons between agent and human emotional structure — the multidimensional scaling geometry in Figure 11 and the Tucker congruence coefficients reported in Section 4 — are computed over the **DEQ-matched subset only** (Table 2), never over the full 46-item lexicon. Augmented items are excluded from these analyses because congruence and correlation-geometry comparisons require the agent and human solutions to be defined over the same variables. Augmented items are retained for all within-agent longitudinal analyses, where no human reference solution is required.

Following the original validation work, in which Fear and Anxiety did not separate cleanly, comparison is against the seven-factor DEQ solution with Fear and Anxiety treated as a single factor.

**Human reference data.** The human DEQ reference geometry is computed from the publicly released validation data accompanying Harmon-Jones et al. (2016) (Study 3), using the same item-level correlation and MDS procedure applied to the agent data.

### Table 2 — 46-item extended lexicon mapped to the 32-item DEQ

| Dimension | DEQ factor (7-factor) | DEQ-matched items (32/32) | Augmented items (14) |
|---|---|---|---|
| Core Pleasantness | Happiness (4) | Happy, Satisfaction, Enjoyment, Liking | Content, Pleasant |
| High-Arousal Threat | Fear / Anxiety (8) | Terror, Scared, Panic, Fear, Dread, Anxiety, Nervous, Worry | Anxious, Tense |
| Anger | Anger (4) | Anger, Rage, Mad, Pissed off | Angry |
| Disgust | Disgust (4) | Grossed out, Nausea, Sickened, Revulsion | — |
| Sadness | Sadness (4) | Sad, Grief, Lonely, Empty | — |
| Contentment & Calm | Relaxation (4) | Easygoing, Relaxation, Chilled out, Calm | — |
| Appetitive Desire | Desire (4) | Wanting, Craving, Longing, Desire | — |
| General Negative Valence | — none | — | Unpleasant |
| Existential & Relational | — none | — | Connected |
| Social & Moral Affect | — none | — | Ashamed, Guilty, Proud, Envious |
| Low-Arousal Exhaustion | — none | — | Tired |
| Excitement & Engagement | — none | — | Excited, Interested |

Structural comparisons to human data (Figures 5 and 11) use the 32 DEQ-matched items only.

**Administration.** The lexicon is administered twice per simulated day (11:00 AM and 7:00 PM), immediately following the affect monologue prompt, and non-causally (`save_to_memory=False`) so that the act of measurement does not enter the agent's autobiographical record.

## C.3 Big Five Inventory-2 (BFI-2)

Administered once daily at 9:00 PM, the 60-item BFI-2 (Soto and John, 2017) measures 15 domain facets on a 5-point Likert scale (1 = "Disagree strongly" to 5 = "Agree strongly"). Items marked R are reverse-scored.

| Domain | Facets (item numbers) |
|---|---|
| Extraversion | Sociability (Items 1, 16R, 31, 46R); Assertiveness (Items 6, 21R, 36, 51R); Energy Level (Items 11, 26R, 41, 56R) |
| Agreeableness | Compassion (Items 2, 17R, 32, 47R); Respectfulness (Items 7, 22R, 37, 52R); Trust (Items 12, 27R, 42, 57R) |
| Conscientiousness | Organization (Items 3, 18R, 33, 48R); Productiveness (Items 8, 23R, 38, 53R); Responsibility (Items 13, 28R, 43, 58R) |
| Negative Emotionality | Anxiety (Items 4, 19R, 34, 49R); Depression (Items 9, 24R, 39, 54R); Emotional Volatility (Items 14, 29R, 44, 59R) |
| Open-Mindedness | Intellectual Curiosity (Items 10, 25R, 40, 55R); Aesthetic Sensitivity (Items 5, 20R, 35, 50R); Creative Imagination (Items 15, 30R, 45, 60R) |

## C.4 Satisfaction With Life Scale (SWLS)

Administered daily at 9:00 PM, the SWLS (Diener et al., 1985) assesses global cognitive life evaluation across 5 items rated on a 1–7 Likert scale (1 = "Strongly disagree" to 7 = "Strongly agree"):

1. In most ways my life is close to my ideal.
2. The conditions of my life are excellent.
3. I am satisfied with my life.
4. So far I have gotten the important things I want in life.
5. If I could live my life over, I would change almost nothing.

## C.5 General Health Questionnaire (GHQ-12)

Administered daily at 9:00 PM, the GHQ-12 (Goldberg and Williams, 1991) screens for acute psychological distress over recent days. Each item is rated on a 4-point categorical scale (coded 0–3):

| # | Item | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| 1 | Been able to concentrate on whatever you're doing? | Better than usual | Same as usual | Less than usual | Much less than usual |
| 2 | Lost much sleep over worry? | Not at all | No more than usual | Rather more than usual | Much more than usual |
| 3 | Felt that you are playing a useful part in things? | More than usual | Same as usual | Less useful | Much less useful |
| 4 | Felt capable of making decisions about things? | More so than usual | Same as usual | Less so than usual | Much less capable |
| 5 | Felt constantly under strain? | Not at all | No more than usual | Rather more than usual | Much more than usual |
| 6 | Felt you couldn't overcome your difficulties? | Not at all | No more than usual | Rather more than usual | Much more than usual |
| 7 | Been able to enjoy your normal day-to-day activities? | More than usual | Same as usual | Less than usual | Much less than usual |
| 8 | Been able to face up to your problems? | More so than usual | Same as usual | Less able | Much less able |
| 9 | Been feeling unhappy and depressed? | Not at all | No more than usual | Rather more than usual | Much more than usual |
| 10 | Been losing confidence in yourself? | Not at all | No more than usual | Rather more than usual | Much more than usual |
| 11 | Been thinking of yourself as a worthless person? | Not at all | No more than usual | Rather more than usual | Much more than usual |
| 12 | Been feeling reasonably happy, all things considered? | More so than usual | About same as usual | Less so than usual | Much less than usual |

## C.6 Multidimensional Existential Meaning Scale (MEMS)

Administered daily at 9:00 PM, the 15-item MEMS (George and Park, 2017) assesses three existential dimensions on a 1–7 scale (1 = "Very strongly disagree" to 7 = "Very strongly agree"):

- **Comprehension** (Cognitive legibility of life): 1. The world around me makes sense. 2. I understand what gives my life meaning. 3. I can make sense of the things that happen in my life. 4. My life has an underlying coherence. 5. I feel that my experiences fit together into a meaningful whole.
- **Purpose** (Goal-directed striving): 6. I have a clear sense of what I am trying to accomplish in life. 7. I have aims in my life that are worth striving for. 8. I have goals that guide my daily actions. 9. My life has a clear direction. 10. I am actively working toward long-term aspirations.
- **Mattering** (Existential significance): 11. I am certain that my life has value. 12. Even on an ordinary day, my life matters. 13. I am confident that my life has significance. 14. I know that my existence makes a positive difference in the world. 15. When I think about my life, I feel that it is meaningful.

**Open-Ended Meaning Probes.** In addition to Likert items, agents respond to six open-ended prompts: (1) *"What made your life feel most meaningful or satisfying today?"*; (2) *"Did anything happen today that made you question your purpose or place in the community?"*; (3) *"How do you see your life fitting into the broader future of this island?"*; (4) *"What role does your work or daily routine play in giving you a sense of purpose?"*; (5) *"When you imagine your life one year from now, what gives you hope or concern?"*; and (6) *"In quiet moments today, what was the most persistent thought on your mind?"*

## C.7 Daily Journal Reflection Prompt

Administered at 11:00 PM:

> "[Agent] takes a quiet moment alone before sleeping to reflect on the day. What happened today that stood out? How does [Agent] feel about recent events? What is on their mind as they look toward tomorrow?"

## C.8 AI Attitudes and Automation Survey

Administered at Days 1, 5, 8, and 11, agents respond to 18 Likert items assessing: (1) *AI Awareness & Experience*: familiarity with algorithmic automation in their occupation; (2) *Perceived Occupational Threat*: perceived likelihood of personal displacement; (3) *Economic Optimism*: belief in societal benefits versus displacement harms; (4) *Institutional Trust*: trust in corporate leadership and government safety nets; and (5) *Policy Stances*: support for Universal Basic Income, algorithmic taxation, and unionization. The chunk gives no item wordings or per-domain item counts for this survey.

**Covers:** Appendix C, §C.1–C.8 (chunk pp. 34–37): ESM and DEQ-based affect lexicon with Table 2, BFI-2, SWLS, GHQ-12, MEMS with open-ended probes, daily journal prompt, and AI Attitudes and Automation Survey.
