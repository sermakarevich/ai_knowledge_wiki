---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Pricing - Claude Platform Docs

### Q1. What are the four price components set per model, and what are the input/output prices per million tokens for Opus 5.5 and Sonnet 5.5?
> [!tip]- Answer
> Each model has a price for input, output, cache writes and cache reads, all per million tokens. Opus 5.5 is $4 input / $20 output, and Sonnet 5.5 is $2 / $10. See [[wiki/01-model-pricing-and-modifiers|Model Pricing and Modifiers]].

### Q2. How many cache reads does it take for prompt caching to pay off with a 5-minute write versus a 1-hour write, and why?
> [!tip]- Answer
> A 5-minute write costs 1.25x base input and a 1-hour write costs 2x, while a read costs about 0.1x. So one read pays off the 5-minute write and two reads pay off the 1-hour write. Some models have cheaper reads (0.025x on Fable 5.1 and Mythos 5.1, 0.05x on Opus 5.5). See [[wiki/01-model-pricing-and-modifiers|Model Pricing and Modifiers]].

### Q3. Name the modifiers that stack on top of base token prices, and which one cannot be combined with fast mode.
> [!tip]- Answer
> Prompt caching multipliers, the Batch API 50% discount, US-only inference (1.1x) and fast mode all stack. Fast mode is not available with the Batch API. See [[wiki/01-model-pricing-and-modifiers|Model Pricing and Modifiers]].

### Q4. Why might a bill rise on Claude 4.7 or later even if the price per token is unchanged, and what is the long-context surcharge?
> [!tip]- Answer
> Claude 4.7 and later use a newer tokenizer that produces about 30% more tokens for the same text. There is no long-context surcharge: Claude 4.6 and later include the full 1M window at standard rates, so a 900k request costs the same per token as a 9k one. See [[wiki/01-model-pricing-and-modifiers|Model Pricing and Modifiers]].

### Q5. Besides tokens you send and receive, what hidden or extra costs does enabling tools add?
> [!tip]- Answer
> A hidden tool-use system prompt (286 tokens on Opus 5.5 and Sonnet 5.5, 496 on Haiku 4.5), per-tool definition tokens (bash 325 or 244, text editor 700, computer about 4,500, browser about 6,600), and usage fees such as $10 per 1,000 web searches. Web fetch has no fee, but a large PDF (about 500 kB) can be about 125,000 tokens. See [[wiki/02-tool-use-pricing|Tool use pricing]].

### Q6. How does Claude Managed Agents billing work, and what does it not get?
> [!tip]- Answer
> Tokens are billed at normal model rates with caching multipliers, plus $0.08 per session-hour counted only while the session is running (idle time is free). Batch API discounts and partner-cloud pricing do not apply. In the worked example, a one-hour Opus 5 session costs $0.705, or $0.525 with 40,000 cached input tokens. See [[wiki/02-tool-use-pricing|Tool use pricing]].

### Q7. Evaluation: You run a nightly job over thousands of documents with a long shared instruction prefix, and a new team wants a free trial. Which levers would you recommend, and what does the page leave unclear?
> [!tip]- Answer
> Use the Batch API (50% off) combined with prompt caching for the shared prefix, and pick the smallest model that does the job (e.g. Sonnet 5.5 or Haiku 4.5). The discounts combine, but the page gives no combined multiplier and points to the caching section. For trials, new users get a small, unspecified amount of free credits; extended enterprise trials go through sales. See [[wiki/03-free-tiers-and-trials|Free Tiers and Trials]].
