[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Validation by Intervention
**In one sentence:** Pruning LLM-as-a-Judge-identified waste spans harms task success far less than removing reasoning entirely, validating the waste definition, and the framework then finds ~18% of output tokens are waste with detours dominating and no waste-vs-success trade-off.
## Key points
- Pruning LLMaJ-identified waste has much less impact on task success than removing reasoning entirely, holding across SWE-bench Verified and MCP-Atlas.
- Intervention experiments support the minimalism-based definition of token waste and LLMaJ's ability to find removable content with limited impact on behavior and performance.
- Across collected trajectories, roughly 18% of output tokens are identified as waste.
- For more than 45% of tasks, one agent's wasted output alone exceeds the entire output of another agent that successfully solves the same task.
- Failed trajectories generally have higher waste ratios in visible responses and tool calls than successful ones, except Kimi-K3 reasoning where successful trajectories have higher waste — so waste is not simply a consequence of failure.
- No clear trade-off emerges between waste ratio and success rate: in several benchmarks models with less waste still achieve higher success rates.
- Detours generally dominate waste across almost all models, attributed to trying several paths in unfamiliar tools/environments.
- Waste varies much more across benchmarks than across models, with MCP-Atlas generally exhibiting the highest waste.
---
## Intervention result (Table 3 tail)
**Covers:** intervention validation tail — span pruning vs reasoning removal (Tables 1–3 per plan)

> "As shown in Table 3, pruning LLMaJ-identified waste has much less impact on task success than removing the reasoning entirely. This pattern holds across both SWE-bench Verified and MCP-Atlas, suggesting that the identified spans can be removed during agent execution with relatively limited effect on performance."

> "To summarize, these intervention experiments provide complementary evidence for our waste identification. The results support both our minimalism-based definition of token waste and the effectiveness of LLMaJ in identifying content that can be removed with limited impact on agent behavior and task performance."

## How Many Tokens Is Your AI Agent Wasting? (Section 5)
**Covers:** Section 5 framework application across models and tasks

> "With the framework established and validated, we next apply it across models and tasks to measure the prevalence and composition of token waste in agent trajectories. Across the collected trajectories, roughly 18% of output tokens are identified as waste. Strikingly, for more than 45% of tasks, the wasted output of one agent alone exceeds the entire output of another agent that successfully solves the same task."

## How Much of the Output Bill Is Wasted? (Section 5.1)
**Covers:** Section 5.1 cross-model waste ratios, solved vs failed, performance-waste Pareto, pattern distribution (Figures 3–5)

Cross-model comparison measures the fraction of each model's output cost attributable to identified waste, covering visible responses and tool calls across all models; for Kimi-K3, which also exposes its full reasoning trace, reasoning waste is reported separately; results averaged across four benchmarks.

Figure 3 averaged waste ratios (waste cost / audited output cost, averaged across four benchmarks):

| Model | Waste ratio |
|---|---|
| sonnet-5 | 24.9% |
| gemini-3.1-pro | 17.9% |
| kimi-k3 | 17.6% |
| gpt-5.6-terra | 15.0% |
| fable-5.1 | 14.4% |
| gpt-6-astra | 11.0% |
| kimi-k3 (reasoning tokens) | 26.6% |

> "For all six models, failed trajectories generally have higher waste ratios in visible responses and tool calls than successful trajectories. Kimi-K3 shows the opposite pattern in its reasoning, where successful trajectories have a higher waste ratio. These contrasting patterns suggest that token waste is not simply a consequence of task failure."

> "Given that failure alone does not explain waste, the next question is whether higher waste is associated with better task performance. Across models and benchmarks, no clear trade-off emerges between waste ratio and success rate. As shown in Figure 4, in several benchmarks, models with less waste can still achieve higher success rates than models with more waste. These results suggest that agents can reduce waste without giving up performance."

Figure 4 covers Performance-Waste Pareto across kimi-k3, gemini-3.1-pro, gpt-5.6-terra, sonnet-5, fable-5.1, gpt-6-astra on tau2-airline, tau2-retail, mcp_atlas, claw_eval, swe_verified, plotting success rate vs waste ratio.

Waste patterns (Section 2 defines four: Restate, Duplicate-Fetch, Padding, Detour); Figure 5 shows distribution across models:

> "Although the distributions differ, detours generally dominate the waste across almost all of them. This is expected, because the agents have to explore unfamiliar tools and environments. In these cases, the agents often need to try several paths before they find one that works, which can lead to potentially wasteful detours."

Hypothesized directions: better tool selection and routing, more structured representations of tools and environments, and reusable knowledge that helps agents avoid repeatedly exploring similar paths.

## Which Agentic Tasks Waste the Most? (Section 5.2 start)
**Covers:** Section 5.2 benchmark breakdown start (Figure 6)

> "Exploration depends on the environment, so we next break the waste down by benchmark. Figure 6 demonstrates that waste varies much more across benchmarks than across models. Among the evaluated benchmarks, MCP-Atlas generally exhibits the highest waste."
