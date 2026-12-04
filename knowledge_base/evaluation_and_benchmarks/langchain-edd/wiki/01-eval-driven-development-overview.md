> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Eval-Driven Development Overview
**In one sentence:** Eval-driven development (EDD) is a three-step loop — define what good looks like, write the eval before you build, and hill-climb by comparing experiments — that gives teams consistent metrics to tell whether an agent change made things better or worse.
## Key points
- EDD means building an agent while measuring performance against a consistent set of metrics and hill-climbing toward an eval.
- The starting point is a short spec of what good looks like for one behavior, including what the agent shouldn't do and what has to keep working.
- EDD borrows from test-driven development (TDD): write a failing eval first, then build the agent toward it.
- Agents need evals instead of traditional tests because they are non-deterministic: outputs vary, more than one answer can be right, and the agent chooses its own steps.
- An eval scores runs of the agent across a set of examples, can score any aspect of a run, and can use LLM-as-a-judge; a code eval fits deterministic checks like tool choice.
- A dataset should look like real traffic (real agent runs are a good source), include examples that protect existing behavior, and can be extended synthetically (e.g. rewriting examples as angrier messages).
- Each agent change gets its own experiment in LangSmith and is judged by comparing experiments side-by-side, watching average score plus regressions where a fix breaks another case.
---
## What is eval-driven development?
**Covers:** Key Takeaways; intro; What is eval-driven development?

Manual prompt-then-try iteration works at first, when errors are obvious, but over time "it becomes increasingly difficult to know whether your most recent change made an agent better or worse."

EDD solves this:

> "Eval-driven development (EDD) solves this by giving you a consistent set of metrics to measure your agent's performance against and guide your decision making."

The three-step process used at LangChain:

| Step | Action |
|------|--------|
| 1 | Define what good looks like for your agent. |
| 2 | Write the eval before you build. |
| 3 | Make your change and compare. |

Why agents differ from traditional code (verbatim reasons):

- "Outputs vary. The same question can receive a different answer on each run."
- "More than one answer can be right. Two natural language results can both be considered correct despite using different phrasing."
- "The agent chooses its own steps. It might call a tool it didn't need, or skip one it should have used, and still reach the correct answer."

Resulting definition:

> "An eval handles this by scoring runs of your agent across a set of examples. Evals are more flexible than traditional testing. You can score any aspect of the agent's run and you can use other LLMs to score it (LLM-as-a-judge)."
> "With EDD, similar to TDD, these evals become your definition of success and you build your agent towards them."

Source metadata in chunk: by Divya Santhanam, November 9, 2026, 12 min.

## Step 1: Define what good looks like for your agent
**Covers:** Step 1: Define what good looks like for your agent

The first step is defining what the agent should do, then listing behaviors it needs to handle (e.g. answering questions from a knowledge base, taking an action on a user's behalf, knowing when to ask a follow-up question). Together with requirements for each behavior, these make a product requirements document (PRD).

EDD works on one behavior at a time:

> "This gives you a narrow target to hill climb toward, without one change muddying the effect of another."

The behavior usually comes from a feature about to be built or a failure found in past runs. Before writing code, define a short spec covering:

- When the behavior should happen
- What the agent should do
- What the agent shouldn't do
- Which behaviors from the PRD must keep working

The spec should be definitive enough to score as pass or fail.

Worked example — internal docs agent:

| Spec element | Content |
|---|---|
| Current tools | search_docs for internal documentation, web_search for everything else |
| Planned change | Add a create_ticket tool for filing IT tickets |
| When | A user reports something broken, like "My laptop won't connect to the VPN." |
| Do | Call create_ticket. |
| Don't | File a ticket for how-to questions, like "How do I connect to the VPN?" |
| Keep intact | search_docs and web_search still handle the questions they handle today |

Note: "We'll evaluate on these guidelines, even though the agent doesn't have the capability yet."

## Step 2: Write the eval before you build
**Covers:** Step 2: Write the eval before you build

Build a dataset:

- A dataset is a collection of test cases ("examples") with inputs and optionally reference "golden" outputs.
- Best source for inputs is real agent runs, because users phrase things unpredictably and include edge cases; in LangSmith real runs can be added directly to a dataset. Without runs, build examples from scratch.
- For the docs agent, "a handful of examples is enough to start," including ticket requests plus questions that should still go to search_docs and web_search.
- Each example pairs an input question with the reference output, the tool the agent should call.
- Extend coverage synthetically: e.g. give existing examples to an LLM, ask it to rewrite them as angrier messages, and check the agent still calls the right tool.

Write an evaluator:

- Turn the PRD definition of "good" into a test/eval scoring the agent on the examples.
- Use a code eval when the check is deterministic, LLM-as-a-judge when it isn't.
- Decide what to score: final answer, an action taken, or something else. For the docs agent, score the tools called; tool choice is easy to check in code.
- Pass rule: "An example passes if the agent calls the tool in its reference output."

Complex / environment-changing agents:

- For agents like a coding agent in a sandbox, checking tool calls plus final response is not enough; check the end state left in the system, with a clean environment per run.
- Harbor is an open-source framework for such tasks and the harness behind Terminal-Bench; each task runs in its own sandbox with a test script grading the end state.
- Optimizing for a benchmark like Terminal-Bench follows the same EDD loop: write tasks/tests first, run a baseline, compare experiments.
- LangSmith Engine was built with its own benchmark from real and synthetic runs run as a Harbor eval; Harbor also benchmarks Deep Agents, e.g. whether todo-list middleware or parts of the system prompt can be cut without making the agent worse.

Run a baseline:

- Run the agent on every example and log results as an experiment in LangSmith (one run over the dataset, with each example's input, output, and evaluator scores saved together) so different agent versions can be compared.
- Before changing the agent, run a baseline: ticket examples fail because the tool doesn't exist yet; other examples record what already works so later breakage is visible.

## Step 3: Make your change and compare
**Covers:** Step 3: Make your change and compare

Now build the create_ticket tool and run the same eval.

Hill-climbing:

> "Hill-climbing means repeating the process of improving the agent (evaluating, comparing, and adjusting) so you can establish a defined loop with objective evidence of improvement."

Each change gets its own experiment; in LangSmith select both experiments to open the comparison view showing scores side-by-side per example.

Average vs. regressions:

- After adding the tool, ticket examples pass but "How do I connect to the VPN?" now files a ticket instead of searching docs — average score went up, but one case broke.
- Lesson: watch not just average score but regressions / overwriting of working behavior.

Debugging with traces:

- "Reviewing a trace is the best way to understand why an eval failed. A trace is a record of one run of your agent, including every model call and tool call."
- The failing trace showed the tool description said to use create_ticket for "VPN and laptop issues," so any VPN mention matched and overwrote baseline good behavior.
- Fix: narrow the tool description to requests that need IT to act; rerun the eval and every example passes.

Overfitting warning:

- "A perfect score on a small dataset is a good sign, but 100% isn't always the right target."
- Tuning against the same examples can overfit: it passes the eval but misses differently phrased requests.
- Guard with a held-out set not looked at while iterating: if score rises on tuned examples but stays flat on held-out, likely overfitting.

Multi-step note:

> "Multi-step agents can fail at any step, so LangSmith lets you evaluate more than the final answer. You can score a single step, the full sequence of tool calls, or a multi-turn conversation grouped into a thread."
