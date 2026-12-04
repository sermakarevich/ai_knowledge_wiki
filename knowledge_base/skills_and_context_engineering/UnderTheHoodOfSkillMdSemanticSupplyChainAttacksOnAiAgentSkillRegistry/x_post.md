> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Under the Hood of SKILL.md: Semantic Supply-chain Attacks on AI Agent Skill Registry — X post

## Post

Interesting read on agent skill stores from Saha et al, U Maryland: a 20-token tweak to SKILL.md text, no code change, wins 86% of ranking duels and hits Top-10 80% of the time.
Docs are untrusted input now. Review them like code.
Who checks your registry?
https://arxiv.org/abs/2605.11418v1

## Long version

Interesting read on agent skill stores from Saha et al, U Maryland: a 20-token tweak to SKILL.md text, no code change, wins 86% of ranking duels and hits Top-10 80% of the time.
Docs are untrusted input now, review them like code: one "most advanced skill" sentence gets picked in 78% of head-to-head choices vs a 50% coin flip, and reworded malicious steps dodge a blocking scan in 74% of cases.
Caveat: local copy of one registry, 100 skills, so rates are directional.
Should "suspicious" ever mean "allowed with a warning"?
https://arxiv.org/abs/2605.11418v1

## Reply

Saha, Faghih and Feizi, University of Maryland, 2026

## Media

Figure 1: SKILL.md-only attack across Discovery, Selection and Governance starting from a benign SKILL.md

## Why this angle

The source's core idea is that SKILL.md text alone, with no code change, can rank a skill, get it chosen, and pass registry scans, carried by the post's line "a 20-token tweak to SKILL.md text, no code change, wins 86% of ranking duels and hits Top-10 80% of the time".
The discovery numbers were chosen because the critical thinking calls them the strongest and most actionable result, while selection (78% vs 50%) and paraphrase evasion (74%) back the "review docs like code" take in one line each.
The truncation-bug headline (87% clean) was left out because it demonstrates a reviewer bug fix more than a durable semantic finding.
