> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# An Empirical Study of Agent Skills' Downstream Utility — In Plain Language

## What is this about?
This study asks a simple question: when you give an AI agent a Skill, does it actually do better?
A Skill here is a reusable instruction pack: a SKILL.md file with steps and rules, plus helpers like scripts and reference files.
The study defines downstream utility very plainly: run the same task with and without the Skill, on the same model and harness, and look at the change in pass rate.
If the pass rate goes up, the Skill helped. If it goes down, the Skill hurt.
The tests use 87 SkillsBench tasks across eight domains, with 232 benchmark-supplied Skills.
The same Skills are tried in nine model–harness setups: three models crossed with three harnesses.
The models are GPT-5.5, DeepSeek-V4-Flash, and Qwen3.5-27B. The harnesses are Codex, OpenCode, and OpenClaw.
Then the study goes further: for 23 single-Skill tasks, it compares five marketplace alternatives per task.
Those alternatives come from a filtered corpus of 37,596 real published Skills.
For 41 multi-Skill tasks, it keeps the same Skills fixed and only changes how their use is organized.
To know what really happened, the authors do not just look at scores. They read execution traces and final files.
That lets them tell what guidance the agent followed, skipped, adapted, or had to invent itself.
An LLM helps extract operations and patterns, and two authors check the evidence and work out lessons.

## Why does it matter?
Giving an agent a relevant Skill does not reliably help. Sometimes it helps a lot, sometimes nothing changes, sometimes it makes things worse.
That is risky if you reuse Skills from a marketplace based only on topic match.
The study shows the same Skills help one setup and hurt another on 32 of 87 tasks, about 36.78%.
In one example, DeepSeek with Codex solves an exam-scheduling task three times without Skills using simple search methods.
With Skills that push integer programming, it gets stuck debugging and times out all three times.
The same Skills do not slow down GPT in the same harness, because GPT switches to an allowed heuristic and saves a workable answer.
So the lesson is: a good procedure on paper can become extra work the agent cannot carry out.
Relevance ranking has a second blind spot. The top-ranked Skill often is not the most useful one.
In 16 of 69 task-and-setup groups, about 23.19%, a lower-ranked candidate beats the first choice.
A medical-unit example shows why: the top pick converts units but needs known source and target units.
It leaves out finding the units, cleaning bad rows, fixing number formats, and checking safe ranges.
A lower-ranked cleaner Skill covers those missing steps and works better.
This matters for anyone who picks, writes, or ships Skills: topic match alone is not enough.
You need to check whether the Skill covers the concrete steps the task requires, and whether your model and harness can run those steps.

## How does it work?
The method mixes controlled runs with careful reading of what the agent did.
Each task is run three times per condition in a fresh environment, then averaged per task and across tasks.
The No-Skill run gives the baseline. Skill runs add Skills plus an instruction to consult and use them.
Benchmark Skills are the Skills that come with the benchmark, given identically to every setup.
For alternatives, the study uses retrieve-then-rerank: start from the task text, exclude copies of the benchmark Skill, fetch 200 with BM25, keep the top 50 by embedding similarity on name plus description, then let Claude-opus-4.6 rank bodies to get the top five, called M1 to M5.
Each of those five is run as its own condition, so each task has seven conditions: benchmark Skill, five marketplace picks, and No-Skill.
To compare candidates fairly, tasks and Skills are broken into atomic operations: small actions on concrete objects with visible results.
Each task step gets a label against a candidate Skill: Full counts 1, Partial counts 0.5, Absent counts 0, Conflicting counts minus 1.
The average becomes a match score, and the five candidates are re-sorted by that score as MR1 to MR5.
The rerank gain is simply the pass rate of MR1 minus M1. It is 4.35 to 5.80 points across the three kept setups.
For writing guidance, the authors compare groups where candidates passed all three runs versus failed all three.
They look at Skill text, trajectories, and deliverables across five stages: Preparation, Adaptation, Implementation, Verification, and Correction.
That yields 17 authoring practices, checked by authors against evidence and counterexamples.
For multi-Skill tasks, four organizations are compared: Flat with only a general use note, Sequence with a use order, Stage Plan with stages and goals, and Dependency DAG with nodes, prerequisites, and files passed between steps.

