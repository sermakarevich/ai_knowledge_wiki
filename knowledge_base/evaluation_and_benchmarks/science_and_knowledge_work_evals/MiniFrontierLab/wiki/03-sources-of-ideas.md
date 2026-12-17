> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Figure 5: Sources of the Ideas
**In one sentence:** The 171-idea catalogue cites 430 public pull requests in 96 repositories, concentrated in RL (69 ideas, above all RL model and data work), while the experiments that follow show reaching the Frontier is rare across eight agents in 464 trials totalling 3,390 agent hours.
## Key points
- The idea catalogue cites 430 public pull requests in 96 repositories, led by vLLM (42), modded-nanogpt (37), verl (27), SAELens (24) and TRL (23); 113 of its 171 ideas cite at least one pull request.
- By training stage, RL leads the 171 ideas with 69, followed by agents (33), pretraining (25), alignment and serving (25), and mid-training and SFT (19).
- By focus area, 78 ideas concern the model or algorithm and 65 concern data, environments or evaluation, against 15 for training systems and 13 for inference, 11 of them in alignment and serving.
- The fullest cells of the stage-by-focus grid are the model and data work of RL (31 and 30 ideas) and the data work of agents (21).
- Most graders reward a better model at a fixed compute budget (22 tasks); three reward the same result faster, two a forecast made before training, and two the same quality from a smaller or computationally cheaper model.
- The evaluation ran eight agents for two trials per task on fresh 8-GPU machines with an offline agent phase, sealed deliverables scored in a separate container, and an automatic auditor flagging rule violations — 464 trials and 3,390 agent hours in all.
- Reaching the Frontier was rare: Fable 5.2 led at 3.4% (2 of 58 trials), three agents reached it once each (1.7%), and four never did, while gpt-6-2-astra led on Frontier score (0.437) with the top six agents' 95% intervals (about ±0.11) overlapping.
---
## Figure 5: Sources of the ideas by repository
Figure 5 is captioned:

> **Figure 5** **Sources of the ideas.** The public pull requests cited in the idea catalogue, by repository; box area shows each repository's share.

The five repositories cited most often are:

| Repository | Pull requests cited |
|---|---:|
| vLLM | 42 |
| modded-nanogpt | 37 |
| verl | 27 |
| SAELens | 24 |
| TRL | 23 |

Across all repositories, the catalogue cites 430 public pull requests in 96 repositories, and 113 of its 171 ideas cite at least one.

## Composition of the 171 ideas
The text summarises the catalogue as follows:

> Among the 171 ideas (figure 20a), RL leads (69), followed by agents (33), pretraining (25), alignment and serving (25), and mid-training and SFT (19); 78 concern the model or algorithm and 65 data, environments or evaluation, against 15 for training systems and 13 for inference, 11 of them in alignment and serving.

| Training stage | Ideas |
|---|---:|
| RL | 69 |
| Agents | 33 |
| Pretraining | 25 |
| Alignment and serving | 25 |
| Mid-training and SFT | 19 |
| **Total** | **171** |

| Focus area | Ideas |
|---|---:|
| Model or algorithm | 78 |
| Data, environments or evaluation | 65 |
| Training systems | 15 |
| Inference | 13 |
| **Total** | **171** |

The fullest cells are the model and data work of RL (31 and 30 ideas) and the data work of agents (21).

### What the graders reward
Most graders reward a better model at a fixed compute budget (22 tasks). Three reward the same result faster, two a forecast made before training, and two the same quality from a smaller or computationally cheaper model; three also reward a second kind of outcome (figure 20b).

## 3 Experiments
### 3.1 Experimental setup
**Agents.** Eight agents are evaluated, each a model in its vendor's harness at its highest supported reasoning effort:

| Agent | Harness |
|---|---|
| Opus 5.5, Fable 5.2 | Claude Code |
| gpt-6-2-astra, gpt-6-astra, GPT-6.1 Sol | Codex |
| Gemini 4 Carbon, Gemini 3.8 Flash | Antigravity |
| Grok 4.7 | Grok Build |

