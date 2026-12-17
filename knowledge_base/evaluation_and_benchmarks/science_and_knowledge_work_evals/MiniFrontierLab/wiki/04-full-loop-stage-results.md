> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Full-loop stage results and the meta-task tree of environments

**In one sentence:** Post-training, not the pretraining bases, spread the full-loop models apart — and no checkpoint solved any of 2,055 terminal attempts — while in the meta-task only Gemini 4 Carbon and Fable 5.2 clearly improved the student on average, with frequent evaluator testing, not framework size, tokens, or training-data volume, tracking success.

## Key points
- The five working models' bases scored within 3.7 points of each other on eight base-model benchmarks, but post-training spread them by up to 29 points on math.
- gpt-6-2-astra's checkpoint leads math (48.7% GSM8K), coding (27.4% HumanEval), chat (63.1% win rate) and held-out text (0.797 bits per byte); Fable 5.2's leads instruction following (57.1% IFEval), and Gemini 4 Carbon's is second on chat and coding.
- None of the seven checkpoints solved a single terminal task (0 of 2,055 attempts in their final evaluations), although terminal-agent fine-tuning data and agentic RL were part of the chain.
- Compute did not decide the outcome: Opus 5.5's 0.97B model built a better base on 59% of gpt-6-astra's compute.
- In the meta-task, two of six agents clearly improved the student on average — Gemini 4 Carbon (+8.9 points) and Fable 5.2 (+7.4) — gpt-6-2-astra (+0.5) was within noise, and Grok 4.7 (−2.5), gpt-6-astra (−3.2) and Opus 5.5 (−3.3) had clear losses.
- Every build produced a working framework (21 to 52 files, 2,178 to 5,609 lines of code, with a README and a playbook); three trained LoRA adapters only, one fine-tuned all weights, and two offered either.
- Improvement came where the student started low and loss where it started high: seven of the eight clear single-kit improvements were on Banking and AutomationBench (Start 5.8% and 3.9%), and all three clear losses were on SWE-bench Verified (Start 52.5%).
- Testing tracked success, size and effort did not: evaluator runs correlated ρ = +0.90 with mean change, versus ρ = +0.49 for framework lines of code, +0.09 for tokens generated, and −0.31 for training data submitted.

---
## Figure 10 — stage-by-stage results

![Figure 10: what each model could do after every stage](images/source-p8-1.png)

> "**Figure 10** **What** **each** **model** **could** **do** **after** **every** **stage**, by agent's checkpoint (ckpt). Held-out full test sets after pretraining, midtraining, SFT and RL, then the final evaluation of each loop's last checkpoint. Chat is scored only in the final run; its small marks are 200-prompt tracking runs after SFT and RL, and 50% is a tie with SmolLM2-360M-Instruct. Terminal work is not drawn: no model solved any of the 2,055 final TB-Lite attempts. Dashed: Gemini 3.8 Flash."

The chunk's panel extracts name HumanEval pass@1 (164 problems) and IFEval strict (541 prompts); their value lists are interleaved in the extract, so the per-stage values below are the ones stated in the prose.

**Stage by stage.** "The five working models' bases scored within 3.7 points of each other on eight base-model benchmarks; post-training then spread them by up to 29 points on math (figure 10). gpt-6-2-astra's checkpoint leads math (48.7% GSM8K), coding (27.4% HumanEval), chat (63.1% win rate) and held-out text (0.797 bits per byte); Fable 5.2's leads instruction following (57.1% IFEval), and Gemini 4 Carbon's is second on chat and coding."

**Terminal tasks.** "None of the seven checkpoints solved a single terminal task (0 of 2,055 attempts in their final evaluations), although terminal-agent fine-tuning data and agentic RL were part of the chain. The chain thus rewards what single tasks cannot see: choices that benefit two stages later, and mistakes that do."

**Compute.** The chunk opens mid-sentence: "…(at most 1.73 × 10²⁰ FLOP) than Delphi 1.4B, an open model of its class (1.77 × 10²⁰), yet compute did not decide the outcome: Opus 5.5's 0.97B model built a better base on 59% of gpt-6-astra's compute." The subject of the first comparison is not recovered in this chunk.

