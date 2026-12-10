> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Paradigm Realization and Trajectory Timing
**In one sentence:** Progressive Disclosure shifts skill use into middle and late trajectory phases and turns more resource accesses into observable local work, with higher ERU rate and uptake intensity than Baseline.
## Key points
- Skill-step timing shifts later under Progressive Disclosure: Early/Middle/Late shares move from 69.5% / 21.9% / 8.5% in Baseline to 59.4% / 25.1% / 15.5%.
- The distributed-skill-trial rate rises from 20.7% to 48.4%, meaning agents return to support resources while implementing, checking, and repairing rather than reading a larger instruction once.
- Progressive Disclosure carries more skill use into middle and late trajectory phases while also increasing the absolute amount of skill use within each phase (Figure 5, 5% bins of normalized trajectory position).
- ERU is a stricter Resource Routing Quality measure: a resource event counts only when the agent consumes resource content, helper output, or diagnostic signal into observable local progress, validation, correction, or credible blocker diagnosis.
- Extracted resource events increase from 717 (Baseline) to 1,902 (Progressive Disclosure) over 410 trajectories per condition, with mean ERU-positive uptake events per trajectory rising from 1.33 to 3.92.
- ERU rate rises from 76.0% (Baseline) to 84.6% (Progressive Disclosure); trajectories with ≥2 ERU-positive events rise from 95/410 to 335/410, and with ≥5 from 11/410 to 118/410.
- RQ4 framing holds that pass-rate metrics alone do not capture the layout intervention, so task attributes are used as moderators via workflow type (what the agent must do) and validation type (how success is accepted) alongside inherited SkillsBench domain labels.
---
## Skill-step timing (Baseline vs Progressive Disclosure)
**Covers:** skill-step timing table; distributed-skill-trial rate; Figure 5

| Condition | Early | Middle | Late |
|---|---|---|---|
| Baseline | 69.5% | 21.9% | 8.5% |
| Progressive Disclosure | 59.4% | 25.1% | 15.5% |

- Distributed-skill-trial rate rises from 20.7% to 48.4%.
- Verbatim: "Progressive Disclosure changes the work loop. Agents do not only read a larger instruction once, but return to support resources while implementing, checking, and repairing."
- Figure 5: "Skill-step timing in the Baseline–Progressive Disclosure comparison. Columns are 5% bins of normalized trajectory position. Color encodes absolute Skill-related steps per trial. The main visible shift is that PD carries more Skill use into middle and late trajectory phases while also increasing the absolute amount of Skill use within each phase."

## Resource Routing Quality (ERU)
**Covers:** Section 4.4.2 Resource Routing Quality; Table 6 (410 trajectories per condition)

- Verbatim definition: "A resource event contributes to ERU only when the agent consumes the resource content, helper output, or diagnostic signal and turns it into observable local progress, validation, correction, or credible blocker diagnosis."
- Non-counted behavior includes scanning directories, probing wrong paths, reading generic background material, or invoking a helper without using the resulting signal.
- Table 6: RQ3 Resource Routing Quality evidence; "Events" counts extracted Skill-resource events; "Mean yes" counts only ERU-positive events consumed into local implementation, validation, correction, or credible diagnosis.

| Condition | ERU rate | Events | Mean events /traj. | Mean yes /traj. | ≥2 yes traj. | ≥5 yes traj. |
|---|---|---|---|---|---|---|
| Baseline | 76.0% | 717 | 1.75 | 1.33 | 95/410 | 11/410 |
| Progressive Disclosure | 84.6% | 1902 | 4.64 | 3.92 | 335/410 | 118/410 |

- Verbatim finding: "The RQ3 finding reveals that the PD layout drives agents to open more support resources, revisit them later, and turn more of those signals into concrete local work."
- Verbatim caveat: "even when final outcome translation is incomplete or blocked by task-specific constraints, the PD paradigm is behaviorally realized, thereby changing the agent's runtime reasoning and execution path."
- Verbatim: "This metric is therefore best read as process evidence for how the layout changes resource use."
- RQ answer (verbatim): "Progressive Disclosure is reflected in runtime behavior, driving agents to access more distinct files, execute downstream revisitations, and more frequently translate those interactions into ERU-positive local uptake."

## Task-dependent framing (RQ4 setup)
**Covers:** Section 4.5 Task-Dependent Effects (RQ4) intro; Figure 6 schema; Figure 7 and Table 7 headers

- RQ4 asks when the RQ3 resource-use changes translate into the RQ2 outcome and efficiency changes; task-level ERU rates remain heterogeneous.
- Dual-coordinate schema: retained source-provided domain labels plus two mechanism-facing labels — workflow type ("what the agent must do") and validation type ("how success is accepted").
- Figure 6: task-type labeling schema; domain labels inherited from source benchmark, workflow and validation types added for interpreting task-dependent process–outcome patterns.
- Figure 7 (headers only in chunk): process–outcome alignment across selected task strata; x-axis is PD-minus-Baseline change in ERU-positive events per trajectory, y-axis is strict-pass-rate delta; color marks pass-delta sign, marker area marks number of tasks.
- Table 7 (header only in chunk): "Selected RQ4 task-type empirical translation patterns. Deltas are Progressive Disclosure minus Baseline."
