# **3. Token Efficiency**

### **3. Token Efficiency**

_𝜏_
Token efficiency seeks the same accepted work with fewer weighted tokens, Eq. (3). Section 3.1
diagnoses the repeated context bill of an agent loop; Sections 3.2–3.6 present the five harness mechanisms that bound each term—Tool Search, programmatic tool calling, prefix-cache-friendly windows,
compaction and memory, and compact browser and desktop perception. Following Section 6.1, each
mechanism was iterated rapidly via offline request-assembly replays or lightweight terminal builds on
small human-reviewed diagnostic traces before locked evaluations—primarily full-suite runs on an M4
checkpoint, complemented by deterministic skill-catalog replay (Section 3.4) and a long-conversation
compaction-threshold sweep on M3.1-Flash (Section 3.5).

**3.1.** **Problem: The Invisible Context Tax**

An agent pays for its context on every request, not once. By Eq. (5), system instructions, tool declara
_𝑁_
tions, and accumulated tool outputs are re-billed across all requests of a run—at the cached weight

_𝛼_ _𝛼_
c while the prefix stays byte-identical, and at the full uncached weight u after the first differing byte.
Two components grow without doing task work: tool definitions scale with connected servers rather
than with the user’s goal (46,168 estimated tokens per request across 162 MCP tools), and verbose
intermediate tool outputs remain in _𝐻_ _𝑗_ to be re-read on every later turn. Short sessions pay primarily
for the static prefix; long sessions pay quadratically for accumulated history. Tool Search bounds

_𝐷_ _𝑗_ (Section 3.2), window freezing preserves _𝜅_ _𝑗_ (Section 3.4), and PTC, compaction, and compact

_𝑁_ _𝑔_
perception jointly cut request count and per-step history growth (Sections 3.3, 3.5, and 3.6).

**3.2.** **Tool Search**

Tool Search targets the declaration term _𝐷_ _𝑗_ in interleaved reasoning–acting loops (Schick et al., 2023;
Yao et al., 2023). While a harness can keep its built-in tools lean, user-connected MCP servers (Anthropic and Model Context Protocol contributors, 2024) and plugins inject full JSON Schemas into
every turn. Across the 32 MCP servers (162 tools) of our tool-use suite, inline declarations occupy
46,168 estimated tokens before work starts (Figure 9). Even though prefix caching discounts repeated
reads, cached input is not free: with all tools inline in Table 3, tool schemas account for roughly 60%

11

MiniMax Code: Harness Engineering for Agent Efciency

of total input tokens and—at _𝛼_ c = 0 _._ 2—remain the single largest share of weighted cost _𝜏_ (about
40%).

**What is deferred.** Core file, search, and shell tools used on nearly every turn stay inline. Extension
tools from MCP servers and plugins stay inline while their schemas total at most 27.5k estimated tokens
and at most 64 tools (respecting provider function-count limits); beyond either cap, all extension tools
are _deferred_ together (using window-relative caps on smaller contexts and PTC turns; Appendix D.1).

**Discovery, catalog, and lossless repair.** Two client-side discovery tools replace deferred declarations
across any model API (unlike provider-specific server-side search (Anthropic, 2025)): `tool_search`
ranks deferred schemas with BM25 (Robertson and Zaragoza, 2009) over names, descriptions, and
parameters (contrasting with learned API retrievers (Qin et al., 2024)), returning exact single-tool
matches or paged `mcp__<server>` listings; `mcp_invoke` executes a deferred tool under the same
validation, hooks, and permission gates as a direct call. Because cross-lingual Chinese queries over
English schemas reached only 0.111 Recall@5 offline (versus 24/24 exact-name hits), every request
carries a ≤ 2 _,_ 000-token server-grouped _catalog_ (listing each server in full or as a one-line tool count
so partial listings never imply missing tools). Because deferred arguments travel without an inline
JSON Schema, `mcp_invoke` applies lossless round-trip type coercion (such as numeric strings or
object-wrapped arrays) before schema validation; on M3.1-Flash repair lowered call errors from
3.15% to 0.46%, whereas M4 already sits near a 0.41%–0.31% floor.

