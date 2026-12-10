# Pass/fail signal against quality thresholds before

Pass/fail signal against
quality thresholds before
promotion

Agent live with version
control, HITL, and rollback

Visibility into actual
behavior and where it fails

Failure → root cause → fix →
re ~~-~~ evaluate, in days not
quarters

|Data Science + Product<br>Thinking|Ring 2 owns; Ring 1 provides<br>infra; Ring 3 contributes<br>ground truth|
|---|---|
|Engineering|Ring 1 provides the runtime;<br>Ring 2 operates the rollout|
|Data Science + Engineering|Ring 1 provides observability;<br>Ring 2 watches; Ring 3 reports<br>issues|
|All three disciplines|All three rings|

![](../images/source-p11-2.png)

Iteration and governance often constitute more than 80% of agent funding, so a conscious and deliberate approach to
automation is non ~~-~~ negotiable.

Bu ~~i~~ ld: choos ~~i~~ ng the r ~~i~~ ght abstract ~~i~~ on

The Build phase opens with a choice of abstraction level. Get this wrong and the agent is harder to maintain than it should
be. Get it right and the team moves at a pace that matches the cadence the rest of the framework demands.

Abstraction

Frameworks (e.g.,
[LangCha](https://www.langchain.com/langchain) ~~i~~ n)

Runt ~~i~~ mes (e.g.,
[LangGraph)](https://www.langchain.com/langgraph)

Harnesses (e.g.,
[Deep Agents)](https://www.langchain.com/deep-agents)

Best for

Composing model calls, tools,
prompts, retrieval, structured
outputs

Primary ring

Ring 2

What it provides

The building blocks. Vendor ~~-~~
neutral integrations across
the ecosystem

The execution substrate.
Graph ~~-~~ based state management
with checkpointing

The opinionated scaffolding.
Higher ~~-~~ level patterns for
autonomous agents

|Stateful, multi-step agents with<br>control flow, durability, human<br>intervention, branching, looping,<br>pausing, resuming|Ring 2|
|---|---|
|Long~~-~~horizon autonomous workloads<br>with skills, MCP integrations,<br>hooks, middleware, flesystem|Ring 1 or<br>advanced Ring 2|
|support||

![](../images/source-p11-3.png)

11

THE AGENTIC OPERATING MODEL • 12

#### 4. Test i n Depth

The Test phase is the engine of agent improvement. Evaluation is the most universally weak area in enterprise AI
programs, and treating it as a continuous practice rather than a deployment checkpoint is the single biggest
differentiator between organizations that compound on AI investment and those that stall.

Dataset construct ~~i~~ on (Data Sc ~~i~~ ence + R ~~i~~ ng 3 SMEs)

Datasets are the ground truth for agent quality. Ring 3 SMEs are usually the most valuable contributors, while
the Data Science discipline owns the framework.

![](../images/source-p12-1.png)

Evaluator select ~~i~~ on

Evaluators score agent runs against the datasets.

![](../images/source-p12-2.png)

12

THE AGENTIC OPERATING MODEL • 13

Exper ~~i~~ ments, s ~~i~~ mulat ~~i~~ ons, and the ~~i~~ terat ~~i~~ on cycle

Beyond static datasets, the Test phase includes experiments (prompt variants, models, retrieval strategies, tool schemas
compared side by side) and simulations (multi ~~-~~ turn evals for conversational, voice, and support agents).

![](../images/source-p13-1.png)

![](../images/source-p13-2.png)

[This cycle is what LangSmith Engine (Section 6) automates. Engine detects recurring failures in traces, diagnoses the root](https://docs.langchain.com/langsmith/engine)
cause, proposes a fx, and deploys an evaluator to catch regressions, closing the loop the Data Science discipline runs by
hand at lower maturity stages.

Clos ~~i~~ ng the Loop: From Observat ~~i~~ on to Act ~~i~~ on

Observability alone does not improve agents. The value of traces, evals, and dashboards is only realized when teams can
move quickly from signal to diagnosis to fix, and do so repeatedly, at the pace production demands. In practice, this loop
breaks down not because teams lack data, but because the work of interpreting that data is slow, manual, and competes
with the work of building.

The teams shipping the best agents have found ways to make this iteration cycle a first ~~-~~ class discipline, not an
afterthought triggered by customer complaints. They treat production failures as structured inputs to a continuous
improvement process: clustering them by pattern, tracing them to root cause, proposing a targeted fix, and verifying the
fix holds before it reaches users again. The faster and more reliably a team can run this loop, the better their agents
become.

As agent complexity and trace volume grow, running this loop by hand becomes the bottleneck. The natural next step is to
ask: what parts of this cycle can be systematized, accelerated, or automated entirely, and what would that unlock for the
teams responsible for agent quality?

13

THE AGENTIC OPERATING MODEL • 14

#### 5. Deploy, Mon i tor, and Govern

Deploy (Eng ~~i~~ neer ~~i~~ ng · R ~~i~~ ng 1 + R ~~i~~ ng 2)

The Deploy phase is about reliable execution environments, not just shipping code.

Durable runtime with checkpointed state. Long ~~-~~ running agents survive infrastructure failures and resume
from the last checkpoint.

Human ~~-~~ in ~~-~~ the ~~-~~ loop checkpoints for sensitive operations. The agent pauses, a human reviews and approves, the
agent continues.

[Sandboxes for code writing and filesystem access. Isolated execution that cannot escape its boundary.](https://blog.langchain.com/introducing-langsmith-sandboxes-secure-code-execution-for-agents/)

[Context Hub for the behavior files that shape an agent (prompts, skills, policies, examples). Versioned,](https://www.langchain.com/blog/introducing-context-hub)
environment ~~-~~ tagged, managed independently from agent code.

Gradual rollout with canary at 5 ~~–~~ 10%, then 25%, 50%, 75%, then full, each stage monitored before advancing.

Mon ~~i~~ tor (Data Sc ~~i~~ ence + Eng ~~i~~ neer ~~i~~ ng · R ~~i~~ ng 1 + R ~~i~~ ng 2 + R ~~i~~ ng 3 feedback)

When a traditional application fails, you read a stack trace. When an agent fails, you need the reasoning chain. That
requires four kinds of production visibility:

![](../images/source-p14-1.png)

Standard application metrics (latency, uptime, error rate) miss the agent ~~-~~ specific failures: the agent calling the wrong tool,
relying on the wrong context, skipping a required approval step, or producing an answer that sounds plausible but is wrong.
These failures are invisible without agent ~~-~~ specific traces and signals.

14

THE AGENTIC OPERATING MODEL • 15

Govern (Cont ~~i~~ nuous · all r ~~i~~ ngs)

Governance is a continuous practice that operates across Build, Test, Deploy, and Monitor at the
same time. Three concerns matter most as the agent portfolio scales. Each maps to a specific
technology enforcement point in Part III.

![](../images/source-p15-1.png)

This is where the People → Process story hands off cleanly to Technology: every governance concern named here is
enforced by a specific component of the LangChain stack in Part III.

Part III · Technology
#### 6. The LangCha i n Stack Supports Every Phase

The Agentic Operating Model is
enabled by an integrated stack
covering every phase of the
ADLC and every governance
concern from Part II.

Unlike point solutions that solve
one problem in isolation, the
components are designed so
each strengthens the others.

15

![](../images/source-p15-2.png)

THE AGENTIC OPERATING MODEL • 16

The mapping from process to stack is direct:

![](../images/source-p16-1.png)

![](../images/source-p16-2.png)

Bu ~~i~~ ld: framework, runt ~~i~~ me, harness, no ~~-~~ code

The four abstractions introduced in Section 3 are concrete products in the stack:

Deep Agents (harness) adds structured planning, persistent memory, MCP integration, hooks, and middleware. Use it for
long ~~-~~ horizon autonomous workloads.

LangChain (framework) composes model calls, tools, prompts, retrieval, and structured outputs. 600+ integrations across
providers, vector stores, and tools. Use it for RAG pipelines, integration glue, and as the composition layer inside more
complex agents.

LangGraph (runtime) provides state, control flow, durability, human intervention, branching, looping, pausing, resuming. Use
it when the agent needs more than a linear chain.

LangSmith Fleet (no ~~-~~ code) is the Ring 3 entry point. Non ~~-~~ engineers describe the agent's behavior in natural language and
the system produces a working agent. It runs on the same runtime, observability, governance, and trace history as code ~~-~~
built agents, so a Fleet agent can be picked up and extended in LangGraph without losing context.

16

THE AGENTIC OPERATING MODEL • 17

Test: evaluat ~~i~~ on and datasets

[LangSm](https://www.langchain.com/langsmith-platform) ~~i~~ th ~~i~~ s where the ~~i~~ nner loop of the ADLC l ~~i~~ ves. For the Test phase ~~i~~ t prov ~~i~~ des Evaluat ~~i~~ on (offl ~~i~~ ne + onl ~~i~~ ne, LLM ~~-~~ as ~~-~~
~~j~~ udge, determ ~~i~~ n ~~i~~ st ~~i~~ c val ~~i~~ dators, human annotat ~~i~~ on queues), Prompt Management (vers ~~i~~ oned art ~~i~~ facts w ~~i~~ th aud ~~i~~ t tra ~~i~~ l and
rollback), and Datasets (manual curat ~~i~~ on, product ~~i~~ on sampl ~~i~~ ng, synthet ~~i~~ c generat ~~i~~ on). Test ~~i~~ s covered ~~i~~ n depth ~~i~~ n Sect ~~i~~ on
4; here ~~i~~ t ~~i~~ s the evaluat ~~i~~ on substrate the rest of the stack bu ~~i~~ lds on.

Deploy: LangSm ~~i~~ th Deployment and Sandboxes

LangSm ~~i~~ [th Deployment](https://www.langchain.com/langsmith/deployment) ~~i~~ s the product ~~i~~ on runt ~~i~~ me for stateful agents: durable execut ~~i~~ on, checkpo ~~i~~ nted state, hor ~~i~~ zontal
scal ~~i~~ ng, thread management, vers ~~i~~ oned deployments, automat ~~i~~ c rollback. Observab ~~i~~ l ~~i~~ ty, evaluat ~~i~~ on, and deployment
un ~~if~~ ed ~~i~~ n a s ~~i~~ ngle platform.

LangSm ~~i~~ [th Sandboxes prov](https://www.langchain.com/langsmith/sandboxes) ~~i~~ de ~~i~~ solated execut ~~i~~ on env ~~i~~ ronments for the r ~~i~~ sk ~~i~~ er parts of agent work: code generat ~~i~~ on and
execut ~~i~~ on, ~~f~~ lesystem access, untrusted tool calls. A sandbox cannot escape ~~i~~ ts boundary, wh ~~i~~ ch ~~i~~ s what makes T ~~i~~ er 2 and
T ~~i~~ er 3 agents (the r ~~i~~ sk t ~~i~~ ers de ~~f~~ ned ~~i~~ n Sect ~~i~~ on 7) deployable at all w ~~i~~ thout tak ~~i~~ ng on unbounded blast rad ~~i~~ us.

Mon ~~i~~ tor: observab ~~i~~ l ~~i~~ ty

Once an agent ~~i~~ s l ~~i~~ ve, LangSm ~~i~~ th Observab ~~i~~ l ~~i~~ ty traces every run automat ~~i~~ cally w ~~i~~ th full state and cost. Observab ~~i~~ l ~~i~~ ty alone
~~i~~ s not enough. Most enterpr ~~i~~ ses arr ~~i~~ ve at LangSm ~~i~~ th for observab ~~i~~ l ~~i~~ ty, but observab ~~i~~ l ~~i~~ ty ~~i~~ s ~~j~~ ust the start of agent
~~i~~ mprovement. The harder problem appears once traces are flow ~~i~~ ng: trace volume compounds, and each trace ~~i~~ s
heterogeneous and deeply nested. Left alone, that volume and complex ~~i~~ ty compounds ~~i~~ nto a source of paralys ~~i~~ s rather
than analys ~~i~~ s.

Iterate: act ~~i~~ onable observab ~~i~~ l ~~i~~ ty

The ~~i~~ terat ~~i~~ on layer ~~i~~ s how LangCha ~~i~~ n del ~~i~~ vers act ~~i~~ onable observab ~~i~~ l ~~i~~ ty, act ~~i~~ vely convert ~~i~~ ng traces ~~i~~ nto s ~~i~~ gnal rather than
no ~~i~~ se. Three components do that work on top of the LangSm ~~i~~ th substrate:

[Chat: an](https://docs.langchain.com/langsmith/polly) ~~i~~ nteract ~~i~~ ve AI cop ~~i~~ lot for trace analys ~~i~~ s and debugg ~~i~~ ng, used by the Data Sc ~~i~~ ence and Eng ~~i~~ neer ~~i~~ ng

d ~~i~~ sc ~~i~~ pl ~~i~~ nes dur ~~i~~ ng fa ~~i~~ lure ~~i~~ nvest ~~i~~ gat ~~i~~ on, serv ~~i~~ ng as both a peer and an a ~~i~~ d.

Insi ~~g~~ [hts](https://docs.langchain.com/langsmith/insights) : automated pattern d ~~i~~ scovery that clusters agent behav ~~i~~ or, surfaces where the agent performs well versus
