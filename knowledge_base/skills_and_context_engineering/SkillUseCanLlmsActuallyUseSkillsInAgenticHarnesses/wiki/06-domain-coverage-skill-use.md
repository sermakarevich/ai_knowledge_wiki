> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Domain Coverage of SKILL-USE
**In one sentence:** SKILL-USE pairs 79 real skills with 177 executable tasks across nine domains, each scored by a hidden trajectory-level rubric averaging 7.4 items and 4.8 skill-exclusive requirements, built via a three-stage curate-construct-validate pipeline and evaluated on eight LLMs under Claude Code and Codex where even the best Skill-Use score is only 0.613.
## Key points
- SKILL-USE contains 79 real skill entries paired with 177 executable tasks across nine domains spanning software development, infrastructure, data science, databases, document and content processing, security, and business operations, with no single category dominating.
- The 177 hidden trajectory-level rubrics hold 1,314 scoring items averaging 7.4 per rubric and ranging from 3 to 16, split into Evaluability gates (zero weight), skill-derived Compliance and Boundary (the Skill-Use signal), and task-outcome items outside Skill-Use.
- Task difficulty is proxied by skill-exclusive requirements per task, averaging 4.8 and tailing to 12, so most tasks expose several independent failure points rather than a single checkpoint.
- Construction runs in three stages — curate real skill documents and construct executable tasks, design a trajectory-based scoring rubric per task, then validate every skill-task-rubric triple end to end — with guidelines refined iteratively until audits surface no new failure.
- Candidates are drawn from public GitHub repositories plus SkillsBench [5] and SkillLearnBench [4], curating 79 skills from 105,586 candidates, retaining only skills meeting skill-exclusivity and process-observability criteria and filtering tasks by masked-skill check plus cross-family adversarial review.
- Rubrics are weighted three-tier structures where only skill-derived items contribute to Skill-Use, every item must trace to a distinct skill-exclusive requirement with observable trajectory or artifact evidence, preferring deterministic checks and using a scope-restricted LLM judge only when a rule is unreliable.
- Validation retains only triples satisfying executability in an isolated sandbox, cross-component consistency from skill to task to rubric signal, and rubric reliability checked by replaying rubrics to catch inactive signals, unstable verifiers, format-sensitive failures, and Skill-Use versus task-completion leakage.
- In experiments over eight LLMs (Claude Opus 4.7, Claude Opus 4.8, GPT-5.5, DeepSeek-V4-Pro, GLM-5.1, MiniMax-M3, Kimi-K2.6, Qwen3.6-Max) under Claude Code and Codex, the strongest configuration GPT-5.5 under CC reaches SU only 0.613, and rankings shift by harness (GPT-5.5 leads under CC, Claude Opus 4.8 under Codex), making SU a property of a model-harness configuration.
---
## Domain coverage
SKILL-USE contains 79 real skill entries paired with 177 executable tasks across nine domains, spanning software development, infrastructure, data science, databases, document and content processing, security, and business operations. As shown in Figure 1 (a) and (b), both skills and tasks are broadly distributed across these domains, with no single category dominating the benchmark.

## Rubric composition
Each task is graded by a hidden trajectory-level rubric. The 177 rubrics hold 1,314 scoring items, averaging 7.4 per rubric and ranging from 3 to 16. Figure 1(c) groups these items into four types. Evaluability gates carry zero weight and only flag whether a run is well-formed enough to score. Compliance and Boundary are skill-derived and together form the Skill-Use signal. Task-outcome items record whether the requested result was produced and remain outside Skill-Use.

## Task difficulty
Difficulty is proxied by the number of skill-exclusive requirements per task, those that follow from the skill itself rather than from the task prompt or generic practice. As Figure 1(d) shows, each task carries 4.8 such requirements on average, with a tail reaching 12. Most tasks therefore expose several independent failure points rather than a single checkpoint.

## Data construction
SKILL-USE is constructed in three stages. First collect and curate real skill documents and construct executable tasks for the retained skills. Then design a trajectory-based scoring rubric for each task. Finally validate every skill-task-rubric triple end to end. Figure 2 gives an overview of the pipeline.

