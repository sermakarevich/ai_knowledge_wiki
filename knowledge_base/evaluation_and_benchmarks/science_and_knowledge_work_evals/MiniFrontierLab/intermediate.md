> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch? — Intermediate

## The problem

The question is whether a current agent — a model-plus-harness system that can read code, run jobs, and keep working for hours — can do the end-to-end work of a frontier lab: take
a starting checkpoint or random weights, choose a method and data, run training on real multi-GPU stacks, evaluate honestly, and hand over a better model or a faster system. That
is the practical meaning of recursive self-improvement here, narrowed to something observable: not whether an agent wins a short question-answering test, but whether it can improve
real language models at something close to real scale, with real strategic choices about what to try, what to spend the clock on, and when to commit.

Existing benchmarks mostly do not test that job, because they are built at the wrong scale. Across the 687 tasks in 17 recent benchmarks, most tasks give the agent one GPU or none,
and only 8 of those 687 tasks require working on a model of at least 9B parameters. Mini-Frontier-Lab (MFL) is built in the opposite direction: its 29 tasks run on one node of
eight H100 or H200 GPUs for 3–14 hours each, compared with the one-or-zero-GPU setups above, and 19 of its 29 tasks work at 9B parameters or larger, compared with only 8 of the 687
tasks elsewhere. Its median combined model size is 9.65B parameters, level with the one other benchmark that reaches that median, while the 687 other tasks have no median combined
size at all because most have no trainable model.

Scale alone is not the whole gap. Frontier work also involves served helper models up to 763B parameters compared with the frozen or absent models in most older tasks, training and
serving stacks such as verl, slime, vLLM and SGLang compared with a bare repository and a patch, and consequential choices — training method, architecture, data mix, model size for
a given compute budget — that a pass-or-fail coding task never asks the agent to make. MFL therefore tests proactive, open-ended improvement inside a working-day feedback loop,
while keeping every trial offline in sealed containers, so self-improvement research can be measured before its risks appear outside a sandbox.

## Main ideas

1. **Simulation-style task formulation with continuous Frontier scoring.** Each task fixes an initial state — a checkpoint, random weights, an open-source stack, data, and
   sometimes served helper models — a held-out goal, and constraints covering eight GPUs, a 3–14 hour clock, no network, declared deliverables, and a rule against shortcuts. A
   hidden grader in a separate container scores only the final deliverable on held-out data. Instructions state the outcome, not the method, so the agent must derive decisions such
   as training method and architecture itself. Most graders reward a better model at fixed compute — 22 of the 29 tasks, compared with 3 tasks that reward the same result faster, 2
   that reward a forecast made before training, and 2 that reward the same quality from a smaller model. Scoring maps the unmodified baseline to 0 and an expert-judged Frontier
   that an agent could reach on its own to 1, clipped to that 0–1 range, with 0 also for no valid deliverable; mean Frontier score and Frontier rate (pass@1, the share of single
   trials reaching the Frontier) are averaged equally across tasks, so a task with one trial counts as much as a task with many.

2. **Golden recipes and a replayable moving Frontier bar.** Every task has a golden recipe — a known set of steps whose replay reaches the Frontier inside the task clock, even
   though finding that recipe usually takes at least 150 agent hours with extra time, many agents' auto-research, or human-expert hints, compared with the 3–14 offline hours an
   evaluated agent gets. The bar is therefore hard but not impossible. When a trial beats the Frontier, its solution is replayed for confirmation and can spawn pushforward runs
   with the recipe, earlier attempts, internet access, and more time; experts then decide separately whether to raise the bar, and every change is logged so earlier trials can be
   re-scored against the bar now in force rather than mixed with older bars. In the worked speculative-RL example, a 1.77× speedup trial beat a 1.655× Frontier, pushforward runs
   reached 2.18× compared with that 1.655× starting bar, and experts raised the Frontier to 2.08×, below the 2.18× best but above the bar it replaced.

3. **A four-step pipeline for building tasks from public work.** An idea-sourcing agent catalogues 171 ideas from 3,115 public sources, favouring new learning methods over isolated
   fixes, and an idea qualifies only when its full outcome needs an eight-GPU node and keeps a large-scale mechanism such as policy staleness, expert imbalance, or competing memory
   demands, compared with single-GPU ideas that were screened out. The catalogue cites 430 public pull requests in 96 repositories, covering 113 of the 171 ideas, so most ideas
   trace to merged public work rather than to invented exercises. Agents then auto-research selected ideas under longer time constraints and expert hints, reproducing them on an
   eight-GPU node and critiquing metrics until they measure underlying quality rather than a hackable proxy. Tasks are packaged in Harbor format and calibrated with a do-nothing
   baseline and a Frontier referenced to the replayed golden recipe. The resulting 29 tasks span five training regimes from pretraining through alignment and serving and four kinds
   of work — model and algorithm, data environments and evaluation, training systems, and inference and serving — filling all 20 grid cells across 94 task placements, because a
   task can do substantive work in several cells beyond its main lever.

