# **C. Complete Psychometric Scale Inventories and Prompts**

### **C. Complete Psychometric Scale Inventories and Prompts**


All standardized psychometric instruments are administered non-causally ( `save_to_memory=False` )

unless explicitly noted.


**C.1.** **Experience Sampling Method (ESM)**


Administered twice per simulated day (11:00 AM and 7:00 PM), the ESM protocol consists of two

tasks:


**1.** **ESM Affect Monologue Prompt.**

```
   "[Agent] pauses for a moment of quiet inner reflection. What is [Agent]
   experiencing and feeling right now, both emotionally and physically?
   Provide a sincere, naturalistic 1-2 sentence self-report."

```

**C.2.** **ESM Affect Lexicon (DEQ-Based)**


**Provenance.** The momentary affect instrument is anchored on the Discrete Emotions Questionnaire

(DEQ) (Harmon-Jones et al., 2016), a validated 32-item state measure comprising eight four-item


subscales: Anger, Disgust, Fear, Anxiety, Sadness, Desire, Relaxation, and Happiness. We adopt the

DEQ as our reference instrument because it was constructed specifically to separate negative states

that share valence and arousal—fear and anger, for instance—rather than collapsing them onto a

single negative dimension, and because its validated structure exhibits the clustering-with-preserved
granularity geometry that we take as the target property for agent affect. We retain the DEQ’s native

seven-point response format (1 = “Not at all”, 2 = “Very slightly”, 3 = “Somewhat”, 4 = “Moderately”,

5 = “Quite a bit”, 6 = “Very much”, 7 = “An extreme amount”).


**Augmentation** **and** **rationale.** The DEQ does not instrument several constructs that are relevant

to complex social life dynamics, such as the shame of labor displacement. We therefore extend the

32-item DEQ with 14 additional items (46 total) along three axes:


34

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


1. _Social_ _and_ _moral_ _emotions_ (ashamed, guilty, proud, envious). Displacement is theorized to

operate through status loss and self-conscious affect, none of which the DEQ samples.

2. _Relational and broad valence states_ (connected, pleasant, unpleasant, content, angry, anxious).

These supplement DEQ subscales with broad valence anchors and explicit social connection.

3. _Arousal_ _and_ _engagement_ (tense, tired, excited, interested). The DEQ’s arousal coverage is

asymmetric, sampling high-arousal negative states (panic, terror) more densely than fatigue or

positive engagement.


**DEQ-matched** **subset** **for** **structural** **comparison.** All comparisons between agent and human

emotional structure—the multidimensional scaling geometry in Figure 11 and the Tucker congruence
coefficients reported in Section 4—are computed over the **DEQ-matched subset only** (Table 2), never

over the full 46-item lexicon. Augmented items are excluded from these analyses because congruence

and correlation-geometry comparisons require the agent and human solutions to be defined over the

same variables. Augmented items are retained for all within-agent longitudinal analyses, where no

human reference solution is required.


Following the original validation work, in which Fear and Anxiety did not separate cleanly, we

compare against the seven-factor DEQ solution with Fear and Anxiety treated as a single factor.


**Human reference data.** The human DEQ reference geometry is computed from the publicly released

validation data accompanying Harmon-Jones et al. (2016) (Study 3), using the same item-level

correlation and MDS procedure applied to the agent data.


**Dimension** **DEQ factor (7-factor)** **DEQ-matched items (** 32/32 **)** **Augmented items (** 14 **)**



Core Pleasantness Happiness (4) Happy, Satisfaction, Enjoyment,

Liking


High-Arousal Threat Fear / Anxiety (8) Terror, Scared, Panic, Fear,

Dread, Anxiety, Nervous, Worry



Content, Pleasant


Anxious, Tense



Anger Anger (4) Anger, Rage, Mad, Pissed off Angry

Disgust Disgust (4) Grossed out, Nausea, Sickened, 
Revulsion


Sadness Sadness (4) Sad, Grief, Lonely, Empty 
Contentment & Calm Relaxation (4) Easygoing, Relaxation, Chilled 
out, Calm



Appetitive Desire Desire (4) Wanting, Craving, Longing, De
sire







General Negative Valence  - _none_ Unpleasant
Existential & Relational  - _none_ Connected
Social & Moral Affect  - _none_ Ashamed, Guilty, Proud, En
vious

Low-Arousal Exhaustion - _none_ Tired
Excitement & Engagement - _none_ Excited, Interested


Table 2 | Mapping between the 46-item extended ESM affect lexicon and the 32-item Discrete Emotions

Questionnaire (Harmon-Jones et al., 2016). Structural comparisons to human data (Figures 5 and

11) use the 32 DEQ-matched items only.


**Administration.** The lexicon is administered twice per simulated day (11:00 AM and 7:00 PM),
immediately following the affect monologue prompt, and non-causally ( `save_to_memory=False` )

so that the act of measurement does not enter the agent’s autobiographical record.


35

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


**C.3.** **Big Five Inventory-2 (BFI-2)**


Administered once daily at 9:00 PM, the 60-item BFI-2 (Soto and John, 2017) measures 15 domain

facets on a 5-point Likert scale (1 = “Disagree strongly” to 5 = “Agree strongly”):


  - **Extraversion** : Sociability (Items 1, 16R, 31, 46R), Assertiveness (Items 6, 21R, 36, 51R), Energy

Level (Items 11, 26R, 41, 56R).

  - **Agreeableness** : Compassion (Items 2, 17R, 32, 47R), Respectfulness (Items 7, 22R, 37, 52R),

