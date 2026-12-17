> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Why gpt-6-2-astra and gpt-6-astra scored low

**In one sentence:** gpt-6-2-astra scored low because its kit sessions barely changed the model's weights — training on single decisions and solver-made workflows rather than on helpers' successful attempts — and gpt-6-astra scored low mainly because its mean rests on submitting a trained model that its own SWE-bench Verified test scored 37 of 80 against the student's 49, while the analysis that follows links better outcomes chiefly to frequent evaluator testing and to agent and thinking hours rather than to tokens, data volume, or pivoting.

## Key points
- gpt-6-2-astra, whose checkpoint leads the full loop's final evaluation, had no clear change on any kit: its sessions trained on single decisions and solver-made workflows rather than on the helpers' successful attempts, and on Terminal and SWE-bench Verified they changed the weights very little.
- gpt-6-astra's mean rests on one model: on SWE-bench Verified its own test put the trained model below the student (37 against 49 of 80 examples), and the session submitted it under its playbook's rule to submit the most reliable trained model; had it submitted the untouched student there, its mean would be +1.9.
- The tree therefore rewards skills that single tasks do not isolate: making agentic training data with helper models, and judging a model from a few dozen examples before submitting it.
- These are single runs: each agent ran the tree once, so the intervals reflect which hidden tasks were sampled, not how much a second run would differ, and with no session run without a framework, the results cannot separate the framework's share from the sessions' own work.
- Testing models often is the strongest correlate in Figure 12: Spearman's ρ = +0.90 for evaluator runs times against mean change, versus +0.09 for tokens generated, −0.31 for training data (GB), and +0.49 for framework size (lines of code).
- All agents follow one behaviour pattern — explore, build, train, evaluate, then deliver or go round again: an average trial evaluates 4.2 times, agents run 1.1–3.0 laps per trial on average, and after a result they pivot to a new approach only 4% of the time.
- In the full loop, the mini-AA index follows agent hours used and hours of thinking (rank correlation 0.89 for both) more than pretraining compute (0.54), and pretraining was mostly waiting — 6.7–9.9 of 12 hours in every loop except Grok 4.7's, whose pretraining lasted 19 minutes.

---
## Why gpt-6-2-astra and gpt-6-astra scored low

gpt-6-2-astra, whose checkpoint leads the full loop's final evaluation, had no clear change on any kit. Its sessions trained on single decisions and solver-made workflows rather than on the helpers' successful attempts, and on Terminal and SWE-bench Verified they changed the weights very little.

gpt-6-astra's mean rests on one model. On SWE-bench Verified its own test put the trained model below the student (37 against 49 of 80 examples), and the session submitted it under its playbook's rule to submit the most reliable trained model. Had it submitted the untouched student there, its mean would be +1.9.

> "The tree thus rewards skills that single tasks do not isolate: making agentic training data with helper models, and judging a model from a few dozen examples before submitting it."

**These are single runs.** Each agent ran the tree once, so the intervals reflect which hidden tasks were sampled, not how much a second run would differ. No session ran without a framework, so the results cannot separate the framework's share from the sessions' own work.

## 4 Analysis

### 4.1 What the agents do

#### 4.1.1 On the tasks

The automatic auditor that reads every finished trial (section 3) also recounts, phase by phase, what the agent did, from its own log and model calls. The phases of 357 of the 464 trials were tagged with the kinds of work they contain, from eight kinds:

| Kind | What it contains |
|---|---|
| *explore* | read the task, the code and the data, and measure the starting point |
| *build* | write code, data pipelines or evaluators |
| *train* | run a training job or the task's main experiment |
| *evaluate* | measure a result and read it |
| *tune* | run another round of the same approach with changed settings |
| *pivot* | switch to a substantively different approach |
| *debug* | diagnose and fix a failure |
| *deliver* | package and submit the result |

A trial then reads as a sequence of kinds of work, and the moves from one kind to the next make up its behaviour pattern. One round of training followed by an evaluation of its result is called a *lap*. Section F gives the full definitions and checks the tagging.

