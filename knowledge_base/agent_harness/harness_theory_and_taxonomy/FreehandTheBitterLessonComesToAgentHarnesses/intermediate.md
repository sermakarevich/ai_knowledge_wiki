> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Freehand: The Bitter Lesson Comes to Agent Harnesses — Intermediate

## The problem
Mainstream single-agent harnesses all share the same ReAct-style observe-reason-act loop of assembling
context, invoking the model, executing actions, and appending observations, but production implementations
have grown heavy around that loop.
The paper groups the weight along three axes: behavioral guidance that tells the model how to approach the
task, specialized action and observation interfaces that tell it which tools to use, and threshold-driven
context management that decides what it remembers.
An audit of widely used harnesses finds multi-thousand-token static prefixes on every turn, at about 15.1K
tokens for Codex versus about 0.35K tokens for Freehand, about 9.5K tokens for Gemini CLI versus about 0.35K
tokens for Freehand, about 8.5K tokens for Claude Code versus about 0.35K tokens for Freehand, and about 5.2K
tokens for OpenCode versus about 0.35K tokens for Freehand.
Default tool counts show the same pattern, with 23 entry points for Codex versus 1 tool for Freehand, 22 tools
for Claude Code versus 1 tool for Freehand, 16 tools for Gemini CLI versus 1 tool for Freehand, and 34 tools
for DeepSeek Harness versus 1 tool for Freehand.
Guidance is prescriptive and runtime-active rather than decorative, including a
Research-to-Strategy-to-Execution lifecycle for Gemini CLI versus no prescribed lifecycle for Freehand,
read-before-edit plus recurring reminders for Claude Code versus no injected reminders for Freehand, and
advisory reminders after repeated identical calls for DeepSeek Harness versus no repeat-call reminders for
Freehand.
Memory is append-only history plus per-output truncation and passive auto-compaction, such as
auto-summarization at 90 percent of the window for Codex versus model-decided pruning for Freehand, structured
summarization at 80 percent pressure for DeepSeek Harness versus model-decided pruning for Freehand, and
overflow summarization with tail retention for OpenCode versus model-decided pruning for Freehand.
Every such preset is a decision made before the model has seen task evidence such as error messages, test
results, or estimates of how long a job will run.
That tradeoff paid off for weaker models that could not plan over long horizons, build tools, or curate
context, but for frontier models the same preset overrides better model judgment while still charging token
and turn overhead at every step.
A fixed command timeout makes the cost concrete, where one long Terminal-Bench task that Freehand waits
through in a single self-timed call becomes 334 polling calls at more than ten times the cost under a fixed
30-second cutoff, with the same budget but a different decider.
The paper frames this as a crutch that turns into a cage: presets help while the errors they prevent outweigh
the correct adjustments they block, then hurt once models learn to use in-task evidence.

## Main ideas
1. **Decisions fixed in advance as the unit of analysis.** The paper reframes harness components not as
   helpful features but as strategy, execution, and memory decisions fixed before the task begins, and states
   the testable hypothesis that for frontier models those fixed decisions cost more in tokens, turns, and
   capability than the mistakes they prevent, so returning all three to the model improves both score and cost
   versus keeping them in the harness, while permissions, sandboxing, and total budgets stay with the host as
   boundaries on what the agent may do rather than prescriptions for how it should solve the task.
2. **A self-timed shell with time under model control.** Instead of vocabularies of wrapped file, search,
   image, GUI, and workflow tools plus extension servers, Freehand exposes a single function schema taking a
   command plus an optional timeout, executed through the system shell with a 120-second default versus a
   hardcoded 30-second cutoff in mini-swe-agent and an allowable range from 1 second to 86,400 seconds versus
   one fixed duration for every command, so the model draws on the system ecosystem, composes pipelines and
   bespoke scripts at the natural granularity of each problem, writes domain tools on demand, and waits
   synchronously for long computations instead of polling, with replying without a tool call terminating the
   loop cleanly for grading versus continuing through prescribed stages.
