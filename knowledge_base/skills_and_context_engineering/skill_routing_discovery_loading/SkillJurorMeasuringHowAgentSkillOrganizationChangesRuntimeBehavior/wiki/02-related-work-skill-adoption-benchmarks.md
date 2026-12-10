> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work: Skill Adoption Benchmarks and Controlled Variant Evaluation
**In one sentence:** Closest prior work asks whether providing Skills helps agents solve tasks or how Skills are learned/generated, while SkillJuror instead holds task knowledge fixed and compares controlled organization variants (Baseline vs Progressive Disclosure) under an invariant runtime with trajectory- and resource-aware, multi-dimensional evaluation.
## Key points
- Skills-Bench (Li et al., 2026) compares no-Skill, curated-Skill, and self-generated-Skill conditions over verifiable tasks, finding curated Skills can improve pass rate but effects are heterogeneous and self-generated Skills can be ineffective or even harmful.
- SWE-Skills-Bench extends the adoption question to repository-based software engineering tasks (Han et al., 2026), while work on larger Skill libraries attributes failures to trajectory-level Skill-selection errors, not just context overhead (Song et al., 2026).
- SkillLearnBench (Zhong et al., 2026), SkillGenBench (Zhou et al., 2026b), and SkillGen (Ma et al., 2026) study learning, distillation from repositories/documents, and synthesis of auditable Skills from successful and failed trajectories, but their unit of analysis remains adoption, acquisition, or generation quality.
- SkillJuror shifts the grain by comparing variants of the same task Skill while holding task scope, helper availability, workflow obligations, and output contracts fixed: the main contrast is normalized flat Baseline versus Progressive Disclosure (PD).
- Trajectory-aware benchmarks evaluate intermediate behavior (tool-use diagnostics, reasoning trajectories, step-level process quality) and cost-aware evaluation pairs success with resource consumption; SkillJuror holds the execution substrate invariant via harness engineering (Harbor containerized sandbox; Zhou et al., 2026a) and adds LLM-as-a-judge labels (Gu et al., 2024; Shi et al., 2025) for effective resource uptake.
- Prompt-sensitivity, prompt optimization, Skill-level optimization with rollout feedback and held-out validation, and tool-interface/procedural-memory systems search for better artifacts or accumulate behavior, whereas SkillJuror uses paradigm-constrained transformation to build controlled counterfactuals so runtime differences read as effects of organization.
- Formally, each task T has instruction, initial environment, and verifier; bundle B_T,c may contain metadata, root SKILL.md, executable helpers, and non-executable support material; trials r_T,c,j form R_T,c; task-level summary A_d(T,c) per dimension d yields within-task contrast Δ_d(T) = A_d(T,PD) − A_d(T,Base).
---
## Closest work: does providing Skills help?
**Covers:** chunk opening (p. 3) — Skills-Bench through SkillJuror contrast

- Adoption framing: `"The most closely related work evaluates whether providing Skills helps agents solve tasks."`
- Skills-Bench (Li et al., 2026): no-Skill vs curated-Skill vs self-generated-Skill over verifiable tasks; curated Skills can improve pass rate but effects heterogeneous; self-generated Skills ineffective or harmful.
- SWE-Skills-Bench (Han et al., 2026): extends adoption question to repository-based software engineering tasks.
- Larger libraries (Song et al., 2026): failures may arise from trajectory-level Skill-selection errors, not just context overhead.
- Learning/generation benchmarks: SkillLearnBench evaluates continual skill-learning methods (Zhong et al., 2026); SkillGenBench evaluates pipelines distilling executable Skills from repositories or documents (Zhou et al., 2026b); SkillGen synthesizes auditable Skills from successful and failed trajectories (Ma et al., 2026).
- Contrast quote: `"These efforts broaden the source of Skills, but their unit of analysis remains adoption, acquisition, or generation quality."`
- SkillJuror move: `"SkillJuror instead compares variants of the same task Skill while holding task scope, helper availability, workflow obligations, and output contracts fixed, shifting the evaluation grain from Skill availability to controlled Skill-variant comparison."`

## Trajectory- and resource-aware agent evaluation
**Covers:** Section 2.3 (pp. 3–4)

- Outcome-centric benchmarks/surveys give scalable pass-rate or reward signals but `"often hide why an agent succeeded or failed (Luo et al., 2025)."`.
- Trajectory-aware benchmarks evaluate intermediate behavior, including tool-use diagnostics, reasoning trajectories, and step-level process quality (He et al., 2025; Kim et al., 2025; Fan et al., 2026).
- Cost-aware evaluation: `"success should be interpreted together with resource consumption (Erol et al., 2025)."`.
- Harness engineering as unifying runtime layer to eliminate uncontrolled environment variation (Zhou et al., 2026a), letting SkillJuror hold execution substrate invariant for controlled attribution.
- Within that framework SkillJuror uses trajectory evidence to complement verifier outcomes by showing whether changing Skill layout changes runtime resource access and uptake.
- LLM-as-a-judge (Gu et al., 2024; Shi et al., 2025) motivated by need for semantic judgment for effective resource uptake: `"allowing us to leverage LLM-assisted labels as valuable process evidence that programmatic metrics alone would miss."`

