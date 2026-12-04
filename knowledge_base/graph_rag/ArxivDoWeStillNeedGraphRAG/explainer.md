> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems — In Plain Language

## What is this about?

This paper asks a simple question: if AI assistants can now search step by step, do we still need to build expensive knowledge graphs?

Regular RAG is like a librarian who finds a few book pages that look similar to your question and hands them to the AI.

GraphRAG is like the same librarian, but first they spent weeks drawing a giant map connecting every person, place, and event across all the books.

Agentic search is a newer idea: instead of fetching everything in one go, the AI thinks, searches, reads, then decides what to search next, repeating as needed.

The authors built a testbed called RAGSearch to compare both approaches fairly, using the same AI models, the same number of searches, and the same test questions.

They tested one plain dense RAG system against five GraphRAG systems, on six question-answering sets covering simple fact questions and hard multi-step questions.

They also tested four kinds of search agents: two that work out of the box from prompts, and two that were trained with reinforcement learning.

In short: can a clever searcher make up for not having a map, or is the map still worth building?

## Why does it matter?

Building graphs is costly and slow.

You have to run a powerful model over your whole document collection, extract entities and relationships, and keep that graph updated.

If a smart agent with plain search can get nearly the same answers, many teams could skip that cost entirely.

Older comparisons could not answer this because everyone used different models, different test samples, and different search budgets.

Some treated GraphRAG as one giant system instead of separating the map itself from the agent that uses it.

This benchmark matters because it isolates the real question: given the same agent and the same budget, does the explicit graph still help?

The answer affects how we build the next generation of assistants, search engines, and research tools.

It tells a small team when plain search plus a good agent is enough, and when investing in graphs pays off.

## How does it work?

Think of the setup as swapping two different libraries behind the same assistant.

Library A is dense RAG: all Wikipedia chunks are turned into vectors, and each search returns the chunks closest in meaning to the query.

Library B is GraphRAG: documents are first organized into trees, entity networks, or hypergraphs, so search can follow links and return connected evidence.

The assistant itself works in a loop: think inside `<think>`, ask a follow-up query inside `<search>` or `<query>`, read the returned evidence, and repeat until it can answer.

Two training-free agents were tested: Search-o1, which reasons step by step and compresses each result so it fits in context, and GraphSearch, which splits a hard question into small sub-questions, answers each, and checks whether the evidence is enough.

Two trained agents were also tested: Search-R1 and Graph-R1, which learn their search strategy with reinforcement learning called GRPO, rewarded for correct final answers and correct format.

All agents were limited to about five search rounds and the top five results per round, using Qwen 2.5 models from 3B to 32B sizes.

For single-shot search with no agent, plain RAG nearly tied GraphRAG on simple questions, but GraphRAG won by about 27 points on multi-hop questions.

With agents, plain RAG improved a lot, especially under GraphSearch decomposition and under reinforcement learning, narrowing but not closing the multi-hop gap.

Graph-based search, especially the entity-focused HippoRAG2, stayed the most accurate and most stable on hard questions, with higher hit rates and lower variance.

## Where can this be used?

For everyday fact questions — capitals, dates, definitions, trivia — plain RAG plus a good step-by-step agent is usually enough.

That covers help desks, general chatbots, and site search where speed and low setup cost matter more than deep reasoning.

For hard research questions that chain several facts — for example, connecting a person to a prize to a place across articles — an explicit graph still earns its keep.

That covers legal discovery, biomedical literature review, financial due diligence, and any multi-hop investigation over many documents.

Teams with tight budgets can start with dense search plus query decomposition and add graphs later only for the hard slice of traffic.

Teams that already paid to build a graph can reuse it as a plug-in backend for newer agents without rewriting the agent.

The training recipe also transfers: GRPO-trained search policies learned on HotpotQA and Natural Questions generalized to other sets.

## Conclusions & takeaways

Smart searching helps plain RAG a lot, but it does not fully replace graphs.

Well-designed agents cut the dense-versus-graph gap by roughly a third on multi-hop tasks, and reinforcement learning helps further, yet the best graph systems still lead.

Simple questions do not need a map; complex multi-hop questions still benefit strongly from one.

Bigger models shrink the gap because stronger reasoning can partly invent the missing connections, but the gap remains.

Graphs also bring steadiness: same number of searches, more of the right documents, less jitter across runs.

The paper's slogan is redistribution, not replacement: agents move some structure from offline map-building to online step-by-step searching.

Practical rule: use plain RAG plus a decomposing agent by default, and pay for GraphRAG when your workload is multi-hop, high-stakes, and its one-time build cost can be spread over many queries.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| RAG | AI looks up relevant text chunks before answering, so it grounds replies in real documents. |
| Dense RAG | Plain lookup by meaning similarity, with no map of how chunks relate to each other. |
| GraphRAG | Lookup over a prebuilt map of entities and links, so related facts come back together. |
| Agentic search | AI searches in rounds: think, query, read, repeat, instead of fetching once. |
| Training-free agent | Agent guided only by instructions and workflow, with no extra training. |
| RL-based agent | Agent whose search habits were tuned by trial-and-error rewards for right answers. |
| GRPO | Training method that compares groups of attempts and reinforces the better ones. |
| Multi-hop QA | Questions needing several linked facts, like following clues across pages. |
| Contain EM | Score for whether the correct answer text appears anywhere in the reply. |
| Query decomposition | Splitting one hard question into small sub-questions solved one by one. |
