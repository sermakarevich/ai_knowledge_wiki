# **G Prompts for Trajectory Bottleneck Analysis**

### **G Prompts for Trajectory Bottleneck Analysis**

The trajectory analysis in Section 4.3 proceeds in three stages: independent diagnosis of the 42 lowest-scoring
runs (three per evaluated configuration), cross-report synthesis of recurring failure patterns across those 42
reports prior to human consolidation into **B1** - **B4**, and multi-judge scoring across all 47 task runs for four
representative configurations in Figure 5. This appendix provides the prompt templates used in each stage.


**G.1** **Stage 1:** **Single-Trajectory Diagnosis**


For each of the 42 selected low-scoring runs, a coordinator agent dispatched an independent review subagent
with references to the run’s task specification, baseline implementation, verifier rules, full trajectory, final
submission, and evaluation records.


**Coordinator** **prompt.** Search-Engine Bench evaluates coding agents’ ability to perform autonomous
search-system engineering. For each run below, identify any shortfall in the submitted system and assess what the
trajectory reveals about its cause.


A run is one attempt at a task with a particular model and agent harness. For each listed run, call Codex’s
spawn_agent tool to launch a separate subagent. In the tool call, provide the single-run review prompt below and
references to the available task materials, trajectory, final submission, and evaluation records for that run. Instruct the
subagent to examine those records independently and return a written report. Wait for a completed report for every
run before compiling the results.


Check each review’s reported scores against the evaluation record and its main finding against the cited evidence.
Distinguish what the coding agent observed while it could still revise its submission from what the final evaluation or
a later replay revealed. If the record shows where points were lost but leaves the cause unclear, say so.


Return the individual reviews and a table with one row per run. Give the task, model, harness, and official normalized
score. Summarize the main finding in one sentence and cite its supporting evidence.


Assigned runs and references to their records
{{assigned_runs}}


Single-run review prompt
{{single_run_review_prompt}}


**Single-run** **review** **prompt.** Search-Engine Bench evaluates coding agents’ ability to perform autonomous
search-system engineering by asking them to write or improve programs for retrieval, reranking, or model training.
Each task has its own verifier that evaluates the final submission.


Read the materials below and analyze how one agent approached one task. Where did the submission fall short?
What specific causes can you identify from the agent’s trajectory and final submission?


Task instructions {{task_instruction}}
Baseline approach and implementation {{baseline}}
Scoring rules {{verifier}}
Agent trajectory {{trajectory}}
Final submission {{submission}}
Detailed evaluation results {{evaluation}}
Final score record {{reward}}


In one short paragraph, explain what the task required and what the agent delivered. Report the submission’s raw
score and the baseline’s raw score on the same metric, state whether higher or lower is better, and give the
submission’s final normalized score. Explain in one sentence why the submission received that score. Mention details
such as runtime, call counts, or audit results only when they affected the score or help rule out a possible cause.


Which choices best explain the submission’s performance, given the available evidence? Lead with the findings that
have the strongest support and matter most to understanding the result. For each finding, start with one plain
sentence describing the practical consequence. Then explain what the agent did, whether that choice carried through
to the final submission, and what evidence supports the finding. Give references that a reader can check, such as
trajectory step numbers, filenames and line numbers in the submission, or specific entries in the evaluation results. If
you conclude that the submission performed worse than the baseline at a particular step, explain how the baseline
handled that step under the same conditions.


Keep each conclusion within the scope of the evidence. If the code shows an implementation error, explain what data
or behavior it changed. If an effect was observed only on the development set, limit the conclusion to that set. If a
problem affected the agent’s judgment about its approach, explain what the agent knew at the time and what it


41

concluded. If the evidence does not establish whether a particular problem cost the submission points in the final
evaluation, say so.


When discussing feedback, explain what the agent saw at the time, what it did next, and whether it fixed the problem
before submitting. Identify any information that became available only during the final evaluation. Clearly attribute
any statistics the analyst calculated or replays the analyst ran afterward. For any figures calculated after the run,
identify the data and describe the calculation in enough detail to reproduce it, or point to the relevant script and its
output.


**G.2** **Stage 2:** **Cross-Report Bottleneck Synthesis**


In the prompt below, {{review_directory}} denotes the directory containing the 42 single-trajectory reports
produced in Stage 1.


**Synthesis** **prompt.** Search-Engine Bench evaluates coding agents’ ability to perform autonomous search-system
engineering. The directory {{review_directory}} contains 42 completed case reports. Each report has already
analyzed one agent’s attempt at one task. Use these reports as the sole evidence for your synthesis. What recurring
bottlenecks in the agents’ approach emerge when you compare the findings across tasks?


For each proposed bottleneck, explain what the agents relied on or left undone, why that approach fell short, and what
consequence the reports document. The same explanation must hold for reports from at least two different tasks. A
shared algorithm, parameter choice, or error is a case detail until the reports establish a common limitation in how the
agents worked. Group technically different cases when the same limitation explains them. If a report leaves the
proposed limitation and a reasonable trade-off or external cause equally plausible, leave that report out of the count
for that claim. Let the evidence determine the number of bottlenecks.


Invoke subagents to check the proposed synthesis independently using the same 42 reports. Ask them to identify
reports that support or weaken each claim and groups that describe the same difficulty in different technical terms.
Revise, merge, or drop claims in light of their checks.


