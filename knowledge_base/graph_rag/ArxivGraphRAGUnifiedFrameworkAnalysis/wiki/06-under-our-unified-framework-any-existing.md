> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Existing Methods Under the Unified Framework
**In one sentence:** Under the unified framework any existing graph-based RAG method is implemented as a retrieval configuration `P` that selects atomic operators from a shared pool and fixes their execution order, followed by question conversion to a retrieval primitive `D` and either Direct or Map-Reduce answer generation, evaluated in a testbed of 12 methods and 11 datasets.
## Key points
- Any existing graph-based RAG method is configured by a control parameter `P` that determines (1) which atomic operators are used and (2) their execution order in the retrieval pipeline, as shown in Figure 2❸.
- Table 3 maps existing methods to operator assemblies; the chunk's example is LLightRAG with `P = ⟨VDB, Onehop, Occurrence⟩`: VDB retrieves relevant nodes, Onehop retrieves relevant relationships, and Occurrence obtains relevant chunks.
- Modular decomposition gives both deeper understanding of how approaches work and flexibility to combine operators into new methods, including creating new operators such as a community-type VDB that uses vector search on semantic similarity between question and communities.
- The chunk credits this modularity for a new state-of-the-art RAG method in Exp.5 (Section 7.3) built by creating two new operators and combining them with existing operators.
- In Section 6.3, question conversion transfers user question `Q` into retrieval primitive `D` (atomic retrieval unit such as entities or keywords plus the embedding vector of `Q`); DALK, HippoRAG, and ToG extract entities, KGP uses the original question, three LightRAG versions extract keywords, and remaining methods use the embedding vector of `Q`.
- Retrieved information selected via `D` plus operators is combined with `Q` into the final LLM prompt under two paradigms: ❶ Directly generating the answer with the LLM, and ❷ Map-Reduce as in GGraphRAG, which generates partial answers plus confidence scores per retrieved community, ranks the (answer, score) pairs, and appends the top ones to the final prompt.
- Section 7/7.1 introduces the first open-source testbed that (1) collects and re-implements 12 representative methods in the unified framework, (2) supports fine-grained comparison over retrieval building blocks with up to 100+ variants, and (3) evaluates over 11 datasets with various metrics; benchmark datasets split into Specific (Simple: Quality, PopQA, HotpotQA; Complex: MultihopQA, MusiqueQA, ALCE) and Abstract conceptual questions.
---
## Operator pool and method parameter P
Under the chunk's wording, "any existing graph-based RAG method can be implemented by leveraging the operator pool along with specific method parameter P" where "P acts as a control module that configures the retrieval pipeline."
- Two functions of `P`: "(1) which atomic operators should be used in the method; and (2) the execution order of these operators within the retrieval process."
- Verbatim: "Essentially, the parameter P represents the retrieval configuration to distinguish the retrieval stage for each specific graph-based RAG method."
- Table 3 (cited, not reproduced in chunk text) presents "how the existing graph-based RAG methods utilize our provided operators to assemble their retrieval stages."
- Worked mapping:

| Method | P (operator sequence) | Meaning in chunk |
|---|---|---|
| LLightRAG | ⟨VDB, Onehop, Occurrence⟩ | VDB retrieves relevant nodes, then Onehop retrieves relevant relationships, then Occurrence obtains relevant chunks |

- Claimed benefit, verbatim in sense: "Due to this independent and modular decomposition of all graph-based RAG methods, we not only gain a deeper understanding of how these approaches work but also gain the flexibility to combine these operators to create new methods."
- New-operator example: "we can create a new operator VDB within the community type, which allows us to retrieve the most relevant communities by using vector search to compare the semantic similarity between the question and the communities."
- Forward pointer: "In our later experimental results (see Exp.5 in Section 7.3), thanks to our modular design, we can design a new state-of-the-art RAG method by first creating two new operators and combining them with the existing operators."

