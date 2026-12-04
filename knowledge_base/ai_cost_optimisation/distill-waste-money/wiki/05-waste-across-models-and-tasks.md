[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Waste Across Models and Tasks — Figure 6 and Longer-Run Dynamics
**In one sentence:** Waste varies more across benchmarks than across models, longer contexts or longer runs do not consistently mean more waste, and extra reasoning tokens do not simply become waste.
## Key points
- Figure 6 comparison finds waste ratios vary much more across benchmarks than across models, so waste depends more on task, tools and environment than on choice of LLM.
- MCP-Atlas shows higher waste because its tasks are open-ended with many unfamiliar tools and environments, forcing agents to first determine which tools and sources are needed, causing more frequent detours.
- Longer contexts do not necessarily lead to more waste: across benchmarks larger-context trajectories can waste more, less, or roughly the same share, so the relationship depends strongly on the task.
- Detours and repeated fetches themselves inflate context by adding content, so a larger context is often a consequence of waste and should not be read as its cause.
- Measured by number of turns (Figure 8), there is no consistent pattern in how waste changes over a trajectory — waste ratio can either decrease or increase as the run evolves.
- Kimi-K3 tested on the same tasks at four reasoning efforts (None, Low, High, Max) confirms more reasoning does not always raise success rate; it was chosen because it is the only evaluated model exposing complete reasoning traces.
- At Max effort the model generates 6.6× more reasoning tokens per trajectory than at Low, but on average 66% of this reasoning is still judged non-wasteful, with no consistent monotonic trend between effort and overall waste ratio (Figure 10).
- The wasted share of reasoning is highest early in the trajectory and lower toward the end across most benchmarks and effort levels (Figure 11), so simply cutting reasoning short may not reduce waste best.
---
## Figure 6: waste varies by benchmark, not model
> "Figure 6: Comparing waste ratio across the benchmarks, waste ratios vary much more across benchmarks than across model."

> "because the tasks in MCP-Atlas are usually open-ended and involve a large set of unfamiliar tools and environments. Agents must first determine which tools and sources are needed before completing the tasks, which leads to more frequent detours and higher waste."

> "Overall, the differences across benchmarks indicate that agent waste depends more on the task, the tools and the environment than on the choice of LLM."

**Covers:** Figure 6 comparison statement and MCP-Atlas explanation
## 5.3 Do Longer Runs Waste More?
Intuition stated in chunk: hard and exploratory tasks may result in long trajectories, so one might expect longer runs to waste more; tested with two measurements.

First measurement — context size vs waste per model (Figure 7, averaged waste ratio across models against context length):
> "Longer contexts do not necessarily lead to more waste. Across benchmarks, trajectories with larger contexts can waste more, less or roughly the same share of their output. Therefore, the relationship depends strongly on the task."

Causal direction warning:
> "Furthermore, some of the waste patterns can themselves make the context larger. For instance, detours and repeated fetches keep adding content to the trajectory, which significantly increases the context size. As a result, a larger context is often a consequence of waste, and it should not be read as its cause."

Implication: it may be more effective to reduce waste with strategies that fit each task and agent setup, instead of uniformly forcing agents into shorter trajectories.

Figure caption (verbatim):
> "Figure 7: Waste ratio against the context length. Across benchmarks, trajectories with larger contexts can waste more, less or roughly the same share of their output."

Axes in chunk: waste ratio (0%/50%/100%) vs largest context read in one turn (tokens, log scale); panels: tau2-airline, tau2-retail, mcp_atlas, claw_eval, swe_verified.

Second measurement — number of turns / position in run (Figure 8, each run cut into 10 equal parts, start/middle/end):
> "Second, the length of a trajectory can also be measured by the number of turns. Under this measure, there is no consistent pattern in how waste changes over a trajectory either, as shown in Figure 8."

Figure caption (verbatim):
> "Figure 8: As the trajectory evolves, the waste ratio can either decrease or increase."

Implication: it may be more effective to apply different strategies at different stages of a run, instead of uniformly constraining the entire trajectory.

**Covers:** Section 5.3 with Figures 7–8 (context-length test and turn-position test)
## 6 When More Reasoning Stops Paying Off
> "Prior studies have shown that giving models more reasoning does not always lead to better performance (Snell et al., 2025; Wu et al., 2025; Zhou et al., 2026; Chen et al., 2026b)."

Question: what happens to the additional reasoning when increasing reasoning effort no longer improves task performance. Definition: "additional reasoning" refers to the increase in reasoning tokens associated with higher reasoning-effort settings, rather than an extension of the same trajectory.

Setup: evaluate Kimi-K3 on the same four benchmarks and same set of tasks, varying reasoning effort across four levels (None, Low, High, to Max); Kimi-K3 used because it is the only evaluated model that exposes its complete reasoning traces, enabling direct measurement of waste in both reasoning and visible execution. Results confirm more reasoning does not always lead to higher success rate (Figure 9); further trajectory-structure and action-level analyses are in Appendix A.

Figure caption (verbatim):
> "Figure 9: Success rate of Kimi-K3 across reasoning-effort settings. Increasing reasoning effort does not consistently improve task performance."

**Covers:** Section 6 setup and Figure 9 claim
## 6.1 Does the Additional Reasoning Become Waste?
Answer in chunk: no — additional reasoning tokens do not simply become waste.

- At Max effort, the model generates 6.6× more reasoning tokens per trajectory than at Low, but on average 66% of this reasoning is still judged as non-wasteful.
- Figure 10 caption (verbatim): "Figure 10: Overall waste ratio of Kimi-K3 across reasoning-effort settings, showing no consistent monotonic trend."
- Detail: across all four effort levels and benchmarks, no consistent monotonic relationship between reasoning effort and overall waste ratio; as effort increases, waste rises on some benchmarks but falls on others, even though agents consistently generate more reasoning.
- Conclusion: reasoning effort changes the amount of computation, but does not predict how much of this changed computation is wasted.
- Stage test (Figure 11, each run cut into 5 equal parts): if longer reasoning simply accumulated waste, wasted share would increase toward later stages; instead across most benchmarks and effort levels the wasted share is highest early and lower toward the end, so simply cutting reasoning short may not be the best way to reduce waste.

Figure caption (verbatim):
> "Figure 11: Waste ratio of reasoning across trajectory stages under different reasoning efforts."

**Covers:** Section 6.1 with Figures 10–11 (6.6× / 66% figures, monotonicity test, early-vs-late stage pattern)
## 6.2 Where Does the Extra Reasoning Go? (partial — chunk cuts off)
Method: separate token usage and waste in the chain of thought (thinking tokens) from those in responses and tool calls (response tokens). Figure 12 shows increasing reasoning effort affects these two streams differently.

- With reasoning turned off, responses and tool calls carry a larger share of waste than at any effort level with reasoning enabled.
- Example: on τ2-retail and SWE-bench Verified, the None setting produces about 12 times as many response and tool-call tokens as Low does.
- Enabling reasoning generally makes visible responses and tool calls less wasteful; sentence on Low-to-High increase is cut off mid-sentence in the chunk ("However, as reasoning effort increases further from Low to High, the").

**Covers:** Section 6.2 opening and ~12× None-vs-Low figure (truncated in source chunk)
