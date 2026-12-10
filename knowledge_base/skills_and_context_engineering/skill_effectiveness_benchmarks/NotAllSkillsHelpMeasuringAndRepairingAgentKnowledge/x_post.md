> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Not All Skills Help: Measuring and Repairing Agent Knowledge — X post

## Post

Interesting read on agent skills from a UNC/Purdue/NVIDIA team: tips help somewhere, hurt elsewhere.
Each tip tested in and out; harmful ones hidden per task.
Match tips to tasks, don't prune: masking +7.5pp, rewrites +2.0.
Which of yours cuts both ways?
https://arxiv.org/abs/2606.15390v1

## Long version

Interesting read on agent skills from a UNC/Purdue/NVIDIA team: most tips help somewhere, hurt elsewhere.
They test each tip in and out across tasks, then hide ones likely to hurt each new task.
My take: match tips to tasks, don't prune: per-task masking beat rewrites 7.5 to 2.0.
That is +7.5 points of task success from masking vs +2.0 from rewriting tips, and over 90% of tips helped somewhere and hurt elsewhere.
DeepSeek-V3 hit 69.3% on AppWorld challenge tasks, a consumer-app benchmark, up 47.4% relative, a new best with no weight changes. A pagination tip that wasted steps on simple buys was split into browse-only and do-not-paginate versions.
Small print: each tip saw only ~5 in/out tests, so single-tip scores are noisy; the masking still held up under resampling.
Which of your rules helps sometimes and hurts others?
https://arxiv.org/abs/2606.15390v1

## Reply

Wang et al., UNC Chapel Hill / Purdue / NVIDIA, 2026

## Media

Figure 4 (40 most heterogeneous skills x 7 development tasks, green-help / red-harm heatmap)

## Why this angle

The paper's core idea is that agent tips are conditionally good: near-zero on average but helping on some tasks and hurting on others, so libraries must be matched per task, carried by the post's line "Match tips to tasks, don't prune".
The masking-vs-rewrites ablation (+7.5 vs +2.0) was chosen over the SOTA number because it is the direct evidence for that take, with the 69.3% SOTA kept as backup in the long version; the pagination split was picked as the one concrete repair readers can picture.
