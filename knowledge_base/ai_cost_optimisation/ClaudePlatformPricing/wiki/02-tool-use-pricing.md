> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tool use pricing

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

---

## Tool use pricing

Tool use requests are priced on:
- The total number of input tokens sent to the model (including in the tools parameter)
- The number of output tokens generated
- For server-side tools, additional usage-based pricing (for example, web search charges per search performed)

"Client-side tools are priced the same as any other Claude API request, although server-side tools can incur additional charges based on their specific usage."

Extra tokens come from the `tools` parameter (names, descriptions, schemas), `tool_use` content blocks in requests and responses, and `tool_result` content blocks in requests.

The API also adds a special tool-use system prompt. The table assumes at least 1 tool is provided; with no tools, a tool choice of `none` uses 0 additional tokens. These counts are added to normal input and output tokens.

| Model | auto, none | any, tool |
|---|---|---|
| Claude Opus 5.5 | 286 | – |
| Claude Sonnet 5.5 | 286 | – |
| Claude Haiku 4.5 | 496 | 588 |
| Claude Opus 5 | 286 | 406 |
| Claude Opus 4.8 | 290 | 410 |
| Claude Opus 4.7 | 675 | 804 |
| Claude Opus 4.6 | 497 | 589 |
| Claude Opus 4.5 | 496 | 588 |
| Claude Opus 4.1 | 313 | 315 |
| Claude Opus 4 | 313 | 315 |
| Claude Sonnet 5 | 354 | 474 |
| Claude Sonnet 4.6 | 497 | 589 |
| Claude Sonnet 4.5 | 496 | 588 |
| Claude Sonnet 4 | 313 | 315 |
| Claude Haiku 3.5 | 264 | 355 |

(The source lists no any/tool figure for Opus 5.5 and Sonnet 5.5.)

## Specific tool pricing

### Bash tool
Adds input tokens on top of the per-model tool-use system prompt:

| Model | Additional input tokens |
|---|---|
| Claude Opus 5, Opus 4.8, Opus 4.7 | 325 |
| Claude Opus 4.6, Sonnet 4.6, and earlier | 244 |

Further tokens come from command outputs (stdout/stderr), error messages, and large file contents.

### Code execution tool
- Free when used with web search or web fetch: "When web_search_20260209 (or later) or web_fetch_20260209 (or later) is included in your API request, there are no additional charges for code execution tool calls beyond the standard input and output token costs."
- Otherwise billed by execution time, tracked separately from tokens: minimum 5 minutes; 1,550 free hours per organization per month; beyond that $0.05 per hour, per container.
- If files are in the request, execution time is billed even if the tool is not called, because files are preloaded onto the container.
- Usage appears as `server_tool_use.code_execution_requests` in the response.

### Text editor tool
Standard input/output token pricing plus extra input tokens: `text_editor_20250429` (Claude 4.x) adds 700 tokens.

### Web search tool
- $10 per 1,000 searches, plus standard token costs for search-generated content.
- Results are counted as input tokens, both in search iterations within one turn and in later turns.
- Each search counts as one use regardless of number of results; failed searches are not billed.
- Usage appears as `server_tool_use.web_search_requests`.

### Web fetch tool
- No additional charge; only standard token costs for fetched content.
- Use `max_content_tokens` to guard against fetching large content.
- Typical sizes: average web page (10 kB) ~2,500 tokens; large documentation page (100 kB) ~25,000 tokens; research paper PDF (500 kB) ~125,000 tokens.

### Computer use tool
Standard tool use pricing.
- `computer_toolset_20260801` with default members adds about 4,500 input tokens (about 4,520 on Claude Fable 5, Mythos 5, Opus 5, Opus 4.8; about 4,590 on Sonnet 5). This covers member definitions and the tool-use system prompt. Disabling zoom removes about 410 tokens. The exact count is in the response usage and can be estimated with the token counting endpoint.
- Earlier versions (`computer_20251124`, `computer_20250124`): 466–499 tokens of system prompt overhead; about 735 input tokens per tool definition (measured with `computer_20250124`).
- Extra consumption: screenshot and zoom images in tool results (billed as image input) and tool execution results.

