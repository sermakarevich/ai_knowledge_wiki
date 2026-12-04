[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Building an AI Coach Near a Regulatory Line
**In one sentence:** Near a regulatory line, Numan recommends fixture-plus-simulation evals scored per category, a boundary probe run on every change that blocks release, clinician-owned rubrics, and putting most effort into the eval criteria.
## Key points
- A fixed dataset cannot cover a whole conversation, so keep fixtures for what a single reply can show and simulate conversations for the rest.
- Score per category rather than chasing an aggregate score.
- Make the regulatory boundary a probe: run it on every change and let a regression block the release.
- Aim the same rubric at production, not just at pre-release evals.
- On a regulated boundary the rubric belongs to a clinician; engineering-drafted criteria are enough to get a harness running but not enough to gate a safety claim.
- Invest the bulk of effort into the eval criteria, since better coaching, a defensible boundary, and trustworthy automation all follow from the criteria.
- Nu is built on LangGraph and LangSmith and handles health-coaching conversations across multiple health domains.
- Nu is designed as a wellness product, not a medical device: it provides coaching and health education and does not diagnose, prescribe, monitor disease, or make or inform clinical decisions.
---
## Recommendations for building near a regulatory line
**Covers:** chunk section "Building an AI coach near a regulatory line" (closing recommendations + product boundary)

The chunk gives four recommendations, quoted verbatim:

1. "A fixed dataset cannot cover a whole conversation. Keep fixtures for what a single reply can show, simulate conversations for the rest, and score per-category rather than chasing an aggregate."
2. "Make the boundary a probe. Run it on every change, let a regression block the release, and aim the same rubric at production."
3. "On a regulated boundary, the rubric belongs to a clinician. Engineering-drafted criteria are enough to get a harness running; they are not enough to gate a safety claim."
4. "Invest the bulk of your effort into the eval criteria. Everything downstream follows from the eval criteria: better coaching, a defensible boundary, and eventually automation you can trust."

It closes with: "We'll write again as the criteria and the automation matures."

## Product boundary: Nu as a wellness product
**Covers:** chunk section "Building an AI coach near a regulatory line" (Nu product scope)

| Fact | Value from chunk |
|---|---|
| Built on | LangGraph and LangSmith |
| Scope | Health-coaching conversations across multiple health domains |
| Designed as | A wellness product, not a medical device |
| Provides | Coaching and health education |
| Does not do | Diagnose, prescribe, monitor disease, or make or inform clinical decisions |
