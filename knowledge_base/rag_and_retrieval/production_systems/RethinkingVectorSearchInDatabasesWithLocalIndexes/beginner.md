> [[index|Wiki]] | [[summary|Summary]]

# Rethinking Vector Search in Databases with Local Indexes — Beginner

## What is this about?

A database is a program that stores tables and answers questions about stored data.
A table is a collection of rows. Each row can hold a vector.
A vector is a list of numbers.
Each number in the list has a position. The list represents the meaning of a piece of text or an image.
People also call such a list an embedding. Distance between two vectors is a number.
A small distance means the two vectors are similar.
A query vector is the vector used in a search question.
Vector search finds the stored vectors with the smallest distance to a query vector.
An index is a helper structure that makes search faster.
The old way builds one large index for a whole table. That large index often comes from a separate program added later.
The paper proposes a different design. The design uses many small indexes instead.
It builds one small index for each chunk of stored rows.
A row group is one such chunk.
A row group holds about 120,000 rows.
An index for one row group is called a local index. The new design is implemented in an add-on program called DuckIR.
DuckIR is an add-on for the DuckDB database program.

## Why does it matter?

Building one large graph index can take a long time.
A graph index stores links between nearby vectors.
A common graph method is called HNSW.
Building such an index can take hours on large collections.
It can also use extra memory larger than the vectors themselves. New data often differs in pattern from old data.
When patterns differ, new vectors are farther from the old centers.
Search quality then drops over time. Fixing that problem can require rebuilding the whole large index.
Rebuilding takes a long time.
Many searches also have a normal condition.
A condition is a rule such as a date range or a category.
A search can ask for the closest vectors that also pass a condition.
Old methods can fail when very few rows pass the condition.
One old method searches first and applies the condition after. That method may return too few results.
Another old method applies the condition first to every row.
That method can be slow because it checks every row.
No single old method works well for every share of passing rows.
The authors wanted one design that handles building, new data, and conditions together.

## How does it work (in plain steps)?

A thread is one worker task in the program. Parallel work means several threads run at the same time.
Each thread handles one row group.
Step 1: One thread takes one new row group.
Step 2: The thread groups similar vectors in that row group.
Step 3: A group of similar vectors is called a cluster.
Step 4: The center point of a cluster is called a centroid.
Step 5: A fast grouping program called SuperKMeans makes the clusters.
Step 6: Vectors are stored in an order that allows fast distance checks.
Step 7: That storage order is called the PDX layout.
Step 8: A distance check can stop early.
Step 9: It stops when the distance over the first checked positions is already too large.
Step 10: Early stopping avoids work on vectors that cannot be in the best results.
Step 11: Vectors can also be stored in a shorter form to save space.
Step 12: Storing numbers in a shorter form is called quantization.
Step 13: Shorter vectors take less space on disk.
Step 14: Each small index is saved together with its row group.
Step 15: Users still ask for one index for the table.
Step 16: The program builds many small indexes behind that one request.
Step 17: The grouped search method used here is called IVF.
For a search with no condition, the program orders centroids by distance to the query vector in each row group.
It then checks the closest clusters in each row group. A shared list holds the current best results from all threads.
Each thread adds its best possible results to that shared list.
For a search with a condition, the program first uses small stored value ranges.
Small minimum and maximum values for each row group are called a zone map. A zone map can show that no row in a row group can pass the condition.
The program then skips that row group completely.
Otherwise, the thread checks the condition for its own row group only. It then searches the local index of that same row group.
Clusters with no passing rows are skipped. If many rows pass, the program checks all vectors in the chosen clusters.
It then keeps only the vectors whose rows passed.
If few rows pass, it checks mainly the passing vectors.
Extra checking rounds continue until enough results are found.
Enough means the requested number of results exists in the data.
When data is larger than memory, one row group is processed at a time.
Only centers and row-to-cluster lists stay in memory all the time.
Other parts are read from disk when a search needs them.

## Where can this be used?

DuckIR can be used inside the DuckDB database program.
DuckDB answers questions over large tables.
Text search is one use. Text can be turned into vectors and then searched by meaning.
Image search is another use.
Images can also be turned into vectors and searched by similarity.
Combined questions are a strong use.
A question can ask for a date range and closest meaning together.
A question can ask for one category and closest image together.
New text or images become searchable soon after they are stored.
Large collections can be searched without holding all vectors in memory.
The authors also propose using small indexes in stored data files.
A data file format is a standard way to store files on disk.
Examples named in the paper are Parquet and Lance.
A small index stored with a file stays with that file.
A separate file that belongs to a main file is called a sidecar file.
The file list can name a sidecar file with the small index. Such files do not change after they are written.
That stability helps small indexes stay valid.
The authors argue the same pattern may later help text word search.
They also argue it may help location search.
Those two uses are proposals in the paper.
They are not results shown in the tests.

## Conclusions & takeaways

One small index per row group works more closely with database storage than one separate large index.
Indexes are built during data storage. Building is much faster in the tests.
Building took 11 to 33 times less time than the HNSW method in DuckDB.
Extra memory for indexes stayed at most 2 percent of vector size.
New data becomes searchable without rebuilding old indexes. New row groups get centers fitted to their own vectors.
Searches with a condition were fast in the tests.
About 500 searches per second were reached when 1 percent of rows passed. About 250 searches per second were reached when 99 percent passed.
Skipping whole row groups made some searches with few passing rows 5 to 6 times faster.
Searches with no condition were somewhat slower than with one index for the whole table.
Recall is the share of true closest results that a search finds.
If a search finds 9 of 10 true closest results, recall is 90 percent.
They were 10 to 60 percent slower at 90 percent recall in one-worker tests.
Some limits remain in DuckIR today.
A transaction is one unit of work confirmed all at once.
Uncommitted means saved in a private state before final confirmation.
A transaction cannot find its own uncommitted rows.
Some searches may return fewer results than requested.
Centers and row-to-cluster lists cannot yet be moved out of memory when needed.
The authors plan a future step that orders all centers first.
That future step should reduce work for searches with no condition.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Vector | A list of numbers that represents text or an image |
| Index | A helper structure that makes search faster |
| Row group | A chunk of about 120,000 stored rows |
| Cluster | A group of similar vectors stored together |
| Centroid | The center point of a cluster |
| IVF | Grouped search that checks only the closest clusters |
| HNSW | A graph method that moves through links between nearby vectors |
| Quantization | Storing numbers in a shorter form to save space |
| Zone map | Stored minimum and maximum values for one row group |
| Recall | The share of true closest results that a search finds |
| Selectivity | The share of rows that pass a condition |
| RAM | The main working memory of the computer |
