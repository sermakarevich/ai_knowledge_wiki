> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tracking and Reducing Claude Code Costs

**In one sentence:** Claude Code bills by API token consumption (about $13 per developer per active day), so you track spend with /usage, OpenTelemetry and admin dashboards, cap it per organization setup, and cut it by keeping context small (clear between tasks, compact, right-size agent teams).

## Key points
- Average enterprise cost is around $13 per developer per active day and $150-250 per developer per month, with costs below $30 per active day for 90% of users; start with a small pilot to set a baseline.
- /usage shows a Session block with a dollar figure computed locally from token counts at list price (unless a `modelPricing` managed setting is in effect); it is an estimate, and the Claude Console Usage page is authoritative. Totals reset on /clear (since v2.1.211).
- Since v2.1.251 the Session block adds a "Prompt cache (main)" line: request count, share of input tokens from cache, misses, expected rebuilds (compaction or tool-result clearing), and warm/cold state with TTL. It covers the main conversation only, not subagents.
- Spend controls depend on setup: Teams/Enterprise use seat allowances (rolling five-hour and weekly windows) plus usage-credit spend limits; the Console uses workspace spend limits; Bedrock, Google Cloud's Agent Platform and Foundry use cloud billing and budgets, with OpenTelemetry or an LLM gateway for per-user numbers.
- Recommended per-user rate limits fall as team size grows: 200k-300k TPM and 5-7 RPM for 1-5 users, down to 10k-15k TPM and 0.25-0.35 RPM for 500+ users.
- Agent team token use is roughly proportional to team size, because each teammate has its own context window; use Sonnet for teammates, keep teams small, keep spawn prompts focused, and shut teammates down when done.
- Token costs scale with context size; prompt caching and auto-compaction help automatically, and the highest-impact habits are clearing between unrelated tasks and matching the model to the job.
- Unexpectedly high API or cloud spend usually traces to long sessions that were never cleared or to Opus left as the default model.

---

## Documentation Index
The page points to the complete index at `/docs/llms.txt`. Claude Code "charges by API token consumption"; subscription plan pricing (Pro, Max, Team, Enterprise) is at claude.com/pricing. The page covers tracking costs, managing costs for an organization, and reducing token usage.

Per-developer cost varies with model selection, codebase size, and usage patterns such as running multiple instances or automation.

| Metric | Value |
|---|---|
| Average per developer per active day | ~$13 |
| Average per developer per month | $150-250 |
| Per active day for 90% of users | below $30 |

## Track your costs

### Using the /usage command
- The Session block is intended for API users. Max and Pro subscribers have usage included, so the session cost figure is not relevant for billing; they see plan usage bars, activity stats, and a usage breakdown.
- The dollar figure is computed locally from token counts at list price, unless an administrator sets a `modelPricing` table in managed settings; then the Total cost line carries the note "at your organization's configured rates".
- Example output:

```
Total cost:            $0.55
Total duration (API):  6m 20s
Total duration (wall): 6h 33m 10s
Total code changes:    0 lines added, 0 lines removed
Usage by model:
   claude-sonnet-4-6:  1.2k input, 5.3k output, 940.0k cache read, 50.0k cache write ($0.55)
```

- Totals reset when /clear starts a new session. Before v2.1.211 they accumulated across /clear for the lifetime of the process.
- For responses billed at the 1.1× data residency rate, the list price of that response's tokens is multiplied by 1.1 in the session figure, the status line cost field, and `--max-budget-usd`.

### Prompt cache statistics (v2.1.251+)
Example line:

`Prompt cache (main):   14 requests · 91% of input tokens from cache · 2 misses (last 6m 10s ago, 310.2k tokens re-cached) · 1 expected rebuild (compaction or tool-result clearing) · warm (1h TTL, last activity 40s ago)`

| Part | Meaning |
|---|---|
| Misses | Requests that re-processed content the cache already held, with time of last miss and tokens written back. A likely cause (e.g. "tool definitions changed") is named when identifiable (v2.1.260+). |
| Expected rebuilds | Misses caused by Claude Code itself rewriting the conversation (compaction or clearing old tool results). Shown only after at least one has happened. |
| Warm or cold | Whether the cached prefix is within its lifetime, with TTL; when cold, shows idle time. Ends with "no prompt caching reported by the API" if no response reported cache tokens. |

Counts come from the API's cache token fields, so it works on every provider and gateway. Status line scripts can read the same numbers from the `prompt_cache` object.

### Plan usage breakdown
On Pro, Max, Team, or Enterprise, /usage also shows:
- **Attribution:** recent usage attributed to skills, subagents, plugins, and individual MCP servers, as a percentage of total. An MCP server's share counts only requests that consumed one of its tool results (fixed in v2.1.222; before, every request after one call was attributed to it).
- **Behavior flags:** behaviors such as long context or cache misses, flagged when one accounts for 10% or more of recent usage.
- **Loops:** rows for the heaviest /loop or scheduled tasks, ordered by total tokens, with frequency, run count, total and per-run tokens, and last run (v2.1.242+). Rows are keyed by the task's prompt.

