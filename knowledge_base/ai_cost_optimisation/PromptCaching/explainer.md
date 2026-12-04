> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Prompt caching - Claude Platform Docs — In Plain Language

## What is this about?

Every time you send a request to Claude, the model has to read your whole prompt from the start. That includes the instructions, the tool list, the documents and the chat so far. If most of that text is the same each time, the model repeats a lot of work.

Prompt caching fixes this. The API remembers the first part of your prompt (the "prefix"). On the next request it skips the re-reading and picks up where the saved part ends.

This page of the Claude Platform docs explains:
- how to switch caching on,
- what it costs,
- how to arrange a prompt so the saved part is actually reused,
- how to check that it works,
- how the cache is kept private.

## Why does it matter?

Money and speed. Reading from the cache is far cheaper than normal input. On most models a cache read costs 0.1x the normal input price. On Claude Opus 5.5 it is 0.05x. On Claude Fable 5.1 and Claude Mythos 5.1 it is 0.025x.

Saving something in the cache costs a little extra:
- 1.25x the normal price for a 5-minute cache,
- 2x for a 1-hour cache.

So caching pays off quickly when the same big prefix is sent more than once.

Here is an example. Say a coding agent sends a 5,000-token system prompt on every turn. Without caching, you pay full price for those 5,000 tokens every time. With caching, you pay a small extra fee once. After that, each turn pays about a tenth of the price for the same tokens.

It also cuts waiting time. The page says caching "significantly reduces processing time and costs for repetitive tasks or prompts with consistent elements."

It does not change the answer. Caching only changes how the input is processed, not what the model writes.

## How does it work?

**1. Turning it on.** There are two ways.
- *Automatic:* add one `cache_control` field at the top of the request. The system puts the save point on the last block it can cache. As a chat grows, the save point moves forward by itself.
- *Explicit:* put `cache_control` on the exact blocks you choose. This gives finer control.

You can combine both. The automatic one uses up one of your 4 allowed save points.

**2. What happens on a request.** The system checks whether the prompt up to your save point was saved recently. If it was, it reuses that. If not, it processes everything and saves the prefix.

**3. Order matters.** A prompt is built in this order: tools, then system instructions, then messages. If you change something early, everything after it is thrown away. Changing the tool definitions wipes the whole cache. Switching things like thinking settings, effort or images wipes parts of it.

So put the stable content first. Put the save point on the last block that is identical in every request.

**4. The most common mistake.** Putting the save point on something that changes each time, such as a timestamp or the user's new message. Then every request writes a new cache entry and never reads one. Put the changing parts after the save point.

**5. How long it lasts.** The default is 5 minutes. The timer restarts for free each time the cache is used. A 1-hour option costs more. The clock starts when the request starts, not when the answer finishes. A 4-minute streamed answer leaves only about 1 minute before the cache expires.

**6. The 20-block rule.** The system only looks back up to 20 blocks to find an earlier save. In a long chat you may need extra save points so it doesn't miss.

**7. Pre-warming.** You can fill the cache before real users arrive. Send a request with `max_tokens: 0`. It saves the cache and returns nothing, with no output tokens billed. Use the same thinking and effort settings as real traffic, or the saved entry will never match. It does not work with streaming, extended thinking, structured outputs, forced tool choice or batches.

**8. Checking that it works.** Every response has three counters:
- `cache_creation_input_tokens`: what was just saved,
- `cache_read_input_tokens`: what was reused,
- `input_tokens`: only what came after the last save point.

Total input is the sum of the three. If reads stay at zero, the cache is not hitting.

**9. Privacy.** The cache key is a cryptographic hash of the prompt prefix. Only an identical prompt in the same scope can hit it. On the Claude API the scope is the workspace. On Bedrock and Google Cloud it is the organization. Caches are never shared across organizations.

## Where can this be used?

- **Chat assistants and agents.** Long conversations where each turn repeats all earlier turns. Automatic caching handles this with almost no work.
- **Large fixed context.** A big system prompt, a manual, many examples, or a set of tool definitions that stays the same across calls.
- **Retrieval (RAG) apps.** Use several save points: tools, instructions, retrieved documents and the conversation. Each part can change without wiping the earlier ones.
- **Apps with idle gaps.** Pre-warm on start-up or on a schedule. Use the 1-hour cache if users come back less often than every 5 minutes.
- **Batch jobs.** Cache hits in the Batches API are best-effort, because requests run in any order. A good pattern is to send one request with the shared prefix and a 1-hour cache. Once it finishes, send the rest.
- **Cost reviews.** Teams that want to cut AI spend can check the usage counters to see whether caching is really saving money.

## Conclusions & takeaways

- Caching is a cheap way to reduce cost and delay for repeated prompts. One field is enough to start.
- Writing costs a bit more than normal. Reading costs a small fraction. It pays off when a prefix is reused even a few times.
- Structure is what makes it work: stable content first, changing content last, save point on the last identical block.
- One save point at the end of the static content is usually enough. Add more only for long chats, parts that change at different speeds, or when you want explicit control.
- Choose the 5-minute cache for steady traffic and the 1-hour cache for slow or batch traffic. A 1-hour cache hit is also not counted against your rate limit.
- Always check the three usage counters. A silent miss still gives correct answers, so you will only see it in the bill.
- The cache is private to your workspace or organization, and it does not alter model output.
- Caching no longer needs the beta prefix. Call `client.messages.create` as usual.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Prompt prefix | The first part of a prompt (tools, system, early messages) that stays the same between requests. |
| Cache breakpoint | A marker (`cache_control`) that says "save everything up to here". You can use up to 4 per request. |
| Cache write | Saving a prefix for the first time. It costs more than normal input (1.25x or 2x). |
| Cache read (hit) | Reusing a saved prefix. It costs a small fraction of normal input (0.1x or less). |
| TTL (time to live) | How long a saved prefix stays available: 5 minutes by default, or 1 hour. |
| Lookback window | How far back (20 blocks) the system searches for an earlier save. |
| Pre-warming | Filling the cache ahead of time with a request that produces no output (`max_tokens: 0`). |
| Invalidation | A change that makes the saved prefix useless, so it must be rebuilt. |
| Content block | One piece of a message, such as a text part, a tool call or a tool result. |
| Batches API | A way to send many requests at once, to be processed later and in any order. |
