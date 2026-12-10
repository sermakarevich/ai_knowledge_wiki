> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Problems and Lessons for New Projects

**In one sentence:** Each problem found in the investigation (unreviewed references, missing tool facts, false recovery, shifting grades, tool-use limits, confusing reports) should be designed out of a new eval from day one, then the application hardened, configurations compared under a fixed decision policy, the assembled system checked, and Codex given a bounded task.

## Key points
- Recorded responses and stronger-model references still need review, because a plausible answer can violate a refund policy, an engineering constraint, or a business rule; keep observed answers separate from reviewed expectations.
- A judge may see facts a tool never returned; record the exact tool results received and tell the judge which facts were available, since filters, permissions or stale records can make a reasoning failure look like an evidence problem.
- Creating a ticket, submitting a job, or proposing an action is not completion; assert the required final state and any observation window, not the agent's claim.
- Regrading unchanged answers changed the leaderboard, so calibrate against reviewed examples, version the rubric, and retain original grades.
- Mission Director passed 7/9 cases at low reasoning and 8/9 at both medium and high; nine cases per role support provisional choices only, not statistical superiority.
- Selection policy: complete passes first, then median episode time on ties, then lower reasoning effort; all five selections met an exploratory gate of at least 8/9 complete passes.
- Grade outcome and execution behavior (tool-use and authorization rules) separately; a successful outcome can coexist with rejected calculator calls or weak recovery.
- Keep the hardening loop bounded: reproduce the defect, fix the responsible layer, add an offline regression, version the changed contract.

---

## What these problems mean for a new project

The investigation exposed assumptions to address when building an evaluation from scratch.

| What we encountered | Real-world consideration | Build this into the first eval |
|---|---|---|
| Recorded responses and stronger-model references still needed review | A plausible answer can violate a refund policy, an engineering constraint, or a business rule | Separate observed answers from reviewed expectations; document valid alternatives |
| A tool omitted facts that the judge could see | Retrieval filters, permissions, or stale records can make an apparent reasoning failure an evidence problem | Record the exact tool results received and tell the judge which facts were available |
| The simulator could score intermediate recovery as success | Creating a ticket, submitting a job, or proposing an action does not establish completion | Assert the required final state and any observation window, not just the agent's claim |
| Regrading unchanged answers changed the leaderboard | The measurement can improve while the model stays exactly the same | Calibrate against reviewed examples, version the rubric, and retain original grades |
| An answer passed semantic review but failed a tool-use limit | Retries and extra lookups can violate latency, cost, or operational constraints | Grade answer quality and workflow compliance separately; justify the limits before selection |
| Saved results were initially awkward to compare in the viewer | Valid experiments can still produce a misleading report, especially across different test contracts | Design readable case-by-configuration views early; label phases and preserve errors and untested cells |

> Treat a failed test as the start of a diagnosis. Use the trace to locate the defect before changing the model. Keep a findings log with the evidence, affected layer, correction, and whether the case or grading contract changed.

## 7. Harden the application when the eval exposes execution weaknesses

- Building an eval can reveal the application needs work before model selection is the main decision. Realistic episodes exercise retrieval, tool validation, handoffs, shared state, deadlines, and recovery. Treat selected models as provisional until the assembled system shows the required behavior.
- A failed episode should lead to a diagnosis: did the model reason poorly, did a tool return incomplete evidence, did orchestration mishandle a failure, or did the grader measure the wrong thing? Promptfoo's tracing helps inspect the actions behind a result.
- Example from the project: the application hid useful tool-validation details behind a generic error and propagated a specialist timeout without reliably preserving completed reports. Fixes: better feedback and an explicit failure policy. A requested specialist that fails blocks the proposal, while completed reports stay available for diagnosis. Cancellation must be followed by checks that remote work has stopped. Human authorization remains required for every executable proposal.
- Offline regression tests exercise these behaviors. They do not establish that a live agent will recover correctly or that the remaining evidence is sufficient for every decision.
- Trade-off: this can slow an initial model comparison, since some apparent model failures are application defects, but it yields tests for weaknesses that happy-path demos missed. Support example: a specialist timeout might leave a refund policy unchecked. Operations example: a completed subtask might be lost when another service fails. Define which missing assessments permit a limited proposal and which must block it; a stronger model does not repair either contract.
- Bounded loop: reproduce the defect, fix the responsible layer, add an offline regression, version the changed contract. Reuse saved outputs when investigating grading, but validate execution changes against the changed application. Resolve defects that undermine measurements or required behavior; record lesser issues in the acceptance criteria.

## 8. Compare configurations under a fixed decision policy

