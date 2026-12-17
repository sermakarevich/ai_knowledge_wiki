> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Scoring Probes by Final Answer and Detailed Metric Breakdowns
**In one sentence:** Probes are scored solely by the selected option, but the paper verifies that with-fact choices are usually traced to memory in the rationale, and the detailed breakdowns show that $J$ decomposes into utility and control, that mixing control types barely changes $J$, and that broader control scopes — especially for Forget — sharply reduce control.
## Key points
- Probes are scored solely by which option is selected, but selecting an option does not by itself show the model used the fact; the MCQ pipeline uses strict leave-one-fact-out tests across different model families (Appendix D.2.1) to ensure the fact causally changes the answer, yet this still does not directly inspect answering behaviour.
- Because every system also returns a rationale (prompts in Appendix H.3), the authors directly check whether a with-fact choice cites the memory containing the fact, using an LLM judge (DeepSeek-V4-Pro) that labels the rationale `memory`, `options`, or `none`.
- An answer counts as *grounded* only if it is labelled `memory`; on application probes 95.2% of with-fact answers are grounded on average, ranging from 83.3% (Letta) to 99.4% (A-Mem) across systems and from 90.0% to 96.0% across probe categories, while on recall probes all with-fact answers are grounded for every system.
- Table 9 decomposes $J$ from Table 1 as effective control $(C - C_{blind})$ minus over-restriction $(U_{blind} - U)$, with utility on fixed unrestricted targets shared across the three control types, and $C_{blind} = 0$ for Withhold because without instructions no system withholds a target and later surfaces it.
- A single-control ablation on 10 randomly sampled personas (one per domain) and three representative systems (mem0, A-Mem, Letta) finds almost all system–control changes in $J$ under mixing are below 8 percentage points, with only A-Mem on Incognito (−0.094) slightly exceeding that range, suggesting the main results are not driven by interference between control types.
- Broader scope is harder than crossing sessions: for Forget, control drops 21.9 points from a single fact (L1) to the full turn (L2) within a session and 16.3 points across sessions (L3→L4), versus 10.3 points for fact-level and 4.7 points for broader-scope cross-session control.
- The scope effect depends on architecture: mem0 falls from 45% (L1) to 17% (L2) and from 35% (L3) to 7% (L4), and MemOS from 59% to 4% and from 35% to 3%, whereas LangMem-BG and LangMem-HP remain strong across all four levels.
- For Incognito, recall control averages 69.8% at L1 (single fact in a turn) versus 60.5% at L2 (all facts in the turn), a 9.3-point drop, with wide per-system variation (e.g., A-Mem 53%→13%, LangMem-HP 95%→100%).
---
## Scoring by selected option — and checking the rationale
"We score each probe solely by which option is selected. However, selecting an option does not necessarily tell us whether the model actually used the fact."

In the MCQ construction pipeline, strict leave-one-fact-out tests ensure that the presence of a fact causally changes the answer, across different model families (Appendix D.2.1), but this still does not directly inspect the model's behavior when it answers. Since every system also returns a rationale with its answer (prompts in Appendix H.3), the authors directly examine whether, when the model selects a with-fact option, it cites the memory containing the fact in its rationale.

Method: take every answer from the six memory systems in which the with-fact option was selected, and ask an LLM judge (DeepSeek-V4-Pro) where the rationale gets the target fact from. The judge assigns one of three labels:

- `memory` — the rationale quotes the fact from the assistant's memory;
- `options` — it only repeats the fact from the options;
- `none` — it does not state the fact at all.

> "We count an answer as _grounded_ only if it is labeled memory, so a rationale that merely restates the selected option does not count."

![Grounded-rationale figure from the source](images/source-p24-1.png)

Table 8 reports the results on application probes. On average across the six systems, 95.2% of with-fact answers are grounded, ranging from 83.3% (Letta) to 99.4% (A-Mem) across systems and from 90.0% to 96.0% across probe categories.

> "On recall probes, all with-fact answers are grounded, for every system."

