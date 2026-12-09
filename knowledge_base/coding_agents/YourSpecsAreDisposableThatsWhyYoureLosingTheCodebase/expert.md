> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: # Your Specs Are Disposable. That's Why You're Losing the Codebase.

## Claims vs. evidence

**Claim 1: Most "SDD" is structured prompting, not a methodology.**
The article holds that unless the spec is kept current and authoritative, the team is not doing Spec-Driven Development at all. This is a definitional move, not an empirical finding — but a useful one. It correctly reframes the failure mode: a write-once markdown file cannot preserve intent across sessions. The mechanism is plausible and matches well-known documentation rot and chat-history loss, though the wiki excerpts provide no controlled comparison (e.g., spec-anchored vs. code-owned teams on defect or rework rates).

**Claim 2: Disposable specs are quiet technical debt in the form of lost intent.**
This is the strongest claim and the least quantified. The causal chain — edge cases, constraints, and rationale vanish → next change starts from degraded context → agents rediscover or invent rules → systematic inconsistency — is coherent and consistent with practitioner experience of agent-generated code. What is missing is magnitude: how fast does intent decay, which kinds of intent decay fastest, and what does the rework actually cost? Without that, "debt" remains a metaphor rather than a budgetable quantity.

**Claim 3: Maturity is distributed as spec-first (dominant) > spec-anchored (skipped) > spec-as-source (rare/experimental).**
Treat this as informed taxonomy, not measurement. No sampling frame, telemetry, or survey method is given in the excerpts. The ordering rings true — continuous regeneration is genuinely hard in production codebases — but the article cannot tell us whether "most" means 60% or 95%, or whether spec-anchored practice is actually sufficient to stop the erosion it diagnoses.

**Claim 4: Tooling choice does not explain the failure; the write-once habit does.**
The framework survey (GitHub Spec Kit ~131k stars, OpenSpec ~66k stars, BMAD-METHOD ~52k stars, AWS Kiro, Tessl) supports the "habit over tools" reading only weakly. Star counts measure attention, not efficacy or retention of intent. The more defensible version of the claim is narrower: each surveyed framework *can* support stronger practice (Spec Kit's Spec → Plan → Tasks → Implement, OpenSpec's ADDED / MODIFIED / REMOVED deltas, Kiro's first-class requirements/design, Tessl's regenerate-from-spec), so no framework uniquely solves abandonment. That is a design observation, not proof that discipline beats tooling in all contexts.

**Claim 5: Contract-Driven AI Development points toward a durable source of truth.**
C-DAD (attributed to Enrico Piovesan) — preconditions, postconditions, invariants, exception flows that agents and pipelines can enforce — is presented as a direction, not an established replacement. The conceptual upgrade is real: checkable contracts differ qualitatively from readable prose. But enforceability is asserted rather than demonstrated; the excerpts offer no adoption data, counterexample handling, or cost analysis.

**Overall assessment.** The article's logic is strongest where the mechanism is directly observable (abandoned markdown, lost rationale, repeated re-decisions) and weakest where it generalizes (prevalence of each level, efficacy of any fix). An expert reader should therefore accept the problem framing provisionally, demand local measurement before scaling the prescription, and treat the framework and contract material as a map of options rather than a ranked recommendation.

## Genuinely new vs. repackaged

**Genuinely clarifying:**
- *Naming the disposable-spec habit.* "Write once, generate, abandon" was previously discussed as prompt hygiene or docs rot. Framing it as the *default* SDD workflow — and hence as systematic intent debt — gives teams a shared term for a failure they otherwise attribute to bad prompts or weak models.
- *The three-level ladder.* Spec-first vs. spec-anchored vs. spec-as-source is a compact maturity model. Even if the prevalence assignments are unmeasured, the ladder itself is actionably diagnostic: a team can locate itself in one sentence.
- *Habit-over-tooling as the binding constraint.* Resisting the reflex to fix knowledge loss with another framework is a mature corrective in a hype-heavy tooling market.