## Where can this be used?
Anyone who maintains a Skill library can use operation support as a second filter after relevance search.
Before picking M1, check which required steps it fully covers, partly covers, misses, or conflicts with.
That check alone lifted first-choice pass rates by 4.35 points for GPT with Codex, 4.35 for DeepSeek with OpenClaw, and 5.80 for Qwen with OpenCode.
For Qwen with OpenCode it turned a loss versus No-Skill into a gain, with no new Skills and no new runs.
Skill authors can use the 17 practices as a checklist: state when the Skill does not apply, link each reference at the step that needs it, list tools and access needs, explain method choices, define data meanings, mark example values to replace, ship working scripts, spell out order and handoffs, say what must stay true if methods change, define pass checks on the final file, say what triggers rechecking, and explain diagnosis, retry limits, and protecting good checks during repair.
Teams running agents can organize multi-Skill work with stages or dependencies instead of just a list order.
Stage Plan and DAG beat Sequence in all three tested setups. DAG beat Flat by 6.50, 11.38, and 6.50 points.
The extra DAG win sits mostly in tasks with five or six Skills, where DAG beat Stage Plan by 12.12, 3.03, and 9.09 points.
A receipt-OCR example shows why: DAG saves OCR text and field files so the agent can reread, fix extraction, and rebuild the workbook, going from 0 of 3 to 3 of 3.
Harness builders can add the same ideas: flag missing steps, check prerequisites, track which guidance was used, keep intermediate files, and warn when an upstream change breaks a later check.

## Conclusions & takeaways
Utility varies by setup. Overall gains were 4.60 to 19.54 points across nine setups, but the same Skill can help one setup and hurt another.
Do not trust topic relevance alone. Lower-ranked candidates often do better because they cover more required steps.
Reranking by operation support helps within the same candidate set, without changing Skills or rerunning everything.
Writing for utility means linking runnable steps to recovery and final checks: recheck after changes and keep good acceptance rules during fixes.
Organizing the same Skills around stage goals or file dependencies beats order alone, especially when five or six Skills must cooperate.
Intermediate files are both connectors and safety nets: they move results forward and let the agent verify and revise before delivery.
These claims are bounded: only three runs per condition, reranking tuned on the same tasks, and small uneven groups for five- and six-Skill tasks.
So report the tasks and setups you tested, and retest before assuming a gain will transfer to your model, harness, or task mix.

## Jargon decoder
| Term | Plain meaning |
|---|---|
| Downstream utility | How much the pass rate changes when you add a Skill, versus doing the same task without it. |
| Model–harness configuration | A specific AI model paired with a specific agent program that manages tools, context, and steps. |
| Agent harness | The runner around the model that calls tools, reads files, and controls execution. |
| Benchmark Skill | The Skill supplied with the benchmark task, given identically to every setup for fair comparison. |
| No-Skill condition | A run with no Skill and no instruction to use one, used as the baseline. |
| Marketplace candidate (M1–M5) | The top five published Skills picked by relevance search, ranked first to fifth. |
| Atomic operation | One small task step on a concrete thing with a checkable result, used to compare needs versus support. |
| Operation-support reranking (MR1–MR5) | Re-sorting the same five candidates by how well they cover required steps, not by topic score. |
| Stage Plan | Grouping Skill use into ordered stages, each with its own goal to reach. |
| Dependency DAG | A map of Skill uses where each step lists what files it needs and what it passes onward. |
| Execution trace | The step-by-step log of what the agent read, ran, and changed during a run. |
| Acceptance criteria | The checks that say whether the final file is good enough to pass. |
