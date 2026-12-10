[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Pass/fail signal against quality thresholds before promotion
**In one sentence:** Test gives a pass/fail signal against quality thresholds before promotion, then Deploy with version control, HITL and rollback, Monitor visibility into actual behavior, and a Failure → root cause → fix → re-evaluate loop in days not quarters keep agents improving, with iteration and governance as the dominant cost.
## Key points
- Test is framed as the engine of agent improvement: evaluation treated as a continuous practice rather than a deployment checkpoint is the single biggest differentiator between organizations that compound on AI investment and those that stall.
- Datasets are the ground truth for agent quality: the Data Science discipline owns the framework while Ring 3 SMEs are usually the most valuable contributors, and evaluators score agent runs against those datasets.
- Beyond static datasets, teams run experiments (prompt variants, models, retrieval strategies, tool schemas compared side by side) and simulations (multi-turn evals for conversational, voice, and support agents).
- Deploy requires a durable runtime with checkpointed state, human-in-the-loop checkpoints for sensitive operations, isolated sandboxes for code/filesystem access, a versioned Context Hub, and gradual rollout at 5–10%, then 25%, 50%, 75%, then full, each stage monitored before advancing.
- Monitor requires agent-specific traces and signals because standard metrics (latency, uptime, error rate) miss failures such as calling the wrong tool, relying on the wrong context, skipping a required approval, or producing a plausible-but-wrong answer.
- The operating loop is Failure → root cause → fix → re-evaluate, in days not quarters, run as a first-class discipline where production failures are clustered by pattern, traced to root cause, fixed, and verified before reaching users again.
- Iteration and governance often constitute more than 80% of agent funding, so deliberate automation of the observation-to-action loop (e.g. LangSmith Engine detecting recurring trace failures, diagnosing root cause, proposing a fix, and deploying a regression evaluator) is non-negotiable.
---
## Build: choosing the right abstraction
**Covers:** pp. 11–12, Build phase / abstraction choice

Get the abstraction wrong and the agent is harder to maintain than it should be; get it right and the team moves at the pace the rest of the framework demands.

| Abstraction | Example | Best for | Primary ring | What it provides |
|---|---|---|---|---|
| Frameworks | LangChain | Composing model calls, tools, prompts, retrieval, structured outputs | Ring 2 | The building blocks. Vendor-neutral integrations across the ecosystem |
| Runtimes | LangGraph | Stateful, multi-step agents with control flow, durability, human intervention, branching, looping, pausing, resuming | Ring 2 | The execution substrate. Graph-based state management with checkpointing |
| Harnesses | Deep Agents | Long-horizon autonomous workloads with skills, MCP integrations, hooks, middleware, filesystem support | Ring 1 or advanced Ring 2 | The opinionated scaffolding. Higher-level patterns for autonomous agents |

Ownership noted in chunk:

| Disciplines | Rings |
|---|---|
| Data Science + Product Thinking | Ring 2 owns; Ring 1 provides infra; Ring 3 contributes ground truth |
| Engineering | Ring 1 provides the runtime; Ring 2 operates the rollout |
| Data Science + Engineering | Ring 1 provides observability; Ring 2 watches; Ring 3 reports issues |
| All three disciplines | All three rings |

> "Iteration and governance often constitute more than 80% of agent funding, so a conscious and deliberate approach to automation is non-negotiable."

## Test in Depth
**Covers:** pp. 12–13, Section 4 Test in Depth

> "The Test phase is the engine of agent improvement. Evaluation is the most universally weak area in enterprise AI programs, and treating it as a continuous practice rather than a deployment checkpoint is the single biggest differentiator between organizations that compound on AI investment and those that stall."

- Dataset construction (Data Science + Ring 3 SMEs): datasets are the ground truth for agent quality; Ring 3 SMEs are usually the most valuable contributors, while the Data Science discipline owns the framework.
- Evaluator selection: evaluators score agent runs against the datasets.
- Experiments, simulations, and the iteration cycle: experiments compare prompt variants, models, retrieval strategies, and tool schemas side by side; simulations are multi-turn evals for conversational, voice, and support agents.

![Dataset construction diagram](images/source-p12-1.png)

![Evaluator selection diagram](images/source-p12-2.png)

## Closing the Loop: From Observation to Action
**Covers:** p. 13, Closing the Loop

> "Observability alone does not improve agents."

The value of traces, evals, and dashboards is only realized when teams can move quickly from signal to diagnosis to fix, repeatedly, at production pace. In practice the loop breaks not from lack of data but because interpreting data is slow, manual, and competes with building.

The pattern of teams shipping the best agents:

- Treat production failures as structured inputs to continuous improvement.
- Cluster failures by pattern, trace to root cause, propose a targeted fix, verify the fix holds before it reaches users again.
- Make this iteration cycle a first-class discipline, not an afterthought triggered by customer complaints.

> "As agent complexity and trace volume grow, running this loop by hand becomes the bottleneck."

Chunk states this cycle is what LangSmith Engine automates: it detects recurring failures in traces, diagnoses the root cause, proposes a fix, and deploys an evaluator to catch regressions, closing the loop the Data Science discipline runs by hand at lower maturity.

## Deploy, Monitor, and Govern
**Covers:** pp. 14–15, Section 5 Deploy, Monitor, and Govern

Deploy (Engineering · Ring 1 + Ring 2) — reliable execution environments, not just shipping code:

- Durable runtime with checkpointed state: long-running agents survive infrastructure failures and resume from the last checkpoint.
- Human-in-the-loop checkpoints for sensitive operations: the agent pauses, a human reviews and approves, the agent continues.
- Sandboxes for code writing and filesystem access: isolated execution that cannot escape its boundary.
- Context Hub for the behavior files that shape an agent (prompts, skills, policies, examples): versioned, environment-tagged, managed independently from agent code.
- Gradual rollout with canary at 5–10%, then 25%, 50%, 75%, then full, each stage monitored before advancing.

Monitor (Data Science + Engineering · Ring 1 + Ring 2 + Ring 3 feedback):

> "When a traditional application fails, you read a stack trace. When an agent fails, you need the reasoning chain."

That requires four kinds of production visibility (figure in source). Standard application metrics (latency, uptime, error rate) miss the agent-specific failures: the agent calling the wrong tool, relying on the wrong context, skipping a required approval step, or producing an answer that sounds plausible but is wrong.

![Production visibility diagram](images/source-p14-1.png)

Govern (Continuous · all rings):

- Governance is a continuous practice operating across Build, Test, Deploy, and Monitor at the same time.
- Three concerns matter most as the agent portfolio scales; each maps to a specific technology enforcement point in Part III.
- Per chunk: this is where the People → Process story hands off to Technology — every governance concern named here is enforced by a specific component of the LangChain stack in Part III.

## The LangChain Stack Supports Every Phase
**Covers:** pp. 15–17, Part III Section 6

The Agentic Operating Model is enabled by an integrated stack covering every phase of the ADLC and every governance concern; unlike point solutions, components are designed so each strengthens the others. The mapping from process to stack is direct (figures in source).

- Deep Agents (harness): structured planning, persistent memory, MCP integration, hooks, and middleware; use for long-horizon autonomous workloads.
- LangChain (framework): composes model calls, tools, prompts, retrieval, and structured outputs; 600+ integrations across providers, vector stores, and tools; use for RAG pipelines, integration glue, and as the composition layer inside more complex agents.
- LangGraph (runtime): state, control flow, durability, human intervention, branching, looping, pausing, resuming; use when the agent needs more than a linear chain.
- LangSmith Fleet (no-code): Ring 3 entry point; non-engineers describe behavior in natural language and the system produces a working agent; runs on the same runtime, observability, governance, and trace history as code-built agents, so a Fleet agent can be picked up and extended in LangGraph without losing context.
- Test substrate: LangSmith provides Evaluation (offline + online, LLM-as-judge, deterministic validators, human annotation queues), Prompt Management (versioned artifacts with audit trail and rollback), and Datasets (manual curation, production sampling, synthetic generation).
- Deploy substrate: LangSmith Deployment is the production runtime for stateful agents (durable execution, checkpointed state, horizontal scaling, thread management, versioned deployments, automatic rollback); LangSmith Sandboxes provide isolated execution for code generation/execution, filesystem access, and untrusted tool calls.
- Monitor substrate: LangSmith Observability traces every run automatically with full state and cost; trace volume compounds and each trace is heterogeneous and deeply nested, so volume and complexity compound into paralysis rather than analysis if left alone.
- Iterate substrate: actionable observability converting traces into signal rather than noise — Chat (interactive AI copilot for trace analysis and debugging) and Insights (automated pattern discovery clustering agent behavior, surfacing where the agent performs well versus poorly).

Pass/fail before promotion, live with version control / HITL / rollback, visibility into where behavior fails, and Failure → root cause → fix → re-evaluate in days not quarters are the headline operating commitments at the top of this chunk.

**Covers:** chunk 02-pass-fail-signal-against-quality-thresholds-befo, source pp. 11–17 (Build abstraction; Test in Depth; Closing the Loop; Deploy, Monitor, Govern; LangChain Stack); only claims present in the chunk; OCR artifacts preserved as read where ambiguous.
