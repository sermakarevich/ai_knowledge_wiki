> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Candidate Retrieval and Reranking
**In one sentence:** Five marketplace candidates are aggregated by relevance rank (M1–M5) and reranked by atomic-operation support scores (MR1–MR5) to test whether relevance predicts utility, feeding a utility-grounded authoring analysis over comparison groups.
## Key points
- Five marketplace candidates per task are reranked by descending atomic-operation match score as MR1–MR5, reusing execution results to aggregate pass rates by rank.
- Within each configuration, reranking gain is the mean task-level pass-rate difference between MR1 and M1 (Section 3.3).
- Candidates with higher relevance ranks do not necessarily yield higher downstream utility (Section 4.2), differing in operation coverage, inputs and outputs, and applicability conditions.
- Atomic operations are defined as "basic operation units explicitly described in the source that act on concrete objects and have identifiable outcomes," extracted with Claude-opus-4.6 from task instructions and from SKILL.md plus supporting files.
- Each task operation is labeled Full (1), Partial (0.5), Absent (0), or Conflicting (−1), scored as `Match(t,s) = (N_F + 0.5 N_P − N_C) / |O_t|` averaged equally across operations (Eq. 3).
- The authoring-practices unit of analysis is a candidate comparison group for the same task and configuration, organized into five stages: Preparation, Adaptation, Implementation, Verification, and Correction.
- The initial sample is 10 groups covering nine tasks and 210 trajectories drawn from 1,449 RQ2 runs forming 69 comparison groups (three runs under each of seven conditions); analysis follows case comparison, LLM induction with Claude-opus-4.6, and author review.
---
## Relevance-rank aggregation
**Covers:** relevance ranks M1–M5 and reranked ranks MR1–MR5 (Section 3.3)

> "are aggregated across tasks by relevance rank M1–M5 to examine how relevance rankings relate to observed utility."

> "We rerank the five marketplace candidates by descending score as MR1–MR5 and reuse execution results to aggregate pass rates by rank."

> "Within each configuration, reranking gain is the mean task-level pass-rate difference between MR1 and M1 (Section 3.3)."

| Rank set | Meaning |
|---|---|
| M1–M5 | Original marketplace relevance ranks aggregated across tasks |
| MR1–MR5 | Candidates reranked by descending atomic-operation match score; execution results reused to aggregate pass rates by rank |
| Reranking gain | Mean task-level pass-rate difference between MR1 and M1 within each configuration |

## Atomic-operation reranking (Section 3.5.2)
**Covers:** Section 3.5.2 Atomic-operation Reranking

> "The candidate utility comparison shows that Skills with higher relevance ranks do not necessarily yield higher downstream utility (Section 4.2)."

Candidates for the same task differ in operation coverage, inputs and outputs, and applicability conditions. Reranking examines how their procedures support required task operations and which steps the agent still needs to supply.

Task requirements and Skill procedures are decomposed into atomic operations for item-by-item comparison. An LLM extracts actions, objects, inputs or parameters, and constraints from task instructions [13]. For Skills, procedures or interfaces are extracted from SKILL.md and available supporting files, recording objects, inputs and outputs, applicability conditions, and resources, along with source locations and excerpts [13, 16]. These representations support assessment, while execution uses the original Skill content. Both extractions use Claude-opus-4.6.

For each task operation, assessment checks whether the candidate's procedures meet the object, input, output, and constraint requirements, distinguishing:

- support requiring only task-parameter binding from support requiring additional substantive logic;
- multiple Skill operations may jointly meet a requirement, but their connections must have source evidence, and missing steps cannot be supplied to establish full support.

Claude-opus-4.6 performs the LLM-based support assessment [52, 53], receiving the task's atomic operations, the candidate Skill's operation descriptions, and corresponding source excerpts, returning one label per task operation in JSON format:

| Label | Score | Verbatim criterion |
|---|---|---|
| Full | 1 | "The required operation can be performed through task-parameter binding alone, with no identified conflict with the task's explicit constraints." |
| Partial | 0.5 | "Relevant support is provided without an identified constraint conflict, but additional substantive logic or decisions are required." |
| Absent | 0 | "No evidence of support for the operation is found." |
| Conflicting | −1 | "The provided procedure violates an explicit task constraint, and the Skill provides no alternative compatible with that constraint." |

Heuristic scores 1, 0.5, 0, −1 distinguish full support, support requiring additional logic, missing support, and explicit conflicts, averaged equally across task operations:

Let `O_t` denote the atomic operation set for task `t`, and let `N_F`, `N_P`, and `N_C` count the Full, Partial, and Conflicting judgments for candidate Skill `s`:

```text
                N_F + 0.5 N_P − N_C
Match(t, s) = ─────────────────────  (3)
                       |O_t|
```

## Utility-grounded authoring practices (Section 3.5.3)
**Covers:** Section 3.5.3 Utility-Grounded Authoring Practices

Unit of analysis is a candidate comparison group for the same task and configuration, used to identify authoring requirements associated with downstream utility. Pass-rate differences are combined with Skill content, execution trajectories, and final deliverables to examine how content requirements are adopted and the corresponding task outcomes.

Drawing on prerequisites and adaptation needs [2], procedural guidance and verification [3], and program refinement through execution feedback and self-verification [32, 54], observations are organized into five stages: Preparation, Adaptation, Implementation, Verification, and Correction. Analysis followed three steps: case comparison, LLM induction, and author review.

| Quantity | Exact number from chunk |
|---|---|
| RQ2 runs forming comparison groups | 1,449 runs form 69 comparison groups, each containing three runs under each of seven conditions |
| Initial sample | 10 groups: five contrasting marketplace candidates that pass all three runs with those that fail all three, plus five with this contrast between the benchmark-supplied Skill and marketplace candidates |
| Initial-sample coverage | Nine tasks and 210 trajectories, including each group's No-Skill runs |

Using the operation representations in Section 3.5.2, the authors compared procedures, resources, and constraints provided by each candidate, checking whether requirements were present, read, or followed, and comparing execution behavior and deliverables.

Following prior work [2], Claude-opus-4.6 identified candidate patterns from task requirements, original Skill content and resources, operation representations from both sides, execution trajectories, final deliverables, and verification results, examining relationships across the five stages. For each candidate pattern the model returned its name, description, content and execution evidence, and potential counterexamples in JSON format. Source locations, trajectory excerpts, or deliverable evidence linked observations to interpretations [19].

Two authors checked patterns and source evidence, distinguishing missing content requirements, requirements present but not followed, and support supplied by the agent during execution, and examined alternative explanations. They merged similar patterns, clarified category boundaries, resolved disagreements through discussion, and revised or removed unsupported explanations [20]. Cases from groups with smaller or no outcome differences were added to examine recurrence and scope, with previously analyzed cases revisited. The two authors then derived concrete authoring requirements specifying the operations or resources concerned, applicability conditions, and supporting evidence, grouped into the five-stage framework by primary stage of use. For each practice they record the corresponding tasks and configurations, content and execution evidence, and counterexamples, distinguishing insights based on recurring observations from those based on a single case.
**Covers:** Sections 3.5.2–3.5.3; relevance ranks M1–M5 / MR1–MR5 and reranking gain (Section 3.3)
