> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Ablation Conditions (Cold Start, Harness Transfer, Problem-Only Memory)
**In one sentence:** The chunk reports held-out Before/After target-RSI scores for four conditions — Cold Start, Harness Transfer, Problem-Only Memory, and Full SIM — across domains/seeds (Tables 5–6, Figure 8), plus a harness-agent comparison of Gemini 3.8 Flash vs Claude Opus 5.5 (Table 7) and the framing for case studies (§F).
## Key points
- Four conditions are compared throughout target RSI: Cold Start, Harness Transfer, Problem-Only Memory, and Full SIM (ours), with Before/After held-out target scores per domain/seed.
- Cross-dataset CRSI (Table 5): Full SIM finishes highest in each row shown — e.g. Coding/AHE 18.18→24.85, Coding/Terminus-2 19.39→21.82, Text cls./FewShotAll 72.92→77.92, Workspace/ReAct 74.93→87.89, Engineering/ReAct 39.13→46.96.
- Cross-model CRSI from Claude Opus 5.5 to Gemini 3.8 Flash (Table 6): the three transfer conditions share the Opus-evolved starting harness; Full SIM again has the highest final score in each row — e.g. Coding/AHE 13.94→21.82, Text cls./FewShotAll 77.72→83.80, Workspace/ReAct 68.41→84.75, Engineering/ReAct 34.78→50.43.
- Figure 8 tracks source scores during target RSI (coding, TB2.1→TB4, Gemini 3.8 Flash): held-out TB2.1 score (45 tasks, 225 rollouts; one rollout is 0.44 points) of the harness retained after each target round from the AHE seed, one run per condition; the three transfer conditions start from the source-evolved harness while Cold Start begins from the seed.
- Ablation §E.4.1 asks "Is Recording Only Root Causes Enough?": from the same evolved harness, "Full SIM finishes above both no-memory and root-cause-" continuation, testing each memory condition throughout target RSI including inherited information and target-stage updates.
- Harness-agent comparison (Table 7, §E.4.2): replacing Gemini 3.8 Flash with Claude Opus 5.5 as proposer/selector during TB2.1 source RSI gives higher After scores — "Opus scores higher, with a smaller held-out margin on Terminus-2"; e.g. Evolve/AHE After 90.45 (Gemini) vs 91.23 (Opus), Evolve/Terminus-2 89.09 vs 92.21; held-out TB2.1 score is "1.06 points higher with Opus for AHE and 0.05 points higher for Terminus-2."
- Case-study framing (§F): distinguishes "improvements within a fixed setting from continued optimization after transfer"; source-RSI cases cover command transport and parsing (§F.1), CRSI cases follow completion control TB2.1→TB4 (§F.2), compare continuations with/without SIM (§F.3), trace new evidence appended to P3 (§F.4); detailed coding cases use Terminus-2 and Gemini 3.8 Flash.
---
## Cross-dataset CRSI scores (Table 5)
**Covers:** Table 5 — held-out target scores before and after target RSI, six settings

| Domain / seed | Cold Start Before | Cold Start After | Harness Transfer Before | Harness Transfer After | Problem-Only Memory Before | Problem-Only Memory After | Full SIM Before | Full SIM After |
|---|---|---|---|---|---|---|---|---|
| Coding / AHE | 16.36 | 19.39 | 18.18 | 20.61 | 18.18 | 18.79 | 18.18 | 24.85 |
| Coding / Terminus-2 | 18.18 | 19.39 | 19.39 | 19.39 | 19.39 | 20.61 | 19.39 | 21.82 |
| Text cls. / NoMemory | 68.60 | 72.00 | 71.40 | 71.00 | 71.40 | 73.40 | 71.40 | 73.60 |
| Text cls. / FewShotAll | 75.72 | 75.92 | 72.92 | 74.12 | 72.92 | 75.52 | 72.92 | 77.92 |
| Workspace / ReAct | 73.89 | 82.98 | 74.93 | 85.07 | 74.93 | 85.54 | 74.93 | 87.89 |
| Engineering / ReAct | 39.13 | 40.87 | 39.13 | 42.61 | 39.13 | 42.61 | 39.13 | 46.96 |

> "Table 5 | Cross-dataset CRSI: held-out target scores before and after target RSI for the six settings of Figure 3. The first column identifies the domain and seed harness. Bold marks the highest final score in each setting."

## Cross-model CRSI scores (Table 6)
**Covers:** Table 6 — Claude Opus 5.5 to Gemini 3.8 Flash, exact held-out scores for Figure 4

