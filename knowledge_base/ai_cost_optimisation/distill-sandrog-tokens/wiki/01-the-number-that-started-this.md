> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# The number that started this
**In one sentence:** A routine business answer costs ~27,000 tokens in a typical agentic setup versus ~700 tokens as a precise structured query (2.6% of the cost), because the extra ~26,300 tokens are coordination noise that the invoice bills the same as real thinking.
## Key points
- A routine business question (credit check, compliance flag, order status) costs ~27,000 tokens in a typical agentic setup.
- The same question asked as a precise, structured query to the system owning the data costs ~700 tokens, sometimes less.
- Same answer and same correctness at 2.6% of the cost, leaving ~26,300 tokens unneeded.
- The ~27,000-token cost comes from system prompt, tool schemas, full conversation history resent because the API is stateless, a few rounds of tool calls, and thinking tokens padding every turn.
- The extra ~26,300 tokens are "shuffling papers": uncalled schemas, unused history, and routing reasoning a deterministic directory could have answered.
- A bloated context window is a packed bar: the model strains to hear the question through noise rather than thinking harder about it, spending effort on filtering instead of understanding.
- To the invoice, signal and noise are indistinguishable: the model bills the same for thinking and for straining to hear.
---
## The 27,000 vs 700 comparison
**Covers:** "The number that started this" section (routine-question cost comparison)

| Setup | Cost | Detail |
|---|---|---|
| Typical agentic setup | ~27,000 tokens | System prompt, tool schemas, full history resent (stateless API), tool-call rounds, per-turn thinking tokens |
| Precise structured query to data owner | ~700 tokens, sometimes less | Same answer, same correctness |
| Ratio | 2.6% of the cost | ~26,300 tokens not needed |

## The packed-bar analogy
Ten seconds of calm attention in a quiet office versus shouting, repeating, and leaning in inside a packed bar with music blaring and fifty conversations colliding: the answer does not change, but effort goes to filtering, not understanding.

> "A bloated context window is a packed bar. The model isn't thinking harder about your question, it's straining to hear it."

The chunk names this the cocktail party problem: audio engineering spent decades building models to remove that noise, and prompt-by-prompt context bloat rebuilds it at scale.

## Signal and noise bill the same
> "The 26,300 tokens you didn't need weren't 'intelligence.' They were shuffling papers: schemas you weren't calling, history you weren't using, reasoning about routing that a directory could have answered deterministically, the noise floor of the bar."

> "To the invoice, signal and noise are indistinguishable. That's not a technical limitation. That's a business model."
