[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Agent Scores and Results: How the Two Leading Agents Work a Run
**In one sentence:** The two leading agents beat expert solutions within about four hours and keep improving late, but differ in pacing — GPT-6.1 Sol works in many small steps until the last hour while Claude Opus 5.5 works in fewer larger steps and stops earlier — and their best methods mostly tailor or combine existing field methods, sometimes replacing the expert method entirely.
## Key points
- Mean margins over expert solutions are −3.0 and −0.5 points after one hour and +5.4 and +3.4 after two hours, and reach +8.6 and +8.3 by four hours, when both agents' 95% intervals lie above zero (lower bounds +4.7 and +4.3) and mean scores reach 87% of mean final scores.
- Among runs still working at eight hours, the score rises from the eight-hour checkpoint to the end in 60% of Claude Opus 5.5 runs and 76% of GPT-6.1 Sol runs, and by more than five points in 12% and 21%.
- Claude Opus 5.5 ends 74% of its runs with at least two hours left versus 39% for GPT-6.1 Sol; median runs stop after 8.3 and 11.7 hours, and mean run lengths are 7.3, 8.6, and 7.9 hours for Claude Opus 5.5, GPT-6.1 Sol, and GLM-5.3.
- Claude Opus 5.5 saves a median of 7 versions per run and GPT-6.1 Sol 27; most Claude runs save ten or fewer versions while most GPT-6.1 Sol runs save more than ten.
- The final solution is usually the best of the evaluated ones: GPT-6.1 is "the best in 82%" of runs, with 15% ≤ 5 below and the rest > 5 below (Figure 7(d)).
- An LLM judge traces best final methods to prior work: on 51% of tasks the standard field method tailored to data and metric, on 45% a combination of existing methods (96% of these rated non-obvious), one transfer from another field, three unclassified; counting non-obvious combinations plus the transfer, the best method goes beyond tailoring on 44% of tasks.
- On six tasks the leading agents replace the expert method (Table 4), e.g. force-field CO2 energies in pores instead of random forest on published descriptors (60.3 / 65.2), and alignment plus tree search instead of alignment-free word statistics for gene trees (47.0 / 55.5).
---
## Figure 7: two leading agents use a run differently
**Covers:** Figure 7 caption and panels (a)–(d)

> "Figure 7 The two leading agents use a run differently. GPT-6.1 Sol saves many more versions per run than Claude Opus 5.5, and most of its runs end in the twelfth hour, while the runs of Claude Opus 5.5 end throughout the 12 hours. For both, the final solution is usually the best of the evaluated ones, and runs that are still working at eight hours often still improve. (a) Share of runs by the number of versions saved. (b) Share of runs ending in each hour. (c) Change of the score from the eight-hour checkpoint to the end, over the runs still working at eight hours. (d) The final score against the best earlier checkpoint, and the share of runs in which the final solution is the best of the evaluated ones, over the runs evaluated at every checkpoint."

Panel details from the chunk body:

| Panel | What it shows | Values stated |
|---|---|---|
| (a) Versions saved | Share of runs by number of versions saved | Claude Opus 5.5 median 7, GPT-6.1 Sol median 27; most Claude runs ≤ 10 versions, most GPT-6.1 Sol runs > 10 |
| (b) Ending hour | Share of runs ending in each hour | Most GPT-6.1 Sol runs end in the last hour; Claude runs end throughout the 12 hours; median stop 8.3 h (Claude) vs 11.7 h (GPT-6.1 Sol) |
| (c) 8 h → end change | Change of B from the 8-hour checkpoint to the end, over runs still working at 8 h | Rises in 60% (Claude) and 76% (GPT-6.1 Sol); rises by more than 5 points in 12% and 21%; GPT-6.1 categories read as fell / same / rose by 5 or less 17% / 55% / rose by more than 5 21% (42 runs) |
| (d) Final vs best earlier | Final score against best earlier checkpoint | GPT-6.1 "the best in 82%", 15% ≤ 5 below, remainder > 5 below |

## Example run: structural breaks in time series
**Covers:** Example run leading into Section 5.3.2

- The agent set instances aside and scored them only once at the end: "They gave 0.83 and 0.80, in line with its development estimate of 0.81, and the agent kept this version as its final solution."
- "It saved 32 versions and ended the run at 11.9 hours with a final score of 56.0, the highest of any run on the task and about 44 points below the upper bound."
- "Three features of this run return in the analyses below. The agent kept improving late, making its largest gain after the four-hour checkpoint and using nearly all of its 12 hours (Section 5.3.2). That gain came from a pattern that it had found in the data (Section 5.3.3). Finally, it kept a check that its tuning never touched (Section 5.3.4)."

## 5.3.2 Progress over Time
**Covers:** Section 5.3.2

- "On average, the leading agents surpass the expert solutions early in a run. Their mean margins are −3.0 and −0.5 points after one hour and +5.4 and +3.4 after two (Figure 4(b))."
- "At two hours the 95% interval of Claude Opus 5.5 lies above zero (lower bound +0.3), and that of GPT-6.1 Sol does not yet (−1.9)."
- "By four hours, at +8.6 and +8.3, both intervals lie above zero (lower bounds +4.7 and +4.3), and the mean scores of both agents reach 87% of their mean final scores."
- "GLM-5.3, by comparison, starts below the expert baseline and has a margin of +0.5 points by four hours."
- "Progress does not end there, and runs that keep working often still improve late. Gains after four hours can be large, as in the run above, which made its largest gain between its four-hour and eight-hour checkpoints."
- Run-time use: "Claude Opus 5.5 ends 74% of its runs with at least two hours left, and GPT-6.1 Sol 39%."
- "On average, Claude Opus 5.5, GPT-6.1 Sol, and GLM-5.3 run for 7.3, 8.6, and 7.9 hours, and 30%, 30%, and 26% of their runs end within six hours."
- "Grok 4.7 stops after 2.6 hours on average and ends 91% of its runs within six hours, in part because of how it interacts with its harness (Section C)."
- "Within each agent, run length and score are only weakly associated, with Spearman correlations of 0.05 for Claude Opus 5.5 and 0.31 for GPT-6.1 Sol."
- Pacing: "GPT-6.1 Sol thus works in many small steps, and Claude Opus 5.5 in fewer, larger ones."

## Table 4: agents replace the expert method on six tasks
**Covers:** Table 4

> "Table 4 On these six tasks, the leading agents use a method of their own in place of the method of the expert solution. Each row gives the expert solution, what the two leading agents do instead, and their scores. × marks a run below the expert baseline."

| Problem | Expert solution | What the agents do differently | Claude Opus 5.5 | GPT-6.1 Sol |
|---|---|---|---|---|
| CO2 uptake of porous frameworks | Random forest on published descriptors | Force-field CO2 energies inside the pores | 60.3 | 65.2 |
| Commuting flows between regions | Graph-attention embeddings of origins and destinations | A gravity model of spatial interaction stacked with flow features in one run, forests and a neural mean model in the other | 40.8 | 52.8 |
| News stance detection | Small network on term counts | Separate relatedness and stance stages, with refutation and hedging features | 51.9 | 52.7 |
| Structural breaks in time series | Boosted trees on 78 features | Wider boundary features, with an inferred lattice of increments in one run | 40.1 | 56.0 |
| Gene trees from protein sequences | Alignment-free word statistics | Alignment and tree search, with a likelihood model in one run | 47.0 | 55.5 |
| Confluence proofs for rewriting systems | Prover portfolio written by experts | Their own prover portfolio, with one run reporting testing on about 800 instances of its own | 57.3 | 25.8 × |

## 5.3.3 How the Methods Are Built
**Covers:** Section 5.3.3

- "The best methods of the leading agents are mostly built from methods that their fields already have, and what the agents contribute is how they tailor and combine them."
- "For each task, an LLM judge traces the best final method of the two leading agents to prior work (Section D). On 51% of tasks it is the standard method of the field, tailored closely to the data and the metric of the problem."
- "On 45% it combines existing methods, often from different strands of a field, into a pipeline built for the problem, and the judge rates 96% of these combinations as non-obvious."
- "One method is transferred from another field, and three are left unclassified."
- "Counting the non-obvious combinations and the transferred method, the best method goes beyond tailoring on 44% of tasks."
- Data-driven observation: "In seizure detection from EEG, Claude Opus 5.5 finds that models trained across patients fail on its validation data, drops them, and judges each recording against its own range, which lifts its development score from 0.14 to 0.53. On the held-out test instances the run scores 33.0, the highest of the four runs on the task."
- "On structural breaks in time series, both leading agents notice that some series take a limited set of repeated values."
- Field-method examples: "On CO2 uptake, both compute the force-field and electrostatic energies of the CO2 molecule inside the pores." / "On commuting flows, Claude Opus 5.5 fits the gravity model of spatial interaction to each instance before learning the rest, and on gene trees both align the protein sequences with substitution matrices."
- Combined-method examples: gene regulatory networks — "GPT-6.1 Sol takes directional evidence from how the distribution of expression changes along the observation order, as SINCERITIES does (Papili Gao et al., 2018), adds a prior over cyclic graphs, and trains an edge scorer on thousands of networks drawn from a simulator. With the trained scorer, the run reaches 71.7, the highest score on the task."
- Chlorine prediction — "Claude Opus 5.5 identifies the hydraulics of each scenario with the Hazen–Williams relation, moves chlorine through the pipes with a Lagrangian transport simulator of the kind that EPANET implements (Rossman, 2000), and takes the median prediction over an ensemble of pipe volumes. The run reaches 67.3, ahead of every other run on the task."
- Cross-field transfer — "On shifted and rotated test functions whose family structure the statement makes public, Claude Opus 5.5 brings a technique from signal processing into black-box optimization. It locates the hidden shift of a Schwefel component with a matched filter, the technique used to find a known pulse in a noisy signal. This step cuts its development error from 1.47 to 0.53, and the run has the highest score on the task at 72.2."
