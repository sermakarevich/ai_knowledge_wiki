---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Manage costs effectively - Claude Code Docs

### Q1. Roughly what does Claude Code cost per developer per active day, and why does the page suggest a pilot?
> [!tip]- Answer
> The average is about $13 per developer per active day, or $150-250 per month, and 90% of users stay below $30 per active day. Cost varies with model, codebase size and usage patterns, so a small pilot gives you a baseline for your own team. See [[wiki/01-tracking-and-reducing-costs|Tracking and Reducing Costs]].

### Q2. Where does the dollar figure in /usage come from, and which source is authoritative?
> [!tip]- Answer
> It is computed locally from token counts at list price, unless an admin sets a `modelPricing` managed setting. It is only an estimate, and the Claude Console Usage page is authoritative. Totals also reset on /clear (since v2.1.211). See [[wiki/01-tracking-and-reducing-costs|Tracking and Reducing Costs]].

### Q3. What does the "Prompt cache (main)" line in /usage tell you, and what does it not cover?
> [!tip]- Answer
> It shows request count, share of input tokens read from cache, misses, expected rebuilds (compaction or tool-result clearing), and whether the cache is warm or cold with its TTL. It covers the main conversation only, not subagents. See [[wiki/01-tracking-and-reducing-costs|Tracking and Reducing Costs]].

### Q4. Your company runs Claude Code on Amazon Bedrock and wants per-user cost numbers. What are the options and why?
> [!tip]- Answer
> Claude Code does not send cloud metrics back to Anthropic, so the analytics dashboards and Analytics API do not cover that usage. Use OpenTelemetry, a self-hosted Claude apps gateway, or an LLM gateway such as LiteLLM. OpenTelemetry works on every setup and streams per-user metrics in near real time. See [[wiki/01-tracking-and-reducing-costs|Tracking and Reducing Costs]].

### Q5. Why does a one-line question late in an all-day session still use a lot of your limit, and what else makes long sessions climb?
> [!tip]- Answer
> The full conversation is sent with every request, and cached history is still re-read at the cached rate. Cache misses after a break longer than the cache lifetime reprocess everything. Idle triggers (scheduled tasks, cross-session messages, goal check-ins, subagents, teammates) each resend full context. See [[wiki/02-compaction-and-advanced-token-tuning|Compaction and Advanced Token Tuning]].

### Q6. What is the cache lifetime in each billing situation, and how does it affect costs after a break?
> [!tip]- Answer
> It is one hour on a subscription, five minutes once drawing on usage credits, and five minutes by default on an API key or cloud provider. The first message after a break longer than that reprocesses the full context. See [[wiki/02-compaction-and-advanced-token-tuning|Compaction and Advanced Token Tuning]].

### Q7. How do extended thinking and agent teams act as hidden cost multipliers, and what can you do about each?
> [!tip]- Answer
> Thinking tokens are billed as output tokens, with budgets up to tens of thousands per request. Lower them with `/effort`, `/model`, `/config` or `MAX_THINKING_TOKENS=8000` on fixed-budget models (not possible to turn off on Opus 5.5, Sonnet 5.5 or Fable). Agent teams use about 7x more tokens in plan mode because each teammate has its own context window, so use Sonnet, keep teams small and shut teammates down. See [[wiki/02-compaction-and-advanced-token-tuning|Compaction and Advanced Token Tuning]] and [[wiki/01-tracking-and-reducing-costs|Tracking and Reducing Costs]].

### Q8. Your team's API bill is unexpectedly high and you can change only two habits first. Which would you pick, and why is this a sound recommendation?
> [!tip]- Answer
> Clear between unrelated tasks and match the model to the job (Sonnet by default, Opus only for hard reasoning). The page names long never-cleared sessions and Opus left as the default as the usual causes. Token cost scales with context size, so stale context taxes every later message, whereas /clear is free and /compact is itself a large request on big contexts. See [[wiki/01-tracking-and-reducing-costs|Tracking and Reducing Costs]] and [[wiki/02-compaction-and-advanced-token-tuning|Compaction and Advanced Token Tuning]].
