> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benchmark Instances and Question Types
**In one sentence:** WildGraphBench illustrates its three question types with Donald Trump Wikipedia examples and positions itself against prior RAG/GraphRAG methods and benchmarks before detailing its three-phase construction from 12 Wikipedia topics into 1,197 questions.
## Key points
- Figure 2 grounds three instance types in Donald Trump examples: birth-order single-fact (fourth child, ref [1]), Wharton B.S. in economics multi-reference single statement ([12][13]), and Family-section summary over multi-statements/references ([638]–[641]).
- Related work defines flat RAG as retriever (e.g., BM25) plus LLM reader that reduces hallucination versus direct generation, citing Lewis et al. 2021, Robertson and Zaragoza 2009, Chen et al. 2017, and Shuster et al. 2021.
- GraphRAG is surveyed as graph-over-chunks retrieval via graph operations: Microsoft GraphRAG community-detection hierarchies, LightRAG dual-level entity–relation graph with vector retrieval, Fast-GraphRAG lightweight indexing, HippoRAG2 PPR memory retrieval, and LinearRAG linear-complexity propagation ranking.
- Prior benchmarks (HotpotQA, 2WikiMultiHopQA, MultiHop-RAG, UltraDomain, GraphRAG-Bench, Xiang et al. 2025) leave a gap for a benchmark stressing long-context, noise robustness, and multi-document aggregation in wild unstructured web settings.
- Construction has three phases after data collection: Phase 1 citation-aware extraction into a Wikipedia gold corpus, Phase 2 single-fact / multi-fact / summary question design, Phase 3 statement-grounded accuracy and statement-level precision/recall/F1 (Figures 2–3).
- Data collection starts from 12 high-level Wikipedia topics, selects large-reference articles, fetches pages via jina.ai with archived-page fallback, and keeps raw text including boilerplate and noise to simulate wild retrieval.
- Gold units are triples T = (statement, ref_urls, ref_count) at leaf-section granularity after regex leaf-section splitting, LLM rewriting (footnote removal, coreference fixing), URL parsing, and dropping cited sentences with any missing referenced page.
- The dataset totals 1,197 questions — 667 single-fact, 191 multi-fact, 339 summary — with ref_count = 1 mapping to single-fact and leaf sections to summary questions, and single-fact prompts requiring multi-constraint, non-copied questions aligned to one gold statement.
---
## Figure 2 — Example instances (Donald Trump)
**Covers:** Figure 2 caption and three illustrated Q/A pairs

| Type | Grounding | Question (verbatim) | Answer (verbatim) |
|---|---|---|---|
| Single-fact: One Statement, One Reference | "Donald John Trump was born on June 14, 1946, at Jamaica Hospital in the New York City borough of Queens, the fourth child of Fred Trump and Mary Anne MacLeod Trump.[1]" | "Q: What is Trump's birth order in his family?" | "A: Trump is the fourth child in their family" |
| Multi-fact: One Statement, Multi References | "His junior year, he transferred to the Wharton School of the University of Pennsylvania ... and graduating in May 1968 with a Bachelor of Science in economics.[12][13]" | "Q: What degree did Trump obtain in college?" | "A: He graduate with a Bachelor of Science in economics." |
| Summary: Multi Statements, Multi References | "Family: In 1977, Trump married Ivana Zelníčková.[638] They had three children ... following his affair with model and actress Marla Maples.[639] ... Tiffany (b. 1993), whom Maples raised in California.[640] In 2005, he married Slovenian model Melania Knauss.[641] ..." | "Q: Can you tell me about Trump's family?" | "A: In 1977, Trump married Ivana Zelníčková. They had three children ... following his affair with model and actress Marla Maples. ..." |

> "Figure 2: Example instances in WildGraphBench: (1) single-fact questions grounded by a single gold statement and one reference, (2) multi-fact questions requiring evidence aggregation across multiple statements/references, and (3) section-level summary questions evaluated at the statement level."

## Related Work
**Covers:** §2 Retrieval-Augmented Generation; GraphRAG; Benchmarks for RAG and GraphRAG

- Retrieval-Augmented Generation: "answers a query by retrieving related text from an external corpus, then generating based on that text (Lewis et al., 2021)" with "a retriever (e.g., BM25) plus an LLM reader (Robertson and Zaragoza, 2009; Chen et al., 2017)"; "retrieval can reduce hallucination compared to direct generation, especially when evidence is needed (Shuster et al., 2021)."
- GraphRAG: "builds a graph over chunks or documents and retrieves evidence through graph operations, aiming to capture complex dependencies that flat retrieval might miss."
  - "Microsoft GraphRAG (Edge et al., 2025) introduces a modular pipeline that uses community detection algorithms to generate hierarchical summaries, supporting both local entity queries and global thematic answering."
  - "LightRAG (Guo et al., 2025) constructes a dual-level entity–relation graph and couples it with vector retrieval, allowing for multi-stage evidence expansion across low-level entities and high-level concepts."
  - "Fast-GraphRAG (CircleMind-AI, 2024) adopts a lightweight design with optimized indexing strategies to significantly reduce the computational overhead of graph maintenance."
  - "HippoRAG2 (Gutiérrez et al., 2025) draws inspiration from the human brain, introducing an external knowledge graph and a memory-style retrieval mechanism powered by Personalized PageRank (PPR) to filter noise and discover multi-hop paths."
  - "LinearRAG (Zhuang et al., 2025) targets large-scale scalability by utilizing a linear-complexity propagation ranking method, overcoming the bottleneck of traditional graph algorithms."
  - "These methods collectively demonstrate that structured graph traversal can significantly enhance evidence aggregation compared to flat baselines."
