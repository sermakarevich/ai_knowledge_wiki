---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: What Is Eval-Driven Development? How to Improve AI Agents

### Q1. What is eval-driven development and what are its three steps?
> [!tip]- Answer
> Eval-driven development is building an agent while measuring performance against a consistent set of metrics and hill-climbing toward an eval, so each change can be judged as better or worse. The three steps are define what good looks like for one behavior, write the eval before building, and make the change and compare experiments. It borrows from test-driven development: write a failing eval first, then build toward it. See [[wiki/01-eval-driven-development-overview|Eval-Driven Development Overview]].

### Q2. Why do agents need evals instead of traditional tests?
> [!tip]- Answer
> Agents are non-deterministic: the same question can get a different answer on each run, more than one phrasing can be correct, and the agent chooses its own steps, such as calling an unneeded tool or skipping a needed one while still reaching the right answer. An eval handles this by scoring runs across a set of examples rather than asserting one exact output. Evals are more flexible than tests because any aspect of a run can be scored, including with LLM-as-a-judge. See [[wiki/01-eval-driven-development-overview|Eval-Driven Development Overview]].

### Q3. What goes into the short spec written before any code in step 1?
> [!tip]- Answer
> The spec covers one behavior at a time (a feature to build or a past failure), giving a narrow target to hill-climb toward without changes muddying each other. It states when the behavior should happen, what the agent should do, what it should not do, and which existing behaviors must keep working. It must be definitive enough to score as pass or fail. See [[wiki/01-eval-driven-development-overview|Eval-Driven Development Overview]].

### Q4. How do you build the dataset and evaluator in step 2?
> [!tip]- Answer
> A dataset is a collection of examples with inputs and optional golden reference outputs; real agent runs are the best input source, and the set should include cases protecting existing behavior plus synthetic extensions like rewriting examples as angrier messages. The evaluator turns the spec into a test: use a code eval for deterministic checks such as tool choice and LLM-as-a-judge otherwise. Before changing anything, run a baseline experiment so ticket examples fail as expected and working behavior is recorded. See [[wiki/01-eval-driven-development-overview|Eval-Driven Development Overview]].

### Q5. How do you judge a change in step 3, and what traps should you watch for?
> [!tip]- Answer
> Each change gets its own experiment in LangSmith, compared side-by-side per example to hill-climb with objective evidence of improvement. Watch average score plus regressions, since a fix can raise the average while breaking a working case, and debug failures via traces of every model and tool call. Guard against overfitting with a held-out set, since 100% on a small tuned dataset can mask misses on differently phrased requests. See [[wiki/01-eval-driven-development-overview|Eval-Driven Development Overview]].

### Q6. How do you automate evals so untested changes never reach users?
> [!tip]- Answer
> Match eval speed to the workflow: fast code checks can block a bad merge while slower LLM-judge evals run nightly or before a release. While iterating, run dataset splits covering only the behavior being worked on, then the full set before shipping. LangSmith integrates with pytest and Vitest so evals sit next to code, run on every pull request, and log each run as an experiment. See [[wiki/02-automating-your-evals|Automating Your Evals]].

### Q7. A team ships agents fast, trusts its LLM judge unchecked, and only watches average score. What do you recommend and why?
> [!tip]- Answer
> Recommend gating merges with fast code checks, running judge evals nightly or pre-release, and adding online evaluators with traffic sampling, annotation queues, and dashboards tracking scores, feedback, cost, and latency, turning clusters of live failures into new dataset examples. Also require validating the judge against human scores with narrow pass/fail questions, and reviewing per-example regressions instead of the average alone. This catches regressions pre-production while keeping judge cost and blind trust under control. See [[wiki/02-automating-your-evals|Automating Your Evals]].
