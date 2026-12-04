[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# F1 Symptom: 26.4% of Descriptions Missing
**In one sentence:** SkillReducer finds that 26.4% of skill descriptions are missing or too short (so the router never selects the skill while its tokens are still paid on every call), while other descriptions carry verbose non-routing content, requiring minimally sufficient descriptions via generating missing ones and compressing verbose ones to routing-essential content in Stage 1.
## Key points
- 26.4% of skill descriptions are missing or too short, paired with other descriptions containing verbose non-routing content.
- Too-short descriptions mean the router never selects the skill, yet tokens are wasted on every call.
- Too-long descriptions waste tokens on non-routing filler.
- The stated requirement is minimally sufficient descriptions: generate missing ones and compress verbose ones to only routing-essential content.
- F1 maps to Stage 1 of the pipeline (Routing Layer Optimization).
- For context, symptom F2 states only 38.5% of body content is actionable core rules, with 60%+ as background, examples, or templates, deferred via Stage 2 progressive disclosure.
- For context, symptom F3 states reference files load in full regardless of task relevance (up to 1.67M tokens across 100 skills), addressed by task-dependent loading with body–reference deduplication and routing metadata.
---
## F1 symptom and requirement
**Covers:** Covers symptom F1: 26.4% of skill descriptions missing

Verbatim from the chunk:

> "F1 Symptom: 26.4% of descriptions missing or too short; others contain verbose non-routing content."

> "Consequence: Too short → router never selects the skill (tokens wasted on every call); too long → non-routing filler wastes tokens."

> "Requirement: Minimally sufficient descriptions: generate missing ones; compress verbose ones to only routing-essential content. → Stage 1"

## Neighboring symptoms (F2–F3 context in the same chunk)
- F2: "Only 38.5% of body content is actionable core rules; 60%+ is background, examples, or templates."
- F2 consequence: "Non-core content wastes tokens and can distract the agent from core instructions."
- F2 requirement: "Content-aware separation: core rules always loaded; non-core deferred to on-demand modules. → Stage 2"
- F3: "Reference files loaded in full regardless of task relevance (up to 1.67M tokens across 100 skills)."
- F3 consequence: "Massive token injection even when only a fraction is needed for the current task."
- F3 requirement: "Task-dependent loading: deduplicate body–reference overlap; add routing metadata for selective loading. → Stage 2"

| Symptom | Finding in chunk | Consequence in chunk | Requirement in chunk |
|---|---|---|---|
| F1 | 26.4% of descriptions missing or too short; others verbose non-routing content | Too short → router never selects the skill (tokens wasted on every call); too long → non-routing filler wastes tokens | Minimally sufficient descriptions: generate missing ones; compress verbose ones to only routing-essential content → Stage 1 |
| F2 | Only 38.5% of body content is actionable core rules; 60%+ background, examples, or templates | Non-core content wastes tokens and can distract the agent | Content-aware separation: core rules always loaded; non-core deferred to on-demand modules → Stage 2 |
| F3 | Reference files loaded in full regardless of task relevance (up to 1.67M tokens across 100 skills) | Massive token injection even when only a fraction is needed | Task-dependent loading: deduplicate body–reference overlap; add routing metadata for selective loading → Stage 2 |

## Pipeline overview (Fig. 3 in the chunk)
- Caption in chunk: "Fig. 3. Overview of SKILLREDUCER. Stage 1 (top) compresses routing descriptions via simulated-oracle-driven delta debugging followed by real-environment validation. Stage 2 (bottom) classifies body content, applies type-specific compression, deduplicates references, and validates through faithfulness and task-based quality gates with a feedback loop."
- Stage 1 is labeled "STAGE 1: Routing Layer Optimization" with "Phase 1: Simulated Oracle + Delta Debugging" and "Phase 2: Real Validation".
- Stage 1 steps named in the chunk: "Routing Oracle", "Segment", "ddmin", "Rewrite", "Real Trigger Test", "Selective Restore", with details "TF-IDF + LLM adversaria", "1 − minimal", "ensure coherence", and "by CLI (Claude Code)".
- Stage 2 is labeled "STAGE 2: Body Restructuring via Progressive Disclosure" with "Redundancy", "Compress", and "Quality Gates".
- Stage 2 terms named in the chunk: "Core Rules", "b*: Core Body", "Always loaded", "Compress Core", "Gate 1", "Faithfulness", "Gate 2", "Task Eval", "Feedback Loop", "Examples", "Background", "Templates", "Compress All", "R*: Reference", "On-Demand", "Concept Coverage", "Deduplication", "Reference (add)", "Compress with s.R (dedup)", "code", "rubric", "promote to core".