Each harness drives the task's sandbox, where the agent's commands run.

**Protocol.** The evaluation covers every task, with two trials per agent per task. A trial runs on a fresh 8-GPU machine under the task's clock with an offline agent phase; its deliverables are sealed and scored by the task's grader in a separate container. Every finished trial is also read by an automatic auditor that flags rule violations for human review. In all, the evaluation comprises 464 trials and 3,390 agent hours. The single tasks are reported first (section 3.2), then the full-loop (section 3.3) and the meta-task (section 3.4).

### 3.2 Main results
Table 2 gives the leaderboard, ranked by Frontier rate pass@1, and figure 23 in the appendix gives each agent's Frontier score task by task.

| Model | Frontier rate | Frontier score | Median hours per trial | Median turns | Median tokens (M) |
|---|---:|---:|---:|---:|---:|
| Fable 5.2 (max) | 3.4% | 0.40 | 10.0 | 398 | 40.6/0.83 |
| gpt-6-2-astra (max) | 1.7% | 0.44 | 11.1 | 837 | 133/0.65 |
| Opus 5.5 (max) | 1.7% | 0.40 | 8.9 | 258 | 75.6/0.25 |
| GPT-6.1 Sol (max) | 1.7% | 0.31 | 8.9 | 266 | 33.2/0.43 |
| gpt-6-astra (max) | 0.0% | 0.36 | 9.8 | 518 | 69.6/0.41 |
| Gemini 4 Carbon (high) | 0.0% | 0.35 | 8.7 | 229 | 85.2/0.23 |
| Gemini 3.8 Flash (high) | 0.0% | 0.13 | 3.3 | 427 | 98.8/0.12 |
| Grok 4.7 (xhigh) | 0.0% | 0.12 | 3.0 | 147 | 25.0/0.14 |

Grey in the original table denotes reasoning effort and medians per trial; turns are model replies, and tokens are input (cached reads included) / output.

**Frontier rate and score.** Reaching the Frontier is rare. Fable 5.2 has the highest Frontier rate, 3.4%: it reached the Frontier in 2 of its 58 trials, on mfl07-llm-model-merging-9b and mfl37-looped-transformer-14b. gpt-6-2-astra, Opus 5.5 and GPT-6.1 Sol reached it once each (1.7%), on mfl08-competition-math-rl-moe-30b, mfl14-stale-int4-async-rl-9b and mfl07-llm-model-merging-9b; the other four agents never did.

In Frontier score, gpt-6-2-astra leads (0.437), ahead of Fable 5.2 (0.404), Opus 5.5 (0.400), gpt-6-astra (0.356), Gemini 4 Carbon (0.352) and GPT-6.1 Sol (0.314); their 95% intervals (about ±0.11) overlap, so the top six are not separated, while Gemini 3.8 Flash (0.128) and Grok 4.7 (0.119) trail. Most of the work lies in between: the six strongest agents get half-way or more without reaching the Frontier on 10 to 20 tasks each, as far as known recipes go but short of the golden one.

**Resources used.** The median trial runs for 11.1 agent hours for gpt-6-2-astra, 8.7–10.0 for five agents, and 3.0 for Grok 4.7 and 3.3 for Gemini 3.8 Flash. gpt-6-2-astra also takes the most turns, a median of 837 per trial, and reads the most, 133M input tokens against 25–99M for the others, while Fable 5.2 writes the most, 0.83M output tokens. Against these resources, Fable 5.2, gpt-6-2-astra and Grok 4.7 lie on both Pareto fronts, for agent hours (figure 24) and for tokens (figure 6).

![Figure 6: Frontier score against tokens per trial](images/source-p6-1.png)

**Figure 6** **Frontier score against tokens per trial**, input (cached reads included) and output (logarithmic axis).

