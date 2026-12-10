> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: # Spec-Driven Development Stops Too Early

## Claims vs. evidence

The central claim is that current spec-driven development tooling — GitHub Spec Kit, AWS Kiro, BMAD, OpenSpec — spec-drives features while leaving the project itself unspecified, so feature-level rigor does not compose into project-level coherence.

This diagnosis is plausible and internally consistent: if every feature spec quietly assumes its own architecture, build order is chosen by feel, scope lives in the author's head, and two features solve the same problem differently, then a breakdown around the fourth feature is exactly what one would expect. The "feature four" framing reads as field observation rather than measured result, but it rings true as a stylized fact about greenfield agent-built codebases.

Two negative claims carry most of the argumentative weight. First, that million-token context windows do not substitute for a project-level anchor because retrieval is not authority: the agent can see prior features without knowing which assumptions are canonical. Second, that constitution and steering files are guardrails, not plans — they constrain what not to do rather than defining what the system is, how it is structured, and in what order to build it. Both distinctions are conceptually sharp and match the summary's evidence, though neither is backed here by controlled comparison or failure-rate data.

The remedy claim is that a project tier (Scope, Architecture, Implementation Plan) joined to the feature tier (Specify, Design, Tasks, Implement) at exactly one artifact — the implementation plan — restores coherence, with two-way flow of planned features downward and corrections back upward. The mechanism is clear, but the evidence presented in the summary and wiki is design rationale plus a reference implementation, not an evaluation: no before/after defect rates, rework hours, or architecture-conformance measures are reported.

The process claim is that a shared discipline — specialist drafts, consistency check against upstream docs, adversarial panel until zero high-severity concerns, human approval sealed by content hash with cascading invalidation — makes change cost explicit and prevents stale downstream work from surviving upstream revision. That is a credible control mechanism, but its effectiveness hinges on review quality and hash hygiene, neither of which is quantified in the available materials.

## Genuinely new vs. repackaged

Genuinely new, at least in the SDD-tooling conversation, is the telescoping framing itself: naming the missing level, specifying its three artifacts in order, and insisting the tiers join at exactly one artifact. Most tool docs treat project context as ambient prompt material; here the Implementation Plan becomes a maintained interface that one tier produces and the other consumes.

Also distinctive is the explicit two-way seam: planned features flow down while corrections discovered during feature work flow back to keep tiers consistent. Bidirectional traceability is old systems-engineering practice, but making it the single joint between AI project skills and feature skills is a crisp operationalization.

