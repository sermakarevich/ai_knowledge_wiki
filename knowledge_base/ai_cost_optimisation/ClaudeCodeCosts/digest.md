> [[index|Wiki]] | [[summary|Summary]]

# Manage costs effectively - Claude Code Docs — Digest

## 1. [[wiki/01-tracking-and-reducing-costs|Tracking and Reducing Claude Code Costs]]

**In one sentence:** Claude Code bills by API token consumption (about $13 per developer per active day), so you track spend with /usage, OpenTelemetry and admin dashboards, cap it per organization setup, and cut it by keeping context small (clear between tasks, compact, right-size agent teams).

- Average enterprise cost is around $13 per developer per active day and $150-250 per developer per month, with costs below $30 per active day for 90% of users; start with a small pilot to set a baseline.
- /usage shows a Session block with a dollar figure computed locally from token counts at list price (unless a `modelPricing` managed setting is in effect); it is an estimate, and the Claude Console Usage page is authoritative. Totals reset on /clear (since v2.1.211).
- Since v2.1.251 the Session block adds a "Prompt cache (main)" line: request count, share of input tokens from cache, misses, expected rebuilds (compaction or tool-result clearing), and warm/cold state with TTL. It covers the main conversation only, not subagents.
- Spend controls depend on setup: Teams/Enterprise use seat allowances (rolling five-hour and weekly windows) plus usage-credit spend limits; the Console uses workspace spend limits; Bedrock, Google Cloud's Agent Platform and Foundry use cloud billing and budgets, with OpenTelemetry or an LLM gateway for per-user numbers.
- Recommended per-user rate limits fall as team size grows: 200k-300k TPM and 5-7 RPM for 1-5 users, down to 10k-15k TPM and 0.25-0.35 RPM for 500+ users.
- Agent team token use is roughly proportional to team size, because each teammate has its own context window; use Sonnet for teammates, keep teams small, keep spawn prompts focused, and shut teammates down when done.
- Token costs scale with context size; prompt caching and auto-compaction help automatically, and the highest-impact habits are clearing between unrelated tasks and matching the model to the job.
- Unexpectedly high API or cloud spend usually traces to long sessions that were never cleared or to Opus left as the default model.

## 2. [[wiki/02-compaction-and-advanced-token-tuning|Compaction and Advanced Token Tuning]]

**In one sentence:** Claude Code costs fall when you pick cheaper models, keep context small (fewer MCP tools, lean CLAUDE.md, hooks, skills, subagents), give specific prompts with verification targets, and understand that long idle sessions keep re-sending the full context on every request.

- Sonnet handles most coding tasks at lower cost than Opus; a switch to Opus also applies to subagents that inherit the session model, and simple subagents can use `model: haiku`.
- MCP tool definitions are deferred by default (only names and server instructions enter context); CLI tools like `gh`, `aws`, `gcloud`, `sentry-cli` are still more context-efficient because they add no per-tool listing.
- A PreToolUse hook can filter a 10,000-line log down to matching lines, cutting context "from tens of thousands of tokens to hundreds"; skills load on demand, so move specialized CLAUDE.md instructions into them and keep CLAUDE.md under 200 lines.
- Extended thinking is on by default and billed as output tokens (budget can be tens of thousands of tokens per request); lower it with `/effort`, `/model`, `/config`, or `MAX_THINKING_TOKENS=8000` on fixed-budget models. It cannot be turned off on Opus 5.5, Sonnet 5.5, or Fable models.
- Agent teams use about 7x more tokens than standard sessions when teammates run in plan mode, since each teammate has its own context window.
- Background usage is small (typically under $0.04 per session), but long sessions climb because the full conversation is sent with every request, cache misses reprocess everything, and idle triggers (scheduled tasks, cross-session messages, goal check-ins, subagents, teammates) each resend full context.
- Cache lifetime is one hour on a subscription, five minutes once drawing on usage credits, and five minutes by default on an API key or cloud provider.
- `/compact` itself reads the whole conversation it summarizes, so compacting a large context is a large request; `/clear` costs nothing.

## The argument in five moves

1. Claude Code is billed by token consumption, averaging about $13 per developer per active day, so cost is a measurable quantity worth baselining with a pilot.
2. Measurement comes first: /usage gives a local list-price estimate and prompt cache statistics, while OpenTelemetry, admin dashboards and the Console give authoritative or per-user numbers depending on setup.
3. Spend is capped at the organization level through seat allowances, workspace spend limits, cloud budgets and per-user rate limits that shrink as teams grow.
4. Because token cost scales with context size, the biggest savings come from keeping context small: clear between tasks, choose Sonnet over Opus, trim MCP servers and CLAUDE.md, and offload work to hooks, skills and subagents.
5. Hidden multipliers (extended thinking billed as output, agent teams at about 7x, and idle triggers that resend the full context) explain why long sessions climb.
6. Cache lifetime and the cost of /compact versus the free /clear tie it together: specific prompts, plan mode and verification targets keep sessions short, and short, cleared sessions keep the bill low.