- Benchmarks: "HotpotQA (Yang et al., 2018), 2WikiMultiHopQA (Ho et al., 2020), and MultiHop-RAG (Tang and Yang, 2024) focus on multi-hop question answering. UltraDomain (Qian et al., 2025) evaluates retrieval and generation over longer domain corpora. GraphRAG-Bench (Xiao et al., 2025) provides corpora and protocols tailored to graph-based retrieval. Additionally, Xiang et al. (Xiang et al., 2025) systematically analyze the scenarios where graph structures provide a clear benefit over flat retrieval."
- Gap claim (verbatim): "Despite these advances, there remains a gap for a benchmark that simultaneously stresses long-context processing, noise robustness, and multi-document aggregation in a wild, unstructured web setting."

## WildGraphBench framework overview
**Covers:** §3 intro and Figure 3

> "In this section, we describe how WildGraphBench is constructed. As shown in Figure 3, the framework has three phases. First, we collect reference pages and extract citation-linked statements from Wikipedia leaf sections, producing the Wikipedia gold corpus. Based on the extracted corpus, we then build three types of questions: single-fact, multi-fact, and section-level summary. Finally, we introduce a statement-grounded evaluation method."

> "Figure 3: Three-phase workflow of WildGraphBench after data collection. Phase 1: citation-aware statement extraction, producing the Wikipedia gold corpus. Phase 2: design single-fact, multi-fact, and section-level summary questions. Phase 3: evaluate with statement-grounded accuracy and statement-level precision/recall/F1."

Phase flow as labeled in figure: Wiki Source → Statement Extraction → Factual Statement Corpus Construction (`{"Statment":.., "Ref_URL":.., "Ref_count":..}`) → Statement[1] (Ref count = 1 → Single-fact) / Statement[1][2] (Ref count > 1 → Multi-fact) / Section with Statement[1], Statement[2], Statement[3][4] (→ Summary) → LLM Answer vs statement comparison (Single-fact / Multi-fact: Statement Comparison; Summary: Statement Extraction → LLM Statements Precision, Pred/Gold Recall, Wiki Statements).

## Data Collection (§3.1)
**Covers:** §3.1

- Starts "from 12 high-level Wikipedia topics" with footnote: "Source: Wikipedia:Contents. It lists 13 top-level topics: Culture, Geography, Health, History, Human activities, Mathematics, Nature, People, Philosophy, Religion, Society, Technology, and Reference. We drop Reference. It mainly describes how to write and cite Wikipedia pages, rather than a content domain."
- Within each topic selects "articles with a large number of references, as these articles tend to have dense and diverse citation structures."
- Collects "all reference URLs and fetch[es] the original web pages using jina.ai" (footnote: "https://jina.ai").
- "Crucially, if the original page fails but an archive exists, we use the archived page to ensure data completeness."
- "We keep the raw page text, including boilerplate and noise, to simulate the wild retrieval environment."

## Statement Extraction (§3.2)
**Covers:** §3.2

- Uses "citation-linked Wikipedia statements as the ground-truth factual units for evaluation."
- Splits "each Wikipedia article into leaf sections using a simple regex parser over Wiki markup" with "a section path (e.g., Donald Trump > Political Career > Impeachments)."
- In each leaf section, identifies "sentences containing citation markers."
- "For each sentence, an LLM rewrites it into a clean factual statement by removing footnote markers and fixing local coreference issues."
- "We also parse the Wiki markup to retrieve the exact reference URLs."

## Wikipedia Gold Corpus Construction (§3.3)
**Covers:** §3.3, Equation (1)

- "We align the references by matching Wikipedia reference URLs to the crawled pages. If a cited sentence is missing any referenced page, we drop it to ensure quality."
- Corpus "organized at the granularity of leaf sections, where each section stores a list of triples:" `T = (statement, ref_urls, ref_count) (1)` "where statement is the normalized factual statement, ref_urls is the set of reference URLs associated with the original cited sentence, and ref_count is the number of references."
- "This corpus serves as the authoritative source of gold statements for evaluation."

## Question Design start and statistics (§3.4, Table 1)
**Covers:** §3.4 through single-fact prompt; Table 1

| Question Type | Count |
|---|---|
| Single-Fact | 667 |
| Multi-Fact | 191 |
| Summary | 339 |
| Total | 1,197 |

> "Table 1: Statistics of Question Types in WildGraphBench. The dataset consists of 1,197 questions distributed across three distinct categories."

- "We design three types of questions on top of the Wikipedia gold corpus. The reference count ref_count attached to each Wikipedia triple determines whether it is used for a single-fact or multi-fact question, while leaf sections themselves serve as the basis for summary questions (Table 1)."
- Single-fact rule: "If a triple has ref_count = 1, we use it to generate a single-fact question."
- Single-fact inputs and prompt: "Given the article title, the section path, the original source sentence, and the cleaned statement, we prompt an LLM to write a question whose answer is exactly that statement (up to minor paraphrasing)."
- Prompt constraints: "specifically encourages the model to include multiple constraints (e.g., entity, time, and location) and discourages copying long spans from the statement, ensuring that the question is non-trivial but still tightly aligned with the gold statement and its supporting evidence."

**Covers:** Figure 2 through §3.4 (Table 1 and single-fact generation); multi-fact/summary generation and §3.5 evaluation are in chunk 03.
