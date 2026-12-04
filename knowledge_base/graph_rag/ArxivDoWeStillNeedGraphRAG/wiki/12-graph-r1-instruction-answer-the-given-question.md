[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Graph-R1 Instruction — Answer the given question
**In one sentence:** Figure 14 gives the Graph-R1 system instruction: reason first inside `<think>`, query the knowledge base with `<query>` as many times as needed, then output the final answer inside `<answer>`.
## Key points
- The instruction headline is "Answer the given question" using the provided knowledge base.
- The agent may query knowledge as many times as it wants rather than being limited to a single retrieval.
- Reasoning must come first and must be enclosed inside `<think>...</think>` before any query.
- A knowledge query is issued by placing a query statement between `<query>...</query>` after the `<think>` block.
- When the final answer is ready, it must be output inside `<answer>...</answer>`.
- The query-turn format is a `<think>` block followed by a `<query>` block.
- The answer-turn format is a `<think>` block followed by an `<answer>` block.
- The question slot is templated as `Question: {question}` at the end of the instruction.
---
## Instruction text (Figure 14)
**Covers:** Appendix prompt: Graph-R1 instruction for answering questions (Figure 14)

> Graph-R1 Instruction
> Answer the given question.
> You can query from knowledge base provided to you to answer the question.
> You can query knowledge as many times as you want. You must first conduct reasoning inside <think>...</think>.
> If you need to query knowledge, you can set a query statement between <query>...</query> to query from knowledge base after <think>...</think>.
> When you have the final answer, you can output the answer inside <answer>...</answer>.
> Output format for query:
> <think>
> ...
> </think>
> <query>
> ...
> </query>
> Output format for answer:
> <think>
> ...
> </think>
> <answer>
> ...
> </answer>
> Question: {question}

Figure caption in source: "Figure 14: Graph-R1 Instruction"
