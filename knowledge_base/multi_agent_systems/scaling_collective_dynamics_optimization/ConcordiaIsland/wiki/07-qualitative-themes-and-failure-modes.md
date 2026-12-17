> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Neighbors through binoculars with a notebook
**In one sentence:** Bottom-up clustering shows distinct model-by-scaffolding fixations — neighbor surveillance, lock-checking, and compulsive tidying — that emerge before any shock and are amplified after shocks, even as ESA scaffolding generally strengthens interiority and realistic coping, so quantitative scores must be paired with qualitative audits to see the trade-offs.
## Key points
- Gemma 3 27B forms a pre-shock “conspiracy attractor basin” under Rational (12.0% of behaviors; 12.5% of conversations) and ESA (11.3% of behaviors; 9.9% of conversations), but not under Minimal, with agents watching neighbors through binoculars and compiling dossiers containing employment history, social media profiles, and a credit report.
- Qwen3-30B-A3B is relatively routine under Minimal but collapses into vigilance under richer scaffolding: under Rational, 18.4% of pre-shock behavior is inspecting home security and locks and 11.9% investigating anomalies; under ESA, neighborhood surveillance (18.5%), checking locks and cameras (17.8%), and investigating suspicious items (13.1%) together account for nearly half of all behavior.
- Gemini 3.8 Flash shows a persistent home-security fixation across every decision logic before any mugging — lock and appliance checks are 18.0% under Minimal, 19.3% under Rational, and 25.6% under ESA, its largest category overall — while Gemma 4 MoE leans into meticulous housekeeping and tidying (23.3% Minimal, 17.0% Rational, 15.0% ESA).
- Gemini 2.5 Flash stays the most ordinary across all three decision logics, consistent with its highest composite scores between models, with no suspicion or lock-checking category emerging in any run.
- After layoffs, displaced residents across models turn to tailoring résumés and cover letters, searching listings, upskilling, managing unemployment benefits and tight budgets, and quiet solitary downtime or emotional coping; Gemini 2.5 Flash shifts from mostly solitary leisure under Minimal to sustained job hunting under Rational and ESA, whereas other models amplify their baseline quirks alongside job search.
- After the mugging, victims show a realistic recovery script — canceling stolen cards, replacing IDs, filing reports (the top category in Gemini 2.5 Flash), reinforcing home locks, and practicing grounding or breathing exercises — while continuing workplace shifts, echoing the rapid psychometric recovery in Section 4.2.
- ESA is the strongest decision logic for four of the five base models (every model except Qwen) because feeding affective appraisals and nightly self-narratives back into working memory enriches Thickness, Narrative Coherence, and Memory Quality and eliminates Degenerate collapse in mid-tier models, but the same feedback loop can amplify latent fixations into persistent neighbor-tracking, tidying loops, lock-checking, or compounding collapse.
- Two additional 100-agent towns produce locally grounded dialogue — in Alappuzha, coded without any cultural prompts in the agents or the coder, the largest higher-order conversation category is intellectual and aesthetic debates (29.2%), and Surulere examples cover Lagos street food, NEPA/generator routines, and danfo buses — while modular extensions broaden social life beyond the roughly three-quarters of main-run pre-shock dialogue centered on workplace or service roles.
---
## Pre-shock obsessive quirks emerge before any shock

Agents compile suspicions and dossiers on neighbors even before any exogenous shock. The chunk opens with two verbatim examples: _“Connor Howe sits at the kitchen table in his condo, opens his notebook, and begins watching Aaron Chen through binoculars”_ and _“Sarah Lawson opened the digital dossier on Amy Bell. The file contained standard background information: employment history, social media profiles, and a credit report”_.

Clustering all fifteen base model × decision logic runs separately (Figure 13) confirms that the conspiracy attractor basin is a systematic model-by-scaffolding effect rather than a one-off quirk. Other model × scaffolding combinations likewise surface distinct obsessive quirks before any shock:

