> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Further boosting performance with Reranking

**In one sentence:** Adding a reranking step (score ~150 retrieved chunks, keep the top 20) on top of Contextual Embeddings and Contextual BM25 cut the top-20 retrieval failure rate by 67% (5.7% → 1.9%), at the price of a small extra latency and cost that you should tune for your own use case.

## Key points
- Initial retrieval in traditional RAG on large knowledge bases often returns hundreds of chunks of varying relevance and importance.
- Reranking filters these so that only the most relevant chunks reach the model; this gives better responses and lowers cost and latency because the model reads less.
- The pipeline used: retrieve the top 150 chunks, pass them with the user query to a reranking model, score each chunk by relevance and importance, keep the top 20, and pass those as context to the model.
- Tests used the Cohere reranker; Voyage also offers a reranker, but it was not tested.
- Reranked Contextual Embedding and Contextual BM25 reduced the top-20-chunk retrieval failure rate by 67% (5.7% → 1.9%).
- Reranking adds a small runtime latency even though all chunks are scored in parallel; there is a trade-off between reranking more chunks (accuracy) and fewer (latency and cost).
- Overall findings: Embeddings+BM25 beats embeddings alone; Voyage and Gemini embeddings were best of those tested; top-20 chunks beat top-10 and top-5; adding context to chunks helps a lot; reranking beats no reranking; all benefits stack.

---

## Further boosting performance with Reranking
Contextual Retrieval can be combined with another technique "to give even more performance improvements." The key steps:

1. Perform initial retrieval to get the top potentially relevant chunks (the top 150 were used).
2. Pass the top-N chunks, along with the user's query, through the reranking model.
3. Using the reranking model, give each chunk a score based on its relevance and importance to the prompt, then select the top-K chunks (the top 20 were used).
4. Pass the top-K chunks into the model as context to generate the final result.

The advice: "Combine Contextual Retrieval and Reranking to maximize retrieval accuracy."

## Performance improvements
| Item | Detail |
|---|---|
| Reranker tested | Cohere |
| Other option | Voyage reranker (not tested, "did not have time") |
| Result | Reranked Contextual Embedding and Contextual BM25 cut top-20-chunk retrieval failure rate by 67% |
| Failure rate | 5.7% → 1.9% |

Experiments showed that, across various domains, adding a reranking step further optimizes retrieval.

### Cost and latency considerations
Reranking adds an extra step at runtime, so it "inevitably adds a small amount of latency, even though the reranker scores all the chunks in parallel." There is an inherent trade-off between reranking more chunks for better performance vs. fewer for lower latency and cost. The recommendation: experiment with different settings on your specific use case to find the right balance.

## Conclusion
Many tests compared combinations of embedding model, use of BM25, use of contextual retrieval, use of a reranker, and the total number of top-K results, across varied dataset types. Findings:

- Embeddings+BM25 is better than embeddings on their own.
- Voyage and Gemini have the best embeddings of those tested.
- Passing the top-20 chunks to the model is more effective than just the top-10 or top-5.
- Adding context to chunks improves retrieval accuracy a lot.
- Reranking is better than no reranking.
- All these benefits stack: combine contextual embeddings (from Voyage or Gemini) with contextual BM25, plus a reranking step, and add the 20 chunks to the prompt.

Developers working with knowledge bases are encouraged to use the cookbook to experiment with these approaches.

## Appendix I
A breakdown of results across datasets, embedding providers, use of BM25 in addition to embeddings, use of contextual retrieval, and use of reranking for Retrievals @ 20, shown as "1 minus recall @ 20" across data sets and embedding providers (the chart itself is not in the text). Appendix II holds the breakdowns for Retrievals @ 10 and @ 5 plus example questions and answers per dataset.

**Covers:** "Further boosting performance with Reranking" (incl. Performance improvements, Cost and latency considerations), Conclusion, Appendix I
