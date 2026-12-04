> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# Freehand: The Bitter Lesson Comes to Agent Harnesses — X post

## Post
Interesting read on harnesses from Zeng et al., Microsoft: Freehand, a minimal harness, wins by deciding less.
Shell only, editable history, live cost.
Remove rules until it breaks.
Frontier tests: +5.1 pts, half cost ($3.23 vs $6.70).
What would you cut?
https://arxiv.org/abs/2612.02442

## Long version
Interesting read on harnesses from Zeng et al., Microsoft: Freehand, a minimal harness, wins by deciding less.
One shell tool, editable history, live cost updates. The model batches actions, sets its own timeouts, prunes context as the meter grows.
Remove rules until it breaks.

Strategy freedom carries the gain; memory editing adds savings on long tasks.
Frontier tests: +5.1 pts, half cost ($3.23 vs $6.70), 11 wins from 11. Same scaffolding still helps smaller models by 5-7 pts.
What rule in your harness would you cut first?
https://arxiv.org/abs/2612.02442

## Reply
Zeng et al., Microsoft Research with Xi'an Jiaotong / Zhejiang / Fudan, arXiv Dec 2026.

## Media
none

## Why this angle
Core idea: frontier models score higher at lower cost when the harness decides less. The post carries it with "Freehand, a minimal harness, wins by deciding less."
Chose the +5.1 pts at half cost headline over per-benchmark scores because it carries the take in one comparable number; kept the frontier-only qualifier and the small-model reversal for the long version since minimalism flips by capability tier.