3. **Memory as an editable native-format file plus a meter instead of rules.** The active conversation in the
   provider native message schema is serialized after each turn to a transcript file in the session directory,
   and when the model modifies that file the harness adopts the edited array on the next turn with automatic
   revert and error feedback when malformed versus silently growing append-only history with
   threshold-triggered summarization, which makes pruning stale logs, condensing finished subtasks,
   checkpointing results, and inserting base64-encoded screenshots as native image blocks and later pruning
   them all ordinary shell actions, while a one-line status footer after every turn reports turn index, active
   context size, cumulative input with cache detail plus output tokens, cost, and elapsed minutes to tell the
   model where it stands versus telling it what to do through reminders and lifecycle rules.
4. **Simultaneous removal with levers, not minimalism alone.** The paper stresses that deleting presets
   without handing back the levers would leave the model unable to decide durations, forgetting, or cost
   tradeoffs, and distinguishes this from merely offering fewer tools by showing that bash-only mini-swe-agent
   with its fixed checklist and hardcoded 30-second timeout trails Freehand in accuracy at higher cost versus
   Freehand with self-timed waits and editable memory, that keystroke harnesses with fixed wait caps trail
   through polling versus synchronous waiting, and that stripped single-bash variants without editable memory
   or cost feedback trail through unpruned context versus horizon-selective curation, because they still
   withhold timing, memory, or resource-awareness control.

## How it works
Freehand keeps only the core observe-reason-act loop and returns strategy, execution, and working memory to
the model through three small mechanisms.
The prompt is a descriptive runtime description of roughly 200 words versus multi-thousand-word behavioral
specifications in mainstream harnesses, explaining how the loop operates, what interface and context-editing
capability are available, and what resource metrics appear in the footer, while prescribing no workflow,
coding convention, or tool preference and injecting no runtime reminders versus lifecycle prompts plus mid-run
injections.
The execution primitive is one function taking a shell command and an optional per-command timeout in seconds,
run inside the task working directory and returning combined standard output, standard error, and exit code,
with a 120-second default when omitted versus a 30-second hardcoded cutoff in mini-swe-agent and a
model-chosen duration per call versus one fixed duration, so short probes stay short and long optimizations or
simulations wait in one call.
Replying without invoking the tool ends the run cleanly and hands control to the benchmark verifier, versus
template-driven continuation or premature exit rules.
Memory lives in the environment as a mutable transcript file in the provider native format, checked after each
tool call and adopted when edited versus an append-only log the model cannot reorganize, so pruning,
condensing, checkpointing to disk, reorganizing turns, inserting cropped screenshots as native blocks, and
removing stale images are all performed with the same shell primitive used for the task itself.
After every turn the harness appends a one-line meter reporting turn number, active context tokens, cumulative
input and output tokens with cache accounting, spend in dollars, and elapsed minutes, giving position
awareness versus prescriptive rules, so the model decides whether, when, and how to curate.
Unedited prefixes preserve normal provider prompt-cache hits versus forced rebuilds, while edits trade a
partial cache rebuild against permanently lower context volume on all later turns versus carrying full history
plus repeated tool schemas on every call.
One general mechanism therefore replaces many special-purpose ones: file tools, image viewers, compactors,
memory interfaces, and GUI toolkits become scripts, pipes, conversions, and transcript edits, and the same
unchanged prompt and interface run terminal, scientific, knowledge-work, GUI, and workflow tasks with no
domain-specific tool versus per-domain tool suites and servers.

