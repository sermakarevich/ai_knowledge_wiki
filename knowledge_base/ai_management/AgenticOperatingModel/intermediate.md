> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# ![](../images/source-p1-1.png) — Intermediate

## The problem

Agents have moved from prototypes into production, where they handle customer interactions, automate workflows, and produce measurable business outcomes.

That move breaks the traditional software playbook, because agents are non-deterministic, stateful, and dependent on models, prompts, and tools that change without warning.

Traditional controls such as unit tests, staged releases, and standard monitoring for latency, uptime, and error rates do not catch agent failures.

An agent can call the wrong tool, rely on the wrong context, skip a required approval, or produce a plausible but wrong answer, and still look healthy on infrastructure dashboards.

The result is silent breakage in production, where the system appears up while behavior is wrong.

The paper frames this as a three-way failure pattern that appears whenever People, Process, and Technology are not aligned.

A well-staffed team without an agent improvement process ships agents that break silently.

A rigorous process without adequate tooling creates manual overhead that stops scaling once trace volume and nesting grow.

Powerful technology in poorly structured teams produces fragmented and ungoverned systems.

Organizations also tend toward one of three structural extremes.

Over-centralization puts one team in charge of every agent, and delivery becomes a bottleneck.

Over-decentralization lets every team pick its own stack, and the result is sprawl, duplicated infrastructure, and ungoverned risk.

Engineer-only building leaves operators, analysts, and subject-matter experts outside the loop, so institutional knowledge stays trapped outside the agent.

The motivation is therefore to provide scaffolding that lets an evaluation-driven lifecycle run reliably inside an enterprise.

Manual review cannot keep up because agents produce vast amounts of behavioral data, while governance, security, FinOps, compliance, and interoperability must still hold as the portfolio scales.

## Main ideas

1. **Three Rings of builders with distributed governance.** Builders are organized into three concentric rings, with governance, security, and compliance baked into all three rings rather than parked in a separate review board. Shared infrastructure comes from the center, shared accountability is owned outward, and the center operates as an Agent Engineering Hub that spreads patterns and primitives through a train-the-trainer motion rather than acting as a gatekeeping committee. Early-journey teams collapse the first two rings into one while keeping the third ring distinct. The third ring of operators, analysts, and subject-matter experts is the underweighted lever, because the people who know what good looks like in the domain shape prompts and evaluations most effectively.

2. **Three Disciplines of hiring and reskilling.** Agent engineering is not one new role but three existing disciplines, each expanded. Product thinking specifies behavior through prompts and evaluations. Engineering builds tools, runtimes, human-in-the-loop pauses, and platform primitives. Data science builds harnesses, testing, monitoring, and error analysis for unpredictable systems. The prescription is to hire a small number of specialists to anchor new capabilities while systematically reskilling high-performing adjacent employees, supported by mandatory literacy, communities of practice, incentives for building, and a no-code-first policy under a defined risk threshold with a paved path to upgrade successful prototypes.

3. **The Agent Development Lifecycle as a continual evaluation-driven loop.** The lifecycle runs four sequenced phases per release, Build, Test, Deploy, and Monitor, plus continuous practices including Iterate and Govern. Every phase needs a primary discipline and a primary ring. Build chooses the right abstraction among frameworks for composition, runtimes for stateful multi-step execution with checkpointing and intervention, and harnesses for long-horizon autonomous work. Test, Deploy, and Monitor then enforce quality thresholds, durable execution, and production visibility before the loop repeats. Accelerating delivery itself depends on using agents to process behavioral data, because manual review does not scale.

4. **Evaluation and observability as the engine of improvement.** Test is the engine rather than a checkpoint. Datasets supply ground truth, owned as a framework by data science but contributed to most valuably by domain experts. Evaluators score runs against those datasets. Experiments compare prompt variants, models, retrieval strategies, and tool schemas side by side, while multi-turn simulations cover conversational settings. Monitor requires agent-specific traces and reasoning chains rather than only infrastructure metrics, with versioned prompts and context, sampled and synthetic datasets, and an observation-to-action discipline that clusters failures by pattern, traces them to root cause, fixes them, and verifies the fix before users are affected again.

