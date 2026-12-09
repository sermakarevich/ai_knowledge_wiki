[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# TL;DR — Spec as Source of Truth
**In one sentence:** Treat the spec as the primary artifact engineers maintain and code as a derived, regenerable output, because most teams cannot rebuild their codebase from documentation alone and AI agents, being stateless between sessions, drift without a complete, machine-readable, enforced spec.
## Key points
- Spec-as-source-of-truth means the specification is the primary artifact and code is a derived, regenerable output that AI agents produce from that spec on demand.
- The rebuild test is a binary completeness benchmark: delete `src/`, open a clean agent session pointed at the spec files, and regenerate — passing the existing test suite and matching production behavior means adequate coverage, divergence means gaps.
- Divergences on rebuild are almost always implicit decisions — error codes, caching strategies, library choices, and header/auth/rate-limit behaviors — that live in developer memory instead of documentation.
- Agents are stateless between sessions and consume specs via context files loaded at session start (e.g., Cursor rules, `CLAUDE.md`, Copilot instructions), so the spec is the only mechanism for persisting context and decisions across sessions.
- Specs that encode only requirements regenerate into different implementations each time, while specs that encode decisions plus rationale (e.g., 403 vs 404 to avoid enumeration per CWE-200) converge toward the same implementation.
- Static specs cause a session-fidelity failure: an analysis of 600 rejected agentic PRs finds misalignment with repo workflows (CI failures, duplicated work, unwanted features) because specs do not update to reflect intermediate implementation decisions.
- The practical adoption path is incremental across three rigor levels, starting with Level 1 Spec-First (spec before code, e.g., Stripe OpenAPI, high parallelism but high drift risk) and Level 2 Spec-Anchored (central contract repo + CI contract gates, e.g., Netflix federated GraphQL, Shopify Packwerk + Sorbet, low drift but medium organizational friction).
---
## TL;DR
**Covers:** TL;DR summary of the spec-as-source-of-truth thesis for rebuildable codebases

Treating the spec as the single source of truth for AI coding means the specification becomes the primary artifact engineers maintain, and code becomes a derived, regenerable output that AI agents produce from that spec on demand.

> "Spec-driven development inverts the traditional workflow by treating specifications as the source of truth and code as a generated or verified secondary artifact."

This guide covers the rebuild test as a completeness benchmark, what "source of truth" means when AI agents are the primary code producers, and a practical spectrum of three rigor levels for spec-driven development that teams can adopt incrementally.

The motivating failure: a critical service breaks, the builder left six months ago, and documentation describes a system that no longer exists — the codebase is the only record of what the software does. AI coding agents intensify this because they cannot remember prior-session decisions or infer why a particular authentication pattern was chosen, so each new session starts from zero and code drifts. Augment Cosmos is built around this gap: agents on Cosmos work from shared, persistent context rather than starting cold.

## The Rebuild Test: A Spec Completeness Benchmark
**Covers:** The Rebuild Test: A Spec Completeness Benchmark

The rebuild test is a binary assessment of spec quality: delete the `src/` directory, open a clean AI agent session, point it at the specification files, and attempt to regenerate the codebase. If the regenerated output passes the existing test suite and matches production behavior, the spec covers those behaviors adequately. If it diverges, the spec has gaps.

Mechanism evidence from a bootstrapping study:

> "Starting from a 926-word specification and a first implementation produced by an existing agent (Claude Code), a newly generated agent re-implements the same specification correctly from scratch."

### What the Rebuild Test Reveals

The rebuild test surfaces implicit decisions — production decisions never written down, such as why the cancellation endpoint returns 200 on duplicate requests instead of 409, why auth middleware checks a specific header format, or why the rate limiter uses a sliding window instead of a fixed window. When an agent hits these ambiguities during regeneration, it makes its own decisions that differ from the originals; the test suite catches some divergences, but many affect behavior standard tests do not cover.

| Rebuild Test Outcome | What It Means | Required Action |
|---|---|---|
| All contract tests pass | Spec covers behavioral contracts | Expand to edge case coverage |
| Unit tests fail on business logic | Spec omits decision rationale | Add business rules with enforcement levels |
| Integration tests fail | Spec omits cross-service contracts | Add dependency specs and API contracts |
| Tests pass, but behavior differs | Tests are insufficient; spec may also be incomplete | Strengthen both spec and test coverage |
| The agent cannot start the generation | Spec lacks structural information (stack, dependencies, folder structure) | Add architectural context to spec |

Fix order when multiple rows fail simultaneously: structural gaps first (the agent cannot start without stack and folder information), then integration failures (cross-service gaps cause cascading failures that obscure unit-level diagnosis), and finally business-logic gaps. The row "tests pass, but behavior differs" requires stronger test coverage before spec changes.

### The Community Signal

Some practitioners treat code as disposable over extended production use:

> "If the implementation is bad, delete it. Write tests first if you need to, then delete and regenerate."

Here the spec becomes a checkpoint before execution begins.

## What "Source of Truth" Means for AI Agents
**Covers:** What "Source of Truth" Means for AI Agents

Spec documentation for AI coding agents encodes decisions alongside requirements. The distinction matters because agents are stateless: the specification is the only mechanism for persisting context across sessions.

### How Agents Actually Consume Specs

Every major AI coding tool uses the same mechanic: it loads context files at the start of each session. Cursor's rules documentation states:

> "Large language models don't retain memory between completions. Rules provide persistent, reusable context at the prompt level."

Anthropic's context engineering guide describes Claude Code's hybrid strategy:

> "CLAUDE.md files are naively dropped into context up front, while primitives like glob and grep allow it to navigate its environment and retrieve files just-in-time."

| Tool | Primary Context File | Additional Files |
|---|---|---|
| Cursor | `.cursor/rules/*.mdc` | `.cursorrules` (legacy fallback) |
| Claude Code | `CLAUDE.md` | imported files |
| GitHub Copilot | `.github/copilot-instructions.md` | `.github/instructions/*.instructions.md`, `AGENTS.md` |
| Aider | `CONVENTIONS.md` (loaded via `--read`) | Multiple via `.aider.conf.yml` |

GitHub Copilot's agent documentation recognizes `AGENTS.md`, `CLAUDE.md`, and `GEMINI.md`, so a single `AGENTS.md` file can serve as a cross-tool spec artifact.

### Decisions vs. Requirements

A requirement says "all API endpoints require authentication." A decision says "authorization failures return 403, not 404, to avoid enumeration attacks on order IDs (see CWE-200), per security review Q3 2024." The requirement specifies what to build; the decision tells the agent why a specific implementation was chosen over alternatives.

Specs that encode only requirements produce working code that makes different implementation choices on every regeneration. Specs that encode decisions produce code that converges toward the same implementation regardless of which agent or model generates it.

The spec-as-source research captures this: the planning phase "encodes constraints that the implementation must respect, for example, 'use PostgreSQL for persistence' or 'all API endpoints require authentication.' When using AI coding assistants, the plan provides crucial context: the AI learns not just what to build but how the system is structured and what conventions it should follow."

### The Session Fidelity Problem

Static specs create a failure mode across multi-session execution. An analysis of 600 rejected pull requests finds that agentic PR failures stem from misalignment with repository workflows and developer expectations: CI failures, duplicated work, and unwanted features dominate the rejection taxonomy. The agent receives an accurate spec but still produces code that fails CI because the spec does not update to reflect intermediate decisions made during implementation.

Augment Cosmos addresses this at the platform layer: agents on Cosmos work over a shared filesystem with tenant memory, so implementation-time decisions persist beyond the producing session. Sessions turn one-off prompts into auditable, replayable workflows that can stay private or be promoted into a shared team capability; as the shared filesystem accumulates patterns, conventions, and corrections, each new session inherits current project state and that context compounds across the team and SDLC.

| Pattern | Flow | Session Continuity |
|---|---|---|
| Static spec | Requirements → Agent → Code (spec unchanged) | Lost between sessions |
| Living spec | Requirements → Agent → Code → Spec updates → Next agent inherits current state | Preserved across sessions |

Structural problem exposed: teams routinely version the agent-generated source code but neglect to version the specs that produced it, inverting the dependency relationship that matters most.

## The Practical Spectrum: Three Rigor Levels for Spec-Driven Development
**Covers:** The Practical Spectrum (Levels 1–2 in this chunk)

Engineering teams do not adopt spec-driven development in a single step. The three levels below progress from lightweight spec discipline to full spec-as-source, each with distinct enforcement mechanisms, organizational tradeoffs, and named production examples. Teams can enter at any level, but each builds on the practices of the one before it.

### Level 1: Spec-First

Spec-first means writing the specification before implementation begins. The spec is an input artifact enabling parallel development, but drift between spec and implementation accumulates without structural prevention.

How it works: teams write an OpenAPI YAML, Protocol Buffer definition, or structured Markdown spec before code; consumer teams develop against mock servers generated from the spec while the provider team builds the real implementation.

Named example: Stripe maintains a Stripe OpenAPI with versioned spec files in JSON and YAML; per Stripe docs, third-party SDK and custom-client developers can generate code from the unified v1 and v2 specification files.

Core tradeoff: high parallelism (consumers develop before providers ship) but high drift risk because nothing automatically enforces spec-code parity — enforcement is social and manual.

### Level 2: Spec-Anchored

Spec-anchored places the spec in a shared, centrally governed repository, with automated contract testing at build and CI time enforcing conformance.

How it works: a central contract repository, owned by neither provider nor consumer teams exclusively, holds the specifications; CI gates fail builds on divergence; contract testing tools like Pact automatically validate conformance.

Named examples: Netflix GraphQL uses federated GraphQL schemas as the shared contract, where each Domain Graph Service is a standalone spec-compliant GraphQL service. Shopify's componentization pairs Packwerk, which rejects dependency-graph violations in CI, with Sorbet, which expresses input and output contracts on component boundaries and makes them machine-checkable at the type level.

Core tradeoff: low drift risk through automated CI gates, but medium organizational friction because provider teams must relinquish sole ownership of the spec.
