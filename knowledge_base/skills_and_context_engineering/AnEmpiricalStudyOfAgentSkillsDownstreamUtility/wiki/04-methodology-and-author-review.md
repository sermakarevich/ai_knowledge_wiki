> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Qwen + OpenCode Pattern Author Review
**In one sentence:** The study combines controlled execution with content and trajectory analysis across RQ1/RQ2/RQ3 to link task requirements, Skill content, observed use and outcomes, filtering 124,425 marketplace records to 37,596 candidates for evaluation on 87 SkillsBench tasks.
## Key points
- Methodology "combine[s] controlled execution with content and trajectory analysis to link task requirements, Skill content, observed use, and task outcomes," examining how Skill content and organization relate to downstream utility.
- RQ1 "examines the utility of the same Skills across model–harness configurations and selects configurations for subsequent analyses," with Figure 1 giving the overview of the empirical study.
- RQ2 "compares alternative Skills for the same task to derive content design insights," comparing relevant published Skills using original instructions and resources.
- Configuration and organization effects are examined "while holding the supplied Skills fixed," and one analysis "compares organizations of the same Skill set to examine cross-Skill coordination."
- Joint analysis of "content, trajectories, and final artifacts relates these utility differences to observed Skill use, providing evidence for authoring, selection, and coordination decisions."
- Marketplace corpus starts from 124,425 records (47,645 from claude-plugins.dev and 76,780 from ClawHub, snapshots of August 20, 2026) and filters to 37,596 Skills for candidate retrieval via completeness, popularity, language, and deduplication stages.
- Task benchmark is SkillsBench with 87 tasks spanning eight domains (collected as of September 20, 2026), including 232 benchmark-supplied Skills, distributed by supplied Skill count as 23, 23, 20, 9, 6, 5, 1 tasks for 1–7 Skills per task.
---
## Methodology design
As stated in Section 3 Methodology:

> "We combine controlled execution with content and trajectory analysis to link task requirements, Skill content, observed use, and task outcomes, examining how Skill content and organization relate to downstream utility."

> "As Figure 1 shows, RQ1 examines the utility of the same Skills across model–harness configurations and selects configurations for subsequent analyses; RQ2 compares alternative Skills for the same task to derive content design insights; and RQ3"

Figure 1 is captioned in the chunk:

> "Figure 1: Overview of the empirical study on Agent Skill utility."

Additional design statements present in the chunk:

> "and examine configuration and organization effects while holding the supplied Skills fixed."

> "compares organizations of the same Skill set to examine cross-Skill coordination."

> "Joint analysis of content, trajectories, and final artifacts relates these utility differences to observed Skill use, providing evidence for authoring, selection, and coordination decisions."

The chunk header fragment lists "Qwen + OpenCode", "Pattern", "Author Review", "Practices Findings", "Review & Evidence", "Coordination Findings", "Development", and "Execution Analysis".

## Related restructuring approaches
Verbatim claims in the chunk:

> "subsequent extraction [10]. ASSAY estimates Skill contributions to restructure libraries and select Skills for individual tasks [43]."

> "SkillReducer compresses and restructures content to reduce token costs [44], while SkillMOO optimizes Skill bundles for pass rate and inference cost and analyzes effective edits [45]."

> "We compare relevant published Skills using their original instructions and resources"

## Corpus construction
Section 3.1 Corpus Construction / Skill Curation states:

> "Skill Curation. To study third-party Skill reuse, we collect candidate Skills from two public platforms serving different agent ecosystems: https://claude-plugins.dev, a community-maintained platform for Claude Code plugins and Agent Skills [17], and ClawHub (https://clawhub.ai), OpenClaw's public Skill registry [18]."

Exact collection numbers:

| Source | Records |
|---|---|
| claude-plugins.dev snapshot, August 20, 2026 | 47,645 |
| ClawHub snapshot, August 20, 2026 | 76,780 |
| Total | 124,425 |

Filtering is described as:

> "Following prior work [3], we filter the corpus for content completeness, adoption, language, and duplication, as summarized in Table 1."

Table 1 as given in the chunk:

| Stage | Collection | Completeness | Popularity | Language | Deduplication |
|---|---|---|---|---|---|
| Records | 124,425 | 113,972 | 65,048 | 40,412 | 37,596 |

Filter rules stated verbatim:

- "must have nonempty names, descriptions, and bodies, since retrieval and subsequent content analysis depend on all three fields."
- "we keep records with at least 100 downloads as evidence of actual use."
- "names and descriptions must be English, and non-Latin letters must account for at most 3% of body letters, which limits language variation."
- "we identify duplicates by hashing normalized Skill bodies with SHA-256. For normalization, we remove frontmatter and Markdown formatting, lowercase the body, and remove nonalphanumeric characters."
- "We retain one representative per duplicate group, prioritizing download count, then star count, then source identifier."
- "This leaves 37,596 Skills for candidate retrieval."

## Task benchmark
Verbatim description:

> "Task Benchmark. We select SkillsBench as the task benchmark for studying Skill utility. It provides tasks with associated Skills, executable environments, and programmatic verifiers, enabling utility assessment through task execution and outcome verification [8]."

> "We use 87 tasks spanning eight domains, collected as of September 20, 2026 [46]."

Table 2 as given in the chunk:

| Skills per task | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Tasks | 23 | 23 | 20 | 9 | 6 | 5 | 1 |

> "These tasks include 232 benchmark-supplied"

**Covers:** Section 3 Methodology (RQ1/RQ2/RQ3 design, Figure 1) through Section 3.1 Corpus Construction (Table 1 corpus filtering, Table 2 task distribution)
