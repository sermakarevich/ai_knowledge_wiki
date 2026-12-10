# **Two in five systems making architectural

**Two in five systems making architectural claims over-**
**state their agent multiplicity under our definition.** Of the
359 claimants (Figure 4), 52.9% are consistent, 40.7% [35.7–
45.8] over-state their architecture and 6.4% under-state it
(exact binomial _p_ _<_ 10 _[−]_ [22] ). A multi-agent claim identifies
four in five multi-agent systems (75 of 93) but is correct in
only 49.0% of cases [42.3–55.8], describing a fixed workflow almost as often as a multi-agent system (71 vs. 75).
Single-agent claims are correct in 68.9% of cases [59.5–
76.9] (Fisher’s exact _p_ = _._ 0011, Holm-adjusted _._ 0045), and
111 of the 152 measured workflows (73.0%) claim to contain
agents.

**The** **discrepancy** **between** **claimed** **and** **implemented**
**architectures persists across all seven robustness variants.**
the over-claim rate is 40.5% for explicit claims only, 45.2%
with runtime rosters excluded, 43.1% with reviewed lowconfidence labels excluded, 41.5% on double-coded labels
only, 35.0% on double-coded or reviewed labels ( _n_ = 117),
and 41.6% and 40.4% in the pilot and main blocks. It is
also unlikely to be a marketing effect of popular projects,
as it does not vary with stars (44.8%, 40.5% and 36.2% by
thirds, Holm-adjusted _p_ = 1 _._ 00), nor does the accuracy of

60

40

20

![](../images/source-p6-1.png)

0
_≤_ 2024 (70) 2025 H1 (86) 2025 H2 (124) 2026 (158)

Figure 5: Share of systemsthatclaimtobemulti-agentagainst
the share measured with two or more agents, by repository
creation date ( _n_ per period in brackets; 5 systems have no
creation date).

multi-agent claims (43%, 51%, 53%). The over-claim rate
also stays close under alternative agent definitions: 43.2%

[38.2–48.3] when single LLM routers count as workflows,
and 37.6% [32.7–42.7] when a producer and its critic count
as two agents.

**Multi-agent** **claims** **are** **increasingly** **prevalent** **across**
**newer** **repository** **cohorts,** **without** **a** **corresponding** **sta-**
**tistically significant increase in measured multi-agent ar-**
**chitectures.** By repository creation date, the share of systems
claiming to be multi-agent rose from 31.4% of those created
by 2024 to 38.4% in the first half of 2025, 50.0% in the second half and 55.1% in 2026 (Figure 5; permutation trend test
_p_ _<_ _._ 001, _n_ = 438), whereas the share measured with two
or more agents did not rise (40.0%, 27.9%, 29.8%, 34.8%;
_p_ = _._ 14). The over-claim rate rose with the claims, from
26.5% to 43.9% of claimants, although this rise alone does
not survive correction across the time comparisons we explored. The analysis is exploratory, since creation date is not
the date of the pinned commit.

**Architectural discrepancies appear to reflect different**
**interpretations of what** **constitutes an agent.** In the overclaiming READMEs, “agent” mostly names a role-prompted
LLM step (a “Researcher Agent,” a “Writer Agent”) rather
than a unit that decides what runs next: the community uses
the word for what a step _does_, whereas the control-based definition, shared by framework vendors, uses it for what a step
_decides_ . A study that selects “multi-agent” repositories by
README keyword would therefore start from a population
that is about half workflows and single agents, and mining studies should validate the class against the code before
drawing conclusions about multi-agent behaviour.

app container beside infrastructure 202 45.6%

single container 162 36.6%

one image started as several containers 47 10.6%

application images split by function 13 2.9%

serverless 10 2.3%

library, no deployment path 6 1.4%

one container per agent role 3 0.7%

Figure 6: Deployment unit of the 443 systems (one value per
system). Only three give an agent role its own container.

**5** **RQ3: How Are Agent Systems Shipped,**

**and What Do Agents Change?**
**Motivation**

Developers report deployment as a leading pain point of
agent frameworks (Asgari et al. 2025). Two visions of multiagent deployment coexist. In one, agents are independent services: the A2A protocol describes “independent, potentially
opaque AI agent systems” (Linux Foundation 2026), LangGraph proposes embedding remotely deployed graphs as subgraphs (LangChain 2026a), and Kubernetes-native runtimes
give each agent its own Pod (Sun 2026). In the other, agents
are modules of one application behind a central API (Microsoft 2026). Which vision practice follows, and whether
adding agents changes the deployment, decides what agent
runtimes, protocols and operations tooling should support.

**Approach**

A static extractor records 91 facts per repository from deployment descriptors and source (substrate, services and their
roles, replicas, restart policy, probes, volumes, limits, user,
base image), each with file and line; annotators code the
deployment unit and how graphs map to containers, and a
replica pass ( _n_ = 136 stateful systems, pilot _κ_ = _._ 83) decides
whether containers started from one image are replicas or
one image in several roles. We relate class to 21 deployment
and content fields with permutation tests, Holm-corrected
over 21 (Table 4), and report bias-corrected Cramér’s _V_ with
bootstrap intervals where we claim no difference.

**Results**
**Agentic systems predominantly use conventional Python**
**container images.** Of the 443 systems, 434 (98.0%) ship a
Dockerfile; two in three (67.3%) start from the official Python
image, 83.7% use a slim variant and 44.5% a multi-stage
build. Base images are pinned by tag in 82.6% of systems,
left at :latest or untagged in 14.4%, and pinned by digest
in one, and 5.0% copy a secret into the image. Nearly half
(44.9%) ship two or more Dockerfiles, most often for a separate frontend image (27.1%). These figures come from the
extractor and were not validated by hand.