Press d or w to switch between last 24 hours and last 7 days. Figures are approximate, from local session history on this machine only. The VS Code extension shows attribution and flags in the Account & usage dialog without Loops.

### Check your usage-credits spend
- **Pro and Max:** spend for the current month against your monthly spend limit; shows "Unlimited" with no spend figure when no limit is set.
- **Team and Enterprise:** your own monthly spend against any limit that applies to you; organization-wide limits do not appear. No row while usage credits are off for you.
- With a spend limit, the row shows 0% until you first spend credits. Before v2.1.236 it showed only on Pro and Max, and was hidden until spend.

### When the usage request fails
If the usage endpoint is rate limited, /usage shows the last bars loaded within the past 60 minutes with a "Showing last-known usage" note; press r to retry. With no snapshot in 60 minutes, it reports the rate limit and offers the same retry.

### Analyze your usage patterns
- /insights writes an HTML report on how you work (what you work on, friction points such as misunderstood requests or buggy code, suggestions). One run analyzes up to 200 unseen sessions and skips very short ones; the header shows e.g. "200 sessions (412 total)".
- It can estimate how many permission prompts auto mode could have handled.
- Reports are written to `~/.claude/usage-data/report.html` with timestamped copies; files older than `cleanupPeriodDays` (30 by default) are removed at startup.
- Works on any plan and provider; its tokens count against your plan or API usage. Other devices and claude.ai sessions are excluded.

### Add usage credits to your subscription
Usage credits let you keep working past your plan's limit. Run /usage-credits after signing in via /login with a claude.ai subscription (not available with API key authentication; v2.1.248+ for self-serve Enterprise, Enterprise trials, and AWS Marketplace-billed Enterprise).

| Your role | What /usage-credits does |
|---|---|
| Pro or Max subscriber | Opens Settings > Usage on claude.ai: turn credits on/off, see balance, this month's spend, monthly spend limit |
| Team or Enterprise member with billing access | Opens Organization settings > Usage |
| Team or Enterprise member without billing access | Asks you to confirm, then sends a request to org admins (confirmation added in v2.1.211) |

- The confirmation appears only in interactive sessions; with `-p` and from Remote Control, no request is sent.
- A repeat run while a request is pending reports it was already sent; after an admin dismisses it, a new one can be sent (v2.1.222+).
- On Pro and Max, hitting the spend limit with credits available prompts you to raise or remove the limit in the CLI.

## Manage costs for your organization
On Teams and Enterprise, usage draws from each member's seat allowance; on the Console and cloud providers it is billed per token to the organization. Mixed sign-in methods are metered per the method each developer used.

| Your setup | See spend | Cap spend | Per-user reporting |
|---|---|---|---|
| Claude for Teams or Enterprise | Spend report in org analytics | Spend limits in admin settings | Spend report CSV; Enterprise Analytics API on Enterprise |
| Claude Console (API) | Console usage page | Workspace spend limits | Console dashboard, Claude Code Analytics API |
| Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry | Your cloud billing console | Your cloud's budget controls | OpenTelemetry or an LLM gateway |

"OpenTelemetry export works on every setup and is the only option that streams per-user token and cost metrics into your own observability stack in near real time."

### Report spend at your contracted rates
- By default every cost figure uses list price, so /usage, the status line, and OpenTelemetry may not match a contracted bill. Set the `modelPricing` managed setting (v2.1.242+) to your rates; it changes what Claude Code reports, not what Anthropic charges.
- Steps: (1) take per-million-token rates from your contract (not fetched from the Console; update when the contract changes); (2) set `multiplier` below 1 for a flat discount or above 1 for a markup (v2.1.271+), and/or list each model's four per-token rates under `overrides`; (3) deploy via server-managed settings, MDM policy, managed-settings.json, or a policy helper. The key is ignored in user, project, and local settings and in `--settings`.
- Verify with /usage: Total cost carries the note "at your organization's configured rates". Figures remain estimates, not an invoice; /model picker prices stay at list.

