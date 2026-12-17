> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 2 Supplementary Methods
**In one sentence:** Supplementary Methods Sections 2–4 add to Methods M1–M6 the environment settings, design corrections, seed and selection rules, statistical tests and units, PandemicEnv parameters, parsing rules, model list, and NatureEnv knockout results that a reader needs to rerun or judge a study.
## Key points
- In NatureEnv, each nest cavity has six attributes, four of which match honeybee-swarm preferences, and one cavity is a decoy; a foraging score is relative to the most food that any main design collected in that habitat. In RescueEnv, a drone flies three cells per time step, sees two cells around it, recharges at base, risks destruction beside flames, and rubble makes victims harder to detect.
- In the coupled world, each district that is not a hotspot moves a share _c_ (0, 0.25, 0.5 or 0.75) of its victims, as whole sites, into its nearest hotspot; a team capped at four calls at a time queues calls first in, first out. Order quality is the share of orders that are valid, unique and current against the true state when given, and a model's breakpoint is the team size from which _D_(_N_) — the coordinator's fraction rescued minus the best decentralized design's — stays below zero, interpolated on log2 _N_.
- The six corrected designs were the bee, ant and flock designs of NatureEnv and the ant, slime-mould and response-threshold drones of RescueEnv; each correction changed only what the check against the natural source had named. Main comparisons used the original designs and the span-of-control study and later ones the corrected response-threshold drones, with Supplementary Fig. 16c and Supplementary Data 1 (sheet `fixed-designs`) comparing each corrected design with its original on held-out cells under six registered predictions.
- In the evolution of organizations (Methods M4), every genome of a generation ran on five newly drawn worlds with eight drones or on one world of eight districts with 64 drones; in the levels-of-selection studies, offspring copied their parents' genes with each gene flipping with probability 0.02, and a drone's credit counted its rescues, with 0.5 for each of the two rescuers of a trapped victim. Under costly cooperation, sharing was the registered arm and helping was exploratory.
- Each registered comparison of the main grids had two tests with missions and models as units: a two-way cluster bootstrap resampling missions and models independently 10,000 times with replacement, crossed and resampling seeds within each cell, and a linear mixed model of paired differences _dijk_ = _µ_ + _ai_ + _bj_ + _εijk_ fitted by restricted maximum likelihood. A prediction held only if both Holm-adjusted _P_ values were below 0.05 and the difference had the predicted sign or stayed within the registered non-inferiority margin of 3 points for **NatureSwarm** with a coordinator.
- Units and intervals change by study: world instances (a world and a seed) in the growing-team drone and span-world studies, the six task instances with 5 degrees of freedom in the text task, and runs or held-out seeds with a Welch _t_ test or exact permutation test in the evolution and selection studies. The share of a decline that a control removes is the ratio of two losses per doubling, and the law's prediction intervals are its prediction plus or minus 1.96 times the error of its predictions for the other models, growing with distance from the fitted team sizes.
- In PandemicEnv, commuter groups spend a third of each day in the county where they work, with flows from the 2016–2020 American Community Survey; documented cases do not travel and undocumented infections spread at 0.64 times the documented rate. People who come to a testing site are 55 times as likely to be infectious as a random resident, large-airport counties receive introductions at 1.3 times their population share over 14 days, and 2.5% of documented cases are sequenced and confirmed 15 days later.
- Designs gained more in missions where solitary colonies scored lower, but across the eight models gains did not depend on the solitary score (_ρ_ = 0.19, _P_ = 0.48); agents must end every reply with one labelled line per requested quantity, and a reply with no valid option is a parse failure — the agent stays, rests or holds position in NatureEnv and returns to base in RescueEnv. In NatureEnv, the coordinator scored highest with every model (432 episodes per model, Supplementary Fig. 19a).

---
## Environments

In NatureEnv, each nest cavity has six attributes, four of which match the preferences of honeybee swarms [10][,][21], and one cavity is a decoy. A foraging score is relative to the most food that any main design collected in that habitat.

In RescueEnv, a drone flies three cells per time step, sees two cells around it, recharges at base and risks destruction beside flames, and rubble makes victims harder to detect.

## Coupling, call queues and order quality

In the coupled world, each district that is not a hotspot moves a share _c_ (0, 0.25, 0.5 or 0.75) of its victims, as whole sites, into its nearest hotspot.

