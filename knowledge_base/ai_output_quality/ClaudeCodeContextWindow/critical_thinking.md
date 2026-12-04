> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Explore the context window - Claude Code Docs

This is vendor documentation, not research. It describes how Claude Code behaves, and it makes no claim about whether that behavior is good. The analysis below treats it as a spec to be checked, not an argument to be judged.

## Claims vs. evidence

| Claim | Evidence in the page | Assessment |
|---|---|---|
| Startup content (CLAUDE.md, auto memory, MCP tool names, skill descriptions) loads before you type | Interactive timeline with "representative token counts" | Plausible and checkable with `/context`, but the page's own numbers are illustrative, not measured |
| After compaction, root CLAUDE.md, unscoped rules, auto memory and the plan are re-injected from disk | A table of 12 mechanisms | Stated as fact, no test or source. First-party, so authoritative about intent, but not independently verified |
| Up to five files are re-read, most recent first; files over 5,000 tokens come back as a path only | Prose and table | Specific and falsifiable. Only the vendor can confirm it, and it can change between versions |
| Skill bodies are capped at 5,000 tokens each and 25,000 total, oldest dropped first | Prose | Specific numbers, but no rationale. Why 5k and 25k is not explained |
| A subagent keeps large reads out of your window; only a summary and a small trailer come back | Timeline | Mechanism is clear. The size of "small" is never given |
| `/compact <focus>` keeps what you choose "rather than what the automatic pass guesses" | One example, `focus on the auth bug fix` | Reasonable, but no evidence the focus instruction beats the automatic pass |
| "Clear between tasks" because old conversation "costs tokens on every message" | One sentence | True as a cost statement, and it links to a separate prompt-caching page for the details |

Overall: the page is concrete and falsifiable, which is its strength. What it lacks is any measurement of quality. It never says how much a summary loses, or how often compaction drops something that mattered.

## Genuinely new vs. repackaged

**Genuinely new (useful detail, hard to guess):**
- The exact post-compaction survival table, including the split between "re-injected from disk", "reloaded on demand" and "summarized away".
- The consequence for `paths:` rules and nested CLAUDE.md: they enter message history when triggered, so compaction can erase them. The fix is to drop `paths:` or move the rule to root CLAUDE.md.
- Hook-added context is summarized with everything else. SessionStart hooks that match the compact source run again.
- The skill caps (5,000 / 25,000) and the "truncation keeps the start" rule.
- Since v2.1.198 the summarization request inherits the session's thinking configuration.

**Repackaged (already known to anyone who uses the tool):**
- "The context window is everything the model knows." This is standard LLM knowledge.
- Use subagents to isolate reads, `/clear` between tasks, keep CLAUDE.md short. All of this appears in the best-practices pages it links to.
- The 1M-window model list is a reference table that will date quickly.

## Weaknesses and blind spots

1. **No quality data.** Nothing on summary fidelity, on what is lost, or on how performance changes as the window fills. The page assumes compaction is safe and only explains the mechanics.
2. **No cost or latency numbers.** Compaction is an extra model call. The page does not say what it costs, or that it invalidates the cached prefix. It points to prompt caching but does not quantify.
3. **The numbers are "representative".** The timeline is a picture, not a measurement. A reader may take the sizes as typical.
4. **Version-fragile.** Caps, the file count, and thresholds are implementation details tied to v2.1.198 and later. Nothing promises they stay stable.
5. **Hidden threshold.** The auto-compact point "depends on model and configuration". The page defers to other docs, so the one number users most want is not here.
6. **Silent loss is not addressed.** Hook context and path-scoped rules vanish into the summary with no warning. The page documents it but gives no way to detect it beyond re-running `/context`.
7. **No failure cases.** No example of a compaction going wrong, no guidance on verifying that instructions survived.
8. **Skill truncation is blunt.** Keeping only the start of a file rewards a particular authoring style but gives no signal when truncation happened.
9. **Vendor framing.** Everything is shown from the tool's side. There is no comparison to other agents' memory handling.

## Applicability

The page is most useful as a checklist for anyone who writes persistent instructions (CLAUDE.md, rules, skills, hooks) and needs to know which of them survive a long session.

**Relevance to my work**
- **AI/ML engineering:**
  - Treat context as a budget. Put must-keep rules in root CLAUDE.md, not in `paths:` rules.
  - Put the key instructions at the top of any SKILL.md, because truncation keeps the head.
  - Use `/compact <focus>` before a long new task, and `/clear` between unrelated ones.
- **Agentic systems:**
  - The subagent pattern (separate window, summary only returned) is the same design as the `af` job-per-subtask approach. Use it to keep large file reads out of the orchestrating session.
  - A lesson for our own agents: if a job's instructions are injected mid-session by a hook or a path trigger, they can be lost at summarization. Re-inject them from a stable source on each step.
  - Background subagents keep running through compaction, and Claude is reminded they exist. That is a useful pattern for long-running work.
- **Elisity data platform:**
  - Large Athena result sets or log dumps read into the main session count against the window. Delegate them to a subagent with a specific question and bring back only the answer.
  - Elisity-specific rules (data-lake schemas, query conventions) belong in root CLAUDE.md or an unscoped rule, so they persist after compaction.
  - Our global CLAUDE.md already imports a harness file. Check with `/context` how large that startup load is.

## What this changes

- Audit existing `paths:`-scoped rules. Any that must hold through a long session should move to unscoped rules or root CLAUDE.md.
- Review our SKILL.md files for the 5,000-token cap and move critical instructions to the top.
- Add a habit: run `/context` before a long task and after compaction, to see what survived.
- Do not rely on hook-added context persisting. Use SessionStart hooks that match the compact source if it must come back.
- Consider `/autocompact <tokens>` for long agentic runs, so compaction happens earlier and on our terms rather than at an unknown default.
- Candidate for the knowledge base: a short note on the survival table, since it is the most reusable part of the page.

## Verdict

A precise, trustworthy reference for what Claude Code does with context. It is not evidence about how well that works. Its value is in the specifics (survival table, caps, `paths:` pitfall), which are cheap to act on and directly change how we write rules and skills. Its limits are the lack of quality, cost and failure data, and the risk that details change with the version.

**adopt**
