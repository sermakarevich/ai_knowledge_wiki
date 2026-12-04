> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward — X post

## Post

Interesting read on Agent Skills from Xu and Yan, agent researchers, suggesting small folders agents open only when needed.
Only ~30 tokens per skill stay loaded.
Treat as code: reported 26.1% of shared skills had flaws.
Would you auto-run them?
https://arxiv.org/abs/2602.12430v4

## Long version

Interesting read on Agent Skills from Xu and Yan, agent researchers, suggesting small folders agents open only when needed.
Only 30 tokens stay loaded, full steps load on match. Skills hold what to do, MCP how to connect.
I see packaging, not magic: treat skills as reviewed code.
Reported 26.1% of shared skills had flaws, and the T1-T4 safety gates are still untested.
SAGE shows why it matters: +8.9 points on AppWorld with 59% fewer tokens.
Would you auto-run community skills, or gate scripts behind review?
https://arxiv.org/abs/2602.12430v4

## Reply

Xu (ReDiscovery) and Yan (Westlake), 2026 survey

## Media

Figure 2: skill-equipped computer-use agent with router-selected skill plus perception, grounding, MCP layers

## Why this angle

Core idea: agents load portable SKILL.md folders on demand instead of retraining — carried by the post's line "small folders agents open only when needed".
Chose the packaging-plus-security take (30 tokens stay loaded, reported 26.1% flawed) over the benchmark collage because critical thinking marks the disclosure/MCP split as sound and Table 3 as non-comparable, keeping SAGE +8.9 points with 59% fewer tokens as support and the untested T1-T4 gates as the load-bearing caveat.
