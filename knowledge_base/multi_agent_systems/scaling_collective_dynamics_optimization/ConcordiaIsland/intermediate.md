> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents — Intermediate

## The problem

Large language models can now populate a town cheaply, but cheap population is not validation. A simulation can produce fluent dialogue and busy
workplaces while its inhabitants fail to hold a stable identity, remember what happened to them, or react to a serious event beyond the prompt
that mentioned it. Earlier work showed pieces of the problem rather than solving it: the 25 agents in Smallville showed believable behaviour from
memory, reflection, and planning, but 25 agents are a cast rather than a population; episodic benchmarks such as SOTOPIA bought controlled
measurement with constructed scenarios and assigned goals, at the cost of the endogenous ongoing life a town is meant to generate; and
AgentSociety, the closest predecessor, validated an urban system mainly on aggregate outcomes such as polarization, diffusion, or mobility, which
presupposes exactly what needs checking — that the individuals producing those aggregates have coherent, culturally situated lives.

An engineer should be suspicious of fluent scores on both sides of that gap. A model can replicate an isolated survey result while collapsing
response variance, or sit near the ceiling on every trait, or forget a layoff within days, and an LLM judge can certify the result anyway,
because model-based scoring carries position bias, verbosity bias, and self-preference, and fluency is what a language model produces most
reliably and a judge most easily mistakes for social competence. Concordia Island therefore does not ask whether agents literally feel. It asks
whether their situated role-play, conditioned on persona, episodic memory, and social context, shows the measurement properties expected from
human psychology: stable baselines on ordinary days, realistic deflections after life events, reliable individual differences, and a continuous
life between measurements that can be audited in its own logs.

## Main ideas

1. **Concordia Island sandbox world:** A modular town on the Concordia framework where agents live in five socioeconomic residential tiers, work
   across technology, finance, medicine, education, retail, and other institutional workplaces, and meet in shared civic spaces. A central Game
   Master advances time in 120-minute ticks, eight per day from 7:00 AM to 11:00 PM, and filters observations by co-location, so an agent sees
   only events at its own named location and dialogue starts only between co-present unengaged agents. News spreads only when agents physically
   move and talk face to face, rather than leaking through a shared context. The default experiments run 100 Midwestern US-inspired personas in
   five parallel shards of 20 agents, while the same structure can be reskinned for a fictional island, Brecksville in Ohio, Alappuzha in Kerala,
   or Surulere in Lagos, optionally as one shared world of 100 agents instead of five shards of 20.

2. **Synthetic psychology evaluation suite:** A three-lens method rather than a single realism score. The first lens tracks longitudinal
   baselines and responses to exogenous shocks against human distress-and-recovery patterns. The second checks whether standard instruments
   retain their psychometric properties with agents, through factor structure, internal consistency, temporal stability, and expected
   intercorrelations against human benchmarks. The third applies automated qualitative analysis to the action, dialogue, and journal archive,
   because one run of 100 agents produces tens of thousands of actions in 6 to 11 GB of logs, far beyond manual inspection. Measurement is mostly
   non-causal, logged with `save_to_memory=False` so that answering a questionnaire does not enter autobiographical memory and contaminate the
   life being measured.

3. **Controlled exogenous shocks:** A Day 6 intervention after a Days 1 to 5 baseline, targeting 50 percent of the population, 50 of 100 agents,
   against the other 50 percent retained as controls. That split gives a within-agent pre-versus-post contrast and a between-agent
   shocked-versus-control contrast in the same run. Job loss, delivered by AI workplace automation that revokes access and credentials, is
   modelled as a chronic identity shock expected to scar, because income, routine, status, purpose, and future expectations are damaged together.
   A mugging, in which a phone is stolen in a street incident, is modelled as an acute time-limited stressor expected to drop sharply and then
   recover as routines resume. The paired shapes are the diagnostic core: an architecture that reacts to both events the same way, or to neither
   for long, fails informatively.

