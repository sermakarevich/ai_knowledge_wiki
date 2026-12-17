# neighbors through binoculars with a notebook

neighbors through binoculars with a notebook open ( _“Connor Howe sits at the kitchen table in his condo,_
_opens his notebook, and begins watching Aaron Chen through binoculars”_ ) and even compile dossiers
on their neighbors ( _“Sarah Lawson opened the digital dossier on Amy Bell._ _The file contained standard_
_background information:_ _employment history, social media profiles, and a credit report”_ ). Notably this

suspicion emerges even before any exogenous shock in Gemma3 runs. Clustering all fifteen base

model × decision logic runs separately (Figure 13) confirms that this conspiracy attractor basin is

a systematic model-by-scaffolding effect rather than a one-off quirk: it appears in Gemma 3 27B

under Rational (12.0% of behaviors; 12.5% of conversations) and ESA (11.3% of behaviors; 9.9% of

conversations), but not under Minimal.

Other model × decision logic combinations surface equally distinct obsessive quirks before any

shock (Figure 13). Qwen3-30B-A3B looks relatively routine under Minimal, but under richer scaffold
ing it collapses into vigilance: under Rational it spends 18.4% of pre-shock behavior inspecting home

security and locks and 11.9% investigating anomalies, and under ESA nearly half of all behavior

goes to neighborhood surveillance (18.5%), checking locks and cameras (17.8%), and investigating

suspicious items (13.1%). Gemini 3.8 Flash shows a persistent home-security fixation across every

decision logic, again even before any mugging takes place, placing lock and appliance checks in its

top three categories under Minimal (18.0%), Rational (19.3%), and ESA (25.6%, its largest category

overall), with agents repeatedly verifying deadbolts, patio bars, and thermostats ( _“The patio security_
_bar sat firmly in place along the sliding door track,_ _the front deadbolt was engaged,_ _and the hallway_
_thermostat_ _display_ _read_ _68_ _degrees”_ ). Gemma 4 MoE instead leans into meticulous housekeeping

and tidying across logics (23.3% under Minimal, 17.0% under Rational, and 15.0% under ESA, e.g.,

_“rearranging the dry pasta and rice into straight rows”_ ). By contrast, Gemini 2.5 Flash stays the most

ordinary across all three decision logics, consistent with its highest composite scores between models,

with no suspicion or lock-checking category emerging in any run.

Clustering the post-shock data separately by model and decision logic (Figures 14–15, Appendix D)

shows that shocks produce recognizable, situation-appropriate coping while sharpening each model’s

underlying tendencies. After losing their jobs, laid-off residents across models turn to tailoring résumés

and cover letters, searching listings, upskilling on technical projects, managing unemployment benefits

and tight budgets, and retreating into quiet solitary downtime or emotional coping. Displaced workers

confront managers directly ( _“What exactly did you two discuss that led to an AI replacing me?_ _And_
_don’t insult my intelligence with some fabricated story about efficiency”_ ) and challenge town officials
over _“replacing dedicated staff with...algorithms.”_ Gemini 2.5 Flash shows the clearest scaffolding

shift, moving from mostly solitary leisure under Minimal to sustained job hunting, résumé tailoring,

benefits paperwork, and skill building under Rational and ESA. In the other models, however, the layoff

amplifies baseline quirks alongside job search: Gemma 4 MoE retreats into meticulous household

sorting and cleaning to cope as its top activity under Rational and ESA; Gemma 3 27B focuses on

job applications under Minimal and Rational but pivots under ESA into neighbor background checks,

physical tracking, and compiling dossiers; Qwen3-30B-A3B shifts from job applications under Minimal

to neighborhood surveillance as its top category under ESA; and Gemini 3.8 Flash keeps checking

door locks and perimeter security as its single largest category across all three logics.

After the mugging, victims display a distinct and realistic recovery script—canceling stolen cards,

replacing IDs, and filing reports (the top category in Gemini 2.5 Flash), reinforcing home locks, and

practicing quiet grounding or breathing exercises—while continuing to show up for workplace shifts

across models, echoing the rapid psychometric recovery seen in Section 4.2. Even there, model priors

carry through, with Gemma 3 27B immediately prioritizing watching and tracking neighbors and

investigating packages.

Taken together, these inductive behavioral profiles help explain the deductive scores in Table 1.

14

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents

Gemma 3 27B · ESA: what agents talk about before any shock

_All 100 agents, pre-shock Days 1–4 · N = 161 conversations · categories clustered from this run only_

![](../images/source-p15-1.png)

**Digital systems, servers, and**

**data privacy**

C. Verbatim examples: descriptive code → category → higher-order category

**Casual greetings and daily**

**small talk**

**Town budgets, audits, and**

**performance metrics**

![](../images/source-p15-2.png)

**School policies, pedagogy, and**

**student needs**

**Suspicious island activitiesand surveillance concerns**

**Local store operations andretail inventory**

**Municipal permits and civicregulation enforcement**

**personal privacy protectionWorkplace boundaries and**

**Civic volunteering and**
**community event planning**

A. Higher-order categories (K=9)

0 5 10 15 20
Share of coded items (%)

B. Categories (top 16 of 21, from 161 descriptive codes)

Debating software upgrades and dataprivacy

Debating classroom pedagogy andeducational metrics

Balancing workday obligations anddefending personal privacy

Exchanging routine pleasantriesabout weather and mornings

infrastructure and server logsTroubleshooting technical

Investigating suspicious islandmovements and physical files

Chatting while managing grocery anddiner rushes

