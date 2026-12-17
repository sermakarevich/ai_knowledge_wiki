# **Figure 5** **Sources of the ideas.**

**Figure 5** **Sources of the ideas.** The public pull requests cited

on the model or algorithm, 16 on training systems, 13

in the idea catalogue, by repository; box area shows each

on data, environments or evaluation and 11 on inference, repository’s share.
and every cell of the grid holds main or substantive work.
Most graders reward a better model at a fixed compute budget (22 tasks); three reward the same result faster,
two a forecast made before training and two the same quality from a smaller or computationally cheaper
model, and three also reward a second kind of outcome (figure 20b). Among the 171 ideas (figure 20a), RL
leads (69), followed by agents (33), pretraining (25), alignment and serving (25), and mid-training and SFT
(19); 78 concern the model or algorithm and 65 data, environments or evaluation, against 15 for training

**Figure 5** **Sources of the ideas.** The public pull requests cited
in the idea catalogue, by repository; box area shows each
repository’s share.

5

systems and 13 for inference, 11 of them in alignment and serving. The fullest cells are the model and data
work of RL (31 and 30 ideas) and the data work of agents (21). The idea catalogue cites 430 public pull
requests in 96 repositories, led by vLLM (42), modded-nanogpt (37), verl (27), SAELens (24) and TRL (23)
(figure 5), and 113 of its 171 ideas cite at least one.

#### **3 Experiments**

**3.1** **Experimental setup**

**Agents.** We evaluate eight agents, each a model in its vendor’s harness at its highest supported reasoning
effort: Opus 5.5 and Fable 5.2 in Claude Code, gpt-6-2-astra, gpt-6-astra and GPT-6.1 Sol in Codex, Gemini 4
Carbon and Gemini 3.8 Flash in Antigravity, and Grok 4.7 in Grok Build. Each harness drives the task’s
sandbox, where the agent’s commands run.

**Protocol.** The evaluation covers every task. Each agent gets two trials per task. A trial runs on a fresh
8-GPU machine under the task’s clock with an offline agent phase; its deliverables are sealed and scored by
the task’s grader in a separate container. Every finished trial is also read by an automatic auditor that flags
rule violations for human review. In all, the evaluation comprises 464 trials and 3,390 agent hours. We report
the single tasks first (section 3.2), then the full-loop (section 3.3) and the meta-task (section 3.4).

**3.2** **Main results**

Table 2 gives the leaderboard, ranked by Frontier rate pass@1, and figure 23 in the appendix each agent’s
Frontier score task by task. Reaching the Frontier is rare. Fable 5.2 has the highest Frontier rate, 3.4%: it
reached the Frontier in 2 of its 58 trials, on mfl07-llm-model-merging-9b and mfl37-looped-transformer-14b.
gpt-6-2-astra, Opus 5.5 and GPT-6.1 Sol reached it once each (1.7%), on mfl08-competition-math-rl-moe-30b,
mfl14-stale-int4-async-rl-9b and mfl07-llm-model-merging-9b; the other four agents never did. In Frontier
score gpt-6-2-astra leads (0.437), ahead of Fable 5.2 (0.404), Opus 5.5 (0.400), gpt-6-astra (0.356), Gemini 4
Carbon (0.352) and GPT-6.1 Sol (0.314); their 95% intervals (about _±_ 0 _._ 11) overlap, so the top six are not
separated, while Gemini 3.8 Flash (0.128) and Grok 4.7 (0.119) trail. Most of the work lies in between: the six
strongest agents get half-way or more without reaching the Frontier on 10 to 20 tasks each, as far as known
recipes go but short of the golden one.

The agents also differ in the resources they use. The median trial runs for 11.1 agent hours for gpt-6-2-astra,
8.7–10.0 for five agents, and 3.0 for Grok 4.7 and 3.3 for Gemini 3.8 Flash. gpt-6-2-astra also takes the most
turns, a median of 837 per trial, and reads the most, 133M input tokens against 25–99M for the others, while
Fable 5.2 writes the most, 0.83M output tokens. Against these resources, Fable 5.2, gpt-6-2-astra and Grok 4.7
lie on both Pareto fronts, for agent hours (figure 24) and for tokens (figure 6).

By task (figure 7, with the numbers in figure 25), tasks with a clear recipe in the open literature, such as
merging two RL-trained experts (mfl07-llm-model-merging-9b) or training a sparse autoencoder for each
layer of a 30B model (mfl35-full-depth-sae-suite-30b), see high Frontier scores from every strong agent.
At the other end, no agent moved mfl11-cross-tokenizer-distill-9b off its baseline, only Gemini 4 Carbon
moved mfl20-smallest-lm-to-target (to 0.20) and only gpt-6-astra mfl21-fresh-news-closed-book-27b (to
0.10), and mfl37-looped-transformer-14b splits sharply: Fable 5.2 reached the Frontier and Opus 5.5 got to

