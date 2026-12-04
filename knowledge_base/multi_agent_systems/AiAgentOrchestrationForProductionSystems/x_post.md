> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# AI agent orchestration for production systems — X post

## Post

Interesting read on agent orchestration from Redis, the database maker suggesting shipping is state and messaging.
Stay single-agent unless >50% faster after coordination cost. I keep the gates; vendor numbers unreproduced.
When did agents earn their keep?
https://redis.io/blog/ai-agent-orchestration/

## Long version

Interesting read on agent orchestration from Redis, the database maker suggesting shipping is state and messaging.
Stay single-agent unless >50% faster after coordination cost. I keep the gates; vendor numbers unreproduced. The 4 gates matter more than the 6-pattern list for me.
Patterns cover central, peer-to-peer, event-driven, concurrent, sequential and planner-led work, trading governance, scale and fault tolerance.
Go multi-agent only when:
- context overflows one window
- >50% latency win after coordination cost
- 3+ domains need conflicting goals
- task needs negotiating views
Retrieval eats 40-50% of run time, so split sliding-window short-term from vector long-term memory, for lookup by meaning, with summarization to cut cost. Teams stitch 5-8 tools; count yours before buying one bundle.
Vendor multipliers here are claimed, not reproduced, so trial one pattern with tracing and publish measured latency, cost and quality.
When did agents earn their keep?
https://redis.io/blog/ai-agent-orchestration/

## Reply

Redis Blog — AI agent orchestration for production systems

## Media

none

## Why this angle

Source says orchestration (discovery, shared state, workflow execution) decides whether multi-agent systems ship, carried by "shipping is state and messaging".
Chose the 4 gates (context overflow, >50% win after coordination cost, 3+ conflicting domains, negotiation) over the 100%/80x/140x/70% multipliers because critical_thinking.md flags those as unreproduced with no task, baseline or workload: "Keep the patterns, gates, and infrastructure checklist; discard the numbers until independently verified".
Kept retrieval 40-50% of run time and 5-8-tool sprawl as directionally credible support, per the digest, to carry the single-agent-first take.
