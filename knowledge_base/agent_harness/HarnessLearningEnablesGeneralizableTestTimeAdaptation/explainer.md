> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Harness Learning Enables Generalizable Test-Time Adaptation — In Plain Language
## What is this about?
Think of an AI agent as two parts: the language model itself, and the
program wrapped around it that decides when to call the model,
which tools it can use, and what information flows where.
This paper calls that wrapper the harness.
A good harness for one task can be a bad harness for another:
a math puzzle wants retries and code execution, while a
multi-step question wants repeated search and careful evidence handling.
This work asks: can we teach a model to fix the harness automatically,
using only the results of trying it out?
The answer it proposes is harness learning. A second model, called the
proposer, reads three things — a task description, the current harness code,
and an execution report saying what worked and what failed — and then
writes a code edit to improve the harness.
The clever twist is that this is treated as learning how to adapt.
During training the proposer is rewarded when its revised harness
actually scores better. At test time, on a brand-new task, both models
are frozen: no weights change. All adaptation happens by rewriting code,
round after round, guided by fresh execution feedback.
## Why does it matter?
Harness design has a huge effect on performance, but today it is mostly
hand-tuned or searched from scratch for each task.
That is slow, brittle, and does not reuse what was learned last time.
If instead a proposer learns a reusable fixing skill, one training effort
can help many future tasks, including task types it never saw before.
The paper tests exactly that kind of transfer.
On Reasoning Gym puzzles, families used for training are strictly separated
from unseen families used for testing.
After supervised fine-tuning plus reinforcement learning, mean scores on
21 unseen families rise from about 0.32 with the untrained proposer
to about 0.62 — and the small trained 4B proposer beats its 35B teacher
on average.
In question answering, a proposer trained only on HotpotQA transfers to
MuSiQue and 2WikiMultihopQA without extra training.
It also makes fewer broken proposals: failed and zero-scoring harnesses
drop sharply compared to the base proposer.
In short, it matters because it turns one-off tinkering into a skill that
travels to new problems and keeps working as the harness changes.
## How does it work?
The loop is simple to picture, even if the training behind it is involved.
First, run the current harness on a small set of development questions.
Second, bundle the outcome into an execution report: overall score,
which instances passed or failed, excerpts of failed traces, what changed
since earlier revisions, and the revision history so far.
Third, hand that report plus the task description and current code to
the proposer, which writes a revised harness.
Fourth, test the revision and keep it only if the development score improves.
Repeat for several rounds, each time with fresh feedback.
Training the proposer happens in two stages.
It starts with supervised fine-tuning on 432 teacher-written revisions
that already improved the starting harness, many of which add a code
execution loop.
Then reinforcement learning with verifiable rewards takes over: sample
groups of candidate edits, run the resulting harnesses, and reward the
edits that score higher, using a method called GRPO that compares
candidates within each group.
For puzzles the reward mixes task score with small bonuses for code that
parses, runs, and completes trials.
For QA the reward is exact-match accuracy plus a tiny bonus for a valid edit.
Evaluation is strict: development questions guide revisions, while separate
held-out questions that the proposer never sees decide the final score.
Single-step tests try 8 independent edits; multi-step tests run 5 to 10
rounds, keeping the best so far.
## Where can this be used?
Anywhere the same model needs a different game plan for different jobs.
Puzzle-style reasoning is the clearest example: maze solving, countdown,
code-like tasks, and geometry each benefit from validation, retries,
or a Python execution loop rather than a single model call.
Multi-hop question answering is another: the learned fixes keep
multi-step retrieval instead of collapsing to one guess, for instance by
keeping summaries to guide the next search while sending full passages
to the answering step, or by adding another search hop when a draft
answer is missing from the evidence.
The same pattern fits coding helpers, tool-using assistants, and
continual-learning agents that must pick up new skills without forgetting
old ones: keep the big model fixed, rewrite the small program that
organizes its calls and tools.
The paper is careful about limits, though. Fancy helper-tool designs often
fail at boring glue work like parsing the question or passing tool results
back correctly, so simple interpreter loops still win most of the time.
## Conclusions & takeaways
Teach the fixer, not just the fix: training a proposer on harness outcomes
produces an adaptation skill that works on unseen task families and
unseen QA benchmarks with no weight updates at test time.
Small can beat big with the right feedback: a trained 4B editor outperforms
a 35B teacher on average because it learned from execution results.
Fixes compound: a proposer trained only on first edits can still improve
already-edited harnesses over later rounds.
Reliability is part of the win: trained proposers produce far fewer broken
or zero-scoring harnesses.
Structure remains hard: without special prompting, helpers and composition
rarely appear, and extra bonuses or longer training sequences do not
reliably beat simple single-step training followed by repeated revision.
## Jargon decoder
| Term | Plain meaning |
|---|---|
| Harness | The program around the model that orders model calls, tool use, and information flow |
| Solver | The frozen task model that answers questions when the harness calls it |
| Proposer | The editor model that reads feedback and rewrites the harness code |
| Execution report | Scorecard of a trial run: scores, pass/fail per question, failed traces, and history |
| Supervised fine-tuning (SFT) | Warm-up training by imitating good teacher-written harness edits |
| Verifiable rewards / GRPO | Learning from automatic graders by comparing groups of candidate edits |
| Seed harness | The simple starting program, often just one model call |
| Development vs held-out sets | Practice questions the proposer can see vs hidden questions used for final scoring |
| Single-step vs multi-step revision | Trying several one-off edits vs improving the harness over repeated rounds |
| Interpreter loop | A harness pattern that lets the solver run Python code to check or compute answers |
| Structural / functional composition | Placing a helper tool in the loop vs having that helper actually help the answer |
| Oracle best-of-N | Best score among N tries when picked with hidden answers; a ceiling, not deployable |
