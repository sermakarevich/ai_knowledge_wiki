> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Validation Tasks and Configurations
**In one sentence:** Reported skill gains can only be judged and reused if tasks and configurations used for validation are documented, harnesses support assessment and multi-skill coordination, and validity is scoped to the studied 87 tasks, eight domains, three models, and three harnesses.
## Key points
- Validation reporting should state tasks and configurations used so users can judge whether reported gains apply to their setting and decide what to retest before deployment.
- Harness support should connect candidate assessment, execution, and multi-skill coordination, including identifying unsupported operations, checking prerequisites, and tracking which guidance agents use.
- Organization tooling should derive stage objectives and artifact dependencies, retain intermediate results, and flag downstream operations or checks affected by changes.
- Tools must represent both results passed between Skills and conditions for checking them, because when an upstream artifact changes its consumers may need to rerun and earlier checks may become invalid.
- Authoring practices provide concrete variables for controlled experiments on individual content changes and their interactions, combining pass rates with evidence of guidance use.
- Further evaluation should test transfer across tasks, configurations, and Skill combinations, including selection and interference in larger libraries, and assess execution time, token use, and maintenance effort against gains.
- The study scope is 87 tasks across eight domains, three models, and three harnesses with candidates from snapshots of two public platforms, with RQ2 using 23 tasks and RQ3 using 41 tasks under the selected configuration for each model.
---
## Harness Design and Automation
**Covers:** validation setup: tasks and configurations used

> "Our findings motivate harness support that connects candidate assessment, execution, and multi-Skill coordination."

- Tools could "identify unsupported operations, check prerequisites, and track which guidance agents use."
- RQ3 suggests "deriving stage objectives and artifact dependencies, retaining intermediate results, and flagging downstream operations or checks affected by changes."
- Automating these capabilities would "connect planning with recovery and revision, while requiring evaluation of the correctness and cost of automatically generated organization instructions."
- Manually constructed organization schemes "provide a starting point for studying automatic inference of these dependencies and their maintenance during execution."
- Organization results imply tools need to represent both results passed between Skills and conditions for checking them; a harness could "track these relationships and retain source artifacts for inspection."

## Evaluation and Generalization
**Covers:** validation setup: tasks and configurations used

> "tasks and configurations used for validation would further help users judge whether reported gains apply to their setting and decide what to retest before deployment."

- Authoring practices provide "concrete variables for controlled experiments on individual content changes and their interactions."
- Guidance: "Combining pass rates with evidence of guidance use can help explain their effects, following the process perspective of Skill-Use [12]."
- Further evaluation can "test transfer across tasks, configurations, and Skill combinations, including selection and interference in larger libraries [10]."
- Cost assessment: "Execution time, token use, and maintenance effort can help assess whether the gains justify adoption costs."
- Experimental design: "Experiments can vary recovery guidance, acceptance criteria, and revalidation triggers separately, then test their combinations to identify interactions."
- Adoption check: "Recording whether agents read and act on the revised instructions can help distinguish limited adoption from ineffective guidance."
- Stability: "Independent task sets are also needed to evaluate the stability of operation-support reranking."

## Threats to Validity — Construct, Internal, External
**Covers:** validation setup: tasks and configurations used

Construct Validity:

- "We use the original task verifiers to compare pass rates under consistent acceptance criteria, and examine execution trajectories and final artifacts to assess how Skill content is used."
- This measure "captures downstream utility in terms of task completion, leaving partial completion and execution cost outside its scope."
- "Atomic operation-based reranking uses common operation representations, support labels, and scoring rules, with utility evaluated through candidates' actual execution outcomes."
- "LLM-based operation extraction and support judgments use source evidence but may still introduce annotation errors that affect candidate rankings."
- "The scores assigned to support labels are heuristic choices. Different label scores or operation granularities could change candidate rankings and the resulting selection gains."

Internal Validity:

- "Each run starts from a fresh environment, and we compare conditions on the same task under the same configuration, which reduces interference from residual state and configuration differences."
- "Skill conditions provide both content and an explicit request to consult and use it, whereas No-Skill provides neither. Gains relative to No-Skill therefore reflect this combined setting."
- "RQ2 retains candidates' original content and resources and compares content with execution evidence to identify authoring features associated with utility."
- "Because candidate attributes may vary together, these insights concern associations observed during reuse."
- "RQ3 retains the same available Skill set, with organization instructions constructed solely from task descriptions and the corresponding Skills and reviewed by another author."
- "Skill-use order, stage objectives, and artifact handoffs still involve author choices, and we therefore interpret gains at the level of complete organization schemes."

External Validity — tasks and configurations table:

| Dimension | Value in chunk |
|---|---|
| Total tasks | 87 tasks |
| Domains | eight domains |
| Models | three models |
| Harnesses | three harnesses |
| Candidate Skill source | snapshots of two public platforms |
| Corpus filters | English-language Skills with complete content and some evidence of adoption |
| RQ2 tasks | 23 tasks under the selected configuration for each model |
| RQ2 candidate restriction | top five Skills retrieved for each task |
| RQ3 tasks | 41 tasks under the selected configuration for each model |

> "Generalization to other languages, newly published or less widely adopted Skills, open-ended workflows, and other configurations requires further study."
