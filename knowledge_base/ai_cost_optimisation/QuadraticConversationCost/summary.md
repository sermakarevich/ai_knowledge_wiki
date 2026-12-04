# The Quadratic Cost of a Conversation: Why AI Chat Spend Grows Superlinearly

**Article:** [The Quadratic Cost of a Conversation: Why AI Chat Spend Grows Superlinearly](https://tianpan.co/blog/2026-05-17-quadratic-cost-conversation-ai-chat-spend) — tianpan.co, 2026-05-17

## Human Readable TL;DR

Every time you send a message in an AI chat, the system sends the whole earlier conversation again, and you pay for all of it. So a ten-message chat costs about fifty-five times one message, not ten times. The people who chat the longest cost far more than the people who chat briefly, even when both pay the same monthly price. Caching, trimming old messages, summarizing them, and charging by usage can each reduce the problem, but none removes it.

## TL;DR

LLM APIs are stateless, so every turn re-sends the whole accumulated history. Billed input tokens over an N-turn session are roughly N times the system prompt plus S·N(N-1)/2, where S is the tokens added per turn. The second term is quadratic: a 20-turn session at 1,000 tokens per turn costs about 210,000 input tokens, not the 20,000 a naive estimate gives. A 60-turn power user costs close to 400 times a casual user yet pays the same flat rate. Prompt caching helps only with the stable prefix, not the growing history. The article recommends treating session length as a budgeted resource (sliding windows, summarization checkpoints, tiered compression, hard caps with handoff) and moving to usage-aware pricing.

---

## Problem & Motivation

Teams usually model the unit economics of a chat feature as a series of independent requests: ten turns cost ten times one turn. The article argues this is wrong, and that a feature that looks profitable in a spreadsheet can lose money in production. The reason is that the model keeps no memory between calls. To keep a conversation coherent, the application sends the entire history again on each turn, so turn one carries one unit of context, turn two carries two, and turn ten carries ten. The sum is 1 + 2 + ... + N, about N²/2, while the product is sold at a flat, linear price.

This creates a quiet misalignment. The users who value the product most hold the longest conversations, renew, and recommend it, and they are also the ones who drive costs up fastest. Standard dashboards do not reveal this, because they track average tokens per request rather than cost by session length.

## Main Original Ideas

1. **The N²/2 session cost model.** For a session of N turns with S new tokens per turn, billed input is about N·(system prompt) + S·N(N-1)/2. Most people estimate from the first, linear term and miss the second, quadratic one. The article frames a conversation as "a context window that gets re-billed on every turn" rather than a sequence of messages.

2. **Average tokens per request as a misleading metric.** Most sessions are short, so the average looks calm, while spend is dominated by the long tail. A handful of 80-turn sessions can outweigh thousands of 3-turn sessions on the invoice. The article recommends plotting billed input tokens against session length as a distribution.

3. **Best users as worst customers.** Engagement and cost follow the same curve. Flat-rate subscriptions assume light users subsidize heavy ones, which only works when marginal cost is bounded. For conversational AI it is not, so the most loyal users become silent loss leaders.

4. **Why falling token prices do not rescue margins.** Prices per token drop each year, but users move to the newest frontier models, which are never cheap, and reasoning models add intermediate tokens that join the billable history. Cost per token falls while cost per session rises.

5. **Caching is an optimization, not a structural fix.** Prompt caching gives about 90% off a stable prefix, but it only targets the linear system-prompt term. New user messages, tool results and reasoning traces are unique, caches expire on short time limits, and any edit, branch or retry invalidates the prefix from that point on.

6. **History as a budgeted resource.** The article suggests managing history the way an operating system manages memory, with four patterns ordered by implementation cost: sliding-window truncation, summarization checkpoints, tiered compression cascades, and hard caps with graceful handoff.

## Key Findings

A ten-turn conversation costs about fifty-five times a single turn. With 1,000 new tokens per turn, a 20-turn session uses about 210,000 input tokens against a naive 20,000, more than ten times the estimate. By 50 turns each call reprocesses a history of around 150,000 tokens, and by 100 turns the running context can exceed 300,000 tokens, all re-paid on the next turn. A 60-turn user costs roughly 400 times a casual user rather than 20 times.

On mitigations, sliding-window truncation is nearly free and turns quadratic growth into linear, but the model forgets earlier content, which is fine for shallow support chats and risky for long reasoning. Summarization checkpoints compress the older segment when about 70-80% of a target budget is used, keep recent turns verbatim, and cost an extra summarization call plus some lost detail. Tiered cascades compress verbose tool output first, apply a sliding window second, and use LLM summarization last, so the most expensive step runs least often. Hard caps checkpoint the state, tell the user, and offer a fresh thread carrying a summary. In the article's words, "an honest boundary beats a silent margin leak."

The article also argues that engineering can flatten the quadratic curve but not make it free, so a pure flat rate is "a structural mismatch with a quadratic cost base". The figures given are illustrative arithmetic from the model, not measurements from a particular product.

## Suggestions & Future Directions

The article recommends making context pressure observable first: instrument billed input tokens per session against session length and look at the distribution, not the mean. Teams should then choose a history-management pattern that matches their use case, starting with cheap ones and layering summarization where long reasoning matters.

For pricing, it proposes usage-aware designs: credit pools that deplete faster for longer sessions, length-aware tiers, or a flat base fee plus metered overage. Each has a trust cost, such as unpredictable meters or suspicion that a feature was limited to push overage, but the article judges this smaller than unbounded liability on power-user accounts. The closing message is that a team that internalizes N²/2 builds a feature that survives its own success.

## Authors & Institutions

The wiki material does not name an author or institution. The article was published on tianpan.co on 2026-05-17.
