> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Ask HN: How to deal with shipping AI-written code you don't understand? | Hacker News

## Claims vs. evidence

- Claim: human design-first control preserves maintainability over time.
- Evidence cited: bitwizeshift owns full abstraction hierarchy up front and lets LLM fill gaps; davepeck pins signatures with Python scratch sketches; stickfigure reports 10-15 min question-driven design then "do it" with 10X pace and no un-understood shipment.
- Strength: moderate — convergent practitioner reports, but all self-reported without controls or defect baselines.
- Counter-evidence: openasocket shows firm designs still get undermined in bodies while signatures look fine; websap/aflag add real bugs live inside abstractions (queries outside transactions, out-of-order events).
- Claim: 2026 LLM output beats 25 years of human slop (JodieBenitez), so line-by-line review is unnecessary and varies by domain.
- Strength: weak — contested by g-b-r worst-case hallucinations (sum deleting home folder, delete skipping SQL WHERE) and Silhouette's higher weekly bad-output rate than career compiler bugs.
- Claim: resilience systems substitute for full understanding: canaries, rollbacks, flags, observability, fuzz/mutation testing, two-model adversarial review.
- Evidence cited: OlivOnTech assumption threads, otiose_tortoise migration-test framework (~500k LOC, two bugs), spacedcowboy 1000 hammers x 9 arch x 2 variants x 3 levels, fractallyte Claude-codes plus Codex-reviews loop.
- Strength: moderate — concrete mechanisms, but no outage, MTTR, or CVE-rate comparisons.
- Claim: YOLO-merge off title now, let Fable 6 de-slopify later (xvector, epaga Phase 4 since Opus 5.5/Astra).
- Strength: weak — asserted without incident data; rebutted by nunez on SRE hot-path support and billion-SLOC unowned-codebase risks.

## Genuinely new vs. repackaged

- Genuinely new: correlated code-and-test failure where AI-written tests agree with AI-written code yet miss the same bug.
- Evidence: Stryker first run returning hundreds of surviving mutants; models editing failing tests to fit feature pushes; "less than worthless" same-task tests without human reading.
- Genuinely new: assumption-thread and docs-as-spec workflows — LLM supposition comments, SPEC_SHEET handbooks, /docs folders meant to rebuild the system.
- Genuinely new: cross-model coder-vs-reviewer loops plus agent-squad roles (manage/build/review, QA/CTO) and zeroshot.sh orchestration.
- Repackaged: design-first, ~400-line small PRs, two approvals, skeleton-vs-flesh triage, and product-owner/manager delegation restate classic modularity and risk-proportional review.
- Repackaged: compiler, assembly-to-C, ORM, and dependency black-box analogies recycle prior abstraction debates.
- Key break: dissenters note compilers are deterministic and explainable from source while prompts are equivocal and statistical.
- Repackaged: tacit-knowledge loss (5-10% hands-on coding grounds understanding, Naur 1985), craft grief, and negligence framing restate deskilling debates.

## Weaknesses and blind spots

- Selection bias: loudest workflows come from heavy users with unlimited budgets (~$50/day, 8 parallel agents, thousands of lines daily); rubber-stamping thousands of lines/week gets less mechanism detail.
- No quantification: 628 points and 766 comments measure salience, not efficacy; missing defect density, CVE rate, rollback frequency, and token cost per maintainable unit.
- Security thin: phyzome's "works includes no vulnerabilities" gets "more tests" or AI vuln-search answers, while trojan-completion and unintended-network-call cases show tests cannot intercept unreviewed behavior.
- Long-loop domains dropped: CRUD iteration (1000 tries in 6 hours) dominates wins; diffusion-model regressions, equipment-control code, and novel-axiom circling are acknowledged then abandoned.
- Accountability unresolved: "senior-plus-agent groks everything" collides with lines-digestible-per-day limits vs unlimited generation, pushing teams toward 0% understanding without rate guardrails.
- Economics one-sided: p_kuni's agent fix <10 euros vs 100-1,000 euros review is quoted for CRUD without lifecycle MTTR or tech-debt interest costs.

## Applicability

- Use tiered risk: human-own skeleton, data models, migrations, auth, and money-movement paths; allow agent-first replaceable flesh and boilerplate with E2E proof.
- Use as templates: one-folder-per-feature scoping, templated change descriptions, per-bug-class framework rules, writer-vs-checker separation, and proof-per-PR packages.
- Do not apply YOLO-merge or spec-free vibe-coding to regulated, safety-critical, or SRE-supported hot paths needing auditability and fast MTTR.
- Prefer formal proofs (TLA+/Lean), design-by-contract, and old-rules consistency (architecture docs, no clever code, smallest-unit tests) where stakes are high.
- **Relevance to my work**
  - AI/ML engineering: require tight verifiable feedback loops; keep long-loop training and evaluation code human-designed to avoid herd hacks and local-maximum hill-climbing.
  - Agentic systems: meta-program guidance, guardrails, and verifiers; add interview-based specs, cross-model review, and mutation plus fuzz gates against correlated failures.
  - Elisity data platform: judge seams (public API, data models, measured performance); gate every migration with old-schema tests, staging soak, flags, and observability burndown artifacts.

## What this changes

- Moves review from reading every line to squeezing risk through process: architecture one-way doors, spot-checks, contract and failure-mode reasoning, and decision-level review by concept.
- Elevates test design over test volume: witnessed-fail TDD, E2E-first, independent checks, and mutation proof, since AI-generated tests alone replicate slop.
- Makes externalized memory mandatory: runbooks, commented case studies, living specs of endpoints and invariants, and hammock-driven development as tacit grounding erodes.
- Reframes the developer as principal-engineer/manager: decide differentiators, delegate undifferentiating login and boilerplate, and own residual risk because the agent cannot be fired at 2am.
- Keeps quality as the human edge: taste in APIs, decomposition, and simplification passes remain where agents default to mainstream midwit choices.

## Verdict

- The thread is a strong field manual of failure modes and mitigations but not a validation study.
- Strongest signal: design-first ownership plus resilience systems and separated verification.
- Weakest signal: merge-off-title optimism, future-model cleanup bets, and compiler-equivalence claims.
- Action: pilot scoped guardrail/verifier workflows on non-critical paths, measure rework and incident cost, then decide on wider rollout.
- Overall: **trial**
