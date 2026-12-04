# Context Engineering for AI Agents: Lessons from Building Manus

**Article:** [Context Engineering for AI Agents: Lessons from Building Manus](https://manus.im/en/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus) — Manus blog, date not stated in the source material

## Human Readable TL;DR

The team behind the Manus AI agent chose to improve how they feed information to an existing AI model instead of training their own model. After rebuilding their system four times, they settled on a few rules. Keep the start of every request identical so the provider can reuse earlier work and charge about a tenth of the price. Do not add or remove tools in the middle of a task. Store big content in files instead of in the model's input. Keep rewriting a to-do list so the goal stays fresh, and leave mistakes visible so the model learns from them.

## TL;DR

Manus bet on context engineering (shaping what the model sees at every step) rather than fine-tuning an open-source model, which lets it ship improvements in hours instead of weeks and stay independent of any one model. The framework was rebuilt four times through trial and error that the authors call "Stochastic Graduate Descent". Their lessons: (1) treat the KV-cache hit rate as the most important production metric, using stable prefixes, append-only context and explicit cache breakpoints; (2) mask tool choices at decoding time instead of changing the tool list; (3) use the file system as unlimited, restorable memory; (4) recite goals through a constantly updated todo.md to steer attention; (5) keep failed actions and errors in context; and (6) add small structured variation so the model does not copy its own past pattern.

---

## Problem & Motivation

Building a production agent starts with a fork: train an end-to-end agentic model on open-source foundations, or build on the in-context learning of frontier models. The author's earlier startup had trained models from scratch for open information extraction and semantic search, and GPT-3 and Flan-T5 made those models irrelevant almost overnight. In the BERT era each new task needed fine-tuning and evaluation, often taking weeks per iteration. That experience pushed Manus toward context engineering, so that the product stays "the boat, not the pillar stuck to the seabed" as model progress rises like a tide.

The problem then becomes practical. An agent loops: the model picks an action, the environment runs it, and the action and its observation are appended to the context. The context grows at every step while the output, usually a short function call, stays small. In Manus the average input-to-output token ratio is around 100:1, so cost and latency are dominated by processing input. Typical tasks need about 50 tool calls, so the context also grows long enough to cause drift, forgotten goals and degraded performance. The article is a set of field-tested patterns for handling these pressures.

## Main Original Ideas

1. **Design around the KV-cache.** Identical prefixes can reuse the KV-cache, which cuts time-to-first-token and cost, and the article calls the hit rate the single most important metric for a production agent. With Claude Sonnet, cached input costs 0.30 USD/MTok against 3 USD/MTok uncached, a 10x difference. Three practices follow. Keep the prompt prefix stable, since a single-token difference invalidates everything after it; a second-precise timestamp at the start of the system prompt is the classic mistake. Make the context append-only with deterministic serialization, because unstable JSON key ordering can silently break the cache. Mark cache breakpoints explicitly when the provider does not cache automatically, at minimum at the end of the system prompt. For self-hosted setups such as vLLM, enable prefix caching and use session IDs to route requests consistently.

2. **Mask, don't remove.** As users plug in hundreds of tools, the model more often picks the wrong one. Loading tools on demand was tried, but the article advises against adding or removing tools mid-iteration, for two reasons. Tool definitions sit near the front of the context, so any change invalidates the cache for everything after it. Earlier actions may also refer to tools that no longer exist, which confuses the model and causes schema violations or hallucinated actions. Instead, a context-aware state machine masks token logits during decoding. This works through three function-calling modes (auto, required, specified) implemented with response prefill. Action names share consistent prefixes such as `browser_` and `shell_`, so the agent can be limited to a tool group without extra machinery.

3. **Use the file system as context.** Even 128K+ token windows are often not enough and can be a liability: observations such as web pages and PDFs are huge, performance degrades with length, and long inputs are costly even with prefix caching. Because aggressive truncation is irreversible and you cannot know which observation will matter ten steps later, Manus treats the file system as unlimited, persistent memory that the agent reads and writes itself. All compression is restorable: a page can be dropped if its URL is kept, a document if its sandbox path is kept. The author also speculates that State Space Models, if they mastered file-based memory, could become effective agents.

4. **Manipulate attention through recitation.** On complex tasks Manus writes a todo.md and checks items off step by step. Rewriting it places the global plan at the end of the context, in the model's recent attention span. This counters "lost-in-the-middle" problems and goal drift using plain language, with no architectural change.

5. **Keep the wrong stuff in.** Failures from hallucination, environment errors, misbehaving tools and edge cases are part of the loop. Hiding them by cleaning the trace, retrying or resetting state removes the evidence the model needs to adapt. When the model sees a failed action with its error or stack trace, it implicitly shifts its beliefs away from similar actions. Manus calls error recovery one of the clearest indicators of true agentic behavior and notes that academic work and benchmarks underrepresent it.

6. **Don't get few-shotted.** Models imitate the pattern of past action-observation pairs in context, even when it is no longer optimal. This is worst in repetitive tasks; reviewing 20 resumes can put the agent into a rhythm that leads to drift, overgeneralization or hallucination. The fix is small structured variation: different serialization templates, alternate phrasing, minor noise in order or formatting. The more uniform the context, the more brittle the agent.

## Key Findings

The findings are practical experience, not controlled experiments, and the article gives few numbers. The ones it does give: an input-to-output ratio of about 100:1, a 10x price gap between cached and uncached input on Claude Sonnet, and roughly 50 tool calls per typical task. The clearest cost lever is the cache: because the context is mostly re-sent input, keeping the prefix stable and the history append-only matters more than trimming output.

Qualitatively, the team found that changing the tool list mid-task breaks both the cache and the model's consistency, that masking is a safer way to restrict actions, and that restorable compression to files avoids the information loss of truncation. Reciting the plan keeps long tasks on track, errors left in context reduce repeated mistakes, and uniform context makes agents fall into ruts. The authors conclude that context shape defines how fast an agent runs, how well it recovers and how far it scales, and that stronger, cheaper models do not remove the need for memory, environment and feedback.

## Suggestions & Future Directions

The authors say context engineering is still an emerging science and that none of the patterns are universal truth; they are what worked for Manus across repeated rewrites, dead ends and testing with millions of users. Their practical guidance is to treat cache hit rate as a first-class metric, avoid mid-loop changes to the prefix or tool set, externalize large content to files with a way to restore it, recite goals, keep errors visible and inject controlled variation. They call for more attention to error recovery in benchmarks, which mostly measure success under ideal conditions. One forward-looking idea is that agentic State Space Models with file-based memory could be the real successors to Neural Turing Machines. The closing line is that the agentic future will be built one context at a time.

## Authors & Institutions

The source material does not name the individual author. It is written in the first person by a member of the team at Manus (manus.im), who mentions an earlier startup that trained its own language models for information extraction and semantic search. The date of publication is not given in the material used for this summary.
