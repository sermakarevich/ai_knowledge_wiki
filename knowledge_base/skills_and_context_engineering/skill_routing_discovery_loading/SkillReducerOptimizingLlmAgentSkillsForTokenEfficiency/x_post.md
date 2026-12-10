> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# SkillReducer: Optimizing LLM Agent Skills for Token Efficiency — X post

## Post
Interesting read on agent skills from Gao et al at HKUST/Tsinghua, suggesting load core rules, fetch rest on request.
Only 38% is core.
Structure beats blind cut: 39% smaller, 0.949 vs 0.820 LLMLingua.
LLM-made tests, pilot first.
Should dedup be default?
https://arxiv.org/abs/2603.29919v2

## Long version
Interesting read on agent skills from Gao et al at HKUST/Tsinghua, suggesting load core rules, fetch rest on request. Study of 55,315 skills finds only 38% of text is core rules, the rest background and examples. My take: structure beats blind cut. 39% smaller, quality holds. SkillReducer trims descriptions 48% smaller and splits bodies into a small core plus on-demand files, guarded by task tests. Evidence: retention 0.949 vs 0.820 for LLMLingua, a compression baseline, 0.965 mean across 5 models; end-to-end input down 27%. Caveat: quality judged on LLM-made tasks with lenient scoring, so pilot dedup plus description tightening behind your own tests first. Where would you try it first: large reference-heavy skills?
https://arxiv.org/abs/2603.29919v2

## Reply
Gao et al. (HKUST / Tsinghua / ZJUT), 2026.

## Media
Table IV baseline comparison at same token budget (SkillReducer retention 0.949 vs LLMLingua, direct LLM rewrite, truncation, random removal).

## Why this angle
Core idea: skills should load only compressed core rules and fetch the rest on demand; the post carries it in "suggesting load core rules, fetch rest on request".
Chose the structure-beats-blind-pruning take with the token-matched 0.949 vs 0.820 LLMLingua evidence because critical_thinking.md names taxonomy as the decisive component (6.8pp gap, 81.6% feedback recovery) over headline 48%/39% savings; kept the LLM-made-tasks caveat because the lenient retention metric changes how the claim should be weighed.