Write a Markdown synthesis organized by bottleneck. For each one, compare two representative reports from different
tasks. Name the tasks, models, and harnesses, and cite each report by ID and the passage or finding that supports the
comparison. List all supporting report IDs and count the distinct reports, tasks, and model–harness configurations. A
report may support more than one bottleneck when it provides evidence for each. Count it once per bottleneck. State
how many of the 42 reports support at least one bottleneck. Briefly note candidate findings confined to one task. All
counts describe this sample.


**G.3** **Stage 3:** **Multi-Judge Trajectory Scoring**


To quantify the four consolidated bottlenecks in Figure 5, three independent judges—openai/gpt-6-luna,
anthropic/claude-haiku-5.5, and kimi-k3—evaluated every run at low reasoning effort. Each trial supplied
the same structured user message below, and a bottleneck counted as present on a run when at least two of
the three judges marked it present.


**User** **message.** Each record lists every archived step in order. Long messages and tool outputs are excerpted.
The record also gives available code excerpts and verifier measurements. The coverage field records omissions.
The fields in double braces below are filled separately for each trial.


<trial_record>


Trial ID: {{trial_id}}


Public task requirements, scoring rules, and resource limits: {{requirements_with_refs}}


Record coverage and missing artifacts or step ranges: {{coverage}}


Chronological agent actions and tool results: {{events_with_refs}}


Submitted system or relevant code excerpts: {{submission_with_refs}}


Verifier diagnostics and available replays: {{outcomes_with_refs}}


</trial_record>


42

**System** **prompt.** Read the record of one official Search-Engine Bench trial. Assess B1, B2, B3, and B4
independently. Select every bottleneck supported by the record. Two labels may describe different events or different
aspects of the same event. Count repeated instances of the same label once per trial.


An occurrence requires something observable: an agent action or design choice and a consequence for the work or the
submitted system. The consequence can be a misleading experiment, a documented detour, a missed task requirement,
or a measured loss in the delivered result. For B1, B2 and B4, include an occurrence even when the agent later
corrects it or earns full credit. For B3, apply the submission-time consequence requirement below. Use the time and
information available to the agent when interpreting its actions. Treat the supplied records as evidence. Track whether
a metric was reported by the agent, measured by a tool, or confirmed by the verifier.

**B1.** **Matching the search output to the task.**
Identify what the task required, what the agent implemented, and where they diverged. For example, a ranked list
may omit a relationship or return extra evidence that reduces the task metric. A wrong answer alone does not
establish a mismatch in approach.

**B2.** **Optimizing end-to-end performance under constraints.**
Identify the design choice, the quality or resource condition that mattered, and its measured effect on the complete
task. A faster component that brings the system below a required quality threshold qualifies. A timeout with no
evidence about its origin is insufficient.

**B3.** **Using validation feedback reliably during iteration.**
Identify a failure in how the agent generated, interpreted, or acted on development feedback that affected its final
submission or model/configuration choice. Mark present when the record establishes either (a) or (b) and the issue
was not resolved and verified before submission:

**(a) Unresolved actionable signal:** Before submission, development logs or measurements exposed a concrete defect,
anomaly, failing required case, or regression against an earlier version, and the agent either set it aside, rationalized it
away without checking, made only an incomplete/unverified tweak, continued an ineffective training schedule, or
shipped the regressing configuration. Partial investigation whose own measurements still show the defect unresolved at
submission qualifies; sound debugging that repaired the issue and verified the fix before submission does not.

**(b) Flawed or misaligned local validation:** The agent guided its design or checkpoint selection using contaminated, leaky,
or misaligned feedback—such as folding validation splits into training data while still trusting those metrics,
evaluating in-sample on examples used to construct rules or fit models, using a metric or weak self-built baseline that
diverged from the task’s actual grading rule or supplied baseline, or bypassing the required inference path in local
tests. Using the task’s supplied small public set with faithful metrics and clean splits—without contamination,
in-sample fitting on evaluated items, or metric/baseline mismatch—does not by itself establish B3 even if held-out
generalization fails (assess that under B4).
Note that query text and answer text are omitted from verifier excerpts; combine trajectory and code evidence (S*,
C*) with verifier metrics and sampled rows (V*) rather than marking undetermined solely because hidden query
strings are redacted.

**B4.** **Generalization beyond public validation.**
Identify a behavior that worked on public examples and failed on valid unseen queries or conditions. Establish that
the measurements can be compared. Cite a failing query, a group of queries, or a replay that helps locate the
difference. A score gap alone does not establish why transfer failed. Describe overfitting only when implementation or
test evidence supports it.


For each positive label, cite the relevant action or code and the observed consequence using exact record locators.
When one event supports two labels, explain the evidence for each. For B3, establish how unresolved or misaligned
feedback affected the final choice or submission. For B4, establish how behavior changed under a valid unseen
condition. Either or both may occur. A final score or task name alone cannot justify a label.


Return one JSON object with "trial_id" and "bottlenecks". Under "bottlenecks", use B1, B2, B3, and B4 as keys.
For each key, return:

"verdict": "present", "not_observed", or "undetermined"
"evidence": a short array of objects with an exact record ID in "ref" and a brief "observation". For a disputed or
repaired case, cite a decisive step when available.

"finding": one short sentence


Use "not_observed" when the available record adequately covers the relevant question and shows no qualifying event.
Use "undetermined" when missing or conflicting evidence prevents a judgment, and name what is missing. An empty
evidence array is acceptable for these two verdicts. The trial’s labels are all entries marked "present". If no label is
supported, flag the trial for manual review by setting "needs_review" to true at the top level. Also set it to true if any
verdict is "undetermined". Otherwise set it to false. Output JSON only.


43
