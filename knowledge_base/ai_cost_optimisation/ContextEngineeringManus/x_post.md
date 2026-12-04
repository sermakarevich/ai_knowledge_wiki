> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Context Engineering for AI Agents: Lessons from Building Manus — X post

## Post

Manus, an AI agent product, calls cache hit rate the key agent metric.

It reads about 100 tokens for every 1 it writes. On Claude Sonnet, cached input costs $0.30 per million tokens, uncached $3.

So keep the prompt start identical. Self-reported, untested. Do you track it?

## Long version

Manus, an AI agent product, calls the cache hit rate the most important metric for a production agent.

Why: an agent re-sends its whole history at every step. In Manus it reads about 100 tokens for every 1 it writes. On Claude Sonnet, cached input costs $0.30 per million tokens, uncached $3. That is 10x.

My take: cost review should start with prefix stability, not with prompt length or model choice. Keep the start of the prompt identical (no timestamp to the second), only append to the history, and don't add or remove tools mid-task.

The caveat: this is a company blog post. It gives no hit rate, no cost per task, no before and after. The price gap is checkable. The rest is practitioner testimony.

Do you track cache hit rate on your agents?

## Reply

Source: Manus blog, "Context Engineering for AI Agents: Lessons from Building Manus". https://manus.im/en/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus

## Media

none

## Why this angle

The take rests on: "KV-cache hit rate is called the single most important metric for a production agent" (digest), plus the critical view that the cost arithmetic is sound but the claim is asserted, not compared (hence the short caveat). I chose it over tool masking, todo.md and keeping errors because it is the only part with numbers and it ties to the author's cost-optimisation article; the others are untested.
