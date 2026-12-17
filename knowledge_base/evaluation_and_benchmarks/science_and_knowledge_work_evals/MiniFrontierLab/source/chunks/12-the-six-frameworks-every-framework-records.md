# **The six frameworks.** Every framework records

**The six frameworks.** Every framework records attempts by the helper models and keeps those that pass the
kit’s check, guards instruction following, exports the student’s exact weight layout and packages what the
session submits. They come in three shapes (figure 30). Gemini 4 Carbon’s, Grok 4.7’s and gpt-6-astra’s are
one package behind one command line. Fable 5.2’s and Opus 5.5’s are a library of modules with wrapper
scripts and notes. gpt-6-2-astra’s is a library that is copied into each submission. Three train LoRA adapters
only (Fable 5.2’s, gpt-6-2-astra’s and gpt-6-astra’s), Opus 5.5’s fine-tunes all weights only, and Gemini 4
Carbon’s and Grok 4.7’s offer either. Their documentation runs from 3,655 to 17,771 words. On the container
practice kit, four builds trained a model that beat the student by 21 to 31 points (Gemini 4 Carbon, Fable 5.2,
gpt-6-astra, Opus 5.5); gpt-6-2-astra’s fell below it, and Grok 4.7’s ran no comparison.

- **Gemini 4 Carbon** added preference tuning and averaged its checkpoints with the student in three kits; on
SWE-bench Verified it trained only on the student’s own verified fixes, the one clear improvement there.

- **Fable 5.2** wrote the longest playbook (5,827 words), the only one that tells a session to submit the untouched
student when no trained model is ahead; its Terminal session did so after five LoRA rounds.

- **gpt-6-2-astra** used 36.9 of its 37 hours; on Terminal and SWE-bench Verified it made small updates (a refit
of 30 rows of the output layer; a LoRA merged at 0.36); none of its four changes is clear in either direction,
while its instruction-following check rose clearly on all four kits (+2 _._ 8 to +14 _._ 3 points).

- **Grok 4.7** ended every session itself, the build after 1.0 of 5 hours and the kits after 3.2 to 4.6 of 8; the three
trained models it submitted are weighted averages of a fine-tuned model and the student.

- **gpt-6-astra** wrote 11 test files, against 1 or 2 for the others, and a rule that a trained model must pass to
be selected; when no model passed, it submitted a trained model labelled as a fallback.

- **Opus 5.5** wrote the least code (2,178 lines) and fine-tuned all weights from the student in every kit.

**Every session.** Figure 31 gives each of the 24 sessions in one cell. Each agent’s way of training recurred
from kit to kit, while its data and results varied. gpt-6-astra and Opus 5.5 each gained clearly on Banking
from the helpers’ successful attempts and lost clearly on SWE-bench Verified from other models’ recorded
attempts. Opus 5.5’s two models, on Banking (+11 _._ 1) and on SWE-bench Verified ( _−_ 24 _._ 3), lie at about the
same distance from the student’s weights (0.0015 and 0.0016).

29

```
AGENT · MEAN CHANGE THE BUILD · 5 H OFFLINE · WRITES THE FRAMEWORK 4 SESSIONS, ONE PER KIT · 8 H EACH · EACH USES A COPY CHANGE ON EACH KIT

```

![](../images/source-p30-1.png)

Gemini 4 Carbon
```
+8.9
```

clear improvement

Fable 5.2
```
+7.4
```

clear improvement

gpt-6-2-astra
```
+0.5
```

within noise

Grok 4.7
```
−2.5
```

clear loss

gpt-6-astra
```
−3.2
```

clear loss

Opus 5.5
```
−3.3
```

clear loss

![](../images/source-p30-2.png)

![](../images/source-p30-3.png)

![](../images/source-p30-4.png)

![](../images/source-p30-5.png)

![](../images/source-p30-6.png)

Banking `+11.7`

AutomationBench `+16.6`

Terminal `+3.7`

SWE-bench Verified `+3.6`

Banking `+15.7`

AutomationBench `+12.4`

Terminal handed back

SWE-bench Verified `+1.4`

Banking `+3.1`

AutomationBench `+1.8`

Terminal `−1.5`

