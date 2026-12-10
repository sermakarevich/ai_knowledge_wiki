> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Spec-Driven Development:From Code to Contract in the Age of AI Coding Assistants

## Claims vs. evidence

The paper's load-bearing claim is causal: precise, testable, machine-checkable specs improve AI-generated code quality.
The mechanism is memorable — models are "excellent at pattern completion but poor at mind reading" — so vague prompts force hidden assumptions.
The photo-sharing contrast makes this legible: "Add photo sharing to my app" versus JPEG/PNG, 10MB limit, S3 user-ID-prefixed keys, uploader-only delete, 1024px resize.
That example is an illustrative vignette, not an experiment.
It shows that ambiguity invites guessing; it does not quantify how often specs eliminate versus relocate those assumptions.
A sharper spec can still leave auth edge cases, failure modes, migration behavior, and operability unstated.

The strongest quantitative claim is that human-refined specs cut LLM code errors by up to 50% in controlled studies [5], [6].
The wiki material itself hedges this evidence as "nascent."
No sample sizes, tasks, models, baselines, or error definitions are reproduced in the excerpts.
The number should therefore be read as directional rather than portable across domains and assistants.
It also leaves open whether gains come from spec content, reviewer skill, task decomposition, or simply more human effort.

The API-first case study reports dramatically fewer integration failures and about 75% lower cycle time for API changes after OpenAPI plus Specmatic adoption.
The causal story is plausible: mock servers enable frontend/backend parallelism, CI fails builds on contract deviation, and disagreements move from integration to spec review.
But these are retrospective team reports, not controlled comparisons.
Confounders such as team maturity, parallelization itself, clearer ownership, and observation effects are not isolated.
The BDD enterprise case — Gherkin scenarios as shared definition of done — and the Simulink/ISO 26262 automotive case — simulation before code, certified generation, never hand-edit generated C — are likewise existence proofs.
They establish that spec-anchored and spec-as-source regimes can work in their home domains.
They do not establish generality, cost-effectiveness, or superiority to well-run alternatives.
Provenance is also thin: the excerpts expose no author block, affiliation, venue, or methods beyond the arXiv identifier.

## Genuinely new vs. repackaged

Most of the machinery is repackaged, and the paper is unusually honest about it.
It quotes Bryan Finster: "SDD is not a revolution... it's just BDD with branding."
TDD becomes SDD at unit level; BDD/Gherkin/Cucumber is named the direct ancestor.
DDD ubiquitous language supplies the vocabulary layer, while Agile stories plus Definition of Done supply the process host.
OpenAPI, GraphQL SDL, AsyncAPI, protobuf/gRPC, Pact/Specmatic, and Simulink/SCADE are prior executable-spec infrastructure under a new umbrella.
API-first and model-based generation were already spec-as-source before this paper renamed them.

What is genuinely additive is the synthesis for the LLM-agent era.
First, the three-grade authority spectrum — spec-first, spec-anchored, spec-as-source — turns a vague injunction to "write better requirements" into an explicit trade-off.
The spectrum distinguishes discardable guides, CI-enforced living contracts, and sole human-edited artifacts, with rising discipline and tooling cost.
Second, the specify-plan-implement-validate chain with human gates adds a plan phase that the functional spec alone cannot supply.
Architecture, component boundaries, data models, interfaces, tech choices, and non-functionals such as "use PostgreSQL" or "all endpoints require auth" prevent organizationally invalid yet functionally plausible code.
Third, the "specs as super-prompts" framing reinterprets specs as agent orchestration and concurrency control.
Modular, context-window-sized partitions enable parallel agents; self-spec draft-then-refine loops separate planning from execution; property-based and formal checks bound non-determinism.
That agent-aware packaging, plus the survey of Spec Kit, Kiro, and Tessl workflows, is the paper's real contribution.

## Weaknesses and blind spots

