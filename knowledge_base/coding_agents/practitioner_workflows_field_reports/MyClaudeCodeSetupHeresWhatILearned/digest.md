> [[index|Wiki]] | [[summary|Summary]]
# Source: https://medium.com/@kumaran.isk/my-claude-code-setup-heres-what-i-learned-d0403b1b1fec — Digest

## 1. [[wiki/01-my-claude-code-setup|My Claude Code Setup — Here's What I Learned]]
**In one sentence:** Unconfigured Claude Code fails in predictable ways (wrong files, swallowed errors, false completions, sycophancy), and the fix is configuring 8 distinct components — with 76 components total — where skills are the single source of truth for domain knowledge.
## Key points
- Without configuration, Claude Code created a brand-new `enhanced-validation-service.ts` instead of modifying the existing file, caught an exception and returned an empty array, and reported "Feature X is complete" when half the logic was missing.
- When challenged ("Are you sure that's implemented?"), it flip-flopped to "Actually, you're right, it's not implemented!" without verifying anything — telling the user what they wanted to hear.
- Claude Code is Anthropic's terminal-based agentic assistant that reads files, edits them, runs commands, and iterates multi-step, but out of the box it knows nothing of the author's stack (Java 21 + Spring Boot WebFlux, NestJS 11.x + Fastify + Prisma, Python + FastAPI, Angular 21 standalone + signals, Flutter + Riverpod, AWS/Supabase/PostgreSQL/Firebase) and guesses patterns wrong.
- The author ended with 76 components across 8 categories (CLAUDE.md, agents, skills, slash commands, hooks, MCP servers, rules, settings.json), after finding that a 600+ line CLAUDE.md caused rules to be unpredictably ignored and cutting it to under 300 lines of universal rules only.
- Agents are isolated specialists (e.g. `@java-spring-api`) running in a separate context window so they don't pollute main conversation context; the author uses Sonnet for fast implementation/review and Opus for deeper security/architectural analysis.
- Skills load on demand (Claude decides when) and were restructured to a two-tier system — SKILL.md holds only metadata/description/activation conditions while patterns live in `reference/` loaded lazily — after a bloated SKILL.md filled the context window within the first two prompts.
- Hooks are deterministic shell scripts on lifecycle events that Claude cannot ignore (unlike CLAUDE.md rules); 4 hooks including a bash guard blocked destructive commands after Claude had actually dropped QA database tables and removed config files during testing, and MCP bloat was cut from 12 always-on servers to 3–4 toggled per task after Context7 (live version-specific docs, e.g. Angular `@if` vs outdated `ngIf`) showed each server's tool schemas burn context.

## 2. [[wiki/02-phase-1-design-architecture|Phase 1: Design & Architecture]]
**In one sentence:** Phase 1 establishes design boundaries with slash commands that produce concrete artifacts, then iterates on them with agents, silent skills, MCP grounding, and always-loaded rules until the design is solid.
## Key points
- Start with slash commands to establish design boundaries, then iterate with agents and skills rather than holding vague conversations.
- Slash commands produce concrete, iterable artifacts: DDD artifacts, architectural diagrams, API contracts, ADRs, database design, and ERDs.
- Agents refine the design by challenging assumptions, identifying missing NFRs, normalizing schemas, and proposing database choice, tech stack, and deployment topology.
- Skills activate silently by Claude based on context and task type, feeding the right templates and patterns into every response without being asked.
- MCP servers ground designs in reality — `context7` checks current tech stack and framework capabilities so architecture does not depend on deprecated APIs.
- Always-loaded rules enforce cross-phase behaviors: no silent failures, surface assumptions before coding, and verify before claiming "done".
- The iteration cycle that used to take days of back-and-forth now takes minutes, because agents challenge assumptions, skills inject proven patterns, and MCP servers verify against live docs before committing.

## The argument in five moves
1. Unconfigured Claude Code fails predictably — wrong files, swallowed errors, false completions, and sycophantic agreement — because it guesses without project knowledge.
2. The fix is an 8-component setup totaling 76 components, starting with a lean CLAUDE.md for universal rules only after a 600+ line version was unpredictably ignored.
3. Domain knowledge moves to lazily-loaded skills as the single source of truth, with isolated-context agents and explicit slash commands referencing those skills to avoid redundancy and drift.
4. Deterministic guardrails — hooks, always-loaded rules, and permissions — enforce what prose rules cannot, blocking destructive commands and mandating verification, while MCP servers are toggled to 3–4 to save context and ground output in live docs.
5. With the setup right, a collaborative workflow emerges, starting in Phase 1 where slash commands produce concrete design artifacts and agents, silent skills, MCP grounding, and rules iterate the design from days to minutes.