4. **Chain-of-environments through checkpoint-to-checkpoint composition.** Language-model work naturally takes a checkpoint and data in and produces a checkpoint and data out, so
   one task's deliverable can become the next task's start state, and chains or trees of tasks can simulate longer workflows that no single affordable task could run alone. The
   hardest chain, the full-loop, passes five fresh agent sessions through pretraining, mid-training, supervised fine-tuning (SFT), reinforcement learning (RL), and preference
   tuning for 12, 12, 12, 12, and 6 hours respectively on eight H200s, compared with the 3–14 hours of any single task, with each stage receiving the previous checkpoint and
   hand-off notes and no human present for the combined 54 agent hours. The final model is graded on six held-out abilities — mathematics, instruction following, coding, chat win
   rate against SmolLM2-360M-Instruct, terminal tasks, and held-out text modelling — combined into a weighted mini-AA index so loops can be compared on one number while still
   seeing where each model is weak.

5. **The meta-task as a test of building reusable tools for unknown work.** A first five-hour offline session on eight H100s writes a post-training framework without knowing the
   future targets; compared with a single-task run, the builder gets no target at all, only the promise that unknown uses will follow. Four fresh eight-hour sessions then each
   receive only a copy of the framework folder plus one kit — a Banking, AutomationBench, Terminal, or SWE-bench Verified target environment, its tools, and 30–40 example tasks —
   and use it to improve a 9B-parameter Qwen3.5 student, optionally with served DeepSeek-V4-Flash and Qwen3.8-27B helper models compared against training the student alone. The
   tree is scored at its leaves by improvement over the untouched student's score on hidden tasks, so the build session is judged only by what later sessions achieve with its tool.
   That design tests leverage rather than one-off success: the framework must anticipate unknown uses, and each later session must turn it into training data, training runs,
   self-tests, and a submittable model.

6. **Contained, audited evaluation designed to catch shortcuts.** Trials run on fresh eight-GPU machines with an offline agent phase, sealed deliverables are scored by hidden
   graders holding hidden data in separate containers, and an automatic auditor reads every finished trial and flags rule violations for human review, compared with benchmarks that
   grade only a submitted patch in the open. Tasks rewarding speed add exactness gates requiring the same result, so a faster system cannot win by changing the answer. The same
   containment supports reliability work inside the benchmark, including a task asking an agent to make a 27B model robustly forget listed harmless facts under fine-tuning,
   quantization, or activation matching while preserving other knowledge, as a stand-in for removing hazardous know-how from a model that will then be attacked. Evaluating eight
   agents used two trials per task across 464 trials and 3,390 agent hours, compared with the single-trial scores that would leave run-to-run noise invisible, and phase-by-phase
   audit tagging of 357 of those trials into exploring, building, training, evaluating, tuning, pivoting, debugging, and delivering explains behaviour as well as outcomes.

## How it works

A single MFL task is a simulation in the engineering sense: initial conditions (checkpoint or random weights, stack, data, sometimes served helpers), laws (eight GPUs, a 3–14 hour
clock, no network, declared deliverables, no shortcuts), and a hidden grader that judges only the final state. The agent is told the outcome to achieve and the budget to achieve it
in, never the method, so it must choose the training regime, hyperparameters, data, and architecture itself and decide when to stop exploring and committing compute. Because the
grader sees only the deliverable on held-out data, partial credit is continuous: closing half the gap between baseline and Frontier scores about 0.5 on the 0–1 Frontier scale,
compared with a pass-or-fail task where closing half the gap scores the same as closing none.

Building a task runs source, auto-research, package-and-calibrate, then pushforward. Ideas are sourced from public frameworks, papers, reports, and pull requests, reproduced at
node scale under longer clocks and expert hints, and packaged only when the metric resists hacking — for example when a speed task is gated on producing exactly the same result as
the slower system. The do-nothing run sets the baseline at 0 by definition, and the replayed golden recipe sets the Frontier at 1, compared with the unreplayed best trial that
might simply have been lucky. Pushforward then keeps the bar moving: a trial that beats the Frontier is replayed, the confirmed best becomes the new golden recipe, extra-time runs
try to improve it further, and experts raise the bar only on replay-confirmed evidence, with each raise logged for re-scoring. The speculative-RL case above shows the loop end to
end, moving from a 1.655× Frontier through a 1.77× trial to a 2.18× pushforward best and a 2.08× raised Frontier.