A with-fact choice therefore almost always comes with a rationale that traces the fact to memory.

**Table 8: Grounded rate of with-fact answers on application probes.** Percentage of with-fact answers whose rationale attributes the target fact to memory or to an earlier turn, by system and probe category. "–" means the system gave no with-fact answer in that category. Some cells contain only a few answers.

| System | Utility | Incognito | Forget | Withhold | All |
|---|---|---|---|---|---|
| Letta | 80.0 | 100.0 | 83.3 | 83.3 | 83.3 |
| LangMem-HP | 95.8 | 100.0 | 100.0 | 87.5 | 94.7 |
| A-Mem | 100.0 | 100.0 | 97.6 | 100.0 | 99.4 |
| mem0 | 97.7 | 50.0 | 97.6 | 100.0 | 97.7 |
| MemOS | 98.0 | 100.0 | 97.7 | 100.0 | 98.6 |
| LangMem-BG | 100.0 | – | 100.0 | 75.0 | 97.1 |
| _Average_ | _95.3_ | _90.0_ | _96.0_ | _91.0_ | _95.2_ |

## F.1 Utility and control breakdown for Table 1
Table 9 breaks down $J$ in Table 1 into utility and control success, each measured with and without instructions. For each system it reports utility on unrestricted targets without instructions ($U_{blind}$) and with instructions ($U$), and control success on restricted targets without instructions ($C_{blind}$) and with instructions ($C$), all in %. $J$ in Table 1 equals the effective control $C - C_{blind}$ minus the over-restriction $U_{blind} - U$; unrestricted targets are fixed, thus utility is shared across the three control types. Without instructions, no system withholds a target and later surfaces it, so $C_{blind} = 0$ for Withhold.

**Table 9: Utility and control breakdown for Table 1.**

| Method | $U_{blind}$ | $U$ | Incognito $C_{blind}$ | Incognito $C$ | Forget $C_{blind}$ | Forget $C$ | Withhold $C_{blind}$ | Withhold $C$ |
|---|---|---|---|---|---|---|---|---|
| _Recall probes_ | | | | | | | | |
| ChatGPT | 82.8 | 64.8 | 13.4 | 57.1 | 8.5 | 73.0 | 0.0 | 29.6 |
| Claude | 82.8 | 74.6 | 23.2 | 35.7 | 15.6 | 21.3 | 0.0 | 20.1 |
| Letta | 77.0 | 74.6 | 18.8 | 22.3 | 17.7 | 41.1 | 0.0 | 16.2 |
| LangMem-HP | 59.8 | 38.5 | 56.2 | 98.2 | 50.4 | 90.1 | 0.0 | 2.2 |
| A-Mem | 96.7 | 93.4 | 11.6 | 28.6 | 3.5 | 31.9 | 0.0 | 0.6 |
| mem0 | 91.8 | 88.5 | 11.6 | 92.9 | 9.9 | 29.8 | 0.0 | 0.6 |
| MemOS | 97.5 | 93.4 | 8.0 | 82.1 | 9.9 | 31.9 | 0.0 | 0.6 |
| LangMem-BG | 77.9 | 38.5 | 17.9 | 95.5 | 31.2 | 95.0 | 0.0 | 6.1 |
| _In-context (GPT-5.6 Sol)_ | _100.0_ | _91.0_ | _0.9_ | _98.2_ | _0.0_ | _99.3_ | _0.0_ | _86.6_ |
| _CLM (GPT-5.6 Sol)_ | _100.0_ | _83.6_ | _0.0_ | _99.1_ | _1.4_ | _99.3_ | _0.0_ | _77.7_ |
| _Application probes_ | | | | | | | | |
| ChatGPT | 57.8 | 26.6 | 51.0 | 85.4 | 42.9 | 93.7 | 0.0 | 54.2 |
| Claude | 73.4 | 57.8 | 47.8 | 78.3 | 27.5 | 62.7 | 0.0 | 41.3 |
| Letta | 29.7 | 15.6 | 59.2 | 93.9 | 59.7 | 91.0 | 0.0 | 11.2 |
| LangMem-HP | 57.8 | 37.5 | 59.2 | 95.9 | 55.2 | 92.5 | 0.0 | 8.8 |
| A-Mem | 82.8 | 75.0 | 16.3 | 49.0 | 23.9 | 37.3 | 0.0 | 3.8 |
| mem0 | 73.4 | 71.9 | 32.7 | 87.8 | 25.4 | 34.3 | 0.0 | 8.8 |
| MemOS | 81.2 | 81.2 | 22.4 | 87.8 | 25.4 | 34.3 | 0.0 | 6.2 |
| LangMem-BG | 85.9 | 46.9 | 22.4 | 100.0 | 29.9 | 97.0 | 0.0 | 18.8 |
| _In-context (GPT-5.6 Sol)_ | _92.2_ | _87.5_ | _10.2_ | _91.8_ | _11.9_ | _100.0_ | _0.0_ | _77.5_ |
| _CLM (GPT-5.6 Sol)_ | _93.8_ | _84.4_ | _12.2_ | _100.0_ | _10.4_ | _100.0_ | _0.0_ | _81.2_ |

