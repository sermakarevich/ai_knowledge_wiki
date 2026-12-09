> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: The Spec as Source of Truth: Why Codebases Should Be Rebuildable from Documentation | Augment Code

## Claims vs. evidence

**Claim 1: The rebuild test is a binary completeness benchmark.**
Delete `src/`, regenerate from specs in a clean agent session; passing tests plus
matching production behavior means adequate coverage, divergence means gaps.
Evidence is moderate: a bootstrapping study (926-word spec re-implemented from scratch)
plus a diagnostic taxonomy (contract vs. unit vs. integration vs. cannot-start).
Plausible as a heuristic, but the row "tests pass but behavior differs" admits the oracle is incomplete.

**Claim 2: Agents are stateless, so specs are the only cross-session persistence.**
Strong on mechanism: Cursor rules, `CLAUDE.md`, Copilot instructions, `AGENTS.md`, and
Aider conventions all load context files up front; LLMs retain nothing between completions.
The 600-rejected-agentic-PR analysis supports the failure mode: accurate initial specs still
yield CI failures, duplicated work, and unwanted features when intermediate decisions are not fed back.

**Claim 3: Decisions-plus-rationale specs converge; requirements-only specs diverge.**
Conceptually strong and consistent with underspecification theory, illustrated by 403-vs-404
(CWE-200 enumeration), idempotent-cancel-returns-200 (retry safety), and sliding-window rate limiting.
But no controlled cross-model convergence experiment is offered, no n-models x n-regenerations metric.
Treat as well-grounded hypothesis, not measured result.

**Claim 4: Three rigor levels trade drift risk against friction.**
Stripe Spec-First, Netflix/Shopify Spec-Anchored, Uber/Netflix-UDA Spec-as-Source.
Evidence is by named production example, not controlled comparison.
Direction is credible; magnitudes (high to low to near-zero drift; low to medium to high friction)
and 2025-2026 tooling-maturity ratings (high/high/low-to-medium) are qualitative judgments.

**Claim 5: Augment Cosmos solves session-fidelity loss via shared context.**
Shared filesystem plus tenant memory; living-spec flow where code updates feed the next session.
Architecturally sound but vendor positioning without comparative data
versus plain versioned specs plus CI gates. Discount accordingly.

## Genuinely new vs. repackaged

Genuinely new is the synthesis, not any single component.
OpenAPI/Protobuf, Pact contracts, Spectral/oasdiff linting, ADRs, and code generation
(`// GENERATED FROM SPEC - DO NOT EDIT`) all predate this guide.
What is fresh here:
- Reframing them as one progression toward agent-regenerability.
- The rebuild test as a spec-coverage oracle with a fix order: structural, then integration, then business logic.
- Generation-grade vs. documentation-grade as an explicit rubric: inline machine-readable rules,
  co-located rationale by ID, executable constraints (CEL/regex/enum), CWE-mapped security, provenance.
- The Constitution Pattern as a versioned non-negotiable layer (SEC-001/CWE-285, DATA-001 audit events).

Repackaged: Level 1 is classic API-first/Stripe OpenAPI discipline; Level 2 is federated-schema
plus CI-gate governance (Netflix GraphQL, Shopify Packwerk + Sorbet); Level 3 restates
model-driven engineering and design-system generation (Uber seven-stack Figma-to-code).
The `x-business-rules` / `x-architectural-decisions` OpenAPI example is a good but conventional `x-` use.

## Weaknesses and blind spots

- **The oracle problem is understated.** The test depends on the existing suite plus "matches production,"
  yet standard tests miss guessed behaviors (headers, caching, retry semantics).
  Without traffic replay, property tests, or coverage metrics, a passing rebuild proves little.
- **No cost model.** Generation-grade specs with per-rule rationale, CWE mappings, CEL, and provenance
  are expensive to write and maintain. No estimate of burden, review latency, or Level 3 payback vs. Level 2.
- **Spec drift merely moves the drift.** "Near-zero drift by construction" holds only if every change
  flows through spec edits and regeneration, manual edits prohibited or confined to extension points.
  Hotfixes, migrations, vendor quirks, and perf tuning bypass the pipeline; rollback and trace mapping unaddressed.
- **Security-by-CWE-mapping is thin.** CWE tags (CWE-200, CWE-285) aid auditability but enforce nothing.
  Nothing here replaces threat modeling, security testing, or runtime policy enforcement.
- **Living-spec loop is unsolved.** Who writes code-to-spec back-propagation, and how are conflicts adjudicated?
  Agent-written specs risk compounding hallucinations; human-written updates reintroduce the bottleneck.
  Versioning specs without versioning model, prompts, and toolchains undermines reproducibility.
- **Generalizability limits.** Examples skew to request/response APIs and design systems (OpenAPI/GraphQL/Figma).
  Event-driven workflows, stateful pipelines, ML training loops, and infra behavior fit awkwardly; no idiom offered.
- **Vendor confound.** The framing (stateless agents need persistent specs) motivates the sponsor's platform.
  Evaluate Level 2 practices on independent merits.

## Applicability

Useful where contracts are precise, consumers many, and agent-generated code already flowing:
platform APIs, auth/billing/cancellation paths, multi-team boundaries, design-system components.
Less useful first for prototypes, notebooks, or systems whose behavior lives in data and history, not schemas.

- **Relevance to my work**
  - **AI/ML engineering:** adopt the generation-grade rubric for inference and evaluation contracts;
    inputs/outputs, retry/idempotency semantics, error reason codes, MUST vs. SHOULD enforcement;
    add provenance (model, data snapshot, eval version) so reruns are reproducible, not just regenerable.
  - **Agentic systems:** treat context files (`AGENTS.md` / `CLAUDE.md` / tool rules) as the Level 1-2 beachhead;
    constitution layer for safety/compliance invariants, feature specs for task contracts;
    CI lint plus contract tests before Level 3 claims; mandate spec back-propagation on accepted agentic PRs.
  - **The Elisity data platform:** run the sequence on one critical service (identity/auth or core API):
    machine-readable spec, Spectral/oasdiff lint report-only then blocking, Pact-style contract tests,
    then a scoped rebuild test; encode hardest implicit decisions first
    (header format, 403-vs-404, rate-limit window, cancel/retry, audit events for SOC 2).

## What this changes

Code review shifts toward spec review: from "does this diff look right" to "is the decision plus
rationale captured so the next agent reproduces it." CI gains spec lint and contract-compatibility gates;
the rebuild test joins as periodic chaos exercise, not a daily gate. Documentation becomes executable
constraint: rules with IDs and enforcement levels, ADRs linked by reference, validation as CEL/regex/enum,
errors with reason codes and retry guidance. Ownership moves from provider-owned docs to shared contract
repos, eventually spec-team-or-tooling at Level 3. Honest scope is narrower than "code becomes disposable":
tests plus specs become the checkpoint, and regeneration is safe only inside their envelope.

## Verdict

Diagnosis (stateless agents + implicit decisions = drift) and Levels 1-2 are sound, evidenced by
mechanism and production precedent, and cheap to pilot. Level 3 stays aspirational for most teams:
immature tooling, high friction, unresolved maintenance and debugging costs. Run the rebuild test
as a diagnostic, invest in generation-grade specs and Level 2 enforcement on critical paths,
and defer full spec-as-source until gates and contract tests are boring. On that basis: **trial**.