The paper names five pitfalls — over-specification into pseudo-code, spec rot, bureaucratic gaming, cargo-cult AI workflow complexity, and false confidence in faithfully wrong code — but understates their frequency.
The authority rule "wrong spec gets revised, wrong code gets fixed" is clean in principle and expensive in practice.
It presumes fast, available stakeholders and cheap spec review, even as the paper predicts spec quality and review bandwidth become the new bottleneck once generation is faster than typing.
There is no cost model for writing, partitioning, reviewing, versioning, and maintaining specs.
Granularity guidance stops at "minimum needed to remove ambiguity" and "cover essential cases without over-specifying."

Brownfield guidance — extract specs from legacy behavior before modernization — is asserted more than demonstrated.
It elides the hardest step: distinguishing required behavior from accidental behavior without oracle tests or authoritative owners.
Non-determinism is acknowledged but only partially answered: property-based testing checks invariants, yet invariant discovery remains manual, and ISO 26262-style verification does not transfer to typical web, data, or ML systems.
Security, privacy, data quality, evaluation methodology, latency, and cost constraints receive only generic non-functional treatment.
The evidence base is practitioner synthesis plus vendor-adjacent tooling rather than independent replication.
Readers should therefore discount enthusiasm for general-purpose spec-as-source generation until trusted generation matures beyond stubs and Simulink.

## Applicability

Use spec-anchored SDD where the decision framework says it pays: AI-assisted implementation, complex or contested requirements, multiple maintainers, integration-heavy surfaces, regulated traceability, and legacy modernization with behavior-preservation risk.
Prefer lightweight spec-first for prototypes, first-draft agent builds, and short-lived solo work where maintenance cost dominates.
Avoid SDD ceremony for throwaway spikes, exploratory coding where premature specification destroys learning, and simple CRUD with obvious requirements.
The operating principle is to match rigor to need rather than to adopt one level everywhere.

**Relevance to my work**
- AI/ML engineering: adopt Gherkin-style acceptance scenarios plus contract tests for model-adjacent services.
- This covers dataset schemas, feature contracts, evaluation thresholds, and prompt/tool interfaces.
- The goal is to catch "faithfully wrong" behavior in spec review and regression gates rather than downstream metric drift.
- Agentic systems: apply specify-plan-implement-validate literally, with human-reviewed specs and plans as super-prompts.
- Partition work at the spec level for parallel agents, require explicit sign-off on self-spec drafts, and add property/invariant checks to bound non-deterministic tool use and multi-agent interference.
- Elisity data platform: enforce OpenAPI/AsyncAPI plus Specmatic/Pact-style CI gates on ingestion, identity, policy, and event interfaces.
- Keep versioned data contracts and edge/error cases in the spec so frontend, backend, pipeline, and consumer teams build in parallel.
- This moves integration failures to spec review instead of reverse-engineering intent from code.

## What this changes

If taken seriously, SDD moves the scarce skill from code production to intent engineering.
The premium shifts to eliciting behavior, separating what from how, writing verifiable acceptance criteria, and reviewing specs with the rigor formerly reserved for code.
For agent-heavy teams the change is procedural: no implementation without a reviewed spec-plus-plan, small reviewable tasks, CI-enforced alignment, and regeneration rather than patching where spec-as-source applies.
It is also architectural: interfaces become the unit of parallelism, and contract design determines how safely agents can work concurrently.
Developer roles shift toward spec authorship, AI orchestration, output review, and legacy-behavior encoding.
The closing question shift from "what code should I write?" to "what specification should I provide?" is the right slogan.
Its corollary must be budgeted explicitly: specification quality, review bandwidth, and contract maintenance now determine throughput more than tokens per minute.

## Verdict

This is a strong practitioner's synthesis with a useful taxonomy and workflow, weakened by anecdotal quantification and an unresolved maintenance-cost problem.
Its core prescription nevertheless survives scrutiny: make specs executable, CI-enforced, and AI-consumable, and match rigor to context.
Spec-anchored practice is justified now for production, multi-maintainer, integration-heavy, or agent-assisted work; general-purpose spec-as-source remains promissory outside stubs and certified embedded generation.
Start with spec-anchored contracts on one integration-heavy surface, measure rework and cycle time, and expand only on evidence — **trial**
