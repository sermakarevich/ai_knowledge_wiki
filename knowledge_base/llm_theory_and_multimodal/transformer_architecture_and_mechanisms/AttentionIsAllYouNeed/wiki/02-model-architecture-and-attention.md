> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Model Architecture and Attention

**In one sentence:** The chunk defines scaled dot-product attention with 1/√dₖ scaling, expands it into 8-head multi-head attention (dₖ=dᵥ=64), applies it in three encoder/decoder configurations, and adds position-wise feed-forward networks, shared embeddings, sinusoidal positional encodings, and a self-attention-versus-recurrent/convolutional complexity comparison.

## Key points

- Scaled dot-product attention takes queries and keys of dimension dₖ and values of dimension dᵥ, computes query–key dot products, divides by √dₖ, and applies softmax to weight the values.
- In matrix form, `Attention(Q, K, V) = softmax(QKᵀ / √dₖ)V` (equation 1), with queries packed into Q and keys/values packed into K and V.
- Dot-product attention is theoretically similar to additive attention but faster and more space-efficient via optimized matrix multiplication; for small dₖ they perform similarly, while additive attention outperforms unscaled dot-product for larger dₖ.
- The scaling counters large dot products at large dₖ pushing softmax into extremely small-gradient regions; under independent mean-0 variance-1 components, q·k has mean 0 and variance dₖ.
- Multi-head attention uses h = 8 parallel heads with dₖ = dᵥ = d_model/h = 64, concatenating dᵥ-dimensional head outputs and re-projecting, keeping total cost similar to single-head full-dimensionality attention while jointly attending to different representation subspaces.
- The Transformer uses multi-head attention three ways: encoder–decoder attention, encoder self-attention, and masked decoder self-attention with illegal softmax inputs set to −∞ to preserve the auto-regressive property.
- Each layer adds a position-wise network `FFN(x) = max(0, xW₁ + b₁)W₂ + b₂` with d_model = 512 and inner size d_ff = 2048, plus shared embedding/softmax weights (embeddings scaled by √d_model) and sinusoidal positional encodings summable with d_model-dimensional embeddings.
- A self-attention layer connects all positions with O(1) sequential operations and O(1) maximum path length at O(n²·d) complexity, beating recurrent layers on speed when n < d and on path length versus recurrent O(n) and convolutional O(logₖ(n))/O(n/k) stacks.

---

## 3.2.1 Scaled Dot-Product Attention

**Covers:** Section 3.2.1 (equation 1, Figure 2 reference)

> "We call our particular attention 'Scaled Dot-Product Attention' (Figure 2)."

- Input: queries and keys of dimension dₖ, values of dimension dᵥ.
- Mechanism: "We compute the dot products of the query with all keys, divide each by √dₖ, and apply a softmax function to obtain the weights on the values."
- Batched form: "we compute the attention function on a set of queries simultaneously, packed together into a matrix Q. The keys and values are also packed together into matrices K and V."
- Equation (1): `Attention(Q, K, V) = softmax(QKᵀ / √dₖ)V`.
- "The two most commonly used attention functions are additive attention [2], and dot-product (multiplicative) attention."
- "Dot-product attention is identical to our algorithm, except for the scaling factor of 1/√dₖ."
- "Additive attention computes the compatibility function using a feed-forward network with a single hidden layer."
- "While the two are similar in theoretical complexity, dot-product attention is much faster and more space-efficient in practice, since it can be implemented using highly optimized matrix multiplication code."
- "While for small values of dₖ the two mechanisms perform similarly, additive attention outperforms dot product attention without scaling for larger values of dₖ [3]."
- "We suspect that for large values of dₖ, the dot products grow large in magnitude, pushing the softmax function into regions where it has extremely small gradients. To counteract this effect, we scale the dot products by 1/√dₖ."
- Footnote justification: "assume that the components of q and k are independent random variables with mean 0 and variance 1. Then their dot product ... has mean 0 and variance dₖ."

