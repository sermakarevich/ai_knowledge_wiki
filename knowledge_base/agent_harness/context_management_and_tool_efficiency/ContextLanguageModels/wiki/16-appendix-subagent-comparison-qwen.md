> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Base / Summary / CLM / CLM-subagents on Qwen3.6-27B

**In one sentence:** On EdgeBench-10 with a 128K budget, context-managed harnesses lift Qwen3.6-27B from a 32.4 base score to about 47–50, and evolved context-management skills raise ContextBench accuracy sharply (e.g. Log Triage 0.0% → 100.0%).

## Key points
- Figure 19 (EdgeBench-10, single-repository optimization, 128K context budget, Qwen3.6-27B, ten tasks, three seeds) compares Base, Summary, CLM and CLMs (subagents) on score against wall-clock hours and against compute.
- The base harness scores 32.4 using 14 PF mean compute per trial (PF = prefix-reuse PFLOPs).
- The other end labels read 47.3 | 142 PF, 47.8 | 222 PF and 50.2 | 219 PF; the y-axis "best score so far" runs up to 50.
- In assisted evolution (Qwen3.6-27B agent, Claude Fable 5.1 proposer, no initial context-management instruction), development accuracy rises from 97.6% to 100.0% on Needle Retention, 45.3% to 65.8% on Sudoku Sketchpad, 22.3% to 83.8% on KV Store and 0.0% to 100.0% on Log Triage.
- On the held-out test split, the selected KV Store skill raises accuracy from 38.3% to 74.2%.
- In self-evolution (Opus 5 as agent and proposer), Opus 5 starts between 94% and 100% accuracy; evolved skills either cut cost at the same or higher accuracy or raise accuracy further.
- Figure 21 shows accuracy and compute on BrowseComp-Plus during RL training for CLM and the summary harness, each with and without the FLOPs reward (the chunk is cut off here).

---

## Figure 19: EdgeBench-10
"EdgeBench-10 single-repository optimization with a 128K context budget. Qwen3.6-27B, ten tasks, three seeds. End labels give final scores and mean compute per trial (PF = prefix-reuse PFLOPs); insets show the base harness."

Panels: (a) Score against time (wall-clock hours, axis 0–12); (b) Score against compute (PF, axis 0–200+). Columns: Base, Summary, CLM, CLMs (subagents).

| Label | Score | Mean compute |
|---|---|---|
| Base | 32.4 | 14 PF |
| (end label) | 47.3 | 142 PF |
| (end label) | 47.8 | 222 PF |
| (end label) | 50.2 | 219 PF |

The extracted figure text does not make clear which end label belongs to which harness other than Base.

## In-context evolution (Figure 20)
"Figure 20 extends Figure 8 to all four tasks of ContextBench." In assisted evolution, starting without any context-management instruction, the selected skill raises development accuracy:

| Task | Before | After |
|---|---|---|
| Needle Retention | 97.6% | 100.0% |
| Sudoku Sketchpad | 45.3% | 65.8% |
| KV Store | 22.3% | 83.8% |
| Log Triage | 0.0% | 100.0% |

Held-out test split: the selected KV Store skill raises accuracy from 38.3% to 74.2%.

Self-evolution: "Opus 5 starts between 94% and 100% accuracy, and the evolved skills either reduce cost at the same or higher accuracy or raise accuracy further."

Figure 20 caption: "Evolving context-management skills on ContextBench (32K budget), all four tasks. Assisted evolution (top): Qwen3.6-27B serves as the agent, while Claude Fable 5.1 proposes the skills; the x-axis shows prefix-reuse PFLOPs per task over solved runs. Self-evolution (bottom): Opus 5 serves as both the agent and the skill proposer; the x-axis shows gateway cost per task in USD. Skills are proposed based on training-split rollouts and never use the held-out evaluation set."

Axis ranges visible in the figure: assisted evolution about 2–10 PFLOPs/task depending on task (e.g. Needle Retention 4.05–4.35, KV Store 3.6–4.0); self-evolution about 0.21–1.65 USD/task, accuracy axis 90–100%.

## Reinforcement learning (Figure 21)
"Figure 21 shows accuracy and compute on BrowseComp-Plus during training for CLM and the summary harness, each trained with and without the FLOPs reward." The panels are (a) BrowseComp-Plus performance (held-out, 32K context) and (b) accuracy vs FLOPs, with training steps 0, 35 and 70 marked. The chunk ends before the figure's numbers.

**Covers:** Figure 19 (EdgeBench-10), Figure 20 (ContextBench skill evolution), start of Figure 21 (BrowseComp-Plus RL); about pages 24–25 of the appendix.
