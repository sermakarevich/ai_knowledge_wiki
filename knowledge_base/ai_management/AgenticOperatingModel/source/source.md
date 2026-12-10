# ![](../images/source-p1-1.png)
Source: /Users/sergii_makarevych/Downloads/The Agentic Operating Model.pdf
Kind: pdf
Fetched: 2026-12-10T16:37:22.221833+00:00
Tool: pdfparse

![](../images/source-p1-1.png)
###### Aligning People, Process, and Technology for Production AI at Scale



![](../images/source-p1-2.png)

![](../images/source-p1-3.png)















EBOOK • 01

## Table of Contents



0.0


1.0



Foreword


Part I · People


1. The Three Rings: Who Builds, Who Adopts


2. The Three Disciplines: Hire and Reskill



2.0 Part II · Process


3. The Agent Development Lifecycle


4. Test in Depth


5. Deploy, Monitor, and Govern


3.0 Part III · Technology


6. The LangChain Stack Supports Every Phase


4.0 Part IV · Cross ~~-~~ cutting Concerns


7. The Agentic Risk Taxonomy


8. FinOps for Agentic Workloads


9. Standards Alignment


10. Independence Across People, Process, and Technology


5.0 Part V · Journey


11. The Maturity Journey


12. In Practice


13. Critical Success Factors


Conclusion



THE AGENTIC OPERATING MODEL • TOC


3


5


5


8


10


10


12


14


15


15


19


20


21


22
22


23


23


26


27


28


02

THE AGENTIC OPERATING MODEL • 03

### Foreword


Agents are moving from prototypes to production today. They handle customer interactions, automate workflows,
and drive measurable business outcomes.


But the teams building the best agents are not following the traditional software development lifecycle. Unlike
traditional software, agents are non ~~-~~ deterministic, stateful, and dependent on models, prompts, and tools that change
without warning. The engineering playbooks enterprises have relied on to build and operate software for decades do
not translate.


The pace of change in AI also requires a different approach and mindset across the organization, both bottom ~~-~~ up
and top ~~-~~ down.


The trad ~~i~~ t ~~i~~ onal development playbook does not ~~f~~ it


A well ~~-~~ staffed team with no agent improvement process ships agents that break silently. A rigorous process with
inadequate tooling creates manual overhead that stops scaling. Powerful technology in poorly structured teams
produces fragmented, ungoverned systems.


Traditional software is deterministic. Unit tests validate logic, CI/CD enforces gates, monitoring alerts on exceptions
that should not happen. Agents break every one of these assumptions:



![](../images/source-p3-1.png)









The last row in the table above is the one most enterprises underweight. ML used to be the province of a narrow elite
of ML engineers and data labelers. Agents have widened the aperture: anyone who can write a prompt, define an
evaluation, or wire a tool can meaningfully shape an agent. AI fluency, not engineering headcount, is the new
bottleneck.



03

THE AGENTIC OPERATING MODEL • 04


The Agent ~~i~~ c Operat ~~i~~ ng Model


