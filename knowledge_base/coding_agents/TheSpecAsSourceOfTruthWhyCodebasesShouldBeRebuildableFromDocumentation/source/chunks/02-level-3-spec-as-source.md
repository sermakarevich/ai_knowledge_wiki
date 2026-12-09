# Level 3: Spec-as-Source

### Level 3: Spec-as-Source

Spec-as-source development treats the spec as the primary artifact to be maintained. Engineers edit specs; machines produce code. Any change to behavior means changing the spec and regenerating.

How it works: Code generation pipelines produce implementation artifacts from the spec, and manual edits to generated code are prohibited or confined to extension points. A martinfowler.com analysis documents this pattern with Tessl, which marks generated code with // GENERATED FROM SPEC - DO NOT EDIT.

Named example:Uber design system uses spec-as-source across seven implementation stacks: UIKit, SwiftUI, Android XML, Android Compose, Web React, Go, and SDUI. A Figma link serves as the spec input, and an agent translates the design into technical specifications for each stack.

Named example:Netflix UDA treats the domain model as the spec; GraphQL schemas, Iceberg tables, and Data Mesh sources are generated projections.

Core tradeoff: Spec-as-source provides near-zero drift risk by construction, but introduces high organizational friction and high debugging complexity because generated code is harder to trace.





### How the Three Rigor Levels Compare

The three levels trade drift risk against organizational friction, and the right entry point depends on which failure mode costs the team more.

Open source

augmentcode/augment.vim★607

Star on GitHub

DimensionSpec-FirstSpec-AnchoredSpec-as-Source

Primary functionAlignment and parallelismEnforced shared contractPrimary maintained artifact

Spec ownershipProvider teamShared/central repoSpec team or tooling

EnforcementSocial/manualAutomated CI gatesGeneration or continuous validation

Drift riskHighLowNear-zero

Organizational frictionLowMediumHigh

Debugging complexityLowMediumHigh

Tooling maturity (2025–2026)HighHighLow to medium

Named examplesStripeNetflix (GraphQL Federation)Netflix (UDA), Uber (design system)

The rigor levels form a progression. Teams that attempt Level 3 without first establishing Level 2's CI gates and contract tests find that their specs become aspirational documents rather than enforced contracts.





### The Adoption Sequence

A practical adoption path moves one service through the levels in sequence:

Pick one critical service (authentication, payments, core API)

Write a machine-readable spec covering its behavioral contracts

Add a CI lint gate using Spectral or oasdiff in report-only mode

Promote to the blocking gate after observing violations for one to two sprints. Promote when the violations the lint gate catches are consistently real gaps rather than false positives from teams still iterating on the spec.

Add contract tests to validate consumer-provider compatibility

Test the rebuild: delete generated code, regenerate from spec, confirm tests pass

Scale to other services once the workflow proves reliable





## What Generation-Grade Specs Actually Contain

A spec that passes the rebuild test contains more than endpoints and request schemas. Generation-grade specs encode business rules with enforcement levels, architectural decisions with rationale, security constraints with CWE mappings, and generation provenance metadata.

The spec-as-source research captures the distinction: the planning phase "encodes constraints that the implementation must respect... Without this context, even a perfect functional spec may yield code that contradicts organizational standards or architectural decisions."





### Documentation-Grade vs. Generation-Grade

The two grades differ on every dimension an agent depends on during regeneration.

DimensionDocumentation-GradeGeneration-Grade

Business rulesIn prose comments or an external wikiInline, machine-readable, with enforcement levels

RationaleAbsent or in a separate ADR documentCo-located with the rule, linked by ID

ConstraintsDescribed in the description fieldsEncoded as executable expressions (CEL, regex, enum)

Generation metadataNoneModel version, timestamp, rebuild trigger

Error semanticsHTTP status codes onlyReason codes, retry semantics, business-rule references

Security constraintsImplicit in implementationExplicit, with CWE mappings and enforcement levels