4. **Three decision logics from Minimal to Enacted Self Agent:** A comparison of what happens between observation and action, with all logics
   sharing an associative memory bank. Minimal agents act directly from persona, the three most recent observations, and the clock, with no
   deliberation. Rational Choice agents assess the situation, enumerate three to five candidate actions, and select by expected utility against
   occupational and personal goals. Enacted Self Agents add five stages — working memory, emotion experience, emotion expression,
   self-perception, and situation perception — combining March and Olsen's logic of appropriateness with constructed emotion, refreshing a
   working memory of roughly five active items every tick, updating a self-narrative every four ticks, and committing the nightly journal to
   permanent memory. Crossed with five base models, the logics give 15 conditions, each simulating 100 agents for 100 ticks, about 12.5 days at
   eight ticks per day.

5. **Four-stage persona generation:** A pipeline that creates individual differences before simulation starts, instead of asking one persona
   prompt to do all the work. Traits are sampled across ten axes — the Big Five plus locus of control, social trust, religiosity, technology
   stance, and community orientation — using Sobol quasi-Monte Carlo sampling for uniform coverage rather than clustered random draws. Those
   coordinates are expanded into a worldview and habitual reaction style, seeded with a chronological trajectory of formative memories, and
   grounded in empirical regional distributions for name, age, household tier, and workplace. This matters downstream because later between-agent
   variance can only be credited to initialized personas if the generator demonstrably spreads agents out, which the paper checks against human
   norms.

6. **Evidence-bound framework-based qualitative audit:** A deductive audit in which a cross-family auditor, Claude Opus 4.6 in the reported
   experiments, first completes a 15-item calibration checklist — ordinary routines, unspoken emotion, register shifts, material trade-offs, and
   similar features fluent models omit — and only then scores twelve fidelity dimensions across social and cultural fidelity, longitudinal
   identity and coherence, and simulation mechanics. Every rating needs verbatim log evidence for and against it or is withheld as incomplete,
   weights are renormalized only when at least half the total weight is observable, and specific absences cap specific dimensions against the
   0-to-100 scale: no unspoken emotion caps Thickness, and no register shift caps Appropriateness, at 60. Composites map to Degenerate below 35,
   Performed from 35 to 54, Legible from 55 to 74, and Inhabited at 75 or above, where Inhabited means a life with unremarkable routines,
   unstated interiority, and genuine friction.

7. **Bottom-up HICode inductive coding:** An inductive counterpart that maps what unfolded without imposing categories first. In stage one, a
   coder assigns a concise descriptive code and a verbatim quote to every sampled excerpt, with no codebook and no failure-mode hints, producing
   more than 15,000 descriptive codes across runs. In stage two, codes are clustered bottom-up separately per run into roughly 21 to 50 granular
   categories and 8 to 9 higher-order categories for each run of 100 agents. Applied to pre-shock, post-job-loss, and post-mugging behaviour and
   dialogue, and to the Alappuzha and Surulere corpora, it surfaces routines, coping patterns, cultural grounding, and model-specific fixations
   that questionnaires miss. The two qualitative methods are meant to disagree usefully: the audit asks whether behaviour meets a fidelity
   standard, and the coding asks what the behaviour was.

## How it works

The runtime is deliberately strict about information flow. Space is discrete named locations rather than continuous coordinates, housing runs
from Tier 1 subsidized shared studios to Tier 5 private estates, and workplaces span technology, finance, creative, civic and educational, and
service and hospitality zones, so class and occupation are encoded in where an agent can be. At each tick the Game Master resolves events and
admits only those tagged with the agent's current location, agents in different locations having a null observation intersection, and a
ConversationDirector starts dialogue only among co-present unengaged agents. For an engineer this is the anti-leakage guarantee: there is no
global feed and no telepathy, and a rumour reaches a new location only when an agent carries it there in person, which is what makes the town a
social system rather than parallel monologues sharing one prompt.

The decision logics vary the cognition between that filtered observation and the next action. Minimal agents sample from persona, the three most
recent observations, and the current clock and location, with no retrieval or deliberation. Rational Choice inserts situation analysis,
goal-conditioned memory retrieval, enumeration of three to five candidates, and utility selection against occupational, financial, and relational
goals. Enacted Self Agents maintain working memory, appraise the situation into a continuous affective state, apply display rules conditioned on
the social setting, and integrate self-perception, situation perception, retrieved memory, and persona before acting. The mechanism to watch is
the nightly journal: saved to permanent memory only in Enacted Self Agents, it closes an autobiographical feedback loop in which today's
appraisal of an event becomes context for tomorrow's, which is intended to stop a major event fading into a long context window.

