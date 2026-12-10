[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Benchmark Problems Design
**In one sentence:** REE's problems are open-ended, automatically evaluable research problems with field-native metrics, attempted via starter solution plus dev data under a 12-hour offline run with held-out generalization testing and scored 0–100 from starter to upper bound against a re-run expert baseline.
## Key points
- REE selects only research problems posed, evaluated, and studied by scientific communities that meet three criteria: open-ended (solution is a program scored by a quantitative metric over many instances, never right/wrong), automatically evaluable on unseen instances, and having an established human-designed solution runnable within the task budget.
- Each problem keeps its field's own objective and evaluation metric, e.g. gene-tree building from protein sequences is scored by "the number of branchings that differ from a reference tree, which a generic distance loss does not capture."
- Every task provides a problem statement (problem, input/output, metric), a complete working starter solution built on a short simple method that the agent may improve, replace, or discard, and development data for fitting, tuning, and progress measurement.
- Runs last up to 12 hours in a fixed compute budget, offline so the agent "cannot retrieve a published solution or answer during the run"; the agent writes/runs code, saves versions, decides when to stop, and can use a checker that executes the current solution on development data under evaluation conditions.
- Final evaluation is in a separate container on held-out test instances the agent never sees and gets no score on during the run, with one grader scoring starter, agent, and expert solutions on the same instances under the statement's time limit, assigning the defined failure value for fail/timeout/invalid output.
- Generalization is explicitly tested because some tasks draw test instances from subjects or sites absent from development data, "such as recordings from new patients in seizure detection."
- Scoring maps each field-native metric to 0–100 where 0 is the starter and 100 is the upper bound via `B = 100 * (v - vstart) / (vub - vstart)`, clipped to [0, 100]; e.g. multiword-expression F1 with `vub = 1`, `vstart = 0.319`, solution `0.512` gives `≈ 28`.
- Upper bounds are definitional best values for 89 tasks (e.g. F1 of 1, error of zero), computed problem-specific bounds for 7 tasks (e.g. sound event detection `0.957`), and SOTA-based attainable-value estimates for 4 tasks with no finite/usable best (e.g. ratio in decibels); the margin `M = B - E` compares the agent score against the expert baseline re-run under the same 12 hours and compute.
---
## 3.1 Problems
**Covers:** Section 3.1 (chunk lines 3–14)

> "REE's problems are research problems that scientific communities pose, evaluate, and continue to study."

Selection criteria (all three required):
1. Open-ended: "a solution is a program scored by a quantitative metric over many instances, and it is never simply marked right or wrong."
2. Automatically evaluable on instances the agent has not seen.
3. Has an established human-designed solution that can be run within the budget of the task.

Additional design facts:
- "Each selected problem keeps the objective and the evaluation metric that its field uses, so a solution is judged by the field's own measure."
- Example: "In building gene trees from protein sequences, for example, a solution is scored by the number of branchings that differ from a reference tree, which a generic distance loss does not capture."
- "Domain experts took part in posing the problems and reviewed every one of them, checking that the problem is well posed and that it reflects the current state of research in its field."
- "Section B illustrates on five tasks what makes the problems challenging."

## 3.2 Task Format and Evaluation
**Covers:** Section 3.2 (chunk lines 16–42)

Each task gives:
- problem statement (defines problem, input/output, metric)
- starter solution: "a complete, working program built on a short, simple method, and the agent may improve, replace, or discard it"
- development data: "serve to fit and tune methods and to measure progress"
- separate held-out test instances for evaluation

Worked example in chunk:
- Statement asks for "the verbal multiword expressions in English sentences and defines an F1 score as the metric"
- Starter "reaches an F1 of 0.319 on the held-out test instances"
- Development data "are sentences with annotated expressions"

Run conditions:
- "A run lasts up to 12 hours within a fixed compute budget."
- "The agent works offline, so that it cannot retrieve a published solution or answer during the run (Section C)."
- "In this time it writes and runs code, saves versions of its solution, and decides when to stop."
- Checker: "it executes the current solution on the development data under the evaluation conditions and reports the score, so the agent can confirm that the solution runs and can measure the effect of each change."

Held-out evaluation:
- "After the run, the final solution is evaluated in a separate container on the held-out test instances, which the agent never sees and on which it receives no score during the run."
- "On some tasks these instances also come from subjects or sites that the development data do not contain, such as recordings from new patients in seizure detection."
- "A score on the held-out test instances therefore measures how well a method generalizes beyond the development data."
- "One grader scores the starter solution, the agent's solution, and the expert solution on the same instances."
- "The evaluation uses the time limit given in the task's statement, and an instance on which a solution fails, exceeds this limit, or writes invalid output receives the failure value defined there."

Evaluation over time:
- "REE also evaluates each run over time, using the time at which each version of the solution was saved."
- "After the run, the same grader evaluates the version that was current at 1, 2, 4, and 8 hours on the held-out test instances, and the agent sees none of these scores."
- "Together with the final solution, these four versions give the score of a run at five checkpoints."

## 3.3 Metrics
**Covers:** Section 3.3 (chunk lines 44–77)

- "REE reports two quantities for a solution."
- "The score measures how far the solution moves a task's metric from the starter solution toward the upper bound of the metric."
- "The margin compares this score with the score of an expert solution on the same task."

Upper bound `vub`:

| Tasks | How `vub` is set | Example/detail from chunk |
|---|---|---|
| 89 | Best value the metric can take by definition, whether or not reachable on the task's data | "such as an F1 of 1 or an error of zero" |
| 7 | Bound computed for the problem itself, used in place of definitional value | Sound event detection: "two annotators labeled each recording independently, and the upper bound is the highest mean F-score that any output can reach against both sets of annotations, which is 0.957" |
| 4 | No finite or usable best value (e.g. "a ratio in decibels"); estimate of best attainable value based on current state-of-the-art performance | "Section H notes two special cases" |

Cross-task score:
- "Each field scores its problems in its own units, such as an error in millimoles per gram, an F1 score, a count of comparators, or a ratio in decibels."
- "To make results comparable across tasks, REE maps the metric of every task to a score from 0 to 100, on which 0 is the starter solution and 100 is the upper bound."
- Formula (1):
```text
           v - vstart
B = 100 * ----------,
          vub - vstart
```
where `v` is the solution's metric value on held-out test instances, `vstart` is the starter's value on the same instances, and "scores are clipped to [0, 100]."
- Worked example: "the metric is the F1 score, so the upper bound is 1, and the starter solution reaches 0.319. A solution with an F1 of 0.512 therefore receives a score of 100 * (0.512 - 0.319)/(1 - 0.319) ≈ 28."

Expert baseline:
- Each task has "an expert solution, an established human-designed solution to the problem."
- "It is, for example, an entry in the problem's organized evaluation or a method published for the problem, and Section A lists the five kinds with the number of tasks of each."
- "The expert solution is independent of the starter solution, and the agent does not see it."
- "Its published result cannot be placed on the REE scale directly, because it was obtained on other test data and often with more data, time, or compute than a task provides."
- "REE therefore runs each expert solution itself, offline, on the same held-out test instances, within the same 12 hours, and with at least the compute that the agent's code runs on."
- "The resulting score is the expert baseline E, which can differ from the performance reported in the method's original publication."

Margin:
- "For an agent with score B on a task, the margin is M = B - E, and a positive margin means that the agent's final solution scores higher than the expert solution."
- "Over all tasks, we report the mean score, the mean" [chunk truncates here].

## Figure 2 — coverage
**Covers:** Figure 2 caption and surrounding body (chunk lines 79–110)

Verbatim caption:
> "Figure 2 REE covers 100 tasks in five areas and 23 domains, with 10 data modalities and 9 metric families. (a) Tasks per scientific area, with the number of domains in each area. (b) Tasks per data modality. (c) Tasks per metric family."

Note: the figure body text in this chunk is OCR-garbled (area/modality/metric labels and counts are interleaved across lines 79–108), so only the caption claim — 100 tasks, five areas, 23 domains, 10 data modalities, 9 metric families — is used as a factual claim on this page.