Where a team was capped at four calls at a time, its calls queued first in, first out.

Order quality is the share of orders that are valid, unique and current against the true state when given.

A model's breakpoint is the team size from which _D_(_N_), the coordinator's fraction rescued minus the best decentralized design's, stays below zero, interpolated on log2 _N_.

## Designs

The six corrected designs were the bee, ant and flock designs of NatureEnv and the ant, slime-mould and response-threshold drones of RescueEnv. Each correction changed only what the check against the natural source had named.

The main comparisons used the original designs, and the span-of-control study and later ones the corrected response-threshold drones. Supplementary Fig. 16c and Supplementary Data 1 (sheet `fixed-designs`) compare each corrected design with its original on held-out cells, with six registered predictions.

The greedy planner and the planner-tool coordinator keep the coordinator's team-wide options and pace. For the switch of **NatureSwarm** with a coordinator (Methods M2), an order cannot be used when it is missing or names no option on the drone's list.

The first build of **NatureSwarm**, with network-wide sharing, was developed with the two Gemini Flash-Lite models and confirmed on new seeds and, in NatureEnv, two unseen models (Supplementary Note 2; sheet `naturesw-outcomes`).

## Seeds, evolution and selection

Supplementary Data 1 (sheet `studies`) gives each study's models and seeds, and Supplementary Table 13 what it cost.

In the evolution of organizations (Methods M4), every genome of a generation ran on five newly drawn worlds with eight drones or on one world of eight districts with 64 drones.

In the levels-of-selection studies, offspring copied their parents' genes, each flipping with probability 0.02, and a drone's credit counted its rescues, with 0.5 for each of the two rescuers of a trapped victim.

Under costly cooperation, sharing was the registered arm and helping was exploratory.

## Statistical tests

Each registered comparison of the main grids had two tests, with missions and models as units.

The first, a two-way cluster bootstrap, resampled missions and models independently 10,000 times with replacement, crossed them and resampled seeds within each cell; its 95% interval spans the 2.5th to 97.5th percentiles of the mean difference. For a registered directional prediction, the _P_ value is the share of resampled means at or beyond zero (or the non-inferiority margin) against the prediction, with a floor of 1 in 10,000; otherwise it is twice the smaller tail share.

The second was a linear mixed model of the paired differences, _dijk_ = _µ_ + _ai_ + _bj_ + _εijk_ for model _i_, mission _j_ and seed _k_, with crossed random offsets for models and missions, fitted by restricted maximum likelihood. We tested _µ_ against a _t_ distribution with the number of models minus one degrees of freedom (three for four models), one-sided for registered directional predictions and two-sided otherwise.

Holm's method adjusted the _P_ values for the number of primary predictions in each study. Verbatim:

> "A prediction held if both adjusted _P_ values were below 0.05 and the difference had the predicted sign or stayed within the registered non-inferiority margin (3 points for **NatureSwarm** with a coordinator, Supplementary Note 6)."

A result that holds under the bootstrap alone varies too much between models to be clear across them, like four of the five gains of **NatureSwarm** with network-wide sharing in Fig. 6a; radio loss held under both tests (sheet `naturesw-outcomes`).

## Units and intervals

Studies without missions had a cluster bootstrap and a second test on units of their own (Supplementary Table 12).

| Study type | Unit | Bootstrap | Second test / degrees of freedom |
|---|---|---|---|
| Growing-team drone studies and span worlds of **NatureSwarm** with a coordinator | World instances (a world and a seed) | Resampled seeds within each world type, models fixed | Mixed model with random instance offsets, fixed model and world effects; degrees of freedom = instances minus world types |
| Sensitivity intervals of Supplementary Table 7 | World instances, also resampling models | Models crossed with world instances | — |
| Text task | The six task instances | — | Random instance offsets, fixed model effects, 5 degrees of freedom |
| Evolution and selection studies | Runs or held-out seeds | — | Welch _t_ test or exact permutation test over all run splits |

The 95% confidence intervals are percentile bootstraps over episodes for means and cluster bootstraps over study units for differences.

The share of a decline that a control removes is the ratio of two losses per doubling.

The prediction intervals of the law's registered tests are its prediction plus or minus 1.96 times the error of its predictions for the other models, which grows with the distance from the fitted team sizes.

