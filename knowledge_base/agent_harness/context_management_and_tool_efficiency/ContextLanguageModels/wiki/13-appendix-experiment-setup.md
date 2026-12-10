> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Experiment Setup and Supplementary Results

**In one sentence:** The appendix gives the training and evaluation settings for CLM versus the summary harness (28K budget, 80 vs 100 turns, binary judge reward, CLM-only efficiency bonus), and shows that CLM's gains grow with model size (Qwen3.6-27B edits its context more often than Qwen3.5-9B) while CLM stays on the Pareto frontier.

## Key points
- Each turn generates up to 4,096 tokens. CLM uses a 28K context budget with a 2,048-token reserve and up to 80 turns (editing turns are not counted); the summary harness compacts at 28,672 tokens and runs up to 100 turns.
- The task reward is binary, given by GPT-5.4-nano with the DeepSearchQA rubric.
- CLM gets extra training signal: the efficiency advantage from Section 4.2 with weight 0.25 on context-management tokens, plus penalties for failed tool calls and malformed outputs. The summary harness is trained with the task reward alone.
- Training uses 16 H200 GPUs for the policy and 48 for rollout generation.
- The checkpoint is chosen by highest accuracy on 500 held-out OpenResearcher questions (ties within one standard error go to the earlier checkpoint), then evaluated on all 830 BrowseComp-Plus questions with the same judge.
- With Qwen3.5-9B, CLM reaches 39.9% on BrowseComp-Plus versus 37.7% for the summary harness. With Qwen3.6-27B, CLM reaches the highest BrowseComp-Plus accuracy (59.4%) and lies on the Pareto frontier of all three benchmarks.
- The smaller model edits less: on TerminalBench 2.1, Qwen3.5-9B edits 1.4 times per task on average (no edit in half of tasks) versus 2.6 for Qwen3.6-27B.
- Median peak context is correspondingly higher for Qwen3.5-9B: 30.2K tokens of the 32K limit, versus 17.6K for Qwen3.6-27B.

---

## Training and evaluation setup

| Setting | CLM | Summary harness |
|---|---|---|
| Generated tokens per turn | 4,096 | 4,096 |
| Context budget | 28K, with 2,048-token reserve | compacts at 28,672 tokens |
| Max turns | 80 (editing turns excluded from count) | 100 |
| Task reward | Binary, GPT-5.4-nano, DeepSearchQA rubric | Same |
| Extra reward terms | Efficiency advantage (Section 4.2), weight 0.25 on context-management tokens; penalties for failed tool calls and malformed outputs | None (task reward alone) |

- Hardware: 16 H200 GPUs for the policy, 48 for rollout generation.
- Checkpoint selection: highest accuracy on 500 held-out OpenResearcher questions; ties within one standard error favor the earlier checkpoint.
- Final evaluation: all 830 BrowseComp-Plus questions, same judge.
- Prefix-reuse FLOPs: computed with Qwen3.5-9B model constants and exact token-level prefix matching against the previous turn.
- Results are reported in Table 2 and Figure 21.

## F. Supplementary results

### TerminalBench 2.1, TBLite and BrowseComp-Plus with models of different sizes
Figure 17 places Qwen3.5-9B next to Qwen3.6-27B on the three benchmarks of Figure 5 (32K context limit; cost is prefix-reuse PFLOPs per question; dashed lines show the Pareto frontier).

> "CLM leaves the decision of when and how to edit the context to the model, so its gains grow with the model's ability to make that decision."

| Model | BrowseComp-Plus accuracy (CLM) | Edits per task (TerminalBench 2.1) | Median peak context |
|---|---|---|---|
| Qwen3.5-9B | 39.9% (summary harness: 37.7%) | 1.4 avg; no edit in half of tasks | 30.2K of 32K |
| Qwen3.6-27B | 59.4% (highest accuracy) | 2.6 avg | 17.6K |

With Qwen3.6-27B, CLM lies on the Pareto frontier of all three benchmarks. Methods compared in the figure include Base, Summary, Self-Compact, MEM1, ACM and (for the 27B model) RLM.

### Math optimization problems
Figure 18 shows the best score so far against the number of scored attempts for each method on the four problems (the chunk contains only the figure's garbled axis text, no numbers).

### EdgeBench-10 with a 128K context budget
Figure 19 repeats the EdgeBench-10 comparison of Figure 6 with a 128K budget. The three methods that manage context keep improving over the twelve hours, while the base harness stops improving within the first two hours. The chunk ends mid-sentence ("At a 32K budget, CLM with and without…"), followed by garbled figure text (OpenEvolve, OpenEvolve-Agent, CLM, CLMs (subagents); 100 attempts, 5 h wall).

**Covers:** Appendix experiment details (end of the setup section) and Appendix F "Supplementary Results" up to the start of the EdgeBench-10 128K discussion (pp. 23–24).
