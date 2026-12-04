> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# SkillRouter: Skill Routing for LLM Agents at Scale — In Plain Language

## What is this about?

Imagine an AI coding assistant with a giant toolbox of 80,000 specialized
skills: one skill knows how to scan dependencies for vulnerabilities,
another knows how to transcribe audio, another tunes HVAC controllers.

The assistant cannot read all 80,000 manuals for every request.
It must first pick a shortlist — say, the top 1 or top 10 — and only
then do the work. That picking step is called skill routing.

This paper studies routing when the toolbox is huge and many skills
look alike. It builds a test with about 80,000 real skills and
75 expert-checked tasks (24 needing one skill, 51 needing several),
plus a second check with 256 extra tasks.

The big discovery: today's assistants usually route using only a
skill's name and one-line description. The full instruction manual
(the "body", typically ~700 words vs. a ~21-word description) is hidden
from the agent at first. When the router is also denied the body,
accuracy collapses by 37–44 percentage points.

In other words, the short label is not enough. The know-how that
distinguishes "video-explorer" from "speech-to-text" lives inside
the manual, not on the cover.

SkillRouter is the authors' fix: a small, fast, body-aware router
that reads the full manual when choosing.

## Why does it matter?

A wrong shortlist is hard to recover from. If the agent is handed
the wrong tool, planning and execution mostly fail from there.

The paper shows this end to end with four coding agents:

- With no skills, agents succeed about 15% of the time.
- With perfect (oracle) skills, about 33%.
- With the best existing router, about 26%.
- With SkillRouter, about 28% — recovering roughly 71–73% of the
  possible gain, versus ~60% for the baseline.

Two concrete stories make it vivid:

- Dependency audit: the baseline picks a generic "dependency-security"
  skill and every agent fails (0/12). SkillRouter picks the specific
  offline scanner and every agent succeeds (12/12).
- Video indexer: the user says "video tutorial", the baseline grabs a
  video tool (0/12), while SkillRouter understands the real job is
  transcription and picks "speech-to-text" (9/12).

There is also a practical angle: the small SkillRouter (1.2 billion
parameters) beats a 13× larger baseline system (16 billion), serves
answers in ~0.5 seconds instead of ~2.9 seconds (5.8× faster), and uses
less GPU memory. Better routing does not have to mean a bigger model.

## How does it work?

SkillRouter is a two-step "retrieve then re-rank" pipeline.
Think of it as a fast librarian plus a careful judge.

Step 1 — Fast retrieval (SR-Emb-0.6B).
A 0.6B embedding model turns the task and every skill (name +
description + body) into vectors, pre-computed offline. For a new
task it finds the top 20 candidates by similarity. This step alone
reaches ~65% top-1 accuracy, already beating a 13× larger base model.

It was trained on ~38,000 synthetic task–skill pairs (machine-written
tasks averaging ~160 words), each paired with 10 hard negatives:
4 semantically similar, 3 word-overlap (BM25), 2 same-category,
and 1 random. Crucially, ~10% of those negatives were false alarms —
duplicates under different names — removed by a three-layer filter
(same name, body-text overlap > 0.6, embedding similarity > 0.92).
That cleaning alone adds ~4 points of accuracy.

Step 2 — Careful re-ranking (SR-Rank-0.6B).
A second 0.6B model reads the task plus each of the 20 candidates
side by side and compares them against each other (listwise ranking),
not one by one in isolation. On lookalike candidates this matters
enormously: listwise training reaches 74.0% vs. only 43.3% for
one-by-one scoring — a ~31-point gap.

Together the 1.2B pipeline reaches 74.0% top-1 accuracy on the main
test (vs. 68.0% for the strongest 16B baseline), and 64.1% on the
held-out transfer test (vs. 63.7%). A bigger 8B+8B version reaches
76.0% / 73.0%, but most of the gain already comes from the small one.

The authors double-check that the gap is really about function, not
length: attention concentrates on the body even after adjusting for
length, long descriptions still show a 32–50 point gap, and even
rewritten "perfect" descriptions leave a 5–12 point deficit.

## Where can this be used?

- Coding assistants (Claude Code, Codex, OpenClaw style) that carry
  large skill libraries and must pick tools before acting.
- Company-internal tool catalogs and community skill marketplaces,
  where many contributors upload overlapping skills under different names.
- Any agent with "progressive disclosure": show only names at first,
  but let the router peek at full manuals behind the scenes.
- Cost-sensitive serving: replace a 16B routing stack with a 1.2B one
  that is faster, cheaper, and more accurate on top-1 picks.
- Hard cases to watch: multi-step chains (e.g. fraud detection → PDF
  table extraction) and niche multi-skill engineering domains, where
  the compact router still misses and larger domain knowledge helps.

## Conclusions & takeaways

- Short labels mislead. In crowded skill pools, name + description
  routing loses 37–44 points versus reading the full skill body.
- The missing signal is functional detail, not text length or
  sloppy descriptions — proven by attention, stratification,
  and rewrite controls.
- A compact recipe works: synthetic training + false-negative
  cleaning + listwise re-ranking at top-20 reaches 74.0% top-1,
  beating a 13× larger baseline while serving 5.8× faster.
- Routing gains transfer: they hold on a fresh 256-task set without
  retraining and lift real agent success, especially for stronger
  agents (+3.2 points for Claude Sonnet/Opus vs. +0.9 for weaker ones).
- Limits remain: the core test is only 75 tasks, full-set recovery
  (all skills in top 10) still favors the big baseline, and multi-hop
  prerequisite reasoning is an open failure mode.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Skill | A reusable mini-manual: name, short description, and full body with steps and tool rules |
| Skill routing | Picking the right skill(s) from a huge pool before the agent starts work |
| Hidden-body asymmetry | The router may read full manuals, but the agent initially sees only names and blurbs |
| Hit@1 | How often the very first pick is correct |
| Recall@K / MRR@10 / FC@10 | How many needed skills appear in the top K; how high the best pick ranks; whether all needed skills are in the top 10 |
| Bi-encoder retriever | Fast matcher that compares task and skill vectors to get top 20 |
| Cross-encoder reranker | Careful reader that compares the 20 finalists side by side |
| Hard negatives | Lookalike-but-wrong skills used in training to teach fine distinctions |
| False-negative filter | Cleaning step that removes training "wrongs" that are actually duplicates |
| Listwise vs pointwise | Judging candidates together as a group vs. scoring each alone |
| Easy / Hard tiers | The normal 78K pool vs. the same pool plus 780 tricky LLM-made decoys |
| SkillBench-Supp | A second 256-task, 77K-skill check built with a different generator to test generalization |