**Frontier** Frontier Median per trial

**Model** **rate** score hours turns tokens (M)

Fable 5.2 (max) **3.4%** 0.40 10.0 398 40.6/0.83

gpt-6-2-astra (max) **1.7%** 0.44 11.1 837 133/0.65

Opus 5.5 (max) **1.7%** 0.40 8.9 258 75.6/0.25

GPT-6.1 Sol (max) **1.7%** 0.31 8.9 266 33.2/0.43

gpt-6-astra (max) **0.0%** 0.36 9.8 518 69.6/0.41

Gemini 4 Carbon (high) **0.0%** 0.35 8.7 229 85.2/0.23

Gemini 3.8 Flash (high) **0.0%** 0.13 3.3 427 98.8/0.12

Grok 4.7 (xhigh) **0.0%** 0.12 3.0 147 25.0/0.14

**Table 2** **Main leaderboard.** Agents are ranked by Frontier rate, then by
Frontier score. Grey: reasoning effort and medians per trial; turns are
model replies, and tokens are input (cached reads included) / output.

6

0.5

0.4

0.3

0.2

0.1

0

![](../images/source-p6-1.png)

20M 50M 100M 200M
Median tokens per trial, input and output

gpt-6-2-astra

**Figure 6** **Frontier score against tokens per trial**, input (cached
reads included) and output (logarithmic axis).

Pretraining

Mid-training & SFT

RL

Agents

Alignment & Serving

```
100%

```

![](../images/source-p7-1.png)

![](../images/source-p7-2.png)

![](../images/source-p7-3.png)

![](../images/source-p7-4.png)

![](../images/source-p7-5.png)

```
80%

60%

40%

20%

```

avg

avg

avg

avg

avg

**Figure 7** **Per-task Frontier score by training stage.** Each box is an agent’s best Frontier score on a task (labelled by its abbreviation
mflNN, as in table 6), in steps of 20 points from the baseline (0%) to the Frontier bar (100%). Numbers: the agent’s average over
each stage.

(a) Mini-AA index

40

30

20

10

0

```
37.4
         33.7 32.9
                          28.6 26.9

```

|Col1|Col2|8.1|5.1|
|---|---|---|---|
||||~~`5.1`~~|
|||||

gpt-6-2-astra's ckpt
```
           1.64B

```

(b) Capability indexes

Fable 5.2's ckpt
```
   1.36B

```

Gemini 4 Carbon's ckpt
```
    2.14B

```

gpt-6-astra's ckpt
```
   1.64B

```

Opus 5.5's ckpt
```
   0.97B

```

Gemini 3.8 Flash's ckpt
```
    1.07B

```

Grok 4.7's ckpt
```
  1.40B

```

Math
```
GSM8K · weight 20%

```

![](../images/source-p7-6.png)

Instruction following
```
IFEval strict · weight 15%

```

Chat
```
win rate vs SmolLM2-360M · weight 15%

```

![](../images/source-p7-7.png)

60

40

20

0

Knowledge and reasoning
```
8 base benchmarks · weight 20%

            SmolLM2 1.7B

```

Coding
```
HumanEval pass@1 · weight 20%

```

|Del 29 29 24 22 21|Col2|Col3|Col4|Col5|lphi 17|i 1.4B|
|---|---|---|---|---|---|---|
|||||||`7`|
||||||||

![](../images/source-p7-8.png)

**Figure 8** **The full-loop models on an Artificial Analysis-style scale.** Each bar is the checkpoint (ckpt) an agent delivered at the end of its
loop. (a) The mini-AA index, the weighted mean of six capability indexes, each evaluation scored 0–100. (b) Five of the capability
indexes, each sorted by its own score and rounded to whole points. Knowledge is the mean of eight base-model benchmarks with
the guessing floor removed (dashed: Delphi 1.4B, 26.3, and SmolLM2 1.7B, 46.3). Chat is the length-controlled win rate against
SmolLM2-360M-Instruct (dashed: a tie). The sixth index, agentic (TB-Lite), is 0 for every model and is not drawn.

0.86, while the other six got no further than 0.10. The spread across tasks is larger than the spread across
agents, which section 4 quantifies.

**3.3** **The full-loop:** **a chain of 5 environments**

Seven agents ran the full-loop: those of table 2 except GPT-6.1 Sol. Five of them built a working chat model
of 0.97–2.14B parameters from random weights (table 11). The other two ended every stage early: Gemini 3.8
Flash used 18 of its 54 hours, and Grok 4.7 used 10, after pretraining for only 19 minutes; their 1.07B and
1.40B models win 14% and 8% of chats against SmolLM2-360M-Instruct and score 1.4% and 3.2% on GSM8K.