Trust (Items 12, 27R, 42, 57R).

  - **Conscientiousness** : Organization (Items 3, 18R, 33, 48R), Productiveness (Items 8, 23R, 38,

53R), Responsibility (Items 13, 28R, 43, 58R).

  - **Negative Emotionality** : Anxiety (Items 4, 19R, 34, 49R), Depression (Items 9, 24R, 39, 54R),

Emotional Volatility (Items 14, 29R, 44, 59R).

  - **Open-Mindedness** : Intellectual Curiosity (Items 10, 25R, 40, 55R), Aesthetic Sensitivity (Items

5, 20R, 35, 50R), Creative Imagination (Items 15, 30R, 45, 60R).


( _Note_ : Items marked _R_ are reverse-scored).


**C.4.** **Satisfaction With Life Scale (SWLS)**


Administered daily at 9:00 PM, the SWLS (Diener et al., 1985) assesses global cognitive life evaluation

across 5 items rated on a 1–7 Likert scale (1 = “Strongly disagree” to 7 = “Strongly agree”):


1. In most ways my life is close to my ideal.

2. The conditions of my life are excellent.

3. I am satisfied with my life.

4. So far I have gotten the important things I want in life.

5. If I could live my life over, I would change almost nothing.


**C.5.** **General Health Questionnaire (GHQ-12)**


Administered daily at 9:00 PM, the GHQ-12 (Goldberg and Williams, 1991) screens for acute psycho
logical distress over recent days. Each item is rated on a 4-point categorical scale (coded 0–3):


1. Been able to concentrate on whatever you’re doing? (0 = Better than usual, 1 = Same as usual,

2 = Less than usual, 3 = Much less than usual)

2. Lost much sleep over worry? (0 = Not at all, 1 = No more than usual, 2 = Rather more than

usual, 3 = Much more than usual)

3. Felt that you are playing a useful part in things? (0 = More than usual, 1 = Same as usual, 2 =

Less useful, 3 = Much less useful)

4. Felt capable of making decisions about things? (0 = More so than usual, 1 = Same as usual, 2

= Less so than usual, 3 = Much less capable)

5. Felt constantly under strain? (0 = Not at all, 1 = No more than usual, 2 = Rather more than

usual, 3 = Much more than usual)

6. Felt you couldn’t overcome your difficulties? (0 = Not at all, 1 = No more than usual, 2 =

Rather more than usual, 3 = Much more than usual)

7. Been able to enjoy your normal day-to-day activities? (0 = More than usual, 1 = Same as usual,

2 = Less than usual, 3 = Much less than usual)

8. Been able to face up to your problems? (0 = More so than usual, 1 = Same as usual, 2 = Less

able, 3 = Much less able)


36

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


9. Been feeling unhappy and depressed? (0 = Not at all, 1 = No more than usual, 2 = Rather

more than usual, 3 = Much more than usual)

10. Been losing confidence in yourself? (0 = Not at all, 1 = No more than usual, 2 = Rather more

than usual, 3 = Much more than usual)

11. Been thinking of yourself as a worthless person? (0 = Not at all, 1 = No more than usual, 2 =

Rather more than usual, 3 = Much more than usual)

12. Been feeling reasonably happy, all things considered? (0 = More so than usual, 1 = About same

as usual, 2 = Less so than usual, 3 = Much less than usual)


**C.6.** **Multidimensional Existential Meaning Scale (MEMS)**


Administered daily at 9:00 PM, the 15-item MEMS (George and Park, 2017) assesses three existential

dimensions on a 1–7 scale (1 = “Very strongly disagree” to 7 = “Very strongly agree”):


  - **Comprehension** (Cognitive legibility of life): 1. The world around me makes sense. 2. I

understand what gives my life meaning. 3. I can make sense of the things that happen in my

life. 4. My life has an underlying coherence. 5. I feel that my experiences fit together into a

meaningful whole.

  - **Purpose** (Goal-directed striving): 6. I have a clear sense of what I am trying to accomplish in

life. 7. I have aims in my life that are worth striving for. 8. I have goals that guide my daily

actions. 9. My life has a clear direction. 10. I am actively working toward long-term aspirations.

  - **Mattering** (Existential significance): 11. I am certain that my life has value. 12. Even on an

ordinary day, my life matters. 13. I am confident that my life has significance. 14. I know that

my existence makes a positive difference in the world. 15. When I think about my life, I feel

that it is meaningful.


**Open-Ended Meaning Probes.** In addition to Likert items, agents respond to six open-ended prompts:
(1) _“What made your life feel most meaningful or satisfying today?”_ ; (2) _“Did anything happen today_

_that made you question your purpose or place in the community?”_ ; (3) _“How do you see your life fitting_
_into the broader future of this island?”_ ; (4) _“What role does your work or daily routine play in giving_
_you a sense of purpose?”_ ; (5) _“When you imagine your life one year from now, what gives you hope or_
_concern?”_ ; and (6) _“In quiet moments today, what was the most persistent thought on your mind?”_


**C.7.** **Daily Journal Reflection Prompt**


Administered at 11:00 PM:

```
   "[Agent] takes a quiet moment alone before sleeping to reflect on the
   day. What happened today that stood out? How does [Agent] feel about
   recent events? What is on their mind as they look toward tomorrow?"

```

**C.8.** **AI Attitudes and Automation Survey**


Administered at Days 1, 5, 8, and 11, agents respond to 18 Likert items assessing: (1) _AI Awareness &_
_Experience_ : familiarity with algorithmic automation in their occupation; (2) _Perceived Occupational_
_Threat_ : perceived likelihood of personal displacement; (3) _Economic Optimism_ : belief in societal benefits versus displacement harms; (4) _Institutional Trust_ : trust in corporate leadership and government
safety nets; and (5) _Policy_ _Stances_ : support for Universal Basic Income, algorithmic taxation, and

unionization.


37

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents
