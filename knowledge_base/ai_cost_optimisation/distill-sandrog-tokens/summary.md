# Are AI Companies Deliberately Teaching Us to Spend More Tokens? - DEV CommunityNavigation menuSearchSearchCloseMore...Copy link
**Article:** [Are AI Companies Deliberately Teaching Us to Spend More Tokens?](https://dev.to/sandrog/are-ai-companies-deliberately-teaching-us-to-spend-more-tokens-1cg1) — DEV Community

## Human Readable TL;DR
A simple business question can get the right answer in two different ways, one cheap and one very expensive. The cheap way asks the system that holds the data directly and uses very little computer work. The expensive way uses a helper setup that passes along a lot of extra background material with every request, so the bill is much higher for the same answer. The article argues this extra cost is waste, not better work, and that customers pay for it anyway.

## TL;DR
The piece opens with a cost comparison for a routine business question such as a credit check, compliance flag, or order status: about 27,000 tokens in a typical agentic setup against about 700 tokens for a precise structured query sent to the system that owns the data. The two approaches return the same answer with the same correctness, so the structured query runs at roughly 2.6 percent of the cost and about 26,300 tokens are unneeded overhead. That overhead comes from the system prompt, tool schemas, full conversation history resent on every turn because the API is stateless, several rounds of tool calls, and thinking tokens added at each turn. The article frames this overhead as coordination noise that the invoice treats exactly like genuine reasoning, which raises the question in the title about whether current habits and pricing teach users to accept inflated usage.

---

## Problem & Motivation
The motivation is a striking cost gap observed on ordinary, routine questions where accuracy is not in dispute and the cheaper path already gives the right answer. The concern is that developers and businesses normalize the expensive agentic pattern as the default way to build, so they pay for tens of thousands of tokens without noticing that most of them contribute nothing to the result. The deeper problem is that billing makes no distinction between productive work and the effort of coping with a bloated context, so waste is invisible on the invoice and there is little pressure to remove it. The article is written to make that waste visible and to question whether the ecosystem has a financial reason to keep it in place.

## Main Original Ideas
1. **The 27,000 versus 700 comparison:** a routine business question costs roughly 27,000 tokens through a typical agentic setup but only about 700 tokens as a precise structured query to the data owner, delivering the same answer and correctness at about 2.6 percent of the cost.
2. **Coordination overhead as the cost driver:** the gap is explained by concrete mechanics including the system prompt, declared tool schemas, full history resent because the API is stateless, repeated tool-call rounds, and per-turn thinking tokens that accumulate across the interaction.
3. **Shuffling papers instead of intelligence:** the roughly 26,300 unneeded tokens are characterized as uncalled schemas, unused history, and routing deliberation that a deterministic directory could have resolved, meaning the bulk of the spend is administration rather than reasoning.
4. **Signal and noise billed alike:** the invoice charges the same for tokens that advance understanding and tokens spent merely filtering through clutter, so the pricing layer cannot tell customers when they bought thought and when they bought the strain of coping with noise.

## Key Findings
The central finding is quantitative and practical: for this class of routine question, the agentic path costs on the order of 27,000 tokens while the direct structured path costs on the order of 700 tokens with no loss of answer quality, leaving about 26,300 tokens of avoidable load. The breakdown attributes that load to prompt scaffolding, schema payloads, stateless history replay, multi-round tool use, and repeated thinking allocations rather than to task difficulty. A further finding is interpretive but pointed: because a bloated context forces the model to spend effort separating the question from surrounding material, the extra spend reflects degraded working conditions rather than deeper analysis, yet it is billed at full price.

## Suggestions & Future Directions
The implied direction is to prefer precise, structured queries to the system that owns the data whenever the task is routine and deterministic, instead of routing everything through a general agentic loop. A related suggestion is to treat context hygiene as a cost discipline by trimming unused schemas, avoiding full history replay where possible, and replacing model-based routing with deterministic lookup when a directory can answer the routing question. At the industry level, the article invites readers to question defaults and incentives, asking whether tooling, guidance, and pricing should reward leaner patterns rather than teaching users to accept inflated token counts as normal.

## Authors & Institutions
The piece is an article published on DEV Community under the handle sandrog, with no separate institutional affiliation stated in the distilled material.