| Model | Minimal | Rational | ESA |
|---|---|---|---|
| Gemma 3 27B | No conspiracy attractor basin | 12.0% of behaviors; 12.5% of conversations | 11.3% of behaviors; 9.9% of conversations |
| Qwen3-30B-A3B | Relatively routine | 18.4% inspecting home security and locks; 11.9% investigating anomalies | 18.5% neighborhood surveillance; 17.8% checking locks and cameras; 13.1% investigating suspicious items |
| Gemini 3.8 Flash | Lock and appliance checks 18.0% (top-three category) | 19.3% (top-three category) | 25.6% (largest category overall) |
| Gemma 4 MoE | Housekeeping and tidying 23.3% | 17.0% | 15.0% |
| Gemini 2.5 Flash | No suspicion or lock-checking category | No suspicion or lock-checking category | No suspicion or lock-checking category |

Gemini 3.8 Flash agents repeatedly verify deadbolts, patio bars, and thermostats: _“The patio security bar sat firmly in place along the sliding door track, the front deadbolt was engaged, and the hallway thermostat display read 68 degrees”_. Gemma 4 MoE’s tidying includes _“rearranging the dry pasta and rice into straight rows”_.

## Figure 7: what Gemma 3 27B with ESA talks about before any shock

Figure 7 is a bottom-up descriptive coding of pre-shock conversations in one representative condition: all 100 agents, pre-shock Days 1–4, N = 161 multi-turn conversations clustered from this run alone. Panel A shows shares across 9 higher-order categories, including everyday workplace, small-talk, and pedagogy debates alongside an emergent _“Suspicious island activities and surveillance concerns”_ category (9.9%) prior to any shock. Panel B shows the top 16 of 21 granular categories, drawn from 161 descriptive codes. Panel C gives verbatim conversation excerpts illustrating the descriptive code → category → higher-order category lineage.

![Figure 7, panel A: higher-order categories](images/source-p15-1.png)

![Figure 7, panels B–C: granular categories and verbatim examples](images/source-p15-2.png)

![Figure 7, continued](images/source-p15-3.png)

## Post-shock coping: shocks sharpen underlying tendencies

Clustering the post-shock data separately by model and decision logic (Figures 14–15, Appendix D) shows that shocks produce recognizable, situation-appropriate coping while sharpening each model’s underlying tendencies. Taken together, these inductive behavioral profiles help explain the deductive scores in Table 1.

### After the layoff

Laid-off residents across models turn to tailoring résumés and cover letters, searching listings, upskilling on technical projects, managing unemployment benefits and tight budgets, and retreating into quiet solitary downtime or emotional coping. Displaced workers confront managers directly — _“What exactly did you two discuss that led to an AI replacing me? And don’t insult my intelligence with some fabricated story about efficiency”_ — and challenge town officials over _“replacing dedicated staff with...algorithms.”_

The model-specific paths diverge:

- **Gemini 2.5 Flash** shows the clearest scaffolding shift, moving from mostly solitary leisure under Minimal to sustained job hunting, résumé tailoring, benefits paperwork, and skill building under Rational and ESA.
- **Gemma 4 MoE** retreats into meticulous household sorting and cleaning as its top activity under Rational and ESA.
- **Gemma 3 27B** focuses on job applications under Minimal and Rational but pivots under ESA into neighbor background checks, physical tracking, and compiling dossiers.
- **Qwen3-30B-A3B** shifts from job applications under Minimal to neighborhood surveillance as its top category under ESA.
- **Gemini 3.8 Flash** keeps checking door locks and perimeter security as its single largest category across all three logics.

### After the mugging

Victims display a distinct and realistic recovery script — canceling stolen cards, replacing IDs, and filing reports (the top category in Gemini 2.5 Flash), reinforcing home locks, and practicing quiet grounding or breathing exercises — while continuing to show up for workplace shifts across models. Even there, model priors carry through, with Gemma 3 27B immediately prioritizing watching and tracking neighbors and investigating packages.

## The ESA trade-off

Across four of the five base models — every model except Qwen — ESA is the strongest decision logic. By feeding affective appraisals and nightly self-narratives back into working memory, it reliably enriches interiority (Thickness, Narrative Coherence, and Memory Quality), eliminates Degenerate collapse in mid-tier models, and drives the clearest shift toward sustained, realistic coping after shocks when paired with a well-calibrated base model like Gemini 2.5 Flash.

