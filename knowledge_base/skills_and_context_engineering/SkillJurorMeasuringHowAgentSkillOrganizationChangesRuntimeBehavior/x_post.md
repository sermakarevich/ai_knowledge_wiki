> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# SkillJuror: Measuring How Agent Skill Organization Changes Runtime Behavior — X post

## Post

Interesting read on agent skills from Chen et al., Tongji/SJTU researchers: layout changes behavior.
Lean root + files on demand: more late fixes, routing not brevity
Good for repair, bad for strict. 3.85 vs 1.18 files, 189 vs 172/410, noise
Flat or split?
https://arxiv.org/abs/2606.11543v1

## Long version

Interesting read on agent skills from Chen et al., Tongji/SJTU researchers: layout changes behavior.
They kept content fixed: one flat file vs a lean root with files on demand, 82 tasks x 5 runs.
My take: routing, not brevity. Good for repair, bad for strict tasks.
Lean runs opened more (3.85 vs 1.18 files), came back later, turned reads into checks and fixes (uptake 3.92 vs 1.33 a run). Code reproduction went 0/5 to 5/5; strict numeric and schema tasks slipped.
Passes 189 vs 172 of 410, inside noise. Most lift is skill vs no skill: 29% none, 42% flat, 46% lean. Copy the router, not the +4.1%.
How do you keep yours: one flat file, or lean root plus parts?
https://arxiv.org/abs/2606.11543v1

## Reply

Chen et al., Tongji / SJTU / Shanghai Innovation Institute, 2026

## Media

Figure 5 — skill use spread into middle/late trajectory phases under Progressive Disclosure (5% bins)

## Why this angle

Core idea: skill organization changes runtime search behavior before it changes scores, carried by "Lean root + files on demand: more late fixes, routing not brevity".
Chose behavior plus the noise caveat over the +4.1% headline because the paired 95% interval (±6.0%) covers zero and most lift is skill vs no skill (29% to 42% to 46%).
Chose the repair-vs-strict split because the cases carry it: simpo-code-reproduction 0/5 to 5/5, while exoplanet and video-indexer strict passes slipped.
