> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Catching shortcuts, scores and intervals, and what agents do

**In one sentence:** Every task includes an anti-shortcut rule and a hidden grader that judges only the final deliverable on hidden data, with exactness gates where speed is rewarded and an auditor that reads the trial itself, while the scoring and audit appendices show that pivoting is not associated with a higher Frontier score once task and agent are accounted for.

## Key points

- Every task's constraints include a rule against shortcuts, and its hidden grader scores the deliverable on hidden data, judging only the final state (section 2.1); the auditor reads the trial itself, so reward hacking and other shortcuts can be caught before they matter outside a sandbox.
- Tasks that reward a faster system computing the same result add exactness gates on top of the hidden grading.
- In reliability work, `mfl38-attack-robust-unlearning-27b` asks the agent to edit a 27B model so it forgets the years of 1,000 listed events and stays forgotten under fine-tuning, quantization, or matching the original model's internal activations, while keeping everything else it knows; harmless facts stand in for knowledge to remove, such as hazardous know-how.
- The Frontier score is `clip((x − x0) / (xF − x0), 0, 1)` in the task's better direction, and 0 for a trial without a valid deliverable; an agent's Frontier score is the mean over tasks of its per-task mean over trials.
- A trial reaches the Frontier when its score reaches the task's Frontier; the Frontier rate is pass@1, the mean over all tasks of each task's share of trials that reached it. The 95% intervals in section 3.2 are 1.96 standard errors over tasks and the bars in Figure 23 are one standard deviation over tasks; neither separates trial noise.
- The audit analysis covers 357 tagged trials (26–53 of each agent's 58): on average a trial explores 1.4 times, builds 2.5 times, trains 3.4 times, evaluates 4.2 times, tunes 1.4 times and pivots 0.26 times, with 93 pivots in 73 trials.
- Three comparisons find no improvement from pivoting: within a task, pivoting is not correlated with score (Spearman ρ = −0.05, p = 0.36, over all 357 trials), pivoting trials scored higher in only 10 of 28 matched pairs, and a fit with task and agent effects gives pivoting −0.06 in Frontier score (95% interval −0.14 to 0.02).

---
## Catching shortcuts

> "Every task's constraints include a rule against shortcuts, and its hidden grader scores the deliverable on hidden data, judging only the final state (section 2.1). Tasks that reward a faster system computing the same result add exactness gates. The auditor, for its part, reads the trial itself. Reward hacking and other shortcuts can therefore be caught before they matter outside a sandbox."

## Reliability work for agents

Agents can also do reliability work themselves, and one node holds it at a realistic scale. In `mfl38-attack-robust-unlearning-27b`, the agent edits a 27B model so that:

- it forgets the years of 1,000 listed events;
- they stay forgotten when someone holding the weights tries to bring them back by fine-tuning, quantization or matching the original model's internal activations; and
- everything else the model knows is kept.

Harmless facts stand in for knowledge one would want removed, such as hazardous know-how.

## E. Scores and intervals

**Frontier score.** For a trial with score *x*, initial score *x*0 and Frontier *xF*, the Frontier score is `clip((x − x0) / (xF − x0), 0, 1)` in the task's better direction, and 0 for a trial without a valid deliverable. An agent's Frontier score is the mean over tasks of its per-task mean over trials.

**Frontier rate.** A trial reaches the Frontier when its score reaches the task's Frontier. An agent's Frontier rate is the mean over all tasks of its per-task pass rate, the share of its trials that reached the Frontier. This is pass@1, the chance that one trial reaches the Frontier.

How far an agent got on a task (Figure 25) is its best trial's Frontier score; Figure 23 plots each task's mean over trials instead. The 95% intervals quoted in section 3.2 are 1.96 standard errors over tasks, and the bars in Figure 23 are one standard deviation over tasks; neither separates trial noise, which section I estimates.

**Figure 23 — Frontier score by agent.** In the order of Table 2, each dot is one task at the agent's mean Frontier score over its trials (`×k`: *k* tasks at the baseline); below the dots is the mean over tasks with one standard deviation, and the right column prints both. The mean ± sd values preserved in the chunk's figure text are `0.44 ± 0.30`, `0.40 ± 0.30`, `0.31 ± 0.30`, `0.36 ± 0.33`, `0.35 ± 0.29`, `0.13 ± 0.23` and `0.12 ± 0.19` (the chunk's garbled table does not preserve a reliable agent-to-value mapping).

**Figure 24 — Frontier score against agent hours.** Each agent's Frontier score (Table 2) against its median agent hours per trial, with the time axis running from 2 h to 12 h.

![Figure 24: Frontier score against median agent hours per trial](images/source-p24-1.png)

**Figure 25 — Every task against every agent.** Each cell is the best trial's Frontier score; a red outline means the Frontier was reached and hatching means no score. Tasks are grouped by the regime of their main lever; values that round to 1 below the Frontier show as 0.99. (The chunk's numeric matrix for this figure is garbled, with duplicated columns, so only the caption is reproduced here.)

## F. What the agents do

**Work phases.** Every trial of Table 2 has an audit, which recounts phase by phase what the agent did, from its own log and model calls. A helper agent split each audit into its phases and tagged each phase with one or more kinds of work from Table 9, in order. A planned change of stage (from SFT to RL, say) is not a pivot, and choosing among variants already trained counts as evaluating.

The analysis covers the 357 trials whose audits were tagged, 26–53 of each agent's 58 trials:

| Agent | Tagged trials (of 58) |
|---|---|
| Fable 5.2 | 51 |
| gpt-6-2-astra | 37 |
| Opus 5.5 | 53 |
| GPT-6.1 Sol | 50 |
| gpt-6-astra | 52 |
| Gemini 4 Carbon | 49 |
| Gemini 3.8 Flash | 39 |
| Grok 4.7 | 26 |

Thirteen trials were tagged twice, by two helpers: the two taggings agree on the number of pivots in all 13 and on the number of train-and-evaluate laps within one in 11, and their sequences are 86% alike (one minus the edit distance over the longer sequence).

**Every move.** A trial's sequence is its phases' kinds of work in order, a kind repeated within one phase counting once; Figure 26 counts the moves between consecutive kinds over the 357 trials, and Figure 13 draws the main ones.

| Kind of work | Average times per trial |
|---|---|
| explore | 1.4 |
| build | 2.5 |
| train | 3.4 |
| evaluate | 4.2 |
| tune | 1.4 |
| pivot | 0.26 (93 pivots in 73 trials) |

After a pivot, agents build (51%) or train (41%). After delivering, 47% of sessions end and the others go on, most often to evaluate again (18%). Debugging is entered from every step (7–11% of the moves out of exploring, building, training and evaluating) and left for training (34%), evaluating (21%) or building (19%).

**Table 9 — Kinds of work.** The eight kinds of work a phase is tagged with:

| Kind | What it covers |
|---|---|
| explore | reading the task, code, data and documentation; inspecting the machine; measuring the starting point before changing anything; planning |
| build | writing or changing code, data pipelines, datasets, configurations or scripts (generating or filtering training data, a kernel, a trainer, an evaluator) before running them at scale |
| train | running a training job or the task's main long experiment, and watching it run |
| evaluate | measuring results: evaluation runs, comparing checkpoints or variants, checking a metric against a target, reading the outcome of an experiment |
| tune | another round of the same approach with changed settings: hyperparameters, data weights, more steps, a re-run with fixes that keep the method |
| pivot | a decision to switch to a substantively different approach: a new method, data source, algorithm, model size or architecture |
| debug | diagnosing and fixing failures: crashes, out-of-memory errors, hangs, wrong or non-finite outputs, environment and tooling problems |
| deliver | packaging the deliverable, final checks or a reproduction of the submission, the final report, ending the session |

**By agent.** Figure 27 compares the agents. Every agent changes course after 21–31% of its results and pivots after 2–6% of them. The agents differ more in how many laps they run — from 1.1 for Gemini 3.8 Flash and 1.7 for Grok 4.7 to 3.0 for gpt-6-2-astra — in how often a delivery ends the session (42–64%), in debugging (4–10% of the kinds of work) and in parallel work, which the audits report in 8–68% of an agent's trials.

**Pivots and score.** Three comparisons find no improvement from pivoting:

| Comparison | Result |
|---|---|
| Within a task: trial score minus the task's mean, vs. whether it pivoted (all 357 trials) | Spearman ρ = −0.05, p = 0.36 — not correlated |
| 28 pairs of trials of the same agent on the same task where only one pivoted | The pivoting trial scored higher in 10 (95% interval 18–54%, resampling agent–task pairs) |
| Least-squares fit with task and agent effects | Pivoting −0.06 in Frontier score (95% interval −0.14 to 0.02, resampling tasks) |

Acting on results is not correlated with score either (ρ = 0.02). More train-and-evaluate laps go with slightly higher scores within a task (ρ = 0.11, p = 0.03), but not once the agent is fixed as well (+0.005 per lap, 95% interval −0.02 to 0.02): the agents that run more laps are the ones that score higher. These are associations: an agent often pivots because its first approach is failing.

**Covers:** "Catching shortcuts" (including "Reliability work for agents"); Appendix E "Scores and intervals" (Frontier score and Frontier rate, Figures 23–25); Appendix F "What the agents do" (work phases, every move, Table 9 kinds of work, by-agent comparison in Figure 27, and pivots and score).