## Evidence
Across five domains and three frontier model families in eleven model-benchmark settings at high reasoning
effort with pinned versions in identical containers and official verifiers, Freehand achieves the highest
official score and the lowest per-task cost in every setting versus every evaluated baseline, with no
model-specific or domain-specific tuning versus co-designed first-party configurations.
Averaged over the ten Astra and Opus settings, Freehand scores 63.2 percent versus 58.4 percent for
first-party harnesses, versus 59.3 percent for Pi, versus 57.4 percent for DeepSeek Harness, and versus 56.8
percent for OpenCode, at 3.41 dollars per task versus 6.48 dollars for first-party harnesses, versus 4.59
dollars for Pi, versus 13.31 dollars for DeepSeek Harness, and versus 5.06 dollars for OpenCode.
Relative to co-designed first-party harnesses, the mean gain is plus 5.1 points at 45 percent lower cost,
measured as 3.89 dollars versus 7.14 dollars, with per-setting cost reductions from 30 percent to 71 percent
versus first-party baselines, and peak gains of plus 7.9 points on OSWorld Astra versus Codex, plus 7.6 points
on Terminal-Bench Carbon versus Gemini CLI, and plus 7.0 points on Terminal-Bench Opus versus Claude Code.
On OSWorld desktop tasks Freehand beats GUI-equipped stacks while spending far less, scoring 76.2 percent at
4.51 dollars versus 68.3 percent at 15.33 dollars for Codex on Astra and 80.1 percent at 2.09 dollars versus
74.9 percent at 4.47 dollars for Claude Code on Opus, at 29 to 47 percent of first-party cost and roughly half
the runtime versus GUI tool suites.
Against third-party harnesses Freehand also strictly dominates every setting in both score and cost, leading
DeepSeek Harness by plus 5.8 points on average at 74 percent lower mean cost measured as 3.41 dollars versus
13.31 dollars, including plus 11.0 points at 8.54 dollars versus 59.71 dollars on Terminal-Bench Science Astra
and plus 9.4 points at 4.51 dollars versus 20.88 dollars on OSWorld Astra, leading Pi by plus 6.0 points on
Terminal-Bench Astra at 18 percent lower cost and by plus 4.8 points on Terminal-Bench Opus at 35 percent
lower cost, and leading bash-only mini-swe-agent by plus 3.5 points at 23 percent lower cost measured as 3.34
dollars versus 4.33 dollars on Terminal-Bench Astra.
Request-level accounting traces the savings to all three returned decisions, with cumulative input tokens
falling by 44 percent to 91 percent relative to first-party harnesses, including 12.51M tokens versus 1.12M
tokens on OSWorld Astra for a 91 percent reduction, 2.70M versus 0.59M on Agents Last Exam Astra for a 78
percent reduction, and 3.32M versus 0.99M on Terminal-Bench Astra for a 70 percent reduction, driven by
eliminating the 5.2K to 15.1K token static prefix carried on every turn versus about 0.35K tokens for Freehand
for a 93 to 98 percent prefix reduction plus fewer higher-density turns without procedural overhead.
Memory behavior is horizon-selective without prompt rules, with models leaving history untouched on 97.8 to
99.8 percent of short AutomationBench tasks versus editing on 58.6 to 64.3 percent of long science
trajectories and on 77.8 to 91.7 percent of GUI tasks, and on multi-hour science work on Opus compressing
cumulative input from 21.09M tokens versus 8.92M tokens for a 58 percent reduction versus threshold-only
compaction.
Controlled ablations inside the same loop isolate the sources, where removing self-management leaves accuracy
statistically unchanged versus full Freehand while raising per-task cost by 18 percent measured as 2.43
dollars versus 2.06 dollars on Agents Last Exam and by 5 percent measured as 3.52 dollars versus 3.34 dollars
on Terminal-Bench, whereas restoring Codex prompts and tools drops accuracy by 3.8 points measured as 67.5
percent versus 63.7 percent at 67 percent higher cost measured as 2.06 dollars versus 3.44 dollars on Agents
Last Exam and by 2.5 points measured as 57.1 percent versus 54.6 percent at 52 percent higher cost measured as
3.34 dollars versus 5.07 dollars on Terminal-Bench.
Trajectory analysis shows why, with 85.1 percent of Freehand calls executing multi-stage pipelines or bespoke
scripts versus 51.5 percent for Codex on Agents Last Exam, 11.6 write-stdin polls per task for Codex versus 0
for Freehand, 38 to 199 injected reminders per task for Claude Code versus 0 for Freehand at roughly double
the turns for matched command counts, and a matched science task capping peak context 5.0 times lower at 48.7K
tokens versus 241.6K tokens while finishing in 104 turns at 9.32 dollars versus 114 turns at 25.13 dollars for
a 63 percent saving.
Case studies make the cage concrete: hundreds of screenshot-and-click turns for Codex versus scripted batches
with cropped visual checks for Freehand, a full 78-page filing loaded by one read-tool call totaling 9.09M
input tokens at 13.09 dollars for OpenCode versus converted text plus grep snippets totaling 1.16M tokens at
2.66 dollars for Freehand at matched accuracy, and 334 polling steps totaling 71.45 dollars for mini-swe-agent
versus one workload-matched wait totaling 2.47 dollars for Freehand on the same optimization task.
The advantage reverses on lower-tier models from the same families, where first-party harnesses lead by 5.7
points measured as 34.9 percent versus 29.2 percent on GPT Sol, by 6.7 points measured as 41.6 percent versus
34.9 percent on Claude Sonnet, and by 5.1 points measured as 28.9 percent versus 23.8 percent on DeepSeek
Flash, versus frontier results where Freehand leads by 2.5 to 7.6 points, with a pooled
difference-in-differences reversal of plus 11.0 points for frontier versus weaker models, supporting the
crutch-to-cage claim.
Aggregate score and cost advantages are significant at p less than 0.001 against the null of no harness
difference versus adversarially strongest baselines and survive leaving any benchmark out versus full-sample
estimates, and an independent same-machine same-API five-way lockstep rerun over 44 common tasks confirms the
ranking with Freehand fastest at 6.25 minutes and highest scoring at 69.1 percent versus 7.24 minutes for Pi,
7.18 minutes for first-party harnesses, 6.89 minutes for DeepSeek Harness, and 8.70 minutes for OpenCode, or
1.00 times versus 1.17 to 1.62 times the Freehand duration.
Normalized net runtime across the main table is also fastest on average at 31.7 minutes for Freehand versus
33.0 minutes for first-party harnesses, versus 36.5 minutes for Pi, versus 35.2 minutes for DeepSeek Harness,
and versus 32.0 minutes for OpenCode.

