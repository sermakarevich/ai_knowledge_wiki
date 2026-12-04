[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Self-RAG / Self-Reflective RAG and Agentic RAG
**In one sentence:** Self-RAG explicitly trains an LLM to decide when to retrieve, request more evidence mid-generation, and critique its own claims for factual support via control tokens, and agentic RAG reproduces the same retrieve-critique-expand feedback loop via prompting with retrieval as a callable tool — but both automate only inference-time control and leave retriever family, chunking policy, and reranker selection fixed, which RAGSmith proposes to solve with dataset-driven search over full pipelines.
## Key points
- Self-RAG is defined as "Self-Reflective Retrieval-Augmented Generation" that trains the LLM to (i) decide when retrieval is necessary, (ii) request additional evidence mid-generation, and (iii) critique its own output for factual support [75, 76].
- The mechanism is special control tokens — e.g., to trigger retrieval, to judge whether a passage is relevant, to assess whether a claim is supported — used both to ground answers and to provide inline "is this supported?" self-checks [75, 76].
- Empirically, the chunk claims Self-RAG improves factuality and citation accuracy over vanilla RAG baselines and even outperforms larger instruction-tuned models that lack retrieval [75, 76].
- Conceptually, Self-RAG blurs the retriever/generator boundary: retrieval is no longer a pre-processing step, but a tool the model can call and then audit.
- Agentic RAG in orchestration frameworks is structurally close to Self-RAG but implemented without specialized fine-tuning: the agent is prompted to reason step-by-step, retrieve when uncertain, iteratively reformulate queries, gather more evidence, and verify answers against retrieved context [64, 77].
- The shared key point is the feedback loop: retrieval quality is not treated as fixed, but is adaptively critiqued and expanded by the model itself [75, 77].
- Limitation stated in the chunk Summary: agentic/self-reflective approaches do not automatically choose the underlying retriever family, chunking policy, or reranker for each domain; those architectural decisions are still assumed fixed and correct.
- Positioning: the missing piece is a unified dataset-driven discovery framework that enumerates full pipelines across nine technique families, runs them on the target corpus, scores them with objective metrics (retrieval metrics, LLM-Judge, semantic score), and produces an explicit ranking per corpus.
---
## Self-RAG ("Self-Reflective Retrieval-Augmented Generation")
**Covers:** chunk § on Self-RAG, p. 16

Self-RAG "explicitly trains an LLM to (i) decide when retrieval is necessary, (ii) request additional evidence mid-generation, and (iii) critique its own output for factual support [75, 76]."

> "The model emits special control tokens (e.g., to trigger retrieval, to judge whether a passage is relevant, to assess whether a claim is supported) and uses those signals both to ground its answer and to provide inline "is this supported?" self-checks [75, 76]."

> "Empirically, Self-RAG improves factuality and citation accuracy over vanilla RAG baselines and even outperforms larger instruction-tuned models that lack retrieval [75, 76]."

> "Conceptually, Self-RAG blurs the boundary between "retriever" and "generator": retrieval is no longer a pre-processing step, but a tool the model can call and then audit."

## Agentic RAG in orchestration libraries
**Covers:** chunk § "Agentic RAG in orchestration libraries", p. 16

Modern orchestration frameworks expose similar behavior as "agentic RAG": "an agent (LLM) has retrieval as a callable tool and can iteratively reformulate queries, gather more evidence, and only then answer [64, 77]."

Key distinction from Self-RAG given in chunk:

> "This is structurally close to Self-RAG, but usually implemented without specialized fine-tuning: the agent is instructed (via prompting) to reason step-by-step, retrieve when uncertain, and verify answers against retrieved context [77]."

> "The key point is the feedback loop: retrieval quality is not treated as fixed, but is adaptively critiqued and expanded by the model itself [75, 77]."

## Summary — inference-time control vs. fixed architecture
**Covers:** chunk § "Summary", p. 16

> "Agentic/self-reflective approaches automate inference-time control: they let the model itself decide how aggressively to retrieve, how to refine queries, and whether its own claims are grounded [64, 75, 77]. They do not, however, automatically choose the underlying retriever family, chunking policy, or reranker for each domain; those architectural decisions are still assumed to be fixed and correct."

## Positioning our framework — what is still missing
**Covers:** chunk §2.7 "Positioning Our Framework" through §3–3.2.2 fragment, pp. 16–17

The chunk states the fundamental limitation as:

> "Automated/agentic work addresses only pieces of the search problem. AutoRAG-style methods explore module choices or let the model iteratively steer retrieval [63, 64]. DSPy-style optimizers tune prompts and module wiring to maximize a metric [66, 68]. Self-RAG and agentic RAG teach models to critique retrieval at inference time and request better evidence [75, 77]. RAGAS and RAGXplain move toward automated evaluation and actionable debugging of RAG systems [70, 73]."

What is still missing, quoted verbatim:

> "What is still missing is a unified, dataset-driven discovery framework that: (i) systematically enumerates and instantiates entire RAG pipelines—including Pre-Embedding, Query Expansion, Retrieval, Reranking, Passage Filtering, Passage Augmentation, Passage Compression, Prompt Making and Post-Generation; (ii) runs these candidate pipelines on a target corpus in that corpus's domain and language; (iii) scores them with objective metrics (retrieval metrics, LLM-Judge, semantic score); and (iv) produces an explicit ranking of which pipeline works best for that corpus."

Framework role claimed:

> "Our framework is built exactly for that role. Unlike generic orchestration libraries, it treats RAG pipeline design itself as an empirical search problem over a multi-stage space (nine different technique families), and then reports which combinations dominate on that dataset."

> "This explicit, data-grounded model selection across different domains is, to our knowledge, not provided by existing libraries or self-tuning approaches [63, 73, 75]."

The chunk also reiterates the fragmentation diagnosis:

> "Critically, none of these threads provides an end-to-end, domain-aware search procedure that, given a specific corpus, empirically discovers the optimal RAG configuration."

And the Method scope fragment present in this chunk: formalization as selecting one technique (or none) from each of nine RAG technique families to maximize an overall evaluation objective, with the search space as "a product of discrete sets with conditional dependencies across families"; pipeline factored into nine families starting with Pre-Embedding (e.g., Contextual Chunk Headers [83], Parent Document Retriever [84], Hypothetical Prompt Embedding [85]) and Query Expansion (e.g., Multi-Query Retrieval [86]).

**Covers:** chunk 06-self-rag-self-reflective-rag-self-rag-self-refle (§ Self-RAG / § Agentic RAG / § Summary / §2.7 Positioning Our Framework + §3–3.2.2 lead-in, pp. 16–17)
