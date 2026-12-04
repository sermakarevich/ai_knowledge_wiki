> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Context Engineering Principles from Building Manus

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

---

## Why context engineering (intro)
- Key decision at the start: train an end-to-end agentic model on open-source foundations, or build an agent on the in-context learning of frontier models.
- In the BERT era, models had to be fine-tuned and evaluated before transferring to a new task, often taking weeks per iteration. This was a "bitter lesson" from the author's previous startup, which trained models from scratch for open information extraction and semantic search; GPT-3 and Flan-T5 made those in-house models irrelevant overnight.
- Result: Manus bets on context engineering. Improvements ship in hours instead of weeks and the product stays orthogonal to the underlying models.
- "If model progress is the rising tide, we want Manus to be the boat, not the pillar stuck to the seabed."
- Context engineering is an experimental science; the framework was rebuilt four times. The manual process of "architecture searching, prompt fiddling, and empirical guesswork" is called "Stochastic Graduate Descent". "It's not elegant, but it works."

## Design around the KV-cache
- How an agent loops: the model picks an action from a predefined action space, the action runs in the environment (e.g., Manus's virtual machine sandbox) and produces an observation, and both are appended to the context for the next iteration.
- Context grows every step while the output (usually a structured function call) stays short, so prefill-to-decode is highly skewed. In Manus the average input-to-output token ratio is around 100:1.
- Identical prefixes can use the KV-cache, which cuts time-to-first-token (TTFT) and cost for self-hosted models and inference APIs alike.

| Claude Sonnet input | Price |
|---|---|
| Cached | 0.30 USD/MTok |
| Uncached | 3 USD/MTok |
| Difference | 10x |

Practices:
1. **Keep your prompt prefix stable.** A single-token difference invalidates the cache from that token onward. Common mistake: a timestamp precise to the second at the start of the system prompt. It lets the model tell the time, but "kills your cache hit rate."
2. **Make your context append-only.** Do not modify previous actions or observations. Keep serialization deterministic, since many languages and libraries do not guarantee stable JSON key ordering, which can silently break the cache.
3. **Mark cache breakpoints explicitly when needed.** Some providers and frameworks lack automatic incremental prefix caching. Account for cache expiration and at minimum include the end of the system prompt in the breakpoint.

Self-hosting (e.g., vLLM): enable prefix/prompt caching, and use techniques like session IDs to route requests consistently across distributed workers.

## Mask, don't remove
- As capabilities grow, the number of tools explodes (MCP adds to it). Users may plug in hundreds of tools, making the model more likely to pick the wrong action: "your heavily armed agent gets dumber."
- Dynamic action spaces (RAG-like on-demand tool loading) were tried, but the rule is: unless absolutely necessary, avoid dynamically adding or removing tools mid-iteration. Two reasons:
  1. Tool definitions live near the front of the context, so any change invalidates the KV-cache for all later actions and observations.
  2. Earlier actions and observations may reference tools no longer defined, which confuses the model and, without constrained decoding, leads to schema violations or hallucinated actions.
- Solution: a context-aware state machine manages tool availability by masking token logits during decoding to prevent or enforce certain actions.
- Three function-calling modes (Hermes format from NousResearch as the example), implemented through response prefill:

| Mode | Behavior | Prefill |
|---|---|---|
| Auto | Model may or may not call a function | `<|im_start|>assistant` |
| Required | Model must call a function, choice unconstrained | `<|im_start|>assistant<tool_call>` |
| Specified | Model must call a function from a specific subset | `<|im_start|>assistant<tool_call>{"name": “browser_` |

- Example: when the user provides new input, Manus must reply immediately instead of acting.
- Action names use consistent prefixes (`browser_` for browser tools, `shell_` for command-line tools), so the agent can be restricted to a tool group in a given state without stateful logits processors.
- This keeps the agent loop stable "even under a model-driven architecture."

## Use the file system as context
- Frontier models offer 128K+ token windows, but in real agentic work that is often not enough, and sometimes a liability. Three pain points:
  1. Observations can be huge (web pages, PDFs) and blow past the limit.
  2. Model performance tends to degrade beyond a certain context length even if the window supports it.
  3. Long inputs are expensive even with prefix caching: you still pay to transmit and prefill every token.
- Truncation/compression strategies risk information loss: an agent must predict the next action from all prior state, and you cannot reliably predict which observation becomes critical ten steps later. "Any irreversible compression carries risk."
- Manus treats the file system as the ultimate context: unlimited in size, persistent, and directly operable by the agent. The model writes to and reads from files on demand, as structured, externalized memory.
- Compression is always restorable: a web page can be dropped if the URL is preserved; a document's contents can be omitted if its sandbox path remains.
- Aside: the author speculates that State Space Models (SSMs), which lack full attention and struggle with long-range backward dependencies, could become effective agents if they mastered file-based memory. "Agentic SSMs could be the real successors to Neural Turing Machines."

## Manipulate attention through recitation
- On complex tasks Manus creates a todo.md file and updates it step by step, checking off completed items. This is "a deliberate mechanism to manipulate attention."
- A typical task needs around 50 tool calls on average, so the model risks drifting off-topic or forgetting earlier goals in long contexts.
- By rewriting the todo list, Manus recites its objectives into the end of the context. This pushes the global plan into the model's recent attention span, avoids "lost-in-the-middle" issues and reduces goal misalignment. It uses natural language to bias its own focus, with no architectural changes.

**Covers:** Introduction, "Design Around the KV-Cache", "Mask, Don't Remove", "Use the File System as Context", "Manipulate Attention Through Recitation" (the full chunk).
