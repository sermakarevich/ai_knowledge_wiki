# Source: https://medium.com/@ribrewguy/a-professional-workflow-for-building-software-with-ai-agents-4d9697dba66f

**Article:** [A Professional Workflow for Building Software with AI Agents](/private/tmp/medium_src/medium-constrain-ai-workflow.md) — Medium /

## Human Readable TL;DR

This article explains how to use artificial intelligence helpers to build software without losing control of the results. It says the helpers need clear written goals, clear limits on what they may change, and step-by-step plans that are checked before any work starts. It also says people should keep track of what was decided and what was learned so mistakes are not repeated. The main message is that careful preparation and checks save time compared with fixing rushed work later.

## TL;DR

The article argues that reliable software construction with AI agents comes from constraining agents inside a mandatory hierarchy of authority rather than from stronger models or faster generation, with business intent, architecture constraints, feature behavior, execution design, and procedural memory ordered so that any conflict or drift forces a stop and escalation. It implements this hierarchy through AGENTS.md as governing law, a /specs directory holding product and architecture intent, a /policies directory holding execution rules, Beads as execution contracts that bind design and acceptance signals to each unit of work, and CASS as durable procedural memory shared across agents and sessions. Process violations invalidate work even when the code functions, and the full loop is intent defined, constraints enforced, execution tracked, and learning retained, supported by whole-system team adoption and hands-on training.

---

## Problem & Motivation

The article starts from repeated failures in which agents produced working code that was still wrong because requirements were reinterpreted mid-task, architecture rules were simplified for speed, learning stayed trapped in one agent or session, context disappeared between sessions, and humans lost the reasons behind decisions, including cases where work was merged without meaningful review because nothing made that explicitly invalid. The author concludes that these are failures of process rather than of model capability, and that suggested guidance is ignored by agents while only mandatory and authoritative process shapes behavior, including the order in which intent, constraints, and execution instructions are encountered. The motivation is therefore to optimize for correctness, alignment, and durability over raw speed by making intent explicit, constraints enforceable, execution inspectable, and learning durable, so that teams pay a smaller alignment cost up front instead of a larger rework cost later.

## Main Original Ideas

1. **Hierarchy of authority over autonomy.** The workflow defines a fixed order of business intent, architecture constraints, feature behavior, execution design, and procedural memory, and requires agents to stop and escalate when layers drift or conflict rather than bypassing alignment for speed or inventing their own authority.

2. **Beads as execution contracts.** Beads are treated not as tickets but as durable, inspectable units of work that link product intent, architectural constraints, execution design, and acceptance signals, with design stored on the bead itself for non-trivial work so that work without explicit design counts as incomplete even when the code runs.

3. **Separation of organizational intent from executable intent.** Existing project tools such as Jira, Linear, Asana, Shortcut, and Azure DevOps remain in use for stakeholder collaboration, objectives, Scrum and Kanban, and leadership visibility, while Beads carry the separate executable intent for agent work, with no assumed one-to-one mapping between a management task and a bead.

4. **Specs as guardrails rather than documentation.** The /specs directory holds product requirements that state what and why, architecture specifications that state what is allowed and forbidden, and feature specifications that state behavior bounded by architecture, and agents are never permitted to silently modify product or architecture intent because such changes require a human decision with visible consequences.

5. **Policies as constraints on how work is done.** The /policies directory holds execution rules such as commit conventions, tooling constraints, and stack-specific procedures, which keeps AGENTS.md short, reusable, and cross-project by turning it into pointers to authority instead of a bloated rule file, while removing improvisation about how commits, tests, and external tools are handled.

6. **AGENTS.md as law that makes tools a system.** AGENTS.md is defined as the governing contract that binds specs, policies, Beads, and memory into one coherent system through mandatory kickoff declarations, pre-flight checks, execution gates, escalation rules, and self-correction, where violating process invalidates the work even when the output is technically correct.

7. **CASS as durable procedural memory.** CASS stores only concise procedural rules learned through experience rather than transcripts, reasoning traces, or general context, using a strict loop of retrieving context at the start of non-trivial work, annotating helpful or harmful rules during work, and writing one to three rules at the end, with mostly project-scoped memory and shared benefit across future agents.

## Key Findings

The central finding is that only mandatory process reliably constrains agent behavior, and that packing all rules into a single instruction file makes it bloated, brittle, and hard to reuse, while splitting authority across AGENTS.md, specifications, and policies keeps the core contract tight and enforceable. Beads make execution legible and resumable for both agents and humans, including through a visual interface for review without interrupting flow, and CASS prevents repeated mistakes by preserving a small number of durable rules rather than accumulating context. The article also finds that teams must be introduced to the entire system at once because piecemeal rollouts force teams to invent glue logic and preserve exactly the ambiguity the workflow removes, and that hands-on workshops, live agent sessions, joint review of real failures, and shared review of beads, specs, policies, and memory entries drive adoption more effectively than passive courses or tool access alone.

## Suggestions & Future Directions

The author recommends adopting the workflow as a coherent whole before adapting it, using the provided Nuxt-based governance starter repository as a learning scaffold read top-down from AGENTS.md through specs, policies, Beads, and application code rather than as a template to copy blindly. For teams that cannot adopt the full stack, he defines a minimum viable setup of a clear source-of-truth ladder, explicit execution artifacts, a place where design lives, and a rule that agents must stop when intent is unclear, with shared procedural memory, scoped learning, human-visible execution state, and explicit escalation paths as further extensions. He expects models, agents, and protocols to keep changing and frames the durable principles as authority before autonomy, intent before implementation, memory as learning rather than logging, and escalation over improvisation, and he notes active work on a follow-up about OpenSpec as a way to formalize intent for both humans and machines.

## Authors & Institutions

The article is written by the Medium author ribrewguy as a practitioner account of his current workflow, with Beads credited to its original designer Steve Yegge and procedural memory credited to the CASS system, alongside a citation of McKinsey research on developer productivity gains from enablement and hands-on training. No academic institution or laboratory authorship is described in the wiki material, and the concrete reference implementation is the author's Nuxt agent governance starter repository with example specs, policies, Beads usage, and a minimal application.
