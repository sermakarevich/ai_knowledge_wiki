[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Understanding Transformers and Attention
**In one sentence:** Modern NLP models convert text into token vectors via a vocabulary and trained embedding matrix and then let attention layers encode relations between tokens by returning query-matched combinations of key-associated values.
## Key points
- Attention-based NLP works on sequences of vectors, not raw character strings: text is split into successive sub-strings called tokens.
- The complete token set (vocabulary) must preserve enough semantic information for the task (e.g. next-token prediction needs finer tokenization than whole-sentence classification) while staying as small as possible to avoid diluting information and raising memory/compute cost.
- Tokenization varies by language and is often based on language structure; ideally it would encode morphemes, the smallest strings with inherent meaning.
- Given vocabulary T = (Ti) of NT distinct tokens, text becomes a sequence of vocabulary indices (the tokenization); an embedding matrix E in R^{NT x d} maps token Ti to its d-dimensional row vector Ei.
- Embedding matrices can be pretrained, specially obtained then fine-tuned, or — as in most modern LLMs — trained from scratch as model weights.
- Scale example: Llama 3 70b has vocabulary ~128k with embedding dimension 8192, while Gemma 3 27b has vocabulary ~262k with embedding dimension 5376 (described as relatively small open-source models).
- Positional or feature embeddings (e.g. sentence membership) can be added to token vectors to enrich semantics; some models such as DeBERTa or DeepSeek V2 treat positional encoding and token embedding separately via concatenation or by design.
- An attention layer works like a database of (key, value) tuples: for input vector x with query embedding q, the output is a linear combination of value embeddings weighted by a similarity metric between q and each token's key embedding.
---
## Abstract and context
**Covers:** Abstract (paper arXiv:2604.00965v1 [math.NA], 1 Apr 2026, Michel Fabrice Serret, Paul Scherrer Institute)

> "This document provides a brief introduction to the attention mechanism used in modern language models based on the Transformer architecture."

The paper states it will:

- illustrate how text is encoded as vectors and how attention processes these vectors to encode semantic information;
- describe Multi-Headed Attention, examine how the Transformer architecture is built, and look at some of its variants;
- give a glimpse at cost-reduction methods: KV caching, Grouped Query attention and Latent Attention.

It is aimed at the applied mathematics community and was written as an introductory presentation for the IPAM Research Collaboration Workshop "Randomized Numerical Linear Algebra" (RNLA), project: Randomization in Transformer models.

## 1. Introduction: tokenization, vocabulary, and embeddings
**Covers:** Section 1, Figures 1–2

Text is divided into successive sub-strings called tokens; Figure 1 shows a character tokenization of at most two characters for "The quick brown fox jumps over the lazy dog" (21 tokens: " Th", "e", " qu", "ic", "k", " br", "ow", "n", " fo", "x", " ju", "mp", "s", " ov", "er", " th", "e", " la", "zy", " do", "g").

Figure 2 illustrates word-based sentence embedding for the phrase "the lazy dog": tokens "the", "lazy", "dog" map to vocabulary indices 1, 3, 5 and then to the first, third, and fifth row vectors of the embedding matrix, stacked as the input matrix.

| Item | Detail from chunk |
|---|---|
| Vocabulary | Ordered set T = (Ti), NT distinct tokens |
| Tokenization | Sequence of indices into T for a given text |
| Embedding | Matrix E in R^{NT x d}, embedding dimension d in N*; token Ti -> i-th row Ei |
| Llama 3 70b | Vocab ~128k, embedding dim 8192 |
| Gemma 3 27b | Vocab ~262k, embedding dim 5376 |
| Separate position handling | DeBERTa [He+21] or DeepSeek V2 [Dee+24] |

Without loss of generality tokens can be taken to be words in what follows.

## 2. Attention mechanism: database analogy and layer setup
**Covers:** Section 2 intro + Section 2.1 opening (Figure 3)

Figure 3 shows an attention layer on the Figure 2 embeddings with a linear kernel for simplicity, i.e. for any x in R, f_kappa(x) = x: query embedding and key embedding go through dot products and kernel to attention scores (key–query similarity), normalized to attention weights (a distribution over key/value tokens), then a weighted sum of value embeddings gives the output — the sum of value vectors weighted by similarity of their key with the query.

> "Attention mechanisms, the building blocks of the Transformer architecture [Vas+17], allow encoding of semantic information between tokens through a database-like structure[Zha+24]."

Database analogy as stated: a database is a set of (key, value) tuples (k, v) such that query q returns the value v whose key equals the query, q = k. Analogously, with X in R^{NKV x d_in} the set of NKV embedded tokens of dimension d_in, each token x' in X contributes its value embedding weighted by similarity of its key embedding k' to the query embedding q of input vector x.

Attention modules are used as layers, sequentially interweaved with other layer types to construct the language model.

Formal setup (opening of Section 2.1, truncated in chunk): given matrix X^Q in R^{NQ x d_in} of NQ input query vectors, and matrices X^K in R^{NKV x d_in} and X^V in R^{NKV x d_in} of NKV input key and value vectors, with respective dimensions; for simplicity, since query, key and value inputs come from the same embeddings in most cases, d^Q_in = d^K_in = d^V_in = d_in. (The chunk ends mid-sentence here.)
