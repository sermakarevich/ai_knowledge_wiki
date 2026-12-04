> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# Model Carving: Training Transformers That Optimize Their Own Topology — X post

## Post

Interesting read on Transformers from Zheng (Harvard) and Sharma (NYU), suggesting models prune themselves in training.
Gates price each layer in tokens.
I read it as: train small directly — 2.7B at 0.66x cost, 1.61x faster on H100.
Stop compressing after?
https://arxiv.org/abs/2611.27962

## Long version

Interesting read on Transformers from Zheng (Harvard) and Sharma (NYU), suggesting models prune themselves in training.
Gates price each layer in tokens.
I read it as: train small directly — 2.7B at 0.66x cost, 1.61x faster on H100.

Below: how the pricing works, and the caveats. Each attention and MLP block is charged what its compute would buy as extra training text. Blocks that fail fade to zero and are compiled out, so saved compute buys more tokens. What is left is a plain static Transformer, no router or custom kernels.
Looped models gain most, with up to 1.71x less training compute, and carved models beat prune-plus-retrain by 1.9-3.7 points on CORE-22, a 22-task quality aggregate. At equal running cost the carved 2.7B tries 24 vs 16 samples and solves up to 37% more problems.
Caveat: tested only to 2.7B from scratch, and plain dense gains are thin — a cheaper-to-run win first.
Should edge models carve during instead of compressing after?

## Reply

Zheng (Harvard) and Sharma (NYU), arXiv Nov 2026.

## Media

none

## Why this angle

Core idea: training should price each sublayer in end-of-run tokens and remove whatever does not pay — carried by "Gates price each layer in tokens."
Chose the cheaper-to-run take over the looped training-compute win because the standard-family quality win is thin (0.001–0.004 bpb) while the efficiency win (0.66x cost, 1.61x faster decode) is hardware-measured and deployable today.
Evidence picked for same-unit comparisons (24 vs 16 samples, 1.9–3.7 CORE-22 points) over raw loss deltas, and the scale caveat kept since tests stop at 2.7B from scratch.