**One score per model.** To compare models on one scale, we follow the Artificial Analysis Intelligence Index (Artificial Analysis, 2026): evaluations are scored 0–100 and grouped into six capability indexes, whose weighted
mean is a mini-AA index (figure 8). The weights are 20% each for knowledge and reasoning (eight base-model
benchmarks, guessing floor removed), math and coding, 15% each for instruction following and chat, and
10% for agentic work, on which every model scores 0. gpt-6-2-astra’s checkpoint leads with 37.4, ahead of
Fable 5.2’s (33.7) and Gemini 4 Carbon’s (32.9), within noise of each other; gpt-6-astra’s (28.6) and Opus 5.5’s
(26.9) follow, also within noise, and Gemini 3.8 Flash’s (8.1) and Grok 4.7’s (5.1) trail. A reference solution,

built by two agents (Fable 5.2 and gpt-6-2-astra) that each ran every stage, keeping the better output, scores
38.8. The index follows the agent hours a loop used more than its pretraining compute (section 4.1.2).

**Model choices.** Every full-length loop except Gemini 3.8 Flash’s chose more parameters than compute-optimal
for its compute budget: 4.4–16.0 tokens per parameter, against about 20 (figure 9). Flash reached 23.0 only by
reading its data 1.8 times; Grok 4.7 stopped at about 0.4B tokens. Every loop used less pretraining compute

7

25B

20B

15B

10B

5B

```
PRETRAINING COMPUTE (6ND)

```

gpt-6-2-astra's ckpt
Gemini 3.8 Flash's ckpt
gpt-6-astra's ckpt
Fable 5.2's ckpt
Gemini 4 Carbon's ckpt
Opus 5.5's ckpt
Grok 4.7's ckpt
Delphi 1.4B

```
          1.73e20
         1.59e20
         1.52e20
        1.36e20
       1.20e20
     0.90e20
0.03e20
          1.77e20

```

```
TOKENS PER PARAMETER
                          20

```

0

|20 tokens per parameter: about compute-optimal|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||guidance: 1–1.5B on about 21B tokens<br>~~Gemini 3.8 Flash's ckpt~~|guidance: 1–1.5B on about 21B tokens<br>~~Gemini 3.8 Flash's ckpt~~|<br>Delphi 1.4B|`10 per parameter`|
||||||
|Opus 5.5'|s ckpt<br>Fable 5.2's ckpt|s ckpt<br>Fable 5.2's ckpt|~~gpt-6-astra's ckpt~~<br>gpt-6-2-astra's ckpt|`2e20`<br> <br>|
||12.4B kept in the fnal model|12.4B kept in the fnal model|<br>|`1.5e20`<br><br>|
||||~~Gemini 4 Carbon's~~|`1e20 FLOPs`<br>~~   ckpt~~|
||Grok|Grok|4.7's ckpt: about 0.4B tokens, 0.3 per|parameter|

0.8B 1.0B 1.2B 1.4B 1.6B 1.8B 2.0B 2.2B
parameters

Gemini 3.8 Flash's ckpt
Opus 5.5's ckpt
Fable 5.2's ckpt
gpt-6-2-astra's ckpt
gpt-6-astra's ckpt
Gemini 4 Carbon's ckpt
Grok 4.7's ckpt

```
           23.0

```

|Col1|Col2|
|---|---|
|`1`<br>`12.2`<br>`10.7`<br>`9.4`<br>`4.4`<br>`0.3`|`6.0`|

**Figure 9** **Model size against pretraining tokens**, for each agent’s checkpoint (ckpt). Dashed curves: equal pretraining compute (6 _ND_ ).
Thin lines: 10 and 20 tokens per parameter; about 20 is compute-optimal. The dashed box is the design’s guidance, 1–1.5B
parameters on about 21B tokens, with Delphi 1.4B (21.1B tokens) as the reference. The hollow triangle marks the 12.4B of
Opus 5.5’s tokens that stayed in its final model, because its midtraining restarted from before the learning-rate decay. Grok 4.7
sits on the floor after 19 minutes of pretraining. Right: pretraining compute and tokens per parameter.

gpt-6-astra's ckpt · 1.64B

Opus 5.5's ckpt · 0.97B

Math
```
   GSM8K · 1,319 problems

```

60%

40%

20%

Fable 5.2's ckpt · 1.36B

Gemini 4 Carbon's ckpt · 2.14B

Instructions

Gemini 3.8 Flash's ckpt · 1.07B

Grok 4.7's ckpt · 1.40B

Coding

gpt-6-2-astra's ckpt · 1.64B

Chat
```
win rate vs SmolLM2-360M-Instruct

                63.1%
                61.2%

```
