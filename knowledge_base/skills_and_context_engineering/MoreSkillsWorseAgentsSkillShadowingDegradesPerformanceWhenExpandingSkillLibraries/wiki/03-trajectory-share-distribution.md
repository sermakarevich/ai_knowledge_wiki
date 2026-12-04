> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Trajectory-Share Distribution Across the Four Invocation Patterns
**In one sentence:** As the skill library grows from oracle-only to 202 skills, the oracle-only trajectory share falls from 88.0% to 52.6% while the no-skill-invoked share rises from 12.0% to 38.5%, which the authors read as skill shadowing being the primary bottleneck.
## Key points
- Table 2 refines Definition 8's partition into four invocation patterns: oracle only, mixed – oracle invoked, mixed – oracle not invoked, and no skill invoked.
- At S = S⋆ (n = 552), trajectories are 88.0% oracle only, 0.0% mixed – oracle invoked, 0.0% mixed – oracle not invoked, and 12.0% no skill invoked.
- At |S| = 52 (n = 542), the shares shift to 80.3% oracle only, 0.9% mixed – oracle invoked, 2.8% mixed – oracle not invoked, and 16.1% no skill invoked.
- At |S| = 102 (n = 988), the shares are 64.4% oracle only, 1.4% mixed – oracle invoked, 5.9% mixed – oracle not invoked, and 28.3% no skill invoked.
- At |S| = 202 (n = 494), the shares are 52.6% oracle only, 1.6% mixed – oracle invoked, 7.3% mixed – oracle not invoked, and 38.5% no skill invoked.
- The Discussion states skill shadowing is the primary bottleneck when scaling a skill library: "once semantically similar skills compete for selection, accuracy degrades regardless of the underlying model."
- Proposed next steps are retrieval-based pre-filtering, description disambiguation, learned routing, or other techniques attacking the shadowing bottleneck directly.
- The study's scope is 202 skills on two models from a single provider with modest context overhead, so whether patterns and mitigations hold at an order-of-magnitude larger scale or across diverse architectures remains an open question.
---
## Table 2: trajectory-share distribution
**Covers:** Table 2: trajectory-share distribution results.

Table 2 is described as "Trajectory-share distribution across the four invocation patterns (refinement of Definition 8's partition; see Appendix B.3 for details)."

| Library size | oracle only | mixed – oracle invoked | mixed – oracle not invoked | no skill invoked | n |
|---|---|---|---|---|---|
| S = S⋆ | 88.0% | 0.0% | 0.0% | 12.0% | 552 |
| \|S\| = 52 | 80.3% | 0.9% | 2.8% | 16.1% | 542 |
| \|S\| = 102 | 64.4% | 1.4% | 5.9% | 28.3% | 988 |
| \|S\| = 202 | 52.6% | 1.6% | 7.3% | 38.5% | 494 |

## Discussion: skill shadowing as the bottleneck
**Covers:** Table 2: trajectory-share distribution results.

Verbatim claim:

> "Our results point to skill shadowing as the primary bottleneck when scaling a skill library: once semantically similar skills compete for selection, accuracy degrades regardless of the underlying model."

The chunk lists as a natural next step attacking this bottleneck directly through "retrieval-based pre-filtering [Gan and Sun, 2025, Wang et al., 2025], description disambiguation [Gao et al., 2026], learned routing [Jia and Li, 2026], or other techniques."

Scope caveat verbatim in substance: "our study covers 202 skills on two models from a single provider, a scale at which context overhead remains modest" and "Whether these patterns—and the mitigations above—hold as libraries grow by an order of magnitude or span diverse architectures remains an open question."
