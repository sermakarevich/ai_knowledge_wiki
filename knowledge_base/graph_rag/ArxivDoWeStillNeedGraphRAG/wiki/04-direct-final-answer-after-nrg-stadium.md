[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Direct Final Answer After NRG Stadium
**In one sentence:** RAGSearch unifies training-free agentic search — reasoning-driven on-demand retrieval (Search-o1) and orchestrated multi-agent workflows (GraphSearch) — over interchangeable dense-RAG or GraphRAG backends, with RL-based training proposed to overcome the fixed prompt-driven control of training-free agents.
## Key points
- Figure 2 defines RAGSearch as an LLM agent interacting with interchangeable retrieval backends (dense RAG or GraphRAG) through a unified interface, benchmarking both training-free and RL-based agentic search under standardized protocols.
- Contemporary training-free agentic search falls into two paradigms: (i) reasoning-driven on-demand search where the model triggers retrieval adaptively based on uncertainty or information needs (e.g., Search-o1), and (ii) orchestrated multi-agent workflows with modular roles for decomposition, verification, and iterative retrieval (e.g., GraphSearch).
- Reasoning-driven on-demand search augments the basic ReAct-style loop with Reason-in-Documents components, following the loop `Query → Think → Search → Knowledge Refinement → Answer` with iteration.
- Knowledge Refinement compresses each retrieval result into a concise summary capturing the most salient evidence for the current reasoning goal (following Search-o1 [21]) to support long-horizon reasoning without exceeding context limits.
- Orchestrated multi-agent workflows follow `Query → Decomposition → Search → Verification → Answer` with iteration, decomposing the original question via `{q1, q2, ..., qi} = Decomposition(q)` (Eq. 3), where each sub-query resolves a single entity, relation, or contextual dependency.
- Each sub-query qi and its retrieved documents I_qi are processed by a Logic Drafting module to construct a reasoning chain L that resolves the original problem, enabling fine-grained evidence access and reducing reasoning complexity.
- Evidence Verification evaluates whether accumulated evidence in L is sufficient and logically consistent via factual grounding, coherence, and potential contradictions, expanding sub-queries and re-retrieving when evidence is missing or inconsistent.
- The chunk's Remark states Search-o1 and GraphSearch are different instantiations of the same training-free agentic framework differing primarily in retrieval environment (unstructured text chunks vs. structured graph-based evidence) with unchanged agentic control, while RL-based training is motivated because training-free control is entirely prompt-driven, fixed at inference time, and cannot adapt retrieval strategies to task distributions.
---
## Figure 2: RAGSearch overview
**Covers:** Figure 2 + Sections 4.2.1–4.3

> "Figure 2: Overview of the RAGSearch benchmark. RAGSearch models agentic search as an LLM agent interacting with interchangeable retrieval backends (dense RAG or GraphRAG) through a unified interface, and benchmarks both training-free agentic search and RL-based agentic search under standardized protocols."

## Reasoning-driven On-demand Search (4.2.1)
**Covers:** Section 4.2.1

> "Concretely, contemporary training-free agentic search systems often fall into two representative paradigms: (i) reasoning-driven on-demand search, where the model triggers retrieval adaptively based on uncertainty or information needs (e.g., Search-o1), and (ii) orchestrated multi-agent workflows, where modular roles are explicitly coordinated via prompting and routing to perform decomposition, verification, and iterative retrieval (e.g., GraphSearch)."

Loop:

```text
Query → Think → Search → Knowledge Refinement → Answer
        |                {z                 }
                                      Iterative
```

> "Knowledge Refinement. To support long-horizon reasoning without exceeding context limits, training-free agents typically summarize retrieved observations before incorporating them into the agent state. Following the design of Search-o1 [21], each retrieval result is compressed into a concise summary that captures the most salient evidence relevant to the current reasoning goal."

## Orchestrated Multi-agent Workflows (4.2.2)
**Covers:** Section 4.2.2

Loop:

```text
Query → Decomposition → Search → Verification → Answer
        |                {z                 }
                                      Iterative
```

- Query Decomposition: `{q1, q2, ..., qi} = Decomposition(q)` (Eq. 3), where each sub-query qi focuses on resolving a single entity, relation, or contextual dependency.
- Logic Drafting: each sub-query qi and its associated retrieved documents I_qi are processed to construct a reasoning chain L that resolves the original problem; mechanism inspired by GraphSearch [34].
- Evidence Verification: evaluates whether accumulated evidence in L is sufficient and logically consistent to support a final answer by considering factual grounding, coherence, and potential contradictions; when missing or inconsistent, expands sub-queries and iteratively retrieves additional context.

> "Remark. Under this formulation, Search-o1 and GraphSearch can be viewed as different instantiations of the same training-free agentic framework, differing primarily in the retrieval environment they interact with. Dense RAG environments return unstructured text chunks, while GraphRAG environments return structured graph-based evidence. Crucially, the agentic control remains unchanged. RAGSearch adopts this unified view to benchmark training-free agentic search pipelines over both dense RAG and multiple GraphRAG infrastructures under identical inference protocols."

## RL-Based Agentic Search Training (4.3)
**Covers:** Section 4.3

> "While training-free agentic pipelines provide a strong and flexible baseline, their control logic is entirely prompt-driven and fixed at inference time. As a result, such agents rely heavily on the intrinsic reasoning capability of the underlying LLM backbone and cannot adapt their retrieval strategies to specific task distributions or reasoning patterns. This limitation motivates learning the agent's [control policy]."

**Covers:** Figure 2 and Sections 4.2.1 (Reasoning-driven On-demand Search), 4.2.2 (Orchestrated Multi-agent Workflows), 4.3 (RL-Based Agentic Search Training); plan.md labels this chunk "QA example trace ending in a direct final answer."
