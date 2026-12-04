> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Unified Tracking and Waste Identification

**In one sentence:** The paper defines waste as removable spans across reasoning, visible responses, and tool interactions — split into directly removable strict waste versus reasonable-but-unnecessary exploratory detours — captured through a unified proxy-based tracker and verified by provider-native token recounting and by removing the waste to check that task outcomes hold.

## Key points

- Waste is defined at span level across three places: model reasoning, visible responses, and tool interactions.
- The framework splits waste into directly removable strict waste versus exploratory detours that were reasonable during execution but unnecessary in hindsight.
- Identified waste is verified and quantified with token-counting tools from the original model providers, under each provider's native accounting scheme, while using one shared span-level definition across heterogeneous systems.
- Validation directly intervenes on trajectories: removing identified waste generally preserves task performance and produces limited behavioral changes.
- Online pruning while the agent runs removes 41–46% of the model's reasoning while largely preserving task performance on SWE-bench Verified and MCP-Atlas.
- Agent trajectories are normalized as a sequence of turns: each turn the harness sends context, the model returns reasoning plus visible response plus tool calls, and the provider reports token usage.
- A minimally invasive proxy (built on LiteLLM) captures every turn without rewriting harness code: the harness points its API base URL at the proxy, requests are forwarded unchanged, and a logging callback records messages, response content, tool calls, and normalized token usage (uncached input, cache-read, cache-write, output tokens).
- The waste definition follows minimalism: a trajectory should contain no more generated content than necessary to preserve the useful work for the task, and content counts as waste when it can be removed without eliminating useful work.

---

## Where waste lives and how it is counted

> "such waste spans within reasoning, visible responses, and tool interactions."

> "The framework further distinguishes directly removable strict waste from exploratory detours, which may be unnecessary in hindsight but reasonable during agent execution."

> "Finally, the identified waste is verified and quantified using token-counting tools provided by the original model providers."

> "As a result, we can measure wasted tokens and monetary cost under each provider's native accounting scheme while applying the same span-level definition of waste across heterogeneous agent systems."

Beyond measurement, the analysis moves past traditional aggregate token usage to localize where unnecessary computation arises, finding that components beyond the underlying LLM shape waste, that reasoning and visible execution can show different waste patterns, and that different harnesses can introduce distinct inefficiencies even with model and task fixed.

## Validation by removing waste

> "Before using the framework for large-scale analysis, we validate whether the identified waste is consistent with our removability criterion."

The check intervenes directly: remove identified waste from trajectories and measure effects on final task outcomes and subsequent actions, plus prune waste online while the agent runs.

| Experiment | What was removed | Result (per chunk) |
|---|---|---|
| Offline trajectory intervention | Identified waste spans | Generally preserves task performance, limited behavioral changes |
| Online pruning while running | 41–46% of the model's reasoning | Largely preserves task performance across SWE-bench Verified and MCP-Atlas |

## Unified agent tracking

Agent systems expose traces in heterogeneous formats across models, providers, benchmarks, and harnesses, so the first stage normalizes complete executions into a common representation, designed to support arbitrary API endpoints with only minimally invasive harness changes.

Trajectory model (after Yao et al., 2022; Wang et al., 2025a): a sequence of turns; each turn the harness sends current context, the model returns reasoning, a visible response, and tool calls, while the provider reports that invocation's token usage. Reasoning visibility varies by provider: fully exposed (e.g., Kimi-K3), summarized (e.g., Gemini 3.1 Pro), or unavailable (Claude models). After tool execution, the result returns as a new observation appended to context until termination or execution limit.

Capture mechanism:

- The tracker attaches through the harness's standard model API: the harness's API base URL is set to the proxy, so model requests flow through the harness's own client code.
- A small patch installs a tracer and wraps each evaluation unit in a trace scope labeled with benchmark, run, task, and trial; the tracer patches common Python HTTP client libraries so each proxied request carries its trace scope in a header.
- Exception: harnesses that cannot add request headers, such as OpenClaw, instead run each evaluation unit with its own proxy instance that receives the unit's trace scope at startup.
- In both cases prompts, tools, and control loop run unchanged.
- The proxy is built on LiteLLM, routing each requested model name to its backend endpoint and translating provider API formats; on the request side it forwards semantic content unchanged while recording the trace scope without forwarding it; on the response side a logging callback records full request messages, response content and tool calls, and token usage normalized into uncached input, cache-read, cache-write, and output tokens.
- Since each request carries observations returned after the previous call, the logged calls contain the complete interaction; supporting a new endpoint only requires adding it to proxy configuration.

Code and data links given in the chunk: code at `https://github.com/huiminzeng/How Do AI Agents Waste Your Money`, data at `https://huggingface.co/datasets/huiminz3/How Do AI Agents Waste Your Money`.

## Token-waste definition and patterns

> "Our definition of token waste follows a principle of minimalism, under which an agent trajectory should contain no more generated content than is necessary to preserve the useful work required for completing the task."

> "Accordingly, we treat content as waste when it can be removed without eliminating useful work from the trajectory."

Goal stated in the chunk: identify as much removable content as possible while preserving task-relevant computation and execution. From manual inspection of a trajectory subset, four recurring patterns are named: Restate, Duplicate-Fetch, Padding, and Detour.

This chunk details three in text (plus Figure 2 examples for all four, including Detour as "ok to have"):

- **Restate:** repeats information already in current context — e.g., quoting a policy document already in the system prompt, paraphrasing a tool response still in context, or repeatedly restating the same plan before each step. Figure 2 judge note: "Echoes the user's message and recites the authentication policy back; the direct ask that follows carries the turn."
- **Duplicate-Fetch (strict waste):** repeats a tool call for information already available from previous turns with no change — e.g., re-reading the same file or repeating the same lookup against an unchanged database. Figure 2 example: `github_search_code` repeated as "Identical call to round 6 with the identical result and nothing but tool output in between."
- **Padding (strict waste):** generated text that does not advance the task — unnecessary preambles, sign-offs, restatements of the user's request, sympathy, or narration of an action just before performing it. Figure 2 example: "I truly wish I could do something different given your circumstances, and I'm so sorry." judged as "Empathy filler."
- **Detour (ok to have):** exploration reasonable when attempted but unnecessary in hindsight. Figure 2 example: a `fetch_fetch` of a Wikipedia API search for "G-OAIR" judged as "Failed robots-blocked attempt that produced nothing" — plausible search, robots blocked, no useful result.

**Covers:** Sections 2–2.2 (framework overview, unified tracking, waste-pattern definitions; Figure 2), per plan page 02-unified-tracking-and-judge.md.