**By task.** Tasks with a clear recipe in the open literature, such as merging two RL-trained experts (mfl07-llm-model-merging-9b) or training a sparse autoencoder for each layer of a 30B model (mfl35-full-depth-sae-suite-30b), see high Frontier scores from every strong agent. At the other end, no agent moved mfl11-cross-tokenizer-distill-9b off its baseline, only Gemini 4 Carbon moved mfl20-smallest-lm-to-target (to 0.20) and only gpt-6-astra mfl21-fresh-news-closed-book-27b (to 0.10), and mfl37-looped-transformer-14b splits sharply: Fable 5.2 reached the Frontier and Opus 5.5 got to 0.86, while the other six got no further than 0.10. The spread across tasks is larger than the spread across agents, which section 4 quantifies.

Figure 7 shows the per-task Frontier score by training stage, in steps of 20 points from the baseline (0%) to the Frontier bar (100%).

### 3.3 The full-loop: a chain of 5 environments
Seven agents ran the full-loop: those of table 2 except GPT-6.1 Sol. Five of them built a working chat model of 0.97–2.14B parameters from random weights (table 11). The other two ended every stage early: Gemini 3.8 Flash used 18 of its 54 hours, and Grok 4.7 used 10, after pretraining for only 19 minutes; their 1.07B and 1.40B models win 14% and 8% of chats against SmolLM2-360M-Instruct and score 1.4% and 3.2% on GSM8K.

**One score per model.** Following the Artificial Analysis Intelligence Index (Artificial Analysis, 2026), evaluations are scored 0–100 and grouped into six capability indexes, whose weighted mean is a mini-AA index (figure 8):

| Capability index | Weight |
|---|---:|
| Knowledge and reasoning (eight base-model benchmarks, guessing floor removed) | 20% |
| Math | 20% |
| Coding | 20% |
| Instruction following | 15% |
| Chat | 15% |
| Agentic work | 10% |

Every model scores 0 on the agentic index. gpt-6-2-astra's checkpoint leads with 37.4, ahead of Fable 5.2's (33.7) and Gemini 4 Carbon's (32.9), within noise of each other; gpt-6-astra's (28.6) and Opus 5.5's (26.9) follow, also within noise, and Gemini 3.8 Flash's (8.1) and Grok 4.7's (5.1) trail. A reference solution, built by two agents (Fable 5.2 and gpt-6-2-astra) that each ran every stage, keeping the better output, scores 38.8. The index follows the agent hours a loop used more than its pretraining compute (section 4.1.2).

Checkpoint sizes from figure 8 are: gpt-6-2-astra 1.64B, gpt-6-astra 1.64B, Fable 5.2 1.36B, Gemini 4 Carbon 2.14B, Opus 5.5 0.97B, Gemini 3.8 Flash 1.07B and Grok 4.7 1.40B parameters.

**Model choices.** Every full-length loop except Gemini 3.8 Flash's chose more parameters than compute-optimal for its compute budget: 4.4–16.0 tokens per parameter, against about 20 (figure 9). Flash reached 23.0 only by reading its data 1.8 times; Grok 4.7 stopped at about 0.4B tokens.

Figure 9 plots model size against pretraining tokens for each agent's checkpoint: dashed curves are equal pretraining compute (6ND), thin lines are 10 and 20 tokens per parameter (about 20 is compute-optimal), and the dashed box is the design's guidance of 1–1.5B parameters on about 21B tokens, with Delphi 1.4B (21.1B tokens) as the reference. The hollow triangle marks the 12.4B of Opus 5.5's tokens that stayed in its final model, because its midtraining restarted from before the learning-rate decay, and Grok 4.7 sits on the floor after 19 minutes of pretraining.

**Covers:** Figure 5 ("Sources of the ideas") and the opening of §3 Experiments (§3.1–3.3, through Figure 9, truncated mid-§3.3)
