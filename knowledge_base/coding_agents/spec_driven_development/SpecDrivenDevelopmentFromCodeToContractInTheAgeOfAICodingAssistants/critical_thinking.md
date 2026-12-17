> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Spec-Driven Development:From Code to Contract in the Age of AI Coding Assistants

## Claims vs. evidence
- Central claim: making specs the source of truth fixes "vibe coding", where vague prompts force AI to guess format, permissions, limits, storage, and compression.
- The photo-sharing contrast is persuasive but illustrative, not experimental: vague "add photo sharing" vs. precise JPEG/PNG up to 10MB, S3 user-ID-prefixed keys, uploader-only delete, 1024px resize.
- The precise spec shows ambiguity is costly, but not that specs fully remove it; the paper asserts the AI "now has enough information", which overstates what one example proves.
- "Specs as super-prompts" claim is mechanistically plausible: modular specs fit agent context windows, enable parallel agents on non-overlapping tasks, and support self-checks.
- The cited "up to 50% error reduction with human-refined specs" rests on nascent studies [5][6] with no design, baseline, variance, or replication reported in the wiki excerpts.
- Strongest number is the 75% cycle-time reduction for API changes via OpenAPI plus Specmatic mocks and CI gating, by moving incompatibility detection to spec review.
- That result comes from one financial-services microservices case ("integration hell"), single site, no controls or sample size; treat as existence proof, not expected return.
- Cucumber enterprise case ("done means all Gherkin scenarios pass") shows shared business-technical language reduces done-disputes, but depends on stakeholder discipline not measured here.
- Simulink automotive case (block-diagram model simulated, certified C generated, never hand-edited, ISO 26262 traceability) shows feasibility where certified generation exists, not generality.
- Spec-as-source "eliminates drift by construction" is true by definition, yet conditional on the paper's own caveat: it needs high trust in generation, practical today only where that trust is established.
- Specify-to-Plan separation is well motivated: functional "what" alone still yields code violating architecture without plan constraints like "use PostgreSQL" or "all endpoints require auth".
- Overall weight: practitioner guide plus anecdotes, not causal evidence; direction likely right, magnitudes should be read as upper bounds.

## Genuinely new vs. repackaged
- The paper concedes lineage: TDD is "SDD at the unit level", BDD is "the most direct ancestor", plus DDD ubiquitous language and Agile stories/Definition of Done.
- Finster quote is embraced, not rebutted: "SDD is not a revolution ... it's just BDD with branding" — branding to remind practitioners specs should be authoritative, not advisory.
- Repackaged but usefully reframed: spec-first guides the build then may drift; spec-anchored maintains spec alongside code with sync enforced; spec-as-source is generate-only, never edit code.
- API-first parallel work ("any implementation matching the spec is valid by definition") and the HLD/SRS rot diagnosis ("by Sprint 3 the HLD is outdated") restate known design-first wisdom.
- Genuinely new synthesis: the rigor spectrum with selection guidance, and the Specify → Plan → Implement → Validate chain with plan-as-constraints and human review at each gate.
- AI-era addition is real: separating planning from implementation to bound agent non-determinism (Spec Kit /specify, /plan, /tasks; Kiro requirements→design→tasks; Tessl spec-as-source).
- Three deltas over HLD/LLD/SRS are incremental but operational: executable specs that fail the build, CI/CD validation on every commit, and AI-consumable structure.
- Practitioner Tip ("add detail only where multiple interpretations exist") restates lean-spec wisdom; value here is making it test-enforced and agent-consumable.
- Tool taxonomy (Cucumber/SpecFlow/Behave, RSpec/JUnit/pytest, OpenAPI/GraphQL SDL/Protobuf, Pact/Specmatic, Spec Kit/Kiro/Tessl, Simulink/SCADE) maps the landscape without comparing tools on a shared task.

## Weaknesses and blind spots
- Bottleneck relocation, not removal: "when AI generates code faster than humans type, the bottleneck shifts to specification quality", yet spec-writing skill and review cost get little treatment.
- False confidence is named but under-weighted: passing tests prove code matches spec, not that the spec is right; fast fluent generation raises wrong-spec risk.
- Cost evidence is missing: upfront spec effort, dual maintenance in spec-anchored mode, and "drowning in generated plans, task lists, and intermediate documents" carry no time, token, or toil estimates.
- Over-specification test ("if your spec reads like code, you've gone too far") and "minimum rigor that removes ambiguity" lack operational rules for data, ML, and event-driven behavior.
- Schemas, eventual consistency, retries, idempotency, freshness, and data-quality invariants — central to data platforms — are absent from the examples.
- Human factors are thin: spec-as-bureaucracy (gaming the forms), reviewer fatigue, spec-owner turnover, and contract-conflict resolution get gestures, not mechanisms.
- Non-determinism is acknowledged, incompletely answered: planning splits and checklists reduce variance, but agents can still satisfy the letter of a spec while missing intent on UX, performance, and security.
- Regulated-domain story (automotive/aerospace, catastrophic errors, formal verification) does not transfer cleanly to general SaaS where model-level simulation cost is unjustified.
- Evaluation gap: no head-to-head of Spec Kit vs. Kiro vs. Tessl, no failure analysis under spec-anchored drift, no treatment of legacy specs that ossify bugs.
- Missing adversary: versioning, ownership, and deprecation of contracts when consumers veto a change or the spec owner leaves.

## Applicability
- Default to spec-anchored for long-lived production systems with AI assistants, multiple maintainers, or integration-heavy surfaces; spec-first for spikes and greenfield features.
- Reserve spec-as-source for certified or contract-gated generation (OpenAPI stubs, Simulink/SCADE); otherwise pilot it narrowly until trust is earned.
- Keep it light for throwaway prototypes, solo short-lived scripts, exploratory coding where premature spec constrains learning, and simple CRUD with obvious requirements.
- **Relevance to my work**
  - AI/ML engineering: write behavior-focused specs with Given/When/Then plus input-output and edge/error tables; treat eval harnesses and contract tests as the enforced spec so prompt or model swaps cannot silently shift semantics.
  - Agentic systems: adopt the Specify → Plan → Implement → Validate split with small reviewable tasks; give each agent a bounded spec-plus-plan slice (schema, auth, persistence, non-functional limits) to cut non-determinism and enable parallel work with explicit orchestration.
  - Elisity data platform: apply spec-anchored API/event contracts (OpenAPI/AsyncAPI/Protobuf) with consumer review, generated mocks, and CI verification that fails the build on drift; mirror the 75%-pattern by moving integration disputes to spec review, and gate merges on contract conformance plus freshness and quality checks without pseudo-code over-specification.

## What this changes
- Changes the review object: review spec and plan before code, with explicit triage — fix code if the spec is valid, revise the spec with agreement if the spec was wrong.
- Changes parallelization: agree executable contracts first, build concurrently against mocks, and let CI be the drift alarm instead of integration week.
- Changes tooling defaults: BDD scenarios, OpenAPI plus Pact/Specmatic checks, and staged AI workflows (/specify → /plan → /tasks → implement) become the normal AI-assisted path, not optional ceremony.
- Does not change the hard part: eliciting behavior, naming edge cases, and maintaining the spec when reality shifts remain human judgment; generation speed raises the premium on that judgment.

## Verdict
- Useful practitioner synthesis with honest caveats (Golden Rule, five pitfalls, overkill cases), but evidentiary weight is low: one retrospective API case, two illustrative cases, and thinly reported agent studies.
- Adopt the discipline, not the full apparatus: spec-anchored by default, executable contracts in CI, staged agent workflows — and bound spec-as-source to pilots where generation is trusted.
- **trial**
