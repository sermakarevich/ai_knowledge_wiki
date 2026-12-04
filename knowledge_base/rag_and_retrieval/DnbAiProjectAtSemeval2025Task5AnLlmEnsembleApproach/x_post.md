> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# DNB-AI-Project at SemEval-2025 Task 5: An LLM-Ensemble Approach — X post
## Post
Interesting read on library tagging from DNB, German National Library: many open models beat one
Free terms, map to official list, vote, 8B judge scores 0-10
Helpful beats exact: 4th on recall, 1st with experts by 2.8 F1@5
20 votes for +1-4 pts — worth it?
https://arxiv.org/abs/2504.21589
## Long version
Interesting read on library tagging from DNB, German National Library: many open models beat one
Free terms, map to official list, vote, 8B judge scores 0-10
Helpful beats exact: 4th on recall, 1st with experts by 2.8 F1@5
20 votes for +1-4 pts — worth it?

135 model x prompt combos pruned to 20 by PR-AUC, vote + judge fused at 0.3, judge counts more
Varying models beat varying prompts: 70B for recall, Mistral for precision, weak Teuken still helps
German 0.332 vs English 0.307 F1@5, best on theses, worst on articles where gold terms hide
I would trial 3-5 cheap models + judge before any 70B — where would you use human-helpful over exact?
https://arxiv.org/abs/2504.21589
## Reply
Kluge and Kahler, German National Library, 2025.
## Media
Table 3: qualitative ranking of top five teams.
## Why this angle
The source's core idea is generate-free-then-map with a pruned LLM ensemble plus LLM judge for library subject tagging, carried by the post's line "many open models beat one".
I chose the helpful-beats-exact take because the verdict calls the qualitative-1st / quantitative-4th split the real signal, and the 4th vs 1st by 2.8 F1@5 carries it while the 20-votes-for-+1-4-pts cost keeps the claim honest.