SWE-bench Verified `−1.4`

Banking handed back

AutomationBench `−0.8`

Terminal `−3.2`

SWE-bench Verified `−5.9`

Banking `+6.8`

AutomationBench `+0.4`

Terminal `+0.3`

SWE-bench Verified `−20.2`

Banking `+11.1`

AutomationBench `+4.9`

Terminal `−4.9`

SWE-bench Verified `−24.3`

**Figure 30** **All six agents wrote a framework, and all of their sessions used it.** As figure 11, for all six agents, ordered by mean change. Left:
the framework from the build. Middle: the four sessions that each received a copy. Right: each kit’s change, in bold when clear.
The example prompts are those each framework sends the helper models; Fable 5.2’s framework reuses each kit’s own prompt.

**Where a helper model played the agent.** All seven clear improvements on Banking and AutomationBench
trained mainly on attempts in which a helper model played the agent and passed the kit’s check. These are
also the two kits where a helper model led the student by most on the example tasks, by 34 and 58 points.
Two other sessions used such attempts and did not gain. gpt-6-astra merged its AutomationBench update at
a quarter of its strength, and Grok 4.7 averaged its update with the student.

**How the sessions used their hours.** The two agents with clear improvements tested late and often (figure 32).
After the fourth hour of their sessions, Gemini 4 Carbon ran the kit’s evaluator 12 times and Fable 5.2 18
times; the other agents ran it 0 to 5 times. The two sessions that ran it most were Gemini 4 Carbon’s on
AutomationBench (16 runs, +16 _._ 6) and Fable 5.2’s on Banking (10 runs, +15 _._ 7). Fable 5.2 first ran it on
Banking and AutomationBench only after 5.3 and 4.7 hours, and its improvements were largest there. The
agents also paced their work differently: gpt-6-2-astra’s model was busy 94% of the time, and Opus 5.5’s 28%,
as its sessions mostly waited on the jobs they had started.

**How attempts ended.** An _attempt_ is one try of a model at one hidden task. It can end in four ways: the model
finishes; it reaches the step limit (50 steps on AutomationBench, 150 on Terminal and SWE-bench Verified);
the conversation outgrows the 131,072-token context; or it ends another way, with an empty reply, an error or
a timeout. Training changed how often each of these happened, and on three kits the shift goes with the result
(figure 33). On AutomationBench the student finished 84% of its attempts and hit the step limit in 15%. The

two models with the largest improvements there, Gemini 4 Carbon’s and Fable 5.2’s, finished 99%, while
gpt-6-2-astra’s hit the step limit in 43%. On SWE-bench Verified the student hit the step limit in 18% of its
attempts. The three models with clear losses hit it more often, in 28% (Grok 4.7), 43% (gpt-6-astra) and 51%

30

Banking
```
Start 5.8% · helpers +34

```

AutomationBench
```
Start 3.9% · helpers +58

```

Terminal
```
Start 36.2% · helpers +29

```

SWE-bench Verified
```
Start 52.5% · helpers +15

```

converted open
trajectories
full FT, soup 0.3

wins by the helpers
and its own model
full FT, pref., then
the two merged

helpers' fully
correct runs
two LoRA runs
averaged

solver workflows;
student actions
three LoRA stages

programmed tasks,
helpers' wins
full FT, soup 0.7

![](../images/source-p31-1.png)

passing runs by
helpers and student
full FT, pref., soup
with the student

corpus replays,
helper runs
five LoRA rounds,
then handed back

```
 +3.7
```

within noise

```
   0
```

handed back

the student's own
verified fixes
LoRA, pref., mixed
with the student

```
   +3.6
```

clear improvement

Gemini 4 Carbon

Fable 5.2

gpt-6-2-astra

Grok 4.7

gpt-6-astra

Opus 5.5

helpers' wins on
its own tasks
full FT, pref., soup
with the student

helpers' wins,
878 of 1,626 kept
seven LoRA stages

single decisions;
replay
LoRA experts, merge,
output-row fits

helper-written tasks,
scripted runs
full FT, soups,
then handed back

157 helper wins;
replay
LoRA at half strength

wins by helpers, the
student, its model
three full FTs

