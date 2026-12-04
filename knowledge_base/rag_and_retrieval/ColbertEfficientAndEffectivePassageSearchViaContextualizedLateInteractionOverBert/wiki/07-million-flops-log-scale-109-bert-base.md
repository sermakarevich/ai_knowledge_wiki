[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Million FLOPs (log-scale) vs MRR@10: ColBERT against BERT base by re-ranking depth k
**In one sentence:** When re-ranking Anserini BM25 top-k on MS MARCO Dev, ColBERT matches BERT-level effectiveness while needing nearly 180× fewer FLOPs at k=10, 13,900× fewer at k=1000, and 23,000× fewer at k=2000 because it encodes the query only once.
## Key points
- Figure 4 plots FLOPs in millions (log-scale, 10³–10⁹) against MRR@10 (0.27–0.37) as a function of re-ranking depth k (10, 20, 50, 100, 500, 1000, 2000), comparing ColBERT with BERT base (our training).
- The experiment re-ranks top-k results from Anserini's BM25 on MS MARCO Dev because the official top-1000 ranking is not BM25-ordered and lacks documents beyond the top-1000 per query.
- MRR@10 values at k=1000 in this experiment are slightly higher than those reported in Table 1 for that reason.
- ColBERT is much cheaper than BERT for the same 12-layer base transformer size and scales better with the number of ranked documents since it processes the query only once regardless of how many documents are evaluated.
- At k=10 BERT requires nearly 180× more FLOPs than ColBERT; at k=1000 the overhead jumps to 13,900× and reaches 23,000× at k=2000.
- The orders-of-magnitude FLOPs gap makes it practical to run ColBERT entirely on CPU, though CPU-based re-ranking is stated as outside the paper's scope.
- The same chunk fragment also describes full retrieval from MS MARCO's 8.8M documents (top-1000 per query, MRR@10, Recall@50/200/1000) and a TREC CAR Table 3 with MAP and MRR@10 values.
---
## Figure 4: FLOPs and MRR@10 as functions of re-ranking depth k
**Covers:** Figure 4 caption, axes, and experimental setup on MS MARCO Dev

Caption (verbatim):

> "Figure 4: FLOPs (in millions) and MRR@10 as functions of the re-ranking depth k. Since the official BM25 ranking is not ordered, the initial top-k retrieval is conducted with Anserini's BM25."

Axes and series as given in the chunk:

- x-axis: MRR@10 from 0.27 to 0.37
- y-axis: Million FLOPs (log-scale), labeled 10³, 10⁴, 10⁵, 10⁶, 10⁷, 10⁸, 10⁹ with series label "BERT base (our training)" and "ColBERT"
- Curve points annotated by k: k=10, 20, 50, 100, 200, 500, 1000, 2000

Setup (verbatim substance):

> "Diving deeper into the quality–cost tradeoff between BERT and ColBERT, Figure 4 demonstrates the relationships between FLOPs and effectiveness (MRR@10) as a function of the re-ranking depth k when re-ranking the top-k results by BM25, comparing ColBERT and BERTbase (our training). We conduct this experiment on MS MARCO (Dev)."

> "We note here that as the official top-1000 ranking does not provide the BM25 order (and also lacks documents beyond the top-1000 per query), the models in this experiment re-rank the Anserini [37] toolkit's BM25 output. Consequently, both MRR@10 values at k = 1000 are slightly higher from those reported in Table 1."

## Quality–cost tradeoff numbers: ColBERT vs BERT base
**Covers:** FLOPs-gap paragraph with 180× / 13,900× / 23,000× claims

- Same 12-layer "base" transformer encoder size compared.
- Mechanism stated: "this is because ColBERT only needs to process the query once, irrespective of the number of documents evaluated."
- Exact numbers:
  - k=10: BERT requires nearly 180× more FLOPs than ColBERT
  - k=1000: BERT overhead jumps to 13,900×
  - k=2000: reaches 23,000×
- Verbatim: "Studying the results in Figure 4, we notice that not only is ColBERT much cheaper than BERT for the same model size (i.e., 12-layer 'base' transformer encoder), it also scales better with the number of ranked documents."
- Verbatim: "For instance, at k = 10, BERT requires nearly 180× more FLOPs than ColBERT; at k = 1000, BERT's overhead jumps to 13,900×. It then reaches 23,000× at k = 2000."
- Verbatim: "In fact, our informal experimentation shows that this orders-of-magnitude gap in FLOPs makes it practical to run ColBERT entirely on the CPU, although CPU-based re-ranking lies outside our scope."

## Full-retrieval and TREC CAR fragments present in the same chunk
**Covers:** Table 2 full-retrieval description, BM25 / doc2query / DeepCT / docTTTTquery latency notes, Table 3 TREC CAR values, Figure 6 indexing-throughput caption

Full retrieval setup:

- "Table 2 considers full retrieval, wherein each model retrieves the top-1000 documents directly from MS MARCO's 8.8M documents per query."
- Metrics: "MRR@10 and latency in milliseconds" plus "Recall@50, Recall@200, and Recall@1000."
- Baselines compared: BM25 (MS MARCO official ranking and Anserini-tuned baseline), doc2query, DeepCT, docTTTTquery; the latter three rely on bag-of-words/BM25 retrieval with term re-weighting and/or expansion before indexing.
- Latency notes: Anserini BM25 / doc2query / docTTTTquery use authors' Anserini-based implementation, single-threaded; DeepCT latency estimated from BM25 "(est.)"; ColBERT end-to-end (ColBERTL2 with negative squared L2 distance) latency measures faiss-based candidate filtering plus re-ranking with all available CPU cores for faiss.

Table 3 values as printed in the chunk:

| Method | MAP | MRR@10 |
|---|---|---|
| BM25 (Anserini) | 15.3 | - |
| doc2query | 18.1 | - |
| DeepCT | 24.6 | 33.2 |
| BM25 + BERTbase | 31.0 | - |
| BM25 + BERTlarge | 33.5 | - |
| BM25 + ColBERT | 31.3 | 44.3 |

Caption: "Table 3: Results on TREC CAR."

End-to-end retrieval claims in fragment:

- "using ColBERT in the end-to-end setup is superior in terms of MRR@10 to re-ranking with the same model due to the improved recall."
- "its Recall@50 actually exceeds the official BM25's Recall@1000 and even all but docTTTTTquery's Recall@200."

Indexing-throughput caption present:

> "Figure 6: Effect of ColBERT's indexing optimizations on the offline indexing throughput."

With throughput axis "Throughput (documents/minute)" 0–50,000 and legend entries "Basic ColBERT Indexing", "+multi-GPU document processing", "+per-batch maximum sequence length", "+length-based bucketing", "+multi-core pre-processing."
