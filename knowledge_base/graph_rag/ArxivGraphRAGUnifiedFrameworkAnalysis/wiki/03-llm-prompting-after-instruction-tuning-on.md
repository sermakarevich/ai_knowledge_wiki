[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# LLM Prompting After Instruction Tuning
**In one sentence:** After instruction tuning on large human-interaction corpora plus trillions of bytes of pre-training, LLMs follow prompts for diverse tasks, but hallucinate, so vanilla RAG adds top-k chunk retrieval plus grounded generation while graph-based RAG adds graph structures with three stages unified under a four-stage framework (Algorithm 1).
## Key points
- After instruction tuning on a large corpus of human interaction scenarios, an LLM follows human instructions via a prompt encapsulating a comprehensive task description to generate the corresponding output.
- Pre-training on trillions of bytes of data lets the LLM generalize to diverse tasks by simply adjusting the prompt.
- During prompt-based task completion LLMs generate erroneous or meaningless responses, i.e., the hallucination problem, which RAG mitigates using knowledge within the external corpus.
- Vanilla RAG has two major steps: (1) retrieval — given user question Q, use the index to retrieve the most relevant (i.e., top-k) chunks to Q after splitting the large corpus into smaller chunks; (2) generation — guide the LLM with retrieved chunks plus Q as a prompt.
- Unlike vanilla RAG, graph-based RAG employs graph structures built from the external corpus to enhance contextual understanding and generate more informed and accurate responses.
- Graph-based RAG has three major stages: (1) graph building — for each of d chunks from corpus D an LLM extracts nodes and edges combined into graph G; (2) retrieval — given Q, use the index to retrieve the most relevant information (e.g., nodes or subgraphs) from G; (3) generation — incorporate retrieved information plus Q into the prompt.
- The unified framework (Algorithm 1) has four stages (lines 2–5): (1) build graph G for input chunks C; (2) construct index from G; (3) configure retriever operators; (4) for input Q, retrieve relevant information from G using selected operators and feed it with Q into the LLM — with methods differing across all four stages and query first converted into a retrieval primitive.
---
## LLM Prompting
**Covers:** chunk opening through "simply adjusting the prompt"

> "After instruction tuning on large corpus of human interaction scenarios, LLM is capable of following human instructions to complete different tasks [14, 67]. Specifically, given the task input, we construct a prompt that encapsulates a comprehensive task description."

> "Note that pre-training on trillions of bytes of data enables LLM to generalize to diverse tasks by simply adjusting the prompt [67]."

## Retrieval Augmented Generation
**Covers:** "Retrieval Augmented Generation. During completing tasks" through "alongside Q as a prompt"

> "During completing tasks with prompting, LLMs often generate erroneous or meaningless responses, i.e., the hallucination problem [32]. To mitigate the problem, retrieval augmented generation (RAG) is utilized as an advanced LLM prompting technique by using the knowledge within the external corpus, typically including two major steps [22]: (1) retrieval: given a user question Q, using the index to retrieve the most relevant (i.e., top-k) chunks to Q, where the large corpus is first split into smaller chunks, and (2) generation: guiding LLM to generate answers with the retrieved chunks along with Q as a prompt."

## Graph-based RAG (Section 2.2)
**Covers:** Section 2.2 through "along with Q"

> "Unlike vanilla RAG, graph-based RAG methods employ graph structures built from external corpus to enhance contextual understanding in LLMs and generate more informed and accurate responses [70]. Typically, graph-based RAG methods are composed of three major stages: (1) graph building: given a large corpus D with d chunks, for each chunk, an LLM extracts nodes and edges, which are then combined to construct a graph G; (2) retrieval: given a user question Q, using the index to retrieve the most relevant information (e.g., nodes or subgraphs) from G, and (3) generation: guiding LLM to generate answers by incorporating the retrieved information into the prompt along with Q."

## Unified framework — Algorithm 1 (as interleaved in chunk)
**Covers:** Algorithm 1 caption, inputs/outputs, lines 1–6, and surrounding four-stage description

Algorithm 1: A unified framework for graph-based RAG — input: Corpus D, user question Q, and parameters P; output: The answers for user question Q:

| Line | Step |
|---|---|
| 1 | C ← split D into multiple chunks; |
| 2 | G ← GraphBuilding(C); // (1) Graph building. |
| 3 | I ← IndexConstruction(G, C); // (2) Index construction. |
| 4 | O ← OperatorConfiguration(P); // (3) Operator configuration. |
| 5 | R ← Retrieval&generation(G, I, O, Q, C); // (4) Retrieve relevant information and generate response. |
| 6 | return R; |

> "the following four stages (lines 2-5): (1) Build the graph G for input chunks C (Section 4); (2) Construct the index based on the graph G from the previous stage (Section 5); (3) Configure the retriever operators for subsequent retrieving stages (Section 6), and (4) For the input user question Q, retrieve relevant information from G using the selected operators and feed them along with the question Q into the LLM to generate the answer."

> "We note that graph-based RAG methods differ across the four stages. Specifically, as shown in Table 1, different methods construct distinct types of graphs in Stage ❶, build different indices in Stage ❷, and retrieve information at varying levels of granularity. Consequently, they employ different operators for retrieval, leading to variations in both Stage ❸ and Stage ❹. Note that the query is first converted into a retrieval primitive, which serves as the basis for retrieval in each method (see Section 6.3)."
**Covers:** LLM prompting background after instruction tuning (Section 2.1–2.2 plus Algorithm 1 four-stage overview as present in chunk 03).
