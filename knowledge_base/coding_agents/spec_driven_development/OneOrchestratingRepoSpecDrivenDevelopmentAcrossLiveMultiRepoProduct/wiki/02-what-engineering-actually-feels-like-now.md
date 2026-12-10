> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# What Engineering Actually Feels Like Now
**In one sentence:** After adopting the orchestrating repo with AWOS, onboarding fell to day one, cross-repo shipping fell to under a minute of confirmation, and single engineers could own end-to-end work — provided the team is multi-repo, shares an AI assistant setup, and has stable service boundaries.
## Key points
- Onboarding went from one or two weeks to day one: a new engineer clones the orchestrating repo, runs one setup script, and ends day one with the whole product cloned, running locally, and open in one IDE window.
- Shipping a cross-repo feature went from about 30 minutes of typing to under a minute of confirmation, executed as one commit command producing four merge requests plus one ticket update.
- Documenting the architecture of the live product went from "we never get to it" to one afternoon, because AWOS connects spec, implementation, and verification so documentation is the workflow.
- Engineers became full-stack owners: one engineer takes a feature end-to-end (spec through backend, frontend, mobile, and infrastructure) instead of slicing by specialty and stalling at handoffs.
- The team calls this Ж-shaped (Cyrillic zhe) / Ж-engineering: a vertical spine of architectural judgment with arms reaching across backend, frontend, mobile, and infrastructure, where the spec defines what to build and the assistant supplies the conventions specialists encoded into the shared setup.
- The assistant got safer by operating against structured shared context: it reasons about a change with the same cross-service picture the engineer has, shrinking the surface area for plausible-but-wrong suggestions instead of guessing at unseen parts.
- The pattern is not recommended for a single service (or service plus one frontend), a team without a shared day-to-day AI assistant story, a team mid-platform-reorg with unstable service maps, or strict per-repo access controls that a clone-everything workspace would defeat.
---
## What Engineering Actually Feels Like Now
**Covers:** reported outcomes — onboarding, shipping, documentation, ownership, safer assistance

| Outcome | Before | After | Mechanism |
| --- | --- | --- | --- |
| Onboarding | one or two weeks, described as a scavenger hunt | day one | Clone the orchestrating repo, run one setup script; whole product cloned, running locally, open in one IDE window; assistant answers follow-ups against the same material |
| Shipping a cross-repo feature | about 30 minutes of typing | under a minute of confirmation | One commit command, four merge requests, one ticket update |
| Documenting architecture of a live product | "we never get to it" | one afternoon | AWOS connects spec, implementation, and verification, so "the documentation is the workflow" |

> "Engineers became full-stack owners. We used to slice features by specialty and stall at handoffs. Now a single engineer takes a feature end-to-end (spec through backend, frontend, mobile, and infrastructure) as one piece of work."

> "We call this kind of engineer Ж-shaped (the Cyrillic zhe), and the way the team works now, Ж-engineering. The letter itself is the diagram: a vertical spine of architectural judgment, with arms reaching out across backend, frontend, mobile, and infrastructure."

Key qualification, verbatim: "No engineer holds every convention in memory; the assistant does, and helps the engineer pivot between stacks while keeping the architectural picture intact."

Two-sided dependency, verbatim: "Without spec-driven development the assistant would be improvising. Without the shared assistant setup, the engineer would be. Together, both gaps close."

On refactoring safety: "the spec is the feature's documented intent, so re-running Verify flags a refactor that breaks it. That safety is only as strong as the acceptance criteria, but it beats refactoring against intent that lives nowhere."

## When This Isn't the Right Pattern
**Covers:** cases where the orchestrating repo overhead is not worth carrying

> "The orchestrating repo is overhead, and the overhead has to be worth carrying."

| Do not use when | Reason given |
| --- | --- |
| A single service, or a service plus one frontend | There isn't enough cross-cutting context to justify the layer; per-repo AWOS is enough |
| A team without a shared AI assistant story | The biggest payoff is collapsing assistant configuration into one place; without an assistant the team actually uses day to day, you pay setup cost for a benefit you won't collect |
| A team in the middle of a platform reorg | Wait until the service map is stable; standing up a shared layer on top of a moving service boundary mostly creates churn in the shared layer |
| Strict per-repo access controls | If different engineers are intentionally walled off from different services, a workspace that clones all of them defeats the access model |

> "If none of those describe you, the pattern earns its keep."

## Why This Matters Beyond Greenfield
**Covers:** brownfield adoption claim and recommended stack

> "Spec-driven development is usually pitched as greenfield: spec first, then architecture, then code. It works just as well brownfield."

Adoption path stated: adopted AWOS one repository at a time on a live system with users in production, then added the shared context layer when per-repo use started to limit them; ran the foundational commands against the system as it was, ran the per-feature pipeline on the next batch of real work, and "rewrote nothing."

Recommended pattern, verbatim: "If you ship a microservice product, the pattern is: one orchestrating repository, a well-configured AI assistant, AWOS as the spec-driven backbone."

Closing claim: "It is one of the cleanest ways we have found to make A-to-Z agentic delivery work on the messy, real, already-running systems most of us maintain."
