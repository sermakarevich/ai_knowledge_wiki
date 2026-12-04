> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: How Claude remembers your project - Claude Code Docs

This is vendor documentation, not research. It describes how a product behaves. It does not measure whether the behavior helps. Read it as a reference manual and judge its advice with that in mind.

## Claims vs. evidence

- **"Claude treats memory as context, not enforced configuration."** Strong. The page states this plainly and repeats it, and it points to hooks and managed settings for hard enforcement. The doc backs the claim with a mechanism: CLAUDE.md is delivered as a user message.
- **"Target under 200 lines per CLAUDE.md; longer files reduce adherence."** No evidence given. There is no benchmark, no adherence rate and no ablation. It is a rule of thumb from the vendor. It fits what other work on long context shows (see the Context Rot and Lost in the Middle entries in this knowledge base), but the doc does not cite it.
- **"Imports do not reduce context cost."** Credible and checkable. Imported files load at launch, so they cost the same tokens. This is a useful correction to a common belief that `@imports` save space.
- **"Auto memory loads the first 200 lines or 25KB."** Specific and testable. These are exact limits, so you can verify them. The doc does not say what happens to facts that sit past the cutoff, other than "read on demand".
- **"Auto memory skips anything derivable from code."** Unverifiable from the docs. This is a promise about model judgment. There is no data on how often it saves noise or misses real lessons.
- **"Project-root CLAUDE.md survives /compact."** Mechanical and plausible. It is re-read from disk. The doc admits that nested files and conversation-only instructions do not survive.
- **Version gates** (v2.1.277, v2.1.213, v2.1.234). These are checkable facts. They also show the feature set is still moving fast.

## Genuinely new vs. repackaged

**New or specific to this product:**
- The two-carrier split: human-written CLAUDE.md and Claude-written auto memory, with separate limits and storage.
- Path-scoped rules in `.claude/rules/` with `paths` frontmatter, loaded only when a matching file is touched.
- An approval dialog for imports that point outside the working directory.
- `claudeMdExcludes` and the rule that managed policy files can never be excluded.
- Per-repository auto memory shared across git worktrees.
- The "Project instructions" setting that decides how AGENTS.md and CLAUDE.md combine.

**Repackaged ideas:**
- Layered config (org, user, project, local) is the old dotfile and `.gitconfig` pattern.
- "Keep instructions short and consistent" is standard prompt-engineering advice.
- A markdown index file plus topic files is the Karpathy LLM Wiki pattern, applied to one repo.
- Reading AGENTS.md or symlinking it is interoperability with Cursor, Copilot and others, not a new idea.

## Weaknesses and blind spots

- **No measurements.** The doc gives limits (200 lines, 25KB, 1,000 patterns, 4 MiB) but no numbers on benefit. You cannot tell if a 150-line file beats a 400-line one.
- **Conflict resolution is vague.** For conflicting user and project rules, "Claude may follow either". That is an honest answer, but it means you cannot design a clean override scheme.
- **Instructions are advisory.** Everything except hooks and managed settings can be ignored. The page does not give a way to measure how often this happens.
- **Machine-local auto memory.** It does not sync across machines or cloud environments, and it is not shared with a team. A teammate's Claude never learns what yours learned. This is a real gap for team use.
- **Stale and wrong memory.** The doc says you can edit or delete memory, but it describes no expiry, no staleness check and no provenance. Memory files also skip the `cleanupPeriodDays` sweep, so bad notes live until a human removes them.
- **Security.** Memory is a place where poisoned content could persist. The doc covers the import dialog but says little about prompt injection writing into auto memory. The Cowork exception (imports skipped) hints at unresolved trust issues.
- **Subagent gap.** The main conversation's auto memory does not reach subagents, which matters for multi-agent setups.
- **Silent cutoff.** Content past line 200 of MEMORY.md is simply not loaded. Nothing in the doc says the user gets a warning.
- **Troubleshooting is thin.** "Check /context and be more specific" is the main advice for the most common failure, which is being ignored.

## Applicability

The mechanics apply to anyone running Claude Code daily. The scale limits matter most for large repos and monorepos. The enforcement limits matter most for regulated or security-sensitive work.

**Relevance to my work**

- **AI/ML engineering:**
  - Keep CLAUDE.md under 200 lines in each repo. Put the commands for tests, linters and data paths there, because those are the things that get retyped.
  - Move long procedures (notebook conventions, eval runs) into skills or path-scoped rules, e.g. one rule for `notebooks/**`.
  - The adherence claim is worth testing myself. I can use `jev` or a small eval to compare short vs. long CLAUDE.md files on the same task.
- **Agentic systems:**
  - Memory is context, not policy. Anything that must happen (never touch prod, always run a check) goes in a hook or managed settings.
  - Auto memory does not reach subagents, so `af` jobs and subagents need their instructions passed in the prompt or in a project CLAUDE.md.
  - Auto memory is machine-local. Headless or cloud runs will not see it.
  - The index-plus-topic-files layout matches my own `~/ai` knowledge base. I can compare the two designs.
- **Elisity data platform:**
  - The managed CLAUDE.md fits org-wide rules, such as the KB-first rule and data-handling rules. It cannot be excluded locally, but it is still guidance, so pair it with managed settings for real enforcement.
  - For data lake and Athena work, rules scoped by path can hold schema notes and query conventions without loading them for every task.
  - Do not let auto memory store customer data, credentials or tenant details. It is plain text on a laptop with no expiry.
  - Because my global CLAUDE.md already imports a shared harness file, check that the import path does not trigger the external-import dialog in new projects.

## What this changes

- I should audit my CLAUDE.md files for length and for items that are really hooks or skills.
- I should treat `/memory` and `/context` as routine checks, not last-resort debugging.
- I should review `~/.claude/projects/*/memory/` now and then, and promote the good notes into the knowledge base or CLAUDE.md. Cross-machine and team sharing has to go through git-tracked files, not auto memory.
- I should stop expecting imports to save tokens.
- The knowledge base should record the claim-vs-evidence gap: the page gives limits but no adherence data.

## Verdict

A clear, accurate and useful reference for how Claude Code loads context. It is weak as evidence: the best-practice advice rests on the vendor's say-so, and the main risks (stale memory, injection, no team sharing, no enforcement) are only touched on. The practical value is high and the cost of trying it is low.

**adopt**
