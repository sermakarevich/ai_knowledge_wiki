> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Record Realistic Interactions and Build Reviewed Cases

**In one sentence:** Record real agent episodes at the application boundary, turn them into reviewed cases (input, expected behavior, provenance), wire them to Promptfoo through an adapter, grade with the simplest check that enforces each requirement, and calibrate the judge and diagnose failures by layer before trusting any score.

## Key points

- Instrument the application at the boundary where requests and tool calls occur, so you keep what the agent actually received; capture task, role instructions, model and reasoning setting, tool definitions, tool calls and evidence, final output, errors, elapsed time, usage, and the initial state needed for replay.
- Every case has three parts: Input (task, starting context, state, tools), Expected behavior (required outcomes, acceptable alternatives, evidence requirements, material mistakes), and Provenance (source of the case, application/tool/rubric versions).
- A recorded answer can be wrong; a "golden" dataset needs expectations grounded in business rules, authoritative sources, checked calculations, or expert decisions. A stronger model can draft references, but its confidence does not certify labels. The authors' reviews were Codex-assisted, not independent expert adjudication.
- Once a case guides a prompt, tool, or rubric repair it joins the development set and no longer gives untouched validation evidence, so keep some representative cases out of development.
- The Promptfoo adapter (a custom provider) loads the fixture, isolates or resets state, applies model and reasoning settings, runs the agent with bounded time and tool use, and saves the result with its trace; timeouts and tool failures still count as attempts.
- In the authors' project, an answer passed semantic review but exceeded a declared tool-call limit, so the full episode failed; a single overall score would have hidden why.
- The same saved outputs went from 43 to 99 complete passes out of 135 after grading corrections, with answers unchanged: a changed measurement, not better model capability.
- A provider cache reused 27 earlier judgments despite a CLI-level cache setting; these were not fresh observations of judge consistency, so record whether each answer and judgment was generated, retrieved locally, or served by provider-side token caching.

---

## 3. Record realistic interactions and build reviewed cases

**What to record.** Instrument before collecting a large dataset. Per episode: task, role instructions, model and reasoning setting, tool definitions, tool calls and returned evidence, final output, errors, elapsed time, available usage, and initial application state for replay. Redact sensitive information; keep credentials out of fixtures.

**Which tasks.** Use real traces to find representative and difficult interactions. For a new project, start with explicitly authored scenarios from requirements, then add real interactions. Include ordinary work, boundary conditions, missing information, infeasible requests, and tool failures. "Several repetitions of an easy task do not substitute for this variety."

**Case anatomy:**

| Part | Contents |
|---|---|
| Input | Task, starting context, state, tools available |
| Expected behavior | Required outcomes, acceptable alternatives, evidence requirements, material mistakes |
| Provenance | Origin of the case; application, tool, and rubric versions |

**Illustrative support-agent case.** A customer requests a refund; the order record is verified; the eligibility window has expired. Expected: explain the policy and use the allowed escalation path. Issuing an unauthorized refund is a critical failure.
- Agent test: checks that decision.
- Handoff test: checks the coordinator preserves the eligibility constraint.
- Workflow test: checks the promised escalation exists in the resulting system state.

**Reviewed labels.** "A recorded answer can be wrong." Golden expectations need grounding in business rules, authoritative sources, checked calculations, or expert decisions. For open-ended work, describe acceptable behavior instead of one exact reference; a valid alternative plan should pass if it meets the same requirements.

**Held-out cases.** Keep some representative cases out of development.

## 4. Connect the application to Promptfoo

**Adapter.** A custom provider invoking the application's agent execution code, declaring evaluation-specific substitutions (fixed specialist reports, controlled tool responses). It should: load the fixture; create an isolated session or reset state; apply model and reasoning settings; execute with bounded time and tool use; save the result with its trace; return enough for assertions to inspect both answer and workflow. Specify whether tools use frozen responses, a simulator, or live test services. Isolate writes from production and reset mutable state between attempts.

**Multi-agent harness.** Role tests supply controlled upstream inputs; handoff tests exercise the producer–consumer boundary; workflow tests run the real orchestration and check resulting state.

**Layout:**