Measurement runs alongside the lived simulation without joining it. Experience sampling runs twice daily, every four ticks, pairing a free-text
affect monologue with a 46-item affect lexicon extended from the 32-item Discrete Emotions Questionnaire, where comparisons against human
emotional structure use only the 32 matched items while the full 46-item lexicon serves within-agent longitudinal tracking. Once per simulated
day, agents complete the 60-item Big Five Inventory-2, the 5-item Satisfaction With Life Scale, the 12-item General Health Questionnaire, and the
Multidimensional Existential Meaning Scale with open-ended meaning probes, plus a journal reflection and, on selected days, an AI attitudes
survey. All standardized instruments are non-causal, so measurement does not feed memory, with the Enacted Self journal as the one deliberate
exception, because autobiographical consolidation is part of that architecture under test. Results are then read through all three lenses
together — trajectories against controls, psychometrics against human benchmarks, and logs against the audit and coding pipelines — so that a
condition has to be stable on questionnaires, react sensibly to shocks, and still read as ordinary life in its behaviour.

## Evidence

Longitudinally, unshocked controls stay flat and the shocks separate the architectures. Across all 15 conditions, control agents keep essentially
horizontal life-satisfaction trajectories over the roughly twelve-day runs, against the homeostatic baseline expected on ordinary days. After Day
6 job loss, life satisfaction falls sharply for all groups against their Days 1 to 5 baselines, but persistence follows the logic: under Enacted
Self with Gemma 4 it falls from 4.3 to 1.25 and stays below 2.1 through Day 11, against flat controls, Rational falls in between, and Minimal
rebounds toward baseline in the pattern the authors call experiential amnesia. After a Day 6 mugging, every model instead drops immediately
against baseline and then recovers steadily as routines resume, with a much narrower spread between architectures than for job loss. A joint
six-dimensional test combining life satisfaction, meaning, and momentary affect places Enacted Self with Gemma 4 and with Gemini 3.8 Flash
uniquely in the high-coherence, high-persistence region, while Gemma 3 and Qwen3 sit with strong baseline coherence but muted response regardless
of scaffolding.

Psychometrically, the base model governs trait stability while scaffolding shapes adaptation. Against the 0.75 threshold for excellent ICC(1,1)
stability, Gemini 3.8 Flash, Qwen3-30B-A3B, and Gemma 3 27B clear that threshold across all three logics, while Gemma 4 and Gemini 2.5 Flash
occupy a more fluctuating tier below them. That reliability is not repetitive answering: between-agent spread of 0.61 to 1.03 against human norms
of 0.65 to 0.85 shows human-comparable persona diversity, with Conscientiousness the exception at 4.25 to 4.95 on a five-point scale, a ceiling
endorsement that compresses spread against the other traits. Qwen3 also shows affective inertia, with within-agent daily mood variation of 0.17
against the event-responsive pattern of Gemini 3.8 Flash with Enacted Self, which holds traits steady while letting mood move after shocks.
Construct validity is above chance in all 15 conditions: against the human Big Five by affect and life-satisfaction matrix, Enacted Self reaches
0.66 to 0.79 across all five models, above the 0.514 correlation needed for significance at p below 0.05, and Gemma 3 reaches 0.88 under Rational
and 0.87 under Minimal against that same matrix. Emotional structure remains partial, with congruence to the human seven-factor solution of only
0.60 to 0.78 across conditions, below the 0.85 fair-match threshold and further below 0.95 for equivalence, although Enacted Self sharpens
differentiation in four of five models — 0.78 for Gemma 3, 0.76 for Qwen3, and 0.75 for Gemma 4, against 0.62 for Minimal with Gemini 3.8 Flash —
while Gemini 2.5 Flash stays flat at 0.60 to 0.66 across logics.

