> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# REE: A Scientific Research Entrance Exam for AI Agents — X post

## Post

Interesting read on science agents from TokenWave AI researchers: 100 real tasks, a starter, 12h to beat the expert.
Best won 86 of 100 (39.6 vs 24.4) tuning known methods.
My take: copy the test, not the leaderboard.
Do yours check on kept-aside data?
https://arxiv.org/pdf/2611.34646

## Long version

Interesting read on science agents from TokenWave AI with Tokyo, CMU, Stanford researchers: 100 real tasks across 5 sciences, each with a starter solution and 12h to beat the expert, graded on hidden tests.
Best agents won 86 of 100 (39.6 vs expert 24.4) by tuning known methods.
Zero brand-new method types; one run checking on fitted data hit 0.996 in dev but 0.288 hidden, below the 0.319 starter.
My take: copy the test, not the leaderboard. Winners kept data aside to check themselves, and Claude matched GPT at a fifth of the tokens (148k vs 768k).
Single runs only, so read it as a probe, not a ranking. How do your agents validate without test scores?
https://arxiv.org/pdf/2611.34646

## Reply

Zhou et al., TokenWave AI with Tokyo/CMU/Stanford and others, Nov 2026 (arXiv).

## Media

Figure 1 — the four-stage run loop (receive starter, iterate 12h offline, grade on held-out, map to 0–100).

## Why this angle

The source's core idea is that agents can now iteratively improve on expert solutions across all sciences, carried by the post's line "Best won 86 of 100 (39.6 vs 24.4) tuning known methods." The take ("copy the test, not the leaderboard") and the kept-aside-data evidence were chosen over the headline win rates because the expert analysis rates the harness template and validation hygiene as the durable finding, while single runs and definitional ceilings make the leaderboard unstable.