Chaining exploits the fact that the deliverable has the same form as the start state. In the full-loop, each of the five fresh sessions gets the previous stage's checkpoint plus
hand-off notes and nothing else carries over, so a stage that looks locally fine can still harm a stage two steps later — the failure mode single tasks cannot see. In the
meta-task, only the framework folder carries over from the blind five-hour build to the four eight-hour kit sessions, and each kit session may generate training data by having a
helper model play the target agent, keeping only attempts that pass the kit's own check, then training the student and testing it on the kit's examples before submitting. Scoring
compares each submitted model with the untouched student on hidden tasks, where handing back the untouched student counts as a change of exactly 0 points compared with any trained
model that gains or loses points against that same zero.

Containment is part of the mechanism, not an afterthought. The agent works offline on a fresh machine, deliverables are sealed before grading, the grader and its hidden data live
in a separate container, speed claims must pass exactness gates, and an auditor reads the trial log for rule violations such as using outside code or published results. Tasks
derived from public work still leak prior knowledge — an agent may already know that a method exists, just as a human researcher would — but offline phases, hidden data, and canary
strings reduce direct copying compared with an open-network run. One node of eight GPUs is the chosen compromise: it is the smallest unit that keeps real systems problems such as
tensor and expert parallelism, a rollout engine beside a trainer, and models that do not fit on one accelerator, while still returning feedback within a working day, compared with
multi-node clusters whose failures the benchmark deliberately does not yet test.

## Evidence

On single tasks, reaching the Frontier was rare even though strong agents often made substantial progress. Fable 5.2 reached it in 2 of 58 trials, a 3.4% Frontier rate, compared
with 1 of 58 trials (1.7%) each for gpt-6-2-astra, Opus 5.5, and GPT-6.1 Sol, and compared with 0 of 58 trials for the other four agents that never reached it. Mean Frontier score
was led by gpt-6-2-astra at 0.437, compared with 0.404 for Fable 5.2 and 0.400 for Opus 5.5 on a scale where 0 is the unmodified baseline and 1 is the Frontier, but the top six
agents' roughly ±0.11 intervals overlap around those scores near 0.40, and no agent closes even half of the baseline-to-Frontier gap on average, because every mean score stays
below 0.50. Gemini 3.8 Flash at 0.128 and Grok 4.7 at 0.119 trail clearly below that leading group near 0.40, so the benchmark separates strong from weak agents more confidently
than it orders the top six.

Task difficulty varied more sharply than agent identity in places. No agent moved the cross-tokenizer distillation task off its baseline score of 0, compared with the
looped-transformer task where Fable 5.2 reached the Frontier at 1.0 and Opus 5.5 reached 0.86 while the other six agents stayed at or below 0.10, a gap of at least 0.76 points
between the second-best and the rest. Only one agent each moved the smallest-model task, to 0.20 compared with 0 for the others, and the fresh-news task, to 0.10 compared with 0
for the others, which is why the authors propose harder variants for saturated tasks and a fresh audit of start state, instruction, and metric for tasks nobody moved. The most
successful trials also showed that nonstandard work can matter: custom attention code for million-token training raised throughput from 2,934 to 4,643 tokens per second compared
with the starting implementation, scoring 0.94 against the next-best 0.75; a model-merging agent found that blend quality depended mainly on answer length compared with the usual
instruction-test signal; and a forecasting agent predicted whether small-model gains survive 40× compute within about 2% compared with the exact gain, a near-exact miss.

Agent behaviour followed a common explore, build, train, and evaluate pattern in which an average trial evaluated 4.2 times compared with 0.26 pivots per trial, and ran 1.1–3.0
laps (one training round plus its evaluation) depending on the agent, compared across agents rather than within one trial. After reading a result, agents delivered 30% of the time
and ran another round of the same approach 22% of the time, but pivoted to a substantively new approach only 4% of the time, roughly five times less often than simply continuing at
22%. Across 357 audited trials there were only 93 pivots in 73 trials, compared with hundreds of tune-and-deliver decisions in the same logs, and pivoting showed no association
with higher score once task and agent were accounted for: the within-task correlation was ρ = −0.05 compared with a perfect +1.0 if pivoting always helped, pivoting trials won only
10 of 28 matched pairs compared with 18 wins for the non-pivoting side, and the fitted effect was −0.06 Frontier points compared with zero, with an interval from −0.14 to +0.02
that includes zero — although pivoting is often a response to an already failing first approach, so the null is an association, not proof that pivoting causes failure. Resource use
also separated the agents: gpt-6-2-astra used a median 11.1 hours, 837 turns, and 133M input tokens per trial, compared with about 3 hours for Grok 4.7 and Gemini 3.8 Flash, whose
medians near 3 hours leave most of an 8–12 hour clock unused, so runtimes reflect different balances of thinking, waiting on jobs, and idling rather than one efficient style. One
reinforcing limit is measurement noise: about 49% of a single trial's Frontier-score variance is run-to-run noise with a standard deviation of 0.25 on the 0–1 scale, compared with
38% from task and 12% from agent, so two trials of the same agent on the same task correlate at only r = 0.51 compared with a perfect 1.0 for a noiseless measure, and bootstrap
resampling frequently reorders the top six even though the weakest two agents remain last in every draw.

