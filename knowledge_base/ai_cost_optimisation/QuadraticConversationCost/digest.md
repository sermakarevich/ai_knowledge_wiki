> [[index|Wiki]] | [[summary|Summary]]

# The Quadratic Cost of a Conversation: Why AI Chat Spend Grows Superlinearly — Digest

## 1. [[wiki/01-the-math-nobody-puts-in-the-pitch-deck|The Math Nobody Puts in the Pitch Deck]]

**In one sentence:** Because LLM APIs are stateless and re-send the whole history every turn, a conversation's billed tokens grow as N²/2 while products charge flat prices, so long-session power users quietly destroy margins and only session-length management, observability and usage-aware pricing can fix it.

## Key points
- A ten-turn conversation costs about fifty-five times a single turn, not ten times, because every turn re-sends the entire accumulated history (1 + 2 + ... + 10 = 55).
- Billed input tokens across a session are about N·(system prompt) + S·N(N-1)/2; the second term is quadratic, the first (what most people estimate from) is only linear.
- With 1,000 new tokens per turn, a 20-turn session is naively estimated at 20,000 input tokens but actually costs about 210,000, more than ten times the estimate; by turn 100 the running context can exceed 300K tokens.
- "Average tokens per request" is a dangerous metric: it is dominated by short sessions, while spend is dominated by the long tail, so a handful of 80-turn sessions can outweigh thousands of 3-turn sessions on the invoice.
- A 60-turn power user costs closer to 400x a casual user (not 20x), yet pays the same flat rate; falling token prices do not help because users move to newer frontier models and reasoning models add billable intermediate tokens.
- Prompt caching (about 90% off for a stable prefix) attacks only the linear system-prompt term; the growing history is unique per turn, caches expire on short TTLs, and any edit, branch or retry invalidates the prefix from that point.
- Mitigations: sliding-window truncation, summarization checkpoints (at roughly 70-80% of budget), tiered compression cascades, and hard caps with graceful handoff; each trades tokens for quality or latency.
- Pricing must acknowledge the curve: credit pools, length-aware tiers, or flat base plus metered overage, accepting a trust cost that is smaller than unbounded liability on power-user accounts.

## The argument in five moves

1. LLM APIs are stateless, so every turn re-sends the whole history, and a ten-turn conversation costs about 55 times one turn, not 10.
2. Billed input grows as N·(system prompt) + S·N(N-1)/2; the quadratic term dominates, so a 20-turn session costs over ten times the naive estimate.
3. Spend is driven by the long tail of sessions, not the average, so power users cost hundreds of times a casual user while paying the same flat rate, and falling token prices do not help.
4. Prompt caching only discounts the linear system-prompt term, so it is not a structural fix; the history itself must be managed with sliding windows, summarization checkpoints, compression cascades and hard caps.
5. Pricing must acknowledge the curve through credit pools, length-aware tiers or metered overage, accepting a trust cost smaller than unbounded power-user liability.
