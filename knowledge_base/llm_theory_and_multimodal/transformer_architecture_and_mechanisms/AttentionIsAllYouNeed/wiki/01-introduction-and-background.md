> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Introduction and Background: the Transformer proposal
**In one sentence:** The paper proposes the Transformer, a sequence-transduction architecture based solely on attention with no recurrence or convolution, that is more parallelizable and faster to train while achieving state-of-the-art translation quality.
## Key points
- Dominant sequence-transduction models use complex recurrent or convolutional encoder-decoder networks, with the best also adding an attention connection between encoder and decoder.
- Recurrent models factor computation along symbol positions with hidden states `h_t` from `h_{t-1}` and input at `t`, whose sequential nature precludes parallelization within examples and is critical at longer lengths under memory-limited batching.
- The Transformer dispenses with recurrence and convolutions entirely, relying solely on attention mechanisms to draw global dependencies between input and output.
- Reported results: 28.4 BLEU on WMT 2014 English-to-German (over 2 BLEU above existing best including ensembles); 41.8 BLEU single-model state-of-the-art on WMT 2014 English-to-French after 3.5 days on eight GPUs.
- Training cost claim: new state of the art in translation quality after as little as twelve hours on eight P100 GPUs, a small fraction of prior best-model training costs.
- Generalization claim: the Transformer applies successfully to English constituency parsing with both large and limited training data.
- Background contrast: ConvS2S relates distant positions with operations growing linearly with distance and ByteNet logarithmically, making distant dependencies harder to learn; the Transformer reduces this to a constant number of operations at the cost of reduced effective resolution from averaging attention-weighted positions, counteracted with Multi-Head Attention (§3.2).
- Self-attention (intra-attention) relates positions of a single sequence to compute its representation and was already successful in reading comprehension, abstractive summarization, textual entailment, and task-independent sentence representations; end-to-end memory networks use recurrent attention instead of sequence-aligned recurrence.
---
## Paper header and attribution
**Covers:** Reproduction notice through author list, affiliation footnotes, and venue line

> "Attention Is All You Need reproduce the tables and figures in this paper solely for use in journalistic or scholarly works."

- Title: "Attention Is All You Need"; arXiv:1706.03762v7 [cs.CL] 2 Aug 2023.
- Authors: Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin (∗ equal contribution, listing order random).
- Affiliations: Google Brain, Google Research, University of Toronto (Gomez); footnotes: Gomez work performed while at Google Brain, Polosukhin while at Google Research.
- Contribution note (verbatim summary): Jakob proposed replacing RNNs with self-attention; Ashish with Illia designed/implemented first Transformer models; Noam proposed scaled dot-product attention, multi-head attention, and parameter-free position representation; Niki designed/implemented/tuned/evaluated model variants; Llion worked on variants, initial codebase, efficient inference and visualizations; Lukasz and Aidan designed/implemented tensor2tensor.
- Venue: 31st Conference on Neural Information Processing Systems (NIPS 2017), Long Beach, CA, USA.

## Abstract
**Covers:** Abstract text

Verbatim core claim:

> "We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely."

| Claim | Exact value / wording |
|---|---|
| WMT 2014 English-to-German | 28.4 BLEU, improving over existing best including ensembles by over 2 BLEU |
| WMT 2014 English-to-French | 41.8 BLEU single-model state-of-the-art after 3.5 days on eight GPUs |
| Generalization | English constituency parsing with large and limited training data |

## 1 Introduction
**Covers:** §1 Introduction

- Status quo: RNNs, LSTM [13] and GRU [7] firmly established as state of the art for sequence modeling/transduction (language modeling, machine translation [35, 2, 5]); ongoing work pushes recurrent LMs and encoder-decoder architectures [38, 24, 15].
- Mechanism of recurrence: hidden states `h_t` as function of `h_{t-1}` and position-`t` input; sequential nature precludes within-example parallelization, critical at longer lengths as memory limits cross-example batching; factorization tricks [21] and conditional computation [32] help efficiency but the sequential constraint remains.
- Attention role: integral part of sequence models, modeling dependencies regardless of input/output distance [2, 19], but in all but a few cases [27] used with a recurrent network.
- Proposal (verbatim): "In this work we propose the Transformer, a model architecture eschewing recurrence and instead relying entirely on an attention mechanism to draw global dependencies between input and output."
- Efficiency claim: significantly more parallelization; new state of the art in translation quality after as little as twelve hours on eight P100 GPUs.

## 2 Background
**Covers:** §2 Background

- Convolutional alternatives (Extended Neural GPU [16], ByteNet [18], ConvS2S [9]) compute hidden representations in parallel for all positions; operations to relate two arbitrary positions grow linearly (ConvS2S) or logarithmically (ByteNet) with distance, making distant dependencies harder to learn [12].
- Transformer contrast: constant number of operations, at cost of reduced effective resolution from averaging attention-weighted positions, counteracted with Multi-Head Attention (§3.2).
- Self-attention / intra-attention: relates different positions of a single sequence to compute its representation; used in reading comprehension, abstractive summarization, textual entailment, task-independent sentence representations [4, 27, 28, 22].
- End-to-end memory networks: recurrent attention instead of sequence-aligned recurrence; strong on simple-language QA and LM tasks [34].
- Novelty claim (verbatim): "To the best of our knowledge, however, the Transformer is the first transduction model relying entirely on self-attention to compute representations of its input and output without using sequence-aligned RNNs or convolution."

## 3 Model Architecture (opening) and 3.1 Encoder and Decoder Stacks
**Covers:** §3 opening through §3.1, Figure 1 reference

- Standard frame: encoder maps `(x1, ..., xn)` to continuous `z = (z1, ..., zn)`; decoder generates `(y1, ..., ym)` one element at a time, auto-regressive [10], consuming prior symbols as input.
- Transformer follows this with stacked self-attention and point-wise fully connected layers for encoder and decoder (Figure 1, left/right halves).
- Encoder: stack of N = 6 identical layers; each has multi-head self-attention then position-wise feed-forward; residual connection around each sub-layer followed by layer normalization: output `LayerNorm(x + Sublayer(x))`; all sub-layers and embeddings output dimension `dmodel = 512`.
- Decoder: stack of N = 6 identical layers; adds third sub-layer per layer performing multi-head attention over encoder-stack output; same residual + layer-norm pattern; decoder self-attention modified (masking) to prevent attending to subsequent positions, with output embeddings offset by one position so position-`i` predictions depend only on outputs at positions less than `i`.

## 3.2 Attention (opening)
**Covers:** §3.2 opening definition and Figure 2 caption

- Definition (verbatim start): "An attention function can be described as mapping a query and a set of key-value pairs to an output, where the query, keys, values, and output are all vectors. The output is computed as a weighted sum of the values, where the weight assigned to each value is computed by a compatibility function of the query with the corresponding key."
- Figure 2 caption (verbatim): "(left) Scaled Dot-Product Attention. (right) Multi-Head Attention consists of several attention layers running in parallel."