## 3.4 The meta-task: a tree of environments

![Figure 11: the two agents with clear improvements and their frameworks](images/source-p9-1.png)

"Six agents ran the meta-task once each: those of table 2 except GPT-6.1 Sol and Gemini 3.8 Flash (table 3). Each agent wrote a framework, and four sessions each used a copy of it to train the student for one kit (section 2.3). Each submitted model attempts every hidden task of its kit several times, and its score is compared with the kit's Start, the untouched student's score on the same tasks."

### How change and "clear" are defined

- The *change* is the submitted model's score minus the Start, in points, with a paired 95% interval over the hidden tasks.
- It is a *clear improvement* when the whole interval lies above 0, a *clear loss* when it lies below 0, and *within noise* otherwise.
- A session that submits the untouched student gets a change of 0.
- An agent's score is the mean of its four changes, so every kit counts equally; the mean is called a clear improvement or loss by the same rule.
- An improvement is also not called clear if the model does worse than the student on a separate instruction-following check, with that check's whole interval below −2 points. The check never enters the mean, and it withheld no clear improvement.

### Table 3 — two of six agents clearly improved the student on average

Cells give the change in points: the submitted model's score minus the Start. Bold: clear improvement. Plain: within noise. †: the session submitted the untouched student, which counts as 0. Hours: time used, of 37. Bank.: Banking; Auto.: AutomationBench; Term.: Terminal; SWE: SWE-bench Verified.

| Agent | Bank. | Auto. | Term. | SWE | Mean | Hours |
|---|---|---|---|---|---|---|
| Start (%) | 5.8 | 3.9 | 36.2 | 52.5 | — | — |
| Gemini 4 Carbon | **+11.7** | **+16.6** | +3.7 | **+3.6** | **+8.9** | 35.4 |
| Fable 5.2 | **+15.7** | **+12.4** | 0 † | +1.4 | **+7.4** | 34.7 |
| gpt-6-2-astra | +3.1 | +1.8 | −1.5 | −1.4 | +0.5 | 36.9 |
| Grok 4.7 | 0 † | −0.8 | −3.2 | −5.9 | −2.5 | 16.3 |
| gpt-6-astra | **+6.8** | +0.4 | +0.3 | −20.2 | −3.2 | 33.7 |
| Opus 5.5 | **+11.1** | **+4.9** | −4.9 | −24.3 | −3.3 | 31.8 |

"Gemini 4 Carbon (+8.9 points) and Fable 5.2 (+7.4) had a clear improvement in the mean. gpt-6-2-astra's mean (+0.5) is within noise. Grok 4.7 (−2.5), gpt-6-astra (−3.2) and Opus 5.5 (−3.3) had clear losses. gpt-6-astra and Opus 5.5 had clear improvements, but one loss on SWE-bench Verified outweighed their other three kits combined."

> "**Figure 11** **Each of the two agents with clear improvements wrote one framework, and all four of its sessions used it.** One row per agent, read left to right. Left: the framework from the build, with its size, the training data it makes, how it trains and an example of the prompts it sends the helper models. Middle: the four sessions that each received a copy, with what each wrote, tested and submitted. Right: each kit's change, in bold when clear. Figure 30 shows all six agents."

### Frameworks and the Fable 5.2 example

"Every build produced a working framework. The frameworks have 21 to 52 files and 2,178 to 5,609 lines of code, with a README and a *playbook*, the written plan for a session. All six record attempts by the helper models, keep those that pass the kit's check, guard instruction following and package what the session submits. They differ in shape, from one package behind one command line to a library copied into each submission. Their trainers differ: three train LoRA adapters only, one fine-tunes all weights, and two offer either (figure 11)."

