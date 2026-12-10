# poorly, and most ~~i~~ mportantly, shows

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
