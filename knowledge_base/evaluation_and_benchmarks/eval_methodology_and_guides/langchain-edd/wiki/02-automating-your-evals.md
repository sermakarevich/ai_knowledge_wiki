[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Automating Your Evals
**In one sentence:** Automated evals in CI plus production monitoring catch regressions before release and turn live failures into new dataset examples.
## Key points
- Automated evaluation prevents untested changes from reaching users and catches regressions pre-production as deploy speed increases.
- Match eval speed to the workflow: fast code checks can block a bad merge, while slower LLM-judge evals run nightly or before a release.
- Use dataset splits while iterating — run only the examples for the behavior being worked on — then run the full set before shipping.
- LangSmith integrates with pytest and Vitest so evals sit next to code, run on every pull request, and each run is logged as an experiment.
- Online evaluators score live traces as they arrive by attaching code checks and LLM judges to a tracing project and sampling traffic to manage cost.
- Annotation queues let people review flagged runs by hand and are how you verify an LLM judge agrees with people before relying on it.
- Dashboards track eval scores, feedback, cost, and latency over time to show whether a release helped or hurt; Insights clusters production traces to spot new patterns.
**Covers:** covers automating eval runs and eval pipelines
## Automating your evals
> "As you begin to deploy changes faster, it's easy to skip running evals or lose track of older examples. By adding automated evaluation to your workflow, you can prevent untested changes from reaching users and catch regressions pre-production."

| Fast checks | Slower evals | Iteration scope | Ship gate |
|---|---|---|---|
| Fast code checks can block a bad merge | Slower evals with LLM judges run nightly or before a release | Dataset splits run only the examples for the behavior being worked on | Full set before shipping |

> "LangSmith integrates with pytest and Vitest, so your evals can sit next to your code and run on every pull request. Each run is logged as an experiment, so you can view results in the same place as everything else."

## Evaluating in production
> "Prior to deploying your agent, your dataset likely only covers the cases you thought to test in development."

| Method | Mechanism in chunk |
|---|---|
| Online evaluators | Score live traces as they come in; attach code checks and LLM judges to a tracing project and sample a share of traffic to manage cost |
| Annotation queues | Team reviews flagged runs by hand; also how you check that an LLM judge agrees with people before you rely on it |
| Dashboards | Track eval scores, feedback, cost, and latency over time, so you can see whether a release made things better or worse |
| Insights | Groups production traces into clusters so you can spot new patterns across thousands of runs |
| LangSmith Engine | Turns clusters of issues into dataset examples with assertions for review |
| Deep Agents repo | Published evals used for Deep Agents so readers can see a real, production eval suite |

## Common mistakes
| Mistake | Rule from chunk |
|---|---|
| Defining success too loosely | Define success up front so evals score pass/fail; "The response is helpful" is not a well-defined metric |
| Writing the eval after the fix | Write it first and confirm it fails on the current broken version, or it passes by design |
| Only checking the average score | Average gains can hide regressed examples or overwritten good behavior; review each example before keeping a change |
| Adding evals you don't need | Each eval pushes the agent in some direction; tie each eval to a specific change, like a failure being fixed or a feature about to be built |
| Trusting an unchecked judge | Compare the LLM judge against human scores first; ask narrow questions and use pass/fail instead of an ambiguous 1 to 10 scale |

For more info, the chunk points to a webinar on Agent Evals 101 and a free LangChain Academy course on LangSmith.

## Further reading
- The most common questions about agent evals, answered
- How we build evals for Deep Agents
- Towards automating eval engineering
- LangSmith evaluation quickstart
