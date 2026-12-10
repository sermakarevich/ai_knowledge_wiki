> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# AgentOrchestra: Orchestrating Multi-Agent Intelligence with the Tool-Environment-Agent(TEA) Protocol — X post

## Post

Interesting read on agent teams from Skywork + NTU team, suggesting 1 planner + 5 specialists beats 1.
Search, browse, analyze, build, report.
Add tool-building last.
79.07% to 89.04% on GAIA research tasks, self-reported.
Would you let agents write tools?
https://arxiv.org/abs/2506.12508

## Long version

Interesting read on agent teams from Skywork + NTU team, suggesting 1 planner + 5 specialists beats 1.
- search, browse, analyze, build tools, report
- own tools, version all, rewrite weak parts
Add tool-building last.
79.07% to 89.04% on GAIA, hard research tasks, self-reported.
Level 3 jumps 61.22% to 81.63% when the builder joins.
Single pass@1, no variance, so direction not proof.
Minutes and 25-100k tokens on hard tasks, for deep work not chat.
Would you let agents write tools behind versioning and rollback?
https://arxiv.org/abs/2506.12508

## Reply

Skywork AI + NTU, 2025.

## Media

Table 5: cumulative sub-agent ablation (36.54 to 89.04).

## Why this angle

Core idea: a planner routing to five specialists under versioned TEA beats a single agent, carried by the post's line "1 planner + 5 specialists beats 1".
Chose tool-building-last because the ablation gives the cleanest causal number (79.07% to 89.04%, Level 3 61.22% to 81.63%) and critical_thinking.md marks lifecycle/versioning plus this sequencing as the portable lesson over the protocol ontology.
Dropped O(log n) routing, the HLE lead, and the 50-tools/30%-reuse counts as weaker, scoped, or costlier claims.
