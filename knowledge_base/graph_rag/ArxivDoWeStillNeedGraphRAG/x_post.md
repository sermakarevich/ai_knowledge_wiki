> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems — X post

## Post

Interesting read on RAG vs GraphRAG from Fan et al. at NYU Shanghai, saying multi-step search narrows the gap but graphs win multi-hop.

+27 pts multi-hop vs +0.5 simple QA (Wikipedia).

My take: route by complexity. When do you still pay for a graph?
https://arxiv.org/abs/2604.09666

## Long version

Interesting read on RAG vs GraphRAG from Fan et al. at NYU Shanghai, saying multi-step search narrows the gap but graphs win multi-hop.

They test plain RAG lookup and 5 graph stores behind the same 4 agents, on 3 simple and 3 multi-hop question sets.

Graphs gain +27.2 pts on multi-hop but only +0.5 on simple QA. Entity-graph HippoRAG2 leads multi-hop; plain RAG still wins simple NQ under RL. Heavy GraphRAG costs $13.19/1M tokens with 22k-token contexts.

My take: route by complexity, don't graph everything. Caveat: Wikipedia QA and Qwen models only, so treat gaps as directional. Where does a graph still earn its keep for you?
https://arxiv.org/abs/2604.09666

## Reply

Fan et al., NYU Shanghai, 2026 (arXiv:2604.09666).

## Media

Table 1 — Contain-EM for dense RAG vs 5 GraphRAG backends across single-shot, training-free and RL search.

## Why this angle

Core idea: agentic search redistributes structure from offline graph builds to online interaction but does not replace graphs for multi-hop — carried by "multi-step search narrows the gap but graphs win multi-hop". Chose the +27.2/+0.5 split over HippoRAG2, RL and cost details because one comparison lets a stranger grasp both the finding and the routing take. Kept the Wikipedia-only caveat since all gaps come from Wikipedia QA on Qwen models.