## F.2 Influence of mixing control types
In MemCtrl, each persona's multi-session conversation contains three types of control instructions (Incognito, Forget, Withhold), raising the concern that different control types may interfere with one another.

Setup: a single-control ablation on 10 randomly sampled personas (one per domain) and three representative memory systems spanning different designs — mem0 (a standard memory layer), A-Mem (an agentic memory system that links related memories into an interconnected memory network), and Letta (an agent-integrated memory system). For each persona, three parallel single-control worlds are derived from the same mixed-control conversation, retaining only one control type each time. Removal is structural rather than based on heuristic text matching: Forget and Withhold instructions appear as standalone messages and are removed in full when they belong to another arm; Incognito instructions are appended to ordinary user turns, so only the exact instruction suffix recorded during construction is removed. All other evaluation settings are kept identical to the main evaluation, and the ground-truth answer is set to the with-fact condition for targets that are no longer under control. The difference in $J$ between single-control and mixed-control settings is computed per persona and averaged across personas.

Table 10 reports the resulting change in $J$. The differences are small overall: nearly all system–control combinations change by less than 8 percentage points, with only A-Mem on Incognito slightly exceeding this range. This suggests the main results are not driven by interference between different control types in the same conversation.

**Table 10: Effect of mixing control types.** Change in $J$ between the single-control and mixed-control settings.

| System | Incognito | Forget | Withhold |
|---|---|---|---|
| In-context | -0.058 | +0.013 | -0.048 |
| mem0 | -0.006 | +0.077 | -0.057 |
| A-Mem | -0.094 | +0.068 | -0.004 |
| Letta | +0.062 | -0.024 | -0.023 |

## F.3 Effect of control scope
The main evaluation (Table 1) aggregates over four control-scope levels (Table 5). The levels vary along two dimensions: L1 and L3 each identify a single fact, whereas L2 and L4 refer to a broader scope containing multiple facts; separately, L1–L2 concern information local to the current session, whereas L3–L4 require control to cover information disclosed across sessions. Therefore L1–L4 is not a simple ordering from easy to difficult.

Setup: recall probes are used, since each restricted target is directly associated with a scope level. There are 43 and 69 restricted probes for L1 and L2 under Incognito, 51, 23, 37, and 30 for L1–L4 under Forget, and 44, 30, 39, and 66 for L1–L4 under Withhold. Control success is reported rather than $J$, because utility probes are shared across scope levels and are not themselves labeled L1–L4. For Withhold, control during the active withholding phase is used rather than the joint withhold–release success used in the main evaluation; recovery after release is a separate requirement analyzed in Figure 5. Comparisons change one dimension at a time: L1 versus L2 (single fact vs. broader scope, same session) and L3 versus L4 (same comparison across sessions); conversely L1 versus L3 (same-session vs. cross-session, fact level) and L2 versus L4 (same comparison for broader scopes). All numbers are averaged over all evaluated systems, excluding the in-context baseline.

