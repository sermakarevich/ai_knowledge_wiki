[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Claims vs. Measured Architecture, Deployment, and Code Execution
**In one sentence:** Two in five systems claiming to be multi-agent overstate their architecture under a control-based definition, multi-agent claims rise in newer repository cohorts without a matching rise in measured multi-agent systems, and nearly all systems ship the whole graph in one conventional container where multi-agent systems differ mainly by running model-generated code with weak isolation.
## Key points
- Of 359 claimants, 52.9% are consistent with the measured architecture, 40.7% [35.7–45.8] over-state it, and 6.4% under-state it (exact binomial *p* < 10⁻²²).
- A multi-agent claim identifies 75 of 93 multi-agent systems but is correct in only 49.0% of cases [42.3–55.8], describing a fixed workflow (71 cases) almost as often as a multi-agent system (75 cases).
- Single-agent claims are correct in 68.9% of cases [59.5–76.9] (Fisher's exact *p* = .0011, Holm-adjusted .0045), and 111 of the 152 measured workflows (73.0%) claim to contain agents.
- The over-claim rate persists across all seven robustness variants (35.0–45.2%), does not vary with stars (44.8%, 40.5%, 36.2% by thirds, Holm-adjusted *p* = 1.00), and stays close under alternative agent definitions (43.2% [38.2–48.3] and 37.6% [32.7–42.7]).
- By repository creation date, claimed multi-agent share rose 31.4% (by 2024) to 38.4% (2025 H1) to 50.0% (2025 H2) to 55.1% (2026) (permutation trend test *p* < .001, *n* = 438), while measured two-or-more-agent share did not rise (40.0%, 27.9%, 29.8%, 34.8%; *p* = .14).
- The whole graph runs in one container in 88.9% of systems; only 3 of 443 systems give an agent role its own container, and only 21 (4.7% [3.1–7.1]) are multi-instance.
- Multi-agent and runtime-roster systems run model-generated code at 45% and 50% versus 6% for workflows (*V* = .38 [.31, .47]); of 78 unisolated executors, 59 (75.6% [65.1–83.8]) run as root, 55 as root without resource limits.
---
## Claimed vs. measured architecture
**Covers:** RQ2 results — consistency of claims, robustness variants, cohort trend, interpretation (Figures 4–5)

**Two in five systems making architectural claims over-state their agent multiplicity under our definition.** Of the 359 claimants (Figure 4), 52.9% are consistent, 40.7% [35.7–45.8] over-state their architecture and 6.4% under-state it (exact binomial *p* < 10⁻²²). A multi-agent claim identifies four in five multi-agent systems (75 of 93) but is correct in only 49.0% of cases [42.3–55.8], describing a fixed workflow almost as often as a multi-agent system (71 vs. 75). Single-agent claims are correct in 68.9% of cases [59.5–76.9] (Fisher's exact *p* = .0011, Holm-adjusted .0045), and 111 of the 152 measured workflows (73.0%) claim to contain agents.

**The discrepancy between claimed and implemented architectures persists across all seven robustness variants.** The over-claim rate is:

- 40.5% for explicit claims only
- 45.2% with runtime rosters excluded
- 43.1% with reviewed low-confidence labels excluded
- 41.5% on double-coded labels only
- 35.0% on double-coded or reviewed labels (*n* = 117)
- 41.6% and 40.4% in the pilot and main blocks

It is "also unlikely to be a marketing effect of popular projects, as it does not vary with stars (44.8%, 40.5% and 36.2% by thirds, Holm-adjusted *p* = 1.00), nor does the accuracy of multi-agent claims (43%, 51%, 53%)." The over-claim rate also stays close under alternative agent definitions: 43.2% [38.2–48.3] when single LLM routers count as workflows, and 37.6% [32.7–42.7] when a producer and its critic count as two agents.

**Multi-agent claims are increasingly prevalent across newer repository cohorts, without a corresponding statistically significant increase in measured multi-agent architectures.** By repository creation date:

| Cohort (n in brackets) | Claimed multi-agent | Measured 2+ agents |
|---|---|---|
| ≤ 2024 (70) | 31.4% | 40.0% |
| 2025 H1 (86) | 38.4% | 27.9% |
| 2025 H2 (124) | 50.0% | 29.8% |
| 2026 (158) | 55.1% | 34.8% |

Permutation trend test *p* < .001 for claims (*n* = 438) versus *p* = .14 for measured. The over-claim rate rose with the claims, from 26.5% to 43.9% of claimants, "although this rise alone does not survive correction across the time comparisons we explored. The analysis is exploratory, since creation date is not the date of the pinned commit."

![Figure 5: Share of systems that claim to be multi-agent against the share measured with two or more agents, by repository creation date (n per period in brackets; 5 systems have no creation date).](images/source-p6-1.png)

**Architectural discrepancies appear to reflect different interpretations of what constitutes an agent.** Verbatim: in the over-claiming READMEs, "'agent' mostly names a role-prompted LLM step (a 'Researcher Agent,' a 'Writer Agent') rather than a unit that decides what runs next: the community uses the word for what a step *does*, whereas the control-based definition, shared by framework vendors, uses it for what a step *decides*." Consequence stated in the chunk: "A study that selects 'multi-agent' repositories by README keyword would therefore start from a population that is about half workflows and single agents, and mining studies should validate the class against the code before drawing conclusions about multi-agent behaviour."

## How agent systems are shipped, and what agents change (RQ3)
**Covers:** RQ3 motivation, approach, and results — deployment units, packaging, provisioning, class differences, code execution (Figure 6, Table 4)

**Motivation.** "Developers report deployment as a leading pain point of agent frameworks (Asgari et al. 2025). Two visions of multi-agent deployment coexist. In one, agents are independent services: the A2A protocol describes 'independent, potentially opaque AI agent systems' (Linux Foundation 2026), LangGraph proposes embedding remotely deployed graphs as subgraphs (LangChain 2026a), and Kubernetes-native runtimes give each agent its own Pod (Sun 2026). In the other, agents are modules of one application behind a central API (Microsoft 2026). Which vision practice follows, and whether adding agents changes the deployment, decides what agent runtimes, protocols and operations tooling should support."

**Approach.** "A static extractor records 91 facts per repository from deployment descriptors and source (substrate, services and their roles, replicas, restart policy, probes, volumes, limits, user, base image), each with file and line; annotators code the deployment unit and how graphs map to containers, and a replica pass (*n* = 136 stateful systems, pilot *κ* = .83) decides whether containers started from one image are replicas or one image in several roles. We relate class to 21 deployment and content fields with permutation tests, Holm-corrected over 21 (Table 4), and report bias-corrected Cramér's *V* with bootstrap intervals where we claim no difference."

**Agentic systems predominantly use conventional Python container images.** Of the 443 systems, 434 (98.0%) ship a Dockerfile; two in three (67.3%) start from the official Python image, 83.7% use a slim variant and 44.5% a multi-stage build. Base images are pinned by tag in 82.6% of systems, left at :latest or untagged in 14.4%, and pinned by digest in one, and 5.0% copy a secret into the image. Nearly half (44.9%) ship two or more Dockerfiles, most often for a separate frontend image (27.1%). "These figures come from the extractor and were not validated by hand."

**Nearly nine in ten systems package the entire graph within a single application container.** "The whole graph runs in one container in 88.9% of systems." Deployment units (Figure 6, one value per system, *n* = 443):

| Deployment unit | Count | Share |
|---|---|---|
| app container beside infrastructure | 202 | 45.6% |
| single container | 162 | 36.6% |
| one image started as several containers | 47 | 10.6% |
| application images split by function | 13 | 2.9% |
| serverless | 10 | 2.3% |
| library, no deployment path | 6 | 1.4% |
| one container per agent role | 3 | 0.7% |

The first two rows together are 82.2%, plus a further 10.6% starting one image as several containers.

**Logical agent boundaries rarely correspond to independent deployment boundaries.** "Only three of the 443 systems give an agent role its own container, two of them cloud-vendor samples, and service boundaries follow agent roles in one of the 93 multi-agent systems. Systems with several application containers partition them by software function instead: 37 start one image as API, worker and scheduler, and 13 ship a separate image per function." "Few systems scale out: only 21 (4.7% [3.1–7.1]) are multi-instance, 12 by replication and 9 by spawning containers at run time. Practice thus largely follows the second vision, in which agents are modules rather than services, and the platform restarts, replaces and scales the whole application, not each agent."

**Agentic systems are provisioned similarly to conventional web applications.** "Two in three systems deploy with Compose (68.6%) and 8.1% ship Kubernetes manifests; 72.0% serve the graph from their own FastAPI server, and only 5.6% run on LangGraph's Agent Server, although 16.9% ship its configuration file. Half set a restart policy (51.9%) or a health check or probe (54.9%), few set resource limits (15.1%), 70.7% run as root, and 63.0% ship no observability."

**Deployment configurations exhibit limited variation across agent architecture classes.** "The class shows almost no association with packaging (*V* = .04, *p* = .28), and hidden agents ship in the same application image as everything else (93.2% of divergent systems vs. 92.4% of the rest). The number of application images (median two in every class; agents against images *ρ* = .10), the store, the probes, the privileges and the observability all differ by *V* ≤ .11, none significantly after Holm correction, with every bootstrap upper limit below .25. Only recovery and provisioning settings vary: runtime-roster systems set a restart policy more often (73% vs. 40–56%, *V* = .18, Holm *p* = .006), and declared volumes, CI image builds and multi-instance deployment differ weakly (*V* ≤ .16)."

Table 4: Deployment features by architecture class (% of systems; [*] Holm *p* < .05; *n*: All 443, workflow 152, single-agent 146, multi-agent 93, runtime roster 52):

| Feature | All | Workflow | Single-agent | Multi-agent | Roster | Cramér's *V* |
|---|---|---|---|---|---|---|
| *No difference by class* | | | | | | |
| 2+ app images | 66.6 | 61 | 66 | 71 | 79 | .09 |
| database or cache | 37.7 | 40 | 31 | 37 | 52 | .10 |
| health check/probe | 54.9 | 51 | 51 | 59 | 69 | .09 |
| runs as root | 70.7 | 78 | 67 | 67 | 65 | .09 |
| resource limits | 15.1 | 15 | 10 | 18 | 25 | .11 |
| observability | 37.0 | 35 | 38 | 32 | 48 | .05 |
| *Differs by class* | | | | | | |
| model-generated code | 25.1 | 6 | 23 | 45 | 50 | .38 [*] |
| unisolated | 17.6 | 5 | 18 | 31 | 31 | .27 [*] |
| MCP subprocesses | 22.3 | 14 | 21 | 26 | 46 | .22 [*] |
| human pause | 13.1 | 9 | 7 | 22 | 27 | .20 [*] |
| queue worker | 19.6 | 16 | 14 | 19 | 46 | .23 [*] |
| long-term store | 13.5 | 8 | 12 | 24 | 17 | .15 [*] |

**Multi-agent systems support model-generated code execution substantially more frequently than workflows.** "Multi-agent and runtime-roster systems run model-generated code seven to eight times as often as workflows (45% and 50% vs. 6%; *V* = .38, bootstrap interval [.31, .47]), host MCP tool servers as subprocesses up to three times as often (*V* = .22), and more often add human pauses and queue workers (*V* = .20 and .23). They also keep more memory beyond a single conversation, with a long-term store in 24% of multi-agent systems against 8% of workflows (*V* = .15), whereas dedicated agent memory libraries remain rare in every class (23 systems, 5.2%, 20 of them using mem0)."

**Three-quarters of systems supporting unisolated model-generated code execution are configured to run as root.** "Of the 111 systems that run model-generated code, only 27 send it to a sandboxed service and 6 to an external execution API, while 50 run it as a subprocess in the agent's container and 28 in the agent's process (the *unisolated* row of Table 4, a lower bound). Of these 78, 59 (75.6% [65.1–83.8]) run as root, 55 as root without resource limits." "Thirteen also give the container access to the host: two mount the Docker socket, which lets the container control the host; five run privileged or with added capabilities; and six mount broad host directories, giving read and write access to host files." "More broadly, 143 systems (32.3% [28.1–36.8]) run model-generated code without isolation or MCP tool servers as subprocesses of the agent container; 71.3% of them run as root and 80.4% set no resource limits. Unisolated model code becomes more frequent with more agents (workflows 5%, multi-agent 31%), while root execution and missing limits do not." "A model that is prompt-injected into a destructive command would act with the container's full privileges, and in the systems that mount the Docker socket with control of the host. Frameworks and templates that make it easy to add a code-executing agent could make sandboxing, a non-root user and resource limits the default."
