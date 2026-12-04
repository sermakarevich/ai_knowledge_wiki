> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Methodology and Experimental Setup: Domain Extension, Corpus Statistics, and Evaluation Metrics
**In one sentence:** The chunk describes using a medical dataset for the initial GraphRAG-Bench with extension recipes for law and finance, shows via Tables 12–14 that GraphRAG-Bench has denser and more connected graphs and more balanced question coverage than prior benchmarks, and defines retrieval (Context Relevance, Evidence Recall) and generation (lexical overlap, accuracy, faithfulness, coverage) metrics.
## Key points
- The initial GraphRAG-Bench uses a medical dataset to represent domain knowledge, and its data-construction method is claimed to extend to law and finance.
- For the legal domain the chunk suggests corpus selection from EU Case Law (29.8K EU court decisions, mainly CJEU, in EUR-Lex), UK Case Law (47K decisions from BAILII), and US Case Law (4.6M opinions from CourtListener/Free Law Project).
- For legal data mining it recommends integrating ontology (entities, actions, relationships, conditions for law applicability) with logic chains capturing legal reasoning and multi-hop relations between laws.
- For finance it recommends S&P 500 companies over 2015–2024, collecting annual, quarterly, and unscheduled-event reports from EDGAR, with ontology mapping of business structures and financial metrics plus extra processing for numerical data.
- Table 13 shows prior benchmarks have fragmented graphs (e.g., UltraDomain: 170.6 entities/73.2 relations per 1k tokens but avg degree only 0.86, ~40% non-isolated, avg component size 2.71, only 9% degree > 3), while GraphRAG-Bench (novel: degree 2.27, 0.66 non-isolated, size 3.99; medical: degree 1.05, 0.48 non-isolated, size 3.15) is more connected.
- Question statistics show imbalance in prior work (UltraDomain 97% Contextual Summarize; HotpotQA 78.2% Fact Retrieval; MultiHop-RAG lacks Fact Retrieval), which GraphRAG-Bench addresses with balanced four core categories plus a novel Creative Generation category.
- Evaluation defines Context Relevance (mean R(c,Q,E) over retrieved contexts C) and Evidence Recall (fraction of reference claims R supported by C), plus generation metrics: ROUGE-L lexical overlap, Answer Accuracy (semantic + factual), Faithfulness, and Evidence Coverage.
---
## Domain extension from medical to legal and financial
**Covers:** extension passage ("In this paper, we used a medical dataset…")

> "In this paper, we used a medical dataset to represent domain knowledge in the initial version of GraphRAG-Bench. The method we constructed the data can be used to extend the benchmark into other fields, such as law and finance."

| Domain | Corpus selection | Data mining method |
|---|---|---|
| Legal | a) EU Case Law: 29.8K EU court decisions, mainly CJEU, in EUR-Lex; b) UK Case Law: 47K UK decisions from BAILII; c) US Case Law: 4.6M US decisions (opinions) from CourtListener (Free Law Project) | Ontology + logic chains: ontology defines entities, actions, relationships, conditions for law applicability; logic chains capture legal reasoning and multi-hop relations between laws |
| Financial | S&P 500 publicly traded companies, 2015–2024; annual, quarterly, and unscheduled-event reports from EDGAR | Ontology mapping company information (business structures, financial metrics) to unified schema; numerical data may require further processing |

## Legal and financial corpora statistics (Table 12)
**Covers:** Table 12 with report counts and tokens

Table 12: Statistics of Legal and Financial Corpora.

| Source | Numbers | Tokens | Report Type | Numbers | Tokens |
|---|---|---|---|---|---|
| EU Case Law | 14.9K | 89.25M | Annual Report | 192 | 18.72M |
| UK Case Law | 11.7K | 92.10M | Quarterly Report | 588 | 22.93M |
| U.S. Case Law | 46.1K | 114.23M | Current Report | 1427 | 74.21M |
| Total | 72.7K | 295.58M | Total | 2207 | 115.86M |

> Left: (a) Statistics of Legal Corpora. Right: (b) Statistics of Financial Corpora.

## Corpus graph-structure comparison (Table 13, Section E)
**Covers:** Section E corpus-statistics analysis and Table 13

Table 13 reports per benchmark: average entities and relations per 1k tokens, proportion of non-isolated entities, average node degree, proportion with degree > 1/2/3, and geometric mean component size:

| Benchmark | Avg. Entities | Avg. Relations | Prop. Non-isolated | Avg. Degree | Degree > 1 | Degree > 2 | Degree > 3 | Avg. Component Size |
|---|---|---|---|---|---|---|---|---|
| UltraDomain | 170.6 | 73.2 | 0.40 | 0.86 | 0.27 | 0.15 | 0.09 | 2.71 |
| MultiHop-RAG | 10.1 | 3.82 | 0.41 | 0.76 | 0.26 | 0.14 | 0.09 | 2.70 |
| HotpotQA | 39.3 | 12.7 | 0.41 | 0.65 | 0.23 | 0.12 | 0.06 | 2.11 |
| MuSiQue | 21.5 | 6.5 | 0.39 | 0.60 | 0.23 | 0.10 | 0.06 | 2.33 |
| 2WikiMultihopQA | 41.9 | 13.4 | 0.40 | 0.64 | 0.23 | 0.11 | 0.07 | 2.09 |
| GraphRAG-Bench (novel) | 19.6 | 20.9 | 0.66 | 2.27 | 0.47 | 0.25 | 0.17 | 3.99 |
| GraphRAG-Bench (medical) | 11.8 | 6.2 | 0.48 | 1.05 | 0.36 | 0.20 | 0.12 | 3.15 |

Key claims verbatim in spirit:
- Benchmarks contain "a large number of redundant entities and relations" with low average degree (maximum only 0.86), "indicating a lack of effective connectivity among entities."
- Average component size remains small (e.g., 2.7 in UltraDomain and MultiHop-RAG), non-isolated proportion low (around 40%), "suggesting sparse and fragmented graph structures."
- Only a small fraction have degree > 3 (e.g., 9% in UltraDomain), "reflecting limited semantic aggregation" and "low overall information density."
- By contrast GraphRAG-Bench medical and novel subsets have higher degrees (1.05 and 2.27), larger non-isolated proportions (0.48 and 0.66), and larger component sizes (3.15 and 3.99), "indicating more coherent and connected graph structures."

Table 14 (as described in chunk): comparison of GraphRAG-Bench vs others on #Questions, High Info Density, Question Diversity, Reference Answers:

| Dataset | #Questions | High Info Density | Question Diversity | Reference Answers |
|---|---|---|---|---|
| UltraDomain | 2500 | × | × | × |
| Multihop-RAG | 2556 | × | × | ✓ |
| HotpotQA | 7405 | × | × | ✓ |
| GraphRAG-Bench | 4076 | ✓ | ✓ | ✓ |

## Question distribution (Figure 9)
**Covers:** questions-statistics passage and Figure 9

- UltraDomain focuses mostly on Contextual Summarize questions (97%), HotpotQA mainly Fact Retrieval (78.2%), lacking deeper logical reasoning.
- MultiHop-RAG balances Complex Reasoning and Contextual Summarize better but entirely lacks basic Fact Retrieval, making coverage incomplete.
- GraphRAG-Bench introduces a taxonomy with balanced distribution across four core categories plus a novel Creative Generation category, "filling a critical gap in assessing generative creativity."

## Evaluation metrics (Section F)
**Covers:** Section F — Retrieval Performance and Generation Accuracy

Retrieval — "an effective system should both guarantee the completeness of retrieved information and reduce irrelevant content":
- CONTEXT RELEVANCE: mean over retrieved contexts of R(c, Q, E), where C = retrieved contexts, Q = question, E = evidence set; higher = more focused/pertinent.
- EVIDENCE RECALL: fraction of reference claims R supported by retrieved context C via operator S(·) and indicator 1(·); higher = more comprehensive collection.

Generation — four key metrics:
1) LEXICAL OVERLAP via longest common subsequence; 2) ANSWER ACCURACY (semantic similarity + factual consistency); 3) FAITHFULNESS (long-form knowledge points faithful to context); 4) EVIDENCE COVERAGE (answer covers all relevant knowledge).
- ROUGE-L "quantifies text similarity through n-gram overlap between generated and reference answers" (Lin, 2004).
- ANSWER ACCURACY: 1) Semantic alignment via embedding similarity; 2) Factual precision via statement-level verification.

**Covers:** Appendix extension text + Tables 12–14 + Sections E–F (retrieval/generation metrics), ICLR 2026 pp. 23–24
