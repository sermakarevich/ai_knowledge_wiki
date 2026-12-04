[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Finding 2c: Skill Authoring for Utility
**In one sentence:** Authoring skills for utility means linking executable procedures to recovery and checks on the final deliverable — rechecking results after changes and preserving justified acceptance criteria during repair — while organizing the same skills around stage objectives or artifact dependencies further increases pass rates, especially via intermediate artifacts that support transfer and correction.
## Key points
- Finding 2c links executable procedures to recovery and checks on the final deliverable, emphasizing rechecking results after changes and preserving justified acceptance criteria during repair.
- Sequence, Stage Plan, and Dependency DAG all achieve higher overall pass rates than Flat in all three configurations, while Stage Plan and DAG also outperform Sequence using the same Skills and supporting resources.
- DAG improves over Flat by 6.50, 11.38, and 6.50 percentage points under GPT + Codex, DeepSeek + OpenClaw, and Qwen + OpenCode respectively, achieving the highest or tied-highest overall pass rate.
- DAG's additional gains over Stage Plan occur mainly among tasks supplied with five or six Skills: +12.12, +3.03, and +9.09 percentage points across the three configurations, versus identical rates in the four-Skill group and identical (GPT, Qwen) or +1.67 pp for DeepSeek in the three-Skill group.
- In the 11-task five-or-six-Skill group, Stage Plan improves over Flat by 15.15–18.18 percentage points and DAG by 21.21–27.27 points, both exceeding their gains in the combined three- and four-Skill group.
- Intermediate artifacts specified in organization instructions serve both to connect operations and to support checks and revisions, enabling cross-Skill result transfer and correction before delivery.
- In jpg-ocr-stat, GPT + Codex passes 0/3 runs under Flat, Sequence, and Stage Plan but 3/3 under DAG, where the agent inspects extracted fields, reads saved OCR text, reruns extraction, updates the field file, and rebuilds the workbook.
- The study grounds 17 authoring practices in observed content and execution differences by comparing relevant published alternatives on the same tasks, retaining original instructions and resources, and jointly examining Skill content, execution traces, and final artifacts with LLM-assisted analysis and author review.
---
## Finding 2c: skill authoring for utility
> "Skill authoring for utility links executable procedures to recovery and checks on the final deliverable."
> "The identified practices emphasize rechecking results after changes and preserving justified acceptance criteria during repair."

## RQ3: Effects of Multi-Skill Organization on Utility
> "The downstream utility of the same Skills varies with their organization, with schemes specifying stage objectives or artifact dependencies outperforming order alone."
> "All conditions provide the same Skills and supporting resources. Organizing their use thus yields additional gains, whose magnitude varies across organization schemes."

| Configuration | No-Skill | Flat | Sequence | Stage Plan | DAG |
|---|---|---|---|---|---|
| GPT + Codex | 44.72 | 52.03 | 52.85 | 55.28 | 58.54 |
| DeepSeek + OpenClaw | 34.96 | 39.84 | 47.97 | 51.22 | 51.22 |
| Qwen + OpenCode | 11.38 | 21.14 | 21.95 | 25.20 | 27.64 |

Table 7: Pass rates (%) under alternative organizations of the same Skill set.

- Sequence, Stage Plan, and Dependency DAG all achieve higher overall pass rates than Flat in all three configurations, while Stage Plan and DAG also outperform Sequence.
- DAG improves over Flat by 6.50, 11.38, and 6.50 percentage points under GPT + Codex, DeepSeek + OpenClaw, and Qwen + OpenCode, respectively, achieving the highest or tied-highest overall pass rate.

## DAG gains concentrate in five- or six-Skill tasks
- DAG's additional gains over Stage Plan occur mainly among tasks supplied with five or six Skills.
- The two schemes have identical overall pass rates in the three-Skill group for GPT and Qwen and differ by only 1.67 percentage points for DeepSeek (Figure 3).
- In the four-Skill group, their pass rates are identical across all three configurations.
- In contrast, across the 11 tasks supplied with five or six Skills, DAG improves over Stage Plan by 12.12, 3.03, and 9.09 percentage points in the three configurations, respectively.
- In this group, Stage Plan improves over Flat by 15.15–18.18 percentage points and DAG by 21.21–27.27 points, both exceeding their gains in the combined three- and four-Skill group under the corresponding configuration.
- "Stage Plan benefits this task group, while the DAG scheme yields further gains."

## Intermediate artifacts connect operations and support checks and revisions
> "Execution trajectories show that intermediate artifacts specified in organization instructions serve both to connect operations and to support checks and revisions."

Example jpg-ocr-stat (extracting dates and total amounts from receipts and generating a workbook):
- Stage Plan assigns OCR and field extraction to one stage and workbook generation to another.
- DAG instead requires saving the OCR text produced using image-ocr, then extracting and saving structured fields for subsequent workbook generation using xlsx.
- GPT + Codex passes 0/3 runs under Flat, Sequence, and Stage Plan, but 3/3 under DAG.
- In one successful DAG run, the agent inspects the extracted fields, reads the OCR text for the corresponding receipts, then reruns field extraction, updates the field file, and rebuilds the workbook.
- "The OCR text preserves the source of the fields, while the field file connects extraction to workbook generation."
- "The agent can revisit these intermediate results and carry revisions through to the final deliverable."
- "These artifacts support both cross-Skill result transfer and correction before delivery."

## Finding 3
> "Finding 3: Organizing the same Skills around stage objectives or artifact dependencies yields greater utility than specifying use order alone."
> "Intermediate artifacts let agents check results and carry corrections through to the final deliverable."

## Discussion: addressing the study challenges
> "Our study addresses both challenges through comparisons of real-world Skills and analysis of their actual use."

- For Challenge 1, compare relevant published alternatives on the same tasks under common configurations, retain their original instructions and resources, and examine the same Skills across configurations and organization strategies.
- These comparisons ground the 17 authoring practices in observed content and execution differences.
- For example, the unit-harmonization comparison reveals different support for identifying units and cleaning records despite both candidates matching the task topic.
- "Comparing the support actually available helps identify concrete requirements that a topic-level assessment would miss."
- For Challenge 2, jointly examine Skill content, execution traces, and final artifacts to distinguish guidance agents follow, skip, or adapt from operations they supply themselves.
- LLM-assisted analysis and author review connect these observations to task outcomes, providing evidence for interpreting utility differences without treating the presence of guidance as proof of its use.
- Reviewing alternative explanations and cases with smaller or no outcome differences also helps clarify the scope of the inferred practices.
- "These comparisons support empirical interpretations, while the effects of individual content requirements need controlled validation."

## Implications for Skill Development and Research
- RQ1 and RQ2 motivate making operation support, prerequisites, and evaluated configurations explicit when publishing Skills.
- This information can guide candidate selection, while the authoring framework supports adaptation that preserves task requirements and checks final artifacts.
- Building on prior work on Skill quality and adaptation [2, 3], the practices can inform review tools and revision suggestions.
- Representative tasks can also support regression checks when Skill content or execution configurations change.
- For authors, this means making clear which methods can change, which task requirements remain binding, and which checks must be repeated after a revision.
- For adopters, candidate descriptions could distinguish directly usable support from operations requiring additional logic.

**Covers:** Finding 2c: skill authoring practices linked to downstream utility (chunk 10-finding-2c-skill-authoring-for-utility; includes RQ3/Table 7, Finding 3, Discussion 5.1–5.2 excerpt)