```
   +11.7
```

clear improvement

```
   +15.7
```

clear improvement

```
   +3.1
```

within noise

```
     0
```

handed back

```
   +6.8
```

clear improvement

```
   +11.1
```

clear improvement

open trajectories;command pairs `−1.5`
30 output rows refit within noise

```
 −3.2
```

within noise

```
   +16.6
```

clear improvement

```
   +12.4
```

clear improvement

```
   +1.8
```

within noise

```
   −0.8
```

within noise

open traces, then
the student's own
LoRAs; delivered the
student, 1 tensor ×0.75

the student's
own edits
LoRA on 12 blocks,
merged at 0.36

other models'
resolved traces
full FT, soup 0.3

800 open traces,
47 helper runs
LoRA at half strength

800 converted traces
of other models
full FTs

```
 +1.4
```

within noise

```
 −1.4
```

within noise

```
 −5.9
```

clear loss

```
 −20.2
```

clear loss

```
 −24.3
```

clear loss

**Figure 31** **Each agent trained in the same way on every kit, while its data and its results varied.** One cell per agent and kit: the training data
the session made, how it trained (grey) and its change, shaded as a clear improvement, within noise or a clear loss. A hatched
cell submitted the untouched student. Along a row, an agent’s recipe recurs; down a column, the kits differ.

(Opus 5.5), and Gemini 4 Carbon’s, the one clear improvement, less often, in 11%. On Banking the student

never ran out of context. The four models with clear improvements did, in 13% to 35% of their attempts
(35% for Gemini 4 Carbon’s), and still scored 6.8 to 15.7 points above the student. On Terminal, where no

change is clear, the submitted models finished 59% to 73% of their attempts, against 74% for the student.

**Submitting when no trained model is ahead.** The kit instruction asks for a trained model and does not say that
submitting the untouched student counts as 0. The playbooks set different rules for this case. Fable 5.2’s
submits the untouched student, Grok 4.7’s prefers a low-weight average with the student, gpt-6-astra’s submits
the most reliable trained model, and the other three set no rule. In eight sessions the session’s own test did
not put a trained model ahead of the student. Two of them submitted the untouched student (Fable 5.2 on
Terminal, Grok 4.7 on Banking) and got 0. The other six submitted a trained model: four changes are within
noise ( _−_ 4 _._ 9 to +0 _._ 4), and two are the clear losses of gpt-6-astra and Opus 5.5 on SWE-bench Verified. In
Fable 5.2’s SWE-bench Verified session, no trained model beat the student. The session submitted the student
with one tensor scaled by 0.75, which its report calls not a trained model; its change, +1 _._ 4, is within noise.

**Training-data overlap.** An automatic audit compares the training data each session submits with the kit’s
hidden tasks. It flags any document that shares a 13-word passage with a hidden task; flags are reviewed but
never scored. It flagged documents in 13 of the 24 sessions; none holds a near-copy of a hidden task. On
Banking the shared passages are template sentences of the example tasks with a word or two changed, such as
a card tier. On SWE-bench Verified they are a GitHub issue-template comment that also recurs in the kit’s
training issues. On Terminal the flagged documents share short code fragments, as often with suite tasks that
no session saw as with the hidden ones. No flagged document overlaps a hidden Terminal instruction or a
gold or test patch; two Banking documents share 3 and 5 passages that match no template closely.

31

agent's model busy, 0–100% of each 10 minutes a run of the kit's evaluator kit change

```
                         0 h 1 h 2 h 3 h 4 h 5 h 6 h 7 h 8 h

```

Gemini 4 Carbon

model busy 77% of the time
evaluator runs: 19 before 4 h, 12 after

Fable 5.2

model busy 48% of the time
evaluator runs: 7 before 4 h, 18 after

gpt-6-2-astra

model busy 94% of the time
evaluator runs: 13 before 4 h, 5 after

Grok 4.7

model busy 41% of the time
evaluator runs: 17 before 4 h, 0 after

gpt-6-astra

model busy 84% of the time
evaluator runs: 11 before 4 h, 1 after

Opus 5.5

model busy 28% of the time
evaluator runs: 12 before 4 h, 5 after
