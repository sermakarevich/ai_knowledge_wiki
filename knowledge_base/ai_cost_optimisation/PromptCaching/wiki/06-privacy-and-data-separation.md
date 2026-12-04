> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Privacy and Data Separation

**In one sentence:** Prompt caches are keyed by a cryptographic hash of the prompt prefix and isolated per workspace or organization (never shared across organizations), so only identical prompts in the same scope can hit a cache; the page also covers Batches API use and two SDK beta-prefix errors.

## Key points
- Cache keys are a cryptographic hash of the prompts up to the cache control point, so only requests with identical prompts can access a given cache.
- On the Claude API, Claude Platform on AWS, and Microsoft Foundry, caches are isolated per workspace within an organization.
- On Bedrock and Google Cloud, caches are isolated per organization.
- In every case caches are never shared across organizations, even for identical prompts.
- It is safe to use `cache_control` anywhere, but to get reads the breakpoint must sit at the end of a stable prefix; on a block that changes every request (timestamp, arbitrary user input) it writes a fresh entry each time and never hits.
- With the Batches API, cache hits are best-effort because batch requests can be processed concurrently and in any order; the 1-hour cache improves hits.
- Cost-effective batch pattern: send one request with the shared prefix and a 1-hour cache block, then submit the rest once it completes (typical batches take 5 minutes to 1 hour, so 1-hour beats 5-minute).
- Prompt caching no longer needs the beta prefix: use `client.messages.create(**params)` instead of `client.beta.prompt_caching.messages.create` (Python) or `client.beta.promptCaching.messages.create` (TypeScript).

---

## How does prompt caching handle privacy and data separation?

Source: "Prompt caching is designed with strong privacy and data separation measures."

| Scope | Isolation level |
|---|---|
| Claude API, Claude Platform on AWS, Microsoft Foundry | Per workspace within an organization |
| Bedrock, Google Cloud | Per organization |
| Any platform | Never shared across organizations, even for identical prompts |

- Cache keys: cryptographic hash of the prompts up to the cache control point.
- The mechanism is "designed to maintain the integrity and privacy of each unique conversation or context."
- Placement: "It's safe to use cache_control anywhere in your prompts." For reads, put the breakpoint at the end of a stable prefix. A breakpoint on a changing block "writes a fresh entry each time and never hits."
- The source points to "Cache storage and sharing" for details.

## Can I use prompt caching with the Batches API?

Yes. Because asynchronous batch requests can be processed concurrently and in any order, cache hits are best-effort. The 1-hour cache helps. Most cost-effective way:

1. Gather message requests that share a prefix.
2. Send a batch with a single request holding the shared prefix and a 1-hour cache block; this writes the prefix to the 1-hour cache.
3. As soon as it completes, submit the rest of the requests (you must monitor the job to know when it completes).

This is typically better than the 5-minute cache because batch requests commonly take 5 minutes to 1 hour.

## SDK errors: beta prefix no longer needed

Both errors usually appear after upgrading an SDK or using outdated examples.

| Error | Old code | Use instead |
|---|---|---|
| Python: `AttributeError: 'Beta' object has no attribute 'prompt_caching'` | `client.beta.prompt_caching.messages.create(**params)` | `client.messages.create(**params)` |
| TypeScript: `TypeError: Cannot read properties of undefined (reading 'messages')` | `client.beta.promptCaching.messages.create(/* ... */);` | `client.messages.create(/* ... */);` |

**Covers:** FAQ sections "How does prompt caching handle privacy and data separation?", "Can I use prompt caching with the Batches API?", and the two SDK beta-prefix error entries.
