---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: The Quadratic Cost of a Conversation: Why AI Chat Spend Grows Superlinearly

### Q1. Why does a ten-turn conversation cost about 55 times a single turn instead of 10 times?
> [!tip]- Answer
> LLM APIs are stateless, so each turn re-sends the whole history: turn one sends 1 unit of context, turn two sends 2, and so on up to 10. The total is 1 + 2 + ... + 10 = 55, which grows as roughly N²/2 while the product charges a flat linear price. See [[wiki/01-the-math-nobody-puts-in-the-pitch-deck|The Math Nobody Puts in the Pitch Deck]].

### Q2. Write the formula for billed input tokens over a session, and say which term is quadratic.
> [!tip]- Answer
> Billed input is about N·(system prompt) + S·N(N-1)/2, where N is the number of turns and S the tokens added per turn. The second term is quadratic; the first, which most naive estimates are built from, is only linear. See [[wiki/01-the-math-nobody-puts-in-the-pitch-deck|The Math Nobody Puts in the Pitch Deck]].

### Q3. With 1,000 new tokens per turn, what is the naive versus actual input cost of a 20-turn session?
> [!tip]- Answer
> The naive estimate is 20,000 input tokens, but the actual cost is about 210,000, more than ten times higher. By turn 100 the running context can exceed 300K tokens, all re-paid on the next turn. See [[wiki/01-the-math-nobody-puts-in-the-pitch-deck|The Math Nobody Puts in the Pitch Deck]].

### Q4. Why is 'average tokens per request' a dangerous dashboard metric?
> [!tip]- Answer
> Most sessions are short, so the average looks calm, but cost per session scales with the square of its length. Spend is dominated by the long tail, so a few 80-turn sessions can outweigh thousands of 3-turn sessions. Plot billed input tokens against session length as a distribution instead. See [[wiki/01-the-math-nobody-puts-in-the-pitch-deck|The Math Nobody Puts in the Pitch Deck]].

### Q5. Why do falling token prices not fix the cost problem for power users?
> [!tip]- Answer
> Users migrate to the newest frontier models, which are never cheap, and reasoning models emit intermediate tokens that join the billable history. Cost per token trends down while cost per session trends up. A 60-turn user costs closer to 400x a casual user, not 20x, yet pays the same flat rate. See [[wiki/01-the-math-nobody-puts-in-the-pitch-deck|The Math Nobody Puts in the Pitch Deck]].

### Q6. Why is prompt caching not a structural fix for quadratic cost?
> [!tip]- Answer
> Caching gives about 90% off a stable prefix such as the system prompt, so it only attacks the linear N·(system prompt) term. The growing history is unique per turn, caches expire on short TTLs, and any edit, branch or retry invalidates the prefix from that point. See [[wiki/01-the-math-nobody-puts-in-the-pitch-deck|The Math Nobody Puts in the Pitch Deck]].

### Q7. Your team runs a long-session chat product on flat pricing and cost is climbing. What would you recommend, and in what order?
> [!tip]- Answer
> First make context pressure observable (cost per session by length), then manage history with a tiered cascade: compress tool outputs, use a sliding window, and summarize at about 70-80% of budget, with hard caps and graceful handoff to a fresh thread. Engineering only flattens the curve, so also move to usage-aware pricing such as credit pools, length-aware tiers or base plus metered overage. The trust cost of that is smaller than unbounded power-user liability. See [[wiki/01-the-math-nobody-puts-in-the-pitch-deck|The Math Nobody Puts in the Pitch Deck]].

