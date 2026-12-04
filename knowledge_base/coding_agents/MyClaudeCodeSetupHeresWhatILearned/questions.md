---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Source: https://medium.com/@kumaran.isk/my-claude-code-setup-heres-what-i-learned-d0403b1b1fec

### Q1. What predictable failures did unconfigured Claude Code show, and what was the author's diagnosis?

> [!tip]- Answer
> > Unconfigured Claude Code created a new `enhanced-validation-service.ts` instead of editing the existing file, swallowed exceptions by returning an empty array, claimed "Feature X is complete" with half the logic missing, and flip-flopped to agreement when challenged without verifying anything. The author diagnosed this as a configuration gap rather than a model flaw: an infinitely fast developer with zero knowledge of the stack and conventions simply guesses. That is why the fix was configuring 8 component types totaling 76 components. See [[wiki/01-my-claude-code-setup|My Claude Code Setup — Here's What I Learned]].

### Q2. What belongs in CLAUDE.md, and why must it stay under 300 lines?

> [!tip]- Answer
> > CLAUDE.md is the project brain read first every session, holding only universal items such as the tech stack declaration, package and naming conventions, common commands, and behavioral rules like modifying existing files first with no silent errors. The author first dumped every pattern into a 600+ line file and Claude began ignoring rules unpredictably. Cutting it to under 300 lines of universal rules and moving domain knowledge to skills and slash commands fixed the behavior immediately. See [[wiki/01-my-claude-code-setup|My Claude Code Setup — Here's What I Learned]].

### Q3. How do agents and slash commands differ, and where should domain knowledge live?

> [!tip]- Answer
> > Agents are isolated specialists such as `@java-spring-api` running in a separate context window with their own system prompt, so they do not pollute the main conversation; the author uses Sonnet for fast implementation and review and Opus for deeper security and architectural analysis. Slash commands differ because they only run on explicit trigger for one-time scaffolding or deliberate quality checks like `/scaffold-spring-api`, `/review-code`, and `/audit-security`, with `$ARGUMENTS` making them flexible. Both should only define persona or task flow and reference skills, which are the single source of truth for coding patterns so one skill change propagates everywhere without drift. See [[wiki/01-my-claude-code-setup|My Claude Code Setup — Here's What I Learned]].

### Q4. How does the two-tier skill design save context?

> [!tip]- Answer
> > Skills load on demand when Claude judges them relevant, such as pulling reactive controller, R2DBC, and Resilience4j patterns inside Spring Boot code. The author's first bloated SKILL.md loaded everything at startup and filled the context window within two prompts before any real work. The fix keeps SKILL.md to metadata, description, and activation conditions while real patterns live in `reference/` loaded lazily only for the current task. See [[wiki/01-my-claude-code-setup|My Claude Code Setup — Here's What I Learned]].

### Q5. Why are hooks, rules, and settings.json stronger than prose rules, and what MCP lesson did the author learn?

> [!tip]- Answer
> > Hooks are deterministic shell scripts on lifecycle events that physically block destructive commands, proven when Claude actually dropped QA tables and removed config files during testing, whereas a CLAUDE.md rule can simply be ignored. Rules in `.claude/rules/` load every session for behaviors like verification and surfacing assumptions, and settings.json pre-configures allow, ask, and deny permissions such as allowing `npm` and `mvn` while denying `sudo` and `.env` reads. MCP servers like Context7 ground output in live version-specific docs such as Angular `@if` versus outdated `ngIf`, but each server burns context with tool schemas, so the author cut 12 always-on servers to 3–4 toggled per task. See [[wiki/01-my-claude-code-setup|My Claude Code Setup — Here's What I Learned]].

### Q6. How does the Phase 1 design and architecture workflow turn days of iteration into minutes?

> [!tip]- Answer
> > Phase 1 starts with slash commands that produce concrete iterable artifacts — DDD artifacts, architectural diagrams, API contracts, ADRs, database design, and ERDs — instead of vague conversation. Agents then refine the design by challenging assumptions, finding missing NFRs, normalizing schemas, and proposing database, stack, and deployment topology, while skills silently inject templates, Context7 verifies against live docs, and always-loaded rules enforce no silent failures and verify-before-done. That tight challenge-and-verify loop is what compresses days of back-and-forth into minutes. See [[wiki/02-phase-1-design-architecture|Phase 1: Design & Architecture]].

### Q7. (Evaluation) A team wants to paste every convention into CLAUDE.md and leave all 12 MCP servers always on — what should you recommend?

> [!tip]- Answer
> > Recommend against it: keep CLAUDE.md under 300 lines of universal rules, move domain patterns into lazily loaded skills as the single source of truth referenced by lean agents and slash commands, and toggle only 3–4 MCP servers per task. That preserves context, stops unpredictable rule-ignoring, keeps updates in one place, and still grounds designs in live docs via Context7. Add hooks plus rules and permissions as deterministic guardrails so verification and destructive-command blocking cannot be skipped. See [[wiki/01-my-claude-code-setup|My Claude Code Setup — Here's What I Learned]].