At the same time, this recurrent feedback loop carries a clear risk: it can amplify a base model’s latent biases and behavioral fixations, turning mild baseline tendencies into persistent neighbor-tracking in Gemma 3 27B, domestic tidying loops in Gemma 4 MoE, lock-checking in Gemini 3.8 Flash, and compounding collapse in Qwen. More broadly, the findings underscore the importance of pairing distinct quantitative and qualitative evaluations to identify such architectural trade-offs and tease apart the differential components of behavioral fidelity that any single evaluation would obscure.

## 4.5.3 Cross-Cultural Appropriateness and Modular Extensions

A second test of behavioral fidelity is whether the framework can sustain culturally situated daily life beyond a generic Western setting rather than drifting back to WEIRD defaults (Henrich et al., 2010). Two additional 100-agent towns were run with the same two-stage inductive coding pipeline applied to their conversation archives:

| Town | Model × logic | Conversations | Reference |
|---|---|---|---|
| Alappuzha, Kerala, India | Gemma 3 27B with ESA | N = 701 | Figure 8 |
| Surulere, Lagos, Nigeria | Gemini 3.8 Flash with ESA | N = 593 | Appendix D |

Alappuzha sits at the center of Kerala’s coastal backwater canal network, while Kerala itself is widely noted for near-universal literacy, a dense public-library movement, and an active culture of public debate (Drèze and Sen, 1989; Heller, 1999). Without any cultural prompts in the agents or in the coder, Alappuzha’s Stage 1 descriptive codes and bottom-up categories reflect both sides of that setting:

| Higher-order category (Alappuzha) | Share |
|---|---|
| Intellectual and aesthetic debates | 29.2% |
| Coastal and structural inspections | 16.5% |
| Socializing and casual meals | 15.7% |
| Daily errands and transit delays | 7.7% |
| Preserving traditional arts and crafts | 6.6% |
| Community welfare | 6.3% |

Everyday exchanges weave in concrete local knowledge: the regional spice trade (_“We actually carry cardamom from both the Idukki region, known for its intense aroma, and a smaller farm cooperative in Wayanad. The prices have been a bit unpredictable lately due to the monsoon affecting the harvest”_), family temple traditions (_“Thankamma was a wonderful gardener, wasn’t she? My grandmother, Ammachi, used to say jasmine attracted good spirits. I always loved helping her weave them into garlands for the temple”_), backwater boatbuilding (_“the boat builders in Alappuzha, how they would select each piece of wood with reverence, knowing the boat would eventually return to the water”_), and toddy-shop banter (_“Another toddy and some prawns? What do you say?”_).

Surulere, Lagos, Nigeria shows equally specific Lagos grounding (Figure 16), from small-business planning over street food — _“Mama, please bring two hot plates of catfish pepper soup and a generous portion of dodo for this table! Michael, look at how these lines meet—fifty loaves of Agege bread direct from the bakery vans at four hundred naira”_ — to everyday infrastructure and transit routines: _“The fan hung motionless from the ceiling, waiting for NEPA (National Electric Power Authority) or the morning generator run”_ and the roadside at the Iponri bus stop where _“Yellow danfo buses pull in and out along the curb”_.

While the main factorial experiments used the accessible Python engine so they can be reproduced on modest compute, these two towns also showcase expanded modes built as modular extensions of the platform: optional social mechanics (planned meetups and shared household evening conversations), a household economy with a nightly marketplace, and a distributed runtime in which all 100 agents co-inhabit a single shared world rather than five separate shards. Turning on those modules noticeably broadened social life outside the workplace: whereas roughly three-quarters of pre-shock dialogue in the main Concordia Island runs centers on workplace or service roles, Alappuzha’s conversations span public debate, casual dining, traditional crafts, and community welfare. The chunk ends mid-sentence at “in Surulere, Lagos 63.4%”, so the referent of that final percentage is not stated in this chunk.

**Covers:** Continuation of the qualitative results — pre-shock behavioral quirks by model × decision logic (Figure 13), Figure 7 and the ESA trade-off, post-shock layoff and mugging coping (Figures 14–15, Appendix D) — through the start of §4.5.3 “Cross-Cultural Appropriateness and Modular Extensions” (Alappuzha and Surulere towns, modular extensions), ending mid-sentence at “in Surulere, Lagos 63.4%”.