5. **The integrated LangChain stack with Engine and SmithDB for continual learning.** Each process phase and governance concern gets a named enforcement point. LangGraph supplies durable stateful runtime, LangSmith Deployment and Sandboxes supply isolated execution, LangSmith observability with Chat and Insights turns traces into signal, Fleet supplies the no-code entry point on the same runtime and governance backbone, SmithDB supplies the trace-scale data layer, and Engine supplies automated iteration by clustering production issues, proposing grounded prompt, context, or code fixes, and generating the evaluators and dataset examples that prevent recurrence. Behavioral analysis over time surfaces drift, emerging use, and compliance effects into sprint planning, so every incident permanently strengthens the evaluation suite.

6. **Risk-tiered governance, FinOps, and vendor-neutral portability.** Governance scales controls to blast radius through a three-tier Agent Risk Taxonomy classified at design time during Build and re-evaluated on tool or model authorization change, with each tier inheriting the controls below. Every risk category maps to enforcement at the LLM Gateway, Tool Gateway, model allowlists, traces, evaluation, and human-in-the-loop interrupts. FinOps is anchored in the Gateway to manage continuous token consumption through budgets, routing, attribution, and tracking cost-per-correct-answer alongside accuracy, selecting the cheapest model that meets the quality bar. Standards alignment reuses the same taxonomy and audit evidence, while vendor independence enables rapid model switching, cheap-model routing with frontier-model high-stakes nodes, and cross-provider ensembles.

7. **A four-stage maturity journey across People, Process, and Technology together.** Maturity runs from Exploring to Building to Operating to Scaling, beginning with single-team prototyping, inconsistent tracing, and manual testing, and reaching organizational capability only through joint People, Process, and Technology moves at every transition rather than through technology alone. Unevenness is expected, such as strong observability with weak evaluations. Insights supports cold-start understanding, while Engine is the Scaling-stage capability that stretches limited central capacity while keeping wider rings engaged with production reality.

## How it works

Work starts in Build, where the team picks the cheapest abstraction that can carry the task.

Frameworks compose model calls, tools, prompts, retrieval, and structured outputs.

Runtimes add state, control flow, durability, branching, looping, pausing, and resuming for multi-step agents.

Harnesses add opinionated scaffolding for long-horizon autonomous work with skills, integrations, hooks, middleware, and filesystem support.

Test then gives a pass-or-fail signal against quality thresholds before promotion.

Datasets define ground truth, evaluators score runs, experiments compare alternatives side by side, and simulations exercise multi-turn behavior.

Deploy moves the promoted agent into a durable runtime with checkpointed state, so long-running agents survive infrastructure failures and resume from the last checkpoint.

Sensitive operations pause at human-in-the-loop checkpoints, code and filesystem access run in isolated sandboxes, behavior files live in a versioned Context Hub, and rollout advances gradually from a small canary to full traffic with monitoring at each stage.

Monitor watches actual behavior in production through full traces rather than infrastructure metrics alone.

When behavior drifts, the team runs Failure to root cause to fix to re-evaluate, clustering failures by pattern, tracing them to cause, applying a targeted fix, and verifying the fix holds.

Governance runs continuously across all of this, classifying each agent into a risk tier at design time, inheriting stronger controls at higher tiers, and enforcing them at gateways, allowlists, traces, evaluations, and interrupts.

FinOps runs at the model boundary, attributing cost by agent, team, and model, routing work to cheaper models where quality allows, and judging choices by cost per correct answer rather than raw token spend.

Underneath, SmithDB keeps deeply nested, multimodal, long-open traces queryable at scale, Engine turns those traces into weekly fixes and new regression evaluators, and Fleet lets non-engineers build on the same runtime and governance backbone so prototypes can graduate without being rebuilt.

## Evidence

The central-platform case is the clearest velocity story, with agent deployment time falling from three months of elapsed effort before the platform to one week after the platform was in place.

In the same organization, one production use case that had previously taken six months to reach production shipped in four days after the governed LangGraph and LangSmith foundation was available, a contrast of six months of calendar time before versus four days after.

That platform now lets a single engineer spin up a new production agent end to end, compared with the multi-person team effort previously needed for the same outcome.

