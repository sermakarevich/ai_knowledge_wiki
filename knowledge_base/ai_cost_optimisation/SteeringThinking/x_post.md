> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Steering thinking - Claude Platform Docs — X post

## Post

Changing Claude's effort setting mid-conversation silently kills your prompt cache.

Anthropic's demo: effort medium to low, and 3,546 cached tokens are written again, 0 read.

Pin one effort per session. Steer single turns with a phrase.

Do you log thinking tokens?

## Long version

Changing Claude's effort setting mid-conversation silently kills your prompt cache.

Anthropic's own demo: 3,546 tokens read from cache, then after switching effort medium to low, 3,546 written again and 0 read. Effort is part of the cache key.

My take: pin one effort per session. To vary thinking on one turn, add a phrase like "Answer directly without deliberating." to the newest message. Earlier cache stays intact.

Also: there is no thinking budget now. max_tokens is a hard cap per request, effort is only soft guidance, and thinking is billed as output tokens even when hidden.

Caveat: one run, one model, and the page gives no numbers on how much each effort level thinks.

Do you log thinking tokens?

## Reply

Source: Anthropic, Claude Platform Docs, 2026. https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost

## Media

none

## Why this angle

Hook is the cache demo, the one measured number on the page (3,546 tokens read became 3,546 written after medium to low). The take rests on critical_thinking.md: "Never change effort mid-conversation. Pin one effort per session" and per-message phrases as the cache-safe way to vary thinking.
Left out: the billing details and max_tokens sizing (in the long version only); pick those if you prefer a cost angle over a cache angle.
