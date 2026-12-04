> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Create custom subagents - Claude Code Docs

This is vendor reference documentation, not a research paper. It describes how a product behaves; it does not measure whether the behaviour is good. The analysis below separates what the docs *state as fact about the product* from what they *imply about benefits*.

## Claims vs. evidence

- **"Subagents preserve context."** The docs say noisy work stays in a separate window and only a summary returns. This is true by design and checkable. But there is no data on how much context is saved, or on how often summaries lose a detail the main agent needed. The docs themselves admit the cost side: parallel subagents "cost their own tokens" and their results still consume main context.
- **"Control costs by routing tasks to cheaper models like Haiku."** The mechanism is real (the `model` field, `CLAUDE_CODE_SUBAGENT_MODEL`). No numbers are given. Also, a subagent still loads CLAUDE.md and git status unless it is Explore/Plan or sets `omitClaudeMd`, and each one sends its own requests against the same usage limits. Net savings are plausible but unproven.
- **"Enforce constraints by limiting tools."** Partly true, and the docs are honest about the gaps: a `disallowedTools` entry like `Bash(git push *)` removes the whole Bash tool, not just that command; `permissionMode` is ignored in `bypassPermissions`, `acceptEdits` and `auto` main modes; the `skills` field does not limit which skills the subagent may call. The docs say the hook is "a backstop" for the prompt. That candour is a strength.
- **Output scanning for injection (v2.1.210+).** The docs say the final report is scanned and flagged, and explicitly that this is "not a substitute for restricting what a subagent can reach". No detection rates are given, so treat it as a speed bump.
- **Everything is stated as fact, nothing is benchmarked.** There are no latency, cost, quality or failure-rate figures anywhere. Version gates (v2.1.198 to v2.1.281) are the only "evidence" of maturity, and they show a fast-moving surface.

## Genuinely new vs. repackaged

**Genuinely new or non-obvious (worth knowing):**
- Fork subagents that inherit the full conversation and reuse the parent's prompt cache (`/subtask`), which makes a side task cheaper than a fresh subagent.
- Precise, documented model-resolution order, including a force flag, and a fallback chain when an allowlist blocks a model.
- Per-subagent persistent memory in three scopes, with a hard injection limit (first 200 lines or 25KB of `MEMORY.md`).
- Foreground and background subagents resolve to *different* tool sets, so one definition can behave differently depending on how it runs.
- Explicit nesting (depth 3) and concurrency (20) limits, with named environment variables to change them.

**Repackaged (familiar ideas under Claude Code names):**
- "Specialised agent = system prompt + tool allowlist + model" is the standard agent-as-config pattern from any framework.
- Orchestrator-worker with summarised hand-back, parallel research and chained pipelines are well-known multi-agent patterns.
- Scope precedence (managed > CLI > project > user > plugin) is ordinary config layering.
- A PreToolUse hook that blocks with exit code 2 is a guardrail, the same idea as a policy check in front of a tool call.

## Weaknesses and blind spots

- **No guidance on when delegation is worth it.** The only rule is "isolate verbose output, use main thread for iterative work". There is no cost model, break-even point or failure analysis.
- **Delegation is driven by description text.** Claude picks a subagent by matching `description`, and the docs suggest adding "use proactively". That is prompt-level routing with no stated reliability. Wrong or missed delegation is not discussed beyond the 15,000-token description budget warning.
- **Silent failure modes are common.** Misspelled camelCase fields are ignored without error; five frontmatter problems make a file skip silently; duplicate names load "by filesystem read order"; `experimental.cacheTtl` must be nested exactly right. Debugging needs `--debug`.
- **Security story is thin and layered with caveats.** Project hooks need trust, plugins drop `hooks`/`mcpServers`/`permissionMode`, background agents surface permission prompts, and a session-long grant given to a background subagent applies to the *whole session*. This is a real footgun and gets one bullet.
- **Summary loss is unaddressed.** Everything depends on the subagent's final report being accurate. There is no verification pattern, no guidance on hallucinated summaries, and the docs never discuss the quality drop when the parent only sees a compressed result.
- **Heavy version churn.** Behaviour changed repeatedly (model order before v2.1.251, `/fork` renamed to `/subtask`, `/agents` wizard removed). Guidance may age quickly, and the page is a snapshot.
- **Vendor-locked.** All of it is Claude Code specific; portability to other harnesses is not considered.
- The digest says "five moves" but lists six; a minor sign the structure was forced onto a reference page that has no real argument.

## Applicability

Useful as a configuration manual. Not a source of design principles, so pair it with research on context rot and multi-agent evaluation.

**Relevance to my work**

- **AI/ML engineering**
  - Use read-only Explore-style subagents to scan big repos and notebooks, and keep experiment logs out of the main context.
  - Pin `model: haiku` for cheap exploration, a stronger model for review; test this against real usage rather than assuming savings.
  - A `data-scientist` style subagent with scoped tools is a good fit for repeatable analysis tasks.
- **Agentic systems**
  - The patterns (isolate, parallelise, chain), the depth and concurrency limits, and the fork-with-shared-cache idea are directly reusable as design vocabulary for `af` workflows.
  - Compare with `af`/Temporal: subagents are in-session and ephemeral, while `af` gives durable, observable jobs. Use subagents for interactive side tasks, `af` for long unattended work.
  - Treat the final-report scanning and the hook-as-backstop idea as defence in depth, not as guarantees.
- **Elisity data platform**
  - The `db-reader` example (read-only SQL via a PreToolUse hook) maps well to a guarded `athena` query subagent: allow SELECT only, block writes, keep large query output out of the main chat.
  - Caveat: a keyword grep on SQL is crude. It can be bypassed or produce false positives, so real protection must come from read-only IAM/Athena permissions, not the hook.
  - Managed-settings subagents let an organisation ship vetted agents with top priority, which fits company policy needs.
  - Project `.claude/agents/` in version control supports team-shared agents for the data lake repos.

## What this changes

- Move recurring side tasks (log triage, repo search, query validation) into small, single-purpose subagents with minimal tools.
- Keep subagent descriptions short and put detail in the system prompt, to stay under the 15,000-token description budget.
- Pair every prompt-level restriction with enforcement (hooks, `permissions.deny`, cloud-side read-only roles).
- Check `--debug` or `/doctor` after adding agent files, since failures are silent.
- Do not assume subagents save money or improve quality; measure tokens and outcomes on a few real tasks first.
- Be careful granting session-wide permissions from a background subagent prompt.

## Verdict

A solid, honest and detailed reference for configuring a fast-changing feature, with good candour about its own security limits, but zero measurements of benefit and several silent-failure traps. Worth using for context isolation and guarded read-only agents; worth validating cost and quality claims yourself.

**trial**