Its production footprint stands at approximately fifty agents in production emitting three hundred thousand traces per week through LangSmith, compared with the earlier fragmented monitoring where telemetry was scattered across teams and frameworks.

That single observability standard was created by an enterprise-wide mandate requiring every production application to push telemetry to LangSmith, replacing framework-by-framework monitoring across LangGraph, CrewAI, LlamaIndex, OpenAI Agent Builder, and AgentCore with one shared standard.

Business impact follows the same before-and-after shape, with a manufacturing agent saving millions of dollars through rapid diagnosis of line stoppages compared with the slower manual diagnosis that let stoppages run longer.

An AI intake bot replaced a sixty-to-seventy question manual process previously managed by an external firm, a contrast of sixty to seventy manual questions before versus an automated intake flow after.

The internal multi-agent platform serves twenty thousand daily active users today, with an agent builder tool targeting rollout to fifty-six thousand employees, a contrast of twenty thousand current daily users versus fifty-six thousand targeted employees.

The governance-first telecommunications case shows the same model under stricter constraints, with a production enterprise-AI platform on LangChain, LangGraph, and LangSmith now serving over one hundred enterprise customers, compared with no shared production platform before the program, while operating across dozens of countries with different regulatory environments and strict data isolation between entities.

That provider is rolling out self-hosted LangSmith instances with governance, PII filtering, and access isolation built in from the start, compared with the common alternative of retrofitting governance after sprawl has already happened.

At the process level, Engine surfaces fifty or more actionable issues per month within hours of occurrence, compared with discovery after a customer complaint under manual review.

Teams operating Engine ship agent improvements weekly rather than monthly, a contrast of one-week cadence after Engine versus one-month cadence before, while catching regressions before they reach users rather than after users report them.

At scale, Engine replaces what would otherwise require two to three dedicated full-time engineers at roughly one-tenth the cost, a contrast of two to three full-time salaries before versus about one-tenth of that cost after.

That automation matters because iteration and governance often constitute more than eighty percent of agent funding, compared with less than twenty percent for initial build, so the dominant cost sits after deployment rather than before it.

Rollout discipline reflects the same caution, with gradual canary rollout starting at five to ten percent of traffic, then advancing through twenty-five percent, fifty percent, and seventy-five percent stages to full rollout, compared with an all-at-once release that would expose all users to the same defect.

Vendor neutrality is framed as offense rather than insurance, because a model twenty percent better on the team's own workload can land with only weeks of notice, compared with a slower procurement cycle that would leave the better model unused, and neutrality lets the team switch immediately, run a cheap model for routing with a frontier model for the high-stakes node, and use cross-provider ensembles and judges.

## How to apply it

Start with organization before tooling, and merge the first two builder rings if the program is early, while keeping domain operators distinct from platform and agent engineers.

Give that operator ring real authorship over prompts, datasets, and evaluators, because the people closest to the work define quality best, and back them with mandatory role-specific literacy, communities where working agents are shared, incentives that reward building, and a no-code-first path for low-risk automations with a paved upgrade to engineered agents.

Make evaluation continuous rather than a gate, curating datasets from production samples, synthetic generation, and manual curation, scoring with judges, deterministic validators, and human annotation, and running side-by-side experiments and multi-turn simulations before promotion.

Deploy on a durable runtime with checkpointing, human-in-the-loop pauses for sensitive steps, sandboxes for code and filesystem access, a versioned Context Hub separate from code, gradual canary expansion with monitoring at each stage, versioned deployments, and automatic rollback.

Close the loop as a first-class discipline by clustering production failures, finding root cause, fixing, generating a regression evaluator, and re-evaluating, on a weekly rhythm rather than waiting for complaints, using automated iteration to stretch limited central capacity.

Classify every agent into a risk tier at design time, re-evaluate on tool or model authorization change, inherit stronger controls upward, enforce at the model and tool boundaries with allowlists, redaction, traces, and interrupts, anchor FinOps at the same boundary with budgets, routing, and attribution, track cost per correct answer next to accuracy, reuse the taxonomy and audit trail for external standards, and stay portable across model providers, clouds, and orchestration layers so routing, models, and judges can change without rebuilding governance.
