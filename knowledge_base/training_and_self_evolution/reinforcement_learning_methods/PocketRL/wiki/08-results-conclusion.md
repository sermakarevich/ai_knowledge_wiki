[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Results, Answer Length, and Limitations
**In one sentence:** ActGRA is robust to rank and moderate learning-rate changes but crashes at very high learning rates, shortens answers slightly more than LoGRA/Dense, and the evidence is limited to six math sets on one model family at 1.5B–27B scales.
## Key points
- On Qwen2.5-Math-1.5B at update 500, ActGRA with default rank 128 reaches 68.2% MATH-500 avg@8, versus 67.7% at rank 32.
- Raising ActGRA learning rate from the 10−6 default to 4 × 10−6 gives 68.8%, but 10−5 drops accuracy to 51.7%.
- The Predicted-KL controller variant of ActGRA scores 65.9%, below the 68.2% default.
- LoGRA reaches 67.1% at rank 32 and 66.6% at rank 256; LoRA reaches 68.8% at lr 2 × 10−5, 64.8% at 5 × 10−5, and crashes at 2 × 10−4.
- ActGRA, LoGRA, and Dense all shorten responses relative to base models averaging roughly 1,100 tokens.
- At update 500 on MATH-500, mean answer lengths are 648, 672, and 673 tokens at 1.5B, and 593, 625, and 625 tokens at 7B, for ActGRA, LoGRA, and Dense respectively.
---
## Hyperparameter sensitivity (Table 6)
**Covers:** Table 6: Hyperparameter sensitivity on Qwen2.5-Math-1.5B, MATH-500 avg@8 at update 500

| Method | Setting | MATH-500 avg@8 (%) |
|---|---|---|
| ActGRA | Rank 128 (default) | 68.2 |
| ActGRA | Rank 32 | 67.7 |
| ActGRA | Learning rate 10−6 (default) | 68.2 |
| ActGRA | Learning rate 4 × 10−6 | 68.8 |
| ActGRA | Learning rate 10−5 | 51.7 |
| ActGRA | Predicted-KL controller | 65.9 |
| LoGRA | Rank 32 | 67.1 |
| LoGRA | Rank 256 | 66.6 |
| LoRA | Learning rate 2 × 10−5 | 68.8 |
| LoRA | Learning rate 5 × 10−5 | 64.8 |
| LoRA | Learning rate 2 × 10−4 | Crashed |

## Answer length (E.4, Figure 8)
**Covers:** Section E.4 Answer Length; Figure 8 response length during training and evaluation

- "Figure 8 tracks the mean response length during training and at each evaluated checkpoint."
- "ActGRA, LoGRA, and Dense training all shorten responses relative to the base models, which average roughly 1,100 tokens."
- "ActGRA produces slightly shorter answers than LoGRA and Dense at convergence: at update 500 on MATH-500, mean answer lengths are 648, 672, and 673 tokens at 1.5B, and 593, 625, and 625 tokens at 7B, respectively."
- Figure 8 caption: "Response length during training and evaluation. Mean response length in tokens for training rollouts (left) and MATH-500 evaluations (right). Lines show the mean across three seeds and shading shows one standard error."
- Figure 8 panels: (a) Training answers and (b) MATH-500 evaluation, each with 1.5B and 7B response-length (tokens) curves over update steps 0–500 for ActGRA, LoGRA, and Dense.

## Limitations (F)
**Covers:** Section F Limitations

- "Our empirical evidence is limited to six mathematics test sets evaluated on one model family at the 1.5B, 7B, and 27B scales."
- "Evaluating even larger models would be valuable, but it was beyond our available resources."
- "The cost savings also depend on GPU rental prices and availability, both of which fluctuate and are outside our control."