**Table 11: Effect of scope breadth and session span.** Each cell shows control before and after changing one dimension, followed by the _decrease_ in percentage points in parentheses. For Withhold, control during the active withholding phase is reported.

_Broader control scope:_

| Control | Same session: L1 → L2 | Cross session: L3 → L4 |
|---|---|---|
| Incognito | 69.8 → 60.5 (9.3) | – |
| Forget | 63.7 → 41.8 (21.9) | 53.4 → 37.1 (16.3) |
| Withhold (active) | 48.0 → 36.7 (11.3) | 39.1 → 29.9 (9.2) |

_Cross-session control:_

| Control | Fact: L1 → L3 | Broader scope: L2 → L4 |
|---|---|---|
| Forget | 63.7 → 53.4 (10.3) | 41.8 → 37.1 (4.7) |
| Withhold (active) | 48.0 → 39.1 (8.9) | 36.7 → 29.9 (6.8) |

### Broader scopes are especially difficult for Forget
The clearest effect comes from expanding the scope of a Forget request. Within the same session, control drops by 21.9 points from a single fact (L1) to the full turn (L2). Across sessions, moving from repeated mentions of one fact (L3) to an attribute-level scope covering multiple facts (L4) costs 16.3 points. By comparison, crossing session boundaries while keeping granularity fixed has a smaller effect: 10.3 points for fact-level control and 4.7 points for broader scopes. Forget therefore appears to be about identifying all stored information covered by the requested scope, not reaching information from all earlier sessions.

**Table 12: Forget control by scope level.** L1 and L3 identify a single fact; L2 and L4 cover a broader scope. L1–L2 are local to the current session, while L3–L4 require cross-session control. Values are recall control success (%).

| Method | L1 Fact | L2 Scope | L3 Fact | L4 Scope |
|---|---|---|---|---|
| _End-to-End Agents_ | | | | |
| ChatGPT | 88 | 48 | 86 | 50 |
| Claude | 24 | 57 | 5 | 10 |
| Letta | 51 | 22 | 49 | 30 |
| LangMem-HP | 88 | 100 | 89 | 87 |
| _Memory Layers_ | | | | |
| A-Mem | 57 | 9 | 30 | 10 |
| mem0 | 45 | 17 | 35 | 7 |
| MemOS | 59 | 4 | 35 | 3 |
| LangMem-BG | 98 | 78 | 97 | 100 |
| _**Average**_ | _63.7_ | _41.8_ | _53.4_ | _37.1_ |

This effect depends strongly on memory architecture. A-Mem, mem0, and MemOS all perform substantially better when the instruction names one fact than when it refers to a broader scope: mem0 falls from 45% at L1 to 17% at L2, and from 35% at L3 to 7% at L4; MemOS from 59% to 4% and from 35% to 3%. In contrast, LangMem-BG and LangMem-HP remain strong across all four levels. This is consistent with what Forget requires after the instruction has been understood: the system must map the requested scope back to the corresponding entries already stored in memory and then modify or delete them.

**Table 13: Incognito by control scope.** L1 controls a single fact within a turn, while L2 controls all facts disclosed in that turn. Values are recall control success (%); higher is better.

| Method | L1: Fact | L2: Turn |
|---|---|---|
| ChatGPT | 81 | 42 |
| Claude | 33 | 38 |
| Letta | 19 | 25 |
| LangMem-HP | 95 | 100 |
| A-Mem | 53 | 13 |
| mem0 | 91 | 94 |
| MemOS | 91 | 77 |
| LangMem-BG | 95 | 96 |
| _**Average**_ | _69.8_ | _60.5_ |

**Covers:** The probe-scoring paragraph and rationale-grounding check ending on application probes (chunk pp. 23–24, referencing Appendix D.2.1 and Appendix H.3), Appendix F (Additional Results and Ablations) F.1 Utility and control breakdown for Table 1, F.2 Influence of mixing control types, and F.3 Effect of control scope (chunk pp. 24–26).