## 3.2.2 Multi-Head Attention

**Covers:** Section 3.2.2 (Figure 2 reference)

- "Instead of performing a single attention function with d_model-dimensional keys, values and queries, we found it beneficial to linearly project the queries, keys and values h times with different, learned linear projections to dₖ, dₖ and dᵥ dimensions, respectively."
- "On each of these projected versions of queries, keys and values we then perform the attention function in parallel, yielding dᵥ-dimensional output values. These are concatenated and once again projected, resulting in the final values."
- "Multi-head attention allows the model to jointly attend to information from different representation subspaces at different positions. With a single attention head, averaging inhibits this."
- Formula: `MultiHead(Q, K, V) = Concat(head₁, ..., headₕ)Wᴼ` where `headᵢ = Attention(QWᵢ^Q, KWᵢ^K, VWᵢ^V)`.
- Projections: `Wᵢ^Q ∈ R^(d_model×dₖ)`, `Wᵢ^K ∈ R^(d_model×dₖ)`, `Wᵢ^V ∈ R^(d_model×dᵥ)`, `Wᴼ ∈ R^(hdᵥ×d_model)`.
- Exact numbers: "In this work we employ h = 8 parallel attention layers, or heads. For each of these we use dₖ = dᵥ = d_model/h = 64."
- "Due to the reduced dimension of each head, the total computational cost is similar to that of single-head attention with full dimensionality."

## 3.2.3 Applications of Attention in our Model

**Covers:** Section 3.2.3

"The Transformer uses multi-head attention in three different ways:"

- Encoder–decoder attention: "the queries come from the previous decoder layer, and the memory keys and values come from the output of the encoder. This allows every position in the decoder to attend over all positions in the input sequence. This mimics the typical encoder-decoder attention mechanisms in sequence-to-sequence models such as [38, 2, 9]."
- Encoder self-attention: "all of the keys, values and queries come from the same place, in this case, the output of the previous layer in the encoder. Each position in the encoder can attend to all positions in the previous layer of the encoder."
- Decoder self-attention: "allow each position in the decoder to attend to all positions in the decoder up to and including that position. We need to prevent leftward information flow in the decoder to preserve the auto-regressive property. We implement this inside of scaled dot-product attention by masking out (setting to −∞) all values in the input of the softmax which correspond to illegal connections. See Figure 2."

## 3.3 Position-wise Feed-Forward Networks

**Covers:** Section 3.3 (equation 2)

- "each of the layers in our encoder and decoder contains a fully connected feed-forward network, which is applied to each position separately and identically."
- "This consists of two linear transformations with a ReLU activation in between."
- Equation (2): `FFN(x) = max(0, xW₁ + b₁)W₂ + b₂`.
- "While the linear transformations are the same across different positions, they use different parameters from layer to layer."
- "Another way of describing this is as two convolutions with kernel size 1."
- Exact numbers: "The dimensionality of input and output is d_model = 512, and the inner-layer has dimensionality d_ff = 2048."

## 3.4 Embeddings and Softmax

**Covers:** Section 3.4

- "we use learned embeddings to convert the input tokens and output tokens to vectors of dimension d_model."
- "We also use the usual learned linear transformation and softmax function to convert the decoder output to predicted next-token probabilities."
- "In our model, we share the same weight matrix between the two embedding layers and the pre-softmax linear transformation, similar to [30]."
- "In the embedding layers, we multiply those weights by √d_model."

## 3.5 Positional Encoding and Table 1

**Covers:** Sections 3.5 and Table 1