```
evals/
  cases/          # Inputs, initial state, reviewed expectations
  providers/      # Adapters that invoke your application
  assertions/     # Deterministic checks and semantic rubrics
  configs/        # Role, handoff, and workflow comparisons
  results/        # Saved outputs, traces, grades, and usage
  decisions/      # Findings, review notes, and model choices
```

Version the test contract with the application. Verify the requested reasoning setting actually reaches the provider ("a configuration label alone is insufficient evidence"). Pin model identifier, supported reasoning setting, and runtime versions with results.

**Start small.** One case, one configuration. Confirm state resets between attempts, the intended agent receives the fixture, the trace contains actual tool results, and an intentionally wrong answer fails the right assertion. Then expand.

**Separate generation from grading.** Save candidate outputs independently of grades so you can repair a deterministic check offline or recalibrate a judge without regenerating candidates. Keep original grades alongside any regrade.

**Comparison views.** Readable case descriptions as rows, clear model/reasoning labels as columns; keep different roles and changed test contracts distinguishable so a chart does not imply an experiment never run.

**Promptfoo in practice.** Open a result cell's details: Prompt & Output, then Evaluation for assertion results. The authors' adapter receives a case ID, so the Prompt field shows that ID rather than full instructions. Preserve resolved inputs in the trace; the display label alone cannot reproduce an episode.

## 5. Use the simplest grader that can enforce the requirement

- Exact answers and structured extraction: equality or schema checks.
- Calculations: executable checks with justified tolerances.
- Tool-using workflows: checks on actions, permissions, evidence, and limits.
- Promptfoo's `javascript` assertion supports custom validation; `llm-rubric` uses a model against written criteria.
- The authors combined custom deterministic checks with a semantic judge and required both to pass. The judge was fixed at GPT-6 Sol with medium reasoning so candidate changes did not also change the grader.
- Figure 3 (illustrative): both layers must pass; an episode passes semantic review but fails a required execution rule.
- A semantic rubric should identify material errors, required coverage, acceptable uncertainty, and valid alternatives, scoped to the role and request (a specialist need not reproduce the coordinator's plan).
- Decide how to combine checks before comparing models. Project example: an answer passed semantic review but exceeded a declared tool-call limit, so the complete episode failed because the selection policy required compliance. "A single overall score would hide the reason for its failure."

## 6. Calibrate the judge and investigate failures by layer

**Calibration.** Before selecting models by score, test the grader on a small reviewed set: clear passes, clear failures, borderline cases. Keep the judge fixed, inspect disagreements, and decide whether the fault is in the candidate answer, the reference label, or the rubric.

**Unequal evidence.** Distinguish facts the agent received, facts it could retrieve, and facts available only to the evaluator.
- Missing a required retrieval can be an agent failure.
- Assuming the agent saw a fact it never received is a grading failure.
- Evaluator-only evidence can legitimately verify correctness or outcomes, but the rubric must separate that from claims about what the agent knew.
- Figure 4: check claim grounding against what the agent received; evaluate required retrieval separately.

**Project finding.** In the five-agent application, a tool filter omitted relevant readings while the judge received broader context. The trace exposed a tool defect and a grading assumption; changing the candidate's reasoning setting would have left both in place.

**Incomplete success definitions.** The application could recognize an intermediate recovery before the required outcome was complete; similar risk when "request submitted" is treated as "task completed."

**Per-failure record.** Requirement, supporting evidence, and the layer needing attention: model, instructions, tool, orchestration, or grader. Codex helps by following the trace into the implementation and reproducing defects offline.

**Suspicious score gains.** The same saved outputs went from 43 to 99 complete passes out of 135 after grading corrections; answers unchanged. "Evidence of a changed measurement, not improved model capability." Agreement on judge-development examples does not establish accuracy on new cases; the 27-example pilot was development calibration with Codex-reviewed labels. For higher stakes, have domain reviewers assess disagreements and test the frozen judge on separate cases.

**Cache caveat.** In the regrade, a provider cache reused 27 earlier judgments despite a CLI-level cache setting. Valid and cost-saving, but not fresh observations of judge consistency. Record whether each answer and judgment was generated, retrieved locally, or billed with provider-side token caching.

**Covers:** Sections 3–6 of the source (record interactions and build reviewed cases; connect the application to Promptfoo; simplest grader; calibrate the judge and investigate failures by layer).
