> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Model Pricing and Modifiers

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

---

## Model pricing
"This page provides detailed pricing information for Anthropic's models and features. All prices are in USD." For current prices the page points to claude.com/pricing. (The chunk begins with a cookie-consent banner, which has no pricing content.)

All prices are per million tokens (MTok).

| Model | Input | Output | 5m write | 1h write | Hits and refreshes |
|---|---|---|---|---|---|
| Claude Fable 5.1 (demanding reasoning, long-horizon agentic work) | $10 | $50 | $12.50 | $20 | $0.25 |
| Claude Opus 5.5 (long-running agentic coding, knowledge work) | $4 | $20 | $5 | $8 | $0.20 |
| Claude Sonnet 5.5 (best combination of speed and intelligence) | $2 | $10 | $2.50 | $4 | $0.20 |
| Claude Haiku 4.5 (fastest, near-frontier intelligence) | $1 | $5 | $1.25 | $2 | $0.10 |

### Additional models

| Model | Input | Output | 5m write | 1h write | Hits and refreshes |
|---|---|---|---|---|---|
| Claude Mythos 5.1 | $10 | $50 | $12.50 | $20 | $0.25 |
| Claude Fable 5 | $10 | $50 | $12.50 | $20 | $1 |
| Claude Mythos 5 | $10 | $50 | $12.50 | $20 | $1 |
| Claude Opus 5 | $5 | $25 | $6.25 | $10 | $0.50 |
| Claude Opus 4.8 | $5 | $25 | $6.25 | $10 | $0.50 |
| Claude Opus 4.7 | $5 | $25 | $6.25 | $10 | $0.50 |
| Claude Opus 4.6 | $5 | $25 | $6.25 | $10 | $0.50 |
| Claude Opus 4.5 | $5 | $25 | $6.25 | $10 | $0.50 |
| Claude Opus 4.1 | $15 | $75 | $18.75 | $30 | $1.50 |
| Claude Opus 4 | $15 | $75 | $18.75 | $30 | $1.50 |
| Claude Sonnet 5 | $2 | $10 | $2.50 | $4 | $0.20 |
| Claude Sonnet 4.6 | $3 | $15 | $3.75 | $6 | $0.30 |
| Claude Sonnet 4.5 | $3 | $15 | $3.75 | $6 | $0.30 |
| Claude Sonnet 4 | $3 | $15 | $3.75 | $6 | $0.30 |
| Claude Haiku 3.5 | $0.80 | $4 | $1 | $1.60 | $0.08 |

### Additional notes
- "All other models use the standard 0.1x multiplier." (for cache hits)
- "Claude 4.7 and later models and Claude Mythos Preview use a newer tokenizer that contributes to their improved performance on a wide range of tasks. This tokenizer produces approximately 30% more tokens for the same text. The exact increase depends on the content and workload shape. Claude Sonnet 4.6 and earlier models use the previous tokenizer."

## Cloud platform pricing
This covers partner-operated clouds, where the cloud provider invoices you. Claude models are available on Amazon Bedrock and Google Cloud; official pricing is on their own pricing pages. Anthropic-operated platforms billed through a marketplace (Claude Platform on AWS, Claude in Microsoft Foundry) are described below.

## Claude Platform on AWS pricing
Billed through AWS Marketplace in Claude Consumption Units (CCUs). Anthropic rates token usage in USD at standard per-model, per-feature rates, applies any negotiated discount, converts to CCUs at $0.01 per CCU, and reports the quantity to AWS hourly. The AWS bill shows a single CCU line item.

| Concept | Details |
|---|---|
| Billing unit | Claude Consumption Unit (CCU) |
| CCU price | $0.01 per CCU (fixed; discounts apply at token-to-CCU conversion, not to the CCU price) |
| Conversion | Token usage rated in USD at standard per-model, per-feature rates (same as Claude API pricing), then converted to CCUs at $0.01 per CCU |
| Billing cadence | Hourly metering to AWS Marketplace; monthly invoices |
| Payment model | Arrears only (postpaid); no prepaid credits |
| Discounts | Applied as fewer CCUs metered |
| Tax | Pre-tax metering; AWS Marketplace handles tax |
| Cost visibility | Real-time breakdown in the Claude Console (access through the AWS Console); AWS Cost Explorer shows aggregated CCU |

### Inference geography
For Claude 4.6 and later, `inference_geo: "us"` applies a 1.1x pricing multiplier; `inference_geo: "global"` (default) uses standard pricing.

### Private offers
On sign-up via the AWS Console Claude Platform on AWS page, the console looks up any private offer tied to your account and prompts you to accept it in AWS Marketplace. Terms come from your Anthropic account representative.

## Claude in Microsoft Foundry pricing
Same CCU model, billed via Azure Marketplace.