**Prefix** **stability** **within** **a** **compaction** **window.** Re-planning the tool list whenever MCP servers
connect or disconnect mid-session would mutate the prefix and incur an extra ( _𝛼_ u - _𝛼_ c) _𝜅_ cache
miss—roughly 4× the input cost of a cached turn at 150k context and _𝛼_ c = 0 _._ 2. Tool Search instead
freezes inline declarations and the catalog across each compaction window (Figure 8): schemas
fetched via `tool_search` stay in conversation tool results rather than mutating the tool list, removed
tools return an explicit unavailable notice, and mid-window tool changes arrive as user-message
notices appended after the cached prefix.

_𝑡_
**Turn** first request of the window

Tool declarations
System prompt
frozen for the window

Deferred-tool catalog _𝑡_

Conversation history User message
request-only, frozen

Between turns an MCP server is added, removed, or changes a tool: the tool list and catalog stay unchanged; new
tools are only searchable, removed tools return “not available”, and the change is stated in the next user message.

**Turn** _𝑡_ + 1 after the change

Tool declarations
System prompt

byte-identical

Deferred-tool catalog

byte-identical

History incl.

_𝑡_
user message

Availability notice
+ user message _𝑡_ + 1

_𝑡_
cached prefix: everything sent in turn is reused new input

Without the window, re-planning the tools would change the tool list or catalog and invalidate the cache from that
point on, so the whole conversation history would be re-processed as uncached input. The window ends at the next
compaction, which rewrites the history anyway; the following turn plans the tool set again from the current tools.

Figure 8 | Request layout within one compaction window. Mid-session tool changes arrive as trailing
notices rather than mutating declarations or catalog bytes, preserving the cached prefix.

**Evaluation and process trade-offs.** We evaluated Tool Search on an M4 checkpoint (direct tool calls,
five epochs, pre-specified margins (Piaggio et al., 2012); Appendix B.3) across a 42-task bilingual

12

50k

40k

30k

20k

10k

MiniMax Code: Harness Engineering for Agent Efciency

All tools inline (Tool Search off) Tool Search, 512k or 1M window

![](../images/source-p13-1.png)

0
(5)

(32)

(94) (129) (162)

MCP servers connected (tools)

(94)

(129)

Figure 9 | Tool-definition tokens per request as 32 MCP servers (162 tools) connect one by one (offline
count; core tools excluded). Inline declarations grow to 46.2k tokens at 162 tools; under the 27.5k
fixed budget (512k/1M windows), the 64-tool cap defers all MCP tools from the 12th server on (66
tools) to roughly 2.0k tokens per request (on a 128k window, the 0 _._ 15× cap of 19.2k triggers one
server earlier).

suite over 32 MCP-Atlas servers (Bandi et al., 2026) (−5 pt margin) and a 16-task threshold suite
across seven 25k–44k pools (−3 pt margin), pricing _𝜏_ at _𝛼_ c = 0 _._ 2 _, 𝛼_ - = 4 (Table 3, Figure 10). With

_,_ _𝜏_
162 tools, deferral halves input tokens (1 016k to 545k) and cuts estimated cost by 44% [26, 64]
(−43 _._ 8% point estimate) at +4 _._ 5 pt non-inferior pass rate: the first request carries 43k fewer tool

tokens while uncached input barely moves, because the saving comes from cached prefix that every
request re-reads. On the threshold suite, the 27.5k budget saves 45% of input and 39.2% of cost
across 25k–44k pools (38%–64% at each pool size); the 1.3k-token catalog cuts total input by 11%
by moving the first valid tool call 39% earlier (request 6.3 to 3.8); and the window freeze raises
post-change byte-identical prefixes from 0% to 100% across 54 paired sessions, cutting uncached
input by 95.9% (matching M3.1-Flash’s −94 _._ 7%). Deferral’s overhead shows up in process metrics
rather than pass rate: searching shifts the first valid tool call about one request later (2 _._ 9 → 3 _._ 9
on the main suite, 2 _._ 0 → 2 _._ 8 on the threshold suite), adds 3.5 requests per session (13 _._ 3 → 16 _._ 8,
+26%), doubles call errors from 0.13 to 0.26/session, and triggers benign searches on 2 of 30 no-tool
sessions—yet total input still falls by half because every request re-reads 43k fewer prefix tokens.

