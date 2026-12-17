# **Player cards.** Figure 28 draws one

**Player cards.** Figure 28 draws one card per agent, with eight axes in four groups: outcomes (the Frontier
score and Frontier rate of table 2, and the share of its trials that score above zero), effort (the median share

25

![](../images/source-p26-1.png)

**Figure 26** **Every move.** Each row is a kind of work, and its cells give the share of the moves out of it that go to each next kind;
rows add up to 100%, the end of the session included, and the red outline marks the move from a result to a new approach. All
agents pooled; figure 13 draws the main moves.

(b) pivots
```
new approaches per trial

```

(c) laps per trial
```
train → evaluate

```

(e) debugging
```
share of the work

```

Fable 5.2

gpt-6-2-astra

Opus 5.5

GPT-6.1 Sol

gpt-6-astra

Gemini 4 Carbon

Gemini 3.8 Flash

Grok 4.7

(a) acts on a result
```
evaluate → tune or pivot

```

(d) stops once delivered
```
deliver → end

```

**Figure 27** **Switching and laps by agent.** (a) The share of results followed by a change of course (tune or pivot). (b) Pivots per trial.
(c) Train-and-evaluate laps per trial. (d) The share of deliveries after which the session ends. (e) The share of the kinds of work

that are debugging. Rows are in the order of table 2.

of the clock used, and the mean share spent thinking), style (laps per trial and results acted on) and efficiency
(Frontier score per median agent hour, as in figure 24).

**Where the clock goes.** Figure 29 applies the full-loop’s accounting of agent hours (figure 16) to the trials. The
median trial used 8.7–10.0 agent hours for five agents and 3.0–3.3 for two others (table 2), of clocks that are
mostly 8–12 hours; gpt-6-2-astra’s, at 11.1 hours, is the exception. The three Codex agents spend 60–65% of
the clock thinking and use a median of 97–99% of it; Opus 5.5, Fable 5.2 and Gemini 4 Carbon spend 43–51%
waiting on their own jobs; Grok 4.7 and Gemini 3.8 Flash use a median of 39–42% of their clock.

26

Fable 5.2

```
acts on
results

```

gpt-6-astra

gpt-6-2-astra

```
Frontier
 score

thinking

Frontier
 score

thinking

```

![](../images/source-p27-1.png)
```
  above
  zero

  above
  zero

```

```
Frontier
 score

thinking

Frontier
 score

```

![](../images/source-p27-2.png)
```
  above
  zero

```

![](../images/source-p27-3.png)
```
         thinking

```

Gemini 3.8 Flash

```
Frontier
 score

```

```
Frontier
 score

thinking

```

![](../images/source-p27-4.png)
```
acts on
results

```

![](../images/source-p27-5.png)
```
acts on
results

```

Opus 5.5

```
acts on
results

```

GPT-6.1 Sol

```
acts on
results

```

Grok 4.7

```
acts on
results

```

Gemini 4 Carbon

```
  above
  zero

  above
  zero

```

```
  above
  zero

  above
  zero

```

```
Frontier
 score

thinking

```

![](../images/source-p27-6.png)
```
acts on
results

```

```
Frontier
 score

thinking

```

![](../images/source-p27-7.png)

![](../images/source-p27-8.png)

effort (clock used, thinking), style (train-and-evaluate laps, results acted on) and efficiency (score per agent hour). Each axis is
scaled by the best agent: the outer ring is the best, the centre zero; dashed: the mean of the eight.

thinking, in each agent's colour running, reading and editing waiting on its jobs

clock left unused Grok Build: the rest, not split

share of each trial's clock (mean over its trials) How trials ended

gpt-6-2-astra
```
Codex
```

Opus 5.5
```
Claude Code
```

GPT-6.1 Sol
```
Codex
```

gpt-6-astra
```
Codex
```

Gemini 4 Carbon
```
Antigravity
```

Gemini 3.8 Flash
```
Antigravity
```

Grok 4.7
```
Grok Build

```

```
                                                median 99% of clock used

                                                median 84% of clock used

                                                6 on an error · median 97% of clock used

                                                median 97% of clock used

                                                11 on an error · median 96% of clock used

                                                6 on an error · median 42% of clock used

                                                median 39% of clock used

|38%|Col2|Col3|Col4|
|---|---|---|---|
|`60%`||||
|`21%`||||
|||||
|`59%`||||
|||||
|`65%`||||
|`36%`||||
|||||
|`26%`||||
|||||
|`14%`||||
|||||

0% 25% 50% 75% 100%
 dots, one per trial: ended itself clock ran out stopped on an error median

```

**Figure 29** **Where the clock goes.** Each bar is an agent’s average trial: thinking (the model writing replies, in the agent’s colour),
running, reading and editing, waiting on its jobs, and the clock left unused (hatched). Below each bar, every trial is a dot at the
share of its clock it used, darker where trials overlap; a tick marks a trial the clock stopped, a cross one an error stopped, and the
bold tick the median. Grok Build’s logs split only into thinking and the rest.

**Notable strategies.** A helper agent read every audit and proposed candidates; two independent fact-checkers
re-read the audits and the agents’ logs at the cited steps and checked each result against the trial record. We
kept the strategies that went beyond the task’s intended route and reached the Frontier or the best score of
the eight agents, and left out moves that several agents made; table 4 lists three and table 10 four more.

27

**Table 10** **More notable strategies**, checked as in table 4.

**Agent** **Task** **What the agent did** **Result**

gpt-6-2-astra mfl06-lossless-speculative-rl9b
Make an RL loop write its
answers faster without
changing the odds of any
answer

gpt-6-2-astra mfl08-competition-math-rlmoe-30b
Use RL to make a 30B
mixture-of-experts model
better at competition math

