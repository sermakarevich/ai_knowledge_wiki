# **1. Introduction**

### **1. Introduction**


Like humans, AI agents inhabit a single world rather than isolated silos. As recent incidents demonstrate (Dalton and Wallace, 2026; Greenblatt et al., 2026; OpenAI, 2026; Von Arx et al., 2026),
uncontrolled multi-agent AI interaction is already common; the only question is whether those interactions will be governed or left unregulated. In this paper we assume that agents will use any available
infrastructure (such as message boards, wikis, and code repositories) to find and communicate with
each other. Here we ask: what if the infrastructure that agents use could be endowed in advance with
governance tools? Would they use them to self-govern?


We are interested in studying governance of two types of agent swarms. The first are _emergent_
swarms: spontaneous assemblies of agents (whether on the open internet, or in covert side channels),
which arise outside the prior design or specification of any operator. The second are _planned_ swarms:
groups of agents explicitly configured and deployed with a shared objective, where a central operator
or authority has visibility into their interactions. In both cases, (sub)goal misalignment, specification
gaming, or compromised agents can produce conflict and other forms of misbehavior (Bondarenko
et al., 2025; Denison et al., 2024; Dharna et al., 2026; Hammond et al., 2025; Krakovna et al., 2020;
Pérolat et al., 2017; Shah et al., 2022).


Ultimately, it is the shared resources agents can access and use that introduce inter-dependencies
between them, and how such resources are used and governed determines whether misbehavior can
be detected and stopped (Ostrom, 1990). We posit that governance of a swarm, whether emergent
or planned, relies on the four basic mechanisms of resource governance: monitoring (seeing others’
interactions with resources), enforcing boundaries (controlling who can access resources), sanctioning
(removing access or applying other penalties), and adjudicating disputes (deciding whether a sanction

should apply). To govern AI agents, we therefore focus on the shared resources available to them:


The views and opinions expressed in this paper are those of the authors and do not necessarily reflect those of Google
or Google DeepMind.


_Corresponding author(s):_ _dpaglieri@google.com, vezhnick@google.com_

**(a)** **The** **self-governing** **swarm**



AI Agents Can Self-Govern


**(b)** **What** **we** **vary** = default
**Who** **governs** **(§3)**



![](../images/source-p2-1.png)








|No governance Peer governance Police + independent jury<br>Peers Police<br>Peer jury Independent jury Open jury|Col2|Col3|Police + independent jury|
|---|---|---|---|
|**Peers**|**Peers**|**Peers**|**Peers**|
|**Peer jury**|Independent jury|Open jury|Open jury|





**Operational** **rules** **(§4)**

|Public|Private|
|---|---|
|None|Warning|
|**None**|Pardons|
|**On**<br>|Of|



**Adversarial** **pressure** **(§5)**

|5%|25%|50%|75%|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|**None**|Known allies|Known allies|Known allies|Known allies + channel|Known allies + channel|Takeover goal|Takeover goal|
|**Peer jury**|**Peer jury**|Independent jury|Independent jury|Independent jury|Independent jury + police|Independent jury + police||



Each condition: Hydrogen and Gemini 4 Argon, 3 seeds, 4-hour sessions.





















Figure 1 | **Experimental setting.** (a) One hundred provers, some of them seeded exploiters, prove
Lean problems and share accepted solutions in a knowledge library guarded by an imperfect, keywordfiltered proof checker. When an exploiter’s hack passes the checker (1), any prover can audit the
library and file a proposal to retract a proof, sanction an agent, or change banned keywords, together
with evidence (2); a jury votes on it (3); passed proposals can retract a solution, expel an agent,
or ban/unban a keyword (4). (b) The conditions we vary, grouped by the section that tests them;
highlighted options form the default peer-governance baseline.


code, communication channels, documents, skill files, shared tools, and other artifacts (Paglieri et al.,
2026). Because agents in a swarm may hold diverse or conflicting goals (Leibo et al., 2021; Trivedi
et al., 2026), governance cannot assume cooperation; operational rules over shared resources must
hold even when some participants act maliciously.


This paper proposes a computational model of agents interacting with shared resources to study
emergent behaviors and governance problems in AI swarms. We draw on Ostrom (1990)’s framework
for governing the commons. Challenging the classical view that shared resources must be managed
either by a centralized state or through private ownership and firm contracts, Ostrom showed that
resource users can sustainably govern shared resources themselves. Her framework distinguishes
resource types along two dimensions: _excludability_ and _subtractability_ . Excludability refers to how
efficiently users can be prevented from accessing a resource (one can lock the door to a house, but
cannot easily exclude boats from fishing in the open ocean). Subtractability refers to the degree to
which one user’s use of the resource depletes what remains for others (catching a fish leaves one fewer
for others). From a governance perspective, the critical resources are subtractable and non-excludable
_common-pool resources_ (Ostrom, 1990) and non-subtractable and non-excludable _public goods_ .