**3.3.** **PTC**

While Tool Search shrinks _𝐷_ _𝑗_, programmatic tool calling (PTC) targets request count _𝑁_ and history

growth _𝐻_ _𝑗_ in Eq. (5), building on executable code actions (Wang et al., 2024) and typed code APIs
over tools (Anthropic, 2025; Jones and Kelly, 2025; Varda and Pai, 2025).

**Programs over tools and cache interaction.** With PTC active, the model writes an async JavaScript
body for `run_code` that invokes `tools.*` inside a sandboxed worker with no ambient filesystem,
network, or process globals. Every `tools.*` call traverses the host’s standard schema validation,
hooks, and permission approvals, returning structured error values instead of throwing so one failed
call does not discard sibling results. User-interaction, session-control, skill-loading, `tool_search`,
and subagent-dispatch tools remain top-level so the model loads deferred schemas before generating

13

MiniMax Code: Harness Engineering for Agent Efciency

Tool Search, 162 tools Catalog Budget, 25k–44k sets

Per session (mean) All inline On Without With All inline 27.5k

Pass rate (%) 88.5 93.0 92.0 93.0 84.7 87.4
Δ pass, pt [95% CI] +4 _._ 5 [−0 _._ 5, +10 _._ 5] +1 _._ 0 [−3 _._ 5, +5 _._ 5] +2 _._ 7 [−1 _._ 1, +7 _._ 9]
Margin, pt −5 −5 −3

Input tokens 1,016k 545k 613k 545k 1,165k 636k
Uncached input tokens 34.9k 29.0k [†] 35.5k 29.0k 38.2k 30.3k
Requests 13.3 16.8 18.0 16.8 [†] 16.5 15.1 [†]

Input tokens per pass 1,148k 586k 666k 586k 1,376k 727k
Est. cost, relative [95% CI] −43 _._ 8% [−64 _._ 3, −25 _._ 8] −11 _._ 6% [−21 _._ 3, −2 _._ 5] −39 _._ 2% [−57 _._ 7, −23 _._ 0]

_𝐺_
tok, Eq. (2) 1.87 1.14 1.70

Table 3 | Tool Search on an M4 checkpoint, direct tool calls, mean per session (200 main-suite pairs
across 40 gradable tasks; 555 threshold-suite pairs; Appendix B.3). All three comparisons clear their
pre-specified non-inferiority margins; paired resource differences are significant (95% CI excludes
zero) except †.

**(a) Δ pass rate (pt)** **(b) Ratio to baseline (×)**

**Catalog and search**
vs. search without a catalog

**Deferral at 27.5k tokens**
vs. all tools inline, 25k–44k-token
tool sets

**Deferral of 162 tools**
vs. tool discovery disabled

**Argument repair**
vs. deferral without repair

**Compaction-window freeze**
vs. tool set planned every turn

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|
|---|---|---|---|---|---|---|---|---|
||||||||||
||||||||||
||||||||||
||||||||||

Δ pass rate, 95% CI Pre-specified non-inferiority margin

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|||||||||
|||||||||
|||||||||
|||||||||

Input tokens Call-error rate Uncached input after a tool change

Filled markers: interval excludes 1× (b) or lies above the margin (a); hollow: otherwise.
Bars: 95% confidence intervals. All tools called one per request.

Figure 10 | Controlled Tool Search evaluations on M4. (a) Pass-rate change with 95% CI and prespecified margin. (b) Variant-to-baseline resource or error ratios (1× = no change). Four of five
components pass; argument repair is absorbed by M4’s low baseline error rate.

14

MiniMax Code: Harness Engineering for Agent Efciency

a program. Inside `run_code`, tools appear as compact TypeScript signatures (13k–17k tokens for
25k–44k JSON Schemas, setting the deferral threshold to 0 _._ 15 × window); toggling PTC mode starts a
fresh compaction window (one cache miss), after which batching parallel reads and filtering outputs
inside JS avoids dozens of cached-context re-reads—for example, collecting 25 product records in 3
program requests (14 total) versus 69 single-step collection requests (93 total).
