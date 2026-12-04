> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# The Quadratic Cost of a Conversation: Why AI Chat Spend Grows Superlinearly — In Plain Language

## What is this about?

When you chat with an AI, it feels like a normal conversation. The AI "remembers" what you said earlier. But behind the scenes, the AI does not remember anything. Every time you send a message, the app packs up the **whole conversation so far** and sends it again, from the first line to your newest message. The company running the AI pays for all of that text, every single time.

This article explains what that does to the bill:

- A 10-message conversation does not cost 10 times one message. It costs about **55 times**.
- The longer a chat goes, the faster the cost per message climbs.
- Most AI products charge a flat monthly price, so the people who use the product most can cost far more than they pay.

Think of reading a book out loud to a friend who forgets everything between pages. On page 10, you have to start again from page 1 and read up to page 10. Then on page 11, you start from page 1 again. The total reading time explodes, even though each page is short.

## Why does it matter?

**For anyone building an AI product**, this is a hidden trap. A feature can look profitable in a spreadsheet and lose money in real life, because the spreadsheet assumed that every message costs the same.

Here are the main reasons it matters:

- **Your best users are your most expensive.** People who love the product hold the longest chats. A user with a 60-message chat can cost close to **400 times** what a casual user costs, not 20 times. They pay the same flat price.
- **Dashboards hide the problem.** "Average tokens per request" looks calm, because most chats are short. But the money is spent in the long chats. A handful of 80-message sessions can cost more than thousands of 3-message sessions.
- **Cheaper AI does not fix it.** The price per token falls every year. But users switch to the newest, most expensive models. Also, "reasoning" models write a lot of hidden thinking text, and that text is added to the history too. So the price per token goes down while the cost per session goes up.
- **Even the popular fix is partial.** Prompt caching (a discount for repeated text) helps less than people think. See below.

**For ordinary users**, this explains why AI apps have usage limits, why they suggest "start a new chat", and why some plans use credits.

## How does it work?

### Step 1: The AI has no memory

AI services are "stateless". Each request stands alone. To keep the conversation going, the app re-sends everything said so far.

- Message 1 sends 1 unit of text.
- Message 2 sends 2 units (message 1 plus message 2).
- Message 10 sends 10 units.

Add them up: 1 + 2 + 3 + ... + 10 = **55**. For N messages, the total is roughly **N × N / 2**. That is a "quadratic" curve: double the length and the cost goes up about four times.

### Step 2: The formula

Say each turn adds about S tokens (a token is roughly a word piece), and the system prompt (the hidden instructions) is re-sent every time. Then the total input is about:

> N × (system prompt) + S × N × (N − 1) / 2

The first part grows in a straight line. The second part grows as a curve, and it wins in long chats. Most people estimate with the first part only.

### Step 3: A worked example

Each turn adds 1,000 tokens:

| Session | Naive guess | Actual input billed |
|---|---|---|
| 20 turns | 20,000 tokens | about 210,000 tokens (more than 10x) |
| 50 turns | — | every call re-reads a 150K-token history |
| 100 turns | — | history can pass 300K tokens, paid again on turn 101 |

### Step 4: Why caching is not a full fix

Prompt caching gives roughly **90% off** for text that is identical at the start of each request. This is good for a big, fixed system prompt. But:

- It only helps the straight-line part (the system prompt), not the growing curve.
- Each new message, tool result and reasoning step is new text.
- Caches expire after short times.
- Any edit, branch or retry breaks the cache from that point on.

The article's wording: caching is "a real optimization. It is not a structural fix."

### Step 5: Ways to keep the history under control

Treat the history like memory in a computer: it has a budget, and it is not an endless log.

| Method | What it does | Cost of using it |
|---|---|---|
| Sliding window | Keep only the last K turns | Nearly free, turns the curve into a line, but the AI forgets early details |
| Summary checkpoints | At about 70–80% of the budget, replace old turns with a summary | One extra AI call and some lost detail |
| Tiered compression | Shrink bulky tool output first, then use the window, then summarize | Cheap steps run most often; the costly step runs rarely |
| Hard cap and handoff | Save state, tell the user, start a fresh chat with a summary | The user sees a limit, but it is honest |

You also need to **see** the problem: track billed tokens per session against session length, and look at the whole spread, not the average.

### Step 6: Pricing has to match the curve

Engineering can flatten the curve but not remove it. So the article argues that pure flat-rate pricing does not fit this cost. Options include:

- credit pools that run down faster in long chats,
- tiers based on session length,
- a flat base price plus pay-as-you-go extra use.

Each option costs some user trust (meters are hard to predict). The article says this is smaller than the risk of unlimited cost on every power user.

## Where can this be used?

- **Planning an AI feature or product.** Model costs with the N²/2 formula, not "cost per message × messages".
- **Setting prices.** Decide between flat, credit-based, tiered or metered plans before the heavy users arrive.
- **Building chat and agent apps.** Add sliding windows, summaries and caps from the start.
- **Monitoring.** Replace "average tokens per request" with a chart of cost by session length, and watch the long tail.
- **Using AI tools personally.** Starting a fresh chat with a short summary is cheaper and often faster than continuing a very long one. This is the same reason apps nudge you to do so.
- **Agent workflows.** Long agent runs with many tool calls grow the history quickly, so the same ideas apply.

## Conclusions & takeaways

1. A conversation is not a list of messages. It is a **context that is billed again on every turn**.
2. Cost grows as roughly N²/2. Ten turns cost about 55 times one turn.
3. The long tail of sessions drives the bill. Averages hide it.
4. Power users can cost hundreds of times more than casual users while paying the same.
5. Cheaper tokens do not save you, because users move to bigger models and reasoning adds hidden tokens.
6. Caching helps with fixed prompts only; it is not a structural fix.
7. Manage history on purpose: windows, summaries, tiered compression, caps.
8. Make prices reflect usage, accepting a small trust cost.

A note on sources: this explainer is built from a single article's digest and wiki notes. The figures (55x, 210,000 tokens, 400x) are the article's own examples, not independent measurements. The "400x" figure in particular is a stated estimate, and the article does not show its full calculation here.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Token | A small piece of text (about a word or part of a word) that the AI reads and that you are billed for |
| Stateless | The AI keeps no memory between requests, so all context must be sent again each time |
| Context / history | All the earlier messages that get sent with each new one |
| Quadratic (N²) | Growth where doubling the size makes the cost about four times bigger |
| Superlinear | Growing faster than a straight line |
| System prompt | Hidden instructions the app sends with every request |
| Prompt caching | A discount for re-sending identical text at the start of a request |
| TTL | "Time to live": how long a cache lasts before it expires |
| Sliding window | Keeping only the most recent messages |
| Summarization checkpoint | Replacing older messages with a short summary |
| Flat-rate pricing | One fixed price no matter how much you use |
| Metered overage | Extra charges once you pass a usage limit |
