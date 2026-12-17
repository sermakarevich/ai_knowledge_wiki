# **Catching shortcuts.** Every task’s constraints include

**Catching shortcuts.** Every task’s constraints include a rule against shortcuts, and its hidden grader scores
the deliverable on hidden data, judging only the final state (section 2.1). Tasks that reward a faster system
computing the same result add exactness gates. The auditor, for its part, reads the trial itself. Reward
hacking and other shortcuts can therefore be caught before they matter outside a sandbox.

**Reliability work for agents.** Agents can also do reliability work themselves, and one node holds it at a realistic
scale. In mfl38-attack-robust-unlearning-27b, the agent edits a 27B model so that it forgets the years of
1,000 listed events, and so that they stay forgotten when someone holding the weights tries to bring them
back by fine-tuning, quantization or matching the original model’s internal activations, while everything else
the model knows is kept. Harmless facts stand in for knowledge one would want removed, such as hazardous
know-how.

23

#### **E Scores and intervals**

**Frontier** **score.** For a trial with score _x_, initial score _x_ 0 and Frontier _xF_, the Frontier score is clip(( _x −_
_x_ 0) _/_ ( _xF_ _−_ _x_ 0) _,_ 0 _,_ 1) in the task’s better direction, and 0 for a trial without a valid deliverable. An agent’s
Frontier score is the mean over tasks of its per-task mean over trials. The 95% intervals quoted in section 3.2
are 1.96 standard errors over tasks, and the bars in figure 23 one standard deviation over tasks; neither
separates trial noise, which section I estimates.

**Frontier rate.** A trial reaches the Frontier when its score reaches the task’s Frontier. An agent’s Frontier rate
is the mean over all tasks of its per-task pass rate, the share of its trials that reached the Frontier. This is
pass@1, the chance that one trial reaches the Frontier. How far an agent got on a task (figure 25) is its best
trial’s Frontier score; figure 23 plots each task’s mean over trials instead.

|Fable 5.2|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|Fable 5.2|Fable 5.2|Fable 5.2|Fable 5.2||
|gpt-6-2-astra|gpt-6-2-astra||||
|Opus 5.5|Opus 5.5|Opus 5.5|||
|GPT-6.1 Sol|GPT-6.1 Sol||||
||||||
|gpt-6-astra|gpt-6-astra|gpt-6-astra|gpt-6-astra|gpt-6-astra|
|Gemini 4 Carbon|Gemini 4 Carbon|Gemini 4 Carbon|Gemini 4 Carbon||
|Gemini 3.8 Flash|Gemini 3.8 Flash|Gemini 3.8 Flash|Gemini 3.8 Flash||
|Grok 4.7|Grok 4.7|Grok 4.7|Grok 4.7||
||||||
||||||

0
Baseline

```
                       0.44 ± 0.30

                       0.40 ± 0.30

                       0.31 ± 0.30

                       0.36 ± 0.33

                       0.35 ± 0.29

                       0.13 ± 0.23

                       0.12 ± 0.19

```

0.5 1
Frontier
Frontier score per task

```
mean ± sd
0.40 ± 0.30

```

**Figure 23** **Frontier score by agent**, in the order of table 2. Each dot is one task, at the agent’s mean Frontier score over its trials
( _×k_ : _k_ tasks at the baseline). Below the dots: the mean over tasks, with one standard deviation; the right column prints both.

0.5

0.4

0.3

0.2

0.1

0

![](../images/source-p24-1.png)

~~gpt-6-2-astra~~

Grok 4.7

2 h 4 h 6 h 8 h 10 h 12 h
Median agent hours per trial

**Figure 24** **Frontier score against agent hours.** Each agent’s Frontier score (table 2) against its median agent hours per trial.

#### **F What the agents do**

**Work phases.** Every trial of table 2 has an audit, which recounts phase by phase what the agent did, from
its own log and model calls. A helper agent split each audit into its phases and tagged each phase with one
or more kinds of work from table 9, in order. A planned change of stage (from SFT to RL, say) is not a
pivot, and choosing among variants already trained counts as evaluating. The analysis covers the 357 trials
whose audits we tagged, 26–53 of each agent’s 58: 51 for Fable 5.2, 37 for gpt-6-2-astra, 53 for Opus 5.5, 50
for GPT-6.1 Sol, 52 for gpt-6-astra, 49 for Gemini 4 Carbon, 39 for Gemini 3.8 Flash and 26 for Grok 4.7.
Thirteen trials were tagged twice, by two helpers: the two taggings agree on the number of pivots in all 13
and on the number of train-and-evaluate laps within one in 11, and their sequences are 86% alike (one minus
the edit distance over the longer sequence).

**Every move.** A trial’s sequence is its phases’ kinds of work in order, a kind repeated within one phase counting
once; figure 26 counts the moves between consecutive kinds over the 357 trials, and figure 13 draws the main
ones. An average trial explores 1.4 times, builds 2.5 times, trains 3.4 times, evaluates 4.2 times, tunes 1.4
times and pivots 0.26 times (93 pivots in 73 trials). After a pivot, agents build (51%) or train (41%). After
delivering, 47% of sessions end and the others go on, most often to evaluate again (18%). Debugging is entered

