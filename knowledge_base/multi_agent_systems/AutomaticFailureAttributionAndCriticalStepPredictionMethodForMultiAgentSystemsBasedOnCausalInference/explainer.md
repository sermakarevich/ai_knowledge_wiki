> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Automatic Failure Attribution and Critical Step Prediction Method for Multi-Agent Systems Based on Causal Inference — In Plain Language

## What is this about?

This paper tackles a simple but painful question: when a team of AI agents fails, who broke it and when?

A multi-agent system is a crew of specialized AI agents that split up a job — one searches, another codes, another checks.
They pass messages, call tools, and build on each other's work.

The problem is that these crews fail a lot — 40–60% of the time in reported deployments.
When they fail, it is rarely one obvious typo.
It is usually a chain reaction: an early agent passes along slightly bad information,
a later agent trusts it, and the final agent produces the visible error.

This work proposes an automatic detective for those chain reactions.
It has two jobs:

1. **Who:** name the bottleneck agent most responsible for the failure.
2. **When:** pinpoint the decisive bad step inside that agent's history.

The key idea is to stop looking for correlations — "who was near the crash" —
and start reasoning about causes — "whose mistake actually made the crash happen."

## Why does it matter?

Because debugging these systems is currently slow, expensive, and unreliable.

Debugging and tuning eat up to 70% of total maintenance effort for agent teams.
On many standard benchmarks, multi-agent crews still do not beat a single agent,
largely because they are hard to keep reliable as they grow.

Today's shortcuts do not work well:

- Human experts can read the logs, but that is labor-intensive and does not scale.
- Statistics-based tools confuse symptoms with root causes.
  They blame the last agent that said "no results found"
  instead of the earlier agent that wrote an impossibly narrow search query.
- Asking a large language model to act as judge reaches only about 17% step accuracy
  on the Who&When benchmark and about 18% joint accuracy on TRAIL.

That gap matters: without trustworthy Who/When answers, every fix is guesswork — random prompt patches and retried tool calls.
A causal detective promises targeted fixes instead of blind trial and error.

## How does it work?

Think of the method as a two-stage pipeline: find the culprit crew member, then find their fatal move.

**Stage 1 — SBSLocator: answer "Who?"**

First, it draws a map of who fed information to whom from the execution logs.
If agent A's output went into agent B's input, it draws an arrow from A to B.

Then comes the clever flip, called Performance Causal Inversion.
Data flows forward from A to B, but blame flows backward:
if A gave B bad data and B failed, A's poor performance caused B's poor performance.
So the method reverses every data arrow to get a performance-cause graph.

Next, it scores each agent's importance with Shapley values,
a game-theory idea for fairly sharing credit in a team.
Each agent is treated as a player in a cooperative game,
and its score reflects how much the outcome changes across many hypothetical team lineups.
Because exact Shapley math is exponentially expensive,
it uses Monte Carlo sampling to approximate it efficiently.

Finally, it runs a "what if" test for each suspect:
"If this agent had behaved normally, would the whole task have succeeded?"
Agents that are both important and fixable — high Shapley score plus large simulated improvement —
get a high bottleneck score and rise to the top.

**Stage 2 — CPIdentifier: answer "When?"**

Once the bottleneck agent is known, the method zooms into its steps.
Each step is described with four kinds of features:
how technically hard it was, how much interaction it involved,
where it fell in the timing rhythm, and how semantically consistent its output was.

Those features feed an algorithm called CDC-MAS, which works in four stages:

1. Prepare features and build a global context vector that captures task difficulty,
   agent settings, and changing conditions.
2. Discover a skeleton of possible time-ordered dependencies, filtering out noise.
3. Orient the arrows while accounting for hidden confounders,
   so spurious links are separated from real causes.
4. Rank steps by their average causal effect on the final failure,
   measured over all causal paths starting from each step.

The ranking is then double-checked with counterfactual interventions:
"What if we fixed just this step to its ideal version — how much would the outcome improve?"
The final score blends causal effect, expected fix gain, and confidence from resampling.

The output is an actionable report, for example:
"The Web-Surfer agent failed at step 3 because its API call instruction was ambiguous,"
plus suggestions such as clarifying the search query.

## Where can this be used?

Anywhere a crew of agents and tools must be debugged or kept reliable:

- **Collaborative coding teams:** a planner, coder, and tester pass code back and forth.
  The method can separate a bad plan from a bad implementation or a weak test.
- **Web research assistants:** a query-writer, surfer, and summarizer chain together.
  It can trace a "no results" dead end back to an overly restrictive query.
- **Scientific and data workflows:** collection agents feed analysis agents.
  It can show when incomplete upstream data doomed downstream analysis.
- **Customer-support and operations bots:** retrieval, reasoning, and action steps interleave.
  It can flag whether the retriever, the prompt, or the tool call was the true bottleneck.
- **Continuous improvement loops:** the paper's closed-loop test shows the pattern —
  diagnose with the causal report, let an optimizer rewrite the prompt or step,
  re-run from the repaired step, and measure success.
- **Long-trajectory tasks:** hand-crafted workflows with 5 to 130 steps,
  where manual log reading is hopeless and correlation methods get lost.

In short: with logs of who did what and when plus task context, a failed trace becomes a repair plan.

## Conclusions & takeaways

- Multi-agent failures are systemic: small upstream mistakes cascade into visible downstream errors.
- Correlation points at symptoms; reversed causal graphs point at pathogens.
- Splitting the problem into Who (agent) and When (step) makes diagnosis tractable.
- Importance alone is not enough — the bottleneck must also be fixable in simulation.
- Hidden factors like task difficulty, temperature settings, timeouts, and API wobbles
  must be modeled explicitly, or they create false leads.
- The numbers back it up: on Who&When, step accuracy reaches 36.2% on short traces
  and 18.2% on long hand-crafted traces versus about 7% for the best baseline;
  on TRAIL, 44.6% on GAIA and 14.3% on SWE Bench versus baseline averages near 24.8% and 10.5%.
- Diagnosis leads to repair: guided fixes lifted overall success from 15.4% to 37.8%,
  far above random patching at 18.3%.
- Every piece pulls weight: removing context handling, Shapley scoring,
  causal inversion, or counterfactual checks each drops accuracy noticeably.
- The limit to remember: the inversion trick assumes a mostly one-way causal structure
  and struggles with tight feedback loops or truly joint failures.

## Jargon decoder

| Term | Plain definition |
|---|---|
| Multi-agent system (MAS) | A team of AI agents that split a task, chat, and call tools together. |
| Failure attribution | Figuring out who and what caused a failed run. |
| Who / When problem | Who means the responsible agent; When means the decisive bad step. |
| Causal graph | A map of arrows showing what caused what, not just what happened together. |
| Performance Causal Inversion | Flipping data-flow arrows backward to trace blame from effect to cause. |
| Shapley value | A fair-share score for how much each team member mattered to the outcome. |
| Counterfactual reasoning | Asking "what if this agent or step had been fine?" and simulating the result. |
| Confounder | A hidden factor, like task hardness or an API hiccup, that misleads simple analysis. |
| CDC-MAS | The paper's four-stage algorithm for finding causal step patterns in messy agent data. |
| Average causal effect (ACE) | The total downstream impact of one step, summed over all its causal paths. |
