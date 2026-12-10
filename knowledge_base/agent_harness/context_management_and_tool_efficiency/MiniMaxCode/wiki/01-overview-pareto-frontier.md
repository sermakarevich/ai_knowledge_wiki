> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# MiniMax Code: Harness Engineering for Agent Efficiency
**In one sentence:** Engineered across Token, Attention, and Leverage efficiency layers under a non-inferiority quality gate, MiniMax Code matches Claude Code's frontier quality using 57% fewer tokens and stands on the Pareto frontier where no harness scores higher on fewer tokens.
## Key points
- Running the same M4 checkpoint across eight mainstream coding harnesses on 230 tasks shows top-tier scores converge while per-task token cost varies nearly threefold.
- The paper rejects compute savings that exhaust the user as merely shifting the bill into a "human attention tax," and instead formulates whole-system efficiency as accepted work per unit of scarce resource under a non-inferiority quality gate.
- Token Efficiency targets eliminating quadratic context re-reading.
- Attention Efficiency targets freeing developers from multi-window supervision via asymmetric model coordination.
- Leverage Efficiency targets packaging proven workflows into reusable skills, plugins, and Mini Apps that compound across tasks.
- MiniMax Code matches Claude Code's frontier quality using **57% fewer tokens** — less than half the token cost per task — and is open-sourced under the MIT license at [MiniMax-AI/minimax-code](https://github.com/MiniMax-AI/minimax-code).
---
## Harness as efficiency lever, not thin wrapper
**Covers:** pp. 1–2 — title, framing paragraph, Figure 1

Agent harnesses are "often dismissed as thin wrappers around a model," but the paper's controlled comparison shows the harness itself is a first-order efficiency lever:

- Same model: M4 checkpoint.
- Same workload: 230 tasks.
- Eight mainstream coding harnesses.
- Finding: "while top-tier scores converge, per-task token cost varies nearly threefold."

The normative point is verbatim: "Because an agent that saves compute by exhausting its user merely shifts the bill into a human attention tax," efficiency must be measured as whole-system efficiency across scarce human-centered resources, not model capability alone.

## Three human-centered layers
**Covers:** p. 1 framing paragraph and Figure 1(a)

The paper defines whole-system efficiency as "accepted work per unit of scarce resource under a non-inferiority quality gate," engineered across three layers:

| Layer | Scarce resource / mechanism in chunk |
|---|---|
| Token Efficiency | Eliminating quadratic context re-reading |
| Attention Efficiency | Freeing developers from multi-window supervision via asymmetric model coordination |
| Leverage Efficiency | Packaging proven workflows into reusable skills, plugins, and Mini Apps that compound across tasks |

Figure 1(a) is captioned in the chunk as: "Efficiency is engineered across three humancentered layers—Token, Attention, and Leverage—where savings propagate forward, packaged workflows compound across later tasks, and every gain must pass a non-inferiority quality gate (Section 2)."

## Pareto-frontier result
**Covers:** p. 1 Figure 1(b) and caption

![Whole-system efficiency in MiniMax Code: three layers and Pareto comparison across eight harnesses](images/source-p1-1.png)

Figure 1(b), titled in the chunk "**(b) Same M4 Across 8 Harnesses (230 Tasks)**," plots score (approximately 54–59 in the garbled extraction) against "Tokens per assigned task (M, lower is better)" (approximately 15–50M in the extraction).

The chunk's verdict is verbatim:

> "**Pareto frontier:** none scores higher on fewer tokens"

And the caption states:

> "Running the same M4 checkpoint across eight coding-agent harnesses on 230 tasks, MiniMax Code stands on the Pareto frontier, matching Claude Code's frontier score with 57% fewer tokens per task (Section 6.5)."

The body restates the same claim as: "matching Claude Code's frontier quality using **57% fewer tokens** (less than half the token cost per task), with no harness scoring higher on fewer tokens."

## Paper map in this chunk
**Covers:** p. 2 — Contents list

The chunk closes with the full Contents (Sections 1–9 plus Appendix), which scopes the rest of the wiki:

- 1 Introduction; 2 Efficiency Modeling; 3 Token Efficiency; 4 Attention Efficiency; 5 Leverage Efficiency; 6 Benchmark (including 6.5 Comparison with Other Harnesses); 7 Related Work; 8 Discussion; 9 Conclusion; Appendix.
- Correspondence in chunk: `MiniMaxCode@minimax.io`; "© 2026 MiniMax. All rights reserved."
