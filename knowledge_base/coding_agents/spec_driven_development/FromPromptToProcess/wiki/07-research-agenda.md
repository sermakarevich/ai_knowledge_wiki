> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Research Agenda
**In one sentence:** Evaluating AI development frameworks requires going beyond final-solution benchmarks to assess intermediate artifacts, grounding, permissions, artifact maintenance, and longitudinal team impact through five proposed lines of research.
## Key points
- Evaluation must go beyond final-solution benchmarks: SWE-bench and related works [15, 30] brought agents closer to real maintenance tasks, but frameworks such as BMAD, Reversa, and Spec Kit also produce intermediate artifacts that affect implementation quality, human review, and future maintenance and therefore must be evaluated.
- Process-oriented benchmarks should capture the complete cycle — understand the task, specify, plan, decompose, implement, test, review, and update documents — so frameworks reaching the same final result through different processes can be compared, using metrics such as specification completeness, consistency between artifacts, rate of human review required, number of corrections per phase, stability of decisions, and quality of the audit trail.
- Context and grounding metrics should measure whether the agent used the right repository evidence — coverage of relevant files, citation of internal sources, gap detection, absence of nonexistent APIs, and adherence to architectural decisions — with grounding hooks in Spec Kit Agents as a promising direction [27] that still leaves room for model-independent metrics.
- Permission governance and security research should investigate how to express policies for what commands the agent can execute, which files it can modify, when it needs approval, how to handle secrets, restrict the network, and audit extensions, a line especially important for integrated-execution platforms and community kits.
- Maintenance of living artifacts research should study drift between specs, plans, tasks, tests, and implementation when the specification becomes a source of truth, including automatically detecting when a code change invalidates a specification or when a new architectural decision requires updating earlier artifacts.
- Longitudinal studies on real teams using frameworks for weeks or months should measure productivity, defects, review quality, onboarding, satisfaction, token cost, incidents, and maintenance to separate novelty gains from structural gains, since isolated reports are not enough to evaluate organizational impact.
---
## Beyond final-solution benchmarks
**Covers:** Section 7 Research Agenda — framing

Evaluating AI development frameworks requires going beyond final-solution benchmarks. SWE-bench and related works were "fundamental to bring agents closer to real maintenance tasks" [15, 30], but frameworks such as BMAD, Reversa and Spec Kit also produce intermediate artifacts. "These artifacts must be evaluated, because they affect implementation quality, human review and future maintenance."

## Process-oriented benchmarks
**Covers:** Section 7 Research Agenda — Process-oriented benchmarks

Benchmarks should capture the complete cycle: "understand the task, specify, plan, decompose, implement, test, review and update documents." This would allow comparing frameworks that reach the same final result through different processes. Possible metrics include specification completeness, consistency between artifacts, rate of human review required, number of corrections per phase, stability of decisions and quality of the audit trail.

## Context and grounding metrics
**Covers:** Section 7 Research Agenda — Context and grounding metrics

"We need to measure whether the agent used the right evidence from the repository: coverage of relevant files, citation of internal sources, gap detection, absence of nonexistent APIs and adherence to architectural decisions." Work on grounding hooks in Spec Kit Agents points to a promising direction [27], "but there is still room for model-independent metrics."

## Permission governance and security
**Covers:** Section 7 Research Agenda — Permission governance and security

"Agentic frameworks need permission models." Research should investigate how to express policies: "which commands the agent can execute, which files it can modify, when it needs to ask for approval, how to handle secrets, how to restrict the network and how to audit extensions." This line is "especially important for integrated-execution platforms and community kits."

## Maintenance of living artifacts
**Covers:** Section 7 Research Agenda — Maintenance of living artifacts

"If the specification becomes a source of truth, it needs to stay aligned with the code." Research should study "the drift between specs, plans, tasks, tests and implementation." A relevant contribution would be "to automatically detect when a code change invalidates a specification, or when a new architectural decision requires updating earlier artifacts."

## Longitudinal studies on real teams
**Covers:** Section 7 Research Agenda — Longitudinal studies on real teams

"Isolated reports are not enough to evaluate organizational impact." Longitudinal studies should "observe teams using frameworks for weeks or months, measuring productivity, defects, review quality, onboarding, satisfaction, token cost, incidents and maintenance." This type of study "would help separate novelty gains from structural gains."

## Empirical questions for future evaluations
**Covers:** Section 7, Table 7

Table 7 lists one empirical question per dimension:

| Dimension | Empirical question |
| --- | --- |
| Specification | Do specs generated by the framework reduce ambiguities or merely shift ambiguity to another artifact? |
| Context | Does the agent consult the correct repository evidence before proposing changes? |
| Roles | Does decomposition into specialized agents improve quality or increase coordination overhead? |
| Execution | Does autonomy reduce total time without increasing incidents or rework? |
| Validation | Do checklists, gates and artifacts detect errors before the merge? |
| Portability | Does the workflow remain usable when switching IDE, model or vendor? |

## Conclusion (as included in this chunk)
**Covers:** Section 8 Conclusion (included in chunk 07 body)

AI development frameworks mark "an important transition in software engineering assisted by language models. The unit of work is no longer the isolated prompt and becomes a process with state, roles, artifacts and validation." GitHub Spec Kit, OpenSpec, BMAD Method, Get Shit Done (GSD), Spec Kitty and Reversa "show different facets of this transition: specification-driven development in full and lightweight variants, agile methodology by roles, context engineering over the agent, flows with worktree isolation and review, and reverse documentation of legacy systems."

The proposed taxonomy "organizes these facets into six dimensions: specification, context, roles, execution, validation and portability." The comparison suggests that "solid frameworks need to balance autonomy with governance. The more agents execute real tasks in repositories, terminals and browsers, the more traceability, permission, human review and the quality of intermediate artifacts matter."

"The field is still taking shape. Many productivity claims remain based on demonstrations, documentation or anecdotal experience. The next step is empirical: comparing complete processes, measuring specification quality, evaluating grounding in real repositories, auditing extensions and studying longitudinal use on teams." Without this basis, "AI frameworks run the risk of merely institutionalizing 'vibe coding' with an extra layer of terminology. With rigorous evaluation, they can become a new layer of software engineering: processes readable by humans and executable by agents."

The chunk also includes a Generative AI Use Statement: the author conducted the research and wrote the manuscript, using "Grammarly tools to improve textual agreement and Claude Opus 4.7 to support text structuring and translation into English," then "reviewed and edited the content as needed and takes full responsibility for the content of the publication."
