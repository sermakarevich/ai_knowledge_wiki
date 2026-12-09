# What Engineering Actually Feels Like Now

## What Engineering Actually Feels Like Now

A few months in, a few things stood out:

Onboarding: from one or two weeks to day one.

Shipping a cross-repo feature: from about 30 minutes of typing to under a minute of confirmation.

Documenting the architecture of a live product: from “we never get to it” to one afternoon.

Onboarding stopped being a scavenger hunt. A new engineer clones the orchestrating repo, runs one setup script, and ends day one with the whole product cloned, running locally, and open in one IDE window, close enough to make a first small change. The assistant answers follow-up questions against the same material.

Engineers became full-stack owners. We used to slice features by specialty and stall at handoffs. Now a single engineer takes a feature end-to-end (spec through backend, frontend, mobile, and infrastructure) as one piece of work.

Press enter or click to view image in full size

Siloed handoffs vs. one end-to-end engineer paired with an AI assistant.

We call this kind of engineer Ж-shaped (the Cyrillic zhe), and the way the team works now, Ж-engineering. The letter itself is the diagram: a vertical spine of architectural judgment, with arms reaching out across backend, frontend, mobile, and infrastructure. The T-shape, pushed a step further. No engineer holds every convention in memory; the assistant does, and helps the engineer pivot between stacks while keeping the architectural picture intact. The spec defines what to build across stacks; the assistant supplies the conventions the team’s specialists already encoded into the shared setup. Without spec-driven development the assistant would be improvising. Without the shared assistant setup, the engineer would be. Together, both gaps close.

The assistant got safer. Operating against a structured shared context, the surface area for plausible-but-wrong suggestions shrinks. The assistant reasons about a change with the same cross-service picture an engineer has, instead of guessing at the parts it cannot see.

Shipping a cross-repo change stopped being four jobs. One commit command, four merge requests, one ticket update.

Documentation stayed alive. AWOS connects spec, implementation, and verification, so the documentation is the workflow. Refactoring became safer too: the spec is the feature’s documented intent, so re-running Verify flags a refactor that breaks it. That safety is only as strong as the acceptance criteria, but it beats refactoring against intent that lives nowhere.





## When This Isn’t the Right Pattern

The orchestrating repo is overhead, and the overhead has to be worth carrying. A few cases where we would not recommend it:

A single service, or a service plus one frontend. There isn’t enough cross-cutting context to justify the layer. Per-repo AWOS is enough.

A team without a shared AI assistant story. The orchestrating repo’s biggest payoff is collapsing assistant configuration into one place. Without an assistant the team actually uses day to day, you’re paying setup cost for a benefit you won’t collect.

A team in the middle of a platform reorg. Wait until the service map is stable. Standing up a shared layer on top of a moving service boundary mostly creates churn in the shared layer.

Strict per-repo access controls. If different engineers are intentionally walled off from different services, a workspace that clones all of them defeats the access model.

If none of those describe you, the pattern earns its keep.





## Why This Matters Beyond Greenfield

Spec-driven development is usually pitched as greenfield: spec first, then architecture, then code. It works just as well brownfield. We adopted AWOS one repository at a time on a live system with users in production, then added the shared context layer when that started to limit us. We ran the foundational commands against the system as it was, ran the per-feature pipeline on the next batch of real work, and rewrote nothing.

If you ship a microservice product, the pattern is: one orchestrating repository, a well-configured AI assistant, AWOS as the spec-driven backbone. It is one of the cleanest ways we have found to make A-to-Z agentic delivery work on the messy, real, already-running systems most of us maintain.

The framework behind it, AWOS, is open source. The fastest way to feel the difference is to try it on a system you already run. At Provectus, we also have an Agentic SDLC program that explains to teams how to put patterns like this into practice.

Claude Code

Software Development

Agentic Development

Agentic Ai





## Written by Provectus

30 followers

·12 following

Provectus is AI-first Systems Integrator and Solutions Provider with builders at its core.





## Published in Provectus Articles

28 followers

·Last published 6 days ago

Provectus is an AI-solutions provider and AWS Premier Consulting partner. We help businesses leverage cloud, data, and AI to reimagine the way they operate, compete, and deliver customer value. Here we collect articles from Provectus experts on different tech topics.

Help

Status

About

Careers

Press

Blog

Store

Privacy

Rules

Terms

Text to speech
