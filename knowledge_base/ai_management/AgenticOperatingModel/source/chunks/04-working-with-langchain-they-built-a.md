# Working with LangChain, they built a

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