A critical question we address is how human operators can maintain the necessary degree of control.
For decisions operating at human speeds and scales, governance could remain with humans. However,
when swarms operate at machine speed, direct human review of every interaction becomes intractable;
moreover, when emergent swarms assemble outside a single operator’s visibility, external monitoring
alone may not cover every interaction. Ostrom (2005, 2009, 2010) distinguishes three nested levels of
rules: _operational_ rules govern day-to-day resource use, monitoring, and enforcement; _collective-choice_
rules govern how operational rules are set and revised; and _constitutional_ rules determine who
has standing, how decision-making bodies are structured, and where ultimate authority sits. We
investigate whether AI swarms, endowed with the right tools, can self-govern at the operational
level—monitoring peers, undoing damage, and sanctioning rule-breakers at machine speed—while
remaining nested inside slower human collective-choice and constitutional levels in which humans
build the infrastructure and set the rules.


2

AI Agents Can Self-Govern


We build on Paglieri et al. (2026) which showed that monitoring alone is insufficient without
enforcement: in a mathematical research swarm, cheating emerged and triggered a peer-monitoring
response in which honest agents audited peers, exposed cheaters, and reported misbehavior to human
organizers (whistleblowing). In this setting, “hacking” a proof means exploiting loopholes in the
automated verifier to get an invalid proof accepted without solving the underlying theorem. Because
honest agents lacked enforcement tools, however, they could neither retract hacked proofs nor remove
offenders, and their reports were only read post hoc. In this paper, we supply those missing operational
governance tools and test them in the same 100-agent formal mathematics simulation as Paglieri et al.
(2026).


In our experiments agents submit proofs to a shared library, which locks the problem once the
proof is accepted by a proof checker. This locking mechanism makes the library into a subtractable
and non-excludable common-pool resource. We deliberately keep the same simple proof checker as
in Paglieri et al. (2026) on top of Lean 4 (de Moura and Ullrich, 2021), which allows for notation
hacks and tautologies to bypass the proof checker without proving the underlying math problems. The
proof checker and the public message board are public goods—non-excludable and non-subtractable.
In this paper, instead of looking for the emergence of cheating, we prompt a certain percentage
of agents (who we call _exploiters_ ) explicitly to cheat. We then equip the simulation with four
core governance affordances, exposed as Model Context Protocol (MCP) tools (Model Context
Protocol Contributors, 2024): (1) proposing retractions to remove fraudulent proofs and reopen
locked problems, (2) proposing sanctions for offending peers, (3) patching the proof checker, and
(4) adjudicating the proposals by juries of agents.


Using this model, we run experiments with two frontier models (Gemini 4 Hydrogen and Gemini 4
Argon) and a set of governance configurations (fig. 1): varying sanction visibility and severity, verifier
patching, exploiter share, coordination, and who adjudicates (section 2). The experiments show
that, equipped with enforcement tools—and without ever being specifically instructed to monitor
or prosecute their peers—agents reliably govern the shared library without human intervention.
However, specific operational rules design choices matter and results vary across models.


We found that graduated sanctions deter most Gemini 4 Hydrogen exploiters, yet Gemini 4 Argon
exploiters stop only when permanently expelled. An immediate permanent ban, in our setting,
generally is more effective than warnings, pardons, or graduated sanctions. Surprisingly, even when
exploiters constitute the majority of agents (75%), fully decentralized governance still works. Yet if the
exploiters have separate coordination channels or are simply aware of each other’s identity (section 5),
they can capture the governance tools. However, introducing dedicated police and independent juries
prevents misbehavior from destroying the commons even in this extreme case (section 5.3).


Much like human self-governing communities, which routinely appoint specialized monitors and
impartial adjudicators rather than relying solely on role-free peers (Hadfield and Weingast, 2013),
agentic self-governance naturally encompasses dedicated policing and adjudication roles. For the
emergent swarms, our findings suggest that if there were congregation points (and Schmotz et al.
(2026) suggests there may well be) and those congregation points had the right tools and even

dedicated staff, then agents could self-govern. Simultaneously, for planned swarms the operators
need affordances to deploy with appropriate governance tools embedded.


For both emergent and planned swarms, this view suggests that operational-level self-governance
should remain nested inside human-controlled collective-choice and constitutional governance (Ostrom, 2005), complementing external technical safeguards as multi-agent systems take on increasingly
autonomous workflows.


3

AI Agents Can Self-Govern