The shared review discipline is largely repackaged. Specialist-drafter patterns, consistency checks, adversarial or red-team review with named roles (critic, pragmatist, devil's advocate, security reviewer), human gates, and hash-sealed approvals with invalidation on upstream change recombine familiar ideas from design review, RFC processes, architecture decision records, and build invalidation. The contribution is standardization across tiers, not invention of any single step.

Similarly, the Scope–Architecture–Plan decomposition restates classical project inception (vision/scope, architecture overview, phased delivery plan with dependencies and MVP cut line). Its value here is positional: it says what must exist above feature specs before agents are allowed to build, rather than proposing a novel architecture method.

The guardrails-vs-plans distinction is a genuinely useful clarification for the current tool debate, even if the underlying plan-vs-constraint dichotomy is textbook requirements engineering. It gives practitioners a test: if the document cannot answer what we build, how it is structured, and in what order, it is not a project spec.

## Weaknesses and blind spots

The largest gap is empirical thinness. The materials as summarized offer a failure taxonomy, a mechanism, and a two-skill implementation, but no comparative evidence: no sample of projects, no baseline drift rate, no review-cost or latency data, no false-positive rate for the adversarial panel. A skeptic cannot tell whether telescoping prevents rework or merely front-loads it.

Second, cost and ceremony are under-analyzed. Human approval at every artifact in both tiers, plus re-approval cascades on any upstream edit, can easily become a bottleneck. The article correctly exempts single-feature work, but the boundary condition for "nontrivial greenfield" is vague, and there is no guidance on batching approvals, delegating low-risk gates, or living with provisional inconsistency during spikes.

Third, the content-hash sealing mechanism is described at the level of intent. Key questions are unanswered in the summary: what exactly is hashed, where approvals are recorded, how partial or overlapping edits are handled, whether hash mismatch blocks agent execution or merely warns, and how to avoid approval fatigue driving rubber-stamping. Without enforcement detail, cascading invalidation is a policy aspiration.

Fourth, adversarial review quality is assumed. A panel of critic, pragmatist, devil's advocate, and security reviewer that runs "until zero high-severity concerns" needs severity rubrics, stopping rules for medium/low issues, reviewer diversity, and protection against role collapse where one model plays all parts with the same blind spots. None of that is visible in the excerpted material.

Fifth, the treatment of architecture is static. Real projects learn architecture from building: data shapes, integration constraints, and performance realities force plan revision. The seam is said to run both directions, yet the emphasis is on downstream invalidation rather than on cheap upstream revision, spike-driven discovery, or explicitly provisional architecture. There is a risk of over-freezing early decisions.

Sixth, brownfield, migration, and operations concerns are largely absent. Legacy constraints, strangler patterns, data migration, rollout, observability, and ownership rarely fit a clean Scope–Architecture–ordered-features sequence, and the method offers no explicit bridge to existing code, running systems, or platform standards.

Seventh, security and risk handling appear as a reviewer role rather than as artifacts. Architecture is said to cover components, data, tech choices, and real risks, but there is no threat model, data-classification, or compliance gate in the artifact list, which matters for networked and data-platform work.

Eighth, the method assumes a cooperative single-author context. Competing stakeholders, contested scope, and priority churn have no explicit resolution mechanism beyond human approval, so the approach may under-specify governance where scope negotiation is the hardest part.

Ninth, tooling lock-in is a quiet risk. Tying the seam to two specific skills and a shared plan file is pragmatic, yet teams on other stacks will need to reimplement consistency checks, panel prompts, and hash enforcement, and the article gives no portability criteria or conformance tests for such ports.

Tenth, there is no treatment of measurement. Without drift metrics, rework accounting, or review-latency tracking, teams cannot tell whether the added project tier is paying for itself or simply moving failure earlier into planning debates.

## Applicability

Telescoping SDD applies where the feature set is not obvious, dependencies order the work, and architecture would otherwise be discovered by archaeology six features in. That is nontrivial greenfield services, multi-component refactors with cross-cutting contracts, and platform efforts where duplicated solutions and disagreed assumptions are expensive.

It does not apply to single-feature tasks, bug fixes, narrow refactors, spikes, or cases where the architecture is genuinely already fixed by the surrounding system. There, the project tier is pure ceremony and a short feature spec with tests is the proportionate tool.

Adoption prerequisites are a writable scope boundary, authority to freeze and version architecture inputs, a real human approver with domain context, and a repository layout where the plan document can function as the single interface between project and feature work. Without those, hashes and gates will be bypassed.

**Relevance to my work**

- AI/ML engineering: use the project tier to pin problem framing, data scope, evaluation gates, and non-goals before feature specs proliferate; reserve the Architecture artifact for dataset contracts, feature-store choices, training/serving splits, eval harnesses, and explicit model-vs-heuristic boundaries, so experiments flow down from the plan and metric corrections flow back.
- Agentic systems: apply the single-seam idea literally — one implementation plan mapping agent roles, tool contracts, memory and state ownership, and build order — because disagreeing per-feature assumptions about tools, auth, retries, and idempotency are the direct analogue of the article's feature-four failure; enforce consistency checks of each agent feature spec against tool and state contracts.
- Elisity data platform: highest fit for cross-cutting platform tracks (ingestion, identity/policy, segmentation, telemetry) where duplicated transformations and ad hoc ordering are costly; encode source contracts, schema ownership, pipeline dependencies, and MVP cut line in the plan, and use hash-sealed approvals to prevent silent drift in scope or key architectural choices across parallel feature streams.

## What this changes

For practitioners already doing feature-level SDD, this changes where specification starts: no multi-feature agent build begins without a written Scope, an Architecture sketch with risks, and an ordered Implementation Plan with dependencies and an MVP line. The plan document becomes the only legitimate source of "what to build next."

It changes review from optional diligence to a blocking control: every artifact ships only after consistency check, adversarial pass with zero high-severity concerns, and human approval, with content-hash sealing so upstream edits visibly invalidate downstream work. Stale specs become detectable rather than deniable.

It changes tool design toward a two-skill boundary: one skill owns project thinking and produces the plan, another owns feature execution and consumes it. Teams integrating Spec Kit, Kiro, BMAD, or OpenSpec-style flows should wrap rather than replace them, adding the project tier and the enforcement around approvals.

It does not change the need for engineering judgment about when rigor pays. The lasting operational rule from the piece is selective ceremony: lightweight feature SDD for obvious work, telescoping SDD when architecture is at stake. Adopting it as a universal mandate would trade drift for gridlock.

It also reframes context engineering as governance rather than capacity. Instead of asking how much history fits in the window, teams ask which document is authoritative, who approved it, which hash it carries, and which downstream artifacts must be re-approved when it changes.

For agentic workflows specifically, it shifts the agent's job from inferring project intent to complying with it. The agent gains less freedom to reinterpret architecture per feature, but also gains a clearer escalation path: surface a plan correction rather than silently forking the design.

## Verdict

The diagnosis is stronger than the evidence for the cure, but the diagnosis alone justifies action: unspecified projects reliably produce disagreeing architectures, ad hoc order, duplication, and shifting scope, and neither bigger windows nor guardrail files fix a missing plan. The proposed two-tier structure with a single plan seam and hash-sealed cascading approval is a sound, low-regret scaffold for multi-feature agent work, provided teams instrument its cost, define severity and approval rules, and keep architecture revisable.

For multi-feature greenfield and platform tracks of the kind described above, run it as a bounded pilot with explicit success criteria; do not mandate it for single-feature work. That makes the call: **trial**