| Domain / seed | Cold Start Before | Cold Start After | Harness Transfer Before | Harness Transfer After | Problem-Only Memory Before | Problem-Only Memory After | Full SIM Before | Full SIM After |
|---|---|---|---|---|---|---|---|---|
| Coding / AHE | 16.36 | 19.39 | 13.94 | 18.18 | 13.94 | 20.61 | 13.94 | 21.82 |
| Text cls. / FewShotAll | 78.32 | 82.72 | 77.72 | 80.20 | 77.72 | 81.32 | 77.72 | 83.80 |
| Workspace / ReAct | 73.89 | 82.98 | 68.41 | 73.42 | 68.41 | 79.22 | 68.41 | 84.75 |
| Engineering / ReAct | 39.13 | 40.87 | 34.78 | 42.61 | 34.78 | 46.96 | 34.78 | 50.43 |

> "Table 6 | Cross-model CRSI (Claude Opus 5.5 to Gemini 3.8 Flash): exact held-out scores for Figure 4. Before and After refer to Gemini's target RSI. Both stages use the same benchmark and split; the three transfer conditions share the Opus-evolved starting harness. The first column identifies the domain and seed harness. The Terminus-2 Cold Start counterpart for coding scores 18.18 before and 19.39 after target RSI. Bold marks the highest final score in each row."

## Source scores during target RSI (Figure 8)
**Covers:** Figure 8 caption — coding, TB2.1→TB4, Gemini 3.8 Flash, AHE seed

> "Figure 8 | Source scores during target RSI (coding, TB2.1→TB4, Gemini 3.8 Flash): held-out TB2.1 score (45 tasks, 225 rollouts; one rollout is 0.44 points) of the harness retained after each target round from the AHE seed, with one run per condition. The three transfer conditions start from the source-evolved harness; Cold Start begins from the seed."

Axis/context given in chunk: "Held-out TB2.1 score", "Target RSI round", y-axis marks 84/86/88/90, x-axis 0/2/4/6/8/10.

## What do the ablations show? (§E.4–E.4.1)
**Covers:** §E.4–E.4.1 — root-cause-only vs full memory

- Verbatim fragments: "E.4. What Do the Ablations Show?", "E.4.1. Is Recording Only Root Causes Enough?", "From the same evolved harness, Full SIM finishes above both no-memory and root-cause-", "only continuation in all ten settings (Tables 5 and 6). This comparison tests each memory condition throughout target RSI, covering both inherited information and target-stage updates".
- "(Appendix C.3). The main results discuss the margins and the mixed effects of retaining root causes alone (§4.2 and §4.3.1)."

## Does the choice of harness agent matter? (§E.4.2, Table 7)
**Covers:** §E.4.2 + Table 7 — Gemini 3.8 Flash vs Claude Opus 5.5 as harness (optimization) agent on TB2.1 source RSI

| Set | Seed | Before | After (Gemini 3.8 Flash) | Gain (Gemini) | After (Claude Opus 5.5) | Gain (Opus) |
|---|---|---|---|---|---|---|
| Evolve | AHE | 86.82 | 90.45 | +3.63 | 91.23 | +4.41 |
| Evolve | Terminus-2 | 85.91 | 89.09 | +3.18 | 92.21 | +6.30 |
| Held-out | AHE | 85.78 | 90.22 | +4.44 | 91.28 | +5.50 |
| Held-out | Terminus-2 | 87.56 | 91.56 | +4.00 | 91.61 | +4.05 |

> "Table 7 | Source RSI on TB2.1 with Gemini 3.8 Flash or Claude Opus 5.5 as the harness agent, the optimization agent that proposes and selects harness edits: the score of the seed harness, and the score after source RSI with each harness agent. Gain is the change from Before; bold marks the higher After score within each row."

Verbatim fragments: "Opus scores higher, with a smaller held-out margin on Terminus-2. Table 7 replaces Gemini 3.8 Flash with Claude Opus 5.5 as the proposer and selector during TB2.1 source RSI.", "held-out score is 1.06 points higher with Opus for AHE and 0.05 points higher for Terminus-2.", "This experiment varies the optimization agents; the policy-model transitions are studied separately in §4.3."

## Case studies framing (§F–F.1)
**Covers:** §F–F.1 header/intro text present in chunk

> "F. Case Studies"
> "We distinguish improvements within a fixed setting from continued optimization after transfer. The source-RSI cases show changes to command transport and parsing (§F.1). The CRSI cases follow completion control from TB2.1 to TB4 (§F.2), compare continuations with and without SIM (§F.3), and trace new evidence appended to P3 (§F.4). These are complementary views of the coding transfer study, not independent repetitions. We then summarize transfer patterns in the four domains (§F.5) and draw together the lessons for SIM (§F.6). The detailed coding cases use Terminus-2 and Gemini 3.8 Flash."
> "Evidence in the cases. These cases document edit histories rather than estimate each edit's contribution to the final score. Code fragments are simplified; displayed SIM records retain their stored text, including truncations. Appendix D.3 defines the fields."
> "F.1. How Does RSI Improve the Source Harness?"
> "These examples stay within source RSI: feedback identifies a harness failure and leads to"
