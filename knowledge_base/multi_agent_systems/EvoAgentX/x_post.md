> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# EvoAgentX: An Automated Framework for Evolving Agentic Workflows — X post

## Post

Interesting read on self-fixing agents from Wang et al, agent builders, suggesting evolve prompts/steps from scores.
Goal in, score, rewrite.
Evolution as CI, not research.
MATH, high-school math, 66->76 with TextGrad, self-reported.
Run it nightly yet?
https://arxiv.org/abs/2507.03616

## Long version

Interesting read on self-fixing agents from Wang et al, agent builders, suggesting evolve prompts/steps from scores.
Goal in, score, rewrite. Build from a goal, score with tests plus a judge, rewrite prompts and order.
Evolution as CI, not research.
Cheap model runs, strong model proposes fixes, up to 20 rounds. MATH, high-school math, 66->76 with TextGrad, a prompt optimizer. MBPP, Python code tasks, 69->79 with AFlow, a workflow optimizer. HotPotQA F1 63.6->71. Self-reported, no variance or cost shown, GAIA slices tiny.
Would you let it rewrite prod prompts nightly?
https://arxiv.org/abs/2507.03616

## Reply

Wang et al, MBZUAI / Aberdeen / Glasgow, 2025.

## Media

Figure 2: Performance Improvements on GAIA (Open Deep Research and OWL)

## Why this angle

Core idea: EvoAgentX auto-builds agent workflows from a goal string and evolves prompts and topology from evaluation scores — carried by the post line "suggesting evolve prompts/steps from scores".
Chose the "evolution as CI, no single winner" take over the GAIA headlines because the critical thinking finds GAIA level slices tiny (OWL Level 3 +100% uninterpretable) while Table 2 shows TextGrad leading MATH/QA and AFlow leading code.
Evidence uses the MATH 66->76 and MBPP 69->79 deltas as the cleanest table-backed gains, with the self-reported caveat inline.