### Example: OpenAPI with Generation-Grade Extensions

The OpenAPI spec supports specification extensions via the x- prefix. Generation-grade specs use these extensions to carry business logic, decisions, and provenance:

yaml

paths:

  /orders/{id}/cancel:

post:

summary: Cancel an order

x-business-rules:

-id: BR-042

rule:"Orders may only be cancelled within 30 minutes of placement"

rationale:"Fulfillment SLA requires warehouse pick within 45 minutes"

enforcement: MUST

-id: BR-043

rule:"Orders in SHIPPED status cannot be cancelled"

rationale:"Carrier handoff is irreversible; use /returns"

enforcement: MUST

x-architectural-decisions:

-adr-ref:"ADR-017"

decision:"Cancellation is idempotent; repeated calls return 200"

rationale:"Retry safety for mobile clients on unreliable networks"

parameters:

-name: id

in: path

required:true

schema:

type: string

format: uuid

x-validation-note:"Must be caller's own order; returns 403 not 404"

responses:

'409':

description: Order cannot be cancelled

x-business-rule-ref:"BR-042, BR-043"

The x-business-rules entries carry both the rule and the rationale inline. The x-architectural-decisions entry links to a specific ADR with its reasoning. The x-validation-note on the path parameter encodes a security constraint (403 vs. 404 to prevent enumeration) that documentation-grade specs leave entirely implicit.





### The Constitution Pattern

Constitutional spec-driven development research introduces a separate constraint layer: a versioned document encoding non-negotiable security requirements with CWE vulnerability mappings. The constitution's constraints and feature-specific logic govern each feature spec.

yaml





# constitution.yaml

version:"2.0.1"

principles:

-id: SEC-001

enforcement: MUST

cwe-mapping: CWE-285

rule:"All API endpoints require authentication and appropriate authorization checks"

rationale:"No anonymous access to business data"

-id: DATA-001

enforcement: MUST

rule:"All state mutations emit an audit event"

rationale:"Supports logging, monitoring, and auditability objectives relevant to SOC 2 Type II"

This separation enforces security and compliance constraints structurally; individual feature specs no longer carry the burden of remembering to include them.





## Run the Rebuild Test on Your Most Critical Service This Week

The gap between "we have documentation" and "we have a rebuildable spec" is the gap between intent and execution. Every implicit decision not captured in the spec is one that the next AI agent session will make differently.

The right starting point is the one service where an implicit decision has already caused a production incident or confusing agent output. The first spec element to write is the decision rationale for the behavior that is hardest to explain to a fresh agent. That single entry, "cancellation returns 200 on duplicate requests because retry safety matters more than strict idempotency semantics", is the difference between a spec that describes what the code does and one that explains why. Run the rebuild test. The failures are the roadmap.





## Related

6 Best Spec-Driven Development Tools for AI Coding in 2026

8 Best AI Tools for Spec-Driven Development

5 Best AI Spec Review Tools for Development Teams (2026)

6 Best Kiro Alternatives for Spec-Driven Development

Best AI Agent Evaluation Tools for Production Teams (2026)





### Written by

#### Ani Galstian

Ani writes about enterprise-scale AI coding tool evaluation, agentic development security, and the operational patterns that make AI agents reliable in production. His guides cover topics like AGENTS.md context files, spec-as-source-of-truth workflows, and how engineering teams should assess AI coding tools across dimensions like auditability and security compliance





## Related reading

OpenCode vs Intent (2026): Open-Source CLI Agent vs Spec-Driven Workspace

Spec-Driven Development for Brownfield Enterprise Codebases

Agentic Swarm vs. Spec-Driven Coding: Why AI Coding Agents Fail on Enterprise Codebases

Get Started





## Give your codebase the agents it deserves

Try Cosmos to get started. Works with codebases of any size, from side projects to enterprise monorepos.

Try CosmosContact Sales
