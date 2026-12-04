> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Prompt caching - Claude Platform Docs — X post

## Post

Claude's prompt cache: reading a repeated prompt start costs 0.1x the normal input price, saving it costs 1.25x. One reuse already pays back: 1.35x vs 2x for two uncached calls (my arithmetic).

The docs show no measured savings. Do you track your hit rate?

## Long version

Claude's prompt cache: reading a repeated prompt start costs 0.1x the normal input price. Saving it costs 1.25x for a 5-minute memory, 2x for a 1-hour one.

Do the math and one reuse already pays back the 5-minute write: 1.25 + 0.1 = 1.35x, against 2x for two uncached calls. The 1-hour write needs about two reuses: 2.1x vs 3x. The docs give the prices but never state this break-even; that part is my arithmetic.

What the docs do not give: one measured saving, hit rate or speed number. And if the prompt is under the minimum (512 to 4,096 tokens by model), nothing is cached and you get no error.

So the cost is clear and the payoff is yours to measure. Do you track your cache hit rate?

## Reply

Source: Anthropic, Claude Platform Docs, 2026 — https://platform.claude.com/docs/en/build-with-claude/prompt-caching

## Media

none

## Why this angle

Rests on: "The docs give the prices but never state this break-even, so the reader has to work it out" and "There is not one measured saving, hit rate or latency figure" (critical_thinking.md). I chose the break-even because it is the most useful number; the alternative hooks are automatic caching or the silent minimum-length failure.