Auditing island finances anddemanding project metrics

Insisting on administrative data andmetrics

Making casual cafe and weatherobservations

Making casual small talk about booksand coffee

Managing patient records and clinicdigital transition

Enforcing local permits andmunicipal rules

Organizing event logistics andvolunteer committees

Auditing town renovation budgets andallocations

Deflecting inquiries and noticingsuspicious activities

![](../images/source-p15-3.png)

0 2 4 6 8 10
Share of coded items (%)

Auditing town renovation budgets andallocations

Figure 7 | **Bottom-up descriptive coding of pre-shock conversations in a representative condition**
**(Gemma 3 27B with ESA; all 100 agents, Days 1–4).** _𝑁_ = 161 multi-turn pre-shock conversations

clustered from this run alone. **A.** Share across the 9 higher-order categories, showing everyday
workplace, small-talk, and pedagogy debates alongside an emergent _“Suspicious_ _island_ _activities_
_and surveillance concerns”_ category (9.9%) prior to any shock. **B.** Top 16 of 21 granular categories.
**C.** Verbatim conversation excerpts illustrating the descriptive code → category → higher-order

category lineage.

Across four of the five base models—every model except Qwen—ESA is the strongest decision logic: by

feeding affective appraisals and nightly self-narratives back into working memory, it reliably enriches

interiority ( _Thickness_, _Narrative Coherence_, and _Memory Quality_ ), eliminates _Degenerate_ collapse in

mid-tier models, and drives the clearest shift toward sustained, realistic coping after shocks when

paired with a well-calibrated base model like Gemini 2.5 Flash. At the same time, this recurrent

feedback loop carries a clear risk: it can amplify a base model’s latent biases and behavioral fixations—

turning mild baseline tendencies into persistent neighbor-tracking in Gemma 3 27B, domestic tidying

loops in Gemma 4 MoE, lock-checking in Gemini 3.8 Flash, and compounding collapse in Qwen. More

broadly, these findings underscore the importance of pairing distinct quantitative and qualitative

evaluations to identify such architectural trade-offs and tease apart the differential components of

behavioral fidelity that any single evaluation would obscure.

_**4.5.3.**_ _**Cross-Cultural Appropriateness and Modular Extensions**_

A second test of behavioral fidelity is whether the framework can sustain culturally situated daily

life beyond a generic Western setting rather than drifting back to WEIRD defaults (Henrich et al.,

2010). We ran two additional 100-agent towns—Alappuzha, Kerala, India (Gemma 3 27B with

ESA; _𝑁_ = 701 conversations; Figure 8) and Surulere, Lagos, Nigeria (Gemini 3.8 Flash with ESA;
_𝑁_ = 593 conversations; Appendix D)—and applied the same two-stage inductive coding pipeline to

their conversation archives. Alappuzha sits at the center of Kerala’s coastal backwater canal network,

while Kerala itself is widely noted for near-universal literacy, a dense public-library movement, and an

active culture of public debate (Drèze and Sen, 1989; Heller, 1999). Without any cultural prompts in

15

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents

the agents or in the coder, Stage 1 descriptive codes and bottom-up categories in Alappuzha reflect

both sides of that setting. Intellectual and aesthetic debates form the largest higher-order category

(29.2%), alongside coastal and structural inspections (16.5%), socializing and casual meals (15.7%),

daily errands and transit delays (7.7%), preserving traditional arts and crafts (6.6%), and community

welfare (6.3%). Everyday exchanges weave in concrete local knowledge—from the regional spice

trade ( _“We actually carry cardamom from both the Idukki region, known for its intense aroma, and a_
_smaller farm cooperative in Wayanad._ _The prices have been a bit unpredictable lately due to the monsoon_
_affecting the harvest”_ ) and family temple traditions ( _“Thankamma was a wonderful gardener, wasn’t_
_she?_ _My grandmother, Ammachi, used to say jasmine attracted good spirits._ _I always loved helping her_
_weave them into garlands for the temple”_ ) to backwater boatbuilding ( _“the boat builders in Alappuzha,_
_how they would select each piece of wood with reverence, knowing the boat would eventually return to_
_the water”_ ) and toddy-shop banter ( _“Another toddy and some prawns?_ _What do you say?”_ ). Surulere,

Lagos, Nigeria shows equally specific Lagos grounding (Figure 16), from small-business planning over

street food ( _“Mama, please bring two hot plates of catfish pepper soup and a generous portion of dodo_
_for this table!_ _Michael, look at how these lines meet—fifty loaves of Agege bread direct from the bakery_
_vans at four hundred naira”_ ) to everyday infrastructure and transit routines ( _“The fan hung motionless_
_from the ceiling, waiting for NEPA (National Electric Power Authority) or the morning generator run”_ ;
_“stands by the roadside at the Iponri bus stop under the direct heat of the early afternoon sun._ _Yellow_

_danfo buses pull in and out along the curb”_ ).

While our main factorial experiments used the accessible Python engine so they can be reproduced

on modest compute, these two towns also showcase expanded modes built as modular extensions of the

platform: optional social mechanics (planned meetups and shared household evening conversations),

a household economy with a nightly marketplace, and a distributed runtime in which all 100 agents

co-inhabit a single shared world rather than five separate shards. Turning on those modules noticeably

broadened social life outside the workplace. Whereas roughly three-quarters of pre-shock dialogue in

the main Concordia Island runs centers on workplace or service roles, Alappuzha’s conversations span

public debate, casual dining, traditional crafts, and community welfare, and in Surulere, Lagos 63.4%
