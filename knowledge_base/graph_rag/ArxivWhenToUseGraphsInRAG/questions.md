---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: When to use Graphs in RAG: A Comprehensive Analysis for Graph Retrieval-Augmented Generation

### Q1. What central question does the paper ask, and what performance paradox motivates it?

> [!tip]- Answer
> > The paper asks whether GraphRAG is really effective and in which scenarios graph structures provide measurable benefits over vanilla RAG. It cites prior work where GraphRAG scores 13.4% lower on Natural Questions and 16.6% lower on time-sensitive queries, yet gains 4.5% reasoning depth on HotpotQA multi-hop at 2.3x higher latency. It proposes GraphRAG-Bench with tasks of increasing difficulty and pipeline-wide evaluation to resolve when graphs help. See [[wiki/01-introduction-and-paper-framing|Introduction and Paper Framing]].

### Q2. How do the naive RAG and GraphRAG pipelines differ in Figure 1?

> [!tip]- Answer
> > Naive RAG chunks text, retrieves only top-K passages by direct semantic similarity with no graph construction, and depends heavily on the LLM's own reasoning at lower preprocessing and token cost. GraphRAG indexes both graph and content, traverses the graph to link many related passages into interconnected subgraphs, and generates along explicit reasoning paths for multi-hop chains, thematic evolution, and indirect dependencies at higher cost with prompt inflation. See [[wiki/02-naive-rag-and-implicit-knowledge|Naive RAG and Implicit Knowledge Retrieval]].

### Q3. What are the four levels of the GraphRAG-Bench task taxonomy, and why do existing corpora fail to test them?

> [!tip]- Answer
> > Level 1 Fact Retrieval tests isolated facts with minimal reasoning, Level 2 Complex Reasoning chains knowledge points across documents, Level 3 Contextual Summarize synthesizes fragments into a coherent structured answer, and Level 4 Creative Generation infers beyond retrieved content in novel scenarios. Existing corpora are too sparse, averaging only 170.6/73.2 entities/relations for UltraDomain, 10.1/3.82 for MultiHop-RAG, and 39.3/12.7 for HotpotQA, far below the threshold for multi-hop reasoning without explicit hierarchies. See [[wiki/03-task-taxonomy-and-examples|Task Taxonomy and Examples]].

### Q4. What crossover result does Table 3 report with GPT-4o-mini across task difficulty?

> [!tip]- Answer
> > On Novel fact-retrieval ACC, RAG with rerank scores 60.92 versus HippoRAG2 at 60.14, supporting Obs.1 that basic RAG matches or beats GraphRAG on simple retrieval because graph processing adds redundant noise. On harder tasks GraphRAG leads clearly, such as HippoRAG2 at 53.38 versus RAG at 42.93 on Novel complex reasoning, and MS-GraphRAG at 64.40 on Novel summarization. Creative generation shows a precision-coverage trade-off, with HippoRAG at 71.53 faithfulness but lower coverage than RAG. See [[wiki/04-generation-evaluation-results|Table 3: Results of Generate Evaluation]].

### Q5. How do GraphRAG variants differ in index-graph density and prompt token cost?

> [!tip]- Answer
> > HippoRAG2 builds far denser graphs than peers, with 2,310 edges over 523 nodes on Novel and 3,979 over 598 on Medical per 10k tokens, plus the highest average degree and clustering coefficient, which the paper links to higher recall. Token cost varies enormously: MS-GraphRAG global costs 331,375 Novel and 332,881 Medical tokens and LightRAG about 100k, versus vanilla RAG at 879 and 954 and HippoRAG2 at only 1,008 and 1,020. Prompt length grows with task complexity, with MS-GraphRAG global expanding from 7,800 to 40,000 tokens and degrading relevance through redundancy. See [[wiki/05-graphrag-variants-comparison|GraphRAG Variants Comparison]].

### Q6. What does the references slice spanning Hong et al. through Zhou et al. contain?

> [!tip]- Answer
> > It is a bibliography slice from pages 12-14 listing cited RAG, GraphRAG, and adjacent works, from Hong et al. on benchmarking LLMs via random variables through Hu et al. on GRAG and CG-RAG, Lewis et al. on RAG, Peng et al. and other GraphRAG surveys, and Think-on-Graph and RAPTOR lines. It ends with the appendix contents listing Section 1 through Section 3.3 Evaluation Metrics. It contains no experimental claims, metrics, or findings beyond citation metadata. See [[wiki/06-references-and-related-work-slice|References and Related-Work Slice]].

### Q7. What does the Section 4/4.1 chunk actually contain, and how is question complexity quantified in Table 8?

> [!tip]- Answer
> > Despite its generation-accuracy label, the chunk contains no accuracy scores or model comparisons, only the Section 4-5 and Appendix A-L table of contents plus FAQs A.1-A.7. Table 8 quantifies complexity as Knowledge Breadth, the count of triples required, and Reasoning Depth, the number of inference hops between triples. For example, Novel Creative Generation needs 7.11 breadth and 7.81 depth versus only 1.40 and 1.69 for Novel Fact Retrieval. See [[wiki/07-experiments-generation-accuracy|Experiments — Generation Accuracy]].

### Q8. What three design recommendations does the conclusion give for future GraphRAG work?

