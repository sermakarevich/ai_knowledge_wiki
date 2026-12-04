> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Monitoring - Claude Code Docs — X post

## Post

Claude Code can now report what each session costs, split by model, effort level, main agent vs subagent, and cache reads vs writes.

That makes cost tuning measuring, not guessing. But the dollar figures are estimates, not the bill.

Would you pilot it on one team first?

## Long version

Claude Code can now report what each session costs, split by model, effort level, main agent vs subagent, and cache reads vs writes.

That makes cost tuning measuring, not guessing. But the dollar figures are estimates, not the bill.

What the docs say:
- it exports through OpenTelemetry: 8 metrics, plus events for every prompt, model call and tool run
- prompt text stays hidden unless you switch it on
- before v2.1.214, cost and tokens were inflated by about one extra request, so old data may be wrong

It counts activity (lines, commits, pull requests), not whether the code was any good.

My view: pilot it on one team and compare with the invoice. Would you?

## Reply

Source: Anthropic, Claude Code documentation, "Monitoring", 2026. https://code.claude.com/docs/en/monitoring-usage

## Media

none

## Why this angle

Take rests on: "Cost questions stop being guesses: we can measure per-team and per-model spend and the cache share" and the verdict "trial", with the docs' own caveat that cost is approximate and billing comes from the API provider.
Chose the cost split (model, effort, subagent, cache) over the setup variables because it ties to the cost-lever theme; alternatives: the privacy defaults, or the missing outcome metrics.
