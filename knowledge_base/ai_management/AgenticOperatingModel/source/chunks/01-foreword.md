# Foreword

![](../images/source-p1-1.png)
###### Aligning People, Process, and Technology for Production AI at Scale

![](../images/source-p1-2.png)

![](../images/source-p1-3.png)

EBOOK • 01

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