## How to apply it
Keep boundaries with the host while returning decisions to the model: enforce permissions, sandboxing, and
total budgets as limits on what the agent may do versus encoding how it should solve the task through
workflows, tool mandates, reminders, fixed timeouts, or append-only histories.
Give the model the levers together with the freedom by exposing a general shell with per-command timeouts
versus fixed cutoffs, an editable native-format transcript versus threshold auto-compaction, and a per-turn
meter of context, tokens, cost, and time versus procedural rules, then let it choose pacing, abstraction
granularity, waiting versus polling, and pruning versus retention per task horizon.
Avoid reintroducing the cage for frontier reasoning models: do not harden benchmark-specific verification,
deliverable constraints, conflicting workflows, or budget strategies that inflate time and degrade generality
versus task-driven progression, and retest any inherited complex-harness finding on frontier reasoning models
versus assuming results from weaker or non-thinking models transfer.
Use this agency-first pattern where the model is strong enough to exploit it, since the same presets that cost
frontier models 2.5 to 7.6 points versus Freehand still help lower-tier models by 5.1 to 6.7 points versus
Freehand, so keep detailed guidance for weaker models while removing it for frontier work.
In practice this means one unchanged runtime description across models and domains versus per-setting tuning,
scripts and conversions composed on demand versus chaining many wrapped tools, synchronous waits matched to
workloads versus background-plus-poll loops, subtask-boundary pruning and screenshot insertion with later
removal versus carrying full PDFs and stale images, and watching the meter to trade cache rebuilds against
permanently lower future context versus never editing history.
