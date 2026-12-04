> [[index|Wiki]] | [[summary|Summary]]
# What Is Eval-Driven Development? How to Improve AI Agents — Digest
## 1. [[wiki/01-eval-driven-development-overview|Eval-Driven Development Overview]]
**In one sentence:** Eval-driven development (EDD) is a three-step loop — define what good looks like, write the eval before you build, and hill-climb by comparing experiments — that gives teams consistent metrics to tell whether an agent change made things better or worse.
## Key points
- EDD means building an agent while measuring performance against a consistent set of metrics and hill-climbing toward an eval.
- The starting point is a short spec of what good looks like for one behavior, including what the agent shouldn't do and what has to keep working.
- EDD borrows from test-driven development (TDD): write a failing eval first, then build the agent toward it.
- Agents need evals instead of traditional tests because they are non-deterministic: outputs vary, more than one answer can be right, and the agent chooses its own steps.
- An eval scores runs of the agent across a set of examples, can score any aspect of a run, and can use LLM-as-a-judge; a code eval fits deterministic checks like tool choice.
- A dataset should look like real traffic (real agent runs are a good source), include examples that protect existing behavior, and can be extended synthetically (e.g. rewriting examples as angrier messages).
- Each agent change gets its own experiment in LangSmith and is judged by comparing experiments side-by-side, watching average score plus regressions where a fix breaks another case.
## 2. [[wiki/02-automating-your-evals|Automating Your Evals]]
**In one sentence:** Automated evals in CI plus production monitoring catch regressions before release and turn live failures into new dataset examples.
## Key points
- Automated evaluation prevents untested changes from reaching users and catches regressions pre-production as deploy speed increases.
- Match eval speed to the workflow: fast code checks can block a bad merge, while slower LLM-judge evals run nightly or before a release.
- Use dataset splits while iterating — run only the examples for the behavior being worked on — then run the full set before shipping.
- LangSmith integrates with pytest and Vitest so evals sit next to code, run on every pull request, and each run is logged as an experiment.
- Online evaluators score live traces as they arrive by attaching code checks and LLM judges to a tracing project and sampling traffic to manage cost.
- Annotation queues let people review flagged runs by hand and are how you verify an LLM judge agrees with people before relying on it.
- Dashboards track eval scores, feedback, cost, and latency over time to show whether a release helped or hurt; Insights clusters production traces to spot new patterns.
## The argument in five moves
1. Manual prompt-and-try iteration stops working as agents grow, because no consistent metric tells you whether a change made things better or worse.
2. EDD answers this with a three-step loop: define what good looks like for one behavior, write the eval before building, then hill-climb by comparing experiments.
3. Because agents are non-deterministic, evals score runs across realistic datasets (real traffic plus synthetic extensions) with code checks for deterministic aspects and LLM judges otherwise.
4. Each change is judged experiment-vs-experiment, watching per-example regressions and held-out sets rather than average score alone, with traces used to debug failures.
5. Once the loop works, automate it: fast checks gate merges, slower judge evals run nightly or pre-release, and production monitoring (online evaluators, annotation queues, dashboards, trace clustering) turns live failures into new dataset examples.
