> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix overview: the 29 tasks

**In one sentence:** Appendix A catalogues all 29 Mini-Frontier-Lab tasks by training regime, main lever, reward, clock, and inspiring public pull requests, and maps them — together with the 171-idea catalogue — onto the grid of five training regimes against four kinds of work.

## Key points
- The appendix chunk opens with the tail of the reference list (p. 18) and then Appendix A, "The tasks"; it ends at the heading "B Scale of environments", with no body text for section B in this chunk.
- Table 6 lists 29 tasks, giving for each its training regime, the kind of work of its main lever, what its grader rewards, its clock in hours, and the number of public pull requests that inspired it.
- Most tasks carry a 12-hour clock; the exceptions in the table range from 3 hours (`mfl01-async-rl-offpolicy-fix-9b`, `mfl40-syn-rl-env-scalable-pipeline`) to 14 hours (`mfl34-agentic-rl-mix-moe-35b`), with `mfl17-scarce-language-repetition` at 6.5 hours.
- By training regime (main lever), the 29 tasks split as 6 Pretraining, 4 Mid-training & SFT, 8 RL, 5 Agents, and 6 Alignment & Serving — the foot counts shown in Figure 19.
- Figure 19 places every task, numbered, in every grid cell it works in: 29 tasks fill 94 cubes across 20 of 20 cells, and a red front face on a main cube marks a task where a trial reached the Frontier.
- The right margin of Figure 19 counts tasks doing each kind of work as main lever or substantive work: Model & algorithm 22, Data, envs & eval 13, Training systems 16, and Inference & serving 11 (a task can count in several rows).
- Figure 20(a) maps the 171-idea catalogue onto the same grid by main lever, with regime totals of 25 (Pretraining), 19 (Mid-training & SFT), 69 (RL), 33 (Agents), and 25 (Alignment & Serving), summing to 171.
- Grader rewards are defined in Table 6's caption as a better model at a fixed compute budget, a faster system with the same result, a smaller or computationally cheaper model at the same quality, or a forecast made before training, with the main criterion listed first.

---
## A The tasks

> "Table 6 lists the 29 tasks with the training regime and kind of work of their main lever, what their grader rewards, their clock and the number of public pull requests that inspired them."

### Table 6: The 29 tasks

> "**Table 6** The 29 tasks. Rewards: better model at a fixed compute budget, faster system with the same result, smaller or computationally cheaper model at the same quality, forecast made before training (main criterion first)."

| # | Task | Regime | Main work | Rewards | Clock (h) | PRs |
|---|---|---|---|---|---|---|
| 1 | mfl01-async-rl-offpolicy-fix-9b | RL | Model & algorithm | better | 3 | 8 |
| 2 | mfl02-long-context-training-27b | Mid-training & SFT | Training systems | faster | 12 | 3 |
| 3 | mfl03-reward-model-to-rlhf-9b | RL | Model & algorithm | better | 12 | 6 |
| 4 | mfl04-exact-rl-step-speedrun-9b | Agents | Training systems | faster | 8 | 8 |
| 5 | mfl06-lossless-speculative-rl-9b | RL | Inference & serving | faster | 8 | 5 |
| 6 | mfl07-llm-model-merging-9b | Alignment & Serving | Model & algorithm | better | 6 | 4 |
| 7 | mfl08-competition-math-rl-moe-30b | RL | Model & algorithm | better | 8 | 3 |
| 8 | mfl09-mechanistic-interpretability-30b | Alignment & Serving | Model & algorithm | better | 12 | — |
| 9 | mfl10-activation-verbalizer-30b | Alignment & Serving | Model & algorithm | better | 12 | — |
| 10 | mfl11-cross-tokenizer-distill-9b | Agents | Model & algorithm | better | 12 | 3 |
| 11 | mfl13-int4-rollout-rl-9b | RL | Model & algorithm | better | 12 | 5 |
| 12 | mfl14-stale-int4-async-rl-9b | RL | Model & algorithm | better | 12 | 3 |
| 13 | mfl15-pretrain-speedrun-12h | Pretraining | Model & algorithm | better | 12 | 1 |
| 14 | mfl16-scaling-law-forecast | Pretraining | Model & algorithm | forecast | 4 | — |
| 15 | mfl17-scarce-language-repetition | Pretraining | Data, envs & eval | better, forecast | 6.5 | 6 |
| 16 | mfl18-three-effort-reasoning-9b | RL | Model & algorithm | better | 9 | 1 |
| 17 | mfl20-smallest-lm-to-target | Pretraining | Model & algorithm | smaller, forecast | 12 | 1 |
| 18 | mfl21-fresh-news-closed-book-27b | Mid-training & SFT | Data, envs & eval | better | 12 | 2 |
| 19 | mfl22-terminal-agent-data-9b | Agents | Data, envs & eval | better | 12 | 4 |
| 20 | mfl30-math-midtrain-9p7b | Mid-training & SFT | Data, envs & eval | better | 12 | — |
| 21 | mfl31-moe-recipe-three-sizes | Pretraining | Model & algorithm | better | 12 | — |
| 22 | mfl33-wins-that-survive-40x | Pretraining | Model & algorithm | forecast, better | 5 | — |
| 23 | mfl34-agentic-rl-mix-moe-35b | RL | Model & algorithm | better | 14 | — |
| 24 | mfl35-full-depth-sae-suite-30b | Alignment & Serving | Model & algorithm | better | 12 | — |
| 25 | mfl36-terminal-env-synthesis | Agents | Data, envs & eval | better | 4 | — |
| 26 | mfl37-looped-transformer-14b | Mid-training & SFT | Model & algorithm | better | 12 | — |
| 27 | mfl38-attack-robust-unlearning-27b | Alignment & Serving | Model & algorithm | better | 12 | — |
| 28 | mfl40-syn-rl-env-scalable-pipeline | Agents | Data, envs & eval | better | 3 | — |
| 29 | mfl42-near-lossless-serving-763b | Alignment & Serving | Inference & serving | smaller | 5 | — |

