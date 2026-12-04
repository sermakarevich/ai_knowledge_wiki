> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# How Claude Code uses prompt caching - Claude Code Docs — X post

## Post

Claude Code re-sends your whole conversation every turn. Caching makes that cheap, but switching model mid-session drops it and one turn costs full price.

Pick model and effort first, /compact between tasks.

The docs give no price for a miss. Do you check yours?

## Long version

Claude Code re-sends your whole conversation every turn. Caching makes that cheap, but switching model mid-session drops it and one turn costs full price.

My take: the idea is old, the Claude Code details are the new part, and they are useful.

- Cache lasts 1 hour only on a subscription within plan usage. API key or extra credits: 5 minutes
- Subagents get 5 minutes even on a subscription
- Editing files or CLAUDE.md keeps the cache; compaction and upgrades do not

So: pick model and effort first, /compact between tasks.

The docs give no price for a miss, so I can't say how much it matters. Do you check yours in /usage?

## Reply

Source: Claude Code Docs (Anthropic), 2026. https://code.claude.com/docs/en/prompt-caching

## Media

none

## Why this angle

The take rests on the critical thinking's line: "the concepts are not new. The operational detail is, and that is the value of the page." The hook is the model-switch miss because it is the most common action that costs money. The no-numbers caveat is in the post because the page gives no price for a miss. Alternative hook: subagents get a 5 minute cache even on a subscription.
