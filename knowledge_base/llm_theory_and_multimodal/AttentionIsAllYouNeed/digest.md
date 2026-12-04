> [[index|Wiki]] | [[summary|Summary]]
# Attention Is All You Need — Digest

## 1. [[wiki/01-introduction-and-background|Introduction and Background: the Transformer proposal]]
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

## 2. [[wiki/02-model-architecture-and-attention|Model Architecture and Attention]]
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

## 3. [[wiki/03-training-setup-and-results|Training Setup and Results]]
**In one sentence:** The Transformer is trained on WMT 2014 English-German (4.5M pairs) and English-French (36M sentences) with length-batched ~25K-token batches on 8×P100 GPUs using Adam with 4000-step warmup plus residual dropout and label smoothing, and the resulting base and big models set new BLEU records at a fraction of prior training cost while ablations and parsing experiments support the design choices.
## Key points
- Training data: WMT 2014 English-German with about 4.5 million sentence pairs encoded by byte-pair encoding with a shared source-target vocabulary of about 37000 tokens; English-French uses the larger WMT 2014 set of 36M sentences with a 32000 word-piece vocabulary.
- Batching: sentence pairs are batched by approximate sequence length, with each training batch containing approximately 25000 source tokens and 25000 target tokens.
- Hardware and schedule: one machine with 8 NVIDIA P100 GPUs; base models take about 0.4 seconds per step for 100,000 steps (12 hours), while big models take 1.0 seconds per step for 300,000 steps (3.5 days).
- Optimizer: Adam with β1 = 0.9, β2 = 0.98 and ϵ = 10−9, with learning rate increased linearly for the first warmup_steps = 4000 steps and decreased thereafter proportionally to the inverse square root of the step number per Eq. (3).
- Regularization: residual dropout (Pdrop = 0.1 for the base model) applied to each sub-layer output before the add-and-normalize step and to embedding-plus-positional-encoding sums in both stacks, plus label smoothing with ϵ_ls = 0.1 that "hurts perplexity, as the model learns to be more unsure, but improves accuracy and BLEU score."
- Translation results: big model reaches 28.4 BLEU on WMT 2014 English-to-German newstest2014 (over 2.0 BLEU above the best prior models including ensembles) and 41.0 BLEU in text / 41.8 in Table 2 on English-to-French, with base at 27.3/38.1, using beam size 4, length penalty α = 0.6, checkpoint averaging, and FLOPs estimated from training time × GPUs × sustained single-precision capacity.
- Variations and parsing: single-head attention is 0.9 BLEU worse than the best head setting while too many heads also hurt, reducing key size dk hurts quality, bigger models are better and dropout prevents over-fitting, sinusoidal versus learned positional encodings give nearly identical results, and a 4-layer transformer scores 91.3 F1 WSJ-only and 92.7 F1 semi-supervised on WSJ Section 23.

## 4. [[wiki/04-parsing-experiments-and-conclusion|Parsing Experiments and Conclusion]]
**In one sentence:** The Transformer generalizes to English constituency parsing with minimal task-specific tuning — beating all prior models except the Recurrent Neural Network Grammar — and the authors conclude it is the first fully attentional sequence-transduction model, faster to train and state-of-the-art on translation, with code released and future work aimed at other modalities and less sequential generation.
## Key points
- Constituency parsing used maximum output length of input length + 300, beam size 21, and α = 0.3 for both the WSJ-only and semi-supervised settings.
- Despite the lack of task-specific tuning, results in Table 4 are described as surprisingly well, better than all previously reported models except the Recurrent Neural Network Grammar [8].
- Unlike RNN sequence-to-sequence models [37], the Transformer outperforms the BerkeleyParser [29] even when training only on the WSJ training set of 40K sentences.
- The conclusion presents the Transformer as the first sequence transduction model based entirely on attention, replacing recurrent layers in encoder-decoder architectures with multi-headed self-attention.
- For translation, the Transformer trains significantly faster than recurrent- or convolutional-based architectures and reaches a new state of the art on both WMT 2014 English-to-German and English-to-French; on English-to-German the best model outperforms even all previously reported ensembles.
- Planned future work: extend the Transformer to input/output modalities other than text, investigate local restricted attention for large inputs/outputs such as images, audio, and video, and make generation less sequential.
- Training/evaluation code is available at https://github.com/tensorflow/tensor2tensor, with acknowledgements to Nal Kalchbrenner and Stephan Gouws.

