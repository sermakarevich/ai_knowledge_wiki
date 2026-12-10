> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# A Professional Workflow for Building Software With AI Agents
**In one sentence:** The chunk argues that building non-trivial software with AI agents requires constraining agents inside a mandatory hierarchy of authority — business intent, architecture constraints, feature behavior, execution design, and procedural memory — enforced via Beads execution contracts, /specs and /policies guardrails, and CASS procedural memory, rather than optimizing for raw model capability or speed.
## Key points
- AI failure modes are process collapse, not model capability: requirements mutate mid-implementation, architecture gets "simplified" for speed, learning stays siloed in one agent, context evaporates between sessions, and humans lose decision rationale.
- Only mandatory, authoritative process shapes agent behavior — suggested process is ignored — and the order in which agents encounter intent, constraints, and execution instructions psychologically affects their reasoning.
- The enforced hierarchy of authority is business intent, architecture constraints, feature behavior, execution design, and procedural memory; if layers drift or conflict the agent must stop and escalate, never bypassing alignment for speed.
- Beads are execution contracts, not tickets: each bead links PRDs, architectural constraints, execution design, and acceptance signals, and for non-trivial work design lives on the bead via `bd update <id> --design "$(cat design.md)"` — work without DESIGN is incomplete even if code works.
- Project-management tools (Jira, Linear, Asana, Shortcut, Azure DevOps) capture organizational intent for stakeholders, Scrum/Kanban, and leadership visibility, while Beads capture executable intent for agent-first execution; a PM task does not map 1:1 to a bead.
- CASS is durable procedural memory only — not transcripts, chain-of-thought, or vibes — using `cm context "<task>" --json` at start, `// [cass: helpful b-123]` / `// [cass: harmful b-456]` inline annotations, and 1–3 concise procedural rules at end, with mostly project-scoped memory and global memory as the exception.
- /specs (`/specs/prd`, `/specs/architecture`, `/specs/features`) hold intent and constraints where PRDs define what/why, architecture defines what is forbidden, and features define behavior bounded by architecture; agents may never silently modify PRDs or architecture.
- /policies defines how work is executed (commit formats, MCP/tool use, stack-specific rules) so AGENTS.md stays tight and reusable as pointers to authority instead of a bloated file, completing the loop: intent defined, constraints enforced, execution tracked, learning retained.
---
## The Core Idea: Constrain the AI, Don't "Empower" It
**Covers:** Intro failure modes through hierarchy of authority (chunk lines 17–96)

Most AI dev workflows optimize capability (better prompts, bigger models, more autonomy); this workflow optimizes for correctness, alignment, and durability over raw speed.

> "AI should operate inside a clear hierarchy of authority, or it will invent one."

Early failures were predictable and painful: agents drifted from intent, reinterpreted requirements, made "reasonable" shortcuts violating architecture, and more than once merged directly to main without meaningful UAT because nothing made that explicitly invalid — "The code usually worked. That was the problem."

| Authority layer | Role |
|---|---|
| Business intent | What we are building and why |
| Architecture constraints | What is allowed and forbidden |
| Feature behavior | How the system should act |
| Execution design | How work is broken down and accepted |
| Procedural memory | What we learned so we do not repeat mistakes |

Lessons learned the hard way: packing everything into AGENTS.md made it bloated, brittle, and hard to reuse; splitting across AGENTS file, specification files, and explicit policy files keeps core instructions tight and reusable while enforcing governance.

## Beads: Execution Is a First-Class Artifact
**Covers:** Beads design and CLI usage (chunk lines 101–154)

Beads was originally designed by Steve Yegge as a lightweight, CLI-first system for tracking work as Epics and Issues, emphasizing thinking clearly about work, not just tracking it.

| Beads designed for | Author uses Beads for |
|---|---|
| Clear decomposition of work | Treating execution as a contract, not a task |
| Explicit acceptance criteria | Forcing design and intent to exist before implementation |
| Minimal ceremony | Giving AI agents a durable, inspectable unit of work |
| CLI-native workflows | — |

> "Beads are not tickets. They are execution contracts."

A bead captures links to relevant PRDs, architectural constraints, execution design, and acceptance signals. AI agents complete tasks well but cannot judge whether they should do them; Beads force that conversation before code exists.

Typical workflow:

```
bd ready
bd show <id>
bd update <id> --status in_progress
```

When design matters:

```
bd update <id> --design "$(cat design.md)"
```