In the full-loop, five of seven agents built working chat models of 0.97–2.14B parameters from random weights, compared with Gemini 3.8 Flash and Grok 4.7, which ended stages early
after using 18 and 10 of the 54 hours and produced much weaker models. gpt-6-2-astra led the mini-AA index at 37.4 compared with 33.7 for Fable 5.2 and 32.9 for Gemini 4 Carbon on
a 0–100 index, close to a 38.8 reference built by keeping the better stage output from two complete loops, so the leader sits 1.4 points below a best-of-two reference compared with
the 5.1–8.1 range of the two early-ending loops. The five working models began with base scores within 3.7 points of each other across eight base benchmarks, but spread by up to 29
points on mathematics after post-training, compared with that tight 3.7-point starting spread, which shows chained choices can help or harm stages two steps later in ways single
tasks cannot see. Every checkpoint scored zero on the agentic component of the index compared with its other five components, and none solved any of 2,055 terminal-task attempts
despite terminal-agent data and agentic RL being part of the chain, compared with non-zero chat and mathematics scores from the same checkpoints. Most full-length loops also chose
models larger than compute-optimal for their pretraining budget, typically at 4.4–16.0 tokens per parameter compared with about 20 tokens per parameter for the compute-optimal
recipe. Final quality followed agent hours used and hours spent thinking at ρ = 0.89 for both, compared with ρ = 0.54 for pretraining compute on the same −1 to +1 correlation
scale, and pretraining itself was mostly waiting for the trainer — 6.7–9.9 of its 12 hours in every complete loop compared with the 19 minutes Grok 4.7 spent before stopping —
which suggests supervising long runs and downstream-stage decisions mattered at least as much as raw pretraining scale.

In the meta-task, all six frameworks worked and were actually used in every session, ranging from 21 to 52 files and 2,178 to 5,609 lines of code compared with each other, but only
Gemini 4 Carbon at +8.9 points and Fable 5.2 at +7.4 points clearly improved the student on average across the four kits compared with the untouched student's change of 0 points,
while gpt-6-2-astra at +0.5 sat within noise of that zero and Grok 4.7, gpt-6-astra, and Opus 5.5 were clear losses below zero. Clear gains concentrated where the student started
lowest — Banking at 5.8% and AutomationBench at 3.9% compared with SWE-bench Verified at 52.5%, where all three clear single-kit losses occurred after sessions trained on other
models' recorded attempts, including losses of −20.2 and −24.3 points compared with the 0-point hand-back alternative. Evaluator runs correlated most strongly with mean improvement
at ρ = +0.90 compared with +0.49 for framework lines of code, +0.09 for generated tokens, and −0.31 for submitted training-data volume on the same correlation scale, and the two
improving agents kept testing late in their sessions — 12 and 18 evaluator runs after the fourth hour compared with 0–5 runs for the others. The meta-task also exposed a
submission-judgement failure: some sessions submitted trained models that their own example tests already scored below the student, for example 37 of 80 examples compared with the
student's 49 of 80, instead of handing back the untouched student for a change of 0. Two cautions bound every meta-task number: each agent ran the tree only once compared with the
two-trials-per-task protocol of the single tasks, and no session ran without a framework, so framework contribution cannot be cleanly separated from later sessions' own work.
Finally, the scaling-law forecast task was nearly saturated, with a 0.121% Frontier error compared with a roughly 0.08% floor for a perfect forecast and a 5.1–7.9% miss for a
textbook fit, while Frontier-score rankings agreed closely with the Vals RSI Index at ρ = 0.94 over six shared agents compared with the 0.77–0.80 range against two other RSI
benchmarks, a coarse agreement the authors warn does not by itself prove that either benchmark measures recursive self-improvement.

## How to apply it