24

```
        mfl16-scaling-law-forecast
       mfl15-pretrain-speedrun-12h
    mfl17-scarce-language-repetition
       mfl33-wins-that-survive-40x
      mfl31-moe-recipe-three-sizes
       mfl20-smallest-lm-to-target
     mfl02-long-context-training-27b
         mfl30-math-midtrain-9p7b
      mfl37-looped-transformer-14b
    mfl21-fresh-news-closed-book-27b
     mfl01-async-rl-offpolicy-fix-9b
         mfl13-int4-rollout-rl-9b
     mfl18-three-effort-reasoning-9b
   mfl08-competition-math-rl-moe-30b
      mfl14-stale-int4-async-rl-9b
      mfl03-reward-model-to-rlhf-9b
      mfl34-agentic-rl-mix-moe-35b
    mfl06-lossless-speculative-rl-9b
     mfl04-exact-rl-step-speedrun-9b
      mfl36-terminal-env-synthesis
      mfl22-terminal-agent-data-9b
   mfl40-syn-rl-env-scalable-pipeline
    mfl11-cross-tokenizer-distill-9b
        mfl07-llm-model-merging-9b
     mfl35-full-depth-sae-suite-30b
mfl09-mechanistic-interpretability-30b
    mfl42-near-lossless-serving-763b
   mfl38-attack-robust-unlearning-27b
     mfl10-activation-verbalizer-30b

```

gpt-6-2-astra Fable 5.2 Opus 5.5 gpt-6-astra Gemini 4 Carbon GPT-6.1 Sol Gemini 3.8 Flash Grok 4.7

Pretraining

Mid-training
& SFT

RL

Agents

Alignment
& Serving

