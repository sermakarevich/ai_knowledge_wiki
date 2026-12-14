[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Motivation Example and Challenges
**In one sentence:** Example 1.1 shows that single-column unionability scores wrongly prefer Table C over Table B for query Table A, so column representations must capture richer natural-language semantics and table context.
## Key points
- Given query Table A, existing methods judge its `Destination` column as more unionable with `Location` from Table C than with `Destination` from Table B.
- The syntactic similarity score, e.g. overlap and containment Jaccard, between the two `Destination` columns (A and B) is 0.
- Average word embedding also fails: the average embedding of cities (Table A) is not as close to that of nations (Table B), and an ontology would put A and C in the same class while B is in a different though related class.
- Looking at whole tables, Table A is actually irrelevant to Table C, but pair-of-single-columns scoring wrongly aligns `Year`/`Date` and `Destination`/`Location` together.
- Relationship-aware techniques such as [23] can still be fooled by value overlap and judge the `Year-Destination` relationship in Table A unionable with `Date-Location` in Table C.
- The chunk states two challenges: learn richer column semantics beyond average bag-of-word embeddings [2, 13] or embedding-distribution similarity [40], and use contextual information within a table, which even relationship-semantics work [23] ignores when learning column representations.
---
## Example 1.1: Figure 1 unionable-table setup
**Covers:** Example 1.1 (Figure 1), Sections 1–2.2 and start of Section 3 as present in chunk

Query Table A is compared against Table B and Table C. The critical pair is:

- Table A `Destination` vs Table B `Destination`: syntactic overlap and containment Jaccard is 0; city values vs nation values are distant under average word embedding.
- Table A `Destination` vs Table C `Location`: scored higher by prior methods, and A and C share the same ontology class.

Verbatim mechanism from the chunk:

> "looking at the tables as a whole we observe that Table A is actually irrelevant to Table C. But as existing solutions only look at the pair of single columns when calculating column unionability score, the columns Year/Date and Destination/Location of the two tables might be wrongly aligned together."

## Why single-column and relationship-only scores fail
The chunk distinguishes whole-table meaning from column-pair meaning:

- `Year` in Table A is part of a travel date, while in Table C it is the date of discovery of a bird.
- `Destination` in Table A refers to the cities to which the officers are traveling, whereas `Location` in Table C is the city where a bird is found.
- Even the relationship `Year-Destination` in Table A versus `Date-Location` in Table C can look unionable through value overlap, fooling relationship-based method [23].

The chunk defines table context explicitly as "information carried by other columns within a table."

## Two stated challenges for a new solution
1. Learn richer semantics of columns based on natural language domain, instead of relying on simple methods like the average over bag of word embeddings used in previous studies [2, 13] or word embedding distribution similarity [40].
2. Utilize contextual information within a table to learn each column's representation, which previous studies ignore; the chunk notes that "Even proposals for capturing relationship semantics do not use contextual information to learn column representations [23]."

## Formal setup and Starmie preview present in this chunk
The chunk also introduces the notation later used for the solution:

- Data lake tables T; each table `T` has columns `{t_1, ..., t_m}` with `|T| = m`.
- Column encoder `M` outputs `M(t)`; column unionability is `F(M(t_i), M(t_j))` for scoring function `F`.
- Table unionability mechanism `U = {F, M, A}`, where `A` aggregates column scores; top-k table union search is Definition 2.1.
- Starmie preview: offline pre-training plus vector indices, online candidate retrieval plus verification; the chunk claims up to three orders of magnitude query-time gain with HNSW over linear scan.

![Figure 2: offline pre-training and online retrieval-verification architecture](images/source-p3-1.png)

> **Figure 2 (in chunk):** "During the offline phase, Starmie pre-trains a multi-column table encoder using contrastive learning and stores the embeddings of data lake columns in vector indices like HNSW. During online processing, Starmie retrieves candidate tables with similar contextualized column embeddings then verifies their table-level unionability scores using column alignment algorithms."

Figure 3 (contrastive learning with single-column input, `source-p4-1.png`) is referenced at the tail of this chunk but its full SimCLR/multi-column exposition belongs to the next page, so it is not embedded here.