**Mostly repackaged:**
- *Specs as source of truth.* This restates decades of single-source-of-truth, documentation-as-code, and model-driven engineering arguments. The novelty is applying them to agent sessions rather than human readers.
- *OpenSpec deltas and Kiro artifacts.* ADDED / MODIFIED / REMOVED markers recapitulate ADRs, changelog-driven design, and migration-style change logs. Kiro's requirements/design/tasks objects recapitulate classic requirements-management tooling inside an IDE.
- *BMAD-METHOD roles.* Multi-agent analyst/PM/developer/QA roles mirror scaled-agile ceremonies with agent labels.
- *Spec-as-source regeneration.* Tessl's "edit the spec, regenerate the code" is the oldest model-driven dream with a new execution engine. The article is honest that the pure version remains aspirational.
- *Contract-driven direction.* Preconditions, postconditions, and invariants are Design by Contract (Meyer/Eiffel, JML, TLA+/alloy-adjacent thinking) applied to agent guardrails. The contribution is positioning contracts as the *successor anchor* to feature prose, not inventing the contract concept.
- *The quoted test.* "If the specification is not kept current and treated as the actual source of truth, you are not practicing SDD" is rhetorically effective but analytically circular: it protects the methodology from counterexamples by reclassifying every failure as non-SDD. Experts should read it as a norm, not a falsifiable claim.
- *Framework differentiation.* The greenfield (Spec Kit) vs. brownfield-change (OpenSpec) vs. integrated-environment (Kiro) vs. aspirational-regeneration (Tessl) split is genuinely useful as a selection heuristic, even though each entry repackages older ideas. The packaging — one page of trade-offs — is the value.

## Weaknesses and blind spots

