> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# Mixture-of-Loops Transformer — X post

## Post

Interesting read on looping from ByteDance Seed, ByteDance AI lab, suggesting models re-read saved notes.
One pass per word from earlier notes.
Pay 2x training once, serve at single-pass speed.
U-MoLT: 233B vs 400B tokens, +2.5 pts on 10 tasks.
Worth it?
https://arxiv.org/pdf/2611.34923v1

## Long version

Interesting read on looping from ByteDance Seed, ByteDance AI lab, suggesting models re-read saved notes.
Each loop restarts from the words and reads earlier notes, so each new word needs one pass.
The split version, U-MoLT, separates note-taking from answering so skips are safe.
Pay 2x training once, serve at single-pass speed. Trial for me until an equal-compute run lands.
U-MoLT matches the OLMo3 baseline, an open model family, at 233B vs 400B tokens (1.7x), +2.5 pts on 10 tasks at 700M and +2.1 pts at 3B MoE. Decoding stays near 1s with almost no drift.
Training still costs 2x FLOPs and the speed test ran only at small scale.
Would you pay double training for cheaper serving?
https://arxiv.org/pdf/2611.34923v1

## Reply

Zhu et al., ByteDance Seed / HUST, 2026

## Media

none

## Why this angle

The paper's core idea is that a looped model should keep keys and values as readable memory instead of squeezing everything through one residual stream, carried by the post's opening line "suggesting models re-read saved notes". The take (pay 2x training once, serve at single-pass speed) rests on the expert note "pay ~2x training FLOPs once to buy back single-loop latency on every served token". This evidence was chosen over small-scale ablations because the 233B-vs-400B token match plus accuracy gains is the one number that carries both the quality win and the training-cost caveat in one line.
