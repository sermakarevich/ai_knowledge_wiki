[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# System Selection and Failure Taxonomy Setup
**In one sentence:** The study selects diverse platform-template and user-defined workflows across four task types and five orchestration structures, collects 307 failure logs from community reproductions and 1,387 controlled runs, annotates root locations and causes via three-expert Grounded Theory consensus, and finds LLM & Agent nodes cause over half of failures with frequent long-distance propagation to the exposure point.
## Key points
- Systems span software development, information insight, task planning, and question & answering, including both platform-provided templates and user-defined systems.
- Structural diversity covers five categories — serial, parallel, branching, looping, and hybrid structures — to capture failure modes specific to task semantics and orchestration patterns.
- Failure logs come from two sources: open-source community contributions reproduced from user input, and controlled runs over public datasets (e.g., HumanEval, TravelPlanner) or hand-crafted datasets totaling 1,387 test inputs.
- The combined sources yield 307 failure logs total, with success or failure determined by the Sec. 2 criteria, covering both naturally occurring and reproducible benchmark failures.
- Root location and cause annotation uses Grounded Theory with three expert annotators: independent annotation split into confident vs. uncertain cases, joint consensus building on uncertain cases, and cross-validation with re-annotation until agreement.
- LLM & Agent nodes dominate failure root causes at over half of all cases, with logic & control second and knowledge nodes third, while code and template nodes account for only a very small proportion.
- In 32% of failures the root cause node differs from the failure symptom node, and in over 10% of cases propagation distance exceeds 40% of workflow length (normalized distance D divided by total workflow length).
- Non-local manifestation is worst for orchestration/reasoning nodes: approximately 40% of LLM & Agent root causes occur away from the exposure point, rising to 45% for Logic & Control nodes.
---
## 3.1 System selection
**Covers:** Sec. 3.1

| Dimension | Coverage in chunk |
|---|---|
| Task categories | Software development, information insight, task planning, and question & answering |
| System origin | Both platform-provided templates and user-defined systems |
| Structural design | Serial, parallel, branching, looping, and hybrid structures |
| Details pointer | Details of structures "can be found on the website" |

> "This choice enables our analysis to cover diversified failure modes that are specific to both task semantics and orchestration patterns."

## 3.2 Failure log collection
**Covers:** Sec. 3.2

| Source | Method |
|---|---|
| (1) Open-source community contributions | Users had publicly shared reports; executions reproduced based on user input to construct failure cases |
| (2) Controlled runs | Execute public datasets (e.g., HumanEval [3], TravelPlanner [31]) or hand-crafted datasets based on the task; systematically record traces |

- Total test data: 1,387.
- Hand-crafted datasets denoted as Hand-crafted-Platform name-Task name; construction criteria for representativeness and diversity "can be found on our website."
- Success/failure per run "determined by the criteria described in Sec. 2."
- Final collection: "307 failure logs totally"; "these combined sources ensure that our dataset captured both naturally occurring failures and reproducible benchmark failures."
- "Detailed stats of AgentFail are listed in Table 1."

## 3.3 Failure Root Location & Cause Annotation
**Covers:** Sec. 3.3

> "To systematically identify both where failures originate and why they occur, we identify the failure root location and root cause based on multiple rounds of annotation."

- Method: "Grounded Theory (GT) annotation method [10], which is a qualitative research method that directly constructs theories from empirical data, to identify root cause patterns."
- (i) Independent Annotation: "Three annotators with expertise in agentic systems independently examined the execution traces, where each annotator manually identifies the decisive errors and corresponding root cause"; each separates annotations into fully confident vs. any degree of uncertainty.
- (ii) Consensus Building: "Annotators then focus specifically on the cases marked as uncertain in the first step"; "jointly reviewed, and through collaborative discussion, agreement is reached on the final labels."
- (iii) Cross Validation: "Each expert reviews the annotations made by others to assess the consistency of labeling standards"; on discrepancies, "engage in further discussion and, when necessary, re-annotate the data together until consensus is achieved."

## 4–4.1.1 Failure manifestation: node type and position
**Covers:** Sec. 4 Demystifying Failure Lifecycle – 4.1 Failure Attribution – 4.1.1 Failure Manifestation

> "We conduct a comprehensive analysis of all failure attribution nodes in the dataset. Specifically, we first examine the types of nodes that are identified as being responsible for the final failure, as defined in Sec. 2. Secondly, we also analyze their positions within the workflow execution, including the distance to the point where failures are ultimately exposed and their distances relative to the start and end of the workflow."

Node type (Figure 2(a)):

| Node type | Finding |
|---|---|
| LLM & Agent | Dominate root causes, "accounting for over half of all cases," indicating "agent-level reasoning and planning are the primary sources of failures" |
| Logic & control | Second most error-prone; "unreasonable orchestration" plays a significant role |
| Knowledge | Third most error-prone; "wrong knowledge retrieval" plays a significant role |
| Code and template | "Only a very small proportion," related to traditional software |

> "in this emerging agent-based systems, the failure patterns and corresponding repair priorities are fundamentally different from those in traditional software systems."

Position (Figure 2(b)–(c)):

- Metric: "distance D between the root cause node and the failure exposed node"; "we normalize this distance D by dividing its value by the total length of the workflow, enabling fair comparison across workflows of different scales."
- "In 32% of failures, the root cause node differs from the failure symptom node, with propagation distances exceeding 40% of the workflow length in over 10% of cases."
- "nodes such as LLM&Agent and logic & control are prone to such long-distance error propagation, significantly amplifying the challenge of failure repair."
- "for LLM & Agent nodes, approximately 40% of failure root causes occur at locations different from where the failures are exposed"; "even higher for Logic & Control nodes, reaching 45%, indicating that failures originating from these nodes are more likely to propagate across multiple nodes and manifest as non-local failures."
- Remaining analysis (including distance between root cause nodes and start/end) deferred: "Due to the space limitation, we present the remaining analysis result on the website."
