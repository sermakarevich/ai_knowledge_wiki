> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 6 Conclusion
**In one sentence:** Under a strict definition of recursive harness improvement, web search agents that evolve their own creators do not compound gains across generations, so stopping time matters as much as enabling evolution.
## Key points
- The chunk asks whether the ability to improve harnesses itself compounds when web search agents evolve their own creators.
- Under the strict definition of RHI, the answer is no.
- Evolved creators can surpass the initial creator, but their gains are not sustained across generations.
- First-versus-last comparisons cannot capture the distinction between surpassing the initial creator and sustaining gains across generations.
- The number of generations is not a reliable scaling axis in practice.
- The best stopping point varies by task, so deciding when to stop creator evolution matters as much as enabling it.
- The suggested cause is that even effective creators attribute edits only within individual rounds and miss side effects that accumulate across rounds.
- Mechanisms that let creators evaluate their past edits over longer horizons are proposed as the natural next step toward RHI.
---
## 6 Conclusion
**Covers:** Section 6 – Conclusion

The authors restate the central question as whether harness-improvement ability compounds when agents evolve their own creators, and answer no under strict RHI because surpassing the initial creator does not lead to sustained cross-generational gains:

> "evolved creators can surpass the initial one, but their gains are not sustained across generations, a distinction that first-versus-last comparisons cannot capture."

Practically, this means generation count cannot be used as a reliable scaling axis, and because the best stopping point varies by task, the stopping decision matters as much as enabling creator evolution.

The causal hypothesis offered is narrowly scoped to edit attribution horizon:

> "even effective creators attribute edits only within individual rounds and miss side effects that accumulate across them."

The proposed remedy is therefore to give creators mechanisms to evaluate past edits over longer horizons.
