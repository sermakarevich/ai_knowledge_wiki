> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# G Prompts for Trajectory Bottleneck Analysis

**In one sentence:** Appendix G gives the three prompt templates used in Section 4.3 — independent diagnosis of the 42 lowest-scoring runs, synthesis of recurring patterns across those 42 reports before human consolidation into B1–B4, and multi-judge scoring of all runs to quantify the four bottlenecks.

## Key points
- The analysis covers 42 lowest-scoring runs, three per evaluated configuration, each diagnosed independently in Stage 1 before any cross-run synthesis.
- Stage 1 uses a coordinator that dispatches one subagent per run via Codex's `spawn_agent` tool and must wait for all 42 reports before compiling results.
- Stage 1 reviewers must report both raw scores (submission and baseline, on the same metric, with direction of "better") and the final normalized score, and cite checkable evidence such as trajectory step numbers or filenames and line numbers.
- Stage 2 synthesis may propose a bottleneck only when the same explanation holds across reports from at least two different tasks, using the 42 reports as the sole evidence.
- Stage 2 counts are per-bottleneck: a report may support more than one bottleneck and is counted once per bottleneck it supports, with distinct reports, tasks, and model–harness configurations reported separately.
- Stage 3 uses three independent judges — `openai/gpt-6-luna`, `anthropic/claude-haiku-5.5`, and `kimi-k3` — at low reasoning effort, and a bottleneck counts as present when at least two of the three judges mark it present.
- Stage 3 judges assess B1–B4 independently per trial, count repeated instances of the same label once per trial, and return JSON only with a `present` / `not_observed` / `undetermined` verdict, evidence references, and a one-sentence finding per label.
- B3 (validation feedback) is stricter than B1, B2, and B4: it is marked present only when an unresolved actionable signal or flawed local validation affected the final submission and was not resolved and verified before submission.

---

## Overview: the three stages in Section 4.3

> "The trajectory analysis in Section 4.3 proceeds in three stages: independent diagnosis of the 42 lowest-scoring runs (three per evaluated configuration), cross-report synthesis of recurring failure patterns across those 42 reports prior to human consolidation into **B1** - **B4**, and multi-judge scoring across all 47 task runs for four representative configurations in Figure 5. This appendix provides the prompt templates used in each stage."

| Stage | Input | Output | Role |
|---|---|---|---|
| G.1 Single-Trajectory Diagnosis | 42 lowest-scoring runs, three per evaluated configuration | 42 independent single-run reports plus a summary table | Diagnose each run separately before pooling |
| G.2 Cross-Report Bottleneck Synthesis | The 42 Stage 1 reports in `{{review_directory}}` | Markdown synthesis organised by bottleneck, checked by subagents | Find recurring patterns prior to human consolidation into B1–B4 |
| G.3 Multi-Judge Trajectory Scoring | Every run, as a structured `<trial_record>` | One JSON object per trial with B1–B4 verdicts | Quantify the four consolidated bottlenecks in Figure 5 |

## G.1 Stage 1: Single-Trajectory Diagnosis

For each of the 42 selected low-scoring runs, a coordinator agent dispatched an independent review subagent with references to:

- the run's task specification;
- baseline implementation;
- verifier rules;
- full trajectory;
- final submission; and
- evaluation records.

### Coordinator prompt

> "Search-Engine Bench evaluates coding agents' ability to perform autonomous search-system engineering. For each run below, identify any shortfall in the submitted system and assess what the trajectory reveals about its cause."
>
> "A run is one attempt at a task with a particular model and agent harness. For each listed run, call Codex's spawn_agent tool to launch a separate subagent. In the tool call, provide the single-run review prompt below and references to the available task materials, trajectory, final submission, and evaluation records for that run. Instruct the subagent to examine those records independently and return a written report. Wait for a completed report for every run before compiling the results."

The coordinator must then verify each review:

- Check each review's reported scores against the evaluation record and its main finding against the cited evidence.
- Distinguish what the coding agent observed while it could still revise its submission from what the final evaluation or a later replay revealed.
- If the record shows where points were lost but leaves the cause unclear, say so.
- Return the individual reviews and a table with one row per run giving task, model, harness, and official normalized score, with the main finding summarised in one sentence and its supporting evidence cited.

The assigned runs are supplied as `{{assigned_runs}}`, and the single-run review prompt as `{{single_run_review_prompt}}`.

### Single-run review prompt

> "Search-Engine Bench evaluates coding agents' ability to perform autonomous search-system engineering by asking them to write or improve programs for retrieval, reranking, or model training. Each task has its own verifier that evaluates the final submission."
>
> "Read the materials below and analyze how one agent approached one task. Where did the submission fall short? What specific causes can you identify from the agent's trajectory and final submission?"