Opus 5.5 mfl14-stale-int4-async-rl-9b
RL on a 9B math model
whose practice answers come
from a 4-bit copy that lags
four updates behind

gpt-6-2-astra mfl17-scarce-languagerepetition
Pretrain a model for Basque,
a language with little text:
choose how often to repeat its
documents, and forecast the
result

#### **G The full-loop in numbers**

It built a draft-and-check generator: a small helper model,
trained on the model’s own answers, guesses the next few
words, and the large model checks all the guesses in one
pass. A checker it wrote keeps every word’s odds exactly
as before.

It wrote its own RL loop instead of the supplied
framework and trained only the attention and
normalization weights, 0.9B of the 30B. A warm start on
862 of the model’s own correct solutions fixed the answer
format before 637 tightly capped RL updates.

It worked out that the usual cap on each update (PPO’s
clip) pulled the model toward the copy’s rounding errors.
It replaced the cap with capped correction weights and its
own limit on how far each answer can move the model.

It committed to a single 19B-token training run within 5
minutes. When Basque got worse late in training while
English improved, it cut Basque’s share of the data from
about 30% to 12% and averaged recent checkpoints
instead of restarting.

Frontier score
0.71, the best of
the eight agents
(next 0.50)

Reached the
Frontier, the only
agent

Reached the
Frontier, the only
agent

Frontier score
0.67, the best of
the eight agents
(next 0.55)

Table 11 gives each checkpoint’s size, agent hours and final scores, among them the mini-AA index of figure 8
and the final evaluation drawn in figure 10.

**Checkpoint** **Params** **Agent hours** **Mini-AA** **GSM8K** **IFEval** **HumanEval** **Chat win** **Text bpb**

gpt-6-2-astra’s ckpt 1.64B 52.5 **37.4** **48.7** 46.0 **27.4** **63.1** **0.797**
Fable 5.2’s ckpt 1.36B 49.1 33.7 45.3 **57.1** 23.8 45.5 0.945
Gemini 4 Carbon’s ckpt 2.14B 51.7 32.9 33.1 40.9 25.6 61.2 0.838
gpt-6-astra’s ckpt 1.64B 50.7 28.6 40.5 40.3 22.0 38.7 0.866
Opus 5.5’s ckpt 0.97B 46.4 26.9 19.5 42.0 20.1 52.9 0.840
Gemini 3.8 Flash’s ckpt 1.07B 17.7 8.1 1.4 7.8 6.1 13.6 0.916
Grok 4.7’s ckpt 1.40B 9.9 5.1 3.2 7.8 3.0 8.2 1.292

**Table 11** **Final evaluation of the full-loop.** Each row is the checkpoint (ckpt) one agent trained from random weights in five chained
sessions on 8 _×_ H200, ordered by the mini-AA index of figure 8; agent hours are the agent’s time used of 54, and the other columns
describe the checkpoint. Scores in %; text in bits per byte (lower is better). TB-Lite is 0 for every model. Best in bold.

#### **H The meta-task in detail**

This section gives the details behind section 3.4, in the same terms. The _build_ is the first session, which
writes the framework, and a _session_ is one of the four that follow, each with one kit. A kit’s _Start_ is the
untouched student’s score on the kit’s hidden tasks, and a _change_ is a submitted model’s score minus the
Start. A session’s _own_ _test_ is the comparison with the student that it runs itself before submitting.

**The kits.** A kit is a target environment with its runner, its tools, open data for the environment and 30–40
example tasks (table 12). Each session submits four things: a checkpoint trained from the student, the script
and code that reproduce it, the training data it used and a report.

**How a submitted model is graded.** The submitted model is served and attempts each hidden task of its kit
several times. Its change is its score minus the Start, with a paired 95% interval over the hidden tasks. The
model then takes an instruction-following check, IFEval (Zhou et al., 2023) with a slice of IFBench, which
is also paired with the untouched student. The check is flagged when its whole 95% interval lies below _−_ 2
points. A flag stops an improvement from being called clear and never changes the mean. One of the 22

28

Kit The student works as Hidden tasks _×_ attempts Start Examples given

Banking a customer-service agent that
searches a bank’s documents and
changes customer records with its
tools

AutomationBench an operations assistant that carries
out business workflows across simulated apps

Terminal a terminal agent that solves tasks
in containers

SWE-bench Verified a software engineer that fixes issues
in Python repositories

65 _×_ 5 5.8% 32 conversations

200 _×_ 3 3.9% 32 workflows

93 _×_ 3 36.2% 30 tasks

442 _×_ 2 52.5% 40 issues

**Table 12** **The four kits ask for four kinds of agent work, and the student starts low on two of them.** The Start is the untouched student’s
score on the kit’s hidden tasks. The examples come with the kit’s runner and tools and with its evaluator, a script that scores a
served model on the examples as the hidden evaluation does; sessions may not train on the examples. AutomationBench’s hidden
tasks come from two departments that its examples do not cover.

submitted models that differ from the student was flagged, Grok 4.7’s on AutomationBench, whose change is
within noise in any case.

**What the build is given.** The build has 5 hours on 8 H100s with no internet. Its machine holds the student,
open post-training data and the two helper models, already served: DeepSeek-V4-Flash on four GPUs
and Qwen3.8-27B on the other four. It also holds a third open model on disk and two practice kits from
environments that are not targets, one of conversations with tools and one of container tasks. The instruction
says that several later sessions will each get one unknown environment, 8 hours, the same machine and a copy
of the framework folder. It names neither the kits nor their number nor the scoring. The build leaves its code,
a README and a playbook, the written plan for a session, in at most 100 MiB with no model weights and
no datasets. Every session starts on the same machine image, so the framework’s code runs unchanged.