Skill curation, task construction, and rubric construction each follow a written guideline that is refined iteratively. The process starts from a short draft, applies it, audits the artifacts, and folds each uncovered failure back as a new rule, repeating until audits surface no new failure. The multi-agent adversarial review enforces the task and rubric guidelines. Appendix B.6 reports the protocol and the failures behind each rule.

### Skill and task construction
Candidate skills are collected from public GitHub repositories and two existing benchmarks, SkillsBench [5] and SkillLearnBench [4]. Real documents are used to preserve the structures, workflows, and tool assumptions encountered in practice, and skills are retained according to two criteria:

- Skill exclusivity. The skill must contain requirements that cannot be inferred from the task request or generic practice, allowing the scored behavior to be attributed to the skill itself.
- Process observability. The skill must constrain how the agent acts and leave verifiable evidence in its trajectory or artifacts, such as tool choices, action ordering, or prohibited operations.

Candidates are ranked and sampled by repository quality and domain coverage, process constraints are screened, and a masked-skill check removes generic requirements. Appendix B.1 reports the funnel and its thresholds. Figure 2 states the pipeline curates 79 skills from 105,586 candidates and builds one in-scope task per skill, giving 177 tasks. For each retained skill, an executable task is constructed within its declared scope that exercises at least one skill-exclusive requirement, uses real assets, and hides the skill's prescribed procedure from the prompt. Two filters guard task quality. The masked-skill check drops any requirement a strong model still meets from the prompt alone, so every scored requirement remains skill-exclusive. A cross-family adversarial review then requires reviewers from different model families to confirm each such requirement, with revisions applied or tasks that cannot be repaired discarded. Detailed descriptions are provided in Appendix B.2 and Appendix B.4.

### Rubric construction
For each task, a weighted rubric with three tiers is constructed. Evaluability gates determine whether the run can be scored, skill-derived items measure Compliance and Boundary, and task-outcome items record whether the requested result was produced. Only skill-derived items contribute to Skill-Use. These items are designed according to two criteria:

- Skill exclusivity. Every scored item must trace to a distinct skill requirement that is not implied by the task prompt or generic practice.
- Observable evidence. Every item must be verified from a specific trajectory event or artifact. Deterministic checks are preferred and a scope-restricted LLM judge is used only when a requirement cannot be expressed reliably as a rule. Appendix B.3 specifies the rubric tiers and the judge.

Each rubric passes the same multi-agent adversarial review detailed in Appendix B.4, with revisions applied before end-to-end validation.

### End-to-end validation
Each assembled skill-task-rubric triple is validated as a whole and only instances satisfying three criteria are retained:

- Executability. All required tools, dependencies, and assets are available in the isolated sandbox, allowing the task to run to completion under the evaluation harness.
- Cross-component consistency. Each task requirement traces to a specific skill requirement, and each rubric item targets an observable signal that the task can produce during execution.
- Rubric reliability. Each rubric is replayed on collected trajectories to identify inactive signals, unstable verifiers, format-sensitive failures, and leakage between Skill-Use and task-completion scoring.

## Experiments
### Experimental setup
Models and harnesses. Eight LLMs from seven families are evaluated, namely Claude Opus 4.7, Claude Opus 4.8, GPT-5.5, DeepSeek-V4-Pro, GLM-5.1, MiniMax-M3, Kimi-K2.6, and Qwen3.6-Max. Each model is evaluated under two agent harnesses, Claude Code (CC) and Codex. Every task runs in an isolated Docker sandbox. Sampling parameters and gateway routing are reported in Appendix D.

Metrics. Trigger, Compliance, Boundary, and their gated aggregate Skill-Use (SU) are reported, as defined in Section 3.1. Model-level metrics are means over evaluation trajectories. Comp.† and Bound.† restrict to traces that trigger the target skill. Rubric items judged by an LLM use GPT-5.4 at temperature 0, following the standard LLM-as-a-judge practice [21].

