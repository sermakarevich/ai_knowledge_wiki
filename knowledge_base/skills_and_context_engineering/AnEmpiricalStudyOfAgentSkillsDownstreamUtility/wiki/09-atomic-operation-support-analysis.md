[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Atomic Operation Support Analysis
**In one sentence:** Atomic-operation matching distinguishes candidates by usable support for required task operations — not just topical relevance — and reranking by that support raises first-choice pass rates by 4.35–5.80 percentage points.
## Key points
- Atomic-operation matching scores directly usable support, support requiring additional substantive logic, absent support, and constraint conflicts against individual task requirements (per Section 3.5.2).
- On lab-unit-harmonization, MR1 is the original M2 (clinical-data-cleaner), while M1's conversion interface requires known source and target units.
- M2 provides unit-standardization guidance, a drop strategy for incomplete rows, outlier detection using clinical thresholds, and reference-range checks beyond known-unit conversion.
- Although both candidates concern medical unit processing, they differ in operations supported and steps left for the agent to supply.
- In one successful GPT + Codex run with M2, the agent reads the Skill's threshold reference file, removes incomplete rows, converts numeric formats, processes units per feature, and checks output formats, missing values, and numeric ranges.
- Skill utility depends not only on relevance to the task but also on usable support for its required operations.
- Finding 2b: within the same candidate sets, atomic-operation reranking raises first-choice pass rates by 4.35–5.80 percentage points over relevance ranking.
- Content and execution analysis yields 17 authoring practices in 5 stages (Table 6) covering conditions of use, execution procedures, and required outcomes.
---
## Atomic-operation scoring
**Covers:** atomic-operation matching for assessing task-requirement support — scoring rubric

Atomic operation matching distinguishes the specific support candidates provide and the prerequisites for using it. The score in Section 3.5.2 accounts for directly usable support, support requiring additional substantive logic, absent support, and constraint conflicts, relating candidate scores to individual task requirements.

## M1 vs M2 on lab-unit-harmonization
**Covers:** atomic-operation matching for assessing task-requirement support — lab-unit-harmonization comparison

Whereas M1's conversion interface requires known source and target units, M2 provides unit-standardization guidance, a drop strategy for removing incomplete rows, operations for detecting outliers using clinical thresholds, and reference-range checks. These provisions address the required cleaning and anomaly-detection steps beyond conversion between known units. Although both candidates concern medical unit processing, they differ in the operations supported and the steps left for the agent to supply.

On lab-unit-harmonization, MR1 is the original M2 (clinical-data-cleaner).

## Execution trajectory evidence
**Covers:** atomic-operation matching for assessing task-requirement support — GPT + Codex run with M2

In one successful GPT + Codex run with M2, the agent reads the Skill's threshold reference file, removes incomplete rows, converts numeric formats, and processes units for each feature. It also checks output formats, missing values, and numeric ranges. This run links the candidate's reference resources to concrete processing steps, showing how operation support is used during execution.

> "suggest that Skill utility depends not only on relevance to the task but also on usable support for its required operations."

Together with the overall reranking gains, these observations support that claim.

## Finding 2b: operation support improves utility
**Covers:** atomic-operation matching for assessing task-requirement support — Finding 2b result

> "Finding 2b: Selecting Skills by their support for required operations improves downstream utility. Within the same candidate sets, atomic-operation reranking raises first-choice pass rates by 4.35–5.80 percentage points over relevance ranking."

| Comparison | Gain |
|---|---|
| Atomic-operation reranking vs relevance ranking (first-choice pass rate, same candidate sets) | +4.35–5.80 percentage points |

## Utility-grounded authoring framework (Table 6)
**Covers:** atomic-operation matching for assessing task-requirement support — Section 4.2.3 and Table 6 (17 practices, 5 stages)

Beyond task relevance and operation matching, downstream utility also relates to how Skill content specifies conditions of use, execution procedures, and required outcomes. The framework groups practices into five stages by their primary use; each applies to the relevant operations or resources.

| Stage | Practice | Description |
|---|---|---|
| PREPARATION (4 practices) | P1 Define Applicability Boundaries | State the supported tasks, objects, and conditions, including cases in which the Skill does not apply. |
|  | P2 Link References to Operations | At each operation that needs a reference, specify its location, when to consult it, and how to use it. |
|  | P3 Specify Environment Requirements | List required tools, versions, and environment conditions, with readiness checks and setup steps. |
|  | P4 Specify Access Requirements | State authentication methods and required permissions, and explain how to confirm resource access. |
| ADAPTATION (3 practices) | A1 Explain Selection Criteria | Explain which task conditions justify each method or parameter choice. |
|  | A2 Define Data Semantics | Define input and output meanings, including units, conventions, mappings, missing-value rules, and their basis. |
|  | A3 Mark Replaceable Example Parameters | Mark values to replace and structures to retain when adapting examples or templates. |
| IMPLEMENTATION (4 practices) | I1 Provide Referenced Resources | Include referenced scripts and resources or provide a valid way to obtain them; verify their locations. |
|  | I2 Document Resource Invocation | Provide executable invocation instructions, required arguments, input formats, and expected outputs. |
|  | I3 Specify Operation Dependencies | State necessary ordering and explain how intermediate files, data, or states pass to later operations. |
|  | I4 Preserve Outcomes Across Alternatives | Define the results and constraints that alternative methods must preserve, including any additional steps required. |
| VERIFICATION (3 practices) | V1 Define Acceptance Criteria | For each key requirement, identify what to check and the criteria for passing. |
|  | V2 Validate Final Deliverables | Identify the actual deliverable and require checks of its contents and final state. |
|  | V3 Specify Revalidation Triggers | Specify which changes invalidate earlier checks and which results must be checked again. |
| CORRECTION (3 practices) | C1 Explain Diagnosis and Recovery | Explain how to diagnose relevant failures and which corrective actions to take. |
|  | C2 Define Retry Boundaries | State what must change before retrying and when to stop or switch methods. |
|  | C3 Preserve Justified Acceptance Criteria | Preserve justified acceptance requirements during repair; revise them only with evidence that they are incorrect or inapplicable. |

Preparation and Adaptation address the conditions under which Skill support can be used for the current task. Preparation specifies applicability boundaries, reference use, and environment and access prerequisites (P1–P4), helping the agent assess applicability and prepare for use. Adaptation connects general guidance to the task by explaining method and parameter choices, input and output semantics, and the parts of examples that require replacement (A1–A3).

Implementation concerns whether Skill content translates its stated capabilities into concrete operations. Beyond naming scripts or describing tools, content needs to provide accessible resources and explicit invocation instructions, including required parameters, input formats, and expected outputs (I1–I2). For procedures involving multiple steps, it should explain how intermediate data or states pass between operations and which outcomes and constraints alternative methods must preserve (I3–I4).

Verification and Correction address whether execution results meet task requirements and how to proceed when execution is blocked. Verification specifies acceptance criteria, the actual deliverable, and conditions for revalidation after changes (V1–V3), so that checks cover the final delivery state. Correction explains diagnosis and recovery, defines when to retry or switch methods, and preserves justified acceptance requirements during repair (C1–C3).