### Claude for Teams and Enterprise
- Usage draws from a per-seat allowance resetting on a rolling five-hour window and a weekly window, shared with Claude chat and Cowork; size depends on seat tier (Standard or Premium). Controls are in the claude.ai admin console.
- **See spend:** org analytics spend report, per user and model, CSV export, updated daily; covers usage-credit spend only (usage inside the allowance isn't metered in dollars).
- **See adoption:** analytics dashboard with daily active users, sessions, contribution metrics.
- **Cap spend:** the seat allowance is the default ceiling; turn on usage credits and set limits at organization, group, or member level.
- **Per-user numbers:** Enterprise Analytics API (key with `read:analytics` scope, created by a Primary Owner at claude.ai/analytics/api-keys); on Teams, export the spend report CSV.
- The Claude Enterprise consumption guide is the admin planning reference. "Budget more for a coding seat than a chat seat: each Claude Code turn carries file contents, tool calls, and multi-step reasoning, so one debugging session can consume more than a day of chat."

### Claude Console
- Spend is managed through workspaces: workspace spend limits and Console cost reporting.
- A workspace called "Claude Code" is created automatically on first authentication; you cannot create API keys for it. Its traffic counts toward the organization's API rate limits; set a workspace rate limit on its Limits page to protect other production workloads.
- Per-user reporting: Console dashboard (spend and accepted lines per member) and the Claude Code Analytics API (same daily metrics, with an Admin API key).

#### Rate limit recommendations

| Team size | TPM per user | RPM per user |
|---|---|---|
| 1-5 users | 200k-300k | 5-7 |
| 5-20 users | 100k-150k | 2.5-3.5 |
| 20-50 users | 50k-75k | 1.25-1.75 |
| 50-100 users | 25k-35k | 0.62-0.87 |
| 100-500 users | 15k-20k | 0.37-0.47 |
| 500+ users | 10k-15k | 0.25-0.35 |

- Example: 200 users at 20k TPM each = 4 million total TPM.
- TPM per user falls with team size because fewer users use Claude Code concurrently in larger organizations. Limits apply at the organization level, so individuals can temporarily exceed their share. Live training sessions with large groups may need higher allocations.

### Cloud providers
On Bedrock, Google Cloud's Agent Platform, and Foundry, billing is per token to your cloud account and controls live in the cloud billing console. Claude Code does not send cloud metrics back to Anthropic, so the analytics dashboards and Claude Code Analytics API do not cover this usage. Three options for per-user attribution:
1. **OpenTelemetry:** per-user token counts, costs, and tool activity regardless of provider.
2. **A Claude apps gateway:** self-hosted; per-user attribution, OTLP metrics, and per-user spend limits.
3. **An LLM gateway:** a proxy tracking spend per key; several large enterprises reported using LiteLLM (unaffiliated with Anthropic, not audited for security).

### When a developer asks about a limit
- **"You've hit your session limit" / "weekly limit":** a seat-based window shared across all models, so /model cannot restore access. After a model-specific "Opus limit" or "Sonnet limit" message, switching to a model outside that family does keep the developer working. Options: /usage-credits to request more (if credits are on); on v2.1.234+, wait and auto-continue after the reset (control with `autoContinueAtUsageLimit` in managed settings).
- **"individual spend limit", "org's monthly spend limit", "team's shared budget":** the request would bill to usage credits that hit a limit. Raise the named limit in Organization settings > Usage, or wait for the plan reset time if one is named.
- **Spend limit from a Claude apps gateway:** the developer passed a cap on your self-hosted gateway; requests are blocked until the period resets or the cap is raised.
- **Context or auto-compact warning:** not a usage limit; the conversation is near the auto-compact window, where older history is summarized. Point the developer at reduce token usage.
- **Unexpectedly high API or cloud spend:** usually long sessions never cleared, or Opus left as the default model. Highest-impact habits: clear between unrelated tasks and match the model to the job.

### Agent team token costs
Agent teams spawn multiple Claude Code instances, each with its own context window; usage scales with active teammates and how long each runs.
- Use Sonnet for teammates (balances capability and cost for coordination).
- Keep teams small; usage is roughly proportional to team size.
- Keep spawn prompts focused: teammates auto-load CLAUDE.md, MCP servers, and skills, and everything in the spawn prompt adds to context from the start.
- Shut down teammates when done; each active one keeps consuming tokens until it exits or the session ends.
- Disabled by default; enable with `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in settings.json or the environment.

## Reduce token usage
"Token costs scale with context size: the more context Claude processes, the more tokens you use." Claude Code automatically optimizes via prompt caching (cheaper repeated content like system prompts) and auto-compaction (summarizes history near context limits).

### Manage context proactively
- Use /usage to check token usage, or configure the status line to show it continuously.
- **Clear between tasks:** /clear when switching to unrelated work; "Stale context wastes tokens on every subsequent message." Use /rename before clearing, then /resume to return.
- **Add custom compaction instructions:** e.g. `/compact Focus on code samples and API usage`; compaction behavior can also be customized in the project-root CLAUDE.md (the chunk ends here, before the example).

**Covers:** Documentation Index through the start of "Manage context proactively" under "Reduce token usage" (chunk ends at the CLAUDE.md compaction-customization lead-in).
