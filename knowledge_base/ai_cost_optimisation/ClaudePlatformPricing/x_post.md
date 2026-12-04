> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Pricing - Claude Platform Docs — X post

## Post

Opus 5.5 looks 20% cheaper than Opus 4.6: $4 vs $5 per million input tokens.

But Claude 4.7 and later split the same text into about 30% more tokens. So the same job costs about 4% more (0.8 x 1.3).

Compare models by cost per task, not price per token. Do you?

## Long version

Opus 5.5 looks 20% cheaper than Opus 4.6: $4 vs $5 per million input tokens.

But Claude 4.7 and later split the same text into about 30% more tokens. So the same job costs about 4% more (0.8 x 1.3).

Compare models by cost per task, not price per token.

The same check on Sonnet 5.5 ($2 vs $3 for Sonnet 4.6) gives 0.67 x 1.3, about 13% cheaper. So newer is not always more expensive, but you only find out by doing the math.

Two more things the price page says that old rules of thumb get wrong:
- cache reads are not always 0.1x of input: 0.05x on Opus 5.5, 0.025x on Fable 5.1
- the Batch API takes 50% off, for any job nobody is waiting on

The page is Anthropic's own price list. It gives the price per token, not what a session costs. Do you re-price your model comparisons?

## Reply

Anthropic, Claude Platform Docs, 2026: https://platform.claude.com/docs/en/about-claude/pricing

## Media

none

## Why this angle

The take rests on critical_thinking.md: "Compare models by cost per task, not per MTok, because of the tokenizer change." It is the one point on the page that changes a decision and that people miss. The Opus 4.6 price ($5/$25) comes from the critical thinking's own check. Other options: variable cache-read multipliers, Batch as the default for non-urgent work, or the missing session-level view.
