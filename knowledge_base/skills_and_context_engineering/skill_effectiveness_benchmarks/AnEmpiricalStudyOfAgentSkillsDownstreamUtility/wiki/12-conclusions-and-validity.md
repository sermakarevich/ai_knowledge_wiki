[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Conclusions and Validity
**In one sentence:** The study concludes that Skill utility varies by model–harness configuration and can be improved by operation-support reranking and objective/dependency-based organization, subject to validity limits from only three repetitions per condition, same-task-set reranking, and small uneven RQ3 groups.
## Key points
- Each condition is repeated three times, with outcomes averaged within each task and then averaged equally across tasks to reduce the influence of individual runs.
- With only three repetitions per task and condition, task-level pass rates have limited resolution and remain sensitive to execution randomness [59].
- RQ2 isolates selection-order effects by comparing gains before and after reranking on the same candidate set and existing execution records.
- The reranking method was motivated by observations on the current task set, so stability of its gains requires evaluation on independent tasks.
- RQ3 group differences may reflect task composition because the five- and six-Skill groups contain only six and five tasks, respectively.
- On 87 SkillsBench tasks, the same Skills vary in utility across model–harness configurations, and relevance rankings do not fully reflect candidate utility.
- Reranking by task-operation support improves first-choice pass rates across the three evaluated configurations, and with the Skill set unchanged, schemes specifying stage objectives or artifact dependencies achieve higher overall pass rates than specifying order alone.
---
## Conclusion validity
**Covers:** Conclusion Validity paragraph (chunk lines 3–21)

| Claim | Detail from chunk |
|---|---|
| Repetition design | "We repeat each condition three times, average outcomes within each task, and then average equally across tasks to reduce the influence of individual runs on aggregate comparisons." |
| Resolution limit | "With only three repetitions per task and condition, task-level pass rates have limited resolution and remain sensitive to execution randomness [59]." |
| RQ2 control | "RQ2 compares gains before and after reranking using the same candidate set and existing execution records, focusing the comparison on changes in selection order." |
| RQ2 generalizability limit | "Because the reranking method was motivated by observations on the current task set, the stability of its gains requires evaluation on independent tasks." |
| RQ3 confound | "RQ3 examines organization gains by supplied Skill count. The five- and six-Skill groups contain six and five tasks, respectively, so group differences may also reflect task composition." |

## Conclusion
**Covers:** Section 7 Conclusion (chunk lines 24–45)

> "We study the downstream utility of Agent Skills on 87 SkillsBench tasks, combining controlled execution with comparisons of Skill content and analysis of execution trajectories."

- "The utility of the same Skills varies across model–harness configurations, and relevance rankings do not fully reflect candidate utility."
- "Reranking by task-operation support improves first-choice pass rates across the three evaluated configurations."
- "With the Skill set unchanged, schemes specifying stage objectives or artifact dependencies achieve higher overall pass rates than specifying order alone."
- "Content and trajectory comparisons provide case evidence for authoring practices concerning deliverable verification, revalidation after changes, and dependency recovery, organized within a five-stage Skill authoring framework."
- "These findings link Skill content, actual use, and task outcomes, informing decisions about Skill authoring, selection, and organization."

## Data availability and references
**Covers:** Data Availability + References start (chunk lines 47–80)

- "All materials supporting this study, including experimental data, execution records, analysis scripts, and paper sources, are available at https://anonymous.4open.science/r/skill_utility-D2C6."
- References [1]–[8] visible in this chunk cover the Agent Skills Specification, downstream-adaptation and SKILL.md anatomy studies, security-vulnerabilities study, Claude-skills analysis, SkillNet, LLM-generated-skills ablation, and SkillsBench benchmarking.