Supplied materials:

| Field in prompt | Content |
|---|---|
| `{{task_instruction}}` | Task instructions |
| `{{baseline}}` | Baseline approach and implementation |
| `{{verifier}}` | Scoring rules |
| `{{trajectory}}` | Agent trajectory |
| `{{submission}}` | Final submission |
| `{{evaluation}}` | Detailed evaluation results |
| `{{reward}}` | Final score record |

Required reporting in the review:

1. In one short paragraph, explain what the task required and what the agent delivered.
2. Report the submission's raw score and the baseline's raw score on the same metric, state whether higher or lower is better, and give the submission's final normalized score.
3. Explain in one sentence why the submission received that score.
4. Mention details such as runtime, call counts, or audit results only when they affected the score or help rule out a possible cause.

For findings, lead with those that have the strongest support and matter most. For each finding:

- Start with one plain sentence describing the practical consequence.
- Then explain what the agent did, whether that choice carried through to the final submission, and what evidence supports the finding.
- Give references a reader can check, such as trajectory step numbers, filenames and line numbers in the submission, or specific entries in the evaluation results.
- If the submission performed worse than the baseline at a particular step, explain how the baseline handled that step under the same conditions.

Evidence discipline required by the prompt:

- Keep each conclusion within the scope of the evidence. If the code shows an implementation error, explain what data or behavior it changed.
- If an effect was observed only on the development set, limit the conclusion to that set.
- If a problem affected the agent's judgment about its approach, explain what the agent knew at the time and what it concluded.
- If the evidence does not establish whether a particular problem cost the submission points in the final evaluation, say so.
- When discussing feedback, explain what the agent saw at the time, what it did next, and whether it fixed the problem before submitting; identify any information that became available only during the final evaluation.
- Clearly attribute any statistics the analyst calculated or replays the analyst ran afterward; for figures calculated after the run, identify the data and describe the calculation in enough detail to reproduce it, or point to the relevant script and its output.

## G.2 Stage 2: Cross-Report Bottleneck Synthesis

In this prompt, `{{review_directory}}` denotes the directory containing the 42 single-trajectory reports produced in Stage 1.

### Synthesis prompt

> "Search-Engine Bench evaluates coding agents' ability to perform autonomous search-system engineering. The directory {{review_directory}} contains 42 completed case reports. Each report has already analyzed one agent's attempt at one task. Use these reports as the sole evidence for your synthesis. What recurring bottlenecks in the agents' approach emerge when you compare the findings across tasks?"

Rules for proposing a bottleneck:

- For each proposed bottleneck, explain what the agents relied on or left undone, why that approach fell short, and what consequence the reports document.
- The same explanation must hold for reports from at least two different tasks.
- A shared algorithm, parameter choice, or error is a case detail until the reports establish a common limitation in how the agents worked.
- Group technically different cases when the same limitation explains them.
- If a report leaves the proposed limitation and a reasonable trade-off or external cause equally plausible, leave that report out of the count for that claim.
- Let the evidence determine the number of bottlenecks.

Independent checking is built into the prompt:

> "Invoke subagents to check the proposed synthesis independently using the same 42 reports. Ask them to identify reports that support or weaken each claim and groups that describe the same difficulty in different technical terms. Revise, merge, or drop claims in light of their checks."

Required output format:

- Write a Markdown synthesis organized by bottleneck.
- For each bottleneck, compare two representative reports from different tasks; name the tasks, models, and harnesses, and cite each report by ID and the passage or finding that supports the comparison.
- List all supporting report IDs and count the distinct reports, tasks, and model–harness configurations.
- A report may support more than one bottleneck when it provides evidence for each; count it once per bottleneck.
- State how many of the 42 reports support at least one bottleneck.
- Briefly note candidate findings confined to one task.
- All counts describe this sample.

## G.3 Stage 3: Multi-Judge Trajectory Scoring

> "To quantify the four consolidated bottlenecks in Figure 5, three independent judges—openai/gpt-6-luna, anthropic/claude-haiku-5.5, and kimi-k3—evaluated every run at low reasoning effort. Each trial supplied the same structured user message below, and a bottleneck counted as present on a run when at least two of the three judges marked it present."

### User message: the trial record

> "Each record lists every archived step in order. Long messages and tool outputs are excerpted. The record also gives available code excerpts and verifier measurements. The coverage field records omissions. The fields in double braces below are filled separately for each trial."

```text
<trial_record>

Trial ID: {{trial_id}}

Public task requirements, scoring rules, and resource limits: {{requirements_with_refs}}

Record coverage and missing artifacts or step ranges: {{coverage}}

Chronological agent actions and tool results: {{events_with_refs}}

Submitted system or relevant code excerpts: {{submission_with_refs}}

Verifier diagnostics and available replays: {{outcomes_with_refs}}

</trial_record>
```