[We recently introduced the Agent Development Lifecycle (ADLC), a continual product development process for building](https://www.langchain.com/blog/the-agent-development-lifecycle)
reliable agents. This whitepaper introduces The Agentic Operating Model (AOM): a single operating model that
aligns People, Process, and Technology so an enterprise can build, test, deploy, monitor, govern, and continuously improve
agent systems at scale.


The Agentic Operating Model is the scaffolding that lets the LangSmith ~~-~~ enabled ADLC run reliably inside an enterprise.
Because the models, tools, and frameworks beneath every agent change constantly, neutrality and vendor
independence are a design requirement rather than an afterthought.


And most importantly, agents produce vast amounts of behavioral data, with the improvement opportunities buried inside
that data. Manually reviewing agent behavior is not feasible, so accelerating agent delivery is itself contingent on using
agents.


Three principles shape the AOM:



![](../images/source-p4-1.png)







Three vertical pillars (People, Process, Technology) intersect with the cross ~~-~~ cutting concerns
(Governance, Security, FinOps, Compliance, Interoperability). Each pillar is necessary; the model works only when
all are aligned.


What th ~~i~~ s document covers



![](../images/source-p4-2.png)







04

THE AGENTIC OPERATING MODEL • 05


Part I · People
#### 1. The Three Rings: Who Builds, Who Adopts


The most common organizational failure in enterprise AI
programs is going to an extreme.



Too centralized: one team builds all agents and
delivery becomes a bottleneck.


Too decentralized: every team picks their own stack,
and the result is sprawl, duplicated infrastructure,
and ungoverned risk.


Too engineer ~~-~~ only: the people closest to the work
(operators, analysts, SMEs) never participate in
agent creation, and the organization’s
institutionalknowledge stays trapped outside the
loop.


The Agentic Operating Model resolves all three by
organizing builders into three concentric rings, with
governance distributed across them rather than
parked in a separate review board.



![](../images/source-p5-1.png)





![](../images/source-p5-2.png)











05

THE AGENTIC OPERATING MODEL • 06


Governance, security and compliance are a set of responsibilities baked into all three rings, with shared infrastructure
provided by Ring 1 and shared accountability owned by Rings 2 and 3.


Start small and scale


Not all organizations and teams require clear distinctions between platform and agent engineering teams at the
beginning of their agent engineering journey. In this world, it helps to collapse Rings 1 and 2 into a single ring,
while Ring 3 remains distinct.


As agent adoption increases across teams, an organic distinction between Rings 1 and 2 will emerge to maintain
agility and scale.


For the remainder of this document, merge Rings 1 and 2 if you are early in your agent journey.



![](../images/source-p6-1.png)

![](../images/source-p6-2.png)









Why R ~~i~~ ng 3 ~~i~~ s the underwe ~~i~~ ghted lever


Most enterprise AI strategies have a serious Ring 1 plan and a workable Ring 2 plan. Ring 3 is where they fall short,
and it is also where the largest fraction of the workforce sits.


In classical ML, the answer to "who builds the model?" was a small team of specialists. With agents, the answer
changes. The people who know what good looks like in the domain are no longer separate from the people who can
shape the agent. A claims adjuster who has handled a thousand claims can write the prompt that handles the next
thousand better than a prompt engineer who has handled none. A support lead who has triaged ten thousand tickets
can define the eval that matters more accurately than a data scientist who is two steps removed.



06

THE AGENTIC OPERATING MODEL • 07


No ~~-~~ [code surfaces like LangSmith Fleet (LangChain's natural](https://www.langchain.com/langsmith/fleet) ~~-~~ language agent builder, covered in Part III) make it easy to
create prototypes and internal agents, often for productivity and collaboration. A non ~~-~~ engineer describes the agent's
behavior in natural language, and the system produces a working agent that runs on the same runtime, observability, and
governance backbone as a code ~~-~~ built one.


This changes what an enterprise must invest in:



![](../images/source-p7-1.png)





AI fluency is the new spreadsheet. Treating it as a specialist skill is the most predictable way to be
overtaken by an organization that treats it as a baseline.


The Agent Eng ~~i~~ neer ~~i~~ ng Hub, not a gatekeep ~~i~~ ng comm ~~i~~ ttee


The three ~~-~~ ring pattern operates as an Agent Engineering Hub. When present, Ring 1 produces patterns, primitives, and
reference implementations, then spreads them outward through Rings 2 and 3. It should not be a review board that
approves or denies use cases. Gatekeeping is top ~~-~~ down and slow, while a hub is collaborative and multiplies enablement.
Think of it as a train ~~-~~ the ~~-~~ trainer pattern adapted for agent engineering, extended one ring further to include the people
who do the work the agents are automating.


Governance, secur ~~i~~ ty and compl ~~i~~ ance


Three functions share governance accountability. They are usually not three separate teams.

Who typically owns it



![](../images/source-p7-2.png)





Existing security and compliance functions do not need to be replaced. They need AI ~~-~~ specific awareness around new threat
vectors: prompt injection, token leakage through chat surfaces, context ~~-~~ window data exfiltration. Part IV returns to how
governance is enforced through the technology pillar.


07

THE AGENTIC OPERATING MODEL • 08

#### 2. The Three Disciplines: Hire and Reskill


Building an agent ~~-~~ capable organization does not require replacing existing talent. It requires hiring a small number of
specialists to anchor new capabilities, and systematically reskilling high ~~-~~ performing employees in adjacent disciplines.


[Agent engineering is not one new role. It is three existing disciplines, each expanded. This framing, drawn from LangChain's](https://www.langchain.com/blog/agent-engineering-a-new-discipline)
[overview of agent engineering as a new discipline, clarifies who you actually hire, who you reskill, and how those people ft](https://www.langchain.com/blog/agent-engineering-a-new-discipline)
into the ADLC in Part II.


D ~~i~~ sc ~~i~~ pl ~~i~~ ne 1 · Product Th ~~i~~ nk ~~i~~ ng


Defining what the agent should do, writing the prompts that drive its behavior (often thousands of lines), and writing the
evaluations that say whether it is actually working. Think of this as product management with a wider surface area, where
behavior is specified in the artifact that drives the behavior rather than in a separate spec document.



![](../images/source-p8-1.png)

D ~~i~~ sc ~~i~~ pl ~~i~~ ne 2 · Eng ~~i~~ neer ~~i~~ ng


Building the tools the agent calls, the runtime that executes it durably, the human ~~-~~ in ~~-~~ the ~~-~~ loop pauses that keep it safe, and
the platform primitives the rest of the organization builds on. Think of this as software engineering with a wider surface area,
covering state, memory, tool orchestration, non ~~-~~ deterministic debugging, and sandboxing. Responsibility for implementing
agents’ performance improvements is owned primarily by engineers.



![](../images/source-p8-2.png)







D ~~i~~ sc ~~i~~ pl ~~i~~ ne 3 · Data Sc ~~i~~ ence


Building the systems that measure agent performance: evaluation harnesses, A/B testing, monitoring, and error analysis on
production traces. Think of this as data science applied to reliability metrics for unpredictable systems, not standard
statistical analysis on tidy datasets. This skillset is often in high demand, and in a world of agents that emit millions of traces
it requires dedicated focus. Continuous ~~-~~ improvement agents that quantify and iterate on other agents’ performance are a
key force ~~-~~ multiplier for these teams.



![](../images/source-p8-3.png)







08

THE AGENTIC OPERATING MODEL • 09



What to h ~~i~~ re vs resk ~~i~~ ll, by d ~~i~~ sc ~~i~~ pl ~~i~~ ne



![](../images/source-p9-1.png)







Adopt ~~i~~ on ~~i~~ s the mult ~~i~~ pl ~~i~~ er


The three disciplines describe who builds, while adoption fluency tells you whether the rest of the org gets value from
what gets built. An enterprise that hires brilliant agent engineers and never trains the rest of the workforce has built a
Formula 1 car and forgotten to teach anyone to drive. Programs that work tend to share a few features:


Mandatory AI literacy training for every employee, with role ~~-~~ specific tracks.


Internal communities of practice where Ring 3 builders share working agents
and ask Ring 2 teams for help.


Recognition and incentives that reward agent building, not just agent
consumption.


A no ~~-~~ code ~~-~~ first policy for new automations under a defined risk threshold,
with a paved path to upgrade into Ring 2 if the agent grows.


The three disciplines from this section now map directly onto the Agent Development Lifecycle in Part II. Each phase of
the ADLC has a primary discipline and a primary ring. The Agentic Operating Model only works when the right
combination shows up at the right phase.



09

THE AGENTIC OPERATING MODEL • 10


Part II · Process

#### 3. The Agent Development Lifecycle


Traditional software follows a predictable arc: define requirements, build, test, ship. The Agent Development
Lifecycle (ADLC) is different. The cycle is shorter, continuous, and driven by evaluation rather than specs.


The lifecycle is four phases plus two continuous practices. The phases are sequenced for any single agent
release. The continuous practices run across all phases all the time.


Sk ~~i~~ lls × phases: who shows up where


Every phase requires a primary discipline (Section 2) and a primary ring (Section 1). The Agentic Operating
Model fails when a phase runs without one of these.


10



![](../images/source-p10-1.png)

THE AGENTIC OPERATING MODEL • 11



![](../images/source-p11-1.png)

















Test


Deploy


Mon ~~i~~ tor


Iterate
(cont ~~i~~ nuous)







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

poorly, and most ~~i~~ mportantly, shows behav ~~i~~ oral dr ~~i~~ ft over t ~~i~~ me. It ~~i~~ s ~~i~~ nstrumental ~~i~~ n uncover ~~i~~ ng emerg ~~i~~ ng user behav ~~i~~ or
or the ~~i~~ mpact of chang ~~i~~ ng compl ~~i~~ ance controls. Agent teams can compress the analys ~~i~~ s phase and d ~~i~~ rectly leverage
these ~~i~~ ns ~~i~~ ghts ~~i~~ nto the ~~i~~ r spr ~~i~~ nt plann ~~i~~ ng r ~~i~~ tuals.


LangSmit ~~[h](https://docs.langchain.com/langsmith/engine)~~ Engi ~~n~~ e : ~~i~~ s the agent that runs the ~~i~~ terat ~~i~~ on cycle on your behalf. Where a human spends hours s ~~i~~ ft ~~i~~ ng

through traces to ~~f~~ ind fa ~~i~~ lures, Eng ~~i~~ ne automat ~~i~~ cally clusters product ~~i~~ on ~~i~~ ssues by sever ~~i~~ ty and root cause, surfac ~~i~~ ng
50 or more act ~~i~~ onable ~~i~~ ssues per month w ~~i~~ th ~~i~~ n hours of them occurr ~~i~~ ng, not after a customer compla ~~i~~ nt.


Once ~~i~~ ssues are ~~i~~ dent ~~if~~ ied, Eng ~~i~~ ne doesn't stop at d ~~i~~ agnos ~~i~~ s. It proposes targeted ~~f~~ ixes (a prompt ed ~~i~~ t, a Context Hub
update, or a code PR), each grounded d ~~i~~ rectly ~~i~~ n the traces that revealed the problem. It s ~~i~~ multaneously generates the
evaluators and dataset examples needed to prevent that class of fa ~~i~~ lure from return ~~i~~ ng, turn ~~i~~ ng every product ~~i~~ on
~~i~~ nc ~~i~~ dent ~~i~~ nto a permanent ~~i~~ mprovement to your eval su ~~i~~ te. Eng ~~i~~ ne ~~i~~ s what lets the Data Sc ~~i~~ ence d ~~i~~ sc ~~i~~ pl ~~i~~ ne scale beyond
what a human team can rev ~~i~~ ew by hand. It ~~i~~ s the Agent ~~i~~ c Operat ~~i~~ ng Model's "Stage 4 / Scal ~~i~~ ng" capab ~~i~~ l ~~i~~ ty turned ~~i~~ nto a
product.


17

THE AGENTIC OPERATING MODEL • 18


The compounding effect is significant. Teams operating Engine ship agent improvements weekly rather than monthly,
catch regressions before they reach users, and redirect engineering time from reactive debugging toward building new
capabilities. At scale, Engine replaces what would otherwise require 2 ~~–~~ 3 dedicated engineers working full ~~-~~ time, at
roughly one ~~-~~ tenth the cost.


Together they show up throughout your journey.


Solving the cold start: Insights gives a team its first plain ~~-~~ English read on how an agent is actually being used, and Engine
provides the practical substrate to start running the ADLC in earnest.


Sustaining and scaling: strategic use of Insights reports keeps Rings 2 and especially 3 engaged with production reality,
while Engine stretches the limited capacity of Ring 1 and Ring 2 much further.


All of this continual learning requires complex operations over traces at scale, which is why SmithDB sits underneath it. It is
LangChain's bet that long ~~-~~ term continual learning, agents improving agents, demands purpose ~~-~~ built infrastructure, so
these tools stay durable as the trace corpus grows.


Sm ~~i~~ thDB: the data layer


SmithDB is the purpose ~~-~~ built distributed database that powers LangSmith's observability, and serves both human and
agent consumers. Engineered in Rust on Apache DataFusion and Vortex, it is designed for the shape of agent telemetry
that general ~~-~~ purpose databases handle slowly and expensively: deeply nested traces with hundreds of spans, multi ~~-~~
modal payloads, and long ~~-~~ open spans that arrive in pieces over hours.


The practical effect: slow observability is itself a bottleneck in the agent development loop. SmithDB makes the queries
that loop depends on fast enough to use continuously, instead of as afte ~~r-~~ the ~~-~~ fact reviews.



![](../images/source-p18-1.png)













SmithDB powers high ~~-~~ volume organizations like Clay, Vanta, Unify, and Cogent Security.


Beyond the speed, SmithDB is where the artifacts of the Agentic Operating Model accumulate over time: every trace,
evaluation, annotation, and dataset. By collecting, evaluating, and annotating traces today, an enterprise is curating the
data that will shape future agents. Explicit examples of what "good" and "bad" look like will always matter in AI and ML
system design.



18

THE AGENTIC OPERATING MODEL • 19


Govern: LangSm ~~i~~ th LLM Gateway


The LangSmith LLM Gateway is the centralized enforcement point for everything that crosses an LLM boundary. Rather
than distributing API keys, spend rules, and PII controls across every agent and every team, the Gateway concentrates
them at the model boundary.



![](../images/source-p19-1.png)















The Gateway is where the governance commitments from Sections 1 ~~–~~ 5 become enforced in practice. Sections 7 and 8
return to it as the anchor for both governance and FinOps.


Part IV - Cross ~~-~~ cutt ~~i~~ ng Concerns


Governance, security, FinOps, compliance, and interoperability are not a separate workstream. They are how the People
commitments (who owns what) and the Process commitments (what gets checked when) become enforceable through
the Technology stack.


This part covers them through four lenses: a risk taxonomy that scales controls to each agent's blast radius (Section 7),
FinOps for token ~~-~~ based, multi ~~-~~ model workloads (Section 8), standards alignment for the regulations you must already
answer to (Section 9), and vendor independence that keeps interoperability open across all three pillars (Section 10).


Security and compliance do not get standalone sections because they run through all four, enforced at the LLM
Gateway, the risk tiers, and the audit trail rather than bolted on separately.



19

THE AGENTIC OPERATING MODEL • 20

#### 7. The Agent i c R i sk Taxonomy


As agents move from read ~~-~~ only retrieval to taking actions, governance becomes as critical as agent logic. The Agentic
Operating Model classifies every agent into one of three tiers, with controls scaled to the tier. Classification is a Product
Thinking + Engineering activity that happens at design time during Build, and is re ~~-~~ evaluated whenever tool or model
authorization changes. Each tier inherits the controls of the one below it.



![](../images/source-p20-1.png)









R ~~i~~ sk categor ~~i~~ es: software vs. agents



![](../images/source-p20-2.png)

















LLM Gateway PII /
secrets redaction


Tool Gateway, LLM Gateway
model allowlists


LangSmith + SmithDB


LLM Gateway


Evaluation + HITL (LangGraph
interrupts)



Goal al ~~i~~ gnment





|Direct DB access|Context window leakage,<br>retrieval over-permissioning|
|---|---|
|API auth<br>checks|Tool access control, model<br>allowlisting|
|Transaction logs|Full agent decision trace with<br>reasoning|
|Infrastructure spend<br>N/A|Token budgets, model routing, per~~-~~<br>agentFinOps<br>Goal misspecifcation, reward hacking,|


scope creep











20

THE AGENTIC OPERATING MODEL • 21


Every risk category has a named enforcement point in the stack. Governance commitments without enforcement points
become principle without practice.

#### 8. F i nOps for Agent i c Workloads


FinOps for agents is the most universally absent capability in enterprise AI programs. Agent systems consume tokens
continuously, call multiple models per interaction, and run in long ~~-~~ lived background processes. Without an explicit
operating model for cost, agentic workloads silently destroy unit economics.


FinOps in the Agentic Operating Model is anchored in the LangSmith LLM Gateway (Section 6). Every cost lever and every
attribution dimension is enforced there.


The three cost levers



![](../images/source-p21-1.png)











Cost attr ~~i~~ but ~~i~~ on as the foundat ~~i~~ on



![](../images/source-p21-2.png)







The right model is the cheapest model that meets the quality bar, not the most capable one available. Cost ~~-~~ pe ~~r-~~
correct ~~-~~ answer should be tracked alongside accuracy.



21

THE AGENTIC OPERATING MODEL • 22

#### 9. Standards Alignment


The Agentic Operating Model is designed to be compatible with the major external guidelines and regulations an enterprise
must already answer to. The Risk Taxonomy (Section 7) maps to the risk classification each requires; the LLM Gateway,
SmithDB, and audit logging produce the evidence.



![](../images/source-p22-1.png)








#### 10. Independence Across People, Process, and Technology

Single ~~-~~ vendor agent platforms look fast on day one and expensive on day 365. Agents that run on proprietary runtimes, store
prompts in proprietary registries, and emit traces in proprietary formats are agents you cannot move. The Agentic Operating
Model treats vendor independence as a design requirement across all three pillars.


Three r ~~i~~ sks of s ~~i~~ ngle ~~-~~ vendor lock ~~-i~~ n



![](../images/source-p22-2.png)















22

THE AGENTIC OPERATING MODEL • 23



What keeps each p ~~i~~ llar portable



![](../images/source-p23-1.png)



Neutral ~~i~~ ty ~~i~~ s offense, not ~~j~~ ust defense


The best model shifts fast: one 20% better on your workload can land with weeks of notice. Neutrality lets you switch to it
immediately, run a cheap model for routing and a frontier model for the high ~~-~~ stakes node, and use cross ~~-~~ provider ensembles
and judges. It captures upside from a rapidly improving market, not just insurance against lock ~~-~~ in. LangChain's stack is
designed to coexist with whichever model providers, cloud agent platforms, and orchestration ecosystems the enterprise
already uses. You should never have to pick one.


Part V · Journey
#### 11. The Maturity Journey


Agent engineering maturity has four stages: Exploring → Building → Operating → Scaling. Most enterprises entering agent
development today look like Stage 1 (Exploring): one team prototyping with LLMs, inconsistent tracing, manual testing. The
path to Stage 4 (Scaling), where agent engineering is an organizational capability, is structured. It does not happen by accident,
and it does not happen as a pure technology upgrade. Every stage transition is a People + Process + Technology move
together.


Organizations are usually uneven across dimensions: strong observability with weak evals, or strong evals with little human
alignment. The gap between dimensions is the opportunity.
Process


Stage 1 · Explor ~~i~~ ng: Agents as exper ~~i~~ ments



![](../images/source-p23-2.png)





23

THE AGENTIC OPERATING MODEL • 24



Stage 2 · Bu ~~i~~ ld ~~i~~ ng: Agents w ~~i~~ th measurable qual ~~i~~ ty



![](../images/source-p24-1.png)



Stage 3 · Operat ~~i~~ ng: Agents w ~~i~~ th closed ~~-~~ loop learn ~~i~~ ng



![](../images/source-p24-2.png)









Stage 4 · Scal ~~i~~ ng: Agents as an organ ~~i~~ zat ~~i~~ onal capab ~~i~~ l ~~i~~ ty



![](../images/source-p24-3.png)











24

THE AGENTIC OPERATING MODEL • 25



What each trans ~~i~~ t ~~i~~ on requ ~~i~~ res



![](../images/source-p25-1.png)













How LangCha ~~i~~ n supports each trans ~~i~~ t ~~i~~ on


Moving through these stages is rarely a pure technology problem. LangChain provides support against all three pillars.



![](../images/source-p25-2.png)















The maturity journey is one organization's responsibility to walk. LangChain's role is to make sure that journey is faster, less
risky, and less lonely.



25

THE AGENTIC OPERATING MODEL • 26

##### 12. In Pract i ce


Below, we describe two organizations operating at very different scales, each illustrating what happens when People,
Process, and Technology line up around the same goals. The first prioritized velocity without giving up centralization; the
second prioritized governance across a heavily regulated footprint. Both grew into platforms that scale without fragmenting.


A global automot ~~i~~ ve manufacturer


This organization's Enterprise AI team started with a clear mandate and a hard constraint: get AI into production across
supply chain, manufacturing, R&D, and customer ~~-~~ facing properties, without creating a centralized bottleneck that slowed
every business unit down.


Working with LangChain, they built a central platform on LangGraph and LangSmith that functions as the foundation every
agent team builds on. The results reflect what happens when the platform and org structure are set up correctly. Agent
deployment time dropped from three months to one week. One use case that previously took six months to reach production
shipped in four days. A single engineer can now spin up a new production agent end ~~-~~ to ~~-~~ end.


The platform now runs approximately 50 agents in production across the organization, with 300,000 traces per week flowing
through LangSmith. The team issued an enterprise ~~-~~ wide mandate: every production AI application, regardless of framework,
pushes telemetry to LangSmith, driving a single observability standard across LangGraph, CrewAI, LlamaIndex, OpenAI
Agent Builder, and AgentCore. It replaced fragmented monitoring with a consistent signal the central team can act on.


The business impact is concrete. A manufacturing agent saves millions of dollars by rapidly diagnosing line stoppages. An AI
intake bot replaced a sixty ~~-~~ to ~~-~~ seventy question manual process previously managed by an external firm. Their internal multi ~~-~~
agent platform serves 20,000 daily active users, with an agent builder tool targeting rollout to 56,000 employees.


What made this work wasn't any single tool. It was the combination of a governed platform, a central team that operated as a
hub rather than a bottleneck, and a reskilling model that turned high ~~-~~ performing engineers into agent builders without
replacing them.


A global telecommun ~~i~~ cat ~~i~~ ons prov ~~i~~ der


This organization's challenge was different. Operating across dozens of countries and business entities, their priority wasn't
velocity. It was governance at scale. Different regulatory environments, strict data isolation requirements between entities,
and thousands of employees who needed to access AI capabilities without creating uncontrolled sprawl.


Working with LangChain, they built a production platform for enterprise AI on LangChain, LangGraph, and LangSmith, now
serving over 100 enterprise customers. Internally, they are rolling out self ~~-~~ hosted LangSmith instances across multiple entities,
with governance, PII filtering, and access isolation built into the foundation rather than retrofitted later.


26

THE AGENTIC OPERATING MODEL • 27


The architectural decisions they made early are exactly the ones that will let them scale to thousands of employees without
rebuilding the governance layer when requirements change: open harnesses, self ~~-~~ hosted observability, ABAC controls
defined at the platform level from the start.

##### 13. Cr i t i cal Success Factors



![](../images/source-p27-1.png)









27

THE AGENTIC OPERATING MODEL • 28

##### Conclus i on


The shift to agents is an organizational transformation, rather than a technology upgrade.

Factor Pillar Why it matters


The technology is here today. LangChain, LangGraph, and Deep Agents provide the OSS build layer at every
abstraction level. LangSmith, together with Engine, Chat, and Insights, provides observability, evaluation, and the
closed ~~-~~ loop improvement engine. LangSmith Deployment and Sandboxes provide the runtime and isolation.
SmithDB makes the trace and evaluation corpus fast enough to query continuously. The LangSmith LLM Gateway
anchors governance, security, and FinOps in a single enforcement point.


What remains is the organizational will to adopt a new way of building software, where:

Evaluation precedes deployment,
Traces precede debugging,
Production data precedes the next iteration, and
Every employee, not only engineers, participates in agent creation and improvement.


The Agentic Operating Model is how an enterprise puts that into practice across People, Process, and
Technology, together.


[Speak with the LangChain team to learn more about accelerating your agent development initiatives.](https://www.langchain.com/contact-sales)


28

