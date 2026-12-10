> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# One Orchestrating Repo: Spec-Driven Development Across a Live Multi-Repo Product
**In one sentence:** After spec-driven development worked at the single-service level, the team added one orchestrating repository above the independent service repos to hold shared product context, AWOS specs, and Claude Code configuration, so a person and the assistant see the same whole-product picture and can ship one feature across four repos at once.
## Key points
- Every meaningful change became a reviewable chain of spec, tech plan, tasks, implementation, and verification, so that "Is this actually done?" stopped being a vibes question.
- The team outgrew the per-repo setup because it worked, not because it failed: engineers wanted to own features end-to-end instead of slicing them into frontend, backend, mobile, and infrastructure tickets.
- A real monorepo was rejected inside an hour because each service had its own CI pipeline, deployment lifecycle, and release cadence; Git submodules were rejected because recursive cloning, pinned commit drift, and disappearing branches outweighed the pain being solved.
- The orchestrating repository is its own Git repo and the only thing a developer clones to start; `services/` is git-ignored, empty on clone, and populated by `scripts/setup.sh`, while each service keeps its own Git history, CI pipeline, and deployment lifecycle.
- Assistant configuration lives once at the orchestrating-repo root in six categories: central project instructions, specialized agent profiles, reusable skills, MCP server connections, lightweight hooks, and custom slash commands.
- AWOS was moved from per-service to per-product — one shared `.awos/` and one `context/` tree — because a frontend prop change implies an API contract change, which implies a database migration, which implies an infrastructure env var change, and that chain has to live in one place.
- The per-feature pipeline runs Spec → Tech → Tasks → Implement → Verify for every meaningful change, each step producing a markdown file the next step consumes, with nothing living only in a chat thread.
- Shipping across repos is handled by one Commit Fan-Out slash command that scans every repository, creates consistently named feature branches, generates per-repo commit messages from diffs, pushes branches and opens merge requests via MCP, and updates the project ticket; a companion `refresh.sh` pulls, installs, and migrates across all repos in one pass.
---
## How We Got to a Shared Layer
**Covers:** why per-repo spec-driven development created the need for a shared layer; monorepo and submodule alternatives rejected

The needed context for a cross-cutting feature was real and complete but scattered: product intent in tickets, architectural decisions in old Slack threads, service contracts inside the repo that owned them, and setup steps spread across READMEs.

> "Claude Code writes plausible code, fast. Spec-driven development gave that speed discipline: every meaningful change became a reviewable chain of spec, tech plan, tasks, implementation, and verification."

> "We did not outgrow the per-repo setup because it failed. We outgrew it because it worked."

| Alternative considered | Reason rejected |
| --- | --- |
| Real monorepo | Each service had its own CI pipeline, deployment lifecycle, and release cadence; collapsing them meant rewriting all of that while still shipping — walked away inside an hour |
| Git submodules | Daily tax of recursive cloning, pinned commit drift, and disappearing branches outweighed the pain being solved |

What stuck: "a layer above the services, the orchestrating repository. One shared place where humans and the assistant see the same picture, while every service keeps its own pipeline and release cadence."

## The Orchestrating Repository: One Place to Stand
**Covers:** orchestrating-repo layout, `services/` population, and whole-product visibility

The orchestrating repository holds the shared context no single service owns: product documentation, architecture notes, configuration for AWOS, Claude Code configuration, setup scripts, and cross-cutting infrastructure.

```text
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
```

