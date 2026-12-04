> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Empirical Study Overview
**In one sentence:** This study defines downstream utility as the pass-rate difference versus No-Skill on the same tasks under the same model–harness configuration and investigates it on 87 SkillsBench tasks across nine configurations, marketplace candidates from 37,596 Skills, and multi-Skill organizations to explain when relevant Skills help, hurt, or are overlooked.
## Key points
- Downstream utility is defined as the difference in task pass rate between a Skill condition and the No-Skill condition on the same tasks under the same model–harness configuration.
- The study uses 87 SkillsBench tasks, compares the same Skills across nine configurations, then examines alternative published Skills and organizations of fixed Skill sets under three selected configurations.
- Marketplace candidates are retrieved from a curated corpus of 37,596 Skills, with LLM-assisted analysis of content, execution traces, and final artifacts followed by author review.
- The same Skills help some configurations and hurt others on 36.78% of tasks, with trajectories showing recommended procedures can become an execution burden.
- Relevance rankings overlook more useful candidates; reranking by support for required operations raises first-choice pass rates by 4.35–5.80 percentage points across the three configurations.
- The authors derive 17 authoring practices linking executable procedures to recovery, preservation of task requirements, and checks on final artifacts.
- Stage Plan and Dependency DAG outperform use order alone, with DAG's additional benefits concentrated in tasks supplied with five or six Skills.
---
## Abstract
**Covers:** Title, authors, Abstract (arXiv:2610.08875v2 [cs.AI] 8 Oct 2026)

Agent Skills package procedural guidance and resources for reuse, but a relevant Skill does not necessarily improve task performance. Existing studies characterize Skill content and evaluate downstream performance, yet provide limited explanations of how utility depends on content, execution configuration, and multi-Skill organization.

Study design (exact numbers):

| Element | Value |
|---|---|
| SkillsBench tasks | 87 |
| Configurations for same-Skill comparison | 9 |
| Configurations for alternative Skills / fixed-set organizations | 3 selected configurations |
| Curated marketplace corpus | 37,596 Skills |
| Tasks where same Skills help some configurations and hurt others | 36.78% |
| First-choice pass-rate gain from reranking by support for required operations | 4.35–5.80 percentage points across the three configurations |
| Authoring practices derived | 17 |

Key abstract findings (verbatim):
- "The same Skills help some configurations and hurt others on 36.78% of tasks, with trajectories showing that recommended procedures can become an execution burden."
- "Relevance rankings overlook more useful candidates."
- "Within the evaluated candidate sets, reranking by support for required operations raises first-choice pass rates by 4.35–5.80 percentage points across the three configurations."
- "Stage Plan and Dependency DAG outperform use order alone, with DAG's additional benefits concentrated in tasks supplied with five or six Skills."

## Introduction
**Covers:** Section 1 Introduction (p. 1)

A Skill typically describes procedures and usage requirements in a SKILL.md file and may bundle supporting resources [1]. These packages can capture domain workflows, project-specific rules, or review checklists [2]; developers can version, share, and adapt the instruction files and bundled resources for reuse across projects [2, 3]. Public marketplaces distribute tens of thousands of Skills [4–6].

Supplying a relevant Skill does not reliably help: prior evaluations report Skills can raise task pass rates, have no effect, or even lower them [7–10]. For developers reusing published Skills, task relevance alone is insufficient to judge utility [11]. Skills with similar purposes can differ in the operations they cover, the resources they provide, and the conditions their procedures require [2]. Use also depends on how the target model–harness configuration carries out those procedures and how intermediate results are passed between Skills [12–15].

Prior-work gap:
- Content studies analyze semantic components, authoring practices, and downstream modifications [2, 3, 16], but leave unclear whether these practices improve task completion.
- Execution benchmarks compare pass rates with and without Skills [8, 9], but do not show which instructions agents followed, which resources they used, or where they encountered difficulties.
- Verbatim: "prior work characterizes Skill content and measures task performance, but does not sufficiently explain how downstream utility depends on Skill content, the model–harness configuration, and the organization of multiple Skills."

Two challenges stated for explaining utility through published-Skill comparisons and actual-use analysis:
- Challenge-1: useful authoring practices must be grounded in the content and execution of real-world Skills, requiring comparing relevant alternatives on the same task and evaluating the same Skills across execution configurations and organization strategies.
- Challenge-2: differences in Skill content may not be reflected in what agents actually do, since agents may skip instructions or adapt them.

Metadata from chunk: CCS Concept — "Software and its engineering → Empirical software validation."; Keywords — "LLM agents, agent harnesses, skill utility, skill organization".

**Covers:** Title, Abstract, and Section 1 Introduction of An Empirical Study of Agent Skills' Downstream Utility (arXiv:2610.08875v2 [cs.AI] 8 Oct 2026)
