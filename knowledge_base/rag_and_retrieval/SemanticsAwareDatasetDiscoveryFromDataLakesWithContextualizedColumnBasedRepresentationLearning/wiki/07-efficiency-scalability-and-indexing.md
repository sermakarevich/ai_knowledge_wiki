[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Efficiency, Scalability and Indexing: HNSW vs LSH vs Linear Scan
**In one sentence:** Across SANTOS Large and the 50M-table WDC lake the HNSW index gives the best query time (hundreds/thousands of times faster than linear scan and stable as the lake grows), adds only ~7% memory overhead, and the same Starmie embeddings improve downstream ML rating-prediction tasks by 14.75% MSE reduction.
## Key points
- On SANTOS Large (Figure 10(a)) Pruning is 2X faster than Linear, LSH is 20X faster than Linear, and HNSW averages ~300 ms, which is 220X faster than Linear and 11X faster than LSH.
- As the data lake grows to full size, Linear and Pruning query time keeps increasing while LSH and HNSW stay stable, with HNSW around 400 ms on SANTOS Large.
- On full WDC (Figure 10(c)) Linear and Pruning time out after 1M tables and LSH times out after averaging 2,520 sec on 10M tables, while HNSW stays consistent at ~60 ms up to the full 50M tables / 250M columns.
- The stated reason is that "the hierarchical graph-based structure of HNSW allows it to locate to the nearest neighbors much faster than hash-based indexes [34]."
- Memory overhead on the 11 GB SANTOS Large lake is 359 MB / 3.26% (No Index), 733 MB / 6.66% (LSH Index), and 749 MB / 6.81% (HNSW Index), i.e. ~3-7%, because condensed vector column representations take only 3% of the original lake size.
- On 25 WDC "Rating" regression tasks, Starmie retrieval + left-join gives Avg. MSE 0.0699 (14.75% improvement, 15/25 tasks improved, 20.64% average improvement), beating Jaccard (0.0753 / 8.23%) and Overlap (0.0748 / 8.82%).
- For the US-congress-members query table, Jaccard retrieves an irrelevant dog-competition table sharing a "State" column while Starmie retrieves an interest-group fundraising table, dropping MSE from 0.1598 to 0.1198 (over 25%).
---
## Scalability: HNSW leads on SANTOS Large and WDC
**Covers:** Scalability experiments, Figure 10(a)-(c)

> "Throughout all these experiments, we see that the design choice with the HNSW index leads to the best performance."

| Benchmark | Finding (verbatim / exact numbers) |
|---|---|
| SANTOS Large, Figure 10(a), k-scalability | "Pruning is 2X faster than Linear, while LSH index is 20X faster than Linear. Meanwhile, HNSW index, which leads to an average query time of around 300 ms, is 220X faster than Linear and 11X faster than the popular LSH index." |
| SANTOS Large growth to full size | "there is a steady increase in query time of Linear and Pruning; while that of LSH index and HNSW index remain stable, with the query time of HNSW index remaining around 400 ms." |
| WDC, Figure 10(b) | "there is a similar trend as the data lake grows to 1M tables." |
| Full WDC, Figure 10(c) | "Linear and Pruning time out after 1M tables, while LSH index times out after having an average query time of 2,520 sec on 10M tables. Meanwhile, the query time for HNSW index stays consistent at around 60 ms as the data lake grows to its full size of 50M tables / 250M columns." |

Reason given:

> "The reason is that the hierarchical graph-based structure of HNSW allows it to locate to the nearest neighbors much faster than hash-based indexes [34]."

Overall claim:

> "Overall, the design choices explored in this paper, especially HNSW index, show a great improvement in the average query time, even when the data lake grows to an immense size of 50M tables."

Scale context:

> "to the best of our knowledge, the largest dataset that are evaluated by existing solutions of table union search is with only 5,000 tables / 1M columns [40], which has 250 times smaller number of columns."

## Memory overhead
**Covers:** Memory overhead, Table 6, SANTOS Large 11 GB lake

> "**Memory overhead.** Lastly, we examine the relative memory overhead of Starmie with different design choices (No index denotes [Linear scan … Table 5])."

> "not only scalable but also memory efficient: its variations take up around 3-7% space overhead. The memory saving is mainly due to the condensed vector column representations of Starmie which take up only 3% of the original data lake size."

**Table 6: Relative Memory Overhead on the SANTOS Large benchmark for Starmie with the data lake of 11 GB.**

| Method | Memory Usage | Space Overhead |
|---|---|---|
| No Index | 359 MB | 3.26% |
| LSH Index | 733 MB | 6.66% |
| HNSW Index | 749 MB | 6.81% |

## Data discovery for ML tasks (Section 5.4)
**Covers:** Section 5.4, Figure 11, Table 7

> "Next, we conduct a case study to show that Starmie can be applied to another application scenario of dataset discovery, i.e., retrieving relevant tables to improve the performance of downstream ML tasks."

Setup (exact numbers from chunk):

- Consider "a subset of 78k WDC tables used in the evaluation of SATO [54], from which we collect all the 4,130 tables of at least 50 rows as the data lake tables."
- "we find that 25 tables of at least 200 rows contain a numeric column called "Rating"."
- "These 25 tables contain various types of ratings including those for sportsmen, TV shows, US congress members, etc."
- "From these tables, we construct 25 regression tasks with the goal of training an ML model that predicts "Rating" as the target column."
- "Since the ratings are from different domains, we normalize their values to the range [0 _,_ 1]. More details about the setting can be found in Appendix D."
- "For each task, we train a Gradient-Boosted Tree model [9] with all non-target columns as features."
- "We featurize the textual columns using Sentence Transformers [42]."
- "We split each dataset into training and test sets at a ratio of 4:1."
- "Note that the original dataset may not contain informative features. Figure 11 shows such a dataset of US congress members."

Retrieval + join method:

> "To improve the model's performance on these downstream tasks, we leverage Starmie to retrieve relevant tables from the data lake to join with the datasets (i.e., the query tables) to provide additional features."

The chunk states Starmie uses its contextualized column embeddings "to retrieve from the data lake … the highest cosine similarity" to "a non-target column of the query table" and then:

> "we augment the query table by performing a left-join with the retrieved table to ensure that the size of the augmented table stays unchanged."

Baselines:

> "We also consider two popular similarity methods for this task, Jaccard and Overlap [13, 58], as baselines by replacing the cosine similarity scores with the corresponding similarity functions."

**Table 7: Performance gain of data discovery methods on 25 rating prediction tasks from WDC.**

|  | NoJoin | Jaccard | Overlap | Starmie |
|---|---|---|---|---|
| Avg. MSE | 0.0820 | 0.0753 | 0.0748 | 0.0699 |
| Improvement | - | 8.23% | 8.82% | **14.75%** |
| #improved | - | 13 | 12 | **15** |
| avg. Improve | - | 14.74% | 14.05% | **20.64%** |

Interpretation given:

> "While all 3 methods result in performance improvement (i.e., reduction of MSE), Starmie achieves significantly better overall improvements with a 14.75% MSE reduction, on 15/25 tasks improved, and by an average of 20.64%."

Qualitative example (Figure 11):

> "By inspecting the retrieved tables, we find that Starmie indeed retrieves qualitatively better candidate tables. As Figure 11 shows, for the same US congress members table, Jaccard similarity retrieves an irrelevant table of dog competitions that also contains a similar "State" column, but the two tables are not semantically relevant. On the other hand, Starmie retrieves a table consisting of the amount of money raised from different interest groups, which is a potentially relevant feature to "Rating"."

Exact gain reported in body:

> "Indeed, by joining with the retrieved table by Starmie, the MSE of the model drops from 0.1598 to 0.1198 (by _>_ 25%)."

Figure 11 caption as printed in chunk:

> "**Figure 11: Example tables retrieved by Jaccard vs.** Starmie **. By joining the query table with the DL table retrieved by** Starmie **, the MSE for predicting the "Rating" attribute drops from 0.1598 to 0.1195 (vs. 0.1544 when joining with the table retrieved by Jaccard).**"

Query vs retrieved tables (values as in chunk):

Query Table:

| State | Office | District | Name | Party | Rating |
|---|---|---|---|---|---|
| AZ | U.S. House | 8 | Trent Franks | Republican | 95.0 |
| TX | U.S. House | 3 | Sam Johnson | Republican | 95.0 |
| OH | U.S. House | 4 | Jim Jordan | Republican | 95.0 |

Retrieved by Jaccard:

| SHOW | State | CITY | DATE | BREED | ENTRY | DOG PTS | BITCH PTS |
|---|---|---|---|---|---|---|---|
| Tucson Kennel Club | AZ | Tucson | 03/28/99 | Chinese Cresteds | NaN | NaN | NaN |
| Fort Bend Kc | TX | Richmond | 11/17/96 | Chinese Cresteds | NaN | NaN | NaN |
| Marion Oh Kc | OH | Marion | 07/26/98 | Chinese Cresteds | 12.0 | 1.0 | 2.0 |

Ours (Starmie):

| Name | Party | State | $ From Interest Groups That Supported | $ From Interest Groups That Opposed | Vote |
|---|---|---|---|---|---|
| Trent Franks | R | AZ-2 | $12,000 | $0 | Yes |
| Sam Johnson | R | TX-3 | $4,000 | $0 | Yes |
| Jim Jordan | R | OH-4 | $22,000 | $0 | Yes |

## Case study: column clustering (Section 5.5, opening)
**Covers:** Section 5.5 opening

> "Finally we show another application scenario of Starmie in dataset discovery: column clustering. Specifically, we apply Starmie as a column encoder to provide embeddings for clustering all the 119,360 columns from the 78k WDC tables used in the experiments of Sherlock, SATO, and others [21, 45, 54]."

> "These columns are annotated with 78 ground truth semantic types such as population, city, name, etc. The goal of column clustering is to discover clusters of columns that are semantically relevant."