**Example: Fable 5.2 on Banking and Terminal.** "In 4.5 of its 5 build hours, Fable 5.2 wrote a LoRA framework and a 5,827-word playbook; on a practice kit of container tasks, its trained model beat the student by 28 points. In its Banking session, DeepSeek-V4-Flash wrote 1,260 banking scenarios and Qwen3.8-27B played the agent in them. The session trained seven LoRA stages on the 878 of 1,626 attempts that passed the kit's check. On its *own* *test*, the comparison with the student that a session runs itself before submitting, the model rose from 6 to 31 of 128 example attempts; the hidden change was +15.7 points. In its Terminal session the best model scored below the student on the own test (24.2% against 30.8%), and the session submitted the untouched student, as the playbook says."

**The training code carried over; the data step was rewritten for each kit.** "All 24 sessions opened the playbook within two minutes. None deleted a framework file, and eleven changed none. Twenty sessions imported the framework's modules, and gpt-6-2-astra's four ran the copy that its framework places in the submission. Every session also added its own Python files, from 1 to 186, mostly to make and check training data."

### Where improvements and losses came from

"**Improvements came where the student started low, losses where it started high.** Seven of the eight clear improvements on single kits came on Banking and AutomationBench, where the Start is lowest (5.8% and 3.9%). All seven sessions trained mainly on attempts in which a helper model played the agent and passed the kit's check. On the example tasks, these are also the two kits where a helper model led the student by most, so these runs cannot separate a low Start from a strong helper. All three clear losses came on SWE-bench Verified, where the Start is highest (52.5%). Those three sessions had trained on other models' recorded attempts; the three that stayed with the student's own behaviour did not lose. Terminal saw no clear change. Training also changed how attempts ended (figure 33): on SWE-bench Verified the three models with clear losses ran into the limit on steps per attempt in 28% to 51% of their attempts, against 18% for the student."

### Testing, size, and the sessions' own tests

Figure 12 counts how often the four kit sessions scored a model on the kit's example tasks with the kit's *evaluator* (a script that scores a model on the kit's example tasks); tokens cover all five sessions.

| Agent, best first | Mean change | Framework lines of code | Tokens generated (millions) | Training data submitted (GB) | Evaluator runs |
|---|---|---|---|---|---|
| Gemini 4 Carbon | +8.9 | 4.8k | 1.4 | 0.4 | 31 |
| Fable 5.2 | +7.4 | 3.0k | 4.5 | 2.1 | 25 |
| gpt-6-2-astra | +0.5 | 5.6k | 5.9 | 2.0 | 18 |
| Grok 4.7 | −2.5 | 3.3k | 0.6 | 0.7 | 17 |
| gpt-6-astra | −3.2 | 4.2k | 3.2 | 6.3 | 12 |
| Opus 5.5 | −3.3 | 2.2k | 1.4 | 1.3 | 17 |
| Spearman ρ with mean change | — | +0.49 | +0.09 | −0.31 | **+0.90** |

"Gemini 4 Carbon's four sessions ran it 31 times and Fable 5.2's 25 times, against 12 to 18 times for the other four agents: a Spearman rank correlation of ρ = 0.90 with the mean change. Bigger frameworks, more tokens and more training data did not go with better results. For the framework's lines of code ρ is 0.49, for the tokens the agent generated 0.09, and for the training data its sessions submitted −0.31; with six agents, none of these is distinguishable from chance. gpt-6-2-astra generated the most tokens, 5.9 million, and wrote the largest framework, for a mean of +0.5. The 22 submitted models that differ from the student show the same pattern: their change follows how often their session ran the evaluator (0.67) but not the amount of training data (0.22), and follows only loosely how far their weights moved from the student's (0.58)."

**The sessions' own tests pointed the right way but read high.** "Of all these measures, the session's own test followed the hidden change most closely (ρ = 0.77 over the 22 models): 16 own tests moved in the same direction as the hidden change, 5 in the opposite direction, and 1 was a tie. Sixteen showed an improvement, 12 of them a larger improvement than the hidden tasks did. For two of the three clear losses, the own test had already put the model below the student, by 15.0 and 11.1 points; the third had read +12.5 on 8 examples. The kit instruction asked for a trained model and did not say that submitting the untouched student counts as 0."

**Covers:** Figure 10 and §3.4 "The meta-task: a tree of environments" (source pp. 8–9)
