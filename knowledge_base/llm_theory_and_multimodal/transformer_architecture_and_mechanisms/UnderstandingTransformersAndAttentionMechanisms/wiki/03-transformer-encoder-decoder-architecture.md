> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Transformer Encoder-Decoder Architecture
**In one sentence:** Each Transformer layer combines attention with a position-wise feed-forward sublayer y = f(Wx + b), skip connections, and layer normalization, and stacks these into encoder layers plus decoder layers that add masked causal self-attention and encoder-fed cross-attention, with encoder-only (BERT) and decoder-only (GPT) variants for different tasks.
## Key points
- The feed-forward sublayer is the basic neural-network building block y = f(Wx + b) with weight matrix W in R^{d×d'} and bias b in R^d, using a ReLU-family nonlinearity, with parametric Gated Linear Unit (GLU) variants favored in state-of-the-art models.
- Skip connections add a sublayer's input to its output (the under-component arrows in Figure 5), preserving information flow and reducing the vanishing-gradient problem in deep networks.
- The original architecture uses Post-Layer Normalization; the Pre-Layer Normalization alternative applies layer norm before the attention sublayer so skip connections are not normalized and gradients "skip through unscathed", trading performance for easier training, while models like Gemma 3 use both.
- Layer normalization is often replaced by RMS-Normalization, which only rescales the input by its root-mean-squared norm without recentering or adding a bias.
- Decoder layers differ from encoder layers in two ways: masked causal self-attention that hides future tokens, and a cross-attention sublayer whose key/value inputs come from the final encoder state.
- Causal masked attention restricts each query i to keys j ≤ i, implemented either by adding a mask M (0 if j in S_i, −∞ otherwise for softmax) to QK^T before the kernel, A = κ(QK^T + M), or by zeroing masked entries after the kernel, A = κ(QK^T) ⊙ M_f.
- Cross-attention and shared embedding spaces are at the root of modern multimodal LLMs, sharing embedding subspaces between texts and images through attention or direct scalar products.
- Task variants split into encoder-only architectures such as BERT for extraction/classification (token or sentence classification, pretrained by masked text completion) and decoder-only architectures such as GPT for generative next-token prediction, with pretraining on large data followed by fine-tuning with a different output head on smaller datasets.
---
## Feed-forward sublayer
**Covers:** Section 3, item 3 (feed-forward sublayer)

> "It is the basic building block of neural networks, it outputs y = f (W x + b) where f is a nonlinear function, W ∈ R^{d×d'} is the weight matrix of the sublayer and b ∈ R^d is the bias vector, where d' is the dimension of the output of the layer."

- In general the nonlinear function f is a variant of the Rectified Linear Unit (ReLU) family.
- Recently, parametric Gated Linear Unit (GLU) variants have been favored in state-of-the-art models.

## Skip connections
**Covers:** Section 3, item 4 (skip connections, Figure 5)

> "Represented by the arrows that go under the components in Figure 5, skip connections consist in adding to the output of a sublayer its input. They allow the preservation of the flow of information through the neural network and reduces the problem of vanishing gradients which arises in deep neural networks."

## Layer normalization: post-layer vs pre-layer, RMSNorm
**Covers:** Remark on Figure 5 vs Figure 7; Gemma 3, RMS-Normalization

- Figure 5 shows the original Transformer architecture (Post-Layer Normalization).
- The alternative "consists in applying the layer normalization before the attention sublayer and is shown in Figure 7."
- Pre-Layer Normalization reduces vanishing gradients and allows easier training "but at the cost of performance".
- "Note how the skip connections are not normalized in this architecture and thus allow the gradients to skip through unscathed."
- "Recently, state-of-the-art large language models such as Gemma 3, have made use of both Pre-Layer and Post-Layer Normalization."
- Layer normalization "has often been replaced with the less computationally intensive RMS-Normalization procedure which consists in only rescaling the input with respect to its Root-mean-squared norm without recentering or adding a bias."

## Decoder layers: masked causal self-attention
**Covers:** Section 3.2, Figures 6 and 8; masked and causal attention

- Decoder layers have two differences from encoder layers (Figure 6): (1) masked causal self-attention restricting queries from seeing key vectors of future tokens, and (2) a cross-attention sublayer whose key/value vectors come from the final encoder state, not the decoder state.
- Motivation: "As the decoders construct the new sentence token by token, the self-attention mechanism that produces the token at step t is not able to take into account the key-value vectors of tokens that will be created afterwards, hence, for consistency, a mask is applied to the attention to limit its vision of the tokens that come afterwards."
- Formal definition: for each 1 ≤ i ≤ N_Q, a subset S_i of key-value tokens defines the attention matrix A = (1_{j ∈ S_i} κ(Q[i,:], K[j,:])).
- Causal self-attention: "the query should only see itself and the tokens that have been defined before itself, i.e. S_i = {j, j ≤ i}", so A = (1_{j ≤ i} κ(Q[i,:], K[j,:])).
- Mask-before-kernel form: M_{ij} = 0 if j ∈ S_i, ∅_κ otherwise (∅_κ = −∞ for the exponential kernel); "In the case of softmax attention, masked terms are given the value −∞ so as to be attributed a zero probability after the exponential kernel function"; then A = κ(QK^T + M).
- Mask-after-kernel form: with M_f entries 1_{S_i}(j), A = κ(QK^T) ⊙ M_f.

## Decoder layers: cross-attention
**Covers:** Section 3.2, Figures 6 and 8; cross-attention and multimodal remark

- "The second architectural difference in the decoder layers is that they use the encoder's output ... as the input of a second attention sublayer, which allows the decoder to relate its output sentence to the information contained in the original input."
- "To do so, the intermediate state is used as the key and value inputs, X^K and X^V, of a multi-headed attention sublayer as shown in Figure 6."
- Remark: "Cross-attention, or more generally, shared embedding spaces are at the root of modern multimodal LLMs in which embedding subspaces can be shared through attention, or directly through a scalar product in the embedding space, between texts and images."

## The full Transformer and its variants
**Covers:** Section 3.3, Figures 8 and 9; encoder-only vs decoder-only, pretraining and fine-tuning

- "The complete Transformer architecture, as can be seen in Figure 8, is modelled for, and trained on, the task of machine translation and is at the origin of most LLMs today, albeit with several modifications."
- Two main groups: "Encoder-only architectures such as BERT (Bidirectional Encoder Representation from Transformers), more suited for tasks requiring the extraction of information from text such as token or sentence classification and Decoder-only architectures such as GPT (Generative Pre-Trained Transformers), suited to generative tasks such as next-token prediction for text generation" (Figure 9 shows the GPT architecture).
- Current trend: "pretraining such models on tasks that require an understanding of the inherent structure of the text and with a huge amounts of available data, such as next-token prediction for the GPT architecture ... and masked text completion for Bert, and using the pretrained weights as an initialization for a fine-tuning a model with the same weights but a different output head for other tasks using smaller datasets."
- Figure 8 includes the next-token prediction head (Linear + Softmax producing the next token in the output sentence); Figure 9 shows the GPT decoder with masked multi-head attention, layer norms, feed-forward sublayer, and the linear/softmax prediction head.