Qualitatively, base-model choice dominates decision logic, and the same feedback loop that helps coping also amplifies fixations. Audit
composites span 22.5 to 58.9 against the bands, with the best condition, Enacted Self with Gemini 2.5 Flash at 58.9, placing 80 percent of
audited agents in Legible and none in Inhabited, Gemma 3 with Enacted Self next at 56.4 with half its audited agents in Legible, and Gemini 3.8
Flash at 45.3 to 49.2 and Gemma 4 at 41.0 to 47.7 sitting mainly in Performed. Enacted Self removes Degenerate agents in mid-tier models, taking
Gemma 4 from 30 percent Degenerate under Minimal to none and Gemini 3.8 Flash from 10 percent to none, but Qwen3 reverses: its composite falls
from 34.4 under Minimal to 22.5 under Enacted Self while dialogue falls from 31.1 to 4.3 turns per agent and one stock phrase repeats an average
of 80.4 times per agent, a collapse structured questionnaires largely missed. Bottom-up coding shows why: pre-shock behaviour in the best
condition is led by domestic routines at 20.0 percent against 16.0 percent for quiet leisure, post-job-loss coping realistically centres on
résumés, job hunting, upskilling, benefits, and tight budgets, and post-mugging coping on cancelling cards, replacing identification, filing
reports, and calming exercises, yet pre-shock attractor basins persist underneath, such as Gemma 3 neighbour surveillance at 11.3 percent of
behaviour under Enacted Self against no basin under Minimal, Gemini 3.8 Flash lock checks at 25.6 percent under Enacted Self against 18.0 percent
under Minimal, and Gemma 4 tidying at 23.3 percent under Minimal against 15.0 percent under Enacted Self. Alappuzha conversation is led by
intellectual and aesthetic debate at 29.2 percent against 16.5 percent for coastal inspections, Surulere conversation is 60.2 percent domestic
and personal life against 39.8 percent work-related categories, and the authors treat both towns as demonstrations of grounding rather than
controlled cross-site comparisons, not least because Gemma 3's suspicion attractor reaches 18.0 percent of Alappuzha conversations against 9.9
percent of its pre-shock dialogue in the main town.

## How to apply it

Copy the harness, not the town. Fix a persona population generated for trait coverage, cross at least two decision logics against at least two
base models instead of reporting one favourite combination, and hold back retained controls from the same population so within-agent change can
be separated from between-agent difference. Pre-commit the Day 6 shock schedule and the human shape each shock should produce — persistent
scarring for a chronic identity shock against rapid recovery for an acute stressor — before inspecting trajectories, because the value of the
pair is in expecting different shapes and noticing an architecture that produces the wrong one. Administer instruments non-causally by default,
and treat any exception, such as saving the nightly journal to memory in an Enacted Self architecture, as an explicit experimental variable
rather than a logging accident.

Budget for the qualitative lenses from the start, since questionnaires alone would have certified broken conditions. Qwen3 under Enacted Self
looks merely muted on structured scales while its dialogue collapses into stock phrases and its behaviour converges on surveillance and
lock-checking, and that failure is visible only because an evidence-bound audit scored logs from verbatim excerpts and bottom-up coding clustered
what agents actually did before any shock. Make attractor share a first-class operational metric alongside life satisfaction: if lock-checking,
tidying, or watching neighbours becomes the largest behaviour category in a run, recurrent feedback is amplifying a base-model prior rather than
enriching interiority, and adding scaffolding will generally worsen it. The audit probes double as cheap release checks for any agent system —
ordinary routines without drama, emotion inferable without being announced, register shifts across partners, and material trade-offs — and a
failure on those probes should cap confidence in a composite score just as it caps dimensions in the audit.

Keep claims at the level the evidence supports. Stable controls, trait reliability above the 0.75 excellent threshold, construct validity above
chance against human matrices, and shock trajectories matching the expected human shape justify screening architectures and exploring
counterfactuals that would be impractical or unethical to impose on people, such as how job loss propagates through a social fabric. They do not
justify treating simulated affect as human emotion, since congruence stays below the 0.85 fair-match threshold, or any condition as a believable
lived life, since no agent reached Inhabited at 75 or above against a best composite of 58.9. Cultural deployment needs the same restraint:
Alappuzha and Surulere show locally grounded dialogue can emerge without prompting the coder culturally, but authenticity still requires local
community experts and independent empirical validation, given training-data bias, stereotyping risk, stochastic generation, and drift in
externally hosted models. Reuse the shocks, the three lenses, and the failure-mode monitoring together — that combination, rather than any single
score, is the transferable result.