### System prompt: general rules

> "Read the record of one official Search-Engine Bench trial. Assess B1, B2, B3, and B4 independently. Select every bottleneck supported by the record. Two labels may describe different events or different aspects of the same event. Count repeated instances of the same label once per trial."

An occurrence requires something observable: an agent action or design choice and a consequence for the work or the submitted system. The consequence can be a misleading experiment, a documented detour, a missed task requirement, or a measured loss in the delivered result.

- For B1, B2 and B4, include an occurrence even when the agent later corrects it or earns full credit.
- For B3, apply the submission-time consequence requirement below.
- Use the time and information available to the agent when interpreting its actions.
- Treat the supplied records as evidence. Track whether a metric was reported by the agent, measured by a tool, or confirmed by the verifier.

### Bottleneck definitions

**B1. Matching the search output to the task.**
Identify what the task required, what the agent implemented, and where they diverged. For example, a ranked list may omit a relationship or return extra evidence that reduces the task metric. A wrong answer alone does not establish a mismatch in approach.

**B2. Optimizing end-to-end performance under constraints.**
Identify the design choice, the quality or resource condition that mattered, and its measured effect on the complete task. A faster component that brings the system below a required quality threshold qualifies. A timeout with no evidence about its origin is insufficient.

**B3. Using validation feedback reliably during iteration.**
Identify a failure in how the agent generated, interpreted, or acted on development feedback that affected its final submission or model/configuration choice. Mark present when the record establishes either (a) or (b) and the issue was not resolved and verified before submission:

**(a) Unresolved actionable signal:** Before submission, development logs or measurements exposed a concrete defect, anomaly, failing required case, or regression against an earlier version, and the agent either set it aside, rationalized it away without checking, made only an incomplete/unverified tweak, continued an ineffective training schedule, or shipped the regressing configuration. Partial investigation whose own measurements still show the defect unresolved at submission qualifies; sound debugging that repaired the issue and verified the fix before submission does not.

**(b) Flawed or misaligned local validation:** The agent guided its design or checkpoint selection using contaminated, leaky, or misaligned feedback — such as folding validation splits into training data while still trusting those metrics, evaluating in-sample on examples used to construct rules or fit models, using a metric or weak self-built baseline that diverged from the task's actual grading rule or supplied baseline, or bypassing the required inference path in local tests. Using the task's supplied small public set with faithful metrics and clean splits — without contamination, in-sample fitting on evaluated items, or metric/baseline mismatch — does not by itself establish B3 even if held-out generalization fails (assess that under B4).

> "Note that query text and answer text are omitted from verifier excerpts; combine trajectory and code evidence (S*, C*) with verifier metrics and sampled rows (V*) rather than marking undetermined solely because hidden query strings are redacted."

**B4. Generalization beyond public validation.**
Identify a behavior that worked on public examples and failed on valid unseen queries or conditions. Establish that the measurements can be compared. Cite a failing query, a group of queries, or a replay that helps locate the difference. A score gap alone does not establish why transfer failed. Describe overfitting only when implementation or test evidence supports it.

### Citation rules and required output

For each positive label, cite the relevant action or code and the observed consequence using exact record locators. When one event supports two labels, explain the evidence for each. For B3, establish how unresolved or misaligned feedback affected the final choice or submission. For B4, establish how behavior changed under a valid unseen condition. Either or both may occur. A final score or task name alone cannot justify a label.

Return one JSON object with `"trial_id"` and `"bottlenecks"`, using B1, B2, B3, and B4 as keys. For each key return:

| Field | Required value |
|---|---|
| `"verdict"` | `"present"`, `"not_observed"`, or `"undetermined"` |
| `"evidence"` | A short array of objects with an exact record ID in `"ref"` and a brief `"observation"`; for a disputed or repaired case, cite a decisive step when available |
| `"finding"` | One short sentence |

Verdict and review-flag rules:

- Use `"not_observed"` when the available record adequately covers the relevant question and shows no qualifying event.
- Use `"undetermined"` when missing or conflicting evidence prevents a judgment, and name what is missing.
- An empty evidence array is acceptable for these two verdicts.
- The trial's labels are all entries marked `"present"`.
- If no label is supported, flag the trial for manual review by setting `"needs_review"` to `true` at the top level. Also set it to `true` if any verdict is `"undetermined"`. Otherwise set it to `false`.
- Output JSON only.

**Covers:** Appendix G — Prompts for Trajectory Bottleneck Analysis (G.1 Stage 1, G.2 Stage 2, G.3 Stage 3), pages 41–43 of the source chunk.
