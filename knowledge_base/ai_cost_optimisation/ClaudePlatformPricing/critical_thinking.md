> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Pricing - Claude Platform Docs

*Basis: digest and wiki pages only. This is a vendor's own price list, so it is accurate about prices but silent about how much you will actually spend.*

## Claims vs. evidence

| Claim on the page | Evidence on the page | My check |
|---|---|---|
| Caching pays off after one read (5m) or two reads (1h) | Write 1.25x / 2x, read 0.1x | Holds on paper. 5m: extra 0.25x paid, 0.9x saved per read. 1h: extra 1.0x paid, so one read (0.9x) does not quite cover it, two do. |
| Cache reads are 0.1x | Table: $0.20 on Sonnet 5.5 (0.1 x $2), $0.10 on Haiku 4.5 | Correct. Fable 5.1 ($0.25 = 0.025 x $10) and Opus 5.5 ($0.20 = 0.05 x $4) are the cheap exceptions. |
| Batch API gives 50% off | Batch table is exactly half of base | Correct for every row listed. Does not apply to fast mode or Managed Agents. |
| Newer models are cheaper | Opus 5.5 $4/$20 vs Opus 4.6 $5/$25 | Misleading alone. Claude 4.7+ tokenizer gives about 30% more tokens, so Opus 5.5 is 0.8 x 1.3 = about 1.04x the cost for the same text. Sonnet 5.5 ($2 vs $3) still wins: 0.67 x 1.3 = about 0.87x. |
| 1M context at standard price | "900k request costs the same per token as 9k" | True per token, but a 900k request is still 100x the bill of a 9k one. "No surcharge" is not "cheap". |
| Worked example: $0.705 drops to $0.525 with caching | Two tables with arithmetic | Arithmetic is right, but the cached case has no cache-write line. Real cost is higher (see weaknesses). |
| Tool overhead is small | 286 tokens system prompt, 325 bash | True for those. Computer (about 4,500) and browser (about 6,600) toolsets are not small, and are paid on every request unless cached. |

## Genuinely new vs. repackaged

**Genuinely new (or easy to miss elsewhere)**
- Per-model cache-read multipliers that differ (0.025x Fable 5.1 / Mythos 5.1, 0.05x Opus 5.5). A rule of thumb of "0.1x" is now wrong for the top models.
- Managed Agents billing: tokens plus $0.08 per running session-hour, idle time free, no Batch discount.
- The tokenizer note, stated as a price-relevant fact, not as a footnote about quality.
- CCU billing ($0.01 per Claude Consumption Unit) for AWS and Foundry, with discounts applied as fewer CCUs.
- Tool-by-tool token overhead in one place, with sizing hints for web fetch (10 kB is about 2,500 tokens).

**Repackaged**
- Batch 50%, 5m/1h cache multipliers, "right-size the model, cache, batch, monitor". These are long-standing advice.
- The "cost optimization strategies" list is generic and has no numbers behind it.
- Free credits, card payment, enterprise invoicing: boilerplate.

## Weaknesses and blind spots

- **It prices tokens, not sessions.** Nothing explains that in an agent loop the whole history is re-sent each turn, so spend grows faster than the number of turns. The page gives the unit price but not the quantity, and quantity is where bills come from.
- **The worked example flatters caching.** It treats 40,000 tokens as cache reads without charging for writing them. A fair example would add the write (1.25x or 2x on those tokens) and say how many turns are needed to break even.
- **One-hour, single-turn example.** It does not show a long agent run, subagents, or retries, the cases people actually ask about.
- **Hidden-cost ambiguity.** Output tokens are 5x input everywhere, yet the page says nothing about thinking tokens, effort levels or verbosity, which drive output.
- **Missing numbers.** Free credit amount is not given; combined Batch + cache multiplier is not computed; no cache TTL guidance for agents that pause longer than 5 minutes.
- **Fast mode is a research preview.** The prices ($8/$40 on Opus 5.5) may change; unlisted for AWS and partner clouds.
- **Stacking is asserted, not shown.** "Modifiers stack" with no table for, say, Batch + 1h cache + US inference.
- **Vendor source.** No independent measurement, and no comparison with other providers.
- **Subscriptions absent.** Claude Code or Max plans are not covered; only API prices are.

## Applicability

The page is a reference table, not a method. It is useful as the price input to a cost model, and not much more.

**Relevance to my work**
- **AI/ML engineering:**
  - Use the table as the unit-price source for any cost estimate (Haiku 4.5 at $1/$5 versus Sonnet 5.5 at $2/$10 is a 2x gap per step, and Opus 5.5 at $4/$20 is another 2x on top).
  - Re-price any benchmark that compares old and new models with the 1.3x tokenizer factor, or the comparison is biased in favour of the old one.
  - Offline evals, labelling and batch scoring should go through the Batch API (half price) unless fast mode is needed.
- **Agentic systems:**
  - Each tool-enabled request carries fixed overhead; keep the toolset small and cache the tool definitions (computer and browser toolsets cost thousands of tokens per call).
  - Cap web fetch with `max_content_tokens`; a PDF is about 125k tokens, which is more than Opus input spend on many whole sessions.
  - Managed Agents add $0.08 per running hour. This is small next to tokens, so do not optimise it first.
  - Cache TTL matters: a 5-minute cache expires during long tool calls or human waits, so choose the 1-hour write when pauses are likely.
- **Elisity data platform:**
  - Bulk jobs on Athena-derived data (summarising findings, classifying device or policy records) fit Batch: 50% off, no latency need.
  - US-only inference costs +10%. Check whether customer data rules require it before enabling `inference_geo: "us"`; do not turn it on by default.
  - If Elisity already buys through AWS, CCU billing and private offers may matter; the page only describes the mechanism, not the discount.

## What this changes

- Stop using "cache read = 0.1x" as a universal number; look up the model first.
- Compare models by cost per task, not per MTok, because of the tokenizer change.
- Treat Batch as the default for any job a human is not waiting on.
- Add a cache-write line to every cost estimate, and a turn-count assumption.
- It does not change how to reduce a session bill. That needs context-growth analysis, which this page does not provide (see the cost-optimisation topic notes).

## Verdict

An accurate and useful price reference, with a few details (variable cache multipliers, tokenizer effect, Managed Agents runtime fee) that older rules of thumb get wrong. It offers no method, and its one worked example is incomplete. Keep it as the source of unit prices for the cost-optimisation article and models, and pair it with session-level analysis for real savings.

**trial** (use its numbers in a cost model and verify the stacked-modifier cases against a real invoice)
