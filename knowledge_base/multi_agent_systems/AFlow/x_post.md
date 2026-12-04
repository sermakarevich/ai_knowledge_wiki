> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# FoundationAgents/AFlow — X post
## Post
Interesting read on AFlow from FoundationAgents, an agent project, suggesting search code not prompts.
One model edits graph.py, one scores it
My take: versioned search, not a general designer.
MBPP code test 0.78 vs 0.94, needs re-test.
Would you ship it?
https://github.com/FoundationAgents/AFlow
## Long version
Interesting read on AFlow from FoundationAgents, an agent project, suggesting search code not prompts.
One model edits graph.py, one scores it
My take: versioned search, not a general designer.
MBPP code test 0.78 vs 0.94, needs re-test.
Would you ship it?
Full reasoning below.

How it runs: up to 20 rounds, one code change per round, parents picked by past scores, banned repeats from failure memory. The winner freezes as graph.py plus operators and prompts, replayed without search.
Tested on 6 sets: MBPP and HumanEval code tests, GSM8K and MATH math sets, HotpotQA and DROP QA sets. Gains partly measure any-structure-helps: round 1 is a one-line pass-through. Defaults score on 4 samples, 1 validation round, so noise hill-climbing is real. Search costs dwarf inference unless reused.
Still, the artifact idea is worth copying: versioned workflow plus score, cost, and mismatch log.
## Reply
FoundationAgents/AFlow on GitHub, 2026
## Media
none
## Why this angle
Core idea: AFlow replaces hand-designed agent workflows with LLM-proposed code edits searched over up to 20 rounds — carried by "suggesting search code not prompts."
Chose the versioned-search take over a scoreboard because the mechanism evidence is strong (round dirs, single-modification loop, experience memory) while the MBPP 0.78 vs 0.94 gain rests on one baseline comment with no intervals; kept that number plus "needs re-test" as the one fact carrying both gain and caution, closing with the ship-or-not question from the trial verdict.
