[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# KV Caching, Compression and Attention
**In one sentence:** KV caching avoids recomputing key and value vectors for all past tokens by storing them (giving linear per-token cost at a large memory price), and Grouped Query Attention / Multi-Query Attention plus the start of Latent Attention reduce that memory by sharing KV heads or a shared low-rank latent cache.
## Key points
- The last output of single-headed attention depends on the key and value vectors of all tokens, so the query terms can be discarded after use because their only impact on later predictions is through the KV vectors.
- Attention costs O(NQ NKV (dQK + dV)), where dQK and dV are generally small relative to NQ and NKV.
- Recomputing query, key, and value vectors at each new sentence costs O(Ntokens^3 d) (with NKV = NQ = Ntokens), while KV caching gives linear cost per new token and O(Ntokens^2 d) total, or O(NQ Ntokens d) for each new sentence of size NQ.
- KV cache memory costs 2 NL Nh NKV d times the number of bits per float (KV vectors of each head for each layer), which becomes prohibitive in the long-context case.
- Streaming attention is defined as attention where the query input tokens are a subset of the key-value input tokens, as opposed to full attention, and it requires cached key-value vectors since previous query tokens are needed to construct them.
- Grouped Query Attention (GQA) shares the same key-value heads across multiple query heads to shrink the cached vector; the limit of one key-value head for all query heads is called Multi-Query Attention (MQA).
- Latent Attention builds key and value vectors per head by linear maps from a shared low-rank latent embedding of dimensions dLQ and dL ≤ din, so a single cache vector per token L = XW^L is kept and shared across heads instead of K and V.
- In the DeepSeek V2 model the latent model is trained directly and is not created from the key and value matrices via the factorizations, and per-head Latent-to-Query and Latent-to-Key weights can be merged (since dL and dLQ < din) while Latent-to-Value weights merge with the output weights into W^LO.
---
## 4 KV Caching, compression and attention optimization
**Covers:** Section 4 intro (KV caching cost and streaming attention)

One of the main memory bottlenecks of modern LLMs is KV caching. In the attention mechanism, computation of the next output for the last token depends on the key and value vectors of all tokens, visible in the last output of a single-headed attention layer (NQ = last query token index):

| Symbol | Meaning in chunk |
|---|---|
| NQ | number of query tokens / last-query index |
| NKV | number of key-value tokens |
| dQK, dV | query-key and value dimensions, generally small vs NQ and NKV |

Computational cost of attention is of order O(NQ NKV (dQK + dV)).

In a chat, token embeddings for query, key, and value arrive as a stream (first sentence, answer, second sentence, ...). Two options as conversation grows:

- Recalculate query, key, and value vectors at each new sentence: cost O(Ntokens^3 d), where NKV = NQ = Ntokens since all vectors are recomputed each time a new token appears.
- Store key and value vectors after each call and reuse them: once computed, query terms can be discarded as their only impact on later predictions is through the KV vectors.

> "KV caching consists in keeping these key and value vectors for each token in memory. This allows to obtain a linear cost in the number of tokens for each new token added (thus overall an O(Ntokens^2 d) complexity in total but an O(NQ Ntokens d) cost for each new sentence of size NQ)."

Storage is not free: caching the KV vectors of each attention head for each layer costs 2 NL Nh NKV d times the number of bits used per float, which can quickly become prohibitive, especially in the long-context case.

> "We call streaming attention the calculation of attention where the query input tokens are a subset of the key-value input tokens, as opposed to full attention. Note that the key-value vectors need to be cached for this to work as the previous query tokens are required for their construction."

## 4.1 Grouped Query Attention
**Covers:** Section 4.1 (GQA / MQA)

Cache size is a bottleneck for storage and communication overhead, so methods reduce it. The simplest and most ubiquitous method shares the same key-value heads for multiple query heads, reducing the vector kept in memory:

> "This is known as Grouped Query Attention (GQA), and in the limit of a single key-value head for all query heads it is sometimes referred to as Multi-Query Attention (MQA)."

## 4.2 Latent Attention (intro as present in chunk)
**Covers:** Section 4.2 opening (shared latent embedding and MHA reformulation; chunk truncated mid-derivation)

One method generalizing lower-dimensional embedding spaces is Multi-Headed Latent Attention developed by DeepSeek. The main idea is to construct a shared low-rank latent embedding from which key and value vectors are formed for each head through a linear map, with X^K = X^V = X in R^(NKV x din) and dQK = dV = dhead.

Multi-Head Attention per-head embeddings are rewritten as single matrix multiplications over column-wise concatenations Q = (Q1 ... QNheads) = X^Q W^Q, K = (K1 ... KNheads) = X W^K, V = (V1 ... VNheads) = X W^V, with W^Q, W^K, W^V the concatenations of per-head weights.

Latent attention then factorizes W^Q = W^LQ W^LQ,Q and shared factorizations W^K = W^L W^LK, W^V = W^L W^LV, using two latent subspaces of dimensions dLQ and dL ≤ din for queries and for shared keys/values; W^L is the shared latent weight matrix and Wh^LK, Wh^LV map latent vectors to head h's key/value embeddings.

> "In practice, in the DeepSeek V2 model [Dee+24], the latent model is trained directly and is not created from the key and value matrices using the above factorizations."

This keeps a single cache vector per token shared between all heads, the latent embedding L = XW^L, instead of K and V. The chunk then begins merging weights (Latent-to-Query Wh^LQ,Q with Latent-to-Key Wh^LK since dL and dLQ < din, into Wh^LQK; Latent-to-Value W^LV with output weights W^O into W^LO with Y' intermediate), but the derivation is cut off mid-equation in the chunk.
**Covers:** Section 4 intro through Section 4.2 opening (KV cache cost, streaming attention, GQA/MQA, latent-embedding setup as given in chunk 04-4-kv-caching-compression-and-attention.md)