Rule: if a bead does not contain DESIGN, the work is incomplete even if the code "works."

## What About My Project Management Tool?
**Covers:** Jira/Linear/Asana vs Beads separation (chunk lines 160–205)

Existing tools (most often Jira for the author; same applies to Linear, Asana, Shortcut, Azure DevOps) do what they were designed for and are still used for pre-work:

- Collaborating with Product Owners and stakeholders
- Defining high-level objectives and features
- Running Scrum, Kanban, and other project-management workflows
- Tracking delivery at program and portfolio level
- Elevating visibility to leadership

They break down as an execution surface for AI agents. Beads are used instead for agent-first execution, binding work to explicit design and constraints, and creating inspectable, resumable, machine-reasonable units of work.

A project-management task may inform a PRD, influence priority, or provide context, but does not always map 1:1 to a bead — intentionally.

> "Project management tools capture organizational intent. Beads capture executable intent."

## CASS: Memory That Survives Agents, Sessions, and Time
**Covers:** CASS procedural memory loop (chunk lines 211–261)

CASS was designed as a procedural memory system for AI agents — not chat history, document store, or thought dumping-ground.

| CASS designed for | Author uses CASS for |
|---|---|
| Capturing durable procedural rules | Teaching agents how to work, not what to think |
| Sharing learning across agents | Preserving lessons across sessions and models |
| Avoiding repeated mistakes | Enforcing discipline around what gets remembered |

Treating memory as "more context" is a mistake. CASS is used for one thing only: durable procedural memory — not transcripts, not chain-of-thought, not vibes. It stores rules learned through experience, especially painful ones.

Strict loop:

1. Start of non-trivial work:
```
cm context "<task>" --json
```
2. During work, inline annotations when rules help or harm:
```
// [cass: helpful b-123]
// [cass: harmful b-456]
```
3. End of work: write 1–3 concise procedural rules if warranted.

This creates a shared learning surface: one agent discovers a sharp edge, every future agent benefits. Memory is scoped — most lessons are project-specific; global memory is the exception, not the rule.

## Beads UI: Humans Still Matter
**Covers:** Beads UI human legibility (chunk lines 266–295)

Beads UI was designed as a lightweight graphical interface over Beads for humans who do not want to live exclusively in a terminal.

| Beads UI designed for | Author uses Beads UI for |
|---|---|
| Visualizing bead state | Making AI execution legible to humans |
| Making work easier to browse | Reviewing progress without interrupting flow |
| Lowering barrier for human participation | Maintaining trust and shared understanding |

## The /specs Directory: Guardrails, Not Documentation
**Covers:** /specs structure and immutability (chunk lines 300–323)

Specs are where intent and constraints live; they are not "documentation."

```
/specs
  /prd
  /architecture
  /features
```

- PRDs define what and why
- Architecture specs define what is forbidden
- Feature specs define behavior, bounded by architecture

Agents are never allowed to silently modify PRDs or architecture. If intent changes, that is a human decision with visible blast radius. This prevents quiet reinterpretation of goals — described as the most dangerous AI behavior.

## The /policies Directory: Constraining How Work Gets Done
**Covers:** /policies and AIDX separation from AGENTS.md (chunk lines 328–372)

If /specs define what and why, /policies defines how work may be executed. It is the key part of the AI Developer Experience (AIDX) — the author's term for the experience of developers working with AI agents as first-class collaborators, named analogously to DX/DevEx for a problem space lacking shared language.

Encoding execution rules (commit conventions, tooling constraints, allowed MCP/tool mechanisms) directly in AGENTS.md did not scale — noisy, brittle, hard to reuse across projects. The /policies directory solved it.

| /policies designed for | Author uses /policies for |
|---|---|
| Defining execution constraints | Enforcing conventional commit formats |
| Documenting approved tools and commands | Constraining how/when agents use MCPs or other tools |
| Encoding standards not re-litigated per task | Defining stack-specific rules without polluting core instructions; making rules explicit, inspectable, enforceable |

> "AGENTS.md does not contain all of the rules. It contains pointers to authority."

When an agent needs to know how to commit, run tests, or interact with external systems, it must follow the relevant policy instead of guessing. This keeps AGENTS.md tight and reusable while allowing deep project-specific governance and removing improvisation.

Complete loop: AGENTS.md + /specs + /policies + Beads + CASS — intent is defined, constraints are enforced, execution is tracked, learning is retained.
