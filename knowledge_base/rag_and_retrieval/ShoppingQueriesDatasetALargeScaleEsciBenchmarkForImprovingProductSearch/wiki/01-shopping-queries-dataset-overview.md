[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Shopping Queries Dataset: A Large-Scale ESCI Benchmark for Improving Product Search
**In one sentence:** The paper introduces the Shopping Queries Dataset — around 130 thousand unique multilingual (English, Japanese, Spanish) queries with 2.6 million manually labeled ESCI relevance judgements — as a KDD Cup'22 benchmark with three evaluation tasks (ranking, ESCI classification, substitute identification).
## Key points
- The dataset contains around 130 thousand unique queries and 2.6 million manually labeled (query, product) relevance judgements in English, Japanese, and Spanish.
- Each query provides a list of up to 40 results with ESCI judgements (Exact, Substitute, Complement, Irrelevant), plus product title, description, and bullet points from the public Amazon catalog.
- The large version totals 130,652 queries and 2,621,738 judgements (avg. depth 20.1); the small version for Task 1 totals 48,300 queries and 1,118,170 judgements (avg. depth 23.2).
- Relevance is split into four classes — Exact, Substitute, Complement, Irrelevant — because binary relevance harms shopping experience (e.g., an iPhone charger for query "iPhone" is neither simply relevant nor irrelevant).
- Three evaluation tasks are proposed: (i) ranking the results list, (ii) classifying product results into E/S/C/I categories, and (iii) identifying substitute products for a given query.
- Queries were deliberately sampled to be difficult/challenging (mistakes in production baselines; negation, attribute-parsing cases), not randomly sampled, since frequent queries are already near-perfect with standard search.
- Each query–result pair received a minimum of three human annotations, with majority vote selected as the gold label by an automatic aggregation mechanism.
---
## Abstract and motivation
**Covers:** Abstract, §1 Introduction (motivation)

Improving search-result relevance can significantly improve customer experience and engagement with search, but correctly classifying items for a shopping query remains challenging due to noisy result information, difficulty understanding query intent, and diversity of available items.

The authors state the high-accuracy requirement explicitly:

> "When developing machine learning models for online shopping applications, extremely high accuracy in ranking is needed. This is even more stringent requirement when deploying search in mobile and voice search applications, where even a small number of irrelevant items can significantly hurt the user experience."

The dataset is released publicly to foster research on search-result quality and semantic matching of queries and products, and is used in one of the KDD Cup'22 challenges. Baseline code is made available at https://github.com/amazon-research/esci-code, with the complete dataset to be released at that repository after the competition.

## ESCI relevance classes
**Covers:** §1 Introduction (four-class relevance definitions)

The paper rejects binary relevance and defines:

- **Exact (E):** the item is relevant for the query, and satisfies all the query specifications (e.g., a water bottle matching all attributes of a query "plastic water bottle 24oz", such as material and size)
- **Substitute (S):** the item is somewhat relevant, i.e., it fails to fulfill some aspects of the query but the item can be used as a functional substitute (e.g., fleece for a "sweater" query)
- **Complement (C):** the item does not fulfill the query, but could be used in combination with an exact item (e.g., track pants for "running shoes" query)
- **Irrelevant (I):** the item is irrelevant, or it fails to fulfill a central aspect of the query (e.g., socks for a "telescope" query, or a wheat flour bread for a "gluten-free bread" query)

Motivating example given verbatim:

> "For example, for the query 'iPhone', would an iPhone charger be relevant, irrelevant, or somewhere in between? In fact, many users issue the query 'iPhone' to find and purchase a charger for the iPhone. They simply expect the search engine to understand their need."

## Dataset scale, languages, and tasks
**Covers:** Abstract; §1 (dataset summary); Tables 1–3

The Shopping Queries Dataset is multilingual (English, Japanese, Spanish), provides up to 40 results per query with ESCI judgements, and proposes three tasks: 1) ranking the results list, 2) classifying query/product pairs into E, S, C, or I categories, and 3) identifying substitute products for a given query.

Table 1 — Small version (Task 1): unique queries, judgements, average depth:

| Language | Total queries / judgements / avg. depth | Train queries / judgements / avg. depth | Public Test queries / judgements / avg. depth |
|---|---|---|---|
| English (US) | 29,844 / 601,462 / 20.2 | 20,888 / 419,730 / 20.1 | 4,477 / 91,062 / 20.3 |
| Spanish (ES) | 8,049 / 218,826 / 27.2 | 5,632 / 152,917 / 27.2 | 1,208 / 32,905 / 27.2 |
| Japanese (JP) | 10,407 / 297,882 / 28.6 | 7,284 / 209,091 / 28.7 | 1,561 / 43,832 / 28.1 |
| Overall | 48,300 / 1,118,170 / 23.2 | 33,804 / 781,738 / 23.1 | 7,246 / 167,799 / 23.2 |

Table 2 — Large version (Tasks 2 and 3): unique queries, judgements, average depth:

| Language | Total queries / judgements / avg. depth | Train queries / judgements / avg. depth | Public Test queries / judgements / avg. depth |
|---|---|---|---|
| English (US) | 97,345 / 1,819,105 / 18.7 | 68,139 / 1,272,626 / 18.7 | 14,602 / 274,261 / 18.8 |
| Spanish (ES) | 15,180 / 356,578 / 23.5 | 10,624 / 249,721 / 23.5 | 2,277 / 53,494 / 23.5 |
| Japanese (JP) | 18,127 / 446,055 / 24.6 | 12,687 / 312,397 / 24.6 | 2,719 / 66,612 / 24.5 |
| Overall | 130,652 / 2,621,738 / 20.1 | 91,450 / 1,834,744 / 20.1 | 19,598 / 394,367 / 20.1 |

Table 3 — ESCI distribution (in %):

| Version | Total (E / S / C / I) | Train (E / S / C / I) | Public Test (E / S / C / I) |
|---|---|---|---|
| Small | 43.72 / 34.33 / 5.13 / 16.82 | 43.64 / 34.28 / 5.19 / 16.89 | 44.06 / 34.59 / 4.87 / 16.48 |
| Large | 65.20 / 21.91 / 2.89 / 10.00 | 65.21 / 21.89 / 2.91 / 10.00 | 65.16 / 22.02 / 2.84 / 9.99 |

## Why this collection matters for ML research
**Covers:** §1 (six characteristics)

The chunk lists six characteristics making the collection interesting for retrieval and classification research:

1. Derived from real customers searching for real products online.
2. Provides both breadth (large number of queries, in three languages) and depth (≈20 results per query), unlike other large document-retrieval collections which tend to provide either breadth or depth but not both (e.g., MSMarco, TREC-DL, NLQEC).
3. All results manually labeled with multi-valued relevance labels describing different relevance status in e-shopping context.
4. Queries not randomly sampled, but subsets sampled specifically to provide challenging problems (such as negation, attribute parsing, etc.).
5. Retrieval objects include categorical and textual metadata with multiple representation levels (short title to long product description).
6. Products are linked to the online Amazon catalog.

## Query selection process
**Covers:** §2–§2.1 Query Selection Process

The training data contains query–result pairs with annotated E/S/C/I labels in English, Japanese, and Spanish, intended as a standard benchmark for measuring and improving search quality.

Because most frequent shopping queries are easy with state-of-the-art search and yield near-perfect results, a randomly sampled set would be of little research interest, so the authors sampled "interesting" or "challenging" queries that produced more mistakes in several production baseline models. They note this approach is biased by the baseline-model selection but, in their experience, yields harder results for many models than model-specific sampling such as active learning or adversarial training approaches.

Reported sampling strategies:

- **Behavioral:** statistics to sample queries leading to results or purchases with non-representative click distributions.
- **Negations:** regular expressions to sample queries with negations (e.g., "energy bar without nuts").
- **Parse Pattern:** regular expressions on the parsed query to sample linguistically complex queries, such as quantities or a product type with an adjective (e.g., "gluten free english biscuits").
- **Price Pattern:** statistics to sample queries leading to results or purchases with non-representative price distributions.
- **Other:** random query sampling processes, removing those with perfect or near-perfect results.
- **NLQEC:** queries from the NLQEC dataset with 30 tokens or less.

## Annotation of relevance judgements (beginning)
**Covers:** §2.2 Annotation of Relevance Judgements (chunk cuts off mid-sentence)

Each query–result pair was manually annotated with E/S/C/I labels by humans trained on the task. A minimum of three annotations were collected per pair, and an automatic aggregation mechanism selected the majority vote as the gold label. The chunk ends mid-sentence at "Each language", so annotator-pool and per-language details are not in this chunk.
