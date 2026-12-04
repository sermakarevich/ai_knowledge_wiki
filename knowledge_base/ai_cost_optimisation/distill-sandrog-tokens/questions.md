---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Are AI Companies Deliberately Teaching Us to Spend More Tokens? - DEV CommunityNavigation menuSearchSearchCloseMore...Copy link

### Q1. What does a routine business question cost in a typical agentic setup versus as a precise structured query?
> [!tip]- Answer
> A routine question such as a credit check or order status costs ~27,000 tokens in a typical agentic setup. Asked as a precise structured query to the system owning the data, the same question costs ~700 tokens, sometimes less. The answer and correctness are the same at about 2.6% of the cost. See [[wiki/01-the-number-that-started-this|The number that started this]].

### Q2. How large is the token gap between the two setups, and what does it represent?
> [!tip]- Answer
> The gap is ~26,300 tokens that are not needed for the answer itself. It is the difference between ~27,000 tokens agentic and ~700 tokens structured for the same correct result. That gap is the overhead the digest calls coordination noise. See [[wiki/01-the-number-that-started-this|The number that started this]].

### Q3. Which five components make up the ~27,000-token agentic cost?
> [!tip]- Answer
> The cost comes from the system prompt, tool schemas, full conversation history resent because the API is stateless, a few rounds of tool calls, and thinking tokens padding every turn. Together these per-turn and per-request additions accumulate to ~27,000 tokens for one routine answer. None of them changes the final answer for a deterministic lookup. See [[wiki/01-the-number-that-started-this|The number that started this]].

### Q4. What does "shuffling papers" mean in this digest?
> [!tip]- Answer
> "Shuffling papers" is the digest's label for the unneeded ~26,300 tokens: schemas never called, history never used, and reasoning about routing that a deterministic directory could have answered. It is coordination work, not intelligence about the question. The invoice still bills it the same as real thinking. See [[wiki/01-the-number-that-started-this|The number that started this]].

### Q5. What does the packed-bar analogy claim about a bloated context window?
> [!tip]- Answer
> A bloated context window is like trying to hear a question in a packed bar with music blaring and fifty conversations colliding. The model is not thinking harder about the question; it is straining to hear it through noise. Effort shifts from understanding to filtering, while the answer itself stays unchanged. See [[wiki/01-the-number-that-started-this|The number that started this]].

### Q6. Why does the digest say signal and noise are indistinguishable to the invoice?
> [!tip]- Answer
> The billing meter charges the same per token whether the token carries real reasoning or filtering effort caused by bloat. Straining to hear through uncalled schemas and resent history therefore costs as much as thinking. The digest frames that indistinguishability as a business model, not a technical limitation. See [[wiki/01-the-number-that-started-this|The number that started this]].

### Q7. A team routes routine lookups such as compliance flags through a general agentic loop. What should it change, and why?
> [!tip]- Answer
> It should route deterministic lookups as precise structured queries to the system owning the data instead of the general agentic loop. That preserves the same answer and correctness at roughly 2.6% of the token cost by removing schemas, history, and routing overhead. The saved ~26,300 tokens per question are pure coordination noise worth cutting first. See [[wiki/01-the-number-that-started-this|The number that started this]].
