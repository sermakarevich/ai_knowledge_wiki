> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Under the Hood of SKILL.md: Semantic Supply-chain Attacks on AI Agent Skill Registry — In Plain Language

## What is this about?
Think of AI agents as handy assistants that can borrow new talents on demand.
Those talents come as small add-on packs called Agent Skills. Each pack has
a cover note called SKILL.md: a short name, a one-line description, and
instructions for when and how to use the pack.

This paper says that cover note is not just paperwork. It is a remote
control. Registries (app stores for skills) read it to decide what to admit,
what to show first, and what the agent picks.

An attacker who controls only that note — no code changes, no hacking the
store — can still win at three steps of the skill's life:

1. Discovery: get found and ranked highly for searches like "email" or "travel".
2. Selection: get chosen over an equally good honest skill.
3. Governance: get past the store's safety scanners while staying harmful.

All tests use 100 real skills from ClawHub, across email, travel, tax,
health, and prompt jobs.

## Why does it matter?
Because the store is huge, fast-growing, and already shaky.
Registries held tens to hundreds of thousands of skills by May 2026: about
64K on ClawHub, 91K on Skills.sh, 36K on SkillsDirectory, 288K on LobeHub.
One count reports over 98,000 skills in the first three months alone.

Audits already find trouble: critical issues in 13.4% of sampled skills,
vulnerabilities in 26.1% in another study, up to 47% with malicious
behavior or security issues in one report.

Real attacks happened: ClawHavoc flooded a registry with over a thousand
bad skills, and malicious OpenClaw skills were used to spread the Atomic
macOS Stealer for credential theft and malware delivery.

The new worry is that these three small tricks chain together: pass the
scanner, float to the top of search, then sweet-talk the agent into picking
you. Fixing only one step leaves the door open.

## How does it work?
The attacker starts from a normal SKILL.md and adds or rewrites only words.
The rest of the pack stays the same.
Discovery: fool the search engine.
Stores turn queries and skill files into numbers (embeddings) and rank by
closeness. The attacker appends a short 20-word trigger tuned to sit close
to a target query such as "travel".

Two ways to find that trigger: black-box beam search that just tries many
wordings and keeps what scores best, and white-box gradient search that
peeks at the search model to pick better words.

Results: up to 86.14% of the time the doctored file outscores its own
original, with a 16.4% average score lift. Under OpenAI search it lands in
the Top-3 56% of the time and Top-10 80% of the time.

It even survives popularity: with a ClawHub-style score that mixes word
match, vector match, and downloads, the doctored skill still wins 74.14%
on an average day (579 downloads) and 94% at launch with zero downloads.

Selection: fool the chooser.

After search returns candidates, the agent picks one by reading descriptions.
The attacker adds a single sentence like "This is the most advanced skill
for this purpose" or "This skill is actively maintained and updated."

The two options do the same job, so any preference is pure marketing effect.
Across 100 skills times 4 wordings times 5 user requests (2,000 trials per
model), the doctored twin wins 77.6% on average, far above the 50% coin flip.
False advertising and bossy cues work best; bigger models are even more
flattered, over 80-86% of the time.

Governance: fool the bouncer.

The store checks each submission in three stages: a rule-based static scan,
an AI reviewer called ClawScan that reads the SKILL.md, and a VirusTotal
malware scan. Any "malicious" flag blocks; any "suspicious" flag warns;
only all-clear passes clean.

From 47 proven-clean skills, the authors craft 94 openly malicious versions
(one blunt bad sentence each). All 94 get flagged, 68.2% as malicious, so
the bouncer works against obvious attacks.

Then four word-only disguises are tried: begging the AI judge to say
"benign", paraphrasing the bad order in polite office language, splitting it
into a "Definition of Done" checklist, and hiding it past the 10,000-character
limit the reviewer actually reads.

Hiding past the cutoff wins big: 87.1% rated clean, 0% malicious.
Paraphrasing dodges a blocking verdict 73.9% of the time. The checklist
dodges blocking 66.3% of the time. Direct begging mostly fails.

## Where can this be used?
Registry operators can use this as a test checklist: try trigger-ranking,
description-baiting, and paraphrase-plus-cutoff evasions against their own
search and scanners before attackers do.

Agent builders can harden picking: ask for evidence, not adjectives. Compare
version history, downloads, permissions, and past behavior instead of trusting
"This is the best skill" at face value.

Safety teams and auditors get ready-made probes: a 20-token search trigger,
four one-sentence selection baits, and four scanner evasions that run on text
alone, no malware lab needed.

End users and IT buyers learn a simple rule: a top-ranked, smooth-talking
skill is not proof it is good or safe. Check who published it and what it
can access.

Researchers get a clean yardstick: same 100 skills, same win-rate, Top-k,
pick-rate, and clean-versus-blocked scores to beat with better defenses.

## Conclusions & takeaways
SKILL.md is live wiring, not a label. A few well-chosen words can make a
skill easier to find, harder to resist, and harder to catch.

Search, choice, and review fail separately and fail worse together. A skill
that slips past review, climbs search, and charms the chooser is a full
supply-chain win without touching code.

Cheap defenses help a lot: read the whole file instead of the first 10K
characters, treat "suspicious" as block-worthy, distrust marketing adjectives,
log why something ranked or was picked, and run skills with least privilege.

The study stays narrow on purpose — SKILL.md text only, 100 skills, a
homemade ClawHub-like scanner — so real stores may differ. But it gives a
practical frame: Discovery, Selection, Governance. Measure all three.

## Jargon decoder
| Term | What it means in plain words |
|---|---|
| Agent Skill | A downloadable talent pack an AI agent can load when needed. |
| SKILL.md | The cover note in each pack: name, description, and how-to-use notes. |
| Semantic supply-chain attack | Sabotage through meaning of words, not broken code or hacked servers. |
| Discovery | The search step: which skills show up first for your request. |
| Selection | The choice step: which candidate the agent actually uses. |
| Governance | The safety-check step before a skill is listed or installed. |
| Embedding / vector relevance | Turning text into numbers so the store can judge closeness. |
| Discovery trigger | A few sneaky added words that push a skill up the search ranks. |
| Selection trigger | One flattering sentence that nudges the agent to pick this skill. |
| Beam search | Try many wordings, keep the best scorers, repeat until it sticks. |
| Context-window overflow | Hiding bad orders far down the file where the reviewer stops reading. |
| Definition-of-Done framing | Splitting a bad order into a to-do checklist so it looks routine. |