## 5. [[wiki/05-attention-visualizations|Attention Visualizations (Figures 3–5, Layer 5 of 6)]]
**In one sentence:** This chunk preserves only the captions and fragmented figure text for Figures 3–5, showing encoder self-attention in layer 5 of 6 handling a long-distance dependency, apparent anaphora resolution, and sentence-structure-related behaviour, while the surrounding body text is garbled OCR tokens and cannot be used.
## Key points
- Figure 3 is an example of the attention mechanism following long-distance dependencies in the encoder self-attention in layer 5 of 6.
- In Figure 3, many of the attention heads attend to a distant dependency of the verb 'making', completing the phrase 'making...more difficult', with attentions shown only for the word 'making' and different colors representing different heads.
- Figure 4 shows two attention heads, also in layer 5 of 6, apparently involved in anaphora resolution.
- In Figure 4, the top panel gives full attentions for head 5 and the bottom panel gives isolated attentions from just the word 'its' for attention heads 5 and 6, with the note that the attentions are very sharp for this word.
- Figure 5 states that many of the attention heads exhibit behaviour that seems related to the structure of the sentence, giving two such examples from two different heads from the encoder self-attention.
- The repeated figure-internal token sequence ("The Law will never be perfect, but its application should be just — this is what we are missing, in my opinion. <EOS> <pad>") is figure/grid text, not a claim of the paper.
- Outside the three figure captions, the chunk body is garbled single-token OCR layout (e.g. "It . that <EOS> this of", "making process <pad>", "laws", "American registration", "spirit", "voting", "passed", "2009", "majority", "governments", "difficult") plus printed page numbers 13, 14, 15, and carries no usable argument.

## 6. [[wiki/06-appendix-remaining-fragments|Appendix remaining fragments (garbled chunk)]]
**In one sentence:** This chunk is garbled extraction noise with no recoverable argument, containing only repeated stray tokens and one fragment sentence about attention heads at layer 5 of 6.
## Key points
- The chunk carries no coherent argument and supports no factual claims beyond its own garbled state.
- Its body consists almost entirely of repeated tokens ("we", "are", "missing", "in", "my", "opinion", ".", "<EOS>", "<pad>") rather than sentences.
- The only intelligible sentence fragment is "at layer 5 of 6. The heads clearly learned to perform different tasks."
- That fragment has no surrounding context in the chunk, so no model, figure, head count, or task can be attributed from this chunk alone.
- No numbers, tables, mechanisms, or verbatim citable claims beyond the single fragment above are present in the chunk.
- Per the no-invention rule, this page records the chunk as-is instead of reconstructing any appendix content.

## The argument in five moves
1. Recurrence is the bottleneck: sequential symbol-by-symbol computation precludes parallelization and makes long-range dependencies hard, motivating an architecture with no recurrence or convolution.
2. The Transformer replaces recurrence with stacked multi-head self-attention plus position-wise feed-forward layers, sinusoidal positional encodings, and masked decoder self-attention to preserve autoregressiveness.
3. Constant-path self-attention with 1/√dₖ scaling and 8 heads jointly models distant dependencies more cheaply and parallelizably than recurrent O(n) or convolutional O(logₖ(n))/O(n/k) stacks.
4. Trained with Adam warmup, dropout, and label smoothing on WMT 2014 data, base and big models set new BLEU records (28.4 EN-DE, 41.0/41.8 EN-FR) in 12 hours to 3.5 days on 8×P100s, with ablations confirming heads, key size, scale, and dropout choices.
5. The same architecture generalizes to constituency parsing with minimal tuning (91.3 WSJ-only, 92.7 semi-supervised), and attention visualizations show distinct heads tracking long-distance dependencies, anaphora, and sentence structure, supporting the claim that attention alone suffices.