- Define how quality, latency, and cost determine a choice (e.g. cheapest configuration meeting a quality threshold, or complete success first with latency as tie-break). Record critical failures separately so an average cannot hide them.
- Start with a small pilot to verify the harness and observe duration and usage. An episode may hold several model and tool calls plus a judge call, so estimate workload from observations, not rows times price per response. Report missing usage as unknown. Long episodes made elapsed time a poor proxy for token spend. Set concurrency, timeouts, retry limits, and a spending boundary explicitly.
- When an evaluation ends a session: stop the work, reconcile usage, save unresolved accounting evidence, then delete the session. Deleting first can remove the evidence needed for accounting.
- Compare plausible configurations per role before whole-team combinations; exhaustive combinations get expensive. Validate the proposed team together afterwards. Agent behavior varies with identical inputs, so add repetitions suited to the decision's risk, report variation, and keep failed attempts visible.

### Project results

| Comparison | Result |
|---|---|
| Mission Director, low reasoning | 7/9 cases |
| Mission Director, medium reasoning | 8/9 cases |
| Mission Director, high reasoning | 8/9 cases |
| GPT-6 Sol (fixed cases, fixed reasoning) | 8/9 complete episodes |
| Astra (same setup) | 9/9 complete episodes |

- The charts summarize this role's saved results, not whole-system reliability. Read down a column to find a configuration's weaknesses; read across a row to compare handling of the same case. Use failure filters and cell details to explain a difference before interpreting an aggregate.
- The visible failing cell for GPT-6 Sol identifies an evidence-lookup limit, linking the model choice to a declared workflow requirement. These are saved final grades, not a fresh run.
- Selections: GPT-6 Luna at medium reasoning for Mission Director, Life Support, and Weather & Navigation; GPT-6 Astra at medium for Power & Thermal and Risk Review. Policy: complete passes, then median episode time on ties, then lower reasoning effort. All five met an exploratory gate of at least 8/9 complete passes in their role comparisons.
- Nine related development cases per role support provisional engineering choices, not statistical superiority or a validated system. Later execution findings require hardening and separate validation but do not retroactively change the saved scores. Higher reasoning did not consistently improve results within these limits.
- Verify access through the exact endpoint and credentials the harness uses. The authors confused a Codex-session model-access error with an error from the application API; they were separate paths. A tiny authorized smoke test separates access problems from candidate failures before launching a matrix.
- Set a stopping rule before the final comparison: resolve known measurement blockers, freeze the contract, run the agreed matrix, decide. New observations go in a findings log and trigger another experiment only if they threaten the decision or reveal a meaningful product risk.

### Check the assembled system and the path it takes

- Evaluate the assembled system after selecting components; strong individual-agent scores do not establish workflow success. Exercise real handoffs, shared deadlines, and recovery on new cases.
- Grade outcomes and execution behavior separately: whether the task was completed, and whether agents followed tool-use and authorization rules. Neither an outcome score nor a trace score tells the whole story.
- Mission follow-up: a specialist timeout stopped one assessment, while other missions reached their objectives despite rejected calculator calls. These findings were kept separate from the model rankings.

## 9. Give Codex a bounded evaluation task

- Codex can help map agent boundaries, build recording and replay, draft cases, implement assertions, and trace failures to their source. Keep product policy and consequential label disagreements under domain review; the same assistant building and reviewing a grader is not independent review.
- Suggested starting request (paraphrased summary of the quoted prompt): inspect the application and map agents, handoffs, tools, and final outcomes; propose success criteria and tests at agent, handoff, and workflow levels; build a small Promptfoo harness using the real execution path with isolated sessions and saved outputs; keep observed responses apart from reviewed expectations; add deterministic checks and a semantic rubric; document ambiguous labels and defects; prepare a pilot plan with estimated cost and duration for approval before paid execution; preserve outputs so grading can be revised without rerunning candidates.
- Review the workflow map, a few cases, and the grading rules before authorizing a broad run.
- First milestone: a small evaluation package with explicit inputs, reviewed expectations, inspectable traces, and a documented selection rule. Add reviewed failures as regression cases, rerun relevant suites when prompts, tools, models, or policies change, and keep fresh validation cases separate from those used for repairs.

## Source code

The repository holds the Mars Mission Control application and its Promptfoo harness (test cases, custom provider, deterministic checks, semantic grading rubrics, model-selection docs): https://github.com/garystafford/openai-agents-api-mission-simulation-demo

**Covers:** "What these problems mean for a new project" table through sections 7, 8 (incl. "Check the assembled system"), 9, and Source code.
