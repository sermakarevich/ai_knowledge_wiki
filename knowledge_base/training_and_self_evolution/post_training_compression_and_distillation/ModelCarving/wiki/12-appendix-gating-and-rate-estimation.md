[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# A Third of Its Starting Value
**In one sentence:** Gate removals follow the margin rule (estimated loss contribution over pressure), carved models match the overparameterized DenseFormer-style control's quality while saving 22–23% inference FLOPs, and the chunk documents the pressure/learning-curve diagnostics (Figures 9–10) plus the validation, CORE-22, and pass@k evaluation protocol.
## Key points
- Removals follow the Section 2.4 rule: a sublayer's margin is its estimated contribution to the loss over its pressure (Figure 10).
- In every standard model, the largest learned connection weights sit in the first layers' reads of the embedding (Figure 12).
- The DenseFormer-style control (learned connections, no gate removals, same training FLOPs) costs under 0.1% more FLOPs per token than the full-depth model.
- That control ends about 0.006 bpb below full-depth models and 0.014 bpb below shallower-depth models (Figure 13 and Table 6).
- On CORE-22 the DenseFormer control scores 22.0 and 27.4 at 370M and 770M, versus 22.0 and 27.2 for carved models and 22.1 and 26.7 for full-depth models.
- Model Carving therefore achieves about the same performance as the overparameterized DenseFormer control while saving inference FLOPs: 22% (standard) and 23% (looped) less inference FLOPs comparatively.
- Gate pressure is set by the forecasted rate of learning at the end of the run, v(T) (Equation (5)), continues until the cooldown freeze at 80% of training, and falls to "a third of its starting value before the cooldown."
---
## Removal rule and final topology
**Covers:** Chunk 12 fragment: removal rule; Figures 11–12

- Verbatim rule statement: "The removals follow the rule of Section 2.4, namely a sublayer's margin is its estimated contribution to the loss over its pressure (Figure 10)."
- "Figure 11 shows the final topology of every carved model and Figure 12 the learned connection weights of the standard models."
- "Interestingly, in every standard model, the largest connection weights sit in the first layers' reads of the embedding."
- Opening fragment: "a third of its starting value before the cooldown."

## The same network without removal (DenseFormer-style control)
**Covers:** Chunk 12 fragment: Figure 13 and Table 6 comparison

- "Figure 13 and Table 6 compare each standard carved model with the same overparameterized model with learned connections but without gate removals, trained for the same FLOPs."
- "These DenseFormer-style models have the same inference cost as the full-depth model's plus the connections, which is under 0.1% more FLOPs per token."
- "They end about 0.006 bpb below full-depth models and 0.014 bpb below shallower-depth models."
- "On CORE-22, the DenseFormer model scores 22.0 and 27.4 at 370M and 770M, against 22.0 and 27.2 for the carved models and 22.1 and 26.7 for the full-depth models."
- Verbatim conclusion: "Therefore, as mentioned in Section 5, Model Carving achieves about the same performance as the overparameterized DenseFormer control while saving inference FLOPs for free – 22% (standard) and 23% (looped) less inference FLOPs comparatively."
- Repeated verbatim conclusion: "Therefore, Model Carving achieves the performance of an overparameterized model at the efficiency of a smaller model."

## Figure 9: how the pressure follows the learning curve
**Covers:** Chunk 12 fragment: Figure 9 panels (a)–(h), standard and looped rows

- Layout: "Rows: standard (top) and looped (bottom) Transformers, and color representing model size."
- "(a, e) Paired readings of the rate of learning against training tokens, and each run's own fit at the end of training."
- "(b, f) The exponent over training with the gray band indicating the published exponent values."
- "(c, g) The gate pressure set by the forecasted rate of learning at the end of the run, v(T) (Equation (5))."
- "The pressure continues until the cooldown freeze at 80% of training."
- "(d, h) The share of the final removals made by each training fraction."
- Axis/label fragments present in the chunk: "Rate of learning r", "Training tokens D", "Exponent a", "End rate v(T)", "Closures made (share)", "Training fraction", model sizes 140M / 370M / 770M / 1.3B / 2.7B.

## Evaluation protocol
**Covers:** Chunk 12 fragment: validation window and bits per byte; CORE-22 and the 13 stable tasks; pass@k

| Item | Exact specification in chunk |
|---|---|
| Validation window | Same 16,384 held-out blocks of 2,048 tokens, holding 151,467,293 target bytes |
| Byte handling | "We convert each block back to bytes, split into documents at the end-of-text token, and retokenize with the evaluated model's tokenizer." |
| Bits per byte | "Bits per byte divides the summed loss by the byte count, so we can compare models with different tokenizers." |
| CORE-22 definition | "(Li et al., 2024) centers each task's accuracy at its random baseline, score_i = (acc_i − base_i)/(1 − base_i), and averages the 22 tasks with equal weight." |
| Harness | "We run lm-evaluation-harness 0.4.12 with few-shot seed 1234 for every model." |
| CORE-22 intervals | "We obtain our paired intervals for a CORE-22 difference by resampling the items within each task (2,000 replicates)." |
| 13 stable tasks | "HellaSwag (zero-shot and 10-shot), Jeopardy, BIG-bench QA Wikidata, ARC-Easy, ARC-Challenge, PIQA, OpenBookQA, LAMBADA, Winograd, WinoGrande, SQuAD and CoQA, which, as defined by Heineman et al. (2025); Madaan et al. (2024), are the tasks whose centered scores increase with model size and has a signal-to-noise ratio of at least 1.5." |
| Pass@k sampling | "Every prompt starts with the start token, and we perform sampling with top-p 1.0, no top-k, and temperature 0.7." |
| Pass@k intervals | "Our intervals use 10,000 paired bootstrap resamples over problems." |

## Figure 10 fragment: pressure factors and sublayer margins
**Covers:** Chunk 12 fragment (truncated): Figure 10 panels (a)–(f)

- Panels named in the chunk: "(a) Pressure factors, 2.7B", "(b) Sublayer margins, 2.7B", "(c) Margins by size" for standard Transformers; "(d) Pressure factors, 1.3B", "(e) Sublayer margins, 1.3B", "(f) Margins by size" for looped Transformers.
- Legend/label fragments: "Kept", "Removed", "Relative to pressure start", "End rate v(T)", "Tokens to come ρ", "Compute share φ", "Pressure π", "Margin m", "Training fraction", "Model size" (140M, 370M, 770M, 1.3B, 2.7B).
- The chunk cuts off mid-panel at line 132, so no margin values or pressure-factor curves are stated in text here.
