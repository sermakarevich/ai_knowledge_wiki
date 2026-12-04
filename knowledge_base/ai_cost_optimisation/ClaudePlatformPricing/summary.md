# Pricing - Claude Platform Docs

**Article:** [Pricing - Claude Platform Docs](https://platform.claude.com/docs/en/about-claude/pricing) — Anthropic (Claude Platform Docs), 2026-10-06 /

## Human Readable TL;DR

Using Claude through the API is billed by the amount of text processed, counted in small units called tokens, and each model has its own price for text going in and text coming out. The bill can then be cut or raised by options such as saving repeated text for cheap re-use, sending work in bulk to be done later at half price, or paying 10% more to keep processing inside the United States. Tools add their own costs: a fixed amount of hidden text for every tool, plus extra fees for things like web searches or running agent sessions by the hour. The page also covers how billing works on partner clouds, and how free credits and payment methods work.

## TL;DR

The page is Anthropic's price list for the Claude API. Per million tokens (input / output) the current models cost Fable 5.1 $10 / $50, Opus 5.5 $4 / $20, Sonnet 5.5 $2 / $10 and Haiku 4.5 $1 / $5. On top of that, stacking modifiers apply. Cache reads cost 0.1x the input price (0.025x on Fable 5.1 and Mythos 5.1, 0.05x on Opus 5.5), 5-minute cache writes cost 1.25x and 1-hour writes 2x. The Batch API takes 50% off, US-only inference adds 1.1x, and fast mode on selected Opus models is a premium tier. The full 1M context window is billed at the standard rate. Tool use adds a per-model system-prompt overhead (about 286 to 675 tokens), per-tool definition tokens, and some usage fees, for example $10 per 1,000 web searches and $0.08 per Managed Agents session-hour.

---

## Problem & Motivation

Teams building on Claude need to predict and control their bill, but the cost of one request depends on many things at once: which model, how many tokens go in and out, whether parts of the prompt are cached, whether the work is urgent, where inference runs, and which tools are enabled. The page exists to put all of these in one place so that a buyer can compute a realistic cost and see which choices change it. It also explains billing on partner platforms (Amazon Bedrock, Google Cloud, Claude Platform on AWS, Claude in Microsoft Foundry), where the invoice comes from a different vendor and the unit of account differs.

## Main Original Ideas

1. **Price as a base rate times stacking modifiers.** Every model has four base prices per million tokens: input, output, cache write and cache read. Prompt caching, the Batch API discount, data residency and fast mode are all multipliers that apply on top of one another. The page says explicitly that the caching multipliers stack with the Batch discount and with data residency. For example, Sonnet 5.5 drops from $2 / $10 to $1 / $5 under Batch.

2. **Caching with a clear break-even.** A 5-minute write costs 1.25x the input price and a 1-hour write costs 2x, while a read costs 0.1x or less. Caching therefore pays for itself after one read for the 5-minute duration and after two reads for the 1-hour duration. Caching can be switched on with a single top-level `cache_control` field (automatic) or by placing it on individual blocks (explicit breakpoints).

3. **Flat long-context pricing.** Claude 4.6 and later models include the full 1M-token window at standard pricing, so a 900k-token request costs the same per token as a 9k-token one, and caching and batch discounts apply across the whole window.

4. **Tool use has a hidden fixed cost.** Enabling any tool adds a system prompt of tokens that the user never wrote: 286 on Opus 5.5 and Sonnet 5.5, 496 on Haiku 4.5, and up to 675 on Opus 4.7. Each tool definition adds more (bash 244 to 325 tokens, text editor 700, computer toolset about 4,500, browser toolset about 6,600). Server-side tools can also carry usage fees, while client-side tools cost the same as any other request.

5. **Managed Agents billed on tokens plus running time.** Sessions pay normal token rates (with caching) plus $0.08 per session-hour, counted only while the session is running and not while it waits. The Batch discount does not apply, because sessions are stateful and interactive.

6. **Billing through partner marketplaces in Claude Consumption Units.** On Claude Platform on AWS and Claude in Microsoft Foundry, usage is rated in USD at standard rates and converted to CCUs at $0.01 each. Discounts show up as fewer CCUs, billing is postpaid and metered hourly, and the cloud invoice shows one CCU line.

## Key Findings

The flagship price ladder spans a factor of ten, from $1 / $5 for Haiku 4.5 to $10 / $50 for Fable 5.1, with Opus 5.5 at $4 / $20 and Sonnet 5.5 at $2 / $10. Older Opus 4 and 4.1 models are still listed at $15 / $75. Cache reads are the largest single lever. They cost 10% of the input price for most models, 5% on Opus 5.5 ($0.20 per million) and 2.5% on Fable 5.1 and Mythos 5.1 ($0.25 per million). The Batch API halves both input and output prices on every model, but it cannot be combined with fast mode and does not apply to Managed Agents.

Fast mode is a research preview on the Claude API only. It costs $8 / $40 on Opus 5.5 and $10 / $50 on Opus 5 and Opus 4.8, across the whole context window, and is not available on Opus 4.7 (an error) or 4.6 (standard speed and rates). US-only inference (`inference_geo: "us"`) applies 1.1x to all token categories for Claude 4.6 and later, and earlier models return a 400 error if the parameter is sent. A subtle point for budgeting is that Claude 4.7 and later use a newer tokenizer that produces about 30% more tokens for the same text, so an unchanged per-token price can still raise the bill.

For tools, web search costs $10 per 1,000 searches plus tokens, with failed searches not billed. Web fetch has no extra fee, but a 500 kB PDF is about 125,000 tokens, so `max_content_tokens` should be set. Code execution is free when used with the 20260209-or-later web search or fetch tools. Otherwise it is billed by container time at $0.05 per hour after 1,550 free hours per organization per month, with a 5-minute minimum. The worked example for a one-hour Opus 5 Managed Agents session with 50,000 input and 15,000 output tokens costs $0.705, and $0.525 when 40,000 of the input tokens are cache reads. Output tokens are the biggest part of that bill ($0.375).

On the commercial side, new users get a small amount of free credits (no amount stated), and longer trials go through sales. Batch and caching discounts can be combined, though the page does not give a combined multiplier. Standard accounts pay by major credit card, and enterprises can arrange invoicing, custom rate limits and volume discounts through sales. As a rough rule, one token is about 4 characters or 0.75 English words.

## Suggestions & Future Directions

The page's own cost advice is short. Match the model to the task (Haiku for simple work, Sonnet for most production workloads, Opus for the hardest reasoning), use prompt caching for repeated context, use the Batch API for non-urgent work, and monitor token usage in the Claude Console to find savings. Following from the listed numbers, a reader should also cap fetched content, keep the enabled tool set small because each tool adds fixed tokens on every request, and re-measure costs when moving to a model with the newer tokenizer. Features such as fast mode are marked research preview, so their prices and model coverage may change, and the page points to claude.com/pricing for current prices. Rate limits grow through Start, Build and Scale tiers, with sales contact for anything beyond that.

## Authors & Institutions

Published by Anthropic as part of the Claude Platform Docs. No individual authors are named. The page covers Anthropic's own first-party Claude API and describes how pricing works on Amazon Bedrock, Google Cloud, Claude Platform on AWS (via AWS Marketplace) and Claude in Microsoft Foundry (via Azure Marketplace). Pricing questions go to support@anthropic.com and enterprise inquiries to sales@anthropic.com.
