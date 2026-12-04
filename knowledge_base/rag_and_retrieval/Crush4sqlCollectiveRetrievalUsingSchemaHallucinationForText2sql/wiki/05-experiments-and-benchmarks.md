[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Experiments and Benchmarks
**In one sentence:** CRUSH is evaluated on three large-schema benchmarks — SpiderUnion, BirdUnion, and SocialDB — using recall of the gold schema subset, where it substantially outperforms single-vector DPR and token-level ColBERT baselines especially at low-to-medium budgets.
## Key points
- Evaluation metric is recall `|R(q(x)) ∩ R(x)| / |R(q(x))|`, measured only over column names since selecting a column name implicitly selects its table.
- SpiderUnion combines 166 SPIDER schemas (avg ~5.3 tables and 28 columns each) into one schema D of 4,502 columns across 876 tables, evaluated on 658 SPIDER dev questions excluding gold SQL containing `⋆`.
- BirdUnion combines 11 BIRD dev schemas (avg ~6.82 tables and ~10.64 columns each) into 798 columns across 75 tables, evaluated on 1,534 BIRD dev-set questions, built from BIRD's 95 large databases totaling 33.4 GB across 37+ professional domains.
- SocialDB is a real-life warehouse with ~1,046 tables and 18,685 columns, evaluated on 77 administrator-provided questions with gold tables only, using table recall `|Tables(q(x)) ∩ Tables(R(x))| / |Tables(q(x))|`.
- Baselines are Single DPR with SGPT embeddings, Single DPR with OpenAI `text-embedding-ada-002` embeddings, and token-level ColBERT retrieval, all retrieving from D by single-embedding cosine similarity except ColBERT's token-decomposed retrieval.
- CRUSH uses OpenAI DaVinci to hallucinate schema with prompts in Table 1 (SpiderUnion) and Table 11 (SocialDB), SGPT embeddings for tokens in x, default candidate set size 100, and edge scores `e(d, d′) = 0.01` on SpiderUnion and BirdUnion versus zero for SocialDB.
- At budget 10 on SpiderUnion CRUSH recalls 83% of gold columns versus at most 77% for the best baseline, and on BirdUnion 71% versus 56%, while on SocialDB it recalls 58% of gold tables versus 49%.
---
## 5 Experiments setup
**Covers:** Section 5 intro — comparison on schema subsetting plus ablations

> "In this section we compare CRUSH with existing methods for schema subsetting. We also present a detailed ablation on the various design options for CRUSH."

## 5.1 Datasets
**Covers:** SpiderUnion, BirdUnion, SocialDB construction and recall metrics

SpiderUnion is a semi-synthetic benchmark derived from SPIDER where each question x originally corresponds to one of 166 database schemas covering overlapping topics such as Singers, Concert, Orchestra, Dog Kennels, and Pets:

- Each schema is compact, averaging approximately 5.3 tables and 28 columns.
- To simulate a larger schema, the 166 schemas are combined with each table name prefixed by its database name into unified schema D of 4,502 columns across 876 tables.
- Evaluated on 658 questions from the SPIDER development set after excluding questions where the gold SQL contains a `⋆`.
- Unlike SPIDER, question x is not associated with one of the 166 DB ids; the system must find the correct schema subset.

BirdUnion follows the same approach from BIRD:

- BIRD has 95 large databases totaling 33.4 GB across more than 37 professional domains such as blockchain, hockey, healthcare, and education.
- 11 schemas in the development set (each covering approximately 6.82 tables and 10.64 columns) are combined with table names prefixed by database name into 798 columns across 75 tables.
- Evaluated on 1,534 questions from the BIRD dev-set with the same metric as SpiderUnion.

SocialDB is built from a real-life data warehouse collating social, economic, and health indicators with diverse geographical and temporal granularities:

- Approximately 1,046 tables and 18,685 columns, each with descriptive names.
- 77 questions with gold tables obtained from administrators of the website; examples and schema names are in Table 11.
- Gold column names could not be obtained, so evaluation is table recall measured as `|Tables(q(x)) ∩ Tables(R(x))| / |Tables(q(x))|`.
- Full schema is publicly accessible but the URL is withheld during the anonymity period.

Evaluation metric given retrieved set R(x), with gold retrieval set R(q(x)) ⊂ D available from gold SQL in the test set:

- Column recall `|R(q(x)) ∩ R(x)| / |R(q(x))|`, measured only over column names.

## 5.2 Methods Compared
**Covers:** Single DPR (SGPT), Single DPR (OpenAI), Token-level ColBERT, CRUSH

- Single DPR (SGPT): popular Dense Passage Retrieval baseline using the SGPT LM to embed x into a single embedding vector x and retrieve from D by cosine similarity with d ∈ D.
- Single DPR (OpenAI): same as above except using OpenAI's Similarity and Search Embeddings API (`text-embedding-ada-002`) as the LM.
- Token-level Embedding (ColBERT): instead of single-embedding search, token-decomposed retrieval for finer-grained interaction.
- CRUSH (ours): uses OpenAI's DaVinci to get hallucinated schema with prompts in Table 1 for SpiderUnion and Table 11 for SocialDB; embeddings obtained using SGPT because contextual embeddings for tokens in x (needed to build embeddings for k ∈ K) are not supported in OpenAI's embedding API; default candidate set size limited to 100, with edge scores `e(d, d′) = 0.01` for all edges in both SpiderUnion and BirdUnion, while zero for SocialDB.

## 5.3 Overall Comparison — recall (Table 2)
**Covers:** Table 2 recall at budgets 3–100 and key observations

| Data set | Method | r@3 | r@5 | r@10 | r@20 | r@30 | r@50 | r@100 |
|---|---|---|---|---|---|---|---|---|
| SpiderUnion | Single DPR (SGPT) | 0.50 | 0.61 | 0.76 | 0.86 | 0.89 | 0.92 | 0.95 |
| SpiderUnion | Single DPR (OpenAI) | 0.55 | 0.64 | 0.77 | 0.86 | 0.90 | 0.93 | 0.96 |
| SpiderUnion | Token-level (ColBERT) | 0.49 | 0.59 | 0.72 | 0.84 | 0.88 | 0.92 | 0.95 |
| SpiderUnion | CRUSH (ours) | 0.59 | 0.72 | 0.83 | 0.90 | 0.92 | 0.94 | 0.97 |
| SocialDB | Single DPR (SGPT) | 0.35 | 0.40 | 0.45 | 0.52 | 0.58 | 0.67 | 0.73 |
| SocialDB | Single DPR (OpenAI) | 0.39 | 0.44 | 0.49 | 0.56 | 0.60 | 0.67 | 0.76 |
| SocialDB | Token-level (ColBERT) | 0.36 | 0.36 | 0.44 | 0.51 | 0.55 | 0.57 | 0.64 |
| SocialDB | CRUSH (ours) | 0.40 | 0.52 | 0.58 | 0.67 | 0.69 | 0.71 | 0.75 |
| BirdUnion | Single DPR (OpenAI) | 0.33 | 0.43 | 0.56 | 0.66 | 0.72 | 0.8 | 0.93 |
| BirdUnion | CRUSH (ours) | 0.39 | 0.54 | 0.71 | 0.82 | 0.88 | 0.92 | 0.97 |

> "Table 2: Comparison of recall for various column ranking methods on the test sets of SpiderUnion, SocialDB, and BirdUnion datasets. We observe a significant boost in the recall by CRUSH of the gold schema at all budget levels."

Key observations stated in the chunk:

- Significant boost in recall by CRUSH, particularly at low to medium budget levels: on SpiderUnion at budget ten, 83% of gold columns versus at most 77% for the best existing method; on BirdUnion 76% with CRUSH (Table 2 shows 0.71 at r@10) while the best alternative reaches only 56%; on SocialDB 58% of gold tables versus 49%.
- Token-level methods are worse than even Single DPR-based methods.
- OpenAI embeddings are slightly better than SGPT.
- Table 10 anecdote: CRUSH more effectively covers the gold schema versus Single DPR, which "gets swamped by matches to the student_id column across many diverse tables, whereas CRUSH is able to cover all gold columns."

## Downstream Text-to-SQL accuracy (Table 3)
**Covers:** EM / EX with RESDSQL on retrieved schemas

> "Table 3: Exact Match (EM) / Execution Match (EX) accuracy when RESDSQL is used to generate SQL on schema retrieved at various budgets from CRUSH and Single DPR (OpenAI). The higher recall of CRUSH's retrievals lead to more accurate SQLs. Very large budget worsens SQL accuracy."

| Data set | Method | 3 | 5 | 10 | 20 | 30 | 50 | 100 |
|---|---|---|---|---|---|---|---|---|
| SpiderUnion | Single DPR (OpenAI) | 0.29/0.33 | 0.35/0.41 | 0.45/0.53 | 0.48/0.57 | 0.48/0.59 | 0.48/0.59 | 0.51/0.62 |
| SpiderUnion | CRUSH (ours) | 0.35/0.39 | 0.46/0.53 | 0.52/0.60 | 0.53/0.64 | 0.54/0.64 | 0.52/0.63 | 0.52/0.62 |
| BirdUnion | Single DPR (OpenAI) | 0.03/0.07 | 0.05/0.10 | 0.07/0.13 | 0.09/0.15 | 0.09/0.16 | 0.10/0.18 | -/- |
| BirdUnion | CRUSH (ours) | 0.04/0.07 | 0.07/0.11 | 0.09/0.15 | 0.11/0.19 | 0.11/0.19 | 0.12/0.21 | -/- |

Impact statement in chunk: state-of-art RESDSQL is used for generation; higher recall of CRUSH's retrievals leads to more accurate SQLs.

## Alternative question transformations (Table 4)
**Covers:** Table 4 segment forms versus hallucinated schema in Table 1

> "Table 4: Two alternative forms of transforming x into segments. Contrast these with the hallucinated schema in Table 1. Only top-4 shown due to lack of space."

| Example | Question |
|---|---|
| x | Count the number of members in club Bootup Baltimore older than 18. Variables: Age, Club. Relations: Age of club members, Name of the club |
| x | What are the names of all stations with a latitude smaller than 37.5? Variables: Latitude, Station. Relations: Latitude of the station, Name of the station |
| x | Show the season, the player, and the name of the team that players belong to. Variables: Match, Season, Player. Relations: Name of the team the player belongs to, Season(s) played by player, Name of the player |
| x | Find the first name and age of the students who are playing both Football and Lacrosse. Variables: Student, Age, Game, Football. Relations: Sports played by student, Age of student, Name of student |
