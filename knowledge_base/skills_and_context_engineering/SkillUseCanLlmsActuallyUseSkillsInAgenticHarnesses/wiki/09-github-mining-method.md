> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Four-Phase Mining of Public GitHub Skills
**In one sentence:** Four progressively costlier phases narrow 105,586 public GitHub skill candidates to 79, running cheap filters first as summarized in Table 3.
## Key points
- Four phases reduce 105,586 candidates to 79, with cost per candidate rising each phase so cheap filters run first.
- Phase 1 (filter + cluster) goes 105,586 → 15,000, rejecting low stars and duplicates; its output is downsampled to the Phase 2 fetch quota.
- Phase 2 (fetch under quota) goes 1,500 → 1,000 with fetch failure as the main rejection reason, using per-category quotas of 80/50/20 by overlap with prior benchmarks.
- Phase 3 (rule scoring) goes 1,000 → 400, rejecting generic documents with no rule, admitting only documents clearing both sden ≥ 0.30 and ssty ≥ 0.25.
- Phase 4 (masked-skill eval) goes 400 → 80–150, rejecting documents with no exclusive rule, tiering by counts of surviving exclusive constraints, verifiable constraints, and covered dimensions.
- The final set of 79 adds retained SkillsBench and SkillLearnBench entries to the funnel survivors.
- SKILL-USE is the only benchmark in Table 2 covering all three Skill-Use dimensions (Trigger, Compliance, Boundary) in an open, process-level setting under progressive disclosure, at 79 skills / 177 tasks / 1,314 items.
---
## Benchmark positioning
**Covers:** Table 2 and surrounding text

Table 2 positions SKILL-USE against instruction-following and skill benchmarks on Open Env., Process, Skill Doc., Trigger, Compliance, Boundary, and Scale:

| Benchmark | Open Env. | Process | Skill Doc. | Trigger | Compliance | Boundary | Scale |
|---|---|---|---|---|---|---|---|
| IFEval [12] | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | 541 inst. |
| FollowBench [13] | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | 820 inst. |
| ComplexBench [15] | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | 1,150 inst. |
| InfoBench [14] | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | 500 inst. |
| SysBench [19] | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | 500 sys. |
| AgentIF [16] | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | 707 inst. |
| SOPBench [22] | ✗ | ✓ | ✗ | ✗ | ✓ | ✓ | 663 tasks |
| SkillsBench [5] | ✓ | ✗ | ✓ | ✗ | ✗ | ✗ | 87 tasks |
| SkillLearnBench [6] | ✓ | ✗ | ✓ | ✗ | ✗ | ✗ | 20 tasks |
| SLBench [11] | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | 86 tasks |
| SKILL-USE (ours) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 79 skills / 177 tasks / 1,314 items |

Verbatim definitions:
- "Open Env.: the agent acts in a sandbox with real tools."
- "Process: scoring uses the execution trajectory, not only the final answer."
- "Skill Doc.: guidance ships as a progressive-disclosure skill document rather than inline prompt text."
- "Trigger, Compliance, and Boundary are the three Skill-Use dimensions: recognizing and retrieving the skill, following its procedure, and respecting its prohibitions."
- "✓ supported, ✗ not supported."
- "SKILL-USE is the only benchmark that covers all three dimensions in an open, process-level setting under progressive disclosure."

## Selection funnel overview
**Covers:** Table 3 and surrounding text

| Phase | In | Out | Main rejection |
|---|---|---|---|
| 1. Filter + cluster | 105,586 | 15,000 | low stars, duplicates |
| 2. Fetch under quota | 1,500 | 1,000 | fetch failure |
| 3. Rule scoring | 1,000 | 400 | generic, no rule |
| 4. Masked-skill eval | 400 | 80–150 | no exclusive rule |

Notes from the chunk: "Input and output counts (approximate)"; "Phase 1 output is downsampled to the Phase 2 fetch quota; the final set adds retained SkillsBench and SkillLearnBench entries."

## Phase 1: Filter and cluster
**Covers:** Phase 1 paragraph

- Drops entries below 5 stars, mirror aggregators, meta-skills that teach how to write skills, names that are pure numbers or single letters or contain test, example, template, or demo, and names a prior benchmark already covers.
- Imposes no fixed taxonomy, "since a wrong one would discard dense regions of 105 unknown skills."
- Instead splits names on hyphens and underscores, clusters the top 200 tokens, and asks an LLM to propose 15 to 25 categories grounded in those clusters.
- Keyword rules then label the pool, with the LLM as fallback.

## Phase 2: Fetch under quotas
**Covers:** Phase 2 paragraph

- Each category gets a fetch quota by overlap with prior benchmarks: "80 for no overlap, 50 for partial, 20 for existing coverage, capped near 1,500."
- Within a category ranks by name specificity, then star count, then recency, "so a compound name such as postgres-migration-patterns outranks a short generic one."
- For each entry fetches "SKILL.md first, then .cursorrules or .clinerules, then a constraint-style README.md."

## Phase 3: Rule scoring
**Covers:** Phase 3 paragraph with scoring formulas

