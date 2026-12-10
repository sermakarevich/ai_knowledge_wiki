> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# Are They Really Multi-Agent? Architectures, Claims, and Containers in LangGraph Systems — Intermediate
## The problem
Engineers choosing a LangGraph repository face four descriptions that should agree but often do not,
and each one answers a different question about where agency lives.
The claimed architecture in the README says what the authors advertise,
the outer graph frame says what visualizers and static tools can see,
the execution closure says what actually runs once subgraphs and in-node agents are included,
and the deployment packaging says how logical agents map to containers.
The paper starts from Anthropic's control distinction because downstream work already assumes
multi-agent traces, many scheduled agents, and agents deployed as separate services,
while the word agent itself has no agreed meaning in surveys and frameworks.
Under a roles-or-capabilities reading, a pipeline of role-prompted LLM calls looks multi-agent,
whereas under a control reading it is a fixed workflow because no model output selects the next action.
That mismatch creates three practical risks the study is designed to measure.
Mining studies that sample by README keyword may study workflows while claiming multi-agent results,
recovery and tracing tools that read only the outer graph may miss nested agents entirely,
and platforms that run a whole graph as one unit cannot isolate, scale, or restart agents individually.
The corpus therefore connects all four readings for the same systems,
using deployed open-source LangGraph repositories so claims, code, and containers can be compared directly
rather than trusting any single layer on its own.
## Main ideas
1. **Control-based agent definition with frame versus closure counting:** an agent is a logically distinct
LLM-driven unit whose own output selects the next action the system executes,
as opposed to a generator whose output is evaluated by a developer-defined rule.
A score that a threshold turns into the next step is a generator, compared against
a step name that code dispatches directly, which counts as an agent.
Roles are de-duplicated before counting, so a ReAct loop counts as one agent compared against
a naive call count that would count every iteration, and a producer plus its critic counts as one.
The resulting classes are workflows with no agents, single-agent systems with one,
fixed-roster multi-agent systems with two or more coordinated by hub, handoff, or shared dispatch,
and runtime-built rosters that create some or all agents at run time.
Every system is recorded twice, once over the outer graph frame that visualizers read
compared against once over the execution closure that includes subgraphs, in-node agents, and tools,
with divergence flagged when class or count differs between the two readings.
2. **Hand-coded architecture codebook over a deployed LangGraph corpus:** harvesting combines repository search
with code search for LangGraph imports, compared against repository search alone which hits result caps,
and keeps non-fork Python repositories with deployment artifacts rather than every demo.
Each repository is pinned to a commit and filtered to systems where the shipped artifact actually runs
a graph defined in that repository, compared against collections of unrelated graphs which are excluded.
Topology is assigned most-specific-first from hierarchical, supervisor, orchestrator, network, reflection,
loop, router, parallel, and sequential, with custom as residual, compared against flat label sets
that would treat coordinator and dispatcher patterns as unrelated.
Three flags record handoff, nesting, and runtime-built rosters, and every label links to its source location.
Annotation is independent with pilot and overlap agreement plus custom-label re-reads and divergence passes,
compared against a static extractor reserved for mechanical facts because it recovers only a minority of classes.
3. **Claim-versus-measured comparison with robustness and cohort analysis:** claimed architecture, scope,
and strength are coded blind to the measured class from name, description, topics, and README at the pin,
compared against coding with the implementation visible which would bias the claim labels.
Only system-scoped claims enter the comparison, so a template that helps users build multi-agent pipelines
counts as a capability statement compared against a self-description that counts as an architecture claim.
Agentic-unspecified claims map to one agent, and consistency is tested as overstatement when more agents
are claimed than measured compared against understatement when fewer are claimed than measured.
Seven robustness variants cover explicit claims only, roster exclusion, low-confidence exclusion,
double-coded labels, blocks, stars, and alternative agent definitions,
compared against a single headline rate that could be dismissed as a labeling artifact.
A creation-date cohort test compares claimed multi-agent share against measured two-or-more-agent share over time,
so a widening gap points to language inflation rather than more agents being built.
4. **Deployment-unit and code-execution analysis linking agents to containers:** a static extractor records
substrate, services and roles, replicas, restart, probes, volumes, limits, user, and base image facts,
compared against README-only deployment claims which rarely describe privileges and limits accurately.
Annotators code deployment units and graph-to-container mappings with a replica pass,
distinguishing containers started from one image as replicas compared against one image used in several roles.
Class is related to packaging, provisioning, and capability fields with corrected tests and association measures,
so a near-zero association for packaging can be reported compared against a strong association for code execution.
This design supports the central contrast between agents as independent services, each with its own container,
compared against agents as modules of one application behind a central API.
It also links architecture to safety-relevant capabilities such as model-generated code execution,
MCP subprocess hosting, human pauses, queue workers, and long-term memory,
compared against treating deployment as neutral packaging with no behavioral consequences.
## How it works
The method starts by harvesting GitHub by repository and code search, bisecting by creation date,
then keeping systems with LangGraph evidence plus a Dockerfile, Compose, Kubernetes or Helm,
or platform descriptor, pinned to a single commit for joint code and claim reading.
Annotators apply the control rule to every LLM unit, de-duplicate roles, assign class and topology,
and record both frame and closure, while claim coders work blind to the measured class
and deployment facts come from descriptors plus a replica pass.
A workflow therefore emerges when every branch is decided by code, compared against
a single-agent system where one model-directed loop decides its own tool use,
and a fixed-roster multi-agent system where two or more such units coordinate,
compared against a runtime roster where the participants themselves are created during execution.
The outer frame is what a visualizer draws, compared against the closure which adds deep-agent subagents,
in-node built agents, compiled graphs added as nodes, invoked graphs, and agents behind ordinary or task tools,
many built with prebuilt constructors and many running only when model-selected or input-dependent.
Claims are then compared to closure classes, deployment units are compared to agent boundaries,
and capabilities such as model-code execution are compared across classes,
so hidden agents, overstated READMEs, and consolidated containers all become measurable rather than anecdotal.
## Evidence
Over the execution closure of 443 systems compared against any smaller keyword-sampled subset,
workflows at 34.3% compared against single-agent systems at 33.0% together reach 67.3%
compared against 32.7% for fixed-roster multi-agent plus runtime-roster systems combined,
with fixed-roster multi-agent at 21.0% compared against runtime-built rosters at 11.7%.
Fixed multi-agent rosters hold a median of 4 agents compared against a maximum of 12 agents,
with 30 of 93 systems holding exactly 2 agents compared against 63 of 93 holding 3 or more,
so the typical team is small compared against the long tail that reaches a dozen.
Two class-topology pairs cover 47.2% of 443 systems compared against 52.8% for all other pairs combined,
as 122 workflow-as-sequence systems compared against 87 single-agent tool-loop systems,
while of 93 multi-agent systems 42 are hierarchical compared against 21 supervisor-shaped,
and 14 sequential compared against 7 router-shaped plus 7 custom.
Most multi-agent systems at 74.2% nest subgraphs or in-node agents compared against 17.2% that hand off,
with a single five-agent swarm as peer-to-peer compared against all other centralized shapes.
Architecture hides from the frame because the outer graph shows 32 multi-agent systems compared against the closure showing 93 multi-agent systems,
so 62 of 93 or 66.7% are not multi-agent at the frame compared against 31 of 93 visible at the frame,
and 93 of 443 systems or 21.0% change class compared against 350 of 443 that do not,
all but 1 toward more agents compared against 1 toward fewer.
Hidden agents sit behind task tools in 24 systems compared against 18 built inside a node,
12 added as compiled graphs compared against 10 invoked graphs plus 7 behind ordinary tools,
with 69.4% via prebuilt constructors compared against 30.6% hand-built,
running model-selected in 65.9% compared against input-dependent in 17.6% plus always-on in 16.5%.
Documentation diverges because of 359 system-scoped claimants compared against 84 with no system claim,
52.9% are consistent compared against 40.7% overstating and 6.4% understating,
so overstatement exceeds understatement by more than six to one
compared against a symmetric-error pattern that would split the two evenly.
A multi-agent claim is correct in 49.0% of cases compared against single-agent claims correct in 68.9% of cases,
finding 75 of 93 multi-agent systems compared against missing 18 of 93,
yet describing 71 fixed workflows as multi-agent compared against 75 true multi-agent hits,
while 111 of 152 measured workflows or 73.0% claim agents compared against 41 of 152 that do not.
The gap persists across all seven robustness variants at 35.0% to 45.2% over-claim compared against near zero that would indicate a labeling artifact,
with explicit-claims-only at 40.5% compared against headline 40.7%,
and it does not vary with stars at 44.8% compared against 40.5% compared against 36.2% by thirds,
nor under alternative definitions at 43.2% compared against 37.6% compared against headline 40.7%.
By creation cohort, claimed multi-agent share rises from 31.4% of 70 earliest systems compared against 55.1% of 158 latest systems,
while measured two-or-more-agent share stays at 40.0% compared against 34.8% without a significant rise,
with trend significance below one in a thousand for claims compared against one in seven for measured,
so language inflates compared against implementation holding steady.
Deployment consolidates because the whole graph runs in one container in 88.9% of 443 systems compared against 11.1% across every other deployment unit combined,
with only 3 of 443 giving an agent role its own container compared against 440 of 443 that do not,
and service boundaries following agent roles in 1 of 93 multi-agent systems compared against 92 of 93
that partition by software function or run one image in several roles.
Only 21 of 443 or 4.7% scale out compared against 422 of 443 that do not,
with 12 by replication compared against 9 by spawning containers at run time,
while two in three deploy with Compose at 68.6% compared against 8.1% with Kubernetes manifests,
and 72.0% serve from their own server compared against 5.6% on the vendor agent server.
What agents change is execution risk, with model-generated code in 45% of multi-agent plus 50% of rosters compared against 6% of workflows for a seven-to-eightfold gap,
and MCP subprocesses in up to 46% of rosters compared against 14% of workflows,
alongside human pauses, queue workers, and long-term stores all higher in multi-agent compared against workflows.
Of 111 systems running model code compared against 332 of 443 that do not,
only 27 use sandboxed services plus 6 external APIs compared against 78 unisolated as subprocess or in-process,
of which 59 of 78 or 75.6% run as root compared against 19 of 78 non-root,
with 55 as root without limits compared against the minority with limits or non-root users.
More broadly 143 of 443 or 32.3% run unisolated model code or MCP subprocesses in the agent container compared against 300 of 443 that do not,
with 71.3% of those running as root compared against 28.7% non-root
and 80.4% without resource limits compared against 19.6% with limits.
## How to apply it
Treat the README as a lead, not a label, and validate the claimed roster against execution control
before benchmarking, debugging, or selecting a system for study.
Read past the outer graph by expanding subgraphs, inspecting node internals,
following tool-wrapped agents, and exercising varied inputs, because fixed-input traces may never reach
model-selected or input-dependent agents that only appear in the closure.
Stratify evaluations and datasets by measured class and control shape such as pipeline, loop, hub,
and hierarchy rather than by agent count or README keywords, since keyword sampling starts from a population
that is about half workflows and single agents rather than mostly multi-agent teams.
Design analysis, tracing, testing, and coverage tools for agents as modules that share images, restarts,
scaling, and observability, not as separate services, and report topology alongside agent counts
because control shape predicts conversational and pause behavior better than multiplicity alone.
When adding code-executing or MCP-hosting agents, make sandboxing, non-root users, and resource limits
the default, and audit for Docker socket mounts, privileged modes, and broad host mounts,
because the common failure is not missing functionality but model-capable execution with container privileges.
