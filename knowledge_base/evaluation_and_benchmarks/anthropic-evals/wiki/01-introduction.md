> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Introduction
**In one sentence:** Good evals let teams ship AI agents confidently by making problems and behavioral changes visible before production, using automated multi-turn tests with defined tasks, graders, and harnesses.
## Key points
- Without evals teams get stuck in reactive loops — catching issues only in production, where fixing one failure creates others, and flying blind on regressions.
- Agents are harder to evaluate than single-turn LLMs because they act over many turns, calling tools, modifying state, and adapting — so mistakes propagate and compound.
- An eval is automated and developer-run: give the AI an input, then apply grading logic to its output to measure success, without real users.
- Evals compound over the agent lifecycle: early they force teams to specify what success means, later they uphold a quality bar and provide baselines (latency, token usage, cost per task, error rates) for free.
- Teams without evals face weeks of manual testing to adopt a new model; teams with evals can measure strengths, tune prompts, and upgrade in days.
- Three grader types combine to score transcripts or outcomes: fast/cheap/objective code-based graders, flexible/nuanced model-based graders, and gold-standard but slow/expensive human graders.
- Capability ("quality") evals start at a low pass rate and ask what the agent can do well; regression evals should pass near 100% and ask whether it still handles what it used to.
---
## Introduction
**Covers:** Introduction section

Good evaluations help teams ship AI agents more confidently. Without them, "it's easy to get stuck in reactive loops—catching issues only in production, where fixing one failure creates others." Evals make problems and behavioral changes visible before they affect users, and "their value compounds over the lifecycle of an agent."

As described in "Building effective agents," agents operate over many turns: calling tools, modifying state, and adapting based on intermediate results. The same capabilities that make agents useful — autonomy, intelligence, and flexibility — also make them harder to evaluate.

## The structure of an evaluation
**Covers:** The structure of an evaluation section

An evaluation ("eval") is "a test for an AI system: give an AI an input, then apply grading logic to its output to measure success." This chunk focuses on "automated evals that can be run during development without real users."

- Single-turn evaluations are straightforward: a prompt, a response, and grading logic; they were the main method for earlier LLMs.
- In a simple eval, an agent processes a prompt and a grader checks the output; in a complex multi-turn eval, a coding agent receives tools, a task (e.g. building an MCP server), and an environment, runs an "agent loop" (tool calls and reasoning), updates the environment, and grading uses unit tests to verify the working server.
- Agent evaluations are more complex because agents use tools across many turns, modifying state and adapting — mistakes propagate and compound. Frontier models can also find creative solutions beyond static evals: "Opus 4.5 solved a τ2-bench problem about booking a flight by discovering a loophole in the policy. It 'failed' the evaluation as written, but actually came up with a better solution for the user."

Key terms used when building agent evaluations:

| Term | Definition from source |
|------|------------------------|
| Task (a.k.a. problem or test case) | A single test with defined inputs and success criteria. |
| Trial | Each attempt at a task; multiple trials are run because model outputs vary between runs. |
| Grader | Logic that scores some aspect of performance; a task can have multiple graders, each with multiple assertions (sometimes called checks). |
| Transcript (trace / trajectory) | The complete record of a trial, including outputs, tool calls, reasoning, intermediate results; for the Anthropic API, the full messages array at the end of a run. |
| Outcome | The final state in the environment at the end of the trial — e.g. whether a reservation exists in the SQL database, not just the agent saying "Your flight has been booked". |
| Evaluation harness | Infrastructure that runs evals end-to-end: provides instructions and tools, runs tasks concurrently, records steps, grades outputs, aggregates results. |
| Agent harness (scaffold) | The system enabling a model to act as an agent (processes inputs, orchestrates tool calls, returns results); evaluating "an agent" means evaluating harness + model together (e.g. Claude Code via the Agent SDK). |
| Evaluation suite | A collection of tasks measuring specific capabilities or behaviors sharing a broad goal (e.g. a customer support suite testing refunds, cancellations, escalations). |

## Why build evaluations?
**Covers:** Why build evaluations? section