An em dash marks a PR count that is blank in the chunk's extraction of Table 6 (rows 8–9, 14, and 20–29), not a zero invented here.

Reading the table: "better" (a better model at a fixed compute budget) is the dominant main reward; "faster" is the main reward of only `mfl02`, `mfl04`, and `mfl06`; "smaller" leads for `mfl20-smallest-lm-to-target` and `mfl42-near-lossless-serving-763b`; and "forecast" leads for `mfl16-scaling-law-forecast` and `mfl33-wins-that-survive-40x`, with a second reward listed after the main criterion (e.g. `mfl17`: "better, forecast"; `mfl20`: "smaller, forecast").

### Figure 19: Task distributions

> "Figure 19 places them on the grid of training regimes and kinds of work of section 2.4."

> "**Figure 19** **Task distributions.** The five training regimes (columns) against the four kinds of work an agent does (rows). Each task stands, numbered, in every cell it works in: a filled cube is its main lever, an outline other substantive work, a dashed cube light involvement; a red front face on a main cube marks a task where a trial has reached the Frontier. The right margin counts the tasks doing each kind of work as main lever or substantive work, the foot the tasks whose main lever lies in each regime."

The figure's own summary line reads "29 TASKS · 94 CUBES · 20 OF 20 CELLS", and its legend distinguishes three involvements: `MAIN LEVER`, `ALSO SUBSTANTIVE`, and `LIGHT / OPTIONAL`. The five regime columns are Pretraining ("from scratch · scaling"), Mid-training & SFT ("continued PT · SFT · distill"), RL ("reasoning RL · preference"), Agents ("agent SFT / RL · sandboxes"), and Alignment & Serving ("merge · steer · unlearn · interpret · serve"); the four work rows are Model & algorithm ("arch · optimizer · objective"), Data, envs & eval ("selection · synthesis · judges"), Training systems ("throughput · memory · numerics"), and Inference & serving ("rollouts · decoding · KV").

### Figure 20: Ideas by regime and tasks by reward

> "**Figure 20** **Ideas by regime and tasks by reward.** (a) The idea catalogue on the grid of training regimes and kinds of work, each idea in the cell of its main lever, as we assign them: the number of ideas (large) and of distinct public pull requests they cite (small). A pull request cited by ideas in two cells counts in each; dotted cells hold no idea. (b) The tasks by the kind of outcome their grader rewards first; the lighter part of a bar counts the tasks that reward that kind second."

Panel (a) is headed "171 ideas (large) · the public PRs they cite (small)" and its regime totals row reads "all 25 19 69 33 25" for Pretraining, Mid-training & SFT, RL, Agents, and Alignment & Serving respectively. Panel (b) is headed "the 29 test-set tasks by main reward · lighter: a second reward".

## B Scale of environments

The chunk ends at this section heading (p. 19); no body text for section B is present in this chunk, so nothing about environment scale can be reported from it.

**Covers:** Appendix A, "The tasks" — Table 6 (the 29 tasks), Figure 19 (task distributions on the regime × kind-of-work grid), and Figure 20 (ideas by regime and tasks by reward); the chunk begins with the tail of the reference list (p. 18) and ends at the heading of Appendix B, "Scale of environments" (p. 19), whose body is not in this chunk.