## Constrained optimization of agent-facing artifacts
**Covers:** Section 2.4 (p. 4)

- Prompt-sensitivity: even meaning-preserving formatting choices can change model behavior (Sclar et al., 2024).
- Prompt optimization searches over instructions, examples, or LM-program components to maximize validation performance (Zhou et al., 2022; Yang et al., 2024).
- Skill-level optimization edits Skill documents using rollout feedback and held-out validation (Yang et al., 2026).
- Tool-interface and procedural-memory systems improve API calling or accumulate reusable behavior (Schick et al., 2023; Song et al., 2023; Shinn et al., 2023; Zhao et al., 2024; Wang et al., 2023).
- Distinction: `"These methods search for better artifacts or accumulate new behavior from experience. SkillJuror uses transformation differently by constructing controlled counterfactuals for evaluation."`
- Design intent: `"isolate whether the same task knowledge behaves differently when organized under a specified writing paradigm"` so `"runtime differences can be interpreted as effects of organization rather than as unconstrained artifact optimization."`

## Evaluation problem and pipeline
**Covers:** Sections 3–3.1.1 (pp. 4–5), Figure 2

- Problem: `"SkillJuror evaluates whether changing a Skill's organization changes agent behavior while holding task knowledge fixed."`
- Definitions: T = task set; each task T = instruction + initial environment + verifier; B_T,c = Skill bundle for task T under condition c (metadata, root SKILL.md, executable helpers, non-executable support material); only bundles passing same construction protocol and accepted as preserving task semantics are compared; main contrast Baseline vs Progressive Disclosure (PD).
- Trials: each trial r_T,c,j is independent execution of T under c; repeated trials form R_T,c.
- Summaries: for each dimension d (outcome, efficiency, paradigm realization, routing quality), task-level summary A_d(T,c), not one collapsed score; within-task contrast Δ_d(T) = A_d(T,PD) − A_d(T,Base); benchmark/group results aggregate task-level comparisons.
- Three-stage pipeline (Figure 2): Controlled Variant Construction (paradigm-constrained rewrite + validation gates, revise loop) → Runtime Evidence Collection (Harbor framework, trial set and artifacts) → Multi-Dimensional Evaluation (task-level summaries, within-task contrasts; dimensions outcome, efficiency, paradigm realization, routing quality; findings as paradigm effect, runtime mechanism, translation patterns).
- Rewrite constraint: rewrite Skill under knowledge-preservation constraint so accepted variants differ primarily in organization; execute each task–condition pair in repeated matched trials; map artifacts into dimension-specific summaries.

## Controlled Skill variant comparison
**Covers:** Section 3.2 incl. Figure 3 archetypes (p. 5)

- Rationale: `"Directly evaluating raw Skill collections inevitably confounds their structural organization with varying author styles, content coverage, and implicit helper implementations."` Response: transform source artifacts into semantically matched pair — flat Baseline and structurally reorganized PD variant (Figure 3).
- Following Anthropic (Anthropic, 2025) Agent Skill guidance: PD minimizes immediate cognitive load with lightweight root SKILL.md routing to partitioned supporting resources only on demand; Baseline flattens identical knowledge into single self-contained file.
- Two-layer verification before evaluation engine:
  1. Structural Adherence: PD must feature concise root SKILL.md, physically decoupled supporting directories, explicit navigational hyperlinks within SKILL.md.
  2. Knowledge Preservation: both variants must hold task scope, workflow obligations, hardware/software dependencies, exact numeric thresholds, and verifier contracts invariant relative to source.
- Attribution claim: `"any downstream deviations in agent trajectories or pass rates are strictly attributable to structural layout rather than content drift."`
- Figure 3 example sizes (threat-detection / dapt-intrusion-detection): source SKILL.md root 1.3k; Baseline SKILL.md root 7.5k; PD SKILL.md root 0.9k plus support files 7.0k; Baseline via normalize structure, PD via reorganize structure; single skill root, PD with modular resources.
- Construction note: Skill-for-Skill transformations via LLM agent with dedicated transformation Skill; Harbor provides containerized sandbox for both Skill artifact generation and task execution.

**Covers:** Sections 2–3.2 (chunk pp. 3–5); plan row 02-the-most-closely-related-work-evaluates.