## Retrieval and generation (Sec. 6.3)
In the Retrieval & generation stage, methods "first go through a Question conversion stage (see the second subfigure on the right side of Figure 2), which aims to transfer the user input question 𝑄 into the retrieval primitive D, where D denotes the atomic retrieval unit, such as entities or keywords in 𝑄, and the embedding vector of 𝑄."
- Conversion routing given in chunk:

| Retrieval primitive D | Methods |
|---|---|
| Extract entities from question | DALK, HippoRAG, ToG |
| Directly use original question | KGP |
| Extract keywords | Three versions of LightRAG |
| Embedding vector of 𝑄 | Remaining methods |

- After conversion: "Based on the retrieval primitive D and the selected operators, the most relevant information to 𝑄 is retrieved and combined with 𝑄 to form the final prompt for LLM response generation."
- Two answer-generation paradigms: "❶ Directly and ❷ Map-Reduce. The former directly utilizes the LLM to generate the answer."
- Map-Reduce detail: "The Map-Reduce strategy in GGraphRAG prompts the LLM to generate partial answers and confidence scores from each retrieved community. These (answer, score) pairs are ranked, and the top ones are appended to form the final prompt for answer generation. An example is shown in [74]."

## Experiments setup preview (Sec. 7–7.1)
- Transition sentence: "We now present the experimental results. Section 7.1 discusses the setup. We discuss the results for specific QA and abstract QA tasks in Sections 7.2 and 7.3, respectively."
- Testbed claims: "the first open-source testbed for graph-based RAG methods, which (1) collects and re-implements 12 representative methods within a unified framework (as depicted in Section 3). (2) supports a fine-grained comparison over the building blocks of the retrieval stage with up to 100+ variants, and (3) provides a comprehensive evaluation over 11 datasets with various metrics in different scenarios."
- Datasets: "We employ 11 widely used real-world datasets [16, 25, 26, 33]" spanning "various corpus domains and cover diverse task types."
- Specific questions: "detail-oriented questions referencing specific entities (e.g., 'Who won the 2024 U.S. presidential election?')", divided into "Simple (answerable from one or two chunks without reasoning): Quality [68], PopQA [60], HotpotQA [94]" and "Complex (requiring multi-hop reasoning and synthesis): MultihopQA [82], MusiqueQA [84], ALCE [21])."
- Abstract questions: "not centered on specific factual queries" but "abstract, conceptual inquiries that encompass broader topics, summaries, or overarching themes", e.g. "'How does artificial intelligence influence modern education?'", requiring "a high-level understanding."

## Table 5 fragment present in chunk extraction
The chunk tail contains a Table 5 caption and partial rows: "Comparison of methods on different datasets, where Purple denotes the best result, and Orange denotes the best result excluding the best one; For the three largest datasets, we replace the clustering method in RAPTOR from Gaussian Mixture to K-means, as the former fails to finish within two days; The results of this version (i.e., K-means) are marked with †."
- Columns shown: MultihopQA (Accuracy, Recall), Quality (Accuracy), PopQA (Accuracy, Recall), MusiqueQA (Accuracy, Recall), HotpotQA (Accuracy, Recall), ALCE (STRREC, STREM, STRHIT).
- Example rows as extracted (verbatim numbers, incomplete table): ZeroShot MultihopQA 49.022/34.256, Quality 37.058, PopQA 28.592/8.263; VanillaRAG MultihopQA 50.626/36.918; RAPTOR MultihopQA 56.064/44.832, Quality 56.997, PopQA 62.545/27.304. Full row set is in the chunk body lines 58–73 and is an extraction artifact bleeding into this chunk.

**Covers:** Unified-framework mapping (Figure 2❸, Table 3, P = ⟨VDB, Onehop, Occurrence⟩) through Sec. 6.3 Retrieval & generation and Sec. 7–7.1 setup (12 methods, 100+ variants, 11 datasets; Specific vs Abstract), plus Table 5 fragment lines 54–73.
