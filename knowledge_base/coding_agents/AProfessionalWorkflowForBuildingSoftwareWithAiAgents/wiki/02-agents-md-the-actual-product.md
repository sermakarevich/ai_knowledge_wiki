> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# AGENTS.md: The Actual Product
**In one sentence:** AGENTS.md is the governing law — not guidance — that turns tools, specs, policies, Beads, and CASS into one coherent system where process violations invalidate work even when output is technically correct.
## Key points
- AGENTS.md is defined as law, not guidance, specifying mandatory kickoff declarations, pre-flight checks, execution gates, escalation rules, and self-correction requirements.
- A process violation invalidates the work even if the output is technically correct.
- The author recommends keeping AGENTS.md short and cross-project, with detailed rules pushed into referenced policy files, and offers his file for download and adaptation.
- The reference implementation is https://github.com/ribrewguy/nuxt-agent-governance-starter, a Nuxt-based repo wiring AGENTS.md, /specs, /policies, Beads, and a minimal Nuxt app.
- Teams must be introduced to the entire coherent system at once — AGENTS.md, /specs, /policies, Beads, CASS — because piecemeal rollouts force teams to invent glue logic and create confusion.
- Effective adoption comes from hands-on training (workshops, live agent sessions, walking real failures, joint review of beads/specs/policies/CASS), consistent with McKinsey findings that enablement drives developer productivity gains from generative AI.
- The minimum viable emulation requires a source-of-truth ladder, explicit execution artifacts, a place where design lives, and a stop-when-intent-is-unclear rule; going further adds shared procedural memory, scoped learning, human-visible execution state, and explicit escalation paths.
- The durable principles are authority before autonomy, intent before implementation, memory as learning not logging, and escalation over improvisation — summarized as paying the alignment tax up front instead of the rework tax later.
---
## AGENTS.md: the piece that makes everything cohere
**Covers:** AGENTS.md as the actual product: treating agent instruction files as the durable, reviewable source of the workflow.

> "AGENTS.md is where this workflow stops being a collection of tools and becomes a system. It is the piece that makes everything else cohere."

> "The most important artifact in this entire setup is AGENTS.md. This file is not guidance. It is law."

It defines:

- mandatory kickoff declarations
- pre-flight checks
- execution gates
- escalation rules
- self-correction requirements

> "If an agent violates process, the work is considered invalid even if the output is technically correct."

Author guidance: "You can download my AGENTS.md and adapt it to your own repos. I strongly recommend keeping it short and cross-project, with detailed rules pushed into referenced policy files."

## Starter repository
**Covers:** Reference Nuxt governance starter repository and recommended top-down reading order.

Concrete example:

- 👉 https://github.com/ribrewguy/nuxt-agent-governance-starter

Contents provided:

| Component | Role in workflow |
|---|---|
| AGENTS.md | Governing contract for AI agents |
| /specs directory | Example PRDs and architecture constraints |
| /policies directory | Execution rules (e.g., commit conventions, tool usage) |
| Beads | Execution primitive for agent-driven work |
| Minimal Nuxt application | Makes the workflow tangible |

Character: "intentionally opinionated. It is designed to show how the pieces fit together, not to serve as a universal template."

Recommended walk-through order, top-down:

1. AGENTS.md
2. /specs
3. /policies
4. Beads
5. Application code

> "This repo is intended as a learning scaffold, not a template you blindly fork — although it should work pretty well out of the box. The goal is understanding, not duplication."

## How to introduce this to teams
**Covers:** Whole-system rollout plus hands-on training over piecemeal tool rollout.

Position: "I wouldn't introduce this workflow piecemeal." Reason: "I've tried incremental rollouts in the past, and in practice they create more confusion than clarity. When teams only see parts of the system, they're forced to invent their own glue logic between tools and processes, and that's exactly the kind of ambiguity this workflow is designed to eliminate."

Introduce as a coherent system:

- AGENTS.md as the governing contract
- /specs as the source of intent and constraints on the output
- /policies as the source for constraints on the development process
- Beads for agent execution
- CASS as shared procedural memory

Adaptation rule: "teams are encouraged to adapt the workflow over time, but they need to understand the whole shape of the system before they can responsibly change it."

Training, not tool rollout:

- hands-on workshops
- live working sessions with agents
- walking through real failures and corrections
- reviewing beads, specs, policies, and CASS entries together

Explicitly not: passive training, "watch this Udemy course" — described as "a certain path to make progress stall."

External corroboration: "McKinsey has found that developer productivity gains from generative AI are significantly higher when organizations invest in enablement and hands-on training, not just access to tools or models" — https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/unleashing-developer-productivity-with-generative-ai

> "Tools don't change behavior. Systems plus training do."

Effect: "By introducing the workflow end-to-end, and pairing it with real, applied training, teams build a shared mental model quickly. From there, adaptation becomes intentional instead of accidental."

## How to emulate this without copying it blindly
**Covers:** Minimum viable setup and further extensions; alignment tax vs. rework tax.

> "You don't need my exact stack."

Minimum viable setup:

- a clear source-of-truth ladder
- explicit execution artifacts
- a place where design lives
- a rule that agents must stop when intent is unclear

If you want to go further:

- shared procedural memory
- scoped learning
- human-visible execution state
- explicit escalation paths

> "This system will feel slower at first, especially if you're used to agents improvising freely. That's normal. You're paying the alignment tax up front instead of paying the rework tax later."

## This is a snapshot, not a destination
**Covers:** Expected churn in models/agents/protocols vs. stable principles; OpenSpec follow-up.

> "This is my current workflow."

Expectation: "The AI landscape is moving fast. Models, agents, and protocols are evolving monthly. I expect parts of this setup to change, and some to become obsolete. By the time this article is published, it may already look different."

Stable principles:

- authority before autonomy
- intent before implementation
- memory as learning, not logging
- escalation over improvisation

Follow-up in progress: "I'm actively working on a follow-up article about OpenSpec, which is an attempt to formalize intent in a way that both humans and machines can execute against."

Closing advice:

> "Don't ask how powerful your agent is. Ask what happens when it's wrong."

> "That's where the real work begins. Where AI stops being impressive demos and starts becoming dependable engineering leverage."
