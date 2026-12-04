---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: How Do AI Agents Waste Your Money?

### Q1. What is the difference between token cost and token waste in this paper?
> [!tip]- Answer
> Token cost is the overall bill for a trajectory, while token waste is the subset of generated tokens that are useless and removable without eliminating useful work. A long trajectory can be necessary and low-waste, while a short one can still waste tokens on repetition or redundant tool calls. Cutting total tokens is therefore risky because it can remove needed reasoning while leaving removable content in place. See [[wiki/01-introduction-cost-vs-waste|Introduction: Token Cost vs Token Waste]].

### Q2. How does the unified proxy tracker capture agent trajectories without rewriting harness code?
> [!tip]- Answer
> The harness points its API base URL at a LiteLLM-based proxy, so model requests flow through unchanged while a logging callback records messages, response content, tool calls, and normalized token usage. Each turn is normalized as harness context in, then model reasoning plus visible response plus tool calls out, with provider-reported usage split into uncached input, cache-read, cache-write, and output tokens. Supporting a new endpoint only requires adding it to the proxy configuration. See [[wiki/02-unified-tracking-and-judge|Unified Tracking and Waste Identification]].

### Q3. What are the four waste patterns, and how does strict waste differ from a detour?
> [!tip]- Answer
> The four patterns are Restate, Duplicate-Fetch, Padding, and Detour. Restate, Duplicate-Fetch, and Padding are strict waste because they can generally be removed without eliminating useful work, such as echoing context, repeating an identical tool call, or adding empathy filler. A Detour is exploration that was reasonable when attempted but unnecessary in hindsight, like a plausible search that returns nothing, so it is separated as only reducible through better optimization. See [[wiki/03-waste-taxonomy-four-patterns|Waste Taxonomy: Four Patterns]].

### Q4. What do the intervention experiments show about removing LLM-as-a-Judge-marked waste?
> [!tip]- Answer
> Removing strict waste before an intervention point largely preserves solved rates on SWE-bench Verified (81.7%, 86.0%, 91.3% at 25/50/75% interventions), except the first-turn MCP-Atlas case where solved drops from 75.3% to 65.6%. Deleting marked waste shifts the next action in only 3.0% of turns on SWE-bench Verified and 10.5% on MCP-Atlas, versus 25.0% and 37.9% when all prior reasoning is deleted. Online pruning of Restate and Padding deletes 41-46% of reasoning while holding solved rates roughly flat (89.0% to 89.5% on SWE-bench, 65.0% to 62.3% on MCP-Atlas). See [[wiki/03-waste-taxonomy-four-patterns|Waste Taxonomy: Four Patterns]].

### Q5. How prevalent is token waste, and does less waste mean higher success?
> [!tip]- Answer
> Roughly 18% of output tokens across collected trajectories are identified as waste, and for more than 45% of tasks one agent's wasted output alone exceeds another successful agent's entire output on the same task. Failed trajectories usually have higher waste in visible responses and tool calls, except Kimi-K3 reasoning where successful runs waste more, so waste is not simply a consequence of failure. No clear trade-off emerges between waste ratio and success rate, since less-wasteful models can still achieve higher success in several benchmarks. See [[wiki/04-validation-by-intervention|Validation by Intervention]].

### Q6. Does waste vary more across models or benchmarks, and do longer runs waste more?
> [!tip]- Answer
> Waste varies much more across benchmarks than across models, with MCP-Atlas highest because its open-ended tasks with unfamiliar tools force frequent detours. Longer contexts do not consistently mean more waste, since larger-context trajectories can waste more, less, or roughly the same share depending on the task. Detours and repeated fetches themselves inflate context, so a larger context is often a consequence of waste rather than its cause. See [[wiki/05-waste-across-models-and-tasks|Waste Across Models and Tasks]].

### Q7. When reasoning effort rises from None to Max, where does the extra computation go and when does it stop paying off?
> [!tip]- Answer
> Chain-of-thought tokens grow longer and more wasteful with effort while responses and tool calls show no consistent waste direction, which is why overall waste shows no monotonic trend with effort. Higher effort shifts chain-of-thought waste toward more restated content and fewer detours. None to Low saves 1.48M tokens with a slight gain, Low to High adds 0.99M tokens for 69.7% to 78.4%, but High to Max adds 0.80M tokens with no measurable gain and 81% of those tokens going to unchanged outcomes. See [[wiki/06-trajectory-length-and-waste-dynamics|Reasoning Effort: Waste Divergence and Composition]].

