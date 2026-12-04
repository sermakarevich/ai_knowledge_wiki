[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Agentic Workflow Repair
**In one sentence:** A multi-agent repair team repairs more successfully and safely as guidance becomes more complete — reaching 66.8% repair success with only 2.8% new failures when both failure location and root cause are given — but repair difficulty varies sharply by root-cause type and node type, with deterministic nodes far easier to fix than LLM/agent and tool-integration nodes.
## Key points
- Repair success rises and new-failure risk falls as guidance becomes more comprehensive: 16.3% / 13.9% with neither location nor root cause, 34.9% / 8.4% with location only, and 66.8% / 2.8% with both location and root cause.
- New-failure rate is measured by re-running the repaired workflow on the originally passing inputs (1387 − 307) and computing the proportion of failed cases; with no guidance, repair introduces "a large number of new errors" and is unreliable.
- Formatting (F1.2) and encoding (F1.6) causes have relatively low sensitivity to failure-location and root-cause information and "can often be repaired" even without clear guidance.
- Causes requiring deeper semantic understanding, e.g. F1.5 Poor Prompt Design, show a substantial decrease in repair performance when root-cause information is absent, and repair rate continues to drop when the failure root location is further removed.
- Agent-level root causes cluster in the high-repair-success / low-iteration-cost region and are relatively easy to repair through targeted modifications, while structure-level causes involving control logic, node dependencies, or task decomposition have lower success and need more iterations — except F2.1 (Missing input verification), which is often fixed by simply adding input validation.
- Node type strongly predicts repairability: Code & template node 100%, Knowledge node 78.3%, Logic & control node 75.9%, Tool & integration node 61.8%, and LLM & Agent node 60.8%, so LLM/agent and tool-integration nodes should be treated as high-risk components.
- Unrepaired cases stem from three main reasons — (1) repair-agent capability bottlenecks yielding incorrect repair directions, (2) inability to break out of cognitive boundaries with very few or no repair attempts, and (3) platform mechanism restrictions — motivating collaborative challenge of assumptions, memory/template-based repair, and developer guidelines on prompts, validation, and fallbacks.
---
## Repair process (Figure 6)
**Covers:** Agentic workflow repair team and repair process

The chunk presents "Figure 6: The process of repair" with roles including Traj Analyst (Localize & Analyze: Root Cause & Solution Architect / Solutions), Technical Implementer (Patches), and Validation Specialist (Validation Fail vs. Validation Success), flowing from Failure Trajectory plus Original Workflow Config and Failure Root Location & Cause to Repaired Workflow.

Verbatim: "The setting 'w/o LO & with RC' is not included since it is an unreasonable experimental setup."

## Repair success vs. new failures (Table 3)
**Covers:** Agentic workflow repair performance by guidance completeness

> "Firstly, we investigate the repair success rate and whether the act of repairing introduces any new failures."

| Methods | Repair Success Rate | New Failure Rate |
|---|---|---|
| w/o LO & w/o RC | 16.3% | 13.9% |
| with LO & w/o RC | 34.9% | 8.4% |
| with LO & with RC | 66.8% | 2.8% |

Table caption in chunk: "Table 3: Performance comparison on failure repair. LO and RC respectively represent the failure location and root cause."

> "Especially when both the failure root location and the root cause information are provided simultaneously, the repair success rate reaches 66.8%, and the new error rate is only 2.8%, demonstrating a more effective and safer repair outcome."

> "When neither the failure location information nor the root cause information is provided, a large number of new errors are introduced, indicating that the repair behavior is unreliable."

## Sensitivity to localization and root-cause information
**Covers:** Agentic workflow repair sensitivity by root-cause category

> "Agentic Workflow Repair Team related to formatting (F1.2), encoding (F1.6) have a relatively low sensitivity to the failure location and root cause information. Even in the absence of clear guidance, they can often be repaired."

> "We also observe that underlying causes that require deeper semantic understanding (e.g., F1.5 Poor Prompt Design) exhibit a substantial decrease in repair performance when root cause information is absent."

> "Moreover, when the failure root location is further removed, the repair rate continues to drop."

Second analysis in chunk: root causes located closer to the lower-right region of Figure 7 correspond to higher repair success rates and lower repair costs and are therefore easier to repair; the size of each point represents the number of failures labeled as that root cause.

## Repair difficulty by root-cause level and node type (Figure 7)
**Covers:** Agentic workflow repair rates across root-cause categories and node types

> "We can find that agent-level root causes are clustered in the region with high repair success rates and low iteration costs, indicating that they are relatively easy to repair through targeted modifications."

> "In contrast, structure-level root causes, particularly those involving control logic, node dependencies, or task decomposition, exhibit lower repair success rates and require more repair iterations."

> "F2.1 (Missing input verification) is an exception: although it is related to workflow orchestration, it can often be repaired by simply adding input validation mechanisms, resulting in a relatively high repair success rate."

Node-type repair rates from Figure 7 ("Repair Rate (Different Node)", Successful vs. Unsuccessful Repair):

| Node type | Repair rate |
|---|---|
| Code & template node | 100% |
| Knowledge node | 78.3% |
| Logic & control node | 75.9% |
| Tool & integration node | 61.8% |
| LLM & Agent node | 60.8% |

> "We can see that nodes with more deterministic structures, such as code and template nodes, exhibit consistently higher repair success, whereas LLM & Agent nodes and tool & integration nodes remain more difficult to repair."

> "Failures originating from LLM & Agent nodes and tool and integration nodes are harder to repair, indicating that these nodes should be treated as high-risk components."

> "For more deterministic components, such as code, template, and knowledge nodes, developers can rely on stricter specifications and automated checks, as errors in these nodes are more likely to be localized and fully repairable."

## Discussion: why repairs fail and what to do
**Covers:** Unrepaired-case analysis, automated-repair recommendations, and developer guidelines

Three main reasons for cases that are not repaired:

1. "the bottleneck of the repair agent's capabilities, making it difficult to obtain reliable correct answers, which often leads to incorrect repair directions"
2. "the inability to break out of cognitive boundaries, which result in very few or no attempts at repair"
3. "platform mechanism restrictions, which make it difficult for ordinary developers to avoid current failures"

Recommendations for future automated failure repair systems:

- (i) "for collaborative repair teams, it is encouraged for them to actively challenge existing assumptions and explore different viewpoints" by "constructing broader or opposing test scenarios" to "overcome cognitive biases" and go "beyond the current reasoning scope of the team"
- (ii) "incorporating memory mechanisms or template-based repair strategies can be beneficial, as repair agents may have encountered similar workflow failures in the past, yet such experiences are often underutilized, preventing effective knowledge transfer across repair attempts"

Actionable developer guidelines:

- (i) "Clear role specification and modular prompt design can mitigate planning errors and response misalignments, two of the most frequent failure root cause categories we observed (related with F1.3 Response content deviation, F1.5 Poor Prompt design)."
- (ii) "Explicit input and output validation should be incorporated into nodes to prevent cascading errors from malformed data (related with F1.2 Response formatting error, F2.1 Missing input validation)."
- (iii) "Comprehensive checks or fallback mechanisms, such as" [chunk text truncates here]

**Covers:** agentic workflow repair approaches and related team findings.
