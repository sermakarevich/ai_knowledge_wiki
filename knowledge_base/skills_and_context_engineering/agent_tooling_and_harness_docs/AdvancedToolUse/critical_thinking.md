> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Introducing advanced tool use on the Claude Developer Platform \ Anthropic

This is a vendor engineering post (Nov 24, 2025) announcing three beta features: Tool Search Tool, Programmatic Tool Calling (PTC) and Tool Use Examples. It is useful, but it is also a product launch. The numbers come from Anthropic's own tests and the article does not show how they were measured.

## Claims vs. evidence

| Claim | Evidence given | How strong |
|---|---|---|
| Tool Search cuts definition overhead ~85% (~77K → ~8.7K tokens) | One worked setup (50+ MCP tools) with a token table | Plausible. It is arithmetic on a chosen setup, not a measured average across users. |
| MCP accuracy: Opus 4 49% → 74%, Opus 4.5 79.5% → 88.1% | Two numbers per model, no benchmark name, size or run count | Weak. We cannot tell what the eval is, how many tasks it has, or how large the noise is. |
| PTC saves 37% tokens (43,588 → 27,297) | "Complex research tasks", no task count | Moderate. The direction is believable, the size is unverified. |
| PTC removes 19+ inference passes for 20+ calls | Simple counting | Strong. It follows from the design. |
| PTC accuracy: knowledge retrieval 25.6% → 28.5%, GIA 46.5% → 51.2% | Only the two pairs | Weak. A 2.9-point gain on a 25% base may be inside the noise. |
| Tool Use Examples: 72% → 90% | "Internal testing" on "complex parameter handling" | Weak. Largest effect, least detail: no test set, no baseline of a well-written description. |
| "200KB → 1KB" in the budget example | The text; the same article also says "50KB+" for the same data | Inconsistent. The sizes are illustrative, not measured. |

Small inconsistencies also appear in the numbers: "~72K" for the definitions versus "~77K" total, and "three to five" versus "two to three" over-budget people. These are minor, but they show the figures were not carefully reconciled.

## Genuinely new vs. repackaged

**New (as a managed product):**
- A first-party, server-side deferred-loading mechanism (`defer_loading`) that keeps prompt caching intact. Deferred tools are only added after a search.
- PTC as an API contract: tool requests carry a `caller` field, the sandbox pauses for tool results, and only stdout returns to the model. Doing this yourself needs a sandbox and a custom loop.

**Repackaged:**
- Retrieving tools by search is the standard "tool RAG" idea. Regex and BM25 are old and simple. The article itself points back to an earlier code-execution-with-MCP post.
- "Let the model write code that calls tools" is the CodeAct / smolagents idea, now hosted.
- Few-shot examples in a prompt are decades old. `input_examples` is a schema field for them, not a new technique. The "universal standard" label is marketing.
- "Start with your biggest bottleneck" is ordinary engineering advice.

## Weaknesses and blind spots

- **No failure analysis.** What happens when search misses the right tool? The model never sees it and may improvise or give up. Recall of the search step is never reported.
- **Weak default search.** Regex and BM25 match names and descriptions only. The article admits this by advising clear descriptions, which means the gains depend on tool-naming hygiene.
- **Latency is argued one-sidedly.** It says PTC saves inference passes, but gives no wall-clock numbers. Search adds a step; sandbox start-up and per-call round-trips back to the client are not measured.
- **Cost is mostly missing.** Token savings are given, but not dollars, nor the price of the code execution tool.
- **Security is absent.** Model-written code running over tool outputs, with tools that may write data, is a larger attack surface. Prompt injection inside tool results is not discussed. Only a hint on parallel-safe or idempotent tools appears.
- **Debuggability.** When the model sees only the final output, you lose visibility into intermediate data. A silently wrong filter in the generated code gives a confident, wrong answer. The article lists "Claude should see all intermediate results" as a skip case, but not how to detect this.
- **Lock-in and maturity.** Beta header, dated tool types, one vendor's sandbox. Names and behaviour may change. The example uses `claude-sonnet-4-5`, so results on newer models are unknown.
- **Selective baselines.** The traditional baseline loads everything. A fair rival is a hand-trimmed tool set, per-task routing, or smaller servers, which many teams already use.
- **Self-reported.** All benchmarks are internal, with no external replication.

## Applicability

It fits best when a setup has many tools (10+), many MCP servers, or large tool outputs that only need aggregation. It fits poorly with a few well-chosen tools, small responses, or when auditability of every intermediate step is required.

**Relevance to my work**

- **AI/ML engineering**
  - Treat the numbers as hypotheses. Reproduce them with my own tool set before trusting 85%, 37% or 72→90%.
  - Build a small eval: tool-selection accuracy, parameter correctness, tokens and wall-clock, with and without each feature.
  - Pattern to borrow even without the API: keep tool descriptions precise, and add 1–5 realistic examples only where usage is ambiguous.
- **Agentic systems**
  - Context size is a real constraint (the KB already notes context rot, with quality dropping at 30–40% of the window). Deferred tool loading directly attacks this.
  - PTC matches the "model writes code, only the result returns" pattern. Good for loops over many items, risky for steps needing review.
  - The search recall problem applies to any agent with a large skill or tool catalogue, including my own.
- **Elisity data platform**
  - Natural fit: many data-lake queries (Athena) return large result sets, where an agent only needs aggregates. PTC-style "run code over the rows, return a summary" would avoid flooding context.
  - If an agent has many internal tools (KB, data lake, ticketing, Slack), deferred loading would help, but tool names and descriptions need care.
  - Data governance: processing in a vendor sandbox means customer data leaves my environment. Check policy first, or keep the code execution local.
  - Tool Use Examples suit APIs with strict conventions (IDs, date formats, nested filters), which are common in network and asset data.

## What this changes

- It makes "load every tool definition" a visible anti-pattern with a named fix.
- It moves the debate from "how many tools can fit" to "how does the model find and call them", so retrieval quality of the tool catalogue becomes a first-class concern.
- It pushes agents toward code as the orchestration language, which means sandboxing and code review matter more than prompt wording.
- Practical change for me: audit current tool and MCP overhead in tokens, and measure it before and after.

## Verdict

The ideas are sound and the mechanisms are sensible, but most of them are known techniques now offered as managed features. The evidence is thin: internal, unnamed benchmarks, and no look at failure modes, cost, security or latency. The direction is useful, and cheap to test where tool overhead or large tool outputs are a real problem.

**trial**
