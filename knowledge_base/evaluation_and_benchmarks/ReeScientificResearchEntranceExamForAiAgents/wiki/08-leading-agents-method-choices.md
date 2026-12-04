> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# The Leading Agents Choose Well Among Their Own Solutions
**In one sentence:** The leading agents pick their best checkpoint in most runs with self-designed checks, and those checks are trustworthy only when they use data kept apart from fitting.
## Key points
- Agents get no score on held-out test instances (Section 3.2), so "it chooses its final solution with checks of its own design."
- The final solution scores at least as high as every earlier checkpoint in 81% of runs for Claude Opus 5.5 and 82% for GPT-6.1 Sol (Figure 7(d)).
- In the remaining runs an earlier version would have scored higher, by more than five points in 6% (Claude Opus 5.5) and 3% (GPT-6.1 Sol) of runs.
- On confluence proofs both leading agents certify 8 of 9 development systems, so development data stop separating candidates; Claude Opus 5.5 then tests on about 800 self-written/generated instances and its final prover certifies 62 of 100 held-out systems, versus 38 for GPT-6.1 Sol plus 4 over the time limit (penalized), both below the expert solution (Table 4).
- In verbal multiword expression identification, GPT-6.1 Sol's check on the full development data gives F1 0.996 (starter 0.278 on the same data), but its solution reaches only 0.288 on held-out test instances, below the starter's 0.319 — because it built its phrase list from all development answers and selected refinements on full development data.
- On the same task Claude Opus 5.5 trains on the same answers plus its own lexical knowledge but keeps a check on data it does not train on; its last check on all development instances gives F1 about 0.81 and its solution reaches 0.512 on held-out test instances.
- Case-study summary: the agents surpass expert solutions early and often still improve with more work; their best methods mostly tailor or combine existing field methods; their own validation selects the best solution in most runs and is most informative with data kept apart from fitting.
---
## Choosing the final solution without test scores
**Covers:** chunk Section — self-selection among checkpoints (Figure 7(d), Section 3.2 reference)

Because an agent receives no score on the held-out test instances (Section 3.2), "it chooses its final solution with checks of its own design." In most runs this choice is the best one available:

| Agent | Final ≥ every earlier checkpoint | Earlier version better by > 5 points |
|---|---|---|
| Claude Opus 5.5 | 81% of runs | 6% of runs |
| GPT-6.1 Sol | 82% of runs | 3% of runs |

Source figure: Figure 7(d).
## Checks on untouched data: confluence-proofs example
**Covers:** chunk Section — confirming development estimates with set-aside and self-built data (Table 4)

- "A check on data that the agent's tuning never touched shows whether a development estimate holds."
- GPT-6.1 Sol's set-aside instances confirmed its development estimate in the run above.
- On confluence proofs both leading agents certify 8 of 9 development systems, which then no longer separate their versions.
- Claude Opus 5.5 tests on instances it writes or generates itself, about 800 by its own log.

| System | Held-out certified (of 100) |
|---|---|
| Claude Opus 5.5 final prover | 62 |
| GPT-6.1 Sol final prover | 38, plus 4 over the time limit (penalized) |
| Expert solution | above both (Table 4) |
## Checks on fitted data: verbal multiword expressions example
**Covers:** chunk Section — uninformative checks built on fitting data

- "Conversely, a check gives little information when it uses the data that the method was fitted on."
- GPT-6.1 Sol checks its classifier on validation folds, but builds its phrase list from all development answers and selects last refinements on the full development data: full-development F1 0.996 vs starter 0.278 on the same data, yet held-out F1 0.288 vs starter 0.319.
- Claude Opus 5.5 trains on the same answers and adds its own lexical knowledge, but keeps a check on data it does not train on: last check on all development instances F1 about 0.81, held-out F1 0.512.
## Case-study summary (three findings)
**Covers:** chunk Section — "In summary, the case study shows three things"

1. They surpass the expert solutions early in a run and often still improve when they keep working.
2. Their best methods mostly tailor or combine the existing methods of their fields.
3. Their own validation selects their best solution in most runs, and it is most informative when it uses data kept apart from fitting.
## Limitations and conclusion tail (as present in this chunk)
**Covers:** chunk Sections 6–7 tail (pp. 13 excerpt in chunk)

- REE covers research problems whose solutions a program can score on held-out instances within a fixed time limit; physical experiments, new data collection, or human judgment of a result lie outside scope.
- Each score comes from a single run; bootstrap intervals resample tasks, describing spread over tasks, not variation between repeated runs on one task.
- Each agent runs under one budget and harness: 12 hours wall-clock at highest reasoning effort; other budgets or harnesses may give other scores.
- For most tasks the upper bound is the best value the metric can take by definition; each task has one expert solution evaluated within the task budget, whose score can differ from its original publication; method-to-prior-work tracing relies on an LLM judge.
- Conclusion restated in chunk: REE has 100 open-ended problems in five areas and 23 domains, 12-hour iterative improvement from a starter solution, scored on one scale with an expert solution under comparable conditions; the two leaders beat experts on 86% and 81% of problems (mean margins 15.2 and 13.8 points), lead in every area, pass experts within two hours on average, yet mean scores 39.6 and 38.2 of 100 leave room below the upper bound.
