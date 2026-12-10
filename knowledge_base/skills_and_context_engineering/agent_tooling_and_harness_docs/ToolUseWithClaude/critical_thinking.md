> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Tool use with Claude - Claude Platform Docs

This is an overview page from the vendor's own documentation. It is mostly a map, not an argument. So the analysis below is less about "is the thesis true" and more about "what does the page really tell us, and what does it leave out".

## Claims vs. evidence

- **"Claude decides when to call a tool from the request and the tool description."** Supported only by one worked example (`get_weather`) and one sample output. There is no measurement of how often the model picks the right tool, or the wrong one.
- **"System prompt wording steers tool use"** (light push, stronger push, conservative). The page gives the three phrases and says which way each pushes. It gives no numbers, no test set, no model list. Treat it as vendor guidance, not a result.
- **"Opus is much more likely to ask for a missing parameter; Sonnet may guess."** Backed by one illustrative example (Sonnet guessing `"New York, NY"` and `"fahrenheit"`). "Much more likely" has no rate. The page itself says the behavior "is not guaranteed".
- **Token overhead table.** This is the most concrete, checkable part: fixed tool-use system prompt of 286 tokens for Opus 5.5 and Sonnet 5.5, 496 or 588 for Haiku 4.5, and so on. It is a stated fact, easy to verify with the token counter. But it covers only the fixed prompt, not the real cost driver (see below).
- **"Client tools cost the same as any request."** True in a narrow billing sense, but misleading in practice, since the tool definitions and results are input tokens that grow with every turn.
- **Overall:** the page has almost no independent evidence. It is documentation, so that is expected, but readers should not mistake it for a benchmark.

## Genuinely new vs. repackaged

**Repackaged (not new):**
- Function calling as a concept: the model returns a structured call, your code runs it, you send back the result. Same pattern as other major providers for years.
- The `tool_use` / `tool_result` round trip and `tool_choice` (auto, any, specific tool, none) are standard.

**Useful framing:**
- The split by *where the code runs*: client tools vs server tools. This is a clean mental model and the most valuable idea on the page.
- Anthropic-schema client tools (`bash`, `text_editor`, memory, computer use): Anthropic trains the model on a fixed schema, but you still execute. This middle category is less common elsewhere.

**New-ish product surface (listed, not explained here):**
- Server tools such as `tool_search` (thousands of tools loaded on demand), `advisor` (a fast model consults a stronger one), and the MCP connector. These are the interesting parts, and the overview only names them.

## Weaknesses and blind spots

- **Security is missing.** Tool results go back into the model's context as text. Nothing here mentions prompt injection through tool output, least privilege for `bash`, or what to do with untrusted web content from `web_fetch`.
- **Reliability is missing.** No error rates, no guidance on wrong tool choice, malformed arguments, or retries. The "handle errors" topic is only a pointer.
- **Cost is under-explained.** The real bill comes from many tool definitions repeated every turn and large tool results, not the 286-token system prompt. The page does not give a way to estimate this, and server-tool fees are only mentioned as "e.g. per search" with no figures.
- **Latency is missing.** Each client round trip is a full extra request. No mention.
- **Vendor lock-in is not discussed.** Anthropic-schema tools and server tools tie you to this API. Server tools also send your data through Anthropic's infrastructure; no data-handling note here.
- **Mixed parallel calls are glossed.** One line says server tools are not fully hands-off when called alongside client tools. That is a real edge case, deferred to another page.
- **Model-dependent behavior is vague.** The Opus vs Sonnet difference on missing parameters means switching models can silently change behavior. No test advice is given.
- **Table gaps.** Some rows show "n/a listed" for the any/tool column, and the numbers vary a lot between model versions (e.g. 675 for Opus 4.7). The page does not explain why.

## Applicability

Good for: a first read when deciding how to wire tools into an application, and for choosing between client and server tools.

Not enough for: production design. You will need the linked pages on defining tools, handling calls, parallel use, and the agent loop.

**Relevance to my work**

- **AI/ML engineering**
  - Use `tool_choice` plus a clear tool description as the first lever before reaching for fine-tuning or prompt rewrites.
  - Build a small test set to measure tool-selection accuracy per model. The page gives no such numbers, so we must create them.
  - Count tokens for the full `tools` parameter, not only the fixed system prompt.
  - Do not rely on the model asking for missing arguments. Validate inputs in the tool code.
- **Agentic systems**
  - The client/server split maps onto our own design question: what runs in our sandbox and what runs elsewhere.
  - `tool_search` and the MCP connector matter once we have many tools; the context cost of tool definitions is the main scaling problem.
  - Parallel calls and the loop need explicit handling; the overview does not cover them.
- **Elisity data platform**
  - Natural fit: client tools wrapping `athena` queries against the data lake, with our code enforcing read-only access, query limits, and tenant scoping.
  - Avoid server tools like `web_fetch` or `code_execution` on customer data unless data-handling terms are checked first.
  - Network/asset data returned in a `tool_result` can contain attacker-controlled strings (hostnames, device names), so injection risk is real. Sanitize and limit what goes back.

## What this changes

- Not much that is new in practice. It confirms that tool definitions are part of the prompt and cost tokens.
- It gives a clear vocabulary (client, Anthropic-schema client, server tools) to use in design docs.
- It suggests we should budget tokens and test steering phrases, rather than assume defaults.
- It points us to `tool_search` and the MCP connector as things to test when our tool count grows.

## Verdict

A clear, accurate entry point with a useful client-vs-server mental model, but thin on evidence, security, reliability, and real cost. Read it as an index to the deeper pages, and run our own tests before depending on any of the steering or missing-parameter behavior.

**trial**
