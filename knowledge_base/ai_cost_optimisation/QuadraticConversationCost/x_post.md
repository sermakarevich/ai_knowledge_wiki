> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# The Quadratic Cost of a Conversation: Why AI Chat Spend Grows Superlinearly — X post

## Post

A 10-message AI chat costs about 55x one message, not 10x. Every turn re-sends the whole history, so cost grows as N²/2.

So track billed tokens by session length, not the average. A few 80-turn chats can outweigh thousands of 3-turn ones.

Caching softens it. Does it for you?

## Long version

A 10-message AI chat costs about 55x one message, not 10x. Every turn re-sends the whole history, so cost grows as N²/2, not N.

My take: the maths is old, but the metric is the useful part. Average tokens per request hides it. Track billed tokens by session length and look at p95, not the mean.

Example from the article: 1,000 new tokens per turn, 20 turns. Naive estimate 20,000 input tokens, real bill about 210,000.

Caveat: these are the article's illustrative numbers, not production data. Prompt caching also cuts the history cost, more than the article admits.

Does your dashboard show cost per session length?

## Reply

Source: "The Quadratic Cost of a Conversation: Why AI Chat Spend Grows Superlinearly", tianpan.co, 2026 https://tianpan.co/blog/2026-05-17-quadratic-cost-conversation-ai-chat-spend

## Media

none

## Why this angle

The take rests on the critical analysis: "Add session-length percentiles and billed-input-per-session to the cost dashboards", with the 55x figure as the hook because it is the easiest number to repeat to non-engineers.
The caching caveat is kept in short form because the critical thinking calls the article's caching claim its weakest point. The 400x power-user figure is left out as unsupported; the author could pick the pricing angle (flat rate vs quadratic cost) instead.