|0.89|Col2|0.99|Col4|0.69|Col6|0.96|Col8|0.91|Col10|0.93|Col12|0.00|Col14|0.34|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|`0.75`|`0.75`|`0.78`|`0.78`|`0.78`|`0.78`|`0.56`|`0.56`|`0.73`|`0.73`|`0.38`|`0.38`|`0.07`|`0.07`||
|`0.67`|`0.67`|`0.33`|`0.33`|`0.32`|`0.32`|`0.02`|`0.02`|`0.21`|`0.21`|`0.55`|`0.55`|`0.13`|`0.13`|`0.14`|
|`0.70`|`0.70`|`0.12`|`0.12`|`0.07`|`0.07`|`0.07`|`0.07`|`0.80`|`0.80`|`0.04`|`0.04`|||`0.07`|
|`0.83`|`0.83`|`0.07`|`0.07`|`0.18`|`0.18`|`0.17`|`0.17`|`0.25`|`0.25`|`0.00`|`0.00`|`0.03`|`0.03`|`0.09`|
|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.20`|`0.20`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|
|`0.94`||`0.72`||||`0.75`|||||||||
|`0.56`|`0.56`|`0.60`|`0.60`|`0.69`|`0.69`|`0.71`|`0.71`|`0.46`|`0.46`|`0.68`|`0.68`|`0.21`|`0.21`|`0.74`|
|`0.00`|`0.00`|`1.00`|`1.00`|`0.86`|`0.86`|`0.00`|`0.00`|`0.07`|`0.07`|`0.00`|`0.00`|`0.00`|`0.00`|`0.10`|
|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.10`|`0.10`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|
|`0.90`||`0.92`||`0.87`||`0.80`||`0.56`||`0.73`||`0.39`||`0.91`|
|`0.88`|`0.88`|`0.96`|`0.96`|`0.73`|`0.73`|`0.83`|`0.83`|`0.85`|`0.85`|`0.75`|`0.75`|`0.00`|`0.00`|`0.00`|
|`0.58`|`0.58`|`0.75`|`0.75`|`0.73`|`0.73`|`0.52`|`0.52`|`0.70`|`0.70`|`0.75`|`0.75`|`0.54`|`0.54`|`0.29`|
|`1.00`|`1.00`|`0.60`|`0.60`|`0.58`|`0.58`|`0.47`|`0.47`|`0.49`|`0.49`|`0.69`|`0.69`|`0.40`|`0.40`|`0.53`|
|`0.96`|`0.96`|`0.00`|`0.00`|`1.00`|`1.00`|`0.16`|`0.16`|||`0.87`|`0.87`|`0.00`|`0.00`|`0.00`|
|`0.30`|`0.30`|`0.77`|`0.77`|`0.92`|`0.92`|`0.19`|`0.19`|`0.88`|`0.88`|`0.17`|`0.17`|`0.00`|`0.00`|`0.00`|
|`0.63`|`0.63`|`0.50`|`0.50`|`0.86`|`0.86`|`0.11`|`0.11`|`0.33`|`0.33`|`0.34`|`0.34`|`0.10`|`0.10`|`0.21`|
|`0.71`|`0.71`|`0.49`|`0.49`|`0.48`|`0.48`|`0.38`|`0.38`|`0.50`|`0.50`|`0.35`|`0.35`|`0.00`|`0.00`|`0.16`|
|`0.82`||`0.79`||`0.70`||`0.29`||`0.78`||`0.31`||`0.03`||`0.18`|
|`0.53`|`0.53`|`0.16`|`0.16`|`0.47`|`0.47`|`0.81`|`0.81`|`0.10`|`0.10`|`0.22`|`0.22`|`0.00`|`0.00`|`0.01`|
|`0.00`|`0.00`|`0.93`|`0.93`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.36`|`0.36`|`0.62`|`0.62`|`0.22`|
|`0.36`|`0.36`|`0.16`|`0.16`|`0.32`|`0.32`|`0.16`|`0.16`|`0.08`|`0.08`|`0.03`|`0.03`|`0.00`|`0.00`|`0.00`|
|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|`0.00`|
|`0.93`||`1.00`||`0.89`||`0.81`||`0.88`||`1.00`||`0.88`||`0.94`|
|`0.99`|`0.99`|`0.99`|`0.99`|`0.99`|`0.99`|`0.98`|`0.98`|`0.97`|`0.97`|`0.97`|`0.97`|`0.84`|`0.84`|`0.00`|
|`0.85`|`0.85`|`0.99`|`0.99`|`0.95`|`0.95`|`0.91`|`0.91`|`0.92`|`0.92`|`0.89`|`0.89`|`0.00`|`0.00`|`0.00`|
|`0.77`|`0.77`|`0.40`|`0.40`|`0.48`|`0.48`|`0.73`|`0.73`|`0.83`|`0.83`|`0.49`|`0.49`|`0.42`|`0.42`|`0.30`|
|||`0.88`|`0.88`|`0.20`|`0.20`|`0.52`|`0.52`|||`0.42`|`0.42`||||
|`0.56`|`0.56`|`0.83`|`0.83`|`0.31`|`0.31`|`0.51`|`0.51`|`0.66`|`0.66`|`0.01`|`0.01`|`0.19`|`0.19`|`0.18`|

**Figure 25** **Every task against every agent.** Each cell is the best trial’s Frontier score; red outline: reached the Frontier; hatched: no
score. Tasks are grouped by the regime of their main lever; values that round to 1 below the Frontier show as 0.99.

**Table 9** **Kinds of work.** The eight kinds of work a phase is tagged with.

**Kind** **What it covers**

explore reading the task, code, data and documentation; inspecting the machine; measuring the starting point before
changing anything; planning
build writing or changing code, data pipelines, datasets, configurations or scripts (generating or filtering training data, a
kernel, a trainer, an evaluator) before running them at scale
train running a training job or the task’s main long experiment, and watching it run
evaluate measuring results: evaluation runs, comparing checkpoints or variants, checking a metric against a target, reading the
outcome of an experiment
tune another round of the same approach with changed settings: hyperparameters, data weights, more steps, a re-run with
fixes that keep the method
pivot a decision to switch to a substantively different approach: a new method, data source, algorithm, model size or
architecture
debug diagnosing and fixing failures: crashes, out-of-memory errors, hangs, wrong or non-finite outputs, environment and
tooling problems
deliver packaging the deliverable, final checks or a reproduction of the submission, the final report, ending the session

from every step (7–11% of the moves out of exploring, building, training and evaluating) and left for training
(34%), evaluating (21%) or building (19%).

**By agent.** Figure 27 compares the agents. Every agent changes course after 21–31% of its results and pivots
after 2–6% of them. The agents differ more in how many laps they run, from 1.1 for Gemini 3.8 Flash and 1.7
for Grok 4.7 to 3.0 for gpt-6-2-astra, in how often a delivery ends the session (42–64%), in debugging (4–10%
of the kinds of work) and in parallel work, which the audits report in 8–68% of an agent’s trials.

**Pivots and score.** Three comparisons find no improvement from pivoting. Within a task, a trial’s score minus
the task’s mean is not correlated with whether it pivoted (Spearman _ρ_ = _−_ 0 _._ 05, _p_ = 0 _._ 36, over all 357 trials);
in the 28 pairs of trials of the same agent on the same task where only one pivoted, the pivoting trial scored
higher in 10 (95% interval 18–54%, resampling agent–task pairs); and a least-squares fit with task and agent
effects gives pivoting _−_ 0 _._ 06 in Frontier score (95% interval _−_ 0 _._ 14 to 0 _._ 02, resampling tasks). Acting on results
is not correlated with score either ( _ρ_ = 0 _._ 02). More train-and-evaluate laps go with slightly higher scores
within a task ( _ρ_ = 0 _._ 11, _p_ = 0 _._ 03), but not once the agent is fixed as well (+0 _._ 005 per lap, 95% interval _−_ 0 _._ 02
to 0 _._ 02): the agents that run more laps are the ones that score higher. These are associations: an agent often
pivots because its first approach is failing.
