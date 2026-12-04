> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Flow: Modularized Agentic Workflow Automation — X post

## Post

Interesting read on Flow, agent teamwork, from Niu et al., Sydney group: most parallel plan wins, re-plan live
Work is a graph, free steps run at once, failures rewire
Replanning beats retry: masked Gobang 93% vs 0% no updates, n=5
Try on throwaway code?
https://arxiv.org/abs/2501.07834

## Long version

Interesting read on Flow, agent teamwork, from Niu et al., Sydney group: most parallel plan wins, re-plan live
Work is a graph in plain JSON: each step lists what it needs, free steps run at once, a checker rewires failed steps by adding or replacing them. The rest all stay put.
Replanning beats retry: with outputs masked, 93% on the Gobang game task with updates vs 0% without; overall 93% success vs 67% best baseline, and weaker models gained most
But n=5 runs, coarse yes/no scores, sequential-only rivals, self-reported numbers
So trial it on throwaway code first, behind checks that verify the result
Would you let an agent rewire its own plan, or cap it at retry?

## Reply

Source: Niu et al. (Univ. of Sydney / MBZUAI et al.), "Flow: Modularized Agentic Workflow Automation" (2025).

## Media

Fig. 3(b) from the paper: Flow adding bridging subtasks ([UI module redesign], [Reimplement AI]) in Gobang when outputs go missing — the re-plan, not retry, in one picture.

## Why this angle

The source's core idea is that multi-agent work should be picked for maximum parallelism and repaired by re-planning, carried by the post's line "most parallel plan wins, re-plan live". The masking result (93% vs 0% with no updates on Gobang) was chosen because the critical thinking rates it the paper's strongest evidence, and the "throwaway code first" close follows its trial verdict with n=5 and sequential-only baselines as the caveat.
Alternatives: the overall 93%-vs-baselines lead for a scoreboard angle, or the weaker-models-gain-most angle for a small-model audience.
