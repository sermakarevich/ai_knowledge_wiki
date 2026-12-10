# **9. Conclusion**

### **9. Conclusion**

Capability decides whether an agent can finish a task; efficiency—accepted work per unit of machine
tokens, human attention, and reusable capability under a non-inferiority quality gate—decides what
each finished task costs. Across our evaluations, three empirical principles govern how whole-system
agent efficiency behaves and scales:



1. **The Harness Cost Gap, and What Persists Across Models.** Once multiple systems can solve
the task, the model sets the capability ceiling while the harness governs a 2×–3× spread in

_._ _._
cost: on 230 tasks with one M4 checkpoint, the top six harnesses land within 1 31 pt (56 87%–

_._ _._ _._
58 18%) yet spend 20 68M to 48 23M candidate tokens per task, with MiniMax Code cutting

_._ _._ _𝜏_
raw tokens by 57 1% (55 1% in weighted cost ) relative to Claude Code and no harness scoring
higher on fewer tokens (Section 6.5). Cross-tier and cross-family ablations across M3.1-Flash,
DeepSeek-V4.1-Flash-1017, and M4 explain which investments endure: shims that patch local
model mistakes (such as lossless argument repair) are absorbed as models improve, whereas
mechanisms that bound the quadratic context bill—prefix-window freezing (100% byte-identical
prefixes after tool updates, −95 _._ 9% uncached input), Tool Search (−46 _._ 4% input across 162
MCP tools, _𝐺_ tok = 1 _._ 85–2 _._ 02), browser programs and computer-use interfaces (−40% tokens
on WebArena Verified and −51% on OSWorld 2.1 at higher scores), and PTC—persist across
model generations and families (Sections 3 and 6.4).

2. **The 90/10 Role Asymmetry of Multi-Agent Coordination.** In delegated multi-task execution,
workers consume roughly 90% of tokens while the coordinator consumes roughly 10% yet
governs constraint preservation, verification, and human interruptions. Routing multi-task
supervision through one Bunny coordinator thread lowers converted human attention across all
45 reading, writing, and switch settings at _𝐾_ ∈{3 _,_ 5} (Section 4.3), while placing M4 on the 10%
coordinator role and M3.1-Flash or DeepSeek-V4.1-Flash-1017 on the 90% worker volume cuts
API list-price cost to 0 _._ 23×–0 _._ 45× M4 High + M4 Medium (−55% to −77%) across 111 tasks
( _𝑄_ = 0 _._ 688–0 _._ 689 on M4 High + Flash vs. 0 _._ 700, reported as point estimates without claiming



formal equivalence; Section 4.4). Reversing that assignment—Flash coordinator over M4 High
workers—leaves over 94% of tokens on M4, raising cost to 1 _._ 08× while dropping quality to

_._
0 654, whereas _M4 solo_ remains the complementary regime for tightly coupled single-thread
frontier work.



3. **The Holding-Cost Paradox of Reusable Capabilities.** Skills, plugins, and Mini Apps compound
team efficiency (Λ _𝑐_ _>_ 1) only when cumulative per-reuse savings exceed build cost plus ongoing
context holding tax ( _𝛼_ c _ℎ𝑐_ _𝑁𝑃_ ) across the many turns that never invoke them. Declaring 162 MCP
tools inline taxes every request by roughly 46k tokens before work begins, pricing rarely used
tools out of net positive return; deferring schemas from ∼285 to ∼12 tokens per tool alongside
skill-description budgets and window freezing lowers the break-even reuse-rate threshold
roughly 23-fold (from ∼1/18 to ∼1/400 requests in our reference example; Section 5.3), making
a broad long-tail capability ecosystem economical while human-timed attention and paired
counterfactual Λ _𝑐_ measurements remain open next steps (Section 8).



Lowering the cost of each accepted task across tokens, human minutes, and reusable know-how is
what turns frontier capability into everyday engineering practice. The open-source terminal client,
headless CLI, and in-process runtime of MiniMax Code are available at `[https://github.com/](https://github.com/MiniMax-AI/minimax-code)`
`[MiniMax-AI/minimax-code](https://github.com/MiniMax-AI/minimax-code)` .


41

MiniMax Code: Harness Engineering for Agent Efciency
