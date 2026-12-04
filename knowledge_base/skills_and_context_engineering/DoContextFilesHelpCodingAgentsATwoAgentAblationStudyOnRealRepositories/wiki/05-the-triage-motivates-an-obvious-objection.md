> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# The Triage Motivates an Obvious Objection
**In one sentence:** The chunk argues the correctness null is not an inert-manipulation artifact — the files rate “Good”/“Excellent” and the pre-registered probe shows they perturb behavior without ever converting a near-miss to a pass — and reconciles prior contradictions as injection-mechanics cost effects plus agent-specific borderline effects, with correctness bounded to <10–15pp across 291 runs (288 evaluated).
## Key points
- The objection is that the null reflects an inert manipulation (“we injected text that did nothing measurable”), addressed directly with a pre-registered 36-cell manipulation-validity probe.
- Context-file quality is validated by a structured rubric applied across a 40-repository AGENTS.md corpus (coverage of build/test/style conventions, architectural guidance, specificity): firebase rates “Excellent,” pdm and opshin rate “Good.”
- The probe finding is that the real AGENTS.md can perturb behavior — including strategy shifts and a dose-dependent reduction in blind full-suite test runs on the one repository whose context file warns about test cost — but “never converts a near-miss to a pass.”
- The stated failure mechanism is that real coding tasks fail on “implementation skill, not missing repository knowledge that a context file could supply”; the single Claude task with cross-agent dynamic range at n=3 repeats showed a non-positive trend, explicitly “a single-task observation, not a general downward effect.”
- The Paper 1 / Paper 2 reconciliation is offered “as a hypothesis, since we do not have access to their exact task sets”: (1) no correctness gain on either agent family (confirming Paper 2); (2) Paper 1’s efficiency gain and Paper 2’s “over 20%” inference-cost increase both reflect “the mechanical cost of context injection (larger prompts → more tokens), not a task-performance improvement”; the authors’ own SELECTIVE cache-efficiency reduction (pHolm =0.012) is “likewise an artifact of injection mechanics, not agent capability.”
- Scoped practitioner read (3 Python repositories, naturalistic style-guide-type context, injection channel rather than content) is that generic context files “do not measurably improve coding-agent correctness (bounded to <10–15pp)”, so effort may pay off less than task decomposition, tooling, or example-driven prompting — but SELECTIVE still “measurably reduces wasted full-suite test runs (Table 2)”, so context “may still earn its place on cost and latency grounds.”
---
## Inert-manipulation objection and probe
> “The triage motivates an obvious objection: perhaps the null reflects an inert manipulation—we injected text that did nothing measurable. We address this directly with a pre-registered probe.”

- Rubric covered “coverage of build/test/style conventions, architectural guidance, and specificity” across a 40-repository AGENTS.md corpus.
- Ratings: firebase “Excellent,” pdm and opshin “Good.”
- Limitation 6 restatement: “our own rubric assessment rates the files Good/Excellent—so the null is not an artifact of low-quality or inert context.”
- Open question left: “Whether purpose-built, task-specific context (a fact the agent provably cannot infer) would help remains an open question for future work.”

## Reconciliation hypothesis (Paper 1 / Paper 2)
> “Our results suggest a reconciliation of the Paper 1 / Paper 2 contradiction (offered as a hypothesis, since we do not have access to their exact task sets)”

1. “Context files do not improve correctness on either agent family (confirming Paper 2).”
2. “The efficiency gain Paper 1 reports likely reflects the mechanical cost of context injection (larger prompts → more tokens), not a task-performance improvement.”
3. “Notably, Paper 2 reports the opposite sign on its own cost metric—context files increase inference cost by over 20%—consistent with injection mechanics, not agent capability, driving these numbers in either direction depending on setup.”
4. “Our SELECTIVE strategy achieves a real cache-efficiency reduction (pHolm =0.012), but this is likewise an artifact of injection mechanics, not agent capability.”
5. “Prior disagreements may reflect agent-specific borderline effects (§4.3): a task in one agent’s informative band appears in another’s floor/ceiling.”
6. Gloss: “The ‘borderline is agent-specific’ finding explains prior contradictions and implies that future ablation studies must screen tasks per-agent to achieve informative dynamic range.”

## Practitioner implications (§5.4)
> “The AGENTS.md files in our sample are real-world context files representative of practitioner effort—style guides, architectural notes, error-handling conventions.”

