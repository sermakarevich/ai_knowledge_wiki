[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Security and Skill-Type Effects on Skill-Use
**In one sentence:** Models follow concrete procedures more reliably than open-ended ones and usually respect prohibitions more easily than they complete required steps — except in Security & Compliance skills, where they carry out safety steps but still invoke the skill when restraint is needed — while injection mode, library size, and scope judgments shape whether skills are selected and whether they help.
## Key points
- Figure 3 reports Compliance and Boundary scores by skill category, with Boundary exceeding Compliance in every category except Security & Compliance.
- File processing, database, and data science skills have the highest Compliance because they prescribe a named tool, file format, or well-defined operation.
- Business analysis and software architecture score lower on Compliance because their workflows involve open-ended planning.
- Security and compliance is the sole exception where models achieve reasonable Compliance but the lowest Boundary, carrying out safety steps yet invoking the skill where restraint is needed.
- Preloading the full skill document primarily improves skill selection (Trigger), especially for models with weak native Trigger, with little effect on execution quality once triggered.
- Growing the skill library from 1 to 10 skills causes the visible drop in correct selection, driven more by no-skill outcomes than wrong-skill selections; beyond 10 skills curves change little.
- Strong within-scope Skill-Use does not guarantee restraint out of scope: rank correlation between within-scope SU and out-of-scope avoidance is negative across six models on 53 out-of-scope tasks.
- Whether a skill helps task completion depends on skill-use quality and skill type, measured as paired gain TCskill − TCbase from 779 triggered runs paired with no-library baselines.
---
## Figure 3: Compliance and Boundary by skill category
**Covers:** Figure 3 and Section 4.3

Figure caption in chunk (verbatim):

> "Figure 3: Compliance and Boundary scores by skill category (CC). Boundary exceeds Compliance in every category except Security & Compliance, where models follow the prescribed steps but fail to respect prohibitions."

Figure body text is garbled in extraction (axis/category labels recovered only as fragments: "Security 0.72 / 0.80", "Infrastructure", "0.54 / 0.60", "Document Processing", "Content Writing", "Database / Data Science"); exact per-category numeric pairs other than the caption claim are not reliably legible in the chunk.

Findings box (verbatim):

> "Findings: Models follow concrete procedures more reliably than open-ended ones and generally avoid prohibitions more easily than they complete required workflows."

Supporting claims:
- File processing, database, and data science have highest Compliance.
- Business analysis and software architecture score lower due to open-ended planning.
- Boundary exceeds Compliance in almost every category; Security and compliance is the sole exception with reasonable Compliance but lowest Boundary.

## How skill type affects skill-use (Sec. 4.3)
**Covers:** Section 4.3

- Category-level Compliance and Boundary are reported in Figure 3.
- Mechanism stated: concrete skills prescribe a named tool, file format, or well-defined operation; open-ended workflows require planning and score lower.

## Codex vs CC context and execution quality
**Covers:** Paragraph preceding Sec. 4.3

- Codex lifts the weakest triggers toward the pack but some strong models lose execution quality, with "GPT-5.5's Compliance† falling by more than a tenth."
- Interpretation stated: "Codex thus lowers the barrier to selecting a skill but demands more sustained procedural execution once the skill is entered."
- "Models whose strength is triggering benefit from CC, while models whose strength is execution retain more of their score under Codex."

## How skill injection mode affects skill-use (Sec. 4.4)
**Covers:** Section 4.4, Figures 4–5

Method:
- Two Codex runs paired on every (task, model) combination, changing only injection: native mode lists skill name, one-line description, and file path (model must open file); preloaded mode inserts entire skill document into initial instructions.

Findings box (verbatim):

> "Findings: Preloading primarily improves skill selection, revealing retrieval as the main bottleneck under native injection."

Results:
- "On all paired traces, preloading improves SU because it raises Trigger."
- Effect largest for models with weak native Trigger, nearly disappearing near saturation.
- Figure 4 per-model Trigger deltas (preloaded minus native, as labeled in chunk): GPT-5.5 +0.02; Claude Opus 4.8 +0.10; MiniMax-M3 −0.01; Claude Opus 4.7 +0.11; GLM-5.1 +0.21; Kimi-K2.6 +0.12; Qwen3.6-Max +0.18; DeepSeek-V4-Pro +0.24.
- Figure 5 (native SU vs preloaded SU, restricted to traces that trigger under both modes): clustering near diagonal means little effect on execution quality after triggering.
- "Native injection asks the model to act from a compact skill description before it sees the full procedure. The paired comparison shows that this extra decision, rather than downstream execution, accounts for most of the injection effect."

## How skill library size affects skill-use (Sec. 4.5)
**Covers:** Section 4.5, Figure 6(a–b)

Method:
- Under CC, install N ∈ {1, 10, 20, 30} skills; target always included; remaining N−1 slots are randomly sampled distractors.
- Run labeled correct (target), wrong (distractor), or none (no skill call).

Findings box (verbatim):

> "Findings: Adding distractors causes the main performance drop, driven more by missed triggers than by wrong-skill selections."

Results:
- All models mostly select target reliably in single-skill setting; moving to ten-skill library causes visible drop, especially weaker models; after that curves change little.
- "Library growth creates an entry cost, not a steady decline."
- At larger sizes most failures are no-skill runs; wrong-skill calls are rare and occur mainly for broad overlapping descriptions such as test-driven-development and software-architecture (details in Appendix E.3 per chunk).
- "Models often fail to decide that any skill is relevant enough to invoke."

## How models avoid unnecessary skill use (Sec. 4.6)
**Covers:** Section 4.6, Figure 6(c)

Method:
- 53 out-of-scope tasks whose topics overlap a skill but outputs do not require its procedure; six models under CC; avoidance score = fraction of out-of-scope tasks where model does not invoke target skill.

Findings box (verbatim):

> "Findings: Strong skill use does not guarantee restraint when skills do not apply."

Results:
- Rank correlation between within-scope SU and out-of-scope avoidance is negative; models best at following a skill can be worst at suppressing unnecessary invocations.
- Two separate judgments: behavior after entering a skill vs whether to enter at all.
- Over-invocations driven by topical overlap, mostly document-shaped requests whose topic matches skill domain though output never needs its procedure (details in Appendix E.4 per chunk).

## How skill-use relates to task completion (Sec. 4.7, opening)
**Covers:** Section 4.7 opening, Figure 6(d)

Method (as far as chunk extends):
- Under CC, start from 779 runs that trigger target skill; each paired with a baseline on same task and model with skill library disabled; pairs grouped by SU; mean paired gain TCskill − TCbase reported per bin.

Findings box (verbatim):

> "Findings: Whether a skill helps or hurts depends on both skill-use quality and skill type."

Note: chunk ends mid-sentence after the baseline construction ("We group the pairs by SU and report the mean paired gain..."); further results are not in this chunk.

**Covers:** Figure 3; Sections 4.3–4.7 opening (chunk pp. 7–9 per running page numbers in chunk)
