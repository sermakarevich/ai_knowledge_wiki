[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# General Attention Mechanism
**In one sentence:** Attention maps NQ query vectors and NKV key/value vectors through learned linear embeddings, a pairwise kernel producing an NQ × NKV score matrix, row-sum normalization into attention weights, and a weighted sum of values, most commonly with the scaled-exponential (softmax) kernel and extended with parallel multi-heads combined by a learned output matrix.
## Key points
- In the chatGPT example, the NQ rows of Q are the tokens of the last question while the NKV rows of K and V are every token of the complete conversation, all embedded from the same token embedding X in this self-attention case.
- Key and value inputs are generally shared as two embeddings of the same "object" while the query can be another object, e.g. decoder cross-attention where keys/values are source-language tokens and queries are predicted target-language tokens.
- Streaming attention means that when a new question arrives only the new query vectors need computing if stored key/value vectors are reused [Han+25].
- Learned projections are `Q = X^Q W^Q ∈ R^{NQ × dQK}`, `K = X^K W^K ∈ R^{NKV × dQK}`, `V = X^V W^V ∈ R^{NKV × dV}`, with `W^Q, W^K ∈ R^{din × dQK}` and `W^V ∈ R^{din × dout}`; dQK and dV can differ in theory but are often equal.
- Scores are `A[i,j] = κ(Q[i,:], K[j,:])`, often `κ(v,w) = fκ(<v,w>)`; normalization uses the diagonal `Z[i,i] = Σ_j κ(Q[i,:],K[j,:])`, the weights `Z^{-1} A`, and the output `Y = Z^{-1} A V ∈ R^{NQ × dout}` with `dout = dV`.
- The standard kernel is the scaled exponential `κ(v,w) = exp(<v,w> / sqrt(dQK))` [Vas+17], so `A = exp(QK^T / sqrt(dQK))` element-wise and each row `(Z^{-1}A)[i,:] = σ(Q[i,:]K^T / sqrt(dQK))`; scaling exists because i.i.d. zero-mean unit-variance entries give `<v,w>` variance dQK.
- Multi-head attention stacks Nheads heads of common output dim dhead (`W_h^V ∈ R^{din × dhead}`, generally dQK = dhead), each with `Y_h = Z_h^{-1} A_h V_h ∈ R^{NQ × dhead}`, then `Y = concatcol(Y_h) W^O` with learned `W^O ∈ R^{Nheads·dhead × dout}`.
- An encoder layer's self-attention has `X^Q = X^K = X^V` from the previous layer, and layer normalization maps `x ∈ R^d` to mean-0 variance-1 `x̃ = (x − μ)/sqrt(σ² + ε)` then `y = γ ⊙ x̃ + β` with trainable gain γ and shift β.
---
## Query, key, and value inputs
**Covers:** pp. 3–4, chat/cross-attention examples and streaming attention

| Symbol | Meaning in chunk |
|---|---|
| NQ | Number of query tokens / rows of Q (e.g. tokens in the last question) |
| NKV | Number of key/value tokens / rows of K, V (e.g. every token of the complete conversation) |
| X | Shared token embedding in chat self-attention (Figure 2 in source) |

- "Example: In the context of a conversation with chatGPT, the NQ query vectors, given by the rows of Q, would correspond to the NQ tokens in the last question asked to the model while the NKV key, encoded in the rows of K, and value vectors, encoded in the rows of V, would correspond to every token of the complete conversation."
- "While in general the key and value vectors can be embedded from different sources for the same token, in the context of a chat, they would correspond to the same input vector, the embedding X of the associated token as in the Figure 2."
- "Furthermore, note that in general, the key and value inputs will be shared as they generally correspond to two embeddings of the same 'object', while the query key can correspond to another object."
- Cross-attention example: "as we shall see in the cross-attention module of the decoder of the original Transformer, the key and value vectors correspond to the tokens of a sentence in one language, while the query vectors correspond to the predicted tokens of the translation of the sentence in another language."
- "For GPT models, such as chatGPT, the attention mechanism's inputs all come from the same source."
- "The only difference in the query and key/value vectors arises from the fact that when a new question is asked to the model, only the new query vectors from the question need to be calculated if the key/value vectors from the discussion have been stored; this is known as streaming attention [Han+25]."

## Linear embeddings
**Covers:** p. 3–4, construction of Q, K, V

- "The first step of the attention mechanism is to construct embeddings by applying a linear transformation to the query, key, and value input vectors."
- Weights: `W^Q ∈ R^{din × dQK}`, `W^K ∈ R^{din × dQK}`, `W^V ∈ R^{din × dout}` "where dQK and dV are the shared dimensions for the query and key embeddings and the value embedding dimension respectively, while these dimensions can be different in theory, in practice they are often equal to one another."
- `Q = X^Q W^Q ∈ R^{NQ × dQK}`, `K = X^K W^K ∈ R^{NKV × dQK}`, `V = X^V W^V ∈ R^{NKV × dV}`.

## Scores, normalization, and output
**Covers:** p. 4, kernel κ, matrices A, Z, Y

- "The similarity metric is usually given in the form of a kernel κ : R^{dQK} × R^{dQK} → R which allows to obtain the attention scores for each tuple (i,j) ∈ ⟦1,NQ⟧ × ⟦1,NKV⟧ of the NQ query and NKV key/value indices"
- `A = (κ(Q[i,:], K[j,:]))_{1≤i≤NQ, 1≤j≤NKV} ∈ R^{NQ × NKV}`, where "we denote by B[i,:] the i-th row vector of the matrix B."
- "Note that the kernel will often be of the form κ(v,w) = fκ(⟨v,w⟩), for a given function fκ : R → R" and "the element-wise application of fκ to a matrix M will be denoted as fκ(M)."
- "As we wish to emulate a probability distribution on the set of key/value inputs for a given query, a normalization step is required; the normalization coefficients are obtained as the inverse of the diagonal matrix Z ∈ R^{NQ × NQ}, whose non-zero elements are the sum of the rows of A", i.e. `Z[i,i] = Σ_{1≤j≤NKV} κ(Q[i,:],K[j,:])`.
- "Normalized attention scores, i.e., the product Z^{−1} A, are known in the literature as attention weights."
- "The final output of the attention mechanism is then given by Y = Z^{−1} A V ∈ R^{NQ × dout}."
- "Note that the output dimension of the attention mechanism is given by the value dimension, i.e. dout = dV."

## Scaled-exponential kernel and softmax
**Covers:** p. 4, most common kernel [Vas+17]

- "The most common kernel is the scaled exponential kernel used in the original Transformer [Vas+17] given, for any v,w ∈ R^{dQK}, by κ(v,w) = exp(⟨v,w⟩ / sqrt(dQK))."
- Origin: "It originates from the fact that if the entries of v and w come from an i.i.d. distribution with mean zero and variance 1, then ⟨v,w⟩ has variance dQK. Hence, the denominator rescales the scalar product so that its variance is 1."
- "Given the matrices Q and K, the attention scores can be obtained as A = exp(QK^T / sqrt(dQK)), where the exponential is applied element-wise."
- "The attention weights in this context are equal to the softmax function, σ : R^N → R^N, applied to the query-key scalar product", defined in the chunk as `σ : x ↦ (1/Σ_ℓ exp(x_ℓ)) (exp(x_1) ... exp(x_N))`.
- Hence "for any i ∈ {1,...,NQ}, (Z^{−1} A)[i,:] = σ(Q[i,:]K^T / sqrt(dQK))."

## Multi-headed attention
**Covers:** pp. 4–5, Section 2.2

- Purpose: "In order to allow the attention mechanism to focus on more types of semantic information, multiple parallel attention heads can be used on the same input vectors."
- "The simplest way to do so is to consider stacked single attention heads with the constraint that they must all have the same output dimension dhead, i.e. for any h ∈ ⟦1,Nheads⟧, W_h^V ∈ R^{din × dhead}."
- "Let Nheads ∈ N∗ be the number of attention heads, for any h ∈ ⟦1,Nheads⟧, we denote by W_h^Q, W_h^K and W_h^V the query, key and value embedding matrices associated to the h-th head."
- Per head: `A_h = (κ(Q_h[i,:], K_h[j,:])) = fκ(Q_h K_h^T)` with `Q_h = X^Q W_h^Q ∈ R^{NQ × dQK}`, `K_h = X^K W_h^K ∈ R^{NKV × dQK}`, κ applied element-wise; "in general dQK = dhead for each head h."
- `V_h = X^V W_h^V`, `Z_h = diag(Σ_j κ(Q_h[i,:], K_h[j,:]))`, and "The output of each attention head can then be obtained as Y_h = Z_h^{−1} A_h V_h ∈ R^{NQ × dhead}."
- Combination: "the output of the multi-headed attention mechanism is combined into a single output Y ∈ R^{NQ × dout} through a linear application W^O ∈ R^{Nheads·dhead × dout}, which is trained, as Y = concatcol(Y_h) W^O", where `concatcol(Y_h) = (Y_1 ··· Y_Nheads) ∈ R^{NQ × Nheads·dhead}`.

## Transformer architecture lead-in: encoder layer start
**Covers:** p. 5, Sections 3–3.1.1 (as present in this chunk)

- "In natural language processing, a common method used for machine translation of one language to another is the use of an encoder-decoder architecture to first encode an input sentence in the first language into an intermediary state and then use a decoder to transform this intermediary state into the equivalent sentence in the second language." (Figure 4: Sequence-to-Sequence Translation: Sentence in language 1 → Encoder → Intermediate state → Decoder → Sentence in language 2.)
- "The original Transformer model [Vas+17] was based on such a system."
- "The encoder is composed of a series of NL layers of encoder layers." (Figure 5 in source shows multi-headed attention, layer norm, feed-forward, layer norm with skip connections.)
- "1. Multi-headed self-attention sublayer: This sublayer consists in a multi-headed attention mechanism exactly as described in subsection 2.2. The self part in the name refers to the fact that both its query and key/value input vectors are from the same input, i.e. we have X^Q = X^K = X^V. In Figure 5 this corresponds to the fact that the three input arrows originate from the previous layer."
- "2. Layer normalization sublayer: Given the input x ∈ R^d to a layer, layer normalization [BKH16] constructs a vector x̃ = (x − μ)/sqrt(σ² + ε) of mean 0 and variance 1, where μ = (1/d) Σ_i x_i is the input vector's mean and σ = sqrt((1/d) Σ_i (x_i − μ)²) is its standard deviation. It outputs y = γ ⊙ x̃ + β, where γ, β ∈ R^d are known as the gain and shift and correspond to trainable parameters that rescale the variance and mean of the output to a fixed value and we denote by ⊙ the Hadamard or term-wise product." (Chunk ends mid-sentence after this definition.)
