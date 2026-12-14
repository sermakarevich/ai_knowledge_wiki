[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Starmie Overview and Introduction
**In one sentence:** Starmie is an end-to-end unsupervised framework for dataset discovery from data lakes (with table union search as the main use case) that learns contextualized column embeddings from pre-trained language models via contrastive multi-column pre-training and scores table unionability by cosine similarity plus bipartite matching inside a filter-and-verification framework.
## Key points
- Starmie targets dataset discovery from data lakes with table union search as the main use case, using pre-trained language models such as BERT to obtain semantics-aware column representations.
- Column encoders are trained in a fully unsupervised / self-supervised manner with contrastive representation learning: two randomly selected columns serve as negative examples and novel data augmentation creates positive examples.
- The encoder is a multi-column table transformer that captures contextual semantic information depending not only on column values but also on their context within a table, without external knowledge or labels.
- Column unionability is the cosine similarity between column embedding vectors; table unionability is computed by a bipartite-matching-based aggregation over column-level scores.
- Query processing uses a filter-and-verification framework supporting different indexing and pruning choices, including LSH and HNSW (Hierarchical Navigable Small World) indices.
- Reported effectiveness is an improvement of 6.8 in MAP and recall over the best-known solutions, with a MAP of 99% stated in the contributions.
- Reported efficiency is a 3,000X query-processing gain over linear-scan baseline and a 400X gain over an LSH index, described as the state-of-the-art solution for data lake indexing.
- Beyond union search, the chunk claims case studies on joinable table search and column clustering as additional dataset-discovery applications.
---
## Abstract: Starmie framework
**Covers:** Abstract

The chunk proposes, verbatim:

> "we propose Starmie, an end-to-end framework for dataset discovery from data lakes (with table union search as the main use case)."

Key mechanisms stated in the abstract:

- "contrastive learning method to train column encoders from pre-trained language models in a fully unsupervised manner."
- "The column encoder of Starmie captures the rich contextual semantic information within tables by leveraging a contrastive multi-column pre-training strategy."
- "We utilize the cosine similarity between column embedding vectors as the column unionability score and propose a filter-and-verification framework that allows exploring a variety of design choices to compute the unionability score between two tables accordingly."

Exact reported numbers from the abstract:

- "outperforms the best-known solutions in the effectiveness of table union search by 6.8 in MAP and recall."
- "the first to employ the HNSW (Hierarchical Navigable Small World) index to accelerate query processing of table union search which provides a 3,000X performance gain over the linear scan baseline and a 400X performance gain over an LSH index (the state-of-the-art solution for data lake indexing)."

Bibliographic details present in the chunk:

- Authors: Grace Fan (Northeastern University), Jin Wang (Megagon Labs), Yuliang Li (Megagon Labs), Dan Zhang (Megagon Labs), Renée Miller (Northeastern University).
- PVLDB Reference Format: Grace Fan, Jin Wang, Yuliang Li, Dan Zhang, and Renée Miller. Semantics-aware Dataset Discovery from Data Lakes with Contextualized Column-based Representation Learning. PVLDB, 14(1): 50 - 60, 2021.
- Artifact availability: source code, data, and/or other artifacts at https://github.com/megagonlabs/starmie.

## Introduction: why table search over data lakes
**Covers:** Section 1 INTRODUCTION, paragraphs on open datasets and keyword-search limits

The chunk argues that growing open datasets from governments, academic institutions, and companies motivate dataset search engines for dataset discovery, citing Google's dataset search as a keyword-on-metadata example.

Its stated limitation of keyword search is:

> "simple keyword search might suffer from data quality issues of incomplete and inconsistent metadata across different datasets and publishers"

Therefore, the chunk says:

> "it is essential to support _table search_ over open datasets, and more generally data lake tables (including private enterprise data lakes), to boost dataset discovery applications, such as finding related tables, domain discovery, and column clustering."

## Table union search: definition used here
**Covers:** Section 1 INTRODUCTION, related-tables / union-search definition

The chunk distinguishes two sub-tasks of finding related tables:

- table union search
- joinable table search

It states the paper mainly focuses on _table union search_ and defines it as:

> "Given a query table and a collection of data lake tables, table union search aims to find all tables that are unionable with the query table."

The existing solution pattern it describes is:

> "existing solutions first identify all pairs of unionable columns from the two tables based on column representations, such as bag of tokens or bag of word embeddings. They then devise some mechanism to aggregate the column-level results to compute the table unionability score."

## State of the art before Starmie
**Covers:** Section 1 INTRODUCTION, "State-of-the-art" paragraph

Claims present in the chunk:

- Early work used table clustering followed by simple syntactic measures "such as the difference in column mean string length and cosine similarities" to determine unionability.
- Table union search work improved on this with syntactic, semantic (leveraging ontologies), and natural-language (word-embedding-based) column representations.
- Two innovations attributed to that work are modeling data-lake context to create an "_ensemble unionability score_ which models the surprisingness of a score given the score distributions within a data lake" and "the use of LSH indices to make table union search fast over large data lakes."
- Later additions: _D_3_L_ added regular-expression-matching column representations; SANTOS added representations of binary relationships.
- In parallel, deep learning was applied to column matching / semantic-type detection, but the chunk says these supervised approaches "can only be applied to finding a limited set of semantic types (78 in their experiments)" and, while usable offline for tables containing those trained types, are "not a general solution for unionability in data lakes."
- A remaining opportunity emphasized in the chunk is learning "sufficient contextual information between columns in tables so as to determine the unionability," motivating its example (continued in the next chunk).

## Example tables shown in this chunk
**Covers:** Section 1, Table A / Table B / Table C and Figure 1 caption

The chunk includes this caption:

> "**Figure 1: An example of table union search on Open Data.**"

**Table A:**

| Name | Mode of Travel | Purpose | Destination | Day | Month | Year | Expense |
|---|---|---|---|---|---|---|---|
| Philip Duffy | Air | Regional Meeting | London | 10 | April | 2019 | 189.06 |
| Jeremy Oppenheim | Taxi | Exchange Visit | Ottawa | 30 | Jul | 2019 | 8.08 |
| Mark Sedwill | Air | Evening Meal | Bristol | 02 | September | 2019 | 50 |

**Table B:**

| Name | Date | Destination | Purpose |
|---|---|---|---|
| Clark | 23/07 | France | Discuss EU |
| Gyimah | 03/09 | Belgium | Build Relations |
| Harrington | 05/08 | China | Discuss Productivity |

**Table C:**

| Bird Name | Scientific Name | Date | Location |
|---|---|---|---|
| Pine Siskin | Carduelis Pinus | 2019 | Ottawa |
| American Robin | Turdus migratorius | 2019 | Ottawa |
| Northern Flicker | Colaptes auratus | 2019 | London |

No unionability judgment about these specific tables is stated inside this chunk; the motivating explanation is cut off at "This point can be illustrated in the following motivation example."

## Starmie approach and claimed contributions
**Covers:** Section 1 INTRODUCTION, Starmie proposal and contribution list

The chunk states:

> "We propose Starmie, an end-to-end framework for dataset discovery from data lakes with table union search as the main use case."

Stated method elements:

- Uses pre-trained LMs "such as BERT" for semantics-aware column representations.
- Addresses the lack of high-quality labeled training data by leveraging "_contrastive representation learning_ to learn column representations in a **self-supervised manner**."
- Assumes "two randomly selected columns in a data lake can be used as negative training examples" and proposes "novel data augmentation methods" for positive examples.
- Learning objective "connects the same or similar columns in the representation space while separating distinct columns," so the model can be applied to table union search "without requiring any labels."
- Combines learning with "a novel multi-column table transformer model to learn _contextualized_ column embeddings that model the column semantics depending on not only the column values, but also their context within a table."
- Contrasts with SANTOS: while SANTOS reaches a similar contextual goal "by employing a knowledge base," Starmie is claimed to capture context "from tables in an unsupervised manner without relying on any external knowledge or labels."
- Scoring and search: "use cosine similarity between column embeddings as the column unionability score and develop a bipartite matching based method to calculate the table unionability score"; "propose a filter-and-verification framework that enables the use of different indexing and pruning techniques to reduce the number of computations of the expensive bipartite matching."
- Indexing: while most prior studies used LSH, Starmie also uses HNSW; experimental results are summarized as HNSW "significantly improve[s] the query time while only slightly reducing the MAP/recall scores."
- Scalability note: "due to the large volume of data lake tables, it is also a great challenge to develop a scalable and memory-efficient solution."
- Generalization claim: besides union search, two case studies support joinable table search and column clustering; the authors state these show "great promise in the use of contextualized, self-supervised embeddings for many table understanding tasks."

Contribution list as written in the chunk:

- "We propose Starmie, an end-to-end framework to support dataset discovery over data lakes with table union search as the main use case."
- "We develop a contrastive learning framework to learn contextualized column representations for data lake tables without requiring labeled training instances. Starmie achieves an improvement of 6.8% in both MAP and recall compared with the best state-of-the-art method, with a MAP of 99%, a significant margin compared with previous studies."
