> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# Test-Time Compute Scales Better with Parallel Agent Teams — X post

## Post

Interesting read on AI compute from Wang et al, Duke/Modal/Princeton/NYU team: split agents into small teams, keep the best.
Teams share tricks, several teams keep variety.
My take: sample teams, not loners, +27% vs loners at 100 agents.
Loners or teams?

https://arxiv.org/abs/2611.09798

## Long version

Interesting read on AI compute from Wang et al, Duke/Modal/Princeton/NYU team: split agents into small teams, keep the best. My take: sample teams, not loners.
Each team of 10 shares tricks; several teams keep variety.
Tested on Qwen3.8-27B, their main model, over 12 long tasks (GPU kernels, math proofs, exploits, 12h each): +10% vs loners at 10 agents, +27% at 100. Loners stall early, one big team even drops. Standout: a proof task 54.8 vs 19.0.
Where would you spend the next agents: longer runs, bigger team, or more teams?

https://arxiv.org/abs/2611.09798

## Reply

Wang, Chen et al (Duke / Modal / Princeton / NYU), 2026

## Media

none

## Why this angle

The source's core idea is that a fixed agent budget should be spent as Best-of-N over small collaborating teams, carried by the post's line "split agents into small teams, keep the best."
The take "sample teams, not loners" was chosen over longer-runs and frontier-model angles because the expert verdict makes it the default scaling recipe, and the +27% average at 100 agents plus the 54.8 vs 19.0 proof task carry it in one line each.
