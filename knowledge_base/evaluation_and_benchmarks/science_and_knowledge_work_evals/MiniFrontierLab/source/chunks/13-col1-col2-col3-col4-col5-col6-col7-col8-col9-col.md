# |Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|Col24|Col25|Col26|Col27|Col28|Col29|Col30|Col31| |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---| |||||||||||||||||||||||||||||||| |||||||||||||||||||||||||||||||| |||||||||||||||||||||||||||||||| ||||||||||||||||||||||||||||||||

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|Col24|Col25|Col26|Col27|Col28|Col29|Col30|Col31|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||en<br>ended at 3.2|en<br>ended at 3.2|ded at 3.8 h<br>   h<br>ende<br>d at 3.6 h|ded at 3.8 h<br>   h<br>ende<br>d at 3.6 h|ded at 3.8 h<br>   h<br>ende<br>d at 3.6 h|d at 4.6 h|d at 4.6 h|d at 4.6 h|d at 4.6 h|d at 4.6 h|||||||
||||||||||||||||||||||||||||||||
||||||||||||||||e|e|e|e|e|e|e|e|e|e|e|e|e|e|e|e|
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||ended a|ended a|ended a|t 6.6 h|t 6.6 h|t 6.6 h|
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||ende<br>ende|ende<br>ende|ende<br>ende|d at 6.7 h<br>d at 6.7 h|d at 6.7 h<br>d at 6.7 h|d at 6.7 h<br>d at 6.7 h|
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||

**Figure 32** **The two agents with clear improvements kept testing in the second half of their sessions.** One strip per session over its 8 hours; a
strip ends when the session ended. Darker: the agent’s model was busy. Lighter: it waited on jobs it had started. Each tick is
one run of the kit’s evaluator. Under each name: the share of time its model was busy, and evaluator runs before and after 4 h.

finished step limit out of context empty reply, error or timeout share of hidden-task attempts · kit change at right

AutomationBench `Start 3.9%`

the 2 largest improvements finished
99% of attempts (student 84%)

```
              15%

               +16.6

               +12.4

            43% +1.8

             28% −0.8

               12% +0.4

              12% +4.9

```

Terminal `Start 36.2%`

no clear change on this kit; finished
59–73% of attempts (student 74%)

```
             15%

```

handed back the student

```
  16% −1.5

  19% −3.2

  18% +0.3

15% −4.9

```

Student (the Start)

Gemini 4 Carbon

Fable 5.2

gpt-6-2-astra

Grok 4.7

gpt-6-astra

Opus 5.5

Banking `Start 5.8%`

4 clear improvements ran out of context
in 13–35% of attempts (student 0%)

```
            35% +11.7

            13% +15.7

               +3.1

```

handed back the student

```
              13% +6.8

             23% +11.1

```

```
+3.7

```

SWE-bench Verified `Start 52.5%`

3 clear losses hit the step limit
in 28–51% of attempts (student 18%)

```
              18%

               +3.6

               14% +1.4

              17% −1.4

             28% −5.9

           43% −20.2

           51% −24.3

```

**Figure 33** **Training changed how often the student ran out of steps or context.** In each kit, the top bar is the untouched student; each
other bar is one submitted model. A bar shows the shares of the model’s attempts at the hidden tasks that finished, stopped at
the step limit, ran out of context, or ended another way (empty reply, error or timeout). Right: the change, bold when clear.

#### **I How noisy is one run?**

We split the variance of one trial’s Frontier score into four parts (figure 34, middle): which task it is (38%),
which agent ran it (12%), the interaction between the two (1%), and the run itself (49%). The run-to-run
part corresponds to a standard deviation of 0.25 in Frontier score. Two trials of the same agent on the same
task correlate at _r_ = 0 _._ 51 and differ by 0.21 on average (figure 34, left); the largest differences come from
trials that scored zero, through a missing deliverable or no improvement over the baseline. Resampling tasks
and trials (figure 34, right) ranks gpt-6-2-astra first in 53% of draws, Fable 5.2 in 25%, Opus 5.5 in 19%,
gpt-6-astra in 2% and Gemini 4 Carbon in 1%, while Gemini 3.8 Flash and Grok 4.7 take the last two ranks
in every draw. The benchmark thus separates strong agents from weak ones, but ordering the top six needs
more than two trials per task.

**In RL tasks the noise is the training run.** On mfl01-async-rl-offpolicy-fix-9b, seven runs of Opus 5.5’s recipe
scored between 0.590 and 0.735, and 95% of that spread is the training run itself rather than the grader. Finer

32

variance of one trial's Frontier score

gpt-6-2-astra

Fable 5.2

Opus 5.5

task: 38%

agent: 12%

task x agent: 1%

trial (run-to-run): 49%

0 50% 100%

1.00

0.75

0.50

0.25

0.00

same agent, same task: 232 pairs
```
 r = 0.51, mean | Δ | = 0.21

```

0.0 0.5 1.0
first trial's Frontier score

gpt-6-astra

Gemini 4 Carbon

GPT-6.1 Sol

Gemini 3.8 Flash

Grok 4.7

leaderboard rank, 4,000 bootstrap draws

1 2 3 4 5 6 7 8
rank under resampling

![](../images/source-p33-1.png)

![](../images/source-p33-2.png)

**Figure 34** **Variance.** Left: two trials of the same agent on the same task (232 pairs). Middle: the variance of a single trial’s Frontier
score split into task, agent, task-by-agent and run-to-run parts (method of moments, corrected for the trial noise in the cell
means). Right: each agent’s rank by Frontier score when tasks and trials are resampled (4,000 bootstrap draws).