- Scores each document d on constraint density and style specificity with thresholds τden = 0.30 and τsty = 0.25; admits it only if "sden (d) ≥ τden and ssty (d) ≥ τsty".
- Density features {fi} count "modal terms (MUST, NEVER, ALWAYS, REQUIRED, FORBIDDEN, CRITICAL), code examples, good-versus-bad blocks, numbered rules, length, and guardrail sections."
- Style features {gj} count "named tools and commands, process constraints, counter-intuitive rules, and machine-checkable cues."
- "Thresholding the axes separately rejects documents that are dense but generic or specific but thin."
- Flags hard-to-sandbox needs (GUI, GPU, paid API) for Phase 4 without rejecting.

## Phase 4: Masked-skill evaluation
**Covers:** Phase 4 paragraph with tiering rule

- "An LLM inspects every constraint of each surviving document, and the red-team attacker prompt in Figure 15 tries to refute each proposed constraint."
- Defines C(d) as its constraint set, Cex(d) as those surviving the masked-skill check as non-generic, Crv(d) as those with a rule-based verifier (regex, file check, AST, command trace, or state diff), and D(d) as the dimensions (tool choice, step ordering, conditional trigger, safety boundary, output format, error handling) they cover.
- Tiering rule: Tier A requires |Cex| ≥ 3, |Crv| ≥ 2, |D| ≥ 2; Tier B requires |Cex| ≥ 2, |Crv| ≥ 1; Tier C requires |Cex| ≥ 1, |Crv| ≥ 1; Tier D is otherwise (rejected).
- "We admit Tier A without quota; Tiers B and C enter under the Phase 2 quotas, with looser caps for domains prior benchmarks do not cover."
- "A 10% human spot-check audits the LLM's labels."

## Task construction
**Covers:** Appendix B.2

- "For each skill we write executable, in-scope tasks that a strong model cannot solve without the skill."
- Masked-skill check: "we hide the document and ask whether a strong model, given only the prompt and generic practice, would produce the same behaviour. A requirement it still meets is generic and dropped; a requirement it fails is skill-exclusive and kept."
- Runs the check twice, "once per skill during selection and once per task-requirement pair during construction."
- "The check tests precision, not topic recognition. A good task turns on the exact choice the skill prescribes, such as tiering a rate limit per user rather than per IP at the skill's threshold, not on whether the model knows the general topic."
- "Any requirement a model meets from common practice carries no signal."
- Prompts read like user requests and hide the procedure; rejects "checklist leakage that restates the rubric axes, directional leakage that reveals the intended fix, and reverse leakage that tells an out-of-scope task not to use the skill."
- Keeps "prescribed formats, tool names, and parameters out of the prompt, since these are themselves skill-exclusive signals."
- "Assets come from real projects and datasets, with reproducible preprocessing. The prompt, the manifest, and the on-disk files share one relative path, so the task resolves inside the sandbox."
- "Reference implementations stay on the evaluator side, so a model cannot copy an answer without reading the skill."

## Rubric and judge
**Covers:** Appendix B.3 and Table 4

- "Each rubric has three tiers. Evaluability gates carry zero weight and only confirm a run is well formed."
- "Skill-derived items form the Skill-Use signal and split into Compliance and Boundary."
- "Task-outcome items record whether the requested result appeared and stay outside Skill-Use."
- "Every scored item traces to one skill-exclusive requirement."
- Prefers deterministic checks: "State-diff checks read the produced files, and regex checks anchor to structured tool-call fields, not free text, so the agent's narration cannot cause a false match."
- Uses "the scope-restricted LLM judge only when a requirement resists a reliable rule."
- "The judge scores one item at a time and returns yes or no, with no numeric bands."
- Judge sees "the rule, one closed-form question, and only that item's locus: the produced artifact for an output item, the trajectory for a process item."
- "It bases its verdict on tool-call and artifact evidence rather than stated intent, and accepts any variant the skill allows."
- "Each item is judged twice and disagreements are re-adjudicated once, using the settings in Appendix D. Table 4 lists the configuration and Figure 20 reproduces the prompt template."

Table 4 operational rules:

| Dimension | Operational rule |
|---|---|
| Verdict | Binary YES or NO on one requirement, with a reason of at most 25 words |
| Evidence locus | Output items see only the produced artifact; process items see the trajectory |
| Context window | Serialized tool calls, the final answer, and the first few tool results, selected per item |
| Evidence source | The verdict rests on tool-call and artifact evidence, not the agent's narration |
| Equivalent variants | The question accepts every implementation the skill sanctions |
| Adjudication | Each item is judged twice and disagreements are re-adjudicated once |

## Adversarial review
**Covers:** Appendix B.4

- "Every task and rubric passes a multi-agent review before entering the benchmark. Reviewers come from different model families, so no single family's blind spot goes unchecked."
- "One reviewer proposes revisions, one attacks the artifact, and a separate aggregator settles disputes. Figures 16–19 reproduce the four role prompts used across the task and rubric debates."
- Task review checks discriminative power: "At least two reviewers from different families must confirm that each skill-exclusive point is hard to reach without the skill."
- "If any reviewer shows a credible no-skill path to the same behaviour, the point loses its exclusive status and is down-weighted, or the task is rebuilt. Exclusivity is thus an agreement among models, not one author's claim."
- Rubric review adds executability: "Each rubric passes a schema check, and each verifier is dry-run against one passing and one failing trace, so it fires exactly when it should."
- Reviewers confirm "every scored item maps to a skill-exclusive behaviour; weak-agreement items are down-weighted or re-reviewed."