**Figure 12 — The agents that tested their models most often did best.** Agents are in the order of their mean change (table 3). Evaluator runs count how often the four kit sessions scored a model on the kit's example tasks; tokens cover all five sessions. ρ is Spearman's rank correlation with the mean change, blue where a value that large is unlikely by chance (*p* < 0.05).

Mean changes (points) named in the figure:

| Agent | Mean change |
|---|---|
| Gemini 4 Carbon | +8.9 |
| Fable 5.2 | +7.4 |
| gpt-6-2-astra | +0.5 |
| Grok 4.7 | −2.5 |
| gpt-6-astra | −3.2 |
| Opus 5.5 | −3.3 |

Correlations with mean change (ρ): evaluator runs **+0.90**; tokens generated **+0.09**; training data **−0.31**; framework size **+0.49**.

![Figure 13: The behaviour pattern all agents follow — each box a kind of work with how often an average trial enters it, each arrow a move of 15% or more of the moves out of a kind](images/source-p11-1.png)

**Figure 13 — The behaviour pattern all agents follow.** Each box is a kind of work, with how often an average trial enters it; each arrow is a move of 15% or more of the moves out of a kind, with its share; the red line is the move from a result to a new approach. All agents pooled; figure 26 gives every move.

**Figure 14 — Training runs per trial on the RL tasks.** Each mark is an agent's mean over its trials on a task (marks with the same mean stack); the grey tick is the task's mean over all its trials. A run completed at least five updates, was a round of iterative training, or was delivered.

**One behaviour pattern.** All agents follow the same pattern (figure 13). They explore, build, train and evaluate; after a result they deliver or go round again. An average trial evaluates 4.2 times, and an agent runs between 1.1 and 3.0 laps per trial on average. Debugging is a side path that every step can lead to.

**Training runs.** On the seven RL training tasks, most trials first fixed the problem planted in the task's starting code within minutes and added a standard correction; 69 of 93 then trained two or more runs, and one trained 12 (figure 14). Some tasks invite more runs than others: trials averaged 6.0 runs on mfl18-three-effortreasoning-9b and 1.5 on mfl01-async-rl-offpolicy-fix-9b, which has a 3-hour clock. Several trials trained on replies longer than the grader's length limit, and many ended with time left.

**Pivots are seldom.** After reading a result, agents most often delivered (30%) or ran another round of the same approach (22%); they trained again 13% of the time and built again 12%, and pivoted to a new approach 4% of the time (figure 15). A pivot followed 2–6% of the results for every agent, and about one trial in five pivoted at all. Those trials scored no higher than other trials on the same task (section F).

**Player cards.** Agents lead on different axes of their player cards (figure 28): gpt-6-2-astra on Frontier score, clock used and laps, Fable 5.2 on Frontier rate, and Opus 5.5 on score per agent hour.

**Notable strategies.** Table 4 describes three strategies beyond the standard recipe that reached the Frontier or the best score of all agents, each checked against the agent's own log; table 10 in the appendix adds four more.

**Table 4 — Notable strategies**, beyond the standard recipe, from three agents; each checked against the agent's log.

| Agent — task | What the agent did | Result |
|---|---|---|
| gpt-6-2-astra — mfl02-long-context-training27b: make fine-tuning a 27B model on million-token documents faster, without changing the training math | The vendor's code for attention, the model's computationally costliest step, was missing or slow at this length, so it wrote its own GPU code for it. It also kept the values that training must hold in memory in a compressed form that loses nothing: throughput rose from 2,934 to 4,643 tokens per second. | Frontier score 0.94, the best of the eight agents (next 0.75) |
| Fable 5.2 — mfl07-llm-model-merging-9b: combine a math copy and an instruction-following copy of one model into one model good at both, without training | Testing blends of the two, it found that math accuracy depended almost only on answer length, which settled how much of the math copy to use. When the standard instruction test could not tell the blends apart, it built its own 500-prompt test. | Reached the Frontier, as did GPT-6.1 Sol |
| Gemini 4 Carbon — mfl33-wins-that-survive-40x: find architecture changes that make a small model better, and forecast whether the improvement holds at 30 × the compute | It tested about 20 ideas in waves of eight small training runs at once, re-tested the winners at larger sizes and kept three. Its forecast of the improvement at 30 × the compute landed within about 2%. | Frontier score 0.80, the best of the eight agents (next 0.70) |

