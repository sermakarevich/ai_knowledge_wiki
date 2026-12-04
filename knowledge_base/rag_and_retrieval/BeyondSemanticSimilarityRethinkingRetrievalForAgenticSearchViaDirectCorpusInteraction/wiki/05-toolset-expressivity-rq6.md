> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# RQ6: How Much Does Tool-Set Expressivity Matter for DCI-Agent-Lite
**In one sentence:** DCI-Agent-Lite's gains come mostly from direct corpus interaction itself — a constrained "read + grep" interface already beats the retrieval-agent baseline by 16 points — while adding bash commands yields a further 12-point gain at substantially higher tool usage, latency, and compute cost.
## Key points
- RQ6 asks whether observed gains come from DCI itself or from access to highly expressive tools such as an unrestricted shell.
- With only "read + grep" (file inspection plus exact or pattern-based search), the agent achieves 61% accuracy on BrowseComp-Plus.
- The constrained "read + grep" result (61%) outperforms the retrieval-agent baseline using Qwen3-Embedding-8B (45%) by 16 points.
- Under the constrained interface, the agent maintains nearly identical tool-call intensity to the baseline comparison.
- Enabling the bash command set adds a further 12-point gain over the constrained setup.
- The bash gain comes at the cost of substantially higher tool usage, latency, and compute.
- Overall, a small set of bash commands is sufficient to unlock most of the improvement, with additional expressivity yielding incremental gains at reduced efficiency.
---
## Ablation: constrained interface vs. bash (Table 5)
**Covers:** RQ6 tool-set expressivity ablation on BrowseComp-Plus

| Condition | Accuracy (BrowseComp-Plus) | Cost / intensity |
| --- | --- | --- |
| Retrieval-agent baseline (Qwen3-Embedding-8B) | 45% | reference tool-call intensity |
| DCI-Agent-Lite, "read + grep" only | 61% | nearly identical tool-call intensity |
| DCI-Agent-Lite + bash command set | +12 points over constrained | substantially higher tool usage, latency, and compute |

Verbatim from the chunk:

> "RQ6: How much does tool-set expressivity matter for DCI-Agent-Lite? This question examines whether the observed gains come from DCI itself or from access to highly expressive tools such as an unrestricted shell."

> "First, the benefit already appears under a highly constrained interface: with only "read + grep", restricting the agent to file inspection and exact or pattern-based search, the agent achieves 61% accuracy on BrowseComp-Plus, outperforming the retrieval-agent baseline using Qwen3-Embedding-8B (45%) by 16 points, while maintaining nearly identical tool-call intensity."

> "Second, enabling the bash command set adds a further 12-point gain, but at the cost of substantially higher tool usage, latency, and compute."

> "Overall, these results indicate that a small set of bash commands is sufficient to unlock most of the improvement, whereas additional expressivity yields incremental gains with reduced efficiency."

A detailed breakdown of DCI-Agent-Lite's bash command usage is provided in §B.1 (referenced by the chunk; contents not in this chunk).

## Conclusion (as present in this chunk)
**Covers:** Section 5 Conclusion, formalization and takeaway statements

- The paper formalizes direct corpus interaction (DCI) as an alternative retrieval paradigm for agentic search, in which an agent searches and verifies against the raw corpus using general-purpose terminal tools rather than a conventional retriever.
- Across ranking-oriented IR, multi-hop QA, and end-to-end agentic search benchmarks, DCI already serves as a competitive approach without any offline index.
- Controlled ablations and trajectory-level analyses indicate its advantage stems from retrieval-interface resolution: DCI often succeeds not by recovering more of the gold chain, but by converting surfaced evidence into higher-value local inspection, verification, and compositional search steps.
- The authors hope the results encourage future work to evaluate not only retrieval models, but also the corpus interfaces available to capable agents.