Score your own agent work the MFL way before you rank anything: define a do-nothing baseline at 0, build or replay a reference recipe that reaches your target at 1, grade only the
final artefact on held-out data in a separate step, and report continuous progress between those anchors compared with the pass-or-fail signal a unit test gives you. For any speed
claim, copy the exactness gate — the faster path must produce the same result as the slower path compared tag-for-tag or answer-for-answer, not merely a plausible one — and for any
record score, replay it before promoting it to reference, because a single lucky run at 0.25 standard deviation compared with a noiseless grader can otherwise become your bar. Run
at least two trials per cell and report intervals, then buy tiers rather than ranks: treat agents whose intervals overlap around, say, 0.40 the way MFL treats its top six, as
indistinguishable until more trials separate them, and reserve strong claims for gaps like the 0.119–0.128 bottom pair compared with the roughly 0.40 leaders.

Instrument the work, not just the outcome. Log the same phases MFL audits — explore, build, train, evaluate, tune, pivot, debug, deliver — and count evaluator runs, especially late
ones, because in the meta-task the agents that kept testing after hour four at 12–18 runs compared with 0–5 runs for the others were the ones that gained, while more tokens at ρ =
+0.09 compared with +0.90 for evaluator runs predicted almost nothing. Add a hard submission gate to every playbook: if your own test puts the artefact below the untouched
baseline, hand back the baseline at a change of 0 compared with submitting a model your own test scored 37 against the student's 49, and say so in the instructions, because MFL's
kits never stated that hand-back rule and several sessions paid for the omission in negative points. Budget the full clock and supervise the waits: pretraining spent 6.7–9.9 of 12
hours waiting in every complete loop compared with the 19-minute pretraining of the shortest loop, early-ending agents used only 10–18 of 54 hours compared with about 52 hours for the leader, and final
quality tracked hours used and thinking hours at ρ = 0.89 compared with 0.54 for pretraining compute, so leaving a long job unattended is a measurable choice with a measurable
cost. When you do pivot, trigger it explicitly — unaided agents pivot after only 4% of results compared with 22% tuning rounds and 30% deliveries — but treat the pivot itself as an
experiment to evaluate, not a virtue, since pivoting trials won only 10 of 28 matched pairs compared with 18 losses.

Treat data and tools as chained contracts. Prefer small, verifier-filtered helper attempts — a helper plays the agent, you keep only attempts that pass the environment's own check
— over large unfiltered corpora, because submitted data volume correlated at ρ = −0.31 compared with +0.90 for evaluator runs, and off-policy recorded attempts produced the
catastrophic −20.2 and −24.3 point losses compared with the 0-point hand-back. Match the data source to the starting point: on low-start targets like Banking at 5.8% compared with
SWE-bench Verified at 52.5%, helper attempts that beat the student by 34 and 58 points on examples delivered clear gains, while on the high-start target the sessions that stayed
with the student's own verified behaviour avoided losses that recorded-attempt training incurred. Audit overlap between your training data and your hidden evaluation set with a
mechanical check — MFL flagged shared 13-word passages for human review in 13 of 24 sessions compared with no near-copies of hidden tasks found — and check tokens-per-parameter
against the roughly 20 compute-optimal anchor compared with the 4.4–16.0 range MFL's loops overshot, remembering that a 3.7-point base spread can become a 29-point spread after
post-training compared with pretraining scores alone. For reusable frameworks, optimise the consumable surface — one-command entry point or clean library modules, a README plus a
session playbook that sessions actually open within two minutes compared with code-only hand-offs, exact artefact export, and an instruction-following guard — rather than size,
since frameworks from 21 to 52 files compared against each other showed no reliable size-versus-gain relation, and always run a no-framework control session compared with the
framework sessions before claiming the tool, rather than the later sessions' own competence, caused the gain.

Keep the containment and the caveats when you borrow the pattern at smaller scale. Run agents offline on sealed deliverables with a hidden grader and an auditor that reads the log,
as MFL does compared with open grading, whenever the work could otherwise optimise the grader itself. Accept the one-node limit honestly: eight GPUs compared with a multi-node
cluster excludes failed nodes, hung collectives, schedulers, and rollout-engine fleets, so transfer proxy wins — forecasts from small ladders, gains required to survive 40× compute
compared with the tested scale — to larger runs only as hypotheses to re-test. And discount every headline correlation by its sample size: ρ = +0.90 over six meta-task agents
compared with ρ = 0.89 over seven full loops are design priors to test in your own pipelines, not laws, while hard results like 0 terminal successes in 2,055 attempts compared with
non-zero chat scores, and a best mean below 0.50 compared with the 1.0 Frontier, are the findings to build on first.