Supplementary Data 1 gives every registered outcome (sheet `prereg-stats`) and each main-text estimate's status (sheet `main-text-status`).

## PandemicEnv: parameters and sources

In the transmission model [22][,][23], commuter groups spend a third of each day in the county where they work, with flows from the 2016–2020 American Community Survey. Documented cases do not travel, and undocumented infections spread at 0.64 times the rate of documented ones.

The documented share of infections starts near the values estimated for US counties in 2020 [24], and cases are reported after a gamma-distributed delay, with weekday effects and backlogs fitted to county reports of Johns Hopkins University.

The variant's transmissibility (Methods M1) lies within the range estimated for lineage B.1.1.7 [25], and it is introduced over 14 days.

Counties with a large airport, which every design knows, receive introductions at 1.3 times their share of the population [26]. Counties with wastewater monitoring see a signal computed from their infections by a published shedding model [27][,][28]. A county's mobile testing teams work in its own county or a commuting neighbour's.

People who come to a testing site are 55 times as likely to be infectious as a random resident, a ratio that reproduces the 2021 test positivity of the Dallas-area counties and is in line with how far positivity exceeded prevalence in US states [29].

Tests have the sensitivity of Larremore et al. [30], and, as in US genomic surveillance in 2021 [31], 2.5% of documented cases are sequenced and confirmed 15 days later.

An alert shortens testing and tracing delays, which prevents onward transmission by the fractions modelled by Kretzschmar et al. [32]. In surge transfers, real hospitals receive their reported COVID-19 admissions and decide transfers as their beds fill (Supplementary Note 15).

## 3 Main grids: models, parsing and inference

Supplementary Data 1 lists every design with its source in nature and its gain over solitary agents (sheet `designgains`) and every design's score on every mission (sheets `natureenv-mission-list`, `rescue-mission-list` and `natureenvmissions`).

Designs gained more in missions where solitary colonies scored lower, but across the eight models gains did not depend on the solitary score (_ρ_ = 0.19, _P_ = 0.48).

**Parsing.** Agents end every reply with one labelled line per requested quantity (`RATING:` `7`, `DECISION:` `3`). A reply with no valid option is a parse failure: the agent stays, rests or holds position in NatureEnv and returns to base in RescueEnv.

OLMo 2 7B had the highest rates in NatureEnv and Gemini 2.5 Flash-Lite in RescueEnv (sheets `model-scores` and `parse-by-design`).

## 4 NatureEnv: habitats, models, knockouts and targeted missions

Supplementary Fig. 19 gives each design's score with each of the eight models of the NatureEnv main grid, and Supplementary Fig. 20 the knockouts, the design variants and how fast information spread at what cost (Supplementary Note 2).

Supplementary Data 1 (sheet `larger-model`) gives the replication of both main grids with the MiMo-V2.6-Pro reasoning model.

![Supplementary Figure 19a: mean normalized score of each design with each model](images/source-p74-1.png)

![Supplementary Figure 19b: Spearman correlation between design means of model pairs](images/source-p74-2.png)

![Supplementary Figure 19c: gain over solitary for language-model against rule-based agents](images/source-p74-3.png)

**Supplementary Figure 19** (caption in source): "The coordinator leads with every model, and rule-based agents gain more from broadcast and flocking." **a**, Mean normalized score of each design with each model (432 episodes per model); darker, higher; bold, best for each model. **b**, Spearman correlation between the six design means of two models within each mission family; dots, the 28 pairs of models; bars, means. **c**, Gain over solitary colonies for language-model agents (144 cells per family) against rule-based agents (18 to 30 cells per family), by design (colour) and mission family (marker); dashed line, equal gains. No intervals are drawn.

### Supplementary Table 3: Language models

Every agent, coordinator and messenger in an episode uses the same model, except in the coordinator leases of Supplementary Note 6 (Gemini 4 Argon at the base, Gemini 2.5 Flash-Lite drones).

- MiMo-V2.6-Pro ran only the replication with a larger reasoning model.
- Gemini 3.6 Flash ran only the first out-of-sample test of the span law and the check against its own local designs.
- Mistral Medium 3.1, Gemini 2.5 Flash, gpt-oss 120B and Llama 4 Maverick ran only the second out-of-sample test.
- Gemini 3.5 Flash-Lite, Gemini 3.8 Flash, Gemini 4 Carbon and Gemini 4 Hydrogen ran only the fifth test (Supplementary Note 4).

