[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Sweeps and Diagnostic Figures (Part 1)
**In one sentence:** This appendix fragment reports the diagnostic and measurement details behind carving — pressure/margin plots, learned topologies and connection weights, the carved vs DenseFormer-style FLOP comparison, and the decoding, quantization, downstream and overtraining protocols.
## Key points
- Figure 10 breaks sublayer pressure into end rate `v(T)`, tokens-to-come `ρ`, MLP compute share `ϕ`, and pressure `π`, with margin tracked as means over the last 1,000 updates and kept-sublayer medians over 60–80% of training.
- The carved model can draw more samples than the full-depth model's `k` samples before exceeding its inference allowance: 24 vs 16 at standard 2.7B, 22 at standard 1.3B, 20 at looped 1.3B, and 8 at looped 140M or 10 at other looped sizes vs 8.
- Decoding throughput is timed as 256 decode steps after GPU warmup at 1,024 / 4,096 / 8,192 tokens and batch sizes up to each model's largest tested batch, on one H100 80 GB GPU per pair, in bfloat16 with cuDNN prefill and XLA decode attention.
- Weight quantization is symmetric per-output-channel rounding to 8 bits, and GPTQ in groups of 64 columns calibrated on 128 training sequences for 6/5/4/3 bits; carving keeps its lead down to 4 bits in every pair except standard 2.7B, and down to 3 bits in the looped family.
- On one RTX PRO 6000 with one request at a time, carved standard 1.3B decodes 1.31–1.34× faster and carved standard 2.7B 1.42–1.44× faster than full-depth at 1,024 and 4,096 tokens, with the ratio growing with batch because carved models move fewer weights and less KV-cache per step.
- Table 6 / Figure 13 show carved models run up to 23% (caption) / 22% (figure text) fewer inference FLOPs than DenseFormer-style controls at matched or better validation bpb and CORE-22 (e.g. looped 370M carved 2.358 GFLOPs/token, 0.788 bpb, 28.5 vs full-depth 3.039, 0.808, 25.7).
- An overtraining check at larger budgets keeps the same gap: looped 370M at 4.9×10²⁰ FLOPs (2.55× main budget, ~129 tokens/parameter) ends at 0.778 bpb full-depth vs 0.758 carved with 45 of 160 sublayer applications removed.
---
## Figure 10: pressure and margin for removal
**Covers:** Figure 10 caption, p. 29 fragment

> "Figure 10: The pressure on each sublayer, and the margin for removal. (a, d) The factors of the pressure for the largest model of each family, namely the end rate v(T ), the tokens to come ρ, the compute share ϕ of an MLP sublayer, and its pressure π. (b, e) The margin over training, from means over the last 1,000 updates. (c, f) For each size, the margin of each removed sublayer just before its removal (gray) and the median margin of each kept sublayer over 60 to 80% of training (blue), and the bars being the medians."

Axis fragments in chunk: training fraction `0.0, 0.2, 0.4, 0.6, 0.8`; model sizes `140M, 370M, 770M, 1.3B`.

## Inference allowance and data sources
**Covers:** Appendix D fragment, inference-allowance definition

Verbatim definition in chunk:

> "full-depth model's inference allowance," we mean the largest number of samples the carved model can draw before exceeding those of the full-depth model's k samples: 24 against 16 at standard 2.7B, 22 at standard 1.3B, 20 at looped 1.3B, and 8 at looped 140M or 10 at the other looped sizes against 8."

Data sources listed: `openai/gsm8k (main), HuggingFaceH4/MATH-500, mandarjoshi/trivia_qa, rajpurkar/squad, EleutherAI/lambada_openai`.

## Decoding-throughput protocol
**Covers:** Appendix D fragment, throughput measurement

> "After GPU warmup, we time 256 decode steps with random-token prompts at 1,024, 4,096, and 8,192 tokens and batch sizes from 1 to each model's largest tested batch. We test on one H100 80 GB GPU per pair in two modes: one compiled call per step, and one compiled loop over all 256 steps. Our equal-batch comparisons use four paired repeats in alternating order on the same GPU, and largest-batch rates use four repeats per model. Both models use bfloat16 matrix products, cuDNN prefill attention, and XLA decode attention."

## Weight quantization protocol
**Covers:** Appendix D fragment, quantization

> "We quantize the weight matrices of both models of every pair to 8 bits by symmetric rounding per output channel, and to 6, 5, 4 and 3 bits with GPTQ (Frantar et al., 2023) in groups of 64 columns calibrated on 128 training sequences. Figure 14 shows Model Carving's lead at each precision (down to 4 bits in every pair except standard 2.7B, and down to 3 bits in the looped family)."

## Figure 11: learned topology of all nine carved models
**Covers:** Figure 11 caption, p. 30 fragment

> "Figure 11: The learned topology of all nine carved models. Blue: kept sublayer; gray: removed. The horizontal axis is relative depth within a loop, so models of different depth align. A standard model is one row, and a looped model is four rows with its loops 1 to 4 from top to bottom."

Layout in chunk: Standard Transformers (140M, 370M, 770M, 1.3B, 2.7B) with Attention / MLP panels on relative-depth axis 0–0.5–1; Looped Transformers (140M, 370M, 770M, 1.3B) with four rows per size (loops 1–4), same axes.

## Downstream results and released models (Appendix E)
**Covers:** Appendix E fragment

> "Table 7 gives the CORE-22 comparisons on all 22 tasks and on the 13 stable tasks (Appendix D), and Table 8 gives the pass@k comparisons."

> "Released models. We compare public, released models in Figure 3 and list every model with its CORE-22 score, training compute, and inference cost in Table 9. We rescore every released model with public weights with our own harness, requests, and seed (except Parcae, whose baselines have no public weights so we use the published means from Prairie et al. (2026))."

## Decoding at every context and batch (Appendix F)
**Covers:** Appendix F fragment, Table 10 / Table 11 reference

> "We report the decoding throughput of the carved model relative to its full-depth model at each context and batch setting in Table 10 (see our protocol in Appendix D). The ratio grows with the batch, because the carved models move fewer weights and less key–value cache per step (Table 11). On one RTX PRO 6000 workstation GPU with one request at a time, the carved standard 1.3B model decodes 1.31 to 1.34 times faster than its full-depth model and the carved standard 2.7B model 1.42 to 1.44 times faster, at 1,024 and 4,096 tokens in both timings."

## Figures 12–13: connection weights and DenseFormer-style comparison
**Covers:** Figures 12–13 captions, Table 6 (pp. 30–31)

> "Figure 12: Learned connection weights of the standard carved models. Reading layer goes down, source layer goes across (0: the embedding), and both on relative depth. Purple: the layer input moves toward that source; orange: away from it. The looped models also read the outputs of the previous loop, which we did not draw."

Panels: 140M, 370M, 770M, 1.3B, 2.7B; reads-from-layer (relative depth) across, layer down; connection-weight scale −1.0 to 1.0.

> "Figure 13: Carved models run up to 22% fewer inference FLOPs than the DenseFormer-style models. Validation bpb against whole-model inference FLOPs per token comparing Model Carving vs. Model Carving without removal (DenseFormer controls). Labels: the carved model's parameter count."

Panels (a) Standard 140M, (b) Standard 370M, (c) Standard 770M; series: Full-depth, Shallower, Carving, Carving without removal.

Table 6 (caption: "Carved models run up to 23% fewer inference FLOPs than DenseFormer-style models"):

| Model | Params (M) | Tokens (B) | Inference GFLOPs/token | Val. bpb | CORE-22 |
|---|---|---|---|---|---|
| Looped 370M full-depth | 375 | 18.8 | 3.039 | 0.808 | 25.7 |
| Looped 370M DenseFormer-style | 375 | 18.8 | 3.046 | 0.794 | 27.5 |
| Looped 370M carved | 375 | 22.6 | 2.358 | 0.788 | 28.5 |
| Standard 140M full-depth | 151 | 7.6 | 0.352 | 0.926 | 15.7 |
| Standard 140M DenseFormer-style | 151 | 7.5 | 0.353 | 0.920 | 15.2 |
| Standard 140M carved | 130 | 8.3 | 0.307 | 0.922 | 16.5 |
| Standard 370M full-depth | 375 | 18.8 | 0.845 | 0.835 | 22.1 |
| Standard 370M DenseFormer-style | 375 | 18.8 | 0.845 | 0.831 | 22.1 |
| Standard 370M carved | 296 | 22.8 | 0.672 | 0.832 | 22.0 |
| Standard 770M full-depth | 802 | 40.1 | 1.745 | 0.769 | 26.7 |
| Standard 770M DenseFormer-style | 802 | 40.1 | 1.746 | 0.762 | 27.4 |
| Standard 770M carved | 622 | 50.1 | 1.366 | 0.767 | 27.2 |

Chunk text: "We compare the full-depth model, the DenseFormer-style model from Section 5.1, and the carved model. Carved models achieve matched or better performance with fewer inference FLOPs."

## Pruning, distillation, and compute-optimal size (Appendices G–H)
**Covers:** Appendices G–H fragments, Tables 12–14 and Figure 5 reference

> "Table 12 gives the values of Section 4.3 at standard 1.3B. Each pipeline prunes the full-depth model to approximately the inference FLOPs per token as the carved model and retrains it so that the full-depth training and the continued training of the pruned model match the carved run's training FLOPs. The final row prunes the fully trained full-depth model instead and retrains with distillation at 1.21 times the carved run's compute. Table 13 gives the students from Table 1."

> "Table 14 lists the minima of the fitted curves of Figure 5, that is, at each budget, the parameter count and loss at which a quadratic in log parameters through the points of that budget is lowest. The carved minimum is lower at every budget, and the gap grows with the budget."

Overtraining fragment: "We trained two looped pairs a second time at larger budgets. The 370M pair at 4.9 × 10²⁰ FLOPs, 2.55 times the budget of its main run, gives the full-depth model about 129 tokens per parameter, and it ends at 0.778 bits per byte versus the carved model at 0.758, the same as the main pair's 0.020 with 45 of 160 sublayer applications removed. The 140M pair at 1.2 × 10²⁰ FLOPs (3.8 times the budget of its main" [chunk cuts off here].
