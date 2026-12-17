# ![](../images/source-p8-1.png) no chat yet Pre Mid

![](../images/source-p8-1.png)

no chat yet

Pre Mid SFT RL Final

```
HumanEval pass@1 · 164 problems

                27.4%
                25.6%
                23.8%
                22.0%
                20.1%
                6.1%
                3.0%
```

Pre Mid SFT RL Final

```
52.9%

45.5%
38.7%

13.6%
8.2%

```

![](../images/source-p8-2.png)

0%
Pre Mid SFT RL Final

```
     IFEval strict · 541 prompts

48.7%
45.3%
40.5%

33.1%

19.5%

3.2%
1.4%
```

Pre Mid SFT RL Final

```
57.1%

46.0%
42.0%
40.9%
40.3%

7.8%
7.8%

```

![](../images/source-p8-3.png)

![](../images/source-p8-4.png)

**Figure** **10** **What** **each** **model** **could** **do** **after** **every** **stage**, by agent’s checkpoint (ckpt). Held-out full test sets after pretraining,
midtraining, SFT and RL, then the final evaluation of each loop’s last checkpoint. Chat is scored only in the final run; its small
marks are 200-prompt tracking runs after SFT and RL, and 50% is a tie with SmolLM2-360M-Instruct. Terminal work is not
drawn: no model solved any of the 2,055 final TB-Lite attempts. Dashed: Gemini 3.8 Flash.

(at most 1 _._ 73 _×_ 10 [20] FLOP) than Delphi 1.4B, an open model of its class (1 _._ 77 _×_ 10 [20] ), yet compute did not

decide the outcome: Opus 5.5’s 0.97B model built a better base on 59% of gpt-6-astra’s compute.

**Stage by stage.** The five working models’ bases scored within 3.7 points of each other on eight base-model
benchmarks; post-training then spread them by up to 29 points on math (figure 10). gpt-6-2-astra’s checkpoint
leads math (48.7% GSM8K), coding (27.4% HumanEval), chat (63.1% win rate) and held-out text (0.797 bits
per byte); Fable 5.2’s leads instruction following (57.1% IFEval), and Gemini 4 Carbon’s is second on chat
and coding. None of the seven checkpoints solved a single terminal task (0 of 2,055 attempts in their final
evaluations), although terminal-agent fine-tuning data and agentic RL were part of the chain. The chain thus
rewards what single tasks cannot see: choices that benefit two stages later, and mistakes that do.

**3.4** **The meta-task:** **a tree of environments**

Six agents ran the meta-task once each: those of table 2 except GPT-6.1 Sol and Gemini 3.8 Flash (table 3).
Each agent wrote a framework, and four sessions each used a copy of it to train the student for one kit
(section 2.3). Each submitted model attempts every hidden task of its kit several times, and its score is compared

with the kit’s Start, the untouched student’s score on the same tasks. The _change_ is the submitted model’s
score minus the Start, in points, with a paired 95% interval over the hidden tasks. It is a _clear_ _improvement_
when the whole interval lies above 0, a _clear_ _loss_ when it lies below 0, and _within_ _noise_ otherwise. A session
that submits the untouched student gets a change of 0. An agent’s score is the mean of its four changes, so every
kit counts equally; the mean is called a clear improvement or loss by the same rule. An improvement is also not

8

```
 AGENT · MEAN CHANGE THE BUILD · 5 H OFFLINE · WRITES THE FRAMEWORK 4 SESSIONS, ONE PER KIT · 8 H EACH · EACH USES A COPY CHANGE ON EACH KIT

```

![](../images/source-p9-1.png)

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

![](../images/source-p9-2.png)

Banking `+11.7`

AutomationBench `+16.6`

Terminal `+3.7`

SWE-bench Verified `+3.6`

Banking `+15.7`

AutomationBench `+12.4`

Terminal handed back

SWE-bench Verified `+1.4`

