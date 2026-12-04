> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# The Math Nobody Puts in the Pitch Deck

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

---

## The opening claim
"A ten-turn conversation does not cost ten times a single turn. It costs closer to fifty-five times." Teams get this wrong when modelling unit economics, so a feature that looks profitable in a spreadsheet bleeds money in production.

The mistake is treating a conversation as independent requests. LLM APIs are stateless, so each turn re-sends the whole history: turn one sends one unit of context, turn two sends two, turn ten sends ten. The total is 1 + 2 + ... + N ≈ N²/2, while the product charges a flat, linear price. The users who love the product most hold the longest conversations and quietly destroy margins.

## The Math Nobody Puts in the Pitch Deck
A conversation has N turns; each adds roughly S tokens (user message plus model response). At turn k the input is the system prompt plus k-1 prior turns plus the new message.

> Sum over k of (system prompt + (k-1)·S) ≈ N·(system prompt) + S·N(N-1)/2.

| Scenario (S = 1,000 tokens/turn) | Naive estimate | Actual |
|---|---|---|
| 20-turn session, input tokens | 20,000 | about 210,000 (more than 10x) |
| 50 turns | n/a | re-processing a 150K-token history on every call |
| 100 turns | n/a | running context can exceed 300K tokens, each re-paid on turn 101 |

"Average tokens per request" is one of the most dangerous dashboard metrics: most sessions are short, but cost per session scales with the square of length. "The metric that looks calm is hiding the metric that matters."

## Your Best Users Are Your Worst Customers
- Engagement and cost are the same curve.
- Flat-rate subscriptions assume the gym-membership model (light users subsidize heavy users), which works only when marginal cost is bounded; for conversational AI it is quadratic.
- A deep 60-turn user is the most likely to renew and evangelize, yet costs "not 20x a casual user but something closer to 400x". Flat pricing makes them loss leaders silently, since standard funnels do not show "cost per session by session length".
- Model migration makes it worse: token prices fall yearly, but users move to the newest frontier model, which is never cheap, and reasoning models emit large volumes of intermediate reasoning tokens that join the billable history. Cost per token trends down while cost per session trends up.

## Why Prompt Caching Does Not Save You
- Caching works on a stable prefix (system prompt, fixed boilerplate); a hit gives often about 90% off. Helpful if the system prompt is large and unchanging.
- It attacks the linear N·(system prompt) term, not the quadratic one. New user messages, tool results and reasoning traces are unique and never cached before.
- Caching the conversation so far helps at the margin, but caches expire on short TTLs and any edit, branch or retry invalidates the prefix from the edit point forward.
- "Caching is a real optimization. It is not a structural fix."

## Treat Session Length as a First-Class Constraint
Treat history as a managed resource with a budget, like an OS treats memory, not an append-only log. Patterns, roughly by implementation cost:

| Pattern | How it works | Trade-off |
|---|---|---|
| Sliding-window truncation | Keep only the last K turns | Nearly free; flattens quadratic to linear; but amnesia (fine for shallow support chats, dangerous for long reasoning) |
| Summarization checkpoints | At about 70-80% of a target budget, compress older segment into a summary, keep recent turns verbatim | Extra summarization call, some fidelity loss; the workhorse for long-running assistants |
| Tiered compression cascades | Compress verbose tool outputs first, sliding window second, LLM summarization last | Each layer cheaper than the one below, so the expensive option runs least often |
| Hard caps with graceful handoff | Checkpoint state, tell the user, offer a fresh thread carrying a summary | "An honest boundary beats a silent margin leak." |

Context pressure must be observable: instrument billed input tokens per session against session length and plot the distribution, not the average.

## Pricing Has to Acknowledge the Curve
- Engineering can flatten the quadratic but not make it linear for free; pure flat-rate pricing is "a structural mismatch with a quadratic cost base, full stop".
- Usage-aware options: credit pools that deplete faster for longer sessions, length-aware tiers, or hybrid plans with flat base plus metered overage.
- Each has a trust cost (unpredictable meters, suspicion that a feature was constrained to push overage), but it is smaller than an unbounded liability on every power user's account.
- Closing: "a conversation is not a sequence of messages, it is a context window that gets re-billed on every turn." The team that internalizes N²/2 builds a feature that survives its own success.

**Covers:** the whole article: intro, "The Math Nobody Puts in the Pitch Deck", "Your Best Users Are Your Worst Customers", "Why Prompt Caching Does Not Save You", "Treat Session Length as a First-Class Constraint", "Pricing Has to Acknowledge the Curve" (references and related-article links omitted)