- **No economics of maintenance.** The prescription — update the spec with every meaningful change — has a real cost: writing time, review load, merge conflicts between spec and code, and a second artifact that can itself drift. The article never prices this or defines "meaningful change," so teams cannot decide where spec-anchored discipline pays and where it is overhead.
- **No drift-detection mechanism.** If the binding problem is spec-code divergence, the analysis should address how divergence is detected: CI checks, spec-coverage gates, agent self-audit, or human review obligations. Without enforcement, "keep it updated" is exhortation.
- **Survivorship of the code-as-truth case.** Some knowledge legitimately lives in code: performance-tuned paths, emergent integration behavior, and fine-grained error handling that would bloat any spec. The article underplays when direct code edits are correct and how a spec-as-source regime absorbs them without brittle regeneration.
- **Thin brownfield guidance.** OpenSpec is rightly flagged for evolving codebases, but migration of an undocumented legacy system *into* spec-anchored practice — reverse-engineering intent, prioritizing which modules earn specs first — is left unexplored.
- **Unexamined lock-in and scale risks.** Kiro's proprietary IDE framing and Tessl's regeneration vision carry switching-cost and blast-radius questions (what happens when regeneration rewrites a subtle hotfix?). These failure modes are not analyzed.
- **C-DAD expressiveness limits unaddressed.** Not all intent is contractible: UX judgment, product trade-offs, "why we chose this vendor" rationale, and probabilistic ML behavior resist pre/postcondition form. The article does not bound where contracts work and where narrative specs remain necessary.
- **Missing human factors.** Who owns the spec, who reviews spec diffs, how spec review interacts with code review, and how to incentivize updates under deadline pressure are organizational questions the technical framing sidesteps.
- **Evidence gap on agent behavior.** The claim that agents "rediscover or invent" lost rules needs grounding: which context-window, retrieval, or memory architectures mitigate this, and how much does a maintained spec actually improve agent task success versus good retrieval over code?
- **No versioning or conflict model.** Concurrent agent sessions editing the same spec, conflicting deltas, and spec-merge semantics are unaddressed — yet multi-agent use (BMAD-METHOD's own premise) makes them first-order problems.
- **Security and compliance silence.** For regulated data flows, a prose spec is not evidence of control; audit trails, approval records, and enforced policy checks matter more. The article misses the chance to connect spec-anchored practice to those harder requirements.
- **Overlooked alternative: tests as specs.** Executable specifications — acceptance tests, property tests, schema assertions — already serve as maintained, checkable intent in many teams. The article positions narrative specs and contracts as the answer without situating executable tests in the ladder.
- **Success criteria absent.** What would falsify the thesis? Reduced re-decision rate, faster agent onboarding to a module, fewer intent-related regressions? Without proposed metrics, teams cannot tell whether their spec-anchored pilot worked.

## Applicability

Use spec-anchored discipline where intent is expensive to lose: long-lived services, multi-team surfaces, regulated or safety-relevant paths, high-churn domains with frequent agent sessions, and any module where the same rule has already been re-decided twice. Accept spec-first (deliberately disposable) for spikes, throwaway prototypes, and single-session scaffolds — but label them as such and quarantine them from production paths.

Prefer OpenSpec-style deltas for brownfield evolution, Spec Kit-style full specs for greenfield slices, and contract-style checks only for narrow, high-value invariants first (auth boundaries, billing transitions, data-retention rules). Reserve full regenerate-from-spec for small, well-bounded components where regeneration blast radius is reviewable.

Scope conditions matter. Spec-anchored practice pays most when sessions are numerous (many agent runs per week), authorship is diffuse (several humans plus agents), and intent is non-obvious from code (domain rules, compliance constraints, cross-service agreements). It pays least for solo-authored utilities, performance-critical kernels, and UI polish where the code or the screenshot is genuinely the clearest record.

A further boundary: the article's survey skews toward greenfield-friendly flows, so brownfield teams should invert the default — start from change deltas on the modules with the highest re-decision pain, and only backfill full specs where deltas prove insufficient.

- **Relevance to my work**
  - *AI/ML engineering:* training and evaluation intent (dataset versions, feature definitions, metric choices, threshold rationale) decays faster than model code; a spec-anchored experiment record plus enforced data/eval contracts would reduce "why did we change that threshold?" rediscovery.
  - *Agentic systems:* multi-agent pipelines multiply the disposable-spec failure — each agent session inherits degraded context; maintained capability specs plus machine-checkable pre/postconditions on tool calls are the direct antidote to invented rules and inconsistent tool use.
  - *Elisity data platform:* long-lived schemas, access policies, and pipeline SLAs are exactly the edge-case-and-constraint-heavy knowledge the article warns about; OpenSpec-style change deltas per schema/policy change and contract-style invariants (e.g., retention, lineage, access preconditions) map cleanly onto platform governance needs.

## What this changes

- **Default to spec-anchored on durable code.** Every meaningful PR updates the spec delta (what changed: ADDED / MODIFIED / REMOVED) alongside code and tests. A PR without a spec delta on a spec-owned module is incomplete by definition.
- **Make abandonment visible.** Track spec freshness per module (last spec update vs. last code change) as a lightweight health signal; let staleness trigger review rather than relying on memory.
- **Gate the critical few with contracts.** Convert the highest-cost invariants into enforceable checks (schema tests, policy assertions, pipeline SLAs) before attempting broad prose-spec coverage. One enforced invariant beats ten maintained paragraphs.
- **Pilot regeneration narrowly.** Select one small, well-tested component for a spec-as-source experiment with regeneration confined to reviewable diffs; document where direct code edits were still required and why.
- **Separate durable rationale from disposable scaffolding.** Keep "why" (decisions, rejected alternatives, constraints) in the maintained spec and "how I prompted it" in ephemeral session logs. Conflating the two recreates the disposable habit.
- **Assign ownership explicitly.** Name a spec owner per module, review spec diffs with the same seriousness as code diffs, and require agent-generated changes to include the spec delta in the same PR — otherwise the write-once habit reasserts itself under schedule pressure.
- **Measure one thing.** Before scaling, track re-decision events or intent-related regressions on the pilot module for a fixed window; expand spec-anchored coverage only if the rate falls relative to a comparable uncontrolled module.

## Verdict

The diagnosis is sharper than the evidence: disposable specs as intent debt and the three-level ladder are worth internalizing, while prevalence claims, star-count signaling, and the contract-driven future should be read as hypotheses, not findings. The corrective — maintained, change-linked specs plus narrow enforceable contracts — is low-regret and framework-independent, but full regeneration remains experimental and the maintenance economics unproven.

Concretely: do not reorganize around any single framework yet, do not commit to pure regenerate-from-spec on production paths, and do require spec deltas plus ownership on durable modules starting now. That scoped commitment earns the following call: **trial**
