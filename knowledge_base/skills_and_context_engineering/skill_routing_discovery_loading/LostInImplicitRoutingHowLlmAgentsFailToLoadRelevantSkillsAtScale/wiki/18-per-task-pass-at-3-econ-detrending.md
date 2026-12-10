> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Per-task Pass@3: econ-detrending-correlation chart (Naive exposure)
**In one sentence:** Figure 6 shows per-task Pass@3 under Naive exposure collapsing from blue/success at small library sizes to red/failure at hundreds to thousands of added irrelevant skills, with rows sorted by the drop from 0 to 1,000 irrelevant skills so routing collapses appear near the top.
## Key points
- Figure 6 plots per-task Pass@3 for Naive exposure as added irrelevant skills grow over columns 0, 10, 100, 1k, and 10k, with red meaning all trials fail and blue meaning all trials pass.
- Rows are SkillsBench tasks sorted by the Naive drop from no irrelevant skills to 1,000 irrelevant skills, so collapses under implicit routing appear near the top.
- The chunk's direct form of routing collapse is rows that are blue or light blue at small library sizes turning red at larger library sizes.
- The aggregate result is made concrete by task heterogeneity: some tasks remain stable while many show abrupt failures once the library reaches hundreds or thousands of irrelevant skills.
- The explicit-routing heatmaps are framed as testing whether those same top rows become more stable when the execution agent sees a smaller selected skill set.
- The implicit-routing prompt requires explicitly reasoning about which available skills are relevant before executing commands and loading a skill with ONLY `{"load_skill": "skill-name"}` via `cat <location>`, using best-practice workflows instead of custom solutions.
---
## Skill-system prompt and implicit-routing setup
**Covers:** prompt block in chunk body

The chunk reproduces the execution prompt used under implicit routing:

- `SKILL SYSTEM: If skills are available (shown in "available_skills"), you MUST check if any skill matches the task BEFORE executing commands.`
- `Skill context: {skills_block}` and `LOADED SKILLS: {active_skills}` with `Task Description: {instruction}` and `Current terminal state: {terminal_state}`.
- `To load a skill, use: cat <location> (where location is from the skill's <location> tag above)`.
- `To load a skill, respond with ONLY this JSON (no other fields): {"load_skill": "skill-name"}`.
- `Skills contain best-practice workflows — use them instead of writing custom solutions.`
- Verbatim requirement:

> "IMPORTANT: Before executing any commands, you MUST first explicitly think about which of the available skills (if any) are relevant to this task. State your reasoning about skill relevance, then load the skills you need. Only after that should you begin solving the task."

The visible skill list includes `econ-detrending-correlation`, `enterprise-information-search`, `exceltable-in-ppt`, `financial-modeling-qa`, `find-topk-similiar-chemicals`, and dozens more; the x-axis label reads `Added irrelevant skills` with ticks `0 10 100 1k 10k`.

## Figure 6: per-task Pass@3 under Naive exposure
**Covers:** Figure 6 caption and surrounding appendix text

- Caption verbatim: `Figure 6: Per-task Pass@3 for Naive exposure as the number of added irrelevant skills grows. Red means all trials fail and blue means all trials pass. Rows are tasks, sorted by the naive drop from no irrelevant skills to 1,000 irrelevant skills.`
- Verbatim interpretation: `The heatmaps are sorted by the Naive drop from no irrelevant skills to 1,000 irrelevant skills, so collapses under implicit routing appear near the top.`
- Verbatim heterogeneity claim: `This ordering makes the aggregate result more concrete: some tasks remain stable, but many tasks show abrupt failures once the library reaches hundreds or thousands of irrelevant skills.`
- Verbatim explicit-routing comparison: `The explicit-routing heatmaps then show whether those same rows become more stable when the execution agent sees a smaller selected skill set.`
- Verbatim collapse definition: `Figure 6 shows the most direct form of routing collapse: rows that are blue or light blue at small [library sizes]` — chunk ends mid-sentence here.

| Figure | Exposure | Rows | Columns | Color | Sort key |
|---|---|---|---|---|---|
| Figure 6 | Naive exposure | one SkillsBench task per row | added irrelevant skills: 0, 10, 100, 1k, 10k | red = all trials fail, blue = all trials pass | Naive drop from 0 to 1,000 irrelevant skills |

## Appendix context: aggregate vs task-level view and AI-assistant disclosure
**Covers:** Sections M–N in chunk body

- Verbatim framing: `The main text reports aggregate Pass@3. This appendix adds a task-level view of that metric. Figures 6–9 show per-task Pass@3 as the number of added irrelevant skills increases.`
- Verbatim encoding: `Each row is one SkillsBench task, each column is a library-size setting, and the color encodes Pass@3 from red (all runs fail) to blue (all runs pass).`
- Section M disclosure verbatim: `Use of AI Assistants — AI assistants were used during the preparation of this paper for writing support and for assistance with parts of the experimental code and analysis scripts. The authors reviewed and edited the resulting text and code.`
- Section N title verbatim: `Per-task Scaling Heatmaps`.