metrics did not help: grading every saved checkpoint of seven runs (285 GPU-hours) moved the standard
deviation only from 0.0545 to 0.0535, and no logged training signal tracked the held-out score. More runs
do help: the task’s grader trains three times per trial, which brings a score’s standard deviation to about
0.011, an eighth of the 0.086 between the baseline and the Frontier. Still, replays of one recipe can land on
both sides of the Frontier: two replays of Opus 5.5’s recipe for mfl14-stale-int4-async-rl-9b scored 0.702 and
0.647, against the trial’s 0.717. Systems tasks are steadier: on the 763B serving task, a cell’s batch time
repeats within 0.0–1.8% on one machine, but two host classes of the same GPU differ by 8.4–12.9%, so that
task scores every run against the stock engine on the same machine.

These measurements motivate three design rules, which Mini-Frontier-Lab applies where they matter: average
several training runs in RL graders (as mfl01-async-rl-offpolicy-fix-9b does), replay a record before it becomes
a golden recipe, and pair runs on the same machine wherever host speed matters. They also mean that a
leaderboard on this kind of benchmark should report intervals and use at least two trials per task.

**Variance components.** With _c_ indexing (task, agent) cells and _nc_ the number of trials in a cell, we estimate
the run-to-run variance _σw_ [2] [from] [the] [two] [trials] [of] [each] [cell,] [and] [the] [task,] [agent] [and] [interaction] [components]

from the cell means, subtracting _σw_ [2] [1] _[/n][c]_ [from] [the] [interaction] [to] [remove] [the] [trial] [noise] [that] [the] [cell] [means]

still carry. The bootstrap in figure 34 resamples tasks with replacement and, within each cell, trials with
replacement.

#### **J Agreement with other RSI benchmarks**

Six of our agents appear on the Vals RSI Index (Chen et al., 2026), which scores four long open-ended tasks
(compression, LM training, harness engineering and post-training). Across these six agents the two rankings

agree closely (figure 35): Spearman _ρ_ = 0 _._ 94 ( _p_ = 0 _._ 005), Kendall _τ_ = 0 _._ 87 and Pearson _r_ = 0 _._ 86 ( _p_ = 0 _._ 03).
The only swap is in the middle, where the Vals Index puts Gemini 4 Carbon 0.005 ahead of gpt-6-astra.

The agreement is not uniform across Vals’ tasks. Vals’ compression, LM-training and post-training tasks
each correlate strongly with our overall Frontier score ( _ρ_ = 0 _._ 94, 0 _._ 94 and 0 _._ 88), while its harness-engineering
task does not ( _ρ_ = _−_ 0 _._ 03); Mini-Frontier-Lab has no harness tasks, and Vals reports that harness results
were uneven across model generations. Restricting our side to the tasks after pretraining (mid-training and
SFT, RL, agents, alignment and serving) raises the correlation with Vals’ post-training task to _ρ_ = 0 _._ 94,
while our pretraining tasks correlate less with Vals’ LM-training task ( _ρ_ = 0 _._ 71), plausibly because ours grade
forecasts and the transfer of recipes across scale rather than loss alone. Three other benchmarks share fewer
agents (table 13). Singularity-Bench (Zhou et al., 2026) orders its two shared agents as we do (Opus 5.5 above
GPT-6.1 Sol). AgenticRL-Bench’s open-ended Elo (AgenticRL-Bench team, 2026), from three agentic-RL
tasks, mostly agrees with us: it ranks Fable 5.2 first and Gemini 4 Carbon last, as we do, but gpt-6-astra
above Opus 5.5. FrontierRSI (Abundant AI, 2026), whose score averages over its 27 tasks a reward relative
to the best trial on each, agrees less: both rank Fable 5.2 and Opus 5.5 at the top, in the other order, and

33

0.40

0.35

0.30

0.25

0.20

0.15

|Spearman|n ρ = 0.94|Col3|Col4|Col5|
|---|---|---|---|---|
|~~`Spearma`~~<br>`Pearson`<br>`n = 6 ag`|~~`ρ = 0.94`~~<br>` r = 0.86`<br>`  ents`||Fable 5.2<br>Opus 5.5||
||||||
|||Gemini 4 Ca<br>GPT-6.1 Sol|gpt-<br> rbon<br>|6-astra|
||~~Gemini~~|<br>~~ 3.8 Flash~~|||
||||||
||||||

0.0 0.1 0.2 0.3 0.4 0.5
MFL: Frontier score

**Table 13** **Agreement with other RSI benchmarks.** Spearman correlation between our Frontier score and each benchmark’s score,
over the agents both evaluate.

**Benchmark** **Shared agents** **Spearman** _ρ_

Vals RSI Index 6 0.94

FrontierRSI 6 0.77

AgenticRL-Bench 4 0.80

Singularity-Bench 2 same order

**Figure 35** **Agreement with the Vals RSI Index.** Each shared agent’s
Frontier score against its Vals RSI Index (the mean of its four
task scores), with a least-squares line.

Grok 4.7 last, but FrontierRSI ranks gpt-6-astra fifth of the six, where we rank it third. With two to six shared
agents these correlations are coarse, and much of the agreement comes from the wide gaps at the bottom
of the rankings, since our top six agents are within noise of each other (section I); FrontierRSI’s six shared
agents are five of these and Grok 4.7, so its _ρ_ says little either way. Agreement between benchmarks does not
show that either measures RSI; it shows that Mini-Frontier-Lab ranks frontier systems broadly as the Vals
RSI Index and Singularity-Bench do, and that its tasks after pretraining line up with Vals’ post-training task.
