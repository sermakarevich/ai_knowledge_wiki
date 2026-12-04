> [[index|Wiki]] | [[summary|Summary]]
# Are AI Companies Deliberately Teaching Us to Spend More Tokens? - DEV CommunityNavigation menuSearchSearchCloseMore...Copy link — Digest

## 1. [[wiki/01-the-number-that-started-this|The number that started this]]
**In one sentence:** A routine business answer costs ~27,000 tokens in a typical agentic setup versus ~700 tokens as a precise structured query (2.6% of the cost), because the extra ~26,300 tokens are coordination noise that the invoice bills the same as real thinking.
- A routine business question (credit check, compliance flag, order status) costs ~27,000 tokens in a typical agentic setup.
- The same question asked as a precise, structured query to the system owning the data costs ~700 tokens, sometimes less.
- Same answer and same correctness at 2.6% of the cost, leaving ~26,300 tokens unneeded.
- The ~27,000-token cost comes from system prompt, tool schemas, full conversation history resent because the API is stateless, a few rounds of tool calls, and thinking tokens padding every turn.
- The extra ~26,300 tokens are "shuffling papers": uncalled schemas, unused history, and routing reasoning a deterministic directory could have answered.
- A bloated context window is a packed bar: the model strains to hear the question through noise rather than thinking harder about it, spending effort on filtering instead of understanding.
- To the invoice, signal and noise are indistinguishable: the model bills the same for thinking and for straining to hear.

## The argument in five moves
1. A routine business question costs ~27,000 tokens in a typical agentic setup.
2. The same question put as a precise structured query to the system owning the data costs ~700 tokens with the same answer and correctness.
3. The gap — ~26,300 tokens — comes from system prompt, tool schemas, resent history, tool-call rounds, and per-turn thinking tokens.
4. That overhead is coordination noise ("shuffling papers"), which forces the model to strain to hear like in a packed bar rather than think harder.
5. To the invoice, signal and noise are indistinguishable — and that indistinguishability is a business model.
