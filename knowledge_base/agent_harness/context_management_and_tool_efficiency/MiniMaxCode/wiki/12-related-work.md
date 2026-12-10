[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Related Work
**In one sentence:** The paper positions its contribution against prior cost-aware evaluation, tool/context-cost reduction, human-attention/multi-session, and reusable-capability/plugin work by jointly evaluating (m, h) under multi-model cost with non-inferiority quality gates and by pricing attention and installed-capability context costs that prior work left unmeasured.
## Key points
- Extends cost-aware evaluation (Schwartz et al. 2020; Kapoor et al. 2025, 2026; FrugalGPT; Becker et al. 2025; Kwa et al. 2025) by evaluating (m, h) jointly across model generations and families (Eq. (2)) under multi-model cost per accepted task (Eq. (4)).
- Accounts for human attention and reusable capability alongside tokens, and gates efficiency claims on pre-specified non-inferiority margins (Piaggio et al., 2012).
- Unifies tool/context-cost mechanisms — learned tool retrieval, server-side tool search, code-action interfaces, prompt/context compression, trajectory reduction, paged memory, serving prefix caches, compact GUI action spaces — as targeted levers on Eq. (5).
- Enforces byte-identical prefixes across compaction windows (Section 3.4) and evaluates every lever on an M4 checkpoint under one quality gate.
- Complements the DeepSeek Harness Super-agent architecture (persistent router session plus isolated worker sessions) with a quantitative attention decomposition into reading, writing, and recap (E = γY, Eq. (7)).
- Uses a 45-point rate-grid conversion protocol and a 111-task cost–quality study showing frontier coordination over Flash-tier workers eliminates the multi-session cost premium (Section 4.4).
- Prices what installed capabilities cost in model context on every unrelated turn (αᶜ hᶜ Nᴾ, Eq. (15)), whereas Cordis (Shi et al. 2026) guarantees clean runtime mounting/unloading without pricing that cost.
- Shows Tool Search plus skill budgeting lowers the break-even reuse rate 23-fold (Eq. (17)).
---
## Cost-aware evaluation of agents
**Covers:** Section 7, "Cost-aware evaluation of agents" paragraph

Prior work argued for reporting compute cost alongside accuracy (Schwartz et al., 2020); exposed cost–accuracy trade-offs in agent evaluation (Kapoor et al., 2025 and the Holistic Agent Leaderboard, Kapoor et al., 2026); routed queries across model cascades (FrugalGPT, Chen et al., 2023); and measured capability growth and human steering cost via task-horizon and developer-productivity studies (Becker et al., 2025; Kwa et al., 2025).

The paper's extension, in the chunk's words, is evaluating "(m, h) jointly across model generations and families (Eq. (2)) under multi-model cost per accepted task (Eq. (4)), accounting for human attention and reusable capability alongside tokens, and gating efficiency claims on pre-specified non-inferiority margins (Piaggio et al., 2012)."

## Tool and context cost in agent loops
**Covers:** Section 7, "Tool and context cost in agent loops" paragraph

The chunk lists the mechanisms this literature contributes:

| Mechanism | Cited sources in chunk |
|---|---|
| Interleaved tool loops that pay repeatedly for growing schemas and histories | Schick et al., 2023; Yao et al., 2023 |
| Learned tool retrieval | Patil et al., 2024; Qin et al., 2024 |
| Server-side tool search | Anthropic, 2025 |
| Code-action interfaces that shrink schemas or round trips | Jones and Kelly, 2025; Varda and Pai, 2025; Wang et al., 2024 |
| Prompt/context compression | Jiang et al., 2023; Kang et al., 2026 |
| Trajectory reduction | Xiao et al., 2026 |
| Paged memory | Packer et al., 2023 |
| Serving prefix caches cutting per-request compute | Gim et al., 2024; Zheng et al., 2024 |
| Compact browser- and computer-use action spaces | Wang et al., 2026; Yang et al., 2024, 2025 |

The paper's positioning: "We unify these mechanisms as targeted levers on Eq. (5), enforce byte-identical prefixes across compaction windows (Section 3.4), and evaluate every lever on an M4 checkpoint under one quality gate."

## Human attention and multi-session coordination
**Covers:** Section 7, "Human attention and multi-session coordination" paragraph

Prior foundations cited: mixed-initiative design (Horvitz, 1999); interruption research quantifying switching and resumption cost (Altmann and Trafton, 2004; Iqbal and Horvitz, 2007; Mark et al., 2005; Parnin and Rugaber, 2011); multi-agent and human-in-the-loop systems plus subjective workload scales for oversight (Mozannar et al., 2025; Wu et al., 2023; Hart, 2006).

Contemporaneous system: "the DeepSeek Harness team's Super-agent architecture identifies the same three-to-five-session human attention bottleneck in multi-task engineering and decouples a persistent router session from isolated worker sessions (DeepSeek Harness Team, 2026)."

The paper's complement: "a quantitative decomposition of attention into reading, writing, and recap (E = γY, Eq. (7)), a 45-point rate-grid conversion protocol, and a 111-task cost–quality study showing that frontier coordination over Flash-tier workers eliminates the multi-session cost premium (Section 4.4)."

## Reusable capability and plugin composition
**Covers:** Section 7, "Reusable capability and plugin composition" paragraph

Prior work cited: skill-accumulating agents improving benchmark reuse (Wang et al., 2023, 2025); Shi et al. (2026) formalizing "spatiotemporal plugin composability via revertible effects and reactive coeffects in Cordis underneath DeepSeek Harness (DeepSeek-AI, 2026)."

The contrast drawn in the chunk: "Whereas Cordis guarantees clean runtime mounting and unloading, Section 5 prices what installed capabilities cost in model context across every unrelated turn (αᶜ hᶜ Nᴾ, Eq. (15)) and shows how Tool Search and skill budgeting lower the break-even reuse rate 23-fold (Eq. (17))."
