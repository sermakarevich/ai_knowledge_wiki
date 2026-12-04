> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Routing Accuracy Results
**In one sentence:** Gavel triggers the correct skill in more than 90% of live tasks, beats frontier models and retrieve-and-rerank pipelines, scales with backbone capability, and outperforms baselines by up to 21.9 points with only two trained linear projections.
## Key points
- Gavel "triggers the correct skill in more than 90% of the tasks" in a live harness, and "in another 5% the router holds its fire and loads nothing."
- In the live harness Gavel with Qwen3-32B loads the correct skill more often than frontier models of up to 1.6T parameters, and ahead of "every frontier model in Codex."
- Retrieve-and-rerank pipelines "load a skill on every trajectory whether one is needed or not," unlike Gavel which can load nothing.
- Across three public benchmarks and SkillTraj the native read-out "outperforms progressive disclosure and retrieve-and-rerank pipelines by up to 21.9 points."
- On SRA-Bench both the glance stage and the full Gavel form climb as the backbone grows in size and steps up in generation (Figure 6).
- On a 0.6B backbone Gavel "already beats the 32B under progressive disclosure," even though the 0.6B model "nearly always fails at picking from a metadata menu."
- On Qwen3.8-27B, picking from the metadata menu "still trails Gavel on the same backbone by 12.2 points."
---
## Live-harness routing accuracy
**Covers:** live harness result; Appendix I and J pointers

> "triggers the correct skill in more than 90% of the tasks, drawing on ability it already carried (in another 5% the router holds its fire and loads nothing)."

- Beats "every frontier model in Codex".
- Beats "the retrieve-and-rerank pipelines, which load a skill on every trajectory whether one is needed or not."
- "Appendix I walks through transcripts in which Gavel invokes a skill mid-rollout, and Appendix J compares its cost with progressive disclosure over a whole session."
- Conclusion restatement: "in a live harness it has Qwen3-32B load the correct skill more often than frontier models of up to 1.6T parameters."

## Scaling with backbone capability
**Covers:** Section 4.5; Figure 6 on SRA-Bench

> "Much of the appeal of progressive disclosure is that its judgment of skill selection improves for free as the agent LLM does. Gavel in fact shares this advantage, as Figure 6 shows."

> "On SRA-Bench both the glance stage and the full form climb as the backbone grows in size and steps up in generation."

| Condition | Result stated in chunk |
|---|---|
| Backbone 0.6B, metadata-menu picking | "nearly always fails at picking from a metadata menu" |
| Backbone 0.6B Gavel vs 32B progressive disclosure | "Gavel already beats the 32B under progressive disclosure" |
| Progressive-disclosure baseline setup | "same backbone pick from a menu of twenty candidates retrieved by Qwen3-Emb-8B (adjudicated recall ≈ .93)" |
| Qwen3.8-27B agentic ability | "whose agentic ability draws level with far larger frontier models on many benchmarks (Qwen Team, 2026)" |
| Qwen3.8-27B metadata menu vs Gavel, same backbone | "picking from the metadata menu still trails Gavel on the same backbone by 12.2 points" |

Figure caption (verbatim): "Figure 6 | Routing accuracy on SRA-Bench as the backbone grows more capable, across Qwen3 sizes (solid lines), across generations at a fixed 32B (hol-low markers), and onto Qwen3.8-27B (stars)."

Figure legend entries visible in chunk: Hit@1 y-axis (0.1–0.9); x-axis "backbone parameters" (0.6B, 1.7B, 4B, 8B, 32B); series "Prog. disclosure", "Glance alone", "GAVEL", "Qwen2.5-32B", "Qwen1.5-32B", "Qwen3.8-27B".

## Conclusion
**Covers:** Section 5 Conclusion

> "We presented Gavel, a router that returns skill selection to the agent LLM without placing anything in its context."

> "The glance scores the full library from a mid-layer read-out of the frozen backbone, the verdict re-scores the shortlist from the model's own generative and discriminative predictions, and two linear projections are all that is trained."

> "Across three public benchmarks and SkillTraj this native read-out outperforms progressive disclosure and retrieve-and-rerank pipelines by up to 21.9 points, and in a live harness it has Qwen3-32B load the correct skill more often than frontier models of up to 1.6T parameters."

> "The frozen backbone already carries the capability that skill selection requires, and a learned read-out is enough to put it to work."

> "Whether the same read-out also routes tools, memories, or MCP servers from an agent's own forward passes is a question we leave open."
