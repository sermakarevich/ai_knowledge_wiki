> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Curating Always-Loaded Context for LLM Agents: A Capacitated Assortment Model with Censored Feedback — X post

## Post

Interesting read on AGENTS.md, the always-loaded instruction file, from an arXiv paper: more rules means each is followed less.
40 tracked rules fell 0.27 to 0.05 on Claude Haiku as it grew to 3200, so I prune by gain, not follow-rate.
How big is yours?
https://arxiv.org/abs/2610.11007v1

## Long version

Interesting read on AGENTS.md, the always-loaded instruction file, from an arXiv paper: more rules means each is followed less.

They frame it as picking a small set under an attention tax: each token is paid every session, and each new rule dilutes the rest, so small files win. In tests 40 tracked rules fell 0.27 to 0.05 followed on Claude Haiku (0.91 to 0.05 on Sonnet, a bigger Claude model) as the file grew to 3200, and the full 3200-rule file was worth less than the best 200.

Follow-rate cannot rank value, so I prune by measured gain, not by what gets ignored. Caveat: the collapse shows at hundreds of rules in the lab, far above a typical AGENTS.md, and the learner assumes measured gains.

How big is yours - what would you cut first?
https://arxiv.org/abs/2610.11007v1

## Reply

arXiv paper on always-loaded agent context, Oct 2026.

## Media

Figure 7 monotone-dilution plot for Claude Haiku 4.5 (compliance of the b=40 relevant items in that file and in every larger file of the same pool).

## Why this angle

The source's core idea is that always-loaded files should stay small because each added instruction is taxed every session and dilutes the rest — carried by the post's line "more rules means each is followed less."
The take (follow-rate cannot rank value, so prune by measured gain) was chosen over the ETC-m regret math because the critical thinking marks compliance-blindness as proven and actionable now, while the learner needs tied loads, known dilution, magnitude feedback and an exact oracle. The evidence (40 tracked rules 0.27 to 0.05 on Haiku to 3200, full file worth less than the best 200) was chosen because it carries both dilution and the accretion loss in one comparison; author names are credited as "an arXiv paper" because the available notes preserve only the arXiv identifier, not the author list.
