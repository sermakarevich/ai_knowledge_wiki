# Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory

**Paper:** [Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory](https://arxiv.org/abs/2504.19413) — Chhikara, Khant, Aryan, Singh, Yadav (Mem0), arXiv, 28 Apr 2025

## Human Readable TL;DR

AI chatbots forget what you told them once a conversation gets long or ends. This paper describes Mem0, a system that reads each conversation, writes down the important facts, and keeps that list up to date as things change. A second version, Mem0g, stores the same facts as a web of connected people, places and events. On a standard test of long conversations, both versions answered more questions correctly than other memory tools, and they were far faster and cheaper than feeding the whole conversation to the model each time. Feeding everything in still gave slightly better answers, but it was about ten times slower.

## TL;DR

Mem0 is an incremental memory pipeline: an LLM extracts candidate facts from each new message pair (using a conversation summary plus the last 10 messages), then compares each fact with the 10 most similar stored memories and picks ADD, UPDATE, DELETE or NOOP through a tool call. Mem0g stores memories as a Neo4j entity-relationship graph with timestamped, invalidated-not-deleted edges. On LOCOMO (GPT-4o-mini), Mem0 is best on single-hop (J 67.13) and multi-hop (J 51.15), Mem0g is best on temporal (J 58.13), and Zep narrowly wins open-domain (J 76.60). Overall J is 66.88 (Mem0) and 68.44 (Mem0g), versus about 61 for the best RAG and 72.90 for full context. Mem0 cuts total p95 latency from 17.1s to 1.44s (92%) and uses about 7k memory tokens per conversation against Zep's 600k+.

---

## Problem & Motivation

Language models only see what fits in their context window. Once a conversation spans many sessions, agents forget user preferences, repeat questions and contradict earlier facts. The paper's example is a vegetarian, dairy-free user who is later offered chicken. Larger windows (128K to 10M tokens) only postpone the problem: history eventually outgrows any limit, real conversations jump between topics so key facts get buried in irrelevant text, and models use distant tokens poorly. This matters most in healthcare, education and enterprise support, where continuity and trust are essential.

The authors argue that a memory layer should store important information selectively, consolidate related concepts, and retrieve the right details on demand. It also has to be cheap and fast enough for production, since passing a full history on every call raises both cost and latency. The goal is agents that keep a consistent persona and build on earlier exchanges.

## Main Original Ideas

1. **Mem0 two-phase extract-and-update pipeline.** For each new message pair, the extraction phase builds a prompt from a conversation summary, the last m=10 messages and the new pair, and an LLM returns candidate facts. An asynchronous module refreshes the summary in the background so extraction adds no delay. The update phase retrieves the top s=10 similar memories for each candidate by embedding search and lets the LLM choose one of four operations through a tool call, with no separate classifier: ADD when nothing equivalent exists, UPDATE when the fact adds information, DELETE when it contradicts a stored memory, NOOP otherwise. Algorithm 1 only replaces a memory when the new fact carries more information.

2. **Mem0g graph memory.** Memories become a directed labeled graph whose nodes are typed entities with an embedding and creation timestamp, and whose edges are relationship triplets such as lives_in or prefers. A two-stage LLM pipeline extracts entities and then relationships. New nodes are merged with existing ones above a similarity threshold. A conflict detector and LLM resolver mark outdated relationships invalid instead of deleting them, which preserves history for temporal reasoning. It runs on Neo4j with GPT-4o-mini function calling.

3. **Dual retrieval over the graph.** Entity-centric retrieval finds the query's entities, matches graph nodes and expands their incoming and outgoing relations into a subgraph. Semantic-triplet retrieval embeds the whole query and ranks all triplets by similarity above a threshold. Together they handle both targeted entity questions and broader conceptual ones.

4. **Evaluation with deployment metrics.** Beyond F1 and BLEU-1, which reward word overlap even for wrong facts, the paper uses an LLM-as-a-Judge score (J) averaged over 10 runs. It also reports retrieved-token counts, search latency and total latency at p50 and p95, so accuracy is judged alongside cost. The judge prompt is deliberately lenient about answer length and date format.

## Key Findings

On LOCOMO (10 conversations of about 26k tokens each, four question types, adversarial questions excluded), Mem0 leads single-hop (F1 38.72, J 67.13) and multi-hop (F1 28.64, J 51.15). Mem0g leads temporal questions (J 58.13 versus 55.51 for Mem0), which the authors take as evidence that explicit relational structure helps with chronology. Zep narrowly wins open-domain (J 76.60 versus 75.71 for Mem0g and 72.93 for Mem0). The graph adds nothing on single-hop and multi-hop questions, which the authors attribute to possible redundancy in graph structures. OpenAI's memory scores below 22 J on temporal questions because most of its generated memories lack timestamps. Relative gains over the best method per type are 5% (single-hop), 11% (temporal) and 7% (multi-hop).

Across all question types, Mem0 reaches an overall J of 66.88 and Mem0g 68.44. The best RAG setup (k=2, 256-token chunks) reaches 60.97, about 10% and 12% lower in relative terms. Full context scores highest at 72.90 but takes a median of 9.87s and a p95 of 17.12s. Mem0 has the lowest search latency of any method (p50 0.148s, p95 0.200s) and a total p95 of 1.44s, a 92% reduction. Mem0g has a total p95 of 2.59s, an 85% reduction. LangMem searches take a median of about 18s, which the authors call impractical for interactive use.

For storage, Mem0 needs about 7k tokens per conversation and Mem0g about 14k, compared with 26k for the raw conversation and over 600k for Zep, whose graph keeps a full summary at every node plus facts on edges. Zep's retrieval also often failed right after memories were added and improved only hours later, because of asynchronous background processing. Mem0 graph construction finishes in under a minute. Caveats: the OpenAI baseline was given all its memories, and its pre-extraction cost is not counted. The results come from one benchmark and one model, GPT-4o-mini, and the "exponential" growth claim for full-context cost is asserted from the table rather than measured directly.

## Suggestions & Future Directions

The authors plan to reduce the latency overhead of graph operations in Mem0g, and to explore hierarchical memory designs that mix efficient dense memory with relational structure. They also propose more sophisticated consolidation mechanisms inspired by human cognition. A further direction is extending memory beyond conversation to procedural reasoning and multimodal interactions. In practice, they suggest choosing the dense Mem0 for quick, simple lookups with minimal tokens, and Mem0g where tasks need event sequencing and rich relational context.

## Authors & Institutions

Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh and Deshraj Yadav, from Mem0 (contact research@mem0.ai). The paper is arXiv:2504.19413v1 [cs.CL], dated 28 April 2025, and the authors host code and further material at https://mem0.ai/research.