### Browser use tool
Standard tool use pricing.
- `browser_toolset_20260801` with default members adds about 6,600 input tokens (about 6,610 on Fable 5, Mythos 5, Opus 5, Opus 4.8; about 6,670 on Sonnet 5). Enabling all four optional members adds about 880 tokens; disabling members reduces the count.
- Extra consumption: screenshot and zoom images, and text tool results such as accessibility trees, page text, and console or network entries.

## Claude Managed Agents pricing
Billed on two dimensions: tokens and session runtime.

### Tokens
- All tokens billed at Model pricing rates; prompt caching multipliers apply identically.
- Web search inside a session costs the standard $10 per 1,000 searches.
- On Claude Platform on AWS, token and runtime charges convert to Claude Consumption Units at the standard rate.
- Fast mode premium pricing applies when an agent's `model.speed` is `"fast"`.
- Data residency: when `model.inference_geo` is pinned to `"us"`, tokens are billed at 1.1x standard rates.

Modifiers that do not apply:

| Modifier | Why it doesn't apply |
|---|---|
| Batch API discount | Sessions are stateful and interactive. There is no batch mode. |
| Cloud platform pricing | Not available on partner-operated cloud platforms. |

### Session runtime
| SKU | Rate | Metering |
|---|---|---|
| Session runtime | $0.08 per session-hour | running status duration |

Runtime is measured to the millisecond and accrues only while status is running. Idle time (waiting for the next message or tool confirmation), rescheduling, or terminated time does not count.

### Worked example
One-hour coding session on Claude Opus 5, 50,000 input and 15,000 output tokens:

| Line item | Calculation | Cost |
|---|---|---|
| Input tokens | 50,000 × $5 / 1,000,000 | $0.25 |
| Output tokens | 15,000 × $25 / 1,000,000 | $0.375 |
| Session runtime | 1.0 hour × $0.08 | $0.08 |
| Total | | $0.705 |

With prompt caching and 40,000 of the input tokens as cache reads:

| Line item | Calculation | Cost |
|---|---|---|
| Uncached input tokens | 10,000 × $5 / 1,000,000 | $0.05 |
| Cache read tokens | 40,000 × $5 × 0.1 / 1,000,000 | $0.02 |
| Output tokens | 15,000 × $25 / 1,000,000 | $0.375 |
| Session runtime | 1.0 hour × $0.08 | $0.08 |
| Total | | $0.525 |

### Cost optimization strategies
- Use appropriate models: Haiku for simple tasks, Sonnet for most production workloads, Opus for the most complex reasoning
- Implement prompt caching: reduce costs for repeated context
- Batch operations: use the Batch API for non-time-sensitive tasks
- Monitor usage patterns: track token consumption to find optimization opportunities

### Rate limits
- Start tier: entry-level limits
- Build tier: increased limits for growing applications
- Scale tier: highest standard limits for production workloads
- Limits beyond Scale or custom pricing: contact sales.

### Volume discounts
Negotiated case by case. Standard tiers use Model pricing; enterprise customers can contact sales for custom pricing; academic and research discounts may be available.

### Enterprise pricing
Custom rate limits, volume discounts, dedicated support, custom terms. Contact sales@anthropic.com or the Claude Console.

## Billing and payment
- Billing is based on actual monthly usage
- All payments in USD
- Credit card and invoicing options available
- Usage tracking in the Claude Console

### How is token usage calculated?
"As a rough estimate, 1 token is approximately 4 characters or 0.75 words in English. The exact count varies by language and content type."

**Covers:** "Tool use pricing" through "How is token usage calculated?" (whole chunk 02)
