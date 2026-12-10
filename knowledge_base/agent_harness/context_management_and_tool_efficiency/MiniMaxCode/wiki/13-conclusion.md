[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 9. Conclusion
**In one sentence:** Capability decides whether an agent can finish a task, while the harness decides what each finished task costs in machine tokens, human attention, and reusable capability — governed by a 2×–3× harness cost gap, a 90/10 multi-agent role asymmetry, and the holding-cost paradox of reusable capabilities.
## Key points
- Efficiency is defined as accepted work per unit of machine tokens, human attention, and reusable capability under a non-inferiority quality gate.
- On 230 tasks with one M4 checkpoint, the top six harnesses land within 1.31 pt (56.87%–58.18%) yet spend 20.68M to 48.23M candidate tokens per task — a 2×–3× harness-governed cost spread once systems can solve the task.
- MiniMax Code cuts raw tokens by 57.1% (55.1% in weighted cost) relative to Claude Code, and no harness scores higher on fewer tokens.
- Mechanisms that bound the quadratic context bill persist across M3.1-Flash, DeepSeek-V4.1-Flash-1017, and M4, while shims that patch local model mistakes (e.g. lossless argument repair) are absorbed as models improve.
- In delegated multi-task execution workers consume roughly 90% of tokens while the coordinator consumes roughly 10% yet governs constraint preservation, verification, and human interruptions.
- Placing M4 on the 10% coordinator role and M3.1-Flash or DeepSeek-V4.1-Flash-1017 on the 90% worker volume cuts API list-price cost to 0.23×–0.45× M4 High + M4 Medium (−55% to −77%) across 111 tasks; reversing the assignment raises cost to 1.08× while dropping quality to 0.654.
- Skills, plugins, and Mini Apps compound team efficiency (Λc > 1) only when cumulative per-reuse savings exceed build cost plus ongoing context holding tax (α·chc·NP); deferring tool schemas plus budgets and window freezing lowers the break-even reuse-rate threshold roughly 23-fold (from ∼1/18 to ∼1/400 requests).
---
## Framing: capability vs. efficiency
**Covers:** Section 9, opening paragraph

> "Capability decides whether an agent can finish a task; efficiency—accepted work per unit of machine tokens, human attention, and reusable capability under a non-inferiority quality gate—decides what each finished task costs."

Across the evaluations, three empirical principles govern how whole-system agent efficiency behaves and scales.

## 1. The Harness Cost Gap, and What Persists Across Models
**Covers:** Section 9, principle 1 (Sections 3, 6.4, 6.5)

Once multiple systems can solve the task, the model sets the capability ceiling while the harness governs a 2×–3× spread in cost:

- On 230 tasks with one M4 checkpoint, the top six harnesses land within 1.31 pt (56.87%–58.18%) yet spend 20.68M to 48.23M candidate tokens per task.
- MiniMax Code cuts raw tokens by 57.1% (55.1% in weighted cost) relative to Claude Code, with no harness scoring higher on fewer tokens (Section 6.5).
- Cross-tier and cross-family ablations across M3.1-Flash, DeepSeek-V4.1-Flash-1017, and M4 explain which investments endure:
  - Absorbed as models improve: shims that patch local model mistakes, such as lossless argument repair.
  - Persist across model generations and families (Sections 3 and 6.4):
    - Prefix-window freezing: 100% byte-identical prefixes after tool updates, −95.9% uncached input.
    - Tool Search: −46.4% input across 162 MCP tools, G_tok = 1.85–2.02.
    - Browser programs and computer-use interfaces: −40% tokens on WebArena Verified and −51% on OSWorld 2.1 at higher scores.
    - PTC.

## 2. The 90/10 Role Asymmetry of Multi-Agent Coordination
**Covers:** Section 9, principle 2 (Sections 4.3, 4.4)

In delegated multi-task execution, workers consume roughly 90% of tokens while the coordinator consumes roughly 10% yet governs constraint preservation, verification, and human interruptions.

- Routing multi-task supervision through one Bunny coordinator thread lowers converted human attention across all 45 reading, writing, and switch settings at K ∈ {3, 5} (Section 4.3).
- Placing M4 on the 10% coordinator role and M3.1-Flash or DeepSeek-V4.1-Flash-1017 on the 90% worker volume cuts API list-price cost to 0.23×–0.45× M4 High + M4 Medium (−55% to −77%) across 111 tasks (Q = 0.688–0.689 on M4 High + Flash vs. 0.700, reported as point estimates without claiming formal equivalence; Section 4.4).
- Reversing that assignment — Flash coordinator over M4 High workers — leaves over 94% of tokens on M4, raising cost to 1.08× while dropping quality to 0.654.
- M4 solo remains the complementary regime for tightly coupled single-thread frontier work.

## 3. The Holding-Cost Paradox of Reusable Capabilities
**Covers:** Section 9, principle 3 (Sections 5.3, 8)

Skills, plugins, and Mini Apps compound team efficiency (Λc > 1) only when cumulative per-reuse savings exceed build cost plus ongoing context holding tax (α·chc·NP) across the many turns that never invoke them.

- Declaring 162 MCP tools inline taxes every request by roughly 46k tokens before work begins, pricing rarely used tools out of net positive return.
- Deferring schemas from ∼285 to ∼12 tokens per tool alongside skill-description budgets and window freezing lowers the break-even reuse-rate threshold roughly 23-fold (from ∼1/18 to ∼1/400 requests in the reference example; Section 5.3).
- Human-timed attention and paired counterfactual Λc measurements remain open next steps (Section 8).

## Closing: from frontier capability to everyday practice
**Covers:** Section 9, closing paragraph

> "Lowering the cost of each accepted task across tokens, human minutes, and reusable know-how is what turns frontier capability into everyday engineering practice."

The open-source terminal client, headless CLI, and in-process runtime of MiniMax Code are available at `https://github.com/MiniMax-AI/minimax-code`.