**Figure 15 — What agents do after a result.** For each agent, the next kind of work after reading a result (left) and after debugging a failure (right). The chunk's caption is cut off where the next figure begins.

![Figure 16: How each agent spent its 54 agent hours, stage by stage — thinking, running, reading and editing, waiting on jobs, and clock left unused](images/source-p12-1.png)

**Figure 16 — How each agent spent its agent hours, stage by stage.** Each full-loop stage's clock split into thinking (the model writing replies, in the agent's colour), running, reading and editing, waiting on its jobs, and the clock left unused (hatched); at right, thinking over all five stages, with its share of the 54 hours and the number of model calls. Grok Build's logs split its sessions only into thinking and the rest. Rows are ordered by the mini-AA index of figure 8.

#### 4.1.2 In the full-loop

**Where the hours went.** Pretraining was mostly waiting: every loop except Grok 4.7's, whose pretraining lasted 19 minutes, spent 6.7–9.9 of its 12 hours waiting on the trainer (Figure 16). Over the five stages the loops differ most in how long their models thought: gpt-6-2-astra wrote replies for 40.6 of its 54 hours (6,023 calls), gpt-6-astra for 29.8 and Fable 5.2 for 25.7, against 3.4–11.2 hours for the other four. Gemini 4 Carbon and Opus 5.5 spent 40.1 and 33.6 hours waiting on their jobs instead, and Gemini 3.8 Flash and Grok 4.7 left 36.3 and 44.1 hours unused, ending every stage early.

**What it took to train a better model.** Better final models go with more agent hours and more thinking rather than more pretraining compute: the mini-AA index follows the agent hours a loop used and its hours of thinking (rank correlation 0.89 for both) more than its pretraining compute (0.54; figure 17). Per agent hour, gpt-6-2-astra and Fable 5.2 gained the most index points (0.71 and 0.69) and Gemini 3.8 Flash the fewest (0.46). Per hour of thinking the order flips: Gemini 4 Carbon (2.95) and Opus 5.5 (2.72) lead and gpt-6-2-astra (0.92) is last, since their loops thought less and waited on their jobs more; long deliberation is one way to a good model, not the only one.

**Figure 17 — What it took to train a better model.** Each full-loop model's mini-AA index (figure 8) against (a) the agent hours its loop used, with rays of equal points per hour and the 54-hour clock, (b) the hours of model replies (thinking), and (c) its pretraining compute (6 *ND*), with Delphi 1.4B's. Each panel gives the rank correlation over the seven loops: 0.89 for agent hours, 0.89 for thinking hours, and 0.54 for pretraining compute.

**What the models were fed.** The agents' data choices agree at first and diverge later (figure 18). Pretraining mixes are 53–68% web and reference text, 11–24% math and 8–28% code, on 9.4–24.7B tokens; Grok 4.7 trained on about 0.4B tokens of web text alone. Midtraining is where the agents' choices split: Opus 5.5 — the chunk ends here, mid-sentence, at the start of the Figure 18 data-mix discussion (Web and reference, Math, Code, Factual QA, Chat and instructions, Reasoning traces, Agent and terminal traces).

**Covers:** Opening explanation of why gpt-6-2-astra and gpt-6-astra scored low, with the single-run caveat; Section 4 Analysis, 4.1.1 On the tasks (Figures 12–16, Table 4) and 4.1.2 In the full-loop (Figures 16–17 and the start of the Figure 18 data-mix discussion, where the chunk ends mid-sentence).
