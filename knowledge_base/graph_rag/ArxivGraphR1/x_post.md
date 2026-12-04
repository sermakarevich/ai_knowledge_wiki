> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning — X post

## Post

Interesting read on GraphRAG from Luo et al., RAG researchers, suggesting small models win by re-asking a graph.
Re-asks x2; paid only for valid trace + answer. Train asking, not graphs - Qwen 7B 57.3 vs 32.1 StandardRAG F1. Thin tests. What breaks live?
https://arxiv.org/abs/2507.21892

## Long version

Interesting read on GraphRAG from Luo et al., RAG researchers suggesting small models win by re-asking a graph. Re-asks x2; paid only for valid trace + answer. Train asking, not graphs: Qwen 7B gets 57.3 vs 32.1 StandardRAG F1. Promising, on thin tests. The gap is the story here. F1 is token overlap with the right answer: prompt-only graphs lose to plain chunks, while cutting RL drops the same 3B setup from ~57 to ~11. So the loop does the work: think, query grouped facts, repeat ~2.5 turns in ~1.3K tokens. Caveats: 128 tests per set, judged by GPT-4o-mini from the family that built the graph, and "$0" generation means self-hosted GPUs. Still, the gate ports anywhere: no credit without a checkable trace. Would you trial that reward first?
https://arxiv.org/abs/2507.21892

## Reply

Luo et al., arXiv 2026 (Graph-R1).

## Media

Figure 5 ablation table plus step-wise F1 panels of Graph-R1 vs StandardRAG, HyperGraphRAG and Search-R1.

## Why this angle

The paper's core idea is that a small agent taught by RL to re-query a hypergraph beats single-shot graph retrieval, carried by the post's line "Train asking, not graphs".
Chose the 57.3-vs-32.1 StandardRAG pair plus the w/o-RL collapse (~57 to ~11) because together they show graphs alone trail plain chunks while RL unlocks them; kept the thin-tests caveat since 128 items per set and same-family judging temper the headline.
Left cost and O.O.D. numbers for the long version so the short post stays one idea plus one number pair.