**Nearly** **nine** **in** **ten** **systems** **package** **the** **entire** **graph**
**within** **a** **single** **application** **container.** The whole graph
runs in one container in 88.9% of systems. By deployment
unit (Figure 6), 45.6% run one application container beside
infrastructure containers such as a database and 36.6% a
single container, together 82.2%; a further 10.6% start one
image as several containers.

![](../images/source-p6-2.png)

by class

work- single- multi- runtime Cramér’s
All flow agent agent roster _V_
_n_ 443 152 146 93 52

_No difference by class_
2+ app images 66.6 61 66 71 79 .09
database or cache 37.7 40 31 37 52 .10
health check/probe 54.9 51 51 59 69 .09
runs as root 70.7 78 67 67 65 .09
resource limits 15.1 15 10 18 25 .11
observability 37.0 35 38 32 48 .05

_Differs by class_
model-generated code 25.1 6 23 45 50 .38 _[∗]_

unisolated 17.6 5 18 31 31 .27 _[∗]_

MCP subprocesses 22.3 14 21 26 46 .22 _[∗]_

human pause 13.1 9 7 22 27 .20 _[∗]_

queue worker 19.6 16 14 19 46 .23 _[∗]_

long-term store 13.5 8 12 24 17 .15 _[∗]_

Table 4: Deployment features by architecture class (% of
systems). _[∗]_ Holm _p < ._ 05.

**Logical** **agent** **boundaries** **rarely** **correspond** **to** **inde-**
**pendent** **deployment** **boundaries.** Only three of the 443
systems give an agent role its own container, two of them
cloud-vendor samples, and service boundaries follow agent
roles in one of the 93 multi-agent systems. Systems with several application containers partition them by software function instead: 37 start one image as API, worker and scheduler,
and 13 ship a separate image per function. Few systems scale
out: only 21 (4.7% [3.1–7.1]) are multi-instance, 12 by replication and 9 by spawning containers at run time. Practice thus
largely follows the second vision, in which agents are modules rather than services, and the platform restarts, replaces
and scales the whole application, not each agent.

**Agentic** **systems** **are** **provisioned** **similarly** **to** **conven-**
**tional web applications.** Two in three systems deploy with
Compose (68.6%) and 8.1% ship Kubernetes manifests;
72.0% serve the graph from their own FastAPI server, and
only 5.6% run on LangGraph’s Agent Server, although 16.9%
ship its configuration file. Half set a restart policy (51.9%)
or a health check or probe (54.9%), few set resource limits
(15.1%), 70.7% run as root, and 63.0% ship no observability.

**Deployment** **configurations** **exhibit** **limited** **variation**
**across** **agent** **architecture** **classes.** The class shows almost
no association with packaging ( _V_ = _._ 04, _p_ = _._ 28), and hidden agents ship in the same application image as everything
else (93.2% of divergent systems vs. 92.4% of the rest). The
number of application images (median two in every class;
agents against images _ρ_ = _._ 10), the store, the probes, the
privileges and the observability all differ by _V_ _≤_ _._ 11, none
significantly after Holm correction, with every bootstrap upper limit below .25. Only recovery and provisioning settings
vary: runtime-roster systems set a restart policy more often
(73% vs. 40–56%, _V_ = _._ 18, Holm _p_ = _._ 006), and declared
volumes, CI image builds and multi-instance deployment
differ weakly ( _V_ _≤_ _._ 16).

**Multi-agent systems support model-generated code ex-**
**ecution** **substantially** **more** **frequently** **than** **workflows.**
Multi-agent and runtime-roster systems run model-generated

code seven to eight times as often as workflows (45% and
50% vs. 6%; _V_ = _._ 38, bootstrap interval [.31, .47]), host
MCP tool servers as subprocesses up to three times as often
( _V_ = _._ 22), and more often add human pauses and queue
workers ( _V_ = _._ 20 and _._ 23). They also keep more memory
beyond a single conversation, with a long-term store in 24%
of multi-agent systems against 8% of workflows ( _V_ = _._ 15),
whereas dedicated agent memory libraries remain rare in
every class (23 systems, 5.2%, 20 of them using mem0).

**Three-quarters** **of** **systems** **supporting** **unisolated**
**model-generated** **code** **execution** **are** **configured** **to** **run**
**as root.** Of the 111 systems that run model-generated code,
only 27 send it to a sandboxed service and 6 to an external execution API, while 50 run it as a subprocess in the
agent’s container and 28 in the agent’s process (the _uniso-_
_lated_ row of Table 4, a lower bound). Of these 78, 59 (75.6%

[65.1–83.8]) run as root, 55 as root without resource limits.
Thirteen also give the container access to the host: two mount
the Docker socket, which lets the container control the host;
five run privileged or with added capabilities; and six mount
broad host directories, giving read and write access to host
files. More broadly, 143 systems (32.3% [28.1–36.8]) run
model-generated code without isolation or MCP tool servers
as subprocesses of the agent container; 71.3% of them run
as root and 80.4% set no resource limits. Unisolated model
code becomes more frequent with more agents (workflows
5%, multi-agent 31%), while root execution and missing limits do not. A model that is prompt-injected into a destructive
command would act with the container’s full privileges, and
in the systems that mount the Docker socket with control of
the host. Frameworks and templates that make it easy to add
a code-executing agent could make sandboxing, a non-root
user and resource limits the default.

![](../images/source-p7-1.png)

**6** **Threats to Validity**
