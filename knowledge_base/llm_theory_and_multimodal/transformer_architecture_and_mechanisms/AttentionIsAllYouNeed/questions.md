---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Attention Is All You Need

### Q1. Why did recurrence in sequence-transduction models motivate the Transformer proposal?
> [!tip]- Answer
> Recurrent models compute hidden state `h_t` from `h_{t-1}` and the position-`t` input, so computation along symbol positions is strictly sequential and cannot be parallelized within an example, a bottleneck that bites hardest at longer lengths when memory limits cross-example batching. The paper therefore proposes the Transformer, which eschews recurrence entirely and relies on attention to draw global input–output dependencies while parallelizing far better. See [[wiki/01-introduction-and-background|Introduction and Background]].

### Q2. How does the Transformer differ from ConvS2S and ByteNet on relating distant positions?
> [!tip]- Answer
> ConvS2S relates two arbitrary positions with operations growing linearly with distance and ByteNet logarithmically, so distant dependencies are harder to learn, whereas the Transformer connects all positions with a constant number of operations. This constant-path attention averages attention-weighted positions and so loses effective resolution, which the paper counteracts with Multi-Head Attention (§3.2). See [[wiki/01-introduction-and-background|Introduction and Background]].

### Q3. What is scaled dot-product attention, and why divide by √dₖ?
> [!tip]- Answer
> Scaled dot-product attention computes query–key dot products, divides each by √dₖ, and applies softmax to weight the values, i.e. `Attention(Q, K, V) = softmax(QKᵀ / √dₖ)V` with packed matrices Q, K, V. The scaling is needed because at large dₖ the dot products grow large in magnitude and push softmax into regions of extremely small gradients; under independent mean-0 variance-1 components, q·k has mean 0 and variance dₖ. See [[wiki/02-model-architecture-and-attention|Model Architecture and Attention]].

### Q4. How is multi-head attention configured, and in what three ways is it applied?
> [!tip]- Answer
> Multi-head attention uses h = 8 parallel heads with dₖ = dᵥ = d_model/h = 64, concatenating the dᵥ-dimensional head outputs and re-projecting, so total cost resembles single-head full-dimensionality attention while jointly attending to different representation subspaces. The Transformer applies it as encoder–decoder attention (decoder queries over encoder memory), encoder self-attention (all queries, keys, values from the previous encoder layer), and masked decoder self-attention with illegal softmax inputs set to −∞ to preserve the auto-regressive property. See [[wiki/02-model-architecture-and-attention|Model Architecture and Attention]].

### Q5. What surrounds the attention sub-layers: FFN, embeddings, positional encodings, and the Table 1 complexity comparison?
> [!tip]- Answer
> Each layer adds a position-wise network `FFN(x) = max(0, xW₁ + b₁)W₂ + b₂` with d_model = 512 and inner size d_ff = 2048, plus learned embeddings shared with the pre-softmax projection (scaled by √d_model) and summed sinusoidal positional encodings supporting relative-position attention and possible length extrapolation. Table 1 gives self-attention O(n²·d) complexity with O(1) sequential operations and O(1) path length, beating recurrent O(n·d²)/O(n)/O(n) on speed when n < d and on path length versus recurrent and convolutional stacks. See [[wiki/02-model-architecture-and-attention|Model Architecture and Attention]].

### Q6. What was the training setup: data, batching, hardware, optimizer, and regularization?
> [!tip]- Answer
> Training used WMT 2014 English-German (~4.5M pairs, BPE, ~37K shared vocabulary) and the larger English-French set (36M sentences, 32K word-piece vocabulary), batching by approximate length into ~25K source plus ~25K target tokens per batch on one machine with 8 NVIDIA P100 GPUs. Optimization was Adam (β1 = 0.9, β2 = 0.98, ϵ = 10−9) with learning rate rising linearly for 4000 warmup steps then decaying with inverse square-root of step number. Regularization combined residual dropout (Pdrop = 0.1 base) on sub-layer outputs and embedding-plus-positional sums with label smoothing ϵ_ls = 0.1, which hurts perplexity but improves accuracy and BLEU. See [[wiki/03-training-setup-and-results|Training Setup and Results]].

### Q7. What translation results and ablation findings support the design choices?
> [!tip]- Answer
> The big model set 28.4 BLEU on WMT 2014 English-to-German newstest2014 (over 2 BLEU above all prior models including ensembles) and 41.0 in text / 41.8 in Table 2 on English-to-French, with the base at 27.3/38.1, decoded with beam 4, length penalty α = 0.6, and checkpoint averaging at a fraction of prior training cost. Ablations show single-head attention is 0.9 BLEU worse than the best head setting while too many heads also hurt, shrinking key size dₖ hurts quality, bigger models help with dropout preventing over-fitting, and sinusoidal versus learned positional encodings perform nearly identically. See [[wiki/03-training-setup-and-results|Training Setup and Results]].

### Q8. How did the Transformer generalize to constituency parsing, and what did the authors conclude?
> [!tip]- Answer
> A 4-layer Transformer with minimal task-specific tuning scored 91.3 F1 WSJ-only and 92.7 F1 semi-supervised on WSJ Section 23, beating all prior models except the Recurrent Neural Network Grammar and outperforming the BerkeleyParser even on the 40K-sentence WSJ-only set. The conclusion presents the Transformer as the first sequence-transduction model based entirely on attention, significantly faster to train and state-of-the-art on both WMT 2014 translation tasks, with code at tensor2tensor and future work on non-text modalities, restricted local attention, and less sequential generation. See [[wiki/04-parsing-experiments-and-conclusion|Parsing Experiments and Conclusion]].

### Q9. What do the attention visualizations in Figures 3–5 show?
> [!tip]- Answer
> Figure 3 shows encoder self-attention in layer 5 of 6 tracking a long-distance dependency, with many heads attending to the distant completion of 'making...more difficult' (attentions shown only for 'making', colors encoding heads). Figure 4 shows two heads in the same layer apparently doing anaphora resolution, with full attentions for head 5 on top and sharp isolated attentions from 'its' for heads 5 and 6 below. Figure 5 gives two examples from different encoder self-attention heads whose behaviour seems related to sentence structure, while the repeated grid sentence and scattered OCR tokens are figure text, not paper claims. See [[wiki/05-attention-visualizations|Attention Visualizations]].

### Q10. Should you cite the garbled appendix-fragments page as evidence that attention heads learned distinct tasks?
> [!tip]- Answer
> No: the page records only garbled extraction noise of repeated tokens plus the orphan fragment "at layer 5 of 6. The heads clearly learned to perform different tasks," with no attributable model, figure, head count, or task context. Per the page's no-invention rule you should treat it as documenting its own garbled state and cite the visualizations page or the interpretability note instead for head-specialization claims. See [[wiki/06-appendix-remaining-fragments|Appendix Remaining Fragments]].