> [!tip]- Answer
> > Future systems should prioritize precise retrieval that maximizes key facts while minimizing redundancy, build quality tightly connected graphs rather than merely large ones since more relationships do not equal better performance, and actively manage context growth with search boundaries to prevent explosion from entities, relations, and snippets. The benchmark supporting this uses NCCN guidelines plus Gutenberg novels and GPT-4.1 logic mining of vertical hierarchies and horizontal dependencies. Table 9 backs the guidance with full GPT-4o-mini results across both datasets. See [[wiki/08-contributions-and-conclusion|Contributions and Conclusion]].

### Q9. How are GraphRAG-Bench questions built and validated, and what retrieval trade-off do the recall/relevance scores reveal?

> [!tip]- Answer
> > Evidence is isolated into dense localized subgraphs and multi-hop chains scored by entity density, path length, and inferential distance, then questions are aligned so retrieval targets isolated subgraphs while reasoning and summarization traverse chains. Validation discards any question whose evidence triples cannot be inferred from the corpus, requires answers inferable from evidence, and refines overly direct questions with GPT-4.1 plus human checking. Retrieval shows breadth versus relevance tension: MS-GraphRAG global reaches 89.69 recall on Novel summarization but only 15.35 relevance, while HippoRAG2 balances 79.25 relevance on Novel fact retrieval. See [[wiki/09-task-categories-fact-reasoning-summarization|Task Categories]].

### Q10. How does the paper propose extending GraphRAG-Bench beyond medicine, and how do its graphs compare to prior benchmarks?

> [!tip]- Answer
> > The medical construction recipe is claimed to extend to law via EU, UK, and US case-law corpora with legal ontologies and logic chains, and to finance via S&P 500 EDGAR reports from 2015-2024 with business-structure ontologies and numerical processing. Table 13 shows prior graphs are fragmented, with UltraDomain at only 0.86 average degree, 40% non-isolated, and 2.71 component size, while GraphRAG-Bench Novel reaches 2.27 degree, 0.66 non-isolated, and 3.99 size. Evaluation then separates retrieval into Context Relevance and Evidence Recall and generation into lexical overlap, accuracy, faithfulness, and coverage. See [[wiki/10-methodology-and-experimental-setup|Methodology and Experimental Setup]].

### Q11. How are answer correctness, faithfulness, and coverage defined, and what do the scaling experiments show?

> [!tip]- Answer
> > Answer correctness is AC = 0.75 factual F1 plus 0.25 semantic cosine similarity, faithfulness is the share of answer claims supported by retrieved context, and coverage is the share of reference evidences appearing in the answer. Indexing one 56k-token book ranges from KGP at 32.01s and 89,215 tokens to LightRAG at 710.32s and MS-GraphRAG at 654,673 tokens. Larger LLMs help GraphRAG more than RAG, with HippoRAG2 rising 57.08 to 63.91 from 3B to 14B and a 7B minimum threshold, while larger corpora leave HippoRAG2 near 60% as RAG complex reasoning falls 58.64% to 43.20%. See [[wiki/11-back-matter-and-venue-note|Back Matter and Additional Experiments]].

### Q12. What implementation choices are held constant across systems in Table 18, and how do the GraphRAG variants differ?

> [!tip]- Answer
> > All RAG and GraphRAG systems share bge-large-en-v1.5 embeddings and 0.7 generation temperature, while each GraphRAG keeps its native indexing, retrieval, and generation defaults for fair native comparison. They differ in knowledge type and granularity, such as plain-text chunks for RAG, textual knowledge graphs for MS-GraphRAG and LightRAG, phrase-plus-passage nodes for HippoRAG2, and trees for RAPTOR. Concrete configs include RAG top-k 5 with chunk size 256 and reranker, MS-GraphRAG chunk 1000 with community reports, and LightRAG hybrid queries with top-k 30. See [[wiki/12-implementation-details-appendix|Implementation Details Appendix]].

### Q13. What three structural limitations of naive RAG motivate GraphRAG, and what scope limits does the paper state?

> [!tip]- Answer
> > Naive RAG chunks sources into vectors, retrieves by keyword or vector similarity, and injects chunks into the prompt, but it retrieves only anchor-entity chunks so cross-chunk relations stay disconnected, discards hierarchical dependencies between terms and concepts, and floods fixed context windows with redundant content. Modern extensions like layered retrieval and subquery decomposition cannot restore the missing explicit links. The paper states GraphRAG-Bench is unimodal text-only excluding visual, tabular, and temporal data, and that LLMs were used only as writing assistants with authors retaining final decisions. See [[wiki/13-naive-rag-baselines-and-foundations|Naive RAG Baselines and Foundations]].

### Q14. For a product combining simple fact lookup over frequently updated documents with a small LLM and tight latency budget, which approach would you recommend and why?

> [!tip]- Answer
> > I would recommend vanilla RAG with reranking over GraphRAG for this profile because the paper shows basic RAG matches or beats GraphRAG on simple fact retrieval while GraphRAG adds graph-build cost, prompt inflation, and latency that hurt time-sensitive queries. GraphRAG's density and traversal advantages only pay off on complex reasoning, summarization, and creative synthesis with sufficient model size and stable corpora. Choosing the simpler system therefore maximizes accuracy per cost under these constraints. See [[wiki/08-contributions-and-conclusion|Contributions and Conclusion]].