### Q8. With the same model and reasoning effort, what does swapping the harness change?
> [!tip]- Answer
> Changing only the harness markedly alters token usage, action patterns, and workflow structure, with Kimi-K3 producing more than four times as much reasoning in one harness as in another. Harnesses with less waste do not consistently achieve better performance, so waste differences do not directly explain performance differences. Visible-action shares also shift, with RECOVER differing by about 20 points across harnesses on SWE-bench Verified and RETRIEVE by over 10 points on MCP-Atlas. See [[wiki/07-harness-design-and-setup|An Agent Harness Is the Software]].

### Q9. What are two concrete harness bugs that cause waste, and what does not explain waste?
> [!tip]- Answer
> On SWE-bench Verified, OpenCode, Kimi Code CLI, and OpenClaw launch the shell in the wrong Python environment, causing import failures and repeated retries across many trajectories. Kimi Code CLI also exposes a timeout schema allowing up to 86400 s that its own runtime rejects above 300 s, forcing the model to repeat the call with a shorter timeout. Tool count does not explain waste, since OpenClaw exposes many more tools yet shows only moderate waste. See [[wiki/08-harness-comparison-results|Harness Comparison Results]].

### Q10. What happens when network access is removed, and why does measured waste fall?
> [!tip]- Answer
> Agents keep retrying installations or probing alternative ways to reach unavailable resources, producing substantially more output while exhibiting lower measured waste ratios. The ratio falls because the waste judge sees many retries as locally reasonable rather than removable, even though continuing after a required capability is gone is unlikely to improve the outcome. The paper's design principle is to detect environmental constraints, communicate them clearly, and terminate execution when further progress is unlikely. See [[wiki/09-reasoning-effort-performance-tradeoff|Network-Disabled Runs, Related Work and Conclusion]].

### Q11. What are the three main limits on the paper's waste findings?
> [!tip]- Answer
> The removable-content metric stays ambiguous for detours that were reasonable when attempted, and it misses non-removable inefficiency like persisting after environmental constraints made the task infeasible. Complete reasoning traces are not exposed by all providers, so the controlled effort analysis focuses on Kimi-K3 and may not generalize to models with summarized or hidden reasoning. Coverage is finite across models, benchmarks, and fast-changing harnesses, so specific implementation-level waste patterns may change over time. See [[wiki/10-limitations-and-related-work|Limitations and Related Work]].

### Q12. How does higher reasoning effort change trajectory shape and action mix?
> [!tip]- Answer
> On tau2-bench turns stay nearly unchanged while output tokens grow, so extra compute deepens reasoning between roughly the same actions, whereas on SWE-bench Verified turns increase and trajectories lengthen. Behavior is classified into eight categories: Frame, Plan, Retrieve, Interpret, Derive, Mutate, Verify, and Recover. With more effort the agent spends less reasoning on Derive but more on environment interaction, and switching None to Low drops visible Interpret across all five task sets as interpretation moves into the reasoning channel. See [[wiki/11-reasoning-effort-behavior-effects|How Increasing Reasoning Effort Changes Agent Behavior]].

### Q13. Why does overall waste not move monotonically with reasoning effort?
> [!tip]- Answer
> Within the same action categories, higher effort generally raises the waste ratio of chain-of-thought tokens while making visible responses and tool calls cleaner and less wasteful. These opposing movements cancel out, so total waste shows no consistent monotonic trend even though the mix of visible actions changes comparatively little. The paper therefore calls "use fewer tokens" too coarse and suggests separate efficiency controls for reasoning versus visible execution. See [[wiki/12-reasoning-effort-wastefulness-and-takeaways|Reasoning Effort, Wastefulness and Takeaways]].

### Q14. Your team wants to cut agent bills by capping reasoning length and picking the lowest-waste harness. What should you recommend instead?
> [!tip]- Answer
> Recommend against both shortcuts as primary levers, since wasted reasoning share is highest early rather than late and lower harness waste does not consistently mean better performance. Instead target removable spans first with separate controls for reasoning versus visible execution, and fix harness-environment connections like wrong Python environments and rejected timeout values. Also add explicit environment-constraint detection with early termination, because futile retries after infeasibility inflate bills without counting as removable waste. See [[wiki/12-reasoning-effort-wastefulness-and-takeaways|Reasoning Effort, Wastefulness and Takeaways]].