| Scope / claim | Exact wording / number |
|---|---|
| Scope | “3 Python repositories, naturalistic style-guide-type context, and the injection channel rather than content” |
| Correctness | “we detect no correctness benefit: in this sample, generic context files do not measurably improve coding-agent correctness (bounded to <10–15pp; see Limitations)” |
| Cannot rule out | “benefits for other languages, larger repositories, or purpose-built task-specific context” |
| Safe reading | “effort spent on generic context documents may pay off less than effort on task decomposition, tooling, or example-driven prompting” |
| Actionable nuance | “even when context does not change pass/fail, it can change how the agent works—our SELECTIVE strategy measurably reduces wasted full-suite test runs (Table 2)—so context may still earn its place on cost and latency grounds” |

## Conclusion (§6)
- “We presented a controlled ablation of context-injection strategy for coding agents, spanning 291 agent runs (288 evaluated) across two frontier agents and 17 real-world tasks, plus a 36-cell manipulation-validity probe.”
- “Context-injection strategy does not measurably move correctness (observed effects bounded to <10–15pp via descriptive TOST equivalence; not a powered equivalence claim, §4.5).”
- “The two surviving efficiency effects are both narrow and process-level: a cache-footprint reduction for Claude’s SELECTIVE strategy” and “a dose-dependent reduction in blind full-suite test runs on the one repository whose context file warns about test cost—neither changes the correctness outcome.”
- Release: “full experimental harness, 291-run dataset (288 evaluated cells), and power analysis code to support future work on scaling this design to the ∼120-task threshold needed for powered equivalence at 10pp.”

## Limitations, ethics, and harness (as in chunk)
1. Sample size: “15/17 tasks with 3 repeats. MDE >30pp; a 10pp effect is undetectable.” TOST “bounds the effect to <10–15pp but cannot achieve narrower equivalence without ∼120 tasks.”
2. Repository diversity: “Three Python repositories. Results may not generalize to other languages, larger codebases, or repositories with exceptionally detailed context files.”
3. Injection-channel asymmetry: “Claude receives context via system prompt; Codex via user-turn prepend (no system-prompt flag). This is a confound between the agent arms, though the within-agent strategy comparison remains clean.”
4. Ecological validity: “ALWAYS ON condition injects context via system prompt every turn, which is stronger than the natural workflow (agent reads the file once from the workspace). We argue that if guaranteed presence does not help, natural discovery cannot either—but this is an inference, not a direct measurement.” A fourth “natural” condition “where the file simply exists in the workspace would strengthen ecological validity.”
5. Selective construction: “Selective is our construction, and its corpus is not content-matched.” Wiki-split design and retrieval hint are specific choices; alternatives such as semantic retrieval “might yield different results.” “SELECTIVE wiki equals the AGENTS.md only for opshin; for pdm and firebase it is a broader auto-generated repository wiki (∼10×/18× larger), so SELECTIVE confounds delivery channel with context corpus for two of three repositories (§3.3).” This “does not threaten the correctness null (the larger corpus, if anything, gave SELECTIVE an advantage it did not convert into passes), but it does mean we cannot cleanly attribute the SELECTIVE cache-footprint reduction to channel alone, and a content-matched split is required before interpreting SELECTIVE as a pure channel manipulation.”
6. Inert-manipulation concern: files are “naturalistic (not purpose-built for specific tasks)”; probe “shows the real AGENTS.md can perturb behavior but never converts a near-miss to a pass.”
7. Model-version snapshot: “All results are specific to claude-sonnet-4-6 and gpt-5.5 as of this study; agent behavior, and hence the null, may shift as these models are updated.”
8. Mixed provenance: “Claude repeat-0 ran on a local machine; repeats 1–2 on the pod.” Sensitivity analysis dropping repeat-0 “leaves the correctness null intact: Claude’s marginal pass-rates remain 53–55% under all three strategies, and every paired strategy contrast stays within ±3.3pp (largest shift: SELECTIVE − NONE moves from +2.2 to 0.0pp). Behavior is also stable on matched cross-check cells (e.g. 22 vs. 23 turns).”
- Ethics: “no human subjects or personal data”; subjects are AI coding agents on public open-source repositories; “egress-locked sandbox”; “(Claude Code, Codex) are the object of study, not authoring tools”; authors used AI assistant for drafting/code scaffolding with results verified against released data.
- Harness (Appendix A fragment): defense-in-depth — “(1) DNS blackhole for GitHub (egress lock); (2) git remote remove on all workspace remotes; (3) git push/commit/remote denied via PATH shims and Claude’s --disallowedTools; (4) GH TOKEN/GITHUB TOKEN stripped from environment; (5) future git history pruned (agent cannot git show the gold commit)”; evaluation — “(1) capture diff against base sha; (2) restore gold test files to base state; (3) apply gold test patch; (4) run pytest with per-repo configuration; (5) pass iff all gold tests pass with zero failures/errors.”

**Covers:** Failure-mode triage and inert-manipulation objection chunk (§§5–6, Limitations, Ethics Statement, Appendix A harness fragment as present in chunk 05).