Supplementary Data 1 (sheet `studies`) gives the models of each study. Self-hosted models ran with vLLM 0.32.0 on Amazon EC2 (one NVIDIA L40S or A10G GPU per server). Identifier is the model name passed to the language-model client (`or/`, OpenRouter; `vllm/`, a self-hosted server). Called is the first and last day in November 2026 with stored episodes of the model. Sampling settings are in Supplementary Section 8.

The eight NatureEnv main-grid models in Supplementary Figure 19a are:

| Model | Developer | Weights | Access and identifier |
|---|---|---|---|
| Gemini 2.5 Flash-Lite | Google | closed | Gemini API, `gemini-2.5-flash-lite` |
| Gemini 3.1 Flash-Lite | Google | closed | Gemini API, `gemini-3.1-flash-lite` |
| Qwen3 8B | Alibaba | open | vLLM, `vllm/qwen3-8b` (Qwen/Qwen3-8B); 2–29 November, thinking disabled |
| Llama 3.1 8B Instruct | Meta | open | vLLM, `vllm/llama3.1-8b`; 2 November, ungated mirror of the official weights |
| OLMo 2 7B Instruct | Allen Institute for AI | open (data and code) | vLLM, `vllm/olmo2-7b`; 2 November |
| Mistral 7B Instruct v0.3 | Mistral AI | open | vLLM, `vllm/mistral-7b`; 2 November |
| Gemma 3 12B | Google | open | OpenRouter, `or/google/gemma-3-12b-it`; 2–3 November, provider recorded per call |
| gpt-oss 20B | OpenAI | open | OpenRouter, `or/openai/gpt-oss-20b`; 2–29 November, low reasoning effort |

Other models listed in Supplementary Table 3 include MiMo-V2.6-Pro (Xiaomi, OpenRouter, `or/xiaomi/mimo-v2.6-pro`, low reasoning effort), Gemini 4 Argon (Google, closed; `or/google/gemini-4-argon` and Gemini API `gemini-4-argon`), Gemini 3.6 Flash, Gemini 2.5 Flash, Mistral Medium 3.1, gpt-oss 120B, Llama 4 Maverick, Gemini 3.5 Flash-Lite, Gemini 3.8 Flash, Gemini 4 Carbon and Gemini 4 Hydrogen, with the restricted roles given above.

### Supplementary Figure 20: knockouts, variants and information spread

**a**, Knockout minus intact design, paired by model and habitat (Gemini 2.5 Flash-Lite and Qwen3 8B), over all missions (144 cells) and by family (36 cells); colour is the intact design, and own inspection and the quorum act only in nest-site selection. The panel headline is: "Most knockouts had no detectable effect."

**b**, Design variants minus their parents (Gemini 2.5 and 3.1 Flash-Lite); coordinator, 3 reports, reads three reports per decision; flock, conditional, follows a neighbour only when its report is better; ringed dots are bee + ant. The panel headline is: "Reading three reports lowered the coordinator's score."

**c**, Share of nest-site episodes that chose the decoy (bars) and mean decision round (dots); 36 episodes per bar. The panel headline is: "Without a quorum, colonies decided last."

**d**, Input tokens per call against colony size (Gemini 2.5 Flash-Lite, four missions; no intervals); _b_ is the fitted power-law exponent.

**e**, **f**, Share of scouts preferring the best cavity two rounds after its first inspection, and of trips to the richest patches 20 time steps after the first trip to them (13 to 35 episodes per bar; hatched, variants). Points and bars are means; error bars are 95% confidence intervals.

Variants named in the figure include Bee, no inspection; Bee, ungraded; Bee, no quorum; Ant, no evaporation; Ant, ungraded; Flock, global; Flock, no independence instruction; Coordinator, 3 reports; Bee + stop signal; Bee + ant vs bee; Bee + ant vs ant; and Flock, conditional. Colour is the intact or parent design (bee orange, ant red, flock blue, coordinator purple), and ringed dots are bee + ant (fill bee, ring ant).

**Covers:** Section 2 Supplementary Methods (Environments through PandemicEnv parameters and sources) and Sections 3–4 (main grids, parsing and inference; NatureEnv habitats, models, knockouts and targeted missions, including Supplementary Figure 19, Supplementary Table 3 and Supplementary Figure 20).
