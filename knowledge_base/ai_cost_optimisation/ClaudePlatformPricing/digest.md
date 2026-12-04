> [[index|Wiki]] | [[summary|Summary]]

# Pricing - Claude Platform Docs — Digest

## 1. [[wiki/01-model-pricing-and-modifiers|Model Pricing and Modifiers]]

**In one sentence:** Claude API cost is set by a per-model price per million tokens (input, output, cache write, cache read), then adjusted by stacking modifiers: prompt caching (reads at 0.1x or less), Batch API (50% off), US-only inference (1.1x), and fast mode (premium on selected Opus models), with the full 1M context window billed at the standard rate.

## Key points
- Current flagship prices per MTok (input / output): Fable 5.1 $10 / $50, Opus 5.5 $4 / $20, Sonnet 5.5 $2 / $10, Haiku 4.5 $1 / $5.
- Prompt cache reads cost 0.1x base input price (0.025x on Fable 5.1 and Mythos 5.1, 0.05x on Opus 5.5). A 5-minute write costs 1.25x and a 1-hour write 2x, so caching pays off after one read (5m) or two reads (1h).
- The Batch API gives a 50% discount on both input and output tokens (e.g. Sonnet 5.5 drops to $1 / $5). Fast mode is not available with it.
- Modifiers stack: caching multipliers, Batch discount, data residency and fast mode apply on top of one another.
- US-only inference (`inference_geo: "us"`) adds a 1.1x multiplier on all token categories for Claude 4.6 and later; the default "global" uses standard pricing.
- Fast mode (research preview, Claude API only) costs $8 / $40 per MTok on Opus 5.5 and $10 / $50 on Opus 5 and Opus 4.8, across the full context window.
- Claude 4.7 and later models use a newer tokenizer that produces about 30% more tokens for the same text, so the same price per token can mean a higher bill.
- Claude 4.6 and later models include the full 1M context window at standard pricing: a 900k-token request costs the same per token as a 9k-token one.

## 2. [[wiki/02-tool-use-pricing|Tool use pricing]]

**In one sentence:** Tools cost standard input/output tokens plus a fixed per-model system-prompt overhead, per-tool definition tokens, and (for some server-side tools and Managed Agents sessions) extra usage-based charges such as $10 per 1,000 web searches or $0.08 per session-hour.

## Key points
- Tool use is billed on all input tokens (including the `tools` parameter), output tokens, and, for server-side tools, extra usage-based charges (e.g. per search); client-side tools cost the same as any other request.
- Enabling any tool adds a hidden tool-use system prompt: 286 tokens on Claude Opus 5.5 and Sonnet 5.5 (auto/none), 496 on Haiku 4.5 (588 for any/tool); older models range from 264 to 675 tokens.
- Tool definitions add overhead: bash adds 325 tokens (Opus 5, 4.8, 4.7) or 244 (Opus 4.6, Sonnet 4.6 and earlier); text editor adds 700; computer toolset ~4,500; browser toolset ~6,600.
- Web search costs $10 per 1,000 searches plus tokens; web fetch has no extra charge, but a 500 kB PDF is about 125,000 tokens, so use `max_content_tokens` to cap it.
- Code execution is free alongside web search/fetch (`_20260209` or later); otherwise billed by container time at $0.05/hour beyond 1,550 free hours per month, with a 5-minute minimum.
- Claude Managed Agents bill tokens at normal rates (caching multipliers apply) plus $0.08 per session-hour of running time; idle time is not counted, and Batch API discounts do not apply.
- Worked example: a one-hour Opus 5 session with 50,000 input and 15,000 output tokens costs $0.705, dropping to $0.525 when 40,000 input tokens are cache reads.
- Suggested savings: right-size the model, use prompt caching, use the Batch API for non-urgent work, and monitor token usage.

## 3. [[wiki/03-free-tiers-and-trials|Free Tiers and Trials]]

**In one sentence:** New API users get a small amount of free credits, Batch API and prompt caching discounts can be combined, and standard accounts pay by major credit card while enterprises can arrange invoicing.

## Key points
- New users receive a small amount of free credits to test the API; the page gives no amount.
- Extended trials for enterprise evaluation are not self-serve: contact sales.
- Batch API and prompt caching discounts can be combined in one request, giving significant savings versus standard API calls.
- The page gives no combined multiplier here; it points to the prompt caching pricing section for how the multipliers interact.
- Standard accounts are paid with major credit cards.
- Enterprise customers can arrange invoicing and other payment methods.
- Other pricing questions go to support@anthropic.com.

## The argument in five moves
1. Every Claude bill starts from a per-model, per-million-token price for input, output, cache writes and cache reads, with newer flagship models priced very differently from older ones.
2. Modifiers then reshape that base price: cache reads are cheap, Batch halves the cost, US-only inference adds 10%, and fast mode charges a premium, and they all stack.
3. Some costs hide outside the headline rate: a newer tokenizer yields about 30% more tokens, while the 1M context window carries no long-context surcharge.
4. Tools add their own layer: a hidden system prompt, definition overhead, per-search fees, container time, and Managed Agents session-hours, which the Batch discount does not touch.
5. A worked session example shows caching cutting a $0.705 session to $0.525, and the page's advice is to right-size the model, cache, batch and monitor usage.
6. Finally, the practical terms: small free credits for new users, combinable Batch and caching discounts, card payment, and sales-arranged enterprise invoicing.