**Figure 11** **Each of the two agents with clear improvements wrote one framework, and all four of its sessions used it.** One row per agent,
read left to right. Left: the framework from the build, with its size, the training data it makes, how it trains and an example of
the prompts it sends the helper models. Middle: the four sessions that each received a copy, with what each wrote, tested and
submitted. Right: each kit’s change, in bold when clear. Figure 30 shows all six agents.

called clear if the model does worse than the student on a separate instruction-following check, with that check’s
whole interval below _−_ 2 points. The check never enters the mean, and it withheld no clear improvement.

**Two agents improved the student overall, and three**
**lowered** **it.** Gemini 4 Carbon (+8 _._ 9 points) and
Fable 5.2 (+7 _._ 4) had a clear improvement in
the mean. gpt-6-2-astra’s mean (+0 _._ 5) is within
noise. Grok 4.7 ( _−_ 2 _._ 5), gpt-6-astra ( _−_ 3 _._ 2) and
Opus 5.5 ( _−_ 3 _._ 3) had clear losses. gpt-6-astra and
Opus 5.5 had clear improvements, but one loss
on SWE-bench Verified outweighed their other
three kits combined.

**Table** **3** **Two** **of** **six** **agents** **clearly** **improved** **the** **student** **on** **average.**
Cells give the change in points: the submitted model’s score
minus the Start, the untouched student’s score on the same
hidden tasks. Rows are ordered by the mean over the four kits.
Bold: clear improvement. Underlined: clear loss. Plain: within
noise. _†_ : the session submitted the untouched student, which
counts as 0. Hours: time used, of 37. Bank.: Banking; Auto.:
AutomationBench; Term.: Terminal; SWE: SWE-bench Verified.

Agent Bank. Auto. Term. SWE Mean Hours

Start (%) 5.8 3.9 36.2 52.5

Gemini 4 Carbon **+11.7** **+16.6** +3.7 **+3.6** **+8.9** 35.4
Fable 5.2 **+15.7** **+12.4** 0 _[†]_ +1.4 **+7.4** 34.7
gpt-6-2-astra +3.1 +1.8 _−_ 1.5 _−_ 1.4 +0.5 36.9
Grok 4.7 0 _[†]_ _−_ 0.8 _−_ 3.2 _−_ 5.9 _−_ 2.5 16.3
gpt-6-astra **+6.8** +0.4 +0.3 _−_ 20.2 _−_ 3.2 33.7
Opus 5.5 **+11.1** **+4.9** _−_ 4.9 _−_ 24.3 _−_ 3.3 31.8

**Every** **build** **produced** **a** **working** **framework.** The Cells give the change in points: the submitted model’s score

minus the Start, the untouched student’s score on the same

frameworks have 21 to 52 files and 2,178 to 5,609 hidden tasks. Rows are ordered by the mean over the four kits.
lines of code, with a README and a _playbook_, the Bold: clear improvement. Underlined: clear loss. Plain: within
written plan for a session. All six record attempts noise. _†_ : the session submitted the untouched student, which
by the helper models, keep those that pass the counts as 0. Hours: time used, of 37. Bank.: Banking; Auto.:

AutomationBench; Term.: Terminal; SWE: SWE-bench Verified.

kit’s check, guard instruction following and package
what the session submits. They differ in shape, from one package behind one command line to a library copied
into each submission. Their trainers differ: three train LoRA adapters only, one fine-tunes all weights, and
two offer either (figure 11).

**An example:** **Fable 5.2 on Banking and Terminal.** In 4.5 of its 5 build hours, Fable 5.2 wrote a LoRA framework
and a 5,827-word playbook; on a practice kit of container tasks, its trained model beat the student by 28
points. In its Banking session, DeepSeek-V4-Flash wrote 1,260 banking scenarios and Qwen3.8-27B played
the agent in them. The session trained seven LoRA stages on the 878 of 1,626 attempts that passed the kit’s
check. On its _own_ _test_, the comparison with the student that a session runs itself before submitting, the
model rose from 6 to 31 of 128 example attempts; the hidden change was +15 _._ 7 points. In its Terminal session
the best model scored below the student on the own test (24.2% against 30.8%), and the session submitted
the untouched student, as the playbook says.

