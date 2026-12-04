> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090 — X post

## Post
Interesting read on PocketRL from Chung and Du at DualverseAI, a lab, putting 7B RL on one RTX 5090, a gaming GPU.
Fits gradients to activations, 113GB to 18GB. I think compression beats clusters.
$4.71 in 7h vs $54, same scores. Math-only. Trust a $5 run?
https://arxiv.org/pdf/2611.37942

## Long version
Interesting read on PocketRL from Chung and Du at DualverseAI, a lab, putting 7B RL on one RTX 5090, a gaming GPU.
Fits gradients to activations, 113GB to 18GB. I think compression beats clusters.
It keeps 45.5% of gradient vs 7.3% random, stores updates in 4 bits.
No extra copy. Same 16-bit weights for training and generation. Result: $4.71 in 7h vs $54 cheapest comparable, 43% vs 42.1% mean on six math sets, MATH-500, 500 competition problems, at 79.9%.
Math-only, one model family, Nov 2026 rentals. Still, if RL fits on a gaming card, what stops small teams running it nightly?
https://arxiv.org/pdf/2611.37942

## Reply
PocketRL by Chung and Du, DualverseAI, 2026

## Media
Figure 1 – 7B cost vs MATH-500 accuracy ($4.71 vs $54–$1,077)

## Why this angle
The source's core idea is that 7B RL can run on one consumer GPU through activation-fitted compression, carried by the post's line "putting 7B RL on one RTX 5090, a gaming GPU".
Chose the compression-beats-clusters take because expert.md frames it as the bottleneck shift (45.5% vs 7.3% retention), and $4.71 in 7h vs $54 gives it a cost number with its comparison in one line.
Left out rank ablations, 27B results and the Dense-baseline gap to stay in budget; kept the math-only caveat because accuracy and rental-price claims do not transfer beyond MATH.