| Concept | Details |
|---|---|
| Billing unit | Claude Consumption Unit (CCU) |
| CCU price | $0.01 per CCU (fixed; discounts apply at token-to-CCU conversion, not to the CCU price) |
| Conversion | Token usage rated in USD at standard per-model, per-feature rates (same as Claude API pricing), then converted to CCUs at $0.01 per CCU |
| Billing cadence | Hourly metering to the Azure Marketplace; monthly invoices |
| Payment model | Arrears only (postpaid); no prepaid credits |
| Discounts | Applied as fewer CCUs metered |
| Tax | Pre-tax metering; Azure Marketplace handles tax |
| Cost visibility | Azure Cost Management shows aggregated CCU |

### Inference geography (Foundry)
Deployments on Azure can use the US Data Zone Standard deployment type, which keeps inference in the United States. It is equivalent to `inference_geo: "us"` on the Claude API and carries the same 1.1x multiplier.

## Prompt caching
Caching "reduces costs and latency by reusing previously processed portions of your prompt across API calls", reading from cache "at a fraction of the standard input price".

Two ways to enable it:
- **Automatic caching:** add one `cache_control` field at the top level of the request; the system manages breakpoints as conversations grow. Recommended starting point for most use cases.
- **Explicit cache breakpoints:** place `cache_control` on individual content blocks for fine-grained control.

| Cache operation | Multiplier | Duration |
|---|---|---|
| 5-minute cache write | 1.25x base input price | Cache valid for 5 minutes |
| 1-hour cache write | 2x base input price | Cache valid for 1 hour |
| Cache read (hit) | 0.1x base input price (0.025x on Claude Fable 5.1 and Claude Mythos 5.1; 0.05x on Claude Opus 5.5) | Same duration as the preceding write |

- Write tokens are charged when content is first stored; read tokens when a later request retrieves it.
- A hit costs 10% of standard input price, so caching pays off after one read for the 5-minute duration (1.25x write) or two reads for the 1-hour duration (2x write).
- On Fable 5.1 and Mythos 5.1 a hit costs 2.5% of standard input ($0.25 per million tokens). On Opus 5.5 a hit costs 5% ($0.20 per million tokens).
- "These multipliers stack with other pricing modifiers, including the Batch API discount and data residency."

## Data residency pricing
For Claude 4.6 and later, US-only inference via `inference_geo` carries a 1.1x multiplier on all token categories (input, output, cache writes, cache reads). Global routing (default) is standard price.
- Applies to the Claude API (first-party) and Claude Platform on AWS; on Foundry it applies to US Data Zone Standard deployments.
- Bedrock and Google Cloud have independent regional pricing.
- Earlier models do not support `inference_geo` and always use standard pricing; requests that include the parameter on them return a 400 error.

## Fast mode pricing
Fast mode (research preview) gives significantly faster output for Opus 5.5, Opus 5 and Opus 4.8 at premium pricing. It applies across the full context window, including requests over 200k input tokens, and is available on the Claude API (first-party) only, not on Claude Platform on AWS or partner clouds.

| Model | Input | Output |
|---|---|---|
| Claude Opus 5.5 | $8 / MTok | $40 / MTok |
| Claude Opus 5 / Claude Opus 4.8 | $10 / MTok | $50 / MTok |

- Not available on Opus 4.7 (requests with `speed: "fast"` return an error) or Opus 4.6 (runs at standard speed, billed at standard rates).
- Prompt caching and data residency multipliers apply on top of fast mode pricing.
- Fast mode is not available with the Batch API.

## Batch processing
The Batch API processes large volumes asynchronously with "a 50% discount on both input and output tokens."

| Model | Batch input | Batch output |
|---|---|---|
| Claude Fable 5.1 | $5 | $25 |
| Claude Opus 5.5 | $2 | $10 |
| Claude Sonnet 5.5 | $1 | $5 |
| Claude Haiku 4.5 | $0.50 | $2.50 |
| Claude Mythos 5.1 | $5 | $25 |
| Claude Fable 5 | $5 | $25 |
| Claude Mythos 5 | $5 | $25 |
| Claude Opus 5 | $2.50 | $12.50 |
| Claude Opus 4.8 / 4.7 / 4.6 / 4.5 | $2.50 | $12.50 |
| Claude Opus 4.1 / Opus 4 | $7.50 | $37.50 |
| Claude Sonnet 5 | $1 | $5 |
| Claude Sonnet 4.6 / 4.5 / 4 | $1.50 | $7.50 |
| Claude Haiku 3.5 | $0.40 | $2 |

## Long context pricing
"Claude 4.6 and later models and Claude Mythos Preview include the full 1M token context window at standard pricing. (A 900k-token request is billed at the same per-token rate as a 9k-token request.) Prompt caching and batch processing discounts apply at standard rates across the full context window."

**Covers:** Cookie banner through Long context pricing (the whole page body up to the end of the chunk, including the Prompt caching section).