| Fact | Value stated in source |
| --- | --- |
| What the developer clones | Only the orchestrating repo |
| State of `services/` on clone | Git-ignored, empty, populated at setup time by `setup.sh` |
| Canonical service list | Small array of clone URLs in `setup.sh` (no credentials; cloning leans on each engineer's Git access) |
| Cost of adding a service | One line and one reviewable commit |
| What each service keeps | Its own Git history, CI pipeline, and deployment lifecycle |

Payoff stated: "the whole product is visible in one IDE window. Backend, frontend, mobile, and shared context sit side by side. Humans and the assistant see the full picture without extra setup."

## Configuring the Assistant as a First-Class Layer
**Covers:** the six assistant-configuration categories and team-artifact claim

Per-repo setups drifted and got rewritten on every onboarding. Six categories now live once, at the repo root. File names reflect Claude Code conventions; Cursor, Copilot, and others have equivalents.

| Category | Role stated |
| --- | --- |
| Central project instructions | Root markdown file (like `CLAUDE.md`) loaded at the start of every conversation |
| Specialized agent profiles | Per-stack instructions for backend, frontend, mobile, infrastructure, or security |
| Reusable skills | Short instruction files for repeatable tasks like scaffolding a component or running a review checklist |
| MCP server connections | How the assistant talks to local databases, browser automation, and GitLab/GitHub |
| Lightweight hooks | Assistant-workflow hooks that fire on file edits to auto-lint, track type-checks, or surface entity-change reminders |
| Custom slash commands | Short verbs that codify a multi-step workflow behind one word |

> "Together they give the assistant working knowledge of the codebase the moment a conversation starts."

Team-artifact mechanism: each specialist encoded conventions and review checklists once — frontend lead for React, backend lead for NestJS, DevOps for Terraform and CI, mobile lead for the app — and every other engineer inherits all of it. "When a backend-leaning engineer touches the frontend, the assistant already runs under the frontend lead's conventions."

## Lifting AWOS from Per-Repo to Per-Product
**Covers:** AWOS definition, why it moved up, and foundational versus per-feature commands

AWOS is defined as "the open-source spec-driven framework we built at Provectus: a small set of slash commands that walk the assistant through Spec, Tech, Tasks, Implement, Verify, with every step landing in a plain markdown file the next step reads."

Why per-service placement was wrong: "A per-service AWOS re-fragments the very context an A-to-Z feature has to reason across. A frontend prop change implies an API contract change, which implies a database migration, which implies an infrastructure env var change. That chain has to live in one place."

Fix: one shared `.awos/` and one `context/` tree at the orchestrating-repo level, visible to every teammate, every reviewer, and the assistant.

## Foundational Context (Run Once)
**Covers:** Product, Roadmap, and Architecture baseline commands

| Command | Content stated |
| --- | --- |
| Product | Who we are building for and what problem we are solving |
| Roadmap | The order in which we build |
| Architecture | The stack and data shape |

> "Spec-driven development is not greenfield-only. We ran these commands against a live, mid-life product and captured an architectural baseline that had lived in two senior engineers' heads. Reviewing and correcting the generated docs took an afternoon."

## The Per-Feature Pipeline (Run for Every Meaningful Change)
**Covers:** Spec → Tech → Tasks → Implement → Verify flow and parallel-work rule

| Step | Definition stated |
| --- | --- |
| Spec | What the feature does for the user in plain language, with acceptance criteria |
| Tech | How it will be built, with Mermaid diagrams and the technical trade-offs |
| Tasks | The work broken into reviewable units sized for a single sitting |
| Implement | The assistant runs the tasks one at a time, strictly adhering to the spec and the tech plan |
| Verify | A final structured pass against the spec's acceptance criteria to confirm the feature is truly done |

> "Each step produces a markdown file the next step consumes. Nothing lives only in a chat thread."

Parallel-work rule: each AWOS run produces self-contained artifacts, so one engineer can drive several pipelines at once and others can do the same, with one rule — "avoid stacking multiple in-flight features on the same modules."

## The Next Wall: Shipping Changes Across Four Repos
**Covers:** the four-repo shipping problem, five-step Commit Fan-Out, deployability rule, and refresh script

Problem stated: "A single feature spec often produced changes in four repositories at once. Shipping it still meant four separate cycles of branch, commit, push, and open MR. Four commit messages. Four MR descriptions. One ticket to update."

The fix is the Commit Fan-Out. The engineer types one slash command, `commit`, and the assistant:

1. Scans every repository for changes.
2. Creates consistently named feature branches.
3. Generates per-repo commit messages from the actual diffs.
4. Pushes branches and opens merge requests via MCP.
5. Updates the project ticket with a summary and test cases.

| Shipping rule | Wording |
| --- | --- |
| Independently deployable MRs | The assistant designs the four MRs as one semantic change that is additive and backward-compatible wherever it can be, linked to the same spec, so they merge in any order without leaving the system half-migrated |
| Non-backward-compatible change | The spec exposes that decision so a human can sequence it |
| Review gate | Nothing is pushed blind: the engineer reviews branches and messages first; "The fan-out automates the typing; the engineer owns the judgment." |

A companion refresh script "pulls changes, installs dependencies, and runs migrations across every repo in one pass, so each `services/` checkout tracks the latest branch instead of drifting."
