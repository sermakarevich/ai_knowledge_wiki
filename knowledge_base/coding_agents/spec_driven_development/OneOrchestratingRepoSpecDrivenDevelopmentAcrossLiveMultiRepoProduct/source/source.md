# MediumOne Orchestrating Repo: Spec-Driven Development Across a Live Multi-Repo Product | by Provectus | Provectus Articles | Medium
Source: https://medium.com/provectus-articles/one-orchestrating-repo-spec-driven-development-across-a-live-multi-repo-product-c272c6588777
Kind: article
Fetched: 2026-12-09T12:45:41.451390+00:00
Tool: urllib

MediumOne Orchestrating Repo: Spec-Driven Development Across a Live Multi-Repo Product | by Provectus | Provectus Articles | Medium

Sitemap

Open in app

Sign up

Sign in

Get app

Write

Search

Sign up

Sign in

##

Provectus Articles

·

Provectus is an AI-solutions provider and AWS Premier Consulting partner. We help businesses leverage cloud, data, and AI to reimagine the way they operate, compete, and deliver customer value. Here we collect articles from Provectus experts on different tech topics.

Claude Code

Software Development

Agentic Development

Agentic Ai

# One Orchestrating Repo: Spec-Driven Development Across a Live Multi-Repo Product

Provectus

10 min read

·

Jun 18, 2026

--

Listen

Share

by Oleg Galenia, Tech Lead at Provectus

Press enter or click to view image in full size

Source

Claude Code writes plausible code, fast. Spec-driven development gave that speed discipline: every meaningful change became a reviewable chain of spec, tech plan, tasks, implementation, and verification. “Is this actually done?” stopped being a vibes question.

That was enough at the service-repo level. And because it was, the appetite grew: engineers wanted to own features end-to-end, not slice them into frontend, backend, mobile, and infrastructure tickets just because that was how the code was chunked. The ambition hit a wall fast. A feature lives across all those stacks at once. Our context didn’t. Nobody saw the whole product at once, not the engineer and not the assistant.

We did not outgrow the per-repo setup because it failed. We outgrew it because it worked. The next step was structural: one shared layer above the repositories, where product context, architecture, specs, and Claude Code configuration live together. One place where a person and an AI finally see the same picture.

## How We Got to a Shared Layer

The context an engineer needs to ship a cross-cutting feature was real and complete, just scattered: product intent in tickets, architectural decisions in old Slack threads, service contracts inside the repo that owned them, setup steps spread across READMEs. Engineers had absorbed it over years. The AI assistant never got that option, so every new conversation started by re-explaining the architecture.

A real monorepo was the obvious first idea. We walked away inside an hour: each service had its own CI pipeline, deployment lifecycle, and release cadence, and collapsing them meant rewriting all of that while still shipping. Git submodules came next, but the daily tax (recursive cloning, pinned commit drift, disappearing branches) outweighed the pain we were solving.

What stuck was a layer above the services, the orchestrating repository. One shared place where humans and the assistant see the same picture, while every service keeps its own pipeline and release cadence.

## The Orchestrating Repository: One Place to Stand

The orchestrating repository is its own Git repo, the only thing a developer clones to start. Inside lives the shared context no single service owns: product documentation, architecture notes, configuration for AWOS (our spec-driven framework, covered below), Claude Code configuration, setup scripts, and cross-cutting infrastructure.

The services themselves are not committed. The services/ folder is git-ignored, empty on clone, and populated at setup time.

orchestrating-repo/        ← Separate Git repository

├── .git/

├── CLAUDE.md                          # Shared product and architectural context

├── .awos/                             # AWOS framework (committed)

├── .claude/

│   ├── agents/                        # Specialized agent profiles, one per stack

│   ├── skills/                        # Reusable scaffolding and review skills

│   ├── commands/awos/                 # Custom slash commands and workflows

│   └── hooks/                         # Lightweight automation hooks

├── .mcp.json                          # MCP server connections (DB, browser, GitLab/GitHub)

├── context/

│   ├── product/                       # Business/domain context

│   └── spec/                          # Cross-service specifications

├── scripts/

│   ├── setup.sh                       # Clones every service repo, installs deps, brings the stack up

│   └── refresh.sh                     # Pulls, installs, and migrates across all repos at once

├── .gitignore

└── services/                          # Git-ignored, populated by setup.sh

    ├── backend-microservice-1/        # Independent cloned repo

    ├── backend-microservice-2/        # Independent cloned repo

    ├── frontend-app/                  # Independent cloned repo

    ├── mobile-app/                    # Independent cloned repo

    └── infrastructure/                # Independent cloned repo

The canonical list of service repositories lives in setup.sh as a small array of clone URLs (no credentials; cloning leans on each engineer’s Git access). Adding a service means one line and one reviewable commit.

