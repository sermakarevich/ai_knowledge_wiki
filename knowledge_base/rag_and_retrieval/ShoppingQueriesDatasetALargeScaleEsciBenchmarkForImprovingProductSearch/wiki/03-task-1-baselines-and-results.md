[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Task 1 Baselines and Results
**In one sentence:** Neural rankers strongly beat the default Terrier-BM25 baseline on Task 1 while remaining consistent across languages, classification baselines favor English, and all three tasks leave large headroom over the baselines.
## Key points
- Task 1 neural approach scores 0.852 nDCG versus 0.551 nDCG for the Terrier-BM25 counterpart in the chunk prose, while Table 4 lists 0.852 versus 0.563 on the public test.
- The Task 1 comparison is stated to be unfair because the Terrier-BM25 baseline uses its default configuration with no Japanese-specific preprocessing, yielding only 0.136 nDCG on Japanese and dragging down its average.
- The neural Task 1 approach scores 0.857 on English, 0.849 on Spanish, and 0.840 on Japanese, i.e. within the interval (0.840, 0.857) and described as comparable across languages.
- For Task 2, the frozen BERT MLP classifier reaches 0.685 micro F1 on English versus 0.580 on Spanish and 0.595 on Japanese, a clear English advantage the authors say they will investigate.
- For Task 3, the same frozen BERT MLP classifier reaches 0.795 on English versus 0.757 on Spanish and 0.737 on Japanese, still favoring English but with gaps about half the size of those in Task 2.
- The chunk concludes that all three tasks, especially classification Tasks 2 and 3, show large room for improvement over these baselines.
---
**Covers:** Task 1 baselines and reported results on the benchmark.
## Task 1 ranking result
The chunk states:

> "For Task 1, we can see that the neural approach gets a much better nDCG results than the Terrie-BM25 counterpart (0.852 vs. 0.551). It should be noted that this is not a fair comparison since we used the default configuration for the Terrie-BM25 approach, which obtains poor results on Japanese (due to non-Japanese specific preprocessing), thus significantly penalizing the averaged metric across the overall data. The neural approach obtains nDCG scores in the interval (0.840, 0.857), which are comparable across languages."

No additional Task 1 mechanism detail is given in this chunk beyond the model labels in Table 4: "BM25 (all locales together)" versus "Fine-Tuned Cross-Encoder (EN) and MPNet (ES,JP)".

## Tasks 2 and 3 classification results
The chunk states:

> "For the other two classification tasks, the BERT-based MLP classifier obtains results that are clearly better for English than for Spanish and Japanese (e.g., for Task 2, compare the F1 for English and Spanish, 0.685 vs. 0.580). In the future, we will investigate the reason(s) for these substantial differences. In Task 3, the results are still favorable to English but with smaller differences, half the size compared to the difference seen in Task 2."

> "In all three tasks, but especially on classification tasks 2 and 3, we can see that there is a large room for improvement on top of the baseline models."

Figure 1 in this chunk defines the classifier architecture used for these tasks:

![MLP classifier whose input is the concatenation of the representations provided by BERT multilingual base for the query and title of the product](images/source-p5-1.png)

**Figure 1 caption as given in the chunk:** "MLP classifier whose input is the concatenation of the representations provided by BERT multilingual base for the query and title of the product."

## Table 4: baseline scores on the public test
**Table title as given in the chunk:** "Table 4: nDCG and Micro F1 baselines scores on the public test for all the tasks."

| Task | Model | Metric | Public Test | English | Spanish | Japanese |
|---|---|---|---|---|---|---|
| **T1** | BM25 (all locales together)<br>Fine-Tuned Cross-Encoder (EN) and MPNet (ES,JP) | nDCG | 0.563<br>0.852 | 0.675<br>0.857 | 0.697<br>0.849 | 0.136<br>0.840 |
| **T2** | Frozen BERT MLP Classifer | Micro F1 | 0.656 | 0.685 | 0.580 | 0.595 |
| **T3** | Frozen BERT MLP Classifer | Micro F1 | 0.780 | 0.795 | 0.757 | 0.737 |

Note: the Task 1 prose comparison "0.852 vs. 0.551" differs from the Table 4 public-test BM25 value of 0.563; both numbers are reproduced exactly as they appear in the chunk.

## Conclusion (Section 5)
The chunk includes Section **5 CONCLUSION**, which states:

> "In this paper, we introduce the Shopping Queries Dataset, a large–scale benchmark to improve the state-of-the-art algorithms for ecommerce product search. We first provide details about the dataset content and its main statistics. Then, we explain three evaluation tasks, which are the ones proposed in the KDDCup'22 challenge, and we provide some initial results from various baselines for reference. We hope the release of this dataset will spur research from the machine learning and data mining communities into developing scalable and high performing models for product search."

The remainder of the chunk is a references fragment, entries [1]–[17], without additional results claims.
