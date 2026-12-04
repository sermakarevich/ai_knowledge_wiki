> [[index|Wiki]] | [[summary|Summary]]

# Context Engineering for AI Agents: Lessons from Building Manus — Digest

## 1. [[wiki/01-context-engineering-manus-principles|Context Engineering Principles from Building Manus]]

**In one sentence:** Manus bet on context engineering instead of training its own model, and after rebuilding its agent framework four times it settled on four principles: keep the KV-cache hit rate high, mask tools instead of removing them, use the file system as memory, and recite goals (todo.md) to steer attention.

## Key points
- Manus chose context engineering over fine-tuning an open-source model, so it ships improvements in hours instead of weeks and stays independent of the underlying models ("we want Manus to be the boat, not the pillar stuck to the seabed").
- The team rebuilt its agent framework four times and calls the trial-and-error process "Stochastic Graduate Descent".
- KV-cache hit rate is called the single most important metric for a production agent. Agent input-to-output token ratio in Manus is about 100:1, and with Claude Sonnet cached input costs 0.30 USD/MTok versus 3 USD/MTok uncached (10x).
- To keep the cache hit rate high: keep the prompt prefix stable (no second-precise timestamps), make context append-only with deterministic serialization, and mark cache breakpoints explicitly (at least including the end of the system prompt).
- Do not add or remove tools mid-iteration: tool definitions sit near the front of the context, so a change invalidates the cache for everything after it, and past actions referring to removed tools confuse the model. Instead, mask token logits using a state machine.
- Context windows of 128K+ tokens are often not enough, and can be a liability: observations are huge, performance degrades with length, and long inputs are expensive even with prefix caching. So the file system is used as unlimited, persistent, externalized memory.
- Compression must be restorable: a web page can be dropped if its URL is kept, a document if its path is kept.
- A typical Manus task takes about 50 tool calls; constantly rewriting a todo.md recites objectives into the end of the context, avoiding "lost-in-the-middle" problems and goal drift.

## 2. [[wiki/02-keep-the-wrong-stuff-in|Keep the Wrong Stuff In]]

**In one sentence:** Manus argues that agents should keep failed actions and error traces in the context so the model learns from them, and should add small structured variation to the context so the model does not copy its own past pattern into a rut.

## Key points
- Failure is part of the loop in multi-step tasks: models hallucinate, environments return errors, tools misbehave, and edge cases appear all the time.
- The common impulse is to hide errors (clean the trace, retry, or reset state and rely on "temperature"), but "Erasing failure removes evidence. And without evidence, the model can't adapt."
- When the model sees a failed action plus its observation or stack trace, it "implicitly updates its internal beliefs", which shifts its prior away from similar actions and lowers the chance of repeating the mistake.
- Manus treats error recovery as one of the clearest indicators of true agentic behavior, and says it is underrepresented in academic work and public benchmarks, which focus on task success under ideal conditions.
- Few-shot prompting can backfire in agents: models imitate the pattern of past action-observation pairs in context, even when that pattern is no longer optimal.
- The risk is highest in repetitive tasks; for example, reviewing a batch of 20 resumes in Manus often makes the agent fall into a rhythm, leading to drift, overgeneralization, or hallucination.
- The fix is diversity: small amounts of structured variation (different serialization templates, alternate phrasing, minor noise in order or formatting) break the pattern. "The more uniform your context, the more brittle your agent becomes."
- Conclusion: context engineering defines how fast an agent runs, how well it recovers, and how far it scales; Manus learned this through repeated rewrites and real-world testing across millions of users, and says the patterns are not universal truth.

## The argument in five moves
1. Manus chooses context engineering over training its own model, so it can ship in hours and stay independent of model progress.
2. Because agent input dwarfs output (about 100:1), the KV-cache hit rate becomes the key metric, which demands a stable prefix, append-only context, and no mid-loop tool changes (mask instead).
3. Since long contexts are costly and degrade performance, the file system becomes restorable external memory, and a rewritten todo.md recites goals to hold attention over about 50 tool calls.
4. Errors stay in the context as evidence so the model adapts and repeats fewer mistakes, rather than being cleaned away.
5. Uniform, few-shot-like context makes agents imitate themselves into a rut, so small structured variation is added, and the whole shows that context shapes speed, recovery, and scale.