The payoff: the whole product is visible in one IDE window. Backend, frontend, mobile, and shared context sit side by side. Humans and the assistant see the full picture without extra setup. Each service inside services/ still keeps its own Git history, CI pipeline, and deployment lifecycle. The folder structure is incidental; the point is shared product-level context with operationally independent services.

## Configuring the Assistant as a First-Class Layer

The orchestrating repository also gave us a stable home for the assistant’s own configuration. A modern AI coding assistant reads config files straight from the repository. We use Claude Code (the file names below are its conventions; Cursor, Copilot, and others have equivalents). Until then, per-repo setups drifted and got rewritten on every onboarding. Six categories now live once, at the repo root:

Central project instructions: a root markdown file (like CLAUDE.md) loaded at the start of every conversation.

Specialized agent profiles: per-stack instructions for backend, frontend, mobile, infrastructure, or security.

Reusable skills: short instruction files for repeatable tasks like scaffolding a component or running a review checklist.

MCP server connections: how the assistant talks to local databases, browser automation, and GitLab/GitHub.

Lightweight hooks: assistant-workflow hooks that fire on file edits to auto-lint, track type-checks, or surface entity-change reminders.

Custom slash commands: short verbs that codify a multi-step workflow behind one word.

Together they give the assistant working knowledge of the codebase the moment a conversation starts.

This configuration is itself a team artifact. Each specialist encoded their conventions and review checklists into the right agent profile, skills, and slash commands once: frontend lead for React, backend lead for NestJS, DevOps for Terraform and CI, mobile lead for the app. Every other engineer inherits all of it. When a backend-leaning engineer touches the frontend, the assistant already runs under the frontend lead’s conventions.

## Lifting AWOS from Per-repo to Per-product

AWOS is the open-source spec-driven framework we built at Provectus: a small set of slash commands that walk the assistant through Spec, Tech, Tasks, Implement, Verify, with every step landing in a plain markdown file the next step reads. We had been running it per service. The placement was wrong.

Press enter or click to view image in full size

A per-service AWOS re-fragments the very context an A-to-Z feature has to reason across. A frontend prop change implies an API contract change, which implies a database migration, which implies an infrastructure env var change. That chain has to live in one place. So we moved AWOS up: one shared .awos/ and one context/ tree at the orchestrating-repo level, visible to every teammate, every reviewer, and the assistant.

Press enter or click to view image in full size

Scattered context vs. a shared context layer: one orchestrating repository plus AWOS specs becomes the layer that both humans and AI assistants read from.

AWOS splits into two sets of commands.

## Foundational context (run once)

Product: Who we are building for and what problem we are solving.

Roadmap: The order in which we build.

Architecture: The stack and data shape.

Spec-driven development is not greenfield-only. We ran these commands against a live, mid-life product and captured an architectural baseline that had lived in two senior engineers’ heads. Reviewing and correcting the generated docs took an afternoon. The assistant gained a real starting point overnight.

## The per-feature pipeline (run for every meaningful change)

Press enter or click to view image in full size

The per-feature AWOS flow: Spec → Tech → Tasks → Implement → Verify.

Spec: What the feature does for the user in plain language, with acceptance criteria.

Tech: How it will be built, with Mermaid diagrams and the technical trade-offs.

Tasks: The work broken into reviewable units sized for a single sitting.

Implement: The assistant runs the tasks one at a time, strictly adhering to the spec and the tech plan.

Verify: A final structured pass against the spec’s acceptance criteria to confirm the feature is truly done.

Each step produces a markdown file the next step consumes. Nothing lives only in a chat thread.

Parallel work fans out cleanly: each AWOS run produces self-contained artifacts, so one engineer can drive several pipelines at once, and others can do the same. The one rule: avoid stacking multiple in-flight features on the same modules.

## The Next Wall: Shipping Changes Across Four Repos

A single feature spec often produced changes in four repositories at once. Shipping it still meant four separate cycles of branch, commit, push, and open MR. Four commit messages. Four MR descriptions. One ticket to update.

The fix is the Commit Fan-Out. The engineer types one slash command, commit, and the assistant:

1. Scans every repository for changes.

2. Creates consistently named feature branches.

3. Generates per-repo commit messages from the actual diffs.

4. Pushes branches and opens merge requests via MCP.

5. Updates the project ticket with a summary and test cases.

Because the four MRs are really one semantic change, the assistant designs them to be independently deployable (additive, backward-compatible wherever it can) and links them to the same spec, so they merge in any order without leaving the system half-migrated. When a change cannot be backward-compatible, the spec exposes that decision so a human can sequence it. Nothing is pushed blind: the engineer reviews branches and messages first. The fan-out automates the typing; the engineer owns the judgment.

Press enter or click to view image in full size

The Commit Fan-Out: one developer command becomes branches, merge requests, and a ticket update.

A companion refresh script pulls changes, installs dependencies, and runs migrations across every repo in one pass, so each services/ checkout tracks the latest branch instead of drifting.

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