| Harness | Model | Trigger | Compliance | Boundary | SU | Compliance† | Boundary† | SU+ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Code | Claude Opus 4.7 | 0.966 | 0.609 | 0.712 | 0.599 | 0.606 | 0.709 | 0.637 |
| Claude Code | Claude Opus 4.8 | 0.940 | 0.625 | 0.704 | 0.597 | 0.638 | 0.710 | 0.660 |
| Claude Code | GPT-5.5 | 0.972 | 0.611 | 0.718 | 0.613 | 0.625 | 0.723 | 0.654 |
| Claude Code | DeepSeek-V4-Pro | 0.324 | 0.439 | 0.658 | 0.250 | 0.588 | 0.699 | 0.621 |
| Claude Code | GLM-5.1 | 0.324 | 0.455 | 0.639 | 0.267 | 0.638 | 0.632 | 0.636 |
| Claude Code | MiniMax-M3 | 0.833 | 0.569 | 0.706 | 0.501 | 0.592 | 0.698 | 0.624 |
| Claude Code | Kimi-K2.6 | 0.337 | 0.447 | 0.580 | 0.190 | 0.576 | 0.464 | 0.542 |
| Claude Code | Qwen3.6-Max | 0.446 | 0.475 | 0.625 | 0.318 | 0.590 | 0.650 | 0.608 |
| Codex | Claude Opus 4.7 | 0.836 | 0.604 | 0.705 | 0.535 | 0.626 | 0.724 | 0.655 |
| Codex | Claude Opus 4.8 | 0.881 | 0.599 | 0.715 | 0.559 | 0.626 | 0.721 | 0.654 |
| Codex | GPT-5.5 | 0.966 | 0.486 | 0.700 | 0.503 | 0.490 | 0.709 | 0.556 |
| Codex | DeepSeek-V4-Pro | 0.650 | 0.496 | 0.653 | 0.379 | 0.571 | 0.701 | 0.610 |
| Codex | GLM-5.1 | 0.706 | 0.525 | 0.617 | 0.421 | 0.599 | 0.616 | 0.604 |
| Codex | MiniMax-M3 | 0.864 | 0.475 | 0.632 | 0.446 | 0.497 | 0.655 | 0.544 |
| Codex | Kimi-K2.6 | 0.706 | 0.489 | 0.623 | 0.374 | 0.529 | 0.614 | 0.554 |
| Codex | Qwen3.6-Max | 0.684 | 0.266 | 0.573 | 0.238 | 0.304 | 0.571 | 0.384 |

Table 1: Main results on SKILL-USE across Claude Code and Codex. All metrics are scaled to [0, 1]. Compliance and Boundary are averaged over all traces; their † variants are restricted to traces that trigger the target skill.

### Main results
Table 1 reports SU together with its Trigger, Compliance, and Boundary components under both harnesses.

> "Findings: Reliable skill use remains out of reach because triggering and conditional execution remain distinct bottlenecks."

The strongest configuration, GPT-5.5 under CC, achieves an SU of only 0.613. Missed triggers alone do not explain this gap. Even among triggered traces, the highest Compliance† reaches only 0.638. Boundary is higher than Compliance across all model-harness configurations, so models avoid forbidden actions more reliably than they complete the full prescribed workflow. Under CC, a group of open-weight middle-tier models trigger the target skill on only about a third of tasks, yet their conditional compliance is on par with models whose SU is twice as high. For them the missing capability is recognizing when the skill applies, not carrying it out. Under Codex, trigger rates concentrate in a narrower band and conditional compliance becomes the dominant source of between-model variation.

> "Findings: Skill-use performance and rankings depend on the harness because CC and Codex stress different sub-abilities."

Absolute scores and relative orderings both shift when the harness changes. The head of the ranking is occupied by GPT-5.5 under CC and by Claude Opus 4.8 under Codex; several models improve under Codex while others regress, and the correlation between the two per-model SU vectors is only moderate, as detailed in Appendix E.1. SU is therefore a property of a model-harness configuration, and rankings under one harness may not transfer to another.

**Covers:** Sections 3.2–4.2, Figures 1(a)–(d) and 2, Table 1 (79 skills / 177 tasks / 1,314 rubric items; construction pipeline; CC vs Codex main results)
