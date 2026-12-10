[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Level 3: Spec-as-Source
**In one sentence:** Spec-as-source treats the spec as the primary maintained artifact that engineers edit while machines generate code, achieving near-zero drift by construction at the cost of high organizational friction and debugging complexity, and it only works when specs are generation-grade and adopted incrementally after Level 2 enforcement is in place.
## Key points
- Spec-as-source means engineers edit specs and machines produce code: any behavior change requires changing the spec and regenerating, with manual edits to generated code prohibited or confined to extension points.
- Generation pipelines mark their output explicitly — the pattern documented in a martinfowler.com analysis of Tessl uses `// GENERATED FROM SPEC - DO NOT EDIT`.
- Uber's design system applies spec-as-source across seven implementation stacks (UIKit, SwiftUI, Android XML, Android Compose, Web React, Go, and SDUI), using a Figma link as the spec input that an agent translates into technical specifications per stack.
- Netflix UDA treats the domain model as the spec, with GraphQL schemas, Iceberg tables, and Data Mesh sources as generated projections.
- The core tradeoff is near-zero drift risk by construction versus high organizational friction and high debugging complexity because generated code is harder to trace.
- The three rigor levels form a progression: teams attempting Level 3 without first establishing Level 2's CI gates and contract tests end up with specs that are aspirational documents rather than enforced contracts.
- The practical adoption path runs one critical service through the levels in sequence — machine-readable spec, Spectral or oasdiff lint gate in report-only mode, promotion to blocking after one to two sprints, contract tests, then the rebuild test — before scaling.
- Generation-grade specs go beyond endpoints and schemas by encoding business rules with enforcement levels, architectural decisions with rationale, security constraints with CWE mappings, and generation provenance metadata.
---
## Level 3: Spec-as-Source
**Covers:** Level 3: Spec-as-Source

Spec-as-source development treats the spec as the primary artifact to be maintained. Engineers edit specs; machines produce code. Any change to behavior means changing the spec and regenerating.

How it works:

- Code generation pipelines produce implementation artifacts from the spec.
- Manual edits to generated code are prohibited or confined to extension points.
- A martinfowler.com analysis documents this pattern with Tessl, which marks generated code with `// GENERATED FROM SPEC - DO NOT EDIT`.

Named examples from the chunk:

- **Uber design system:** spec-as-source across seven implementation stacks — UIKit, SwiftUI, Android XML, Android Compose, Web React, Go, and SDUI. A Figma link serves as the spec input, and an agent translates the design into technical specifications for each stack.
- **Netflix UDA:** treats the domain model as the spec; GraphQL schemas, Iceberg tables, and Data Mesh sources are generated projections.

Core tradeoff: "near-zero drift risk by construction, but introduces high organizational friction and high debugging complexity because generated code is harder to trace."

## How the Three Rigor Levels Compare
**Covers:** How the Three Rigor Levels Compare

The three levels trade drift risk against organizational friction, and the right entry point depends on which failure mode costs the team more.

| Dimension | Spec-First | Spec-Anchored | Spec-as-Source |
|---|---|---|---|
| Primary function | Alignment and parallelism | Enforced shared contract | Primary maintained artifact |
| Spec ownership | Provider team | Shared/central repo | Spec team or tooling |
| Enforcement | Social/manual | Automated CI gates | Generation or continuous validation |
| Drift risk | High | Low | Near-zero |
| Organizational friction | Low | Medium | High |
| Debugging complexity | Low | Medium | High |
| Tooling maturity (2025–2026) | High | High | Low to medium |
| Named examples | Stripe | Netflix (GraphQL Federation) | Netflix (UDA), Uber (design system) |

Progression warning, verbatim in substance: "Teams that attempt Level 3 without first establishing Level 2's CI gates and contract tests find that their specs become aspirational documents rather than enforced contracts."

## The Adoption Sequence
**Covers:** The Adoption Sequence

A practical adoption path moves one service through the levels in sequence:

1. Pick one critical service (authentication, payments, core API).
2. Write a machine-readable spec covering its behavioral contracts.
3. Add a CI lint gate using Spectral or oasdiff in report-only mode.
4. Promote to the blocking gate after observing violations for one to two sprints. Promote when the violations the lint gate catches are consistently real gaps rather than false positives from teams still iterating on the spec.
5. Add contract tests to validate consumer-provider compatibility.
6. Test the rebuild: delete generated code, regenerate from spec, confirm tests pass.
7. Scale to other services once the workflow proves reliable.

## What Generation-Grade Specs Actually Contain
**Covers:** What Generation-Grade Specs Actually Contain

A spec that passes the rebuild test contains more than endpoints and request schemas. Generation-grade specs encode:

- business rules with enforcement levels,
- architectural decisions with rationale,
- security constraints with CWE mappings,
- generation provenance metadata.

Verbatim quote from the spec-as-source research cited in the chunk:

> "encodes constraints that the implementation must respect... Without this context, even a perfect functional spec may yield code that contradicts organizational standards or architectural decisions."

## Documentation-Grade vs. Generation-Grade
**Covers:** Documentation-Grade vs. Generation-Grade

The two grades differ on every dimension an agent depends on during regeneration.

| Dimension | Documentation-Grade | Generation-Grade |
|---|---|---|
| Business rules | In prose comments or an external wiki | Inline, machine-readable, with enforcement levels |
| Rationale | Absent or in a separate ADR document | Co-located with the rule, linked by ID |
| Constraints | Described in the description fields | Encoded as executable expressions (CEL, regex, enum) |
| Generation metadata | None | Model version, timestamp, rebuild trigger |
| Error semantics | HTTP status codes only | Reason codes, retry semantics, business-rule references |
| Security constraints | Implicit in implementation | Explicit, with CWE mappings and enforcement levels |

## Example: OpenAPI with Generation-Grade Extensions
**Covers:** Example: OpenAPI with Generation-Grade Extensions

The OpenAPI spec supports specification extensions via the `x-` prefix. Generation-grade specs use these extensions to carry business logic, decisions, and provenance:

```yaml
paths:
  /orders/{id}/cancel:
    post:
      summary: Cancel an order
      x-business-rules:
        - id: BR-042
          rule: "Orders may only be cancelled within 30 minutes of placement"
          rationale: "Fulfillment SLA requires warehouse pick within 45 minutes"
          enforcement: MUST
        - id: BR-043
          rule: "Orders in SHIPPED status cannot be cancelled"
          rationale: "Carrier handoff is irreversible; use /returns"
          enforcement: MUST
      x-architectural-decisions:
        - adr-ref: "ADR-017"
          decision: "Cancellation is idempotent; repeated calls return 200"
          rationale: "Retry safety for mobile clients on unreliable networks"
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: string
            format: uuid
          x-validation-note: "Must be caller's own order; returns 403 not 404"
      responses:
        '409':
          description: Order cannot be cancelled
          x-business-rule-ref: "BR-042, BR-043"
```

Why each extension matters, per the chunk:

- The `x-business-rules` entries carry both the rule and the rationale inline.
- The `x-architectural-decisions` entry links to a specific ADR (`ADR-017`) with its reasoning.
- The `x-validation-note` on the path parameter encodes a security constraint (403 vs. 404 to prevent enumeration) that documentation-grade specs leave entirely implicit.

## The Constitution Pattern
**Covers:** The Constitution Pattern

Constitutional spec-driven development research introduces a separate constraint layer: a versioned document encoding non-negotiable security requirements with CWE vulnerability mappings. The constitution's constraints and feature-specific logic govern each feature spec.

```yaml
# constitution.yaml
version: "2.0.1"
principles:
  - id: SEC-001
    enforcement: MUST
    cwe-mapping: CWE-285
    rule: "All API endpoints require authentication and appropriate authorization checks"
    rationale: "No anonymous access to business data"
  - id: DATA-001
    enforcement: MUST
    rule: "All state mutations emit an audit event"
    rationale: "Supports logging, monitoring, and auditability objectives relevant to SOC 2 Type II"
```

Per the chunk: "This separation enforces security and compliance constraints structurally; individual feature specs no longer carry the burden of remembering to include them."

## Run the Rebuild Test on Your Most Critical Service This Week
**Covers:** Run the Rebuild Test on Your Most Critical Service This Week

Per the chunk:

- The gap between "we have documentation" and "we have a rebuildable spec" is the gap between intent and execution.
- Every implicit decision not captured in the spec is one that the next AI agent session will make differently.
- The right starting point is the one service where an implicit decision has already caused a production incident or confusing agent output.
- The first spec element to write is the decision rationale for the behavior that is hardest to explain to a fresh agent.
- Verbatim example of such an entry: "cancellation returns 200 on duplicate requests because retry safety matters more than strict idempotency semantics" — described as "the difference between a spec that describes what the code does and one that explains why."
- Closing instruction: "Run the rebuild test. The failures are the roadmap."
