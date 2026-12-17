> [[index|Wiki]] | [[summary|Summary]]

# Evaluating Vector Search at Fixed Retrieval Quality: A Cross-Architecture CPU Benchmark of ANN Libraries — Beginner

## What is this about?
- A vector is a list of numbers made from text or code.
- An embedding model is a program that makes vectors from text or code.
- Each item in a collection has at least one vector.
- A query is a question or a text or code item that a person searches for.
- Exact search compares a query vector with every vector in the collection.
- Exact search returns the closest vectors.
- Exact search can be slow in a large collection.
- Approximate search checks fewer vectors to save time.
- This inexact method is called approximate nearest-neighbour search.
- A CPU is a central processing unit in a computer.
- A CPU core is one processing unit within a CPU.
- Latency is the time needed to answer one query.
- The paper asks which approximate search program answers one query fastest on one CPU core.
- Every program must keep the same final answer quality.
- The main quality target is at least 99% of the quality of exact search.
- The authors test their own program, sweet-ANN.
- They compare sweet-ANN with six existing search software libraries.
- The libraries are FAISS, USearch, hnswlib, ScaNN, DiskANN, and Intel SVS.
- The collections in the study range from about 7,000 to 1,000,000 vectors.
- The tasks are code search and text question answering.

## Why does it matter?
- A user sees a ranked list of documents.
- Relevant documents are documents that answer the query.
- Final quality depends on where relevant documents appear in the top 10.
- Recall@10 is the share of the exact top 10 vectors also present in a program's top 10.
- Recall counts matching vectors.
- Recall does not count the position of relevant documents.
- A recall cutoff can therefore reject a good setting.
- A recall cutoff can also accept a bad setting.
- On code sets, 9 of 22 distinct settings of sweet-ANN had recall from 0.78 to 0.9.
- All 9 settings still kept at least 99% of exact quality.
- A recall cutoff of 0.9 would have rejected all 9 settings.
- On two fresh large text sets, a 0.9 cutoff accepted 32 and 60 settings that missed the quality target.
- A 0.95 cutoff rejected 31 and 26 settings that met the quality target.
- A fast program gives weak evidence if its final quality is lower.
- Comparing speed at the same quality gives clearer evidence.
- The authors wrote sweet-ANN, so they have an interest in its result.
- Recording the rules before the fresh test reduces the chance of choosing rules after seeing results.
- Recording the rules does not remove that interest.

## How does it work (in plain steps)?
1. Development queries are practice questions used to choose settings.
2. Held-out queries are new questions used only for the later test.
3. The study split the questions 60% development and 40% held-out.
4. A setting is a choice that controls how a program searches.
5. The study tried many settings for each program on development queries.
6. For each setting, the study measured quality in the final top 10.
7. The study kept the fastest setting that met the 99% quality target.
8. Meeting the target required a cautious lower estimate to reach the target.
9. That estimate came from repeated resampling of the development questions.
10. A SHA-256 fingerprint is a code made from file contents.
11. The fingerprint changes if the file contents change.
12. The study recorded the chosen settings and program files with fingerprints.
13. The study did not change those records before the held-out test.
14. The study timed each held-out query once, one query at a time, on one core.
15. The time ratio is library time divided by sweet-ANN time.
16. A ratio above 1 means sweet-ANN was faster.
17. In the main study, the authors used seven collections and five CPU types.
18. In the replication, they used two new text collections.
19. Those collections had 457,199 and 1,000,000 vectors.
20. The replication used three rented remote computer CPU types.
21. The replication plan was made public before those collections were used.
22. Sweet-ANN first makes a 512-sign code for each vector.
23. A sign code stores only whether each of the first 512 numbers is positive, negative, or zero.
24. The number of different signs measures how far apart two codes are.
25. Candidates are items selected for closer checking.
26. For up to 150,000 vectors, sweet-ANN checks every code.
27. For larger collections, sweet-ANN follows connections between codes in a graph.
28. Next, sweet-ANN scores candidates with medium-precision numbers.
29. This step is called int8 scoring.
30. Last, sweet-ANN scores the best candidates with fuller 768-number vectors.
31. This final scoring puts the candidates in order.

## Where can this be used?
- It can help choose a search library for code search in one application.
- It can help choose a search library for text question answering in one application.
- The tested use is one query at a time on one CPU core.
- The tested collections contain thousands to about one million vectors.
- It can guide a new test of search programs.
- In a new test, first fix the share of exact quality to keep.
- Next, choose settings on practice questions.
- Next, record the settings so they cannot be changed.
- Last, test the recorded settings on new questions.
- A page cache is memory where a computer keeps recently used file parts.
- Sweet-ANN normally reads needed index parts into the page cache.
- Loading the whole index into memory before queries removes that dependence.
- At 1,000,000 vectors, that loading uses about 2 gigabytes of memory.
- The loaded version was about 5.4% slower on average in a later rerun.
- The results do not cover collections larger than 1,000,000 vectors.
- The results do not cover many queries sent together.
- The results do not cover several CPU cores used together.
- The results do not compare Lucene, Qdrant, or Weaviate search engines.

## Conclusions & takeaways
- A recall cutoff is not a reliable substitute for final quality.
- Compare search programs at a fixed share of exact quality.
- Choose that share on practice questions.
- Test the recorded settings on new questions.
- In the replication, sweet-ANN was faster in all six speed tests.
- The six time ratios ranged from 1.45 to 2.83.
- A geometric mean is an average made for ratios.
- The geometric mean ratio in the replication was 2.25.
- Non-inferior means not worse by more than a preset small margin.
- Sweet-ANN was faster and non-inferior together in three of six replication pairs.
- All three successful pairs used the MS MARCO collection.
- On CQADupStack, non-inferiority was not established in any of the three pairs.
- On CQADupStack, the cautious estimate of retained quality was 0.9867.
- That estimate did not establish the 99% target for any selected program.
- In the first main study, large collections had a geometric mean ratio of 1.97.
- Small code collections had a geometric mean ratio of 0.77.
- The main study result was exploratory, meaning it was an early exploration.
- On MS MARCO, sweet-ANN did slightly more distance checks than FAISS.
- Sweet-ANN still used far fewer computer operations per distance check.
- Grouping candidates by distance value explained about 15% of one speed gap.
- Using all 768 signs met the quality target in more small-candidate cases.
- That wider sign code was checked for quality only, not for speed.
- GiB is a unit for computer memory.
- At 1,000,000 vectors, sweet-ANN used 3.8 GiB of memory on Intel.
- Building the sweet-ANN index once took 5.6 hours on one core.
- Its slowest queries were relatively slower in the main study.
- Its default form can need disk reads during queries if file parts leave memory.

## Jargon decoder
| Term | Plain meaning |
|---|---|
| Vector | A list of numbers made from text or code. |
| Embedding model | A program that makes vectors from text or code. |
| Exact search | A search that compares the query with every vector. |
| Approximate nearest-neighbour search (ANN) | A faster search that checks fewer vectors and can miss some items. |
| Recall@10 | The share of the exact top 10 vectors present in a program's top 10. |
| Retrieval quality | How well the final top 10 documents answer the query. |
| Development queries | Practice questions used to choose settings. |
| Held-out queries | New questions used only for the later test. |
| Latency | The time needed to answer one query. |
| Sign code | A code that stores only positive, negative, or zero signs. |
| Page cache | Memory where a computer keeps recently used file parts. |
| Geometric mean | An average made for ratios such as speed ratios. |
