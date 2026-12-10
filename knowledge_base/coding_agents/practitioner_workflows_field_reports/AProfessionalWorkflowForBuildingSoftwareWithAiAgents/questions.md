---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Source: https://medium.com/@ribrewguy/a-professional-workflow-for-building-software-with-ai-agents-4d9697dba66f

### Q1. Why do non-trivial software tasks fail with AI agents, and what hierarchy of authority fixes it?

> [!tip]- Answer
> > They fail through process collapse rather than model capability: requirements mutate mid-implementation, architecture gets simplified for speed, learning stays siloed, context evaporates between sessions, and decision rationale is lost. The fix is constraining agents inside a mandatory hierarchy — business intent, architecture constraints, feature behavior, execution design, and procedural memory — where conflicting or drifting layers force the agent to stop and escalate instead of improvising. Only mandatory process shapes agent behavior, and the order agents encounter intent, constraints, and execution instructions affects their reasoning. See [[wiki/01-a-professional-workflow-for-building-software-wi|A Professional Workflow for Building Software With AI Agents]].

### Q2. What is a bead, and what makes work with a bead complete?

> [!tip]- Answer
> > Beads are execution contracts, not tickets: each bead links PRDs, architectural constraints, execution design, and acceptance signals to force the should-we-do-this conversation before code exists. The typical flow runs `bd ready`, `bd show <id>`, then status updates, with design attached via `bd update <id> --design "$(cat design.md)"` for non-trivial work. The hard rule is that a bead without DESIGN means incomplete work even if the code works. See [[wiki/01-a-professional-workflow-for-building-software-wi|A Professional Workflow for Building Software With AI Agents]].

### Q3. Why keep Jira or Linear if the team uses Beads, and how do the two relate?

> [!tip]- Answer
> > Project-management tools like Jira, Linear, Asana, Shortcut, or Azure DevOps still handle pre-work: stakeholder collaboration, high-level objectives, Scrum or Kanban, program-level tracking, and leadership visibility. They break down as an execution surface for agents, so Beads carry agent-first execution with explicit design, constraints, and resumable machine-reasonable units of work. A PM task may inform a PRD or priority but intentionally does not map 1:1 to a bead, since PM tools capture organizational intent while Beads capture executable intent. See [[wiki/01-a-professional-workflow-for-building-software-wi|A Professional Workflow for Building Software With AI Agents]].

### Q4. What is CASS, and what is its strict start-during-end loop?

> [!tip]- Answer
> > CASS is durable procedural memory only — rules learned through experience, especially painful ones — never transcripts, chain-of-thought, or vibes, and it teaches agents how to work rather than what to think. Non-trivial work starts with `cm context "<task>" --json`, continues with inline `// [cass: helpful b-123]` or `// [cass: harmful b-456]` annotations, and ends with 1–3 concise procedural rules when warranted. This gives one agent's discovered sharp edge to every future agent, with mostly project-scoped memory and global memory as the exception. See [[wiki/01-a-professional-workflow-for-building-software-wi|A Professional Workflow for Building Software With AI Agents]].

### Q5. What lives in /specs versus /policies, and what must agents never do with them?

> [!tip]- Answer
> > The /specs directory holds intent and constraints as guardrails, not documentation: PRDs define what and why, architecture specs define what is forbidden, and feature specs define behavior bounded by architecture. The /policies directory holds how work may be executed — commit conventions, MCP and tool constraints, stack-specific rules — so AGENTS.md stays tight as pointers to authority instead of a bloated file. Agents may never silently modify PRDs or architecture, since intent changes are human decisions with visible blast radius and quiet reinterpretation is the most dangerous AI behavior. See [[wiki/01-a-professional-workflow-for-building-software-wi|A Professional Workflow for Building Software With AI Agents]].

### Q6. What makes AGENTS.md the actual product, and where is the reference implementation?

> [!tip]- Answer
> > AGENTS.md turns a collection of tools into a system by acting as law, not guidance: it defines mandatory kickoff declarations, pre-flight checks, execution gates, escalation rules, and self-correction, where a process violation invalidates work even when output is technically correct. Keep it short and cross-project with details pushed into referenced policy files, and adapt the author's downloadable file rather than starting from scratch. The reference implementation is the intentionally opinionated Nuxt governance starter at https://github.com/ribrewguy/nuxt-agent-governance-starter, read top-down through AGENTS.md, /specs, /policies, Beads, then application code. See [[wiki/02-agents-md-the-actual-product|AGENTS.md: The Actual Product]].

### Q7. (Evaluation) A team wants to adopt only Beads plus a bigger model and skip the rest of the system — what should you recommend?

> [!tip]- Answer
> > Recommend against the piecemeal rollout: introduce AGENTS.md, /specs, /policies, Beads, and CASS as one coherent system with hands-on training, since partial adoption forces teams to invent glue logic and that ambiguity is exactly what the workflow eliminates. Pair the rollout with workshops, live agent sessions, real-failure walkthroughs, and joint reviews rather than passive courses, consistent with McKinsey findings that enablement drives productivity gains. At minimum require a source-of-truth ladder, explicit execution artifacts, a place where design lives, and a stop-when-intent-is-unclear rule, accepting the alignment tax up front to avoid the rework tax later. See [[wiki/02-agents-md-the-actual-product|AGENTS.md: The Actual Product]].
