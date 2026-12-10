[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Dataset, TF-IDF Similarity, Pipeline, and Context-F1 Results
**In one sentence:** This chunk reports the TF-IDF bigram similarity analysis, the RAGAS evaluation pipeline with its measurement-validity limits, and the context-F1 results where fixed questions score zero across chunkers while free questions favor recursive chunking.
## Key points
- Fixed questions have context-F1 medians of 0 across all chunkers (recursive, cluster-based, fixed-sized).
- The first five fixed questions target general information in the preliminaries, where cleaning artifacts and dot leaders survive and pollute indexing and retrieval.
- Free questions reach context-F1 medians of approximately 0.5 for recursive chunking and 0.3 for fixed-sized chunking, outperforming fixed questions.
- Cluster-based chunking performs poorly on free-question context-F1 but with a wider IQR not as close to zero as for fixed questions.
- One evaluation run using the Fig. 3 configuration produced 390 measurements, with faithfulness calculation failing in 44% of cases versus 2–3% for other metrics.
- Failure rates spread evenly across chunkers (47% recursive, 42% cluster-based, 44% fixed-sized); retained samples are ~97% for context F1 and ~55% for AQS.
- Context-F1 boxplots (Fig. 5) use n=64/64/64 for fixed questions and n=64/63/65 (recursive/cluster-based/fixed-sized) for free questions.
---
## TF-IDF bigram similarity
**Covers:** Fig. 2 context and fixed vs free question retrieval discussion

Fig. 2 caption in chunk:

> Fig. 2. TF-IDF cosine similarity with bigrams as terms.

Verbatim claims:

> For fixed questions, context f1 medians are 0 across all chunkers. These first five questions target general information in the preliminaries. Even after cleaning, preliminary artifacts and dot leaders survive, polluting both indexing and retrieval.

> For free questions, context f1 medians reach approximately 0.5 for recursive chunking and 0.3 for fixed-sized chunking outperforming the fixed questions. Cluster-based chunking still performs poorly, though with a wider IQR (interquartile range) not as close to zero as for the fixed questions. An example can be found in Fig. 4.

## Evaluation pipeline and measurement validity
**Covers:** Sec. IV RESULTS opening; Fig. 3 pipeline

Verbatim claims:

> We ran one evaluation using the configuration in Fig 3 producing 390 measurements. Faithfulness calculation failed in 44% of cases, compared to 2-3% for the other metrics.

> The evaluator either timed out or returned invalid values.

> These empty values are spread relatively evenly across all chunkers, with rates of 47% for recursive chunking, 42% for cluster-based chunking, and for 44% fixed-sized chunking.

> We proceed with interpreting the results but with caution.

> All measures are computed on valid samples, resulting in a retained sample of around 97% for context F1 and around 55% for AQS.

Pipeline (Fig. 3) as extracted from chunk:

| Input | Pipeline (per thesis) |
| --- | --- |
| Thesis documents | Initialize models & embeddings |
| Thesis documents | For each thesis: Load & chunk document |
| — | Index chunks |
| QA set | For each QA pair: Retrieve context |
| QA set | Generate answer |
| — | Collect example |
| VectorDB | Run RAGAS evaluation |
| — | Save & Cleanup |

Fig. 3 caption in chunk:

> Fig. 3. Pipeline concerning the evaluation of chunking methods using RAGAS

## Context-F1 results
**Covers:** Fig. 5 boxplots; fixed vs free comparison

Fig. 5 caption in chunk:

> Fig. 5. Boxplots displaying context F1 scores for the evaluated chunking strategies.

Sample sizes in chunk (Fig. 5):

| Question type | Recursive | Cluster-based | Fixed-sized |
| --- | --- | --- | --- |
| Fixed questions | n=64 | n=64 | n=64 |
| Free questions | n=64 | n=63 | n=65 |

Note: the chunk body also contains fragmented AQS-result sentences and Fig. 6 sample sizes (fixed n=34/34/37; free n=31/40/32), but per the wiki plan AQS results belong to chunk 04; they are not interpreted here.

**Covers:** Dataset and QA set, TF-IDF bigram similarity analysis, evaluation pipeline, context-F1 results (chunk 03-0-03-0-11-0-05-0-03-0-08-0-31)
