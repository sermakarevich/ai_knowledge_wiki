> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Pricing - Claude Platform Docs — In Plain Language

## What is this about?

This is the official price list for using Claude through Anthropic's API. Think of it like a utility bill. You do not pay a flat fee. You pay for how much "text" goes in and how much comes out.

The unit of measure is the **token**. A token is a small piece of text. Roughly, 1 token is about 4 characters, or three quarters of an English word. Prices are quoted per **million tokens** (MTok).

The page covers four things:

- The base price of each Claude model.
- Add-ons and discounts that change that price.
- The extra costs of using tools, such as web search.
- Practical details: free credits and how to pay.

## Why does it matter?

Two people can run the same task and get very different bills. The reasons are easy to miss.

- **Model choice moves the price a lot.** Claude Fable 5.1 costs $10 per million input tokens. Haiku 4.5 costs $1. That is a tenfold difference.
- **Output costs more than input.** Output tokens are priced about five times higher than input tokens on every current model.
- **Hidden costs exist.** Newer models (4.7 and later) use a new tokenizer. It splits the same text into about 30% more tokens. The price per token may look the same, but the bill can be higher.
- **Tools add overhead you never typed.** Turning on a tool silently adds a built-in instruction to every request. A computer-use toolset adds about 4,500 tokens, and a browser toolset adds about 6,600.
- **The discounts are big.** Used well, caching and batching can cut a bill by half or by roughly 90% on the repeated part.

## How does it work?

**Step 1: Start with a base price.** Each model has four prices: input, output, cache write and cache read. Current examples (input / output per MTok):

| Model | Input | Output |
|---|---|---|
| Fable 5.1 | $10 | $50 |
| Opus 5.5 | $4 | $20 |
| Sonnet 5.5 | $2 | $10 |
| Haiku 4.5 | $1 | $5 |

**Step 2: Apply modifiers.** They stack on top of each other.

- **Prompt caching.** Claude can remember the part of your prompt that does not change. Saving it costs a little extra: 1.25x for a 5-minute memory, 2x for a 1-hour memory. Reading it back later costs only 0.1x, or even less on some models. A 5-minute cache pays off after one reuse, and a 1-hour cache after two.
- **Batch API.** If you can wait for results, you get 50% off input and output. Sonnet 5.5 drops to $1 / $5.
- **US-only processing.** If you require your data to be processed in the US, add 10% (1.1x) on all token types.
- **Fast mode.** Some Opus models can answer much faster at a premium price. Opus 5.5 costs $8 / $40 in fast mode. It is a research preview and is not available with Batch.

**Step 3: Long inputs cost the normal rate.** On Claude 4.6 and later, the full 1 million token window is billed at the standard rate. A huge 900,000-token request costs the same per token as a tiny one.

**Step 4: Add tool costs.**

- Every tool adds a built-in instruction (for example, 286 tokens on Opus 5.5).
- Web search costs $10 per 1,000 searches, plus tokens for the results.
- Web fetch has no extra fee, but pages can be large. A 500 kB PDF is about 125,000 tokens, so cap it with `max_content_tokens`.
- Code execution is free next to web search or fetch. Otherwise it is billed by container time, after 1,550 free hours a month.
- **Managed Agents** (Claude running a long job for you) charge normal token rates plus $0.08 per hour of running time. Idle waiting is not counted, and the Batch discount does not apply.

**Worked example.** A one-hour Opus 5 coding session uses 50,000 input and 15,000 output tokens. It costs $0.705. If 40,000 of the input tokens come from the cache, the cost falls to $0.525. That is about 26% cheaper from one setting.

**Other clouds.** On Claude Platform on AWS and Claude in Microsoft Foundry, usage is converted into "Claude Consumption Units" at $0.01 each. It appears as one line on your AWS or Azure bill. Amazon Bedrock and Google Cloud set their own prices.

## Where can this be used?

- **Budgeting a new project.** Estimate tokens per task, multiply by the model price, then apply your expected discounts.
- **Picking a model.** Use Haiku for simple jobs, Sonnet for most production work, and Opus or Fable for the hardest reasoning.
- **Overnight or bulk jobs.** Summarizing thousands of documents, classifying data or running evaluations can go through Batch for half price.
- **Chatbots and agents with long, repeated instructions.** Prompt caching is the main saver here.
- **Agent builders.** The tool overhead numbers help you predict why a "small" request costs more than expected.
- **Compliance-sensitive teams.** The 1.1x US-only option has a clear price tag.
- **Enterprise buyers.** Custom limits, volume discounts and invoicing are arranged through sales.

## Conclusions & takeaways

1. **Choose the cheapest model that does the job.** This is the biggest lever, because the gap between models is up to 10x.
2. **Cache anything repeated.** Reads are 10% of the normal input price or less, and even a single reuse repays a 5-minute write.
3. **Batch anything that can wait.** It is a flat 50% off, and it combines with caching.
4. **Watch output length.** Output tokens cost about five times what input tokens cost.
5. **Budget for hidden tokens.** Tool instructions, tool definitions, search results and the 30% tokenizer change all add up.
6. **Do not fear long context for price reasons.** There is no surcharge for the 1M window on recent models. You still pay for every token you send.
7. **Measure.** The page's own advice is to track token usage in the Claude Console and look for savings.

Gaps to note: the page does not state how much free credit new users receive. It also gives no single combined multiplier for Batch plus caching, so you must multiply the two yourself.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Token | A small chunk of text, about 4 characters. It is the unit you are billed in. |
| MTok | One million tokens. All prices on the page are quoted per MTok. |
| Input / output tokens | Input is what you send to Claude. Output is what Claude writes back. Output costs more. |
| Prompt caching | Saving the unchanged part of your prompt so later requests can reuse it cheaply. |
| Cache write / cache read | Paying once to store the prompt, then paying a small fraction to reuse it. |
| Batch API | Sending many requests to be processed later, at half price. |
| Fast mode | A paid option for much quicker answers on some Opus models. |
| Data residency (`inference_geo`) | A setting that keeps processing in the US, for a 10% surcharge. |
| Context window | How much text Claude can consider at once. It is up to 1 million tokens on recent models. |
| Tokenizer | The tool that cuts text into tokens. A new one can create more tokens from the same text. |
| Managed Agents | A service where Claude runs long jobs for you, billed by tokens plus session-hours. |
| CCU | Claude Consumption Unit. It is a $0.01 billing unit used on AWS and Azure marketplaces. |