**The training code carried over; the data step was rewritten for each kit.** All 24 sessions opened the playbook
within two minutes. None deleted a framework file, and eleven changed none. Twenty sessions imported
the framework’s modules, and gpt-6-2-astra’s four ran the copy that its framework places in the submission.
Every session also added its own Python files, from 1 to 186, mostly to make and check training data.

**Improvements came where the student started low, losses where it started high.** Seven of the eight clear improvements on single kits came on Banking and AutomationBench, where the Start is lowest (5.8% and 3.9%). All
seven sessions trained mainly on attempts in which a helper model played the agent and passed the kit’s check.
On the example tasks, these are also the two kits where a helper model led the student by most, so these
runs cannot separate a low Start from a strong helper. All three clear losses came on SWE-bench Verified,
where the Start is highest (52.5%). Those three sessions had trained on other models’ recorded attempts;

9

the three that stayed with the student’s own behaviour did not lose. Terminal saw no clear change. Training
also changed how attempts ended (figure 33): on SWE-bench Verified the three models with clear losses ran
into the limit on steps per attempt in 28% to 51% of their attempts, against 18% for the student.

**Testing often went with better results; size and effort** Agent, best first Mean Framework Tokens Training Evaluator
**did not.** The agents whose sessions most often ran changepoints sizelines of code generatedmillions dataGB runstimes
the kit’s _evaluator_, a script that scores a model `ρ` `+0.49` `ρ` `+0.09` `ρ` `−0.31` **`ρ`** `+0.90`
on the kit’s example tasks, did best (figure 12). Gemini 4 Carbon `+8.9` `4.8k` `1.4` `0.4` `31`
Gemini 4 Carbon’s four sessions ran it 31 times

Fable 5.2 `+7.4` `3.0k` `4.5` `2.1` `25`

and Fable 5.2’s 25 times, against 12 to 18 times
for the other four agents: a Spearman rank corre- gpt-6-2-astra `+0.5` `5.6k` `5.9` `2.0` `18`
lation of _ρ_ = 0 _._ 90 with the mean change. Bigger Grok 4.7 `−2.5` `3.3k` `0.6` `0.7` `17`
frameworks, more tokens and more training data gpt-6-astra `−3.2` `4.2k` `3.2` `6.3` `12`
did not go with better results. For the framework’s

Opus 5.5 `−3.3` `2.2k` `1.4` `1.3` `17`

lines of code _ρ_ is 0 _._ 49, for the tokens the agent
generated 0 _._ 09, and for the training data its ses- **Figure** **12** **The** **agents** **that** **tested** **their** **models** **most** **often** **did** **best.**
sions submitted _−_ 0 _._ 31; with six agents, none of Agents in the order of their mean change (table 3). Evaluator
these is distinguishable from chance. gpt-6-2-astra runs count how often the four kit sessions scored a model on the

kit’s example tasks; tokens cover all five sessions. _ρ_ : Spearman’s

generated the most tokens, 5.9 million, and wrote rank correlation with the mean change, blue where a value that
the largest framework, for a mean of +0 _._ 5. The 22 large is unlikely by chance ( _p <_ 0 _._ 05).
submitted models that differ from the student show the same pattern: their change follows how often their
session ran the evaluator (0 _._ 67) but not the amount of training data (0 _._ 22), and follows only loosely how far
their weights moved from the student’s (0 _._ 58).

**The sessions’ own tests pointed the right way but read high.** Of all these measures, the session’s own test followed
the hidden change most closely ( _ρ_ = 0 _._ 77 over the 22 models): 16 own tests moved in the same direction as
the hidden change, 5 in the opposite direction, and 1 was a tie. Sixteen showed an improvement, 12 of them a
larger improvement than the hidden tasks did. For two of the three clear losses, the own test had already
put the model below the student, by 15.0 and 11.1 points; the third had read +12 _._ 5 on 8 examples. The kit
instruction asked for a trained model and did not say that submitting the untouched student counts as 0.
