> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Demystifying Agent Skills for Smart Contract Auditing: Design, Effectiveness, Behavioral Impact — X post

## Post

Interesting read on audit skills from Gao et al., audit researchers: skills only help if agents open them.
83 packs, 40 audits: Codex/GPT-5.5 opened 40/40, finds 79-97 of 120; weaker model, same harness 0/40.
Fix triggering. How do you make agents read?
https://arxiv.org/abs/2609.29454v1

## Long version

Interesting read on audit skills from Gao et al., audit researchers: skills only help if agents open them. They tested 83 packs on 40 real audits, and only Codex/GPT-5.5 opened them every time (40/40), with finds up 79 to 97 of 120.

Same harness on a weaker model opened 0/40 and scored worse, so the model, not the harness, decides.

My take: skills amplify a strong model, they don't fix a weak one. Most of the 83 packs never fired at all, so fix triggering and discovery before writing more. Caveat: mostly single runs, so treat exact gains as rough.

How do you make your agents actually read their instructions?
https://arxiv.org/abs/2609.29454v1

## Reply

Gao et al., 2026

## Media

Table VII — Skill Triggering (per-setup activation counts)

## Why this angle

Core idea: good audit guidance only helps if the agent actually opens and follows it — carried by the post's line "skills only help if agents open them". Chose the 40/40 vs 0/40 same-harness contrast because it isolates model capability from harness design, the paper's strongest causal point. Left out award swings, cost deltas and the 37-category taxonomy as high-variance or secondary detail.