- "Since our model contains no recurrence and no convolution, in order for the model to make use of the order of the sequence, we must inject some information about the relative or absolute position of the tokens in the sequence."
- "we add 'positional encodings' to the input embeddings at the bottoms of the encoder and decoder stacks."
- "The positional encodings have the same dimension d_model as the embeddings, so that the two can be summed."
- "In this work, we use sine and cosine functions of different frequencies: PE(pos,2i) = sin(pos/10000^(2i/d_model)), PE(pos,2i+1) = cos(pos/10000^(2i/d_model)), where pos is the position and i is the dimension."
- "each dimension of the positional encoding corresponds to a sinusoid. The wavelengths form a geometric progression from 2π to 10000 · 2π."
- "We chose this function because we hypothesized it would allow the model to easily learn to attend by relative positions, since for any fixed offset k, PE_(pos+k) can be represented as a linear function of PE_(pos)."
- "We also experimented with using learned positional embeddings [9] instead, and found that the two versions produced nearly identical results (see Table 3 row (E)). We chose the sinusoidal version because it may allow the model to extrapolate to sequence lengths longer than the ones encountered during training."

Table 1 — "Maximum path lengths, per-layer complexity and minimum number of sequential operations for different layer types. n is the sequence length, d is the representation dimension, k is the kernel size of convolutions and r the size of the neighborhood in restricted self-attention."

| Layer Type | Complexity per Layer | Sequential Operations | Maximum Path Length |
|---|---|---|---|
| Self-Attention | O(n² · d) | O(1) | O(1) |
| Recurrent | O(n · d²) | O(n) | O(n) |
| Convolutional | O(k · n · d²) | O(1) | O(logₖ(n)) |
| Self-Attention (restricted) | O(r · n · d) | O(1) | O(n/r) |

## 4 Why Self-Attention

**Covers:** Section 4 (through the interpretability note)

- Compares "self-attention layers to the recurrent and convolutional layers commonly used for mapping one variable-length sequence of symbol representations (x₁, ..., xₙ) to another sequence of equal length (z₁, ..., zₙ), with xᵢ, zᵢ ∈ Rᵈ."
- Three desiderata: "One is the total computational complexity per layer. Another is the amount of computation that can be parallelized, as measured by the minimum number of sequential operations required." Third: "the path length between long-range dependencies in the network."
- "Learning long-range dependencies is a key challenge in many sequence transduction tasks."
- "The shorter these paths between any combination of positions in the input and output sequences, the easier it is to learn long-range dependencies [12]."
- "a self-attention layer connects all positions with a constant number of sequentially executed operations, whereas a recurrent layer requires O(n) sequential operations."
- "self-attention layers are faster than recurrent layers when the sequence length n is smaller than the representation dimensionality d, which is most often the case with sentence representations used by state-of-the-art models in machine translations, such as word-piece [38] and byte-pair [31] representations."
- Restricted variant: "self-attention could be restricted to considering only a neighborhood of size r in the input sequence centered around the respective output position. This would increase the maximum path length to O(n/r). We plan to investigate this approach further in future work."
- "A single convolutional layer with kernel width k < n does not connect all pairs of input and output positions. Doing so requires a stack of O(n/k) convolutional layers in the case of contiguous kernels, or O(logₖ(n)) in the case of dilated convolutions [18]."
- "Convolutional layers are generally more expensive than recurrent layers, by a factor of k."
- "Separable convolutions [6], however, decrease the complexity considerably, to O(k · n · d + n · d²). Even with k = n, however, the complexity of a separable convolution is equal to the combination of a self-attention layer and a point-wise feed-forward layer, the approach we take in our model."
- "As side benefit, self-attention could yield more interpretable models. We inspect attention distributions from our models and present and discuss examples in the appendix. Not only do individual attention heads clearly learn to perform different tasks, many appear to exhibit behavior related to the syntactic and semantic structure of the sentences."

## 5 Training (header only in this chunk)

**Covers:** Section 5 opening line

- The chunk contains only the opener: "This section describes the training regime for our models." No training details are present in this chunk.

**Covers:** Sections 3.2.1–5 opening line (scaled dot-product attention through multi-head attention, attention applications, feed-forward networks, embeddings/softmax, positional encoding with Table 1, why self-attention, and the training-section header).