Early on, teams "can get surprisingly far through a combination of manual testing, dogfooding, and intuition," and rigorous evals can seem like overhead. After prototyping, once in production and scaling, "building without evals starts to break down": users report the agent feels worse after changes, the team is "flying blind," debugging is reactive (wait for complaints, reproduce manually, fix, hope nothing else regressed), and teams can't distinguish real regressions from noise or test hundreds of scenarios before shipping.

Example — Claude Code: started with fast iteration on employee and external user feedback, then added evals — first narrow (concision, file edits), then complex behaviors (over-engineering) — to identify issues, guide improvements, and focus research–product collaboration, combined with production monitoring, A/B tests, and user research.

"Writing evals is useful at any stage in the agent lifecycle. Early on, evals force product teams to specify what success means for the agent, while later they help uphold a consistent quality bar."

- Descript's video-editing agent built evals around three dimensions: "don't break things, do what I asked, and do it well"; evolved from manual grading to LLM graders with product-team criteria and periodic human calibration; now runs two suites for quality benchmarking and regression testing.
- Bolt AI started evals later on an already widely used agent; in 3 months built a system that runs the agent and grades with static analysis, browser agents testing apps, and LLM judges for behaviors like instruction following.
- Evals encode expected behavior upfront and resolve spec ambiguity: "Two engineers reading the same initial spec could come away with different interpretations on how the AI should handle edge cases. An eval suite resolves this ambiguity."
- Model adoption speed: "When more powerful models come out, teams without evals face weeks of testing while competitors with evals can quickly determine the model's strengths, tune their prompts, and upgrade in days."
- Once evals exist, "you get baselines and regression tests for free: latency, token usage, cost per task, and error rates can be tracked on a static bank of tasks." Evals can become "the highest-bandwidth communication channel between product and research teams." Their "compounding value is easy to miss given that costs are visible upfront while benefits accumulate later."

## How to evaluate AI agents
**Covers:** How to evaluate AI agents section

Common agent types deployed at scale — coding agents, research agents, computer use agents, conversational agents — across industries "can be evaluated using similar techniques. You don't need to invent an evaluation from scratch."

## Types of graders for agents
**Covers:** Types of graders for agents section

Agent evaluations typically combine three grader types — code-based, model-based, and human — each evaluating some portion of either the transcript or the outcome. For each task, scoring can be "weighted (combined grader scores must hit a threshold), binary (all graders must pass), or a hybrid."

### Code-based graders
**Covers:** Code-based graders table

| Methods | Strengths | Weaknesses |
|---------|-----------|------------|
| String match checks (exact, regex, fuzzy, etc.); Binary tests (fail-to-pass, pass-to-pass); Static analysis (lint, type, security); Outcome verification; Tool calls verification (tools used, parameters); Transcript analysis (turns taken, token usage) | Fast; Cheap; Objective; Reproducible; Easy to debug; Verify specific conditions | Brittle to valid variations that don't match expected patterns exactly; Lacking in nuance; Limited for evaluating some more subjective tasks |

### Model-based graders
**Covers:** Model-based graders table

| Methods | Strengths | Weaknesses |
|---------|-----------|------------|
| Rubric-based scoring; Natural language assertions; Pairwise comparison; Reference-based evaluation; Multi-judge consensus | Flexible; Scalable; Captures nuance; Handles open-ended tasks; Handles freeform output | Non-deterministic; More expensive than code; Requires calibration with human graders for accuracy |

### Human graders
**Covers:** Human graders table

| Methods | Strengths | Weaknesses |
|---------|-----------|------------|
| SME review; Crowdsourced judgment; Spot-check sampling; A/B testing; Inter-annotator agreement | Gold standard quality; Matches expert user judgment; Used to calibrate model-based graders | Expensive; Slow; Often requires access to human experts at scale |

### Capability vs. regression evals
**Covers:** Capability vs. regression evals section

- Capability or "quality" evals ask, "What can this agent do well?" They "should start at a low pass rate, targeting tasks the agent struggles with and giving teams a hill to climb."
- Regression evals ask, "Does the agent still handle all the tasks it used to?" and "should have a nearly 100% pass rate" — a score decline signals something broken.
- After launch and optimization, high-pass-rate capability evals can "graduate" to a regression suite run continuously: tasks that once measured "Can we do this at all?" then measure "Can we still do this reliably?"
