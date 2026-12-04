---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Context Engineering for AI Agents: Lessons from Building Manus

### Q1. Why did Manus choose context engineering over fine-tuning its own model, and what image did the team use for this choice?
> [!tip]- Answer
> Fine-tuning took weeks per iteration, and the author's earlier in-house models became irrelevant overnight when GPT-3 arrived. With context engineering, improvements ship in hours and the product stays independent of the underlying models. The image: "we want Manus to be the boat, not the pillar stuck to the seabed." See [[wiki/01-context-engineering-manus-principles|Context Engineering Principles]].

### Q2. Why is the KV-cache hit rate the key metric for a production agent, and what numbers back this up?
> [!tip]- Answer
> Agent context grows every step while the output stays short, so the input-to-output token ratio in Manus is about 100:1. Cached input on Claude Sonnet costs 0.30 USD/MTok versus 3 USD/MTok uncached, a 10x difference. See [[wiki/01-context-engineering-manus-principles|Context Engineering Principles]].

### Q3. Name the three practices for keeping the KV-cache hit rate high.
> [!tip]- Answer
> Keep the prompt prefix stable (for example, no second-precise timestamp in the system prompt). Keep the context append-only with deterministic serialization, since unstable JSON key order silently breaks the cache. Mark cache breakpoints explicitly, at least at the end of the system prompt. See [[wiki/01-context-engineering-manus-principles|Context Engineering Principles]].

### Q4. Why should you avoid adding or removing tools mid-iteration, and what does Manus do instead?
> [!tip]- Answer
> Tool definitions sit near the front of the context, so any change invalidates the cache for everything after it. Past actions may also refer to tools that no longer exist, which confuses the model. Manus uses a state machine that masks token logits, with consistent action-name prefixes such as `browser_` and `shell_` to restrict whole tool groups. See [[wiki/01-context-engineering-manus-principles|Context Engineering Principles]].

### Q5. Why does Manus use the file system as memory even though models have 128K+ context windows, and what rule applies to compression?
> [!tip]- Answer
> Observations can be huge, performance degrades with length, and long inputs are expensive even with prefix caching. The file system is unlimited, persistent, and directly operable by the agent. Compression must be restorable: drop a web page but keep its URL, or drop a document but keep its path. See [[wiki/01-context-engineering-manus-principles|Context Engineering Principles]].

### Q6. What is recitation in Manus, and what problem does it solve?
> [!tip]- Answer
> Manus keeps rewriting a todo.md file and checking off finished items, which places the goals at the end of the context. A typical task takes about 50 tool calls, so this avoids "lost-in-the-middle" problems and goal drift without any architecture change. See [[wiki/01-context-engineering-manus-principles|Context Engineering Principles]].

### Q7. Why does Manus keep failed actions and error traces in the context instead of cleaning them up?
> [!tip]- Answer
> "Erasing failure removes evidence. And without evidence, the model can't adapt." When the model sees a failed action with its stack trace, it implicitly updates its beliefs and is less likely to repeat the mistake. Manus sees error recovery as a clear sign of true agentic behavior that benchmarks underrepresent. See [[wiki/02-keep-the-wrong-stuff-in|Keep the Wrong Stuff In]].

### Q8. What does "don't get few-shotted" mean for agents, and what is the fix?
> [!tip]- Answer
> Models mimic the pattern of past action-observation pairs, so repetitive tasks (such as reviewing 20 resumes) lead to drift, overgeneralization, or hallucination. The fix is small structured variation: different serialization templates, alternate phrasing, minor noise in order or formatting. "The more uniform your context, the more brittle your agent becomes." See [[wiki/02-keep-the-wrong-stuff-in|Keep the Wrong Stuff In]].

### Q9. Evaluation: your agent team wants to inject the current time to the second into the system prompt and to clean failed tool calls from the history before each retry. Which of these Manus principles do these choices violate, and what would you recommend?
> [!tip]- Answer
> The timestamp breaks prefix stability, so it invalidates the cache from the first token and kills the hit rate; use a coarse or late-placed time instead. Cleaning failures removes evidence and hurts adaptation; keep the error traces in the context, and keep the history append-only. Manus notes these are patterns that worked for them, not universal truth, so measure the effect in your own setup. See [[wiki/01-context-engineering-manus-principles|Context Engineering Principles]] and [[wiki/02-keep-the-wrong-stuff-in|Keep the Wrong Stuff In]].
