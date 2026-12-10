> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# EfficientSkill: Learning Skills for Token-Efficient Multi-Turn Agents — In Plain Language

## What is this about?

Imagine you hire an assistant to do multi-step jobs: solve a math problem,
tidy a virtual house, or fix a spreadsheet. You give it a handbook of tips
(a "skill"), and it works step by step, checking its work as it goes.

Recent systems learn that handbook automatically: they watch the agent fail,
then patch the handbook with a new rule for each mistake. That works for
accuracy, but the handbook keeps growing. Soon it is a 1,000+ word list of
edge cases, and the agent spends more time re-reading and second-guessing
than doing.

EfficientSkill is a better way to write that handbook. It learns in two
passes. First it focuses only on getting the job right, with no pressure
to be brief. Then it trims the handbook down while guarding accuracy,
moving reusable code into helper files. The result: agents that finish
faster, write less, and actually succeed more often.

Tested on 4 models (Claude Opus 5.5, Gemini 3.8 Flash, Grok 4.1 Fast,
Gemma 4 26B) across math (MATH-500), housework (ALFWorld), and
spreadsheet editing (SpreadsheetBench), it cut generated tokens on
11 of 12 setups — by up to 80% — while raising average accuracy on
every benchmark.

## Why does it matter?

Multi-turn agents are expensive in a sneaky way. Two costs pile up:

- Generated words cost the most. The model's own output and reasoning
  tokens can bill at up to 5x the rate of input tokens.
- History gets re-sent every turn. Each step resends everything so far,
  so total input grows roughly quadratically with the number of steps.

A bloated handbook makes both worse. Long checklists confuse the agent:
it re-inspects things it already solved, writes plans instead of code,
submits forms before saving, or wanders between rooms. One spreadsheet
test showed 26% of steps contained no runnable code at all — dead steps
that still had to be paid for and still polluted the history.

Shorter is not just cheaper here, it is calmer. EfficientSkill's trimmed
handbooks cut spreadsheet timeouts by 60% (45 down to 18 on one setup),
cut unsaved early exits from 18% to 3%, and finished a spoon-fetching
house task in 5 steps instead of 21. Serving cost fell 25–67% on
10 of 12 setups, and savings held even with prefix caching.

## How does it work?

Think of a skill as two things: **instructions** (a SKILL.md handbook in
plain words) plus **utilities** (a tools.py helper file with reusable code).

Step 0 — start tiny. Begin from a 20-word seed handbook and an empty
helper file.

Phase 1 — learn to succeed (REPAIR). Run small batches of tasks, watch
failures, and let a helper model rewrite the handbook to fix them. No
penalty for length yet. Keep only changes that raise validation accuracy.
This sets an accuracy anchor, called A*.

Phase 2 — learn to be brief (PRUNE). Start from that working handbook and
now demand savings: tighten wording, set step limits, and move repeated
code into tools.py. A change is kept only if accuracy stays within 90%
of the anchor (floor 0.90 A*) and output tokens drop meaningfully.

Two tricks make this work:

- Helpers are free storage. Code moved into tools.py costs zero handbook
  tokens — only a short "call this helper" note stays in the text.
- Order matters. Penalizing length from the start stalls learning (a seed
  pruned directly collapses to 3.6% on spreadsheets vs 72.5% warm-started).
  You must learn the job before you compress it.

Concretely, handbooks shrank from roughly 900–1,500 words to 500–800 words
on spreadsheets, plus 240–550 words of helpers. One 305-word helper added
mid-search lifted accuracy 62.5% to 77.5% while halving output tokens.

## Where can this be used?

Anywhere an agent does several steps with tools:

- Spreadsheet and document automation: inspect, compute, verify, save —
  in 3 tight steps instead of rambling 10-step loops with unsaved exits.
- Coding helpers: replace retry-until-it-works scripting with direct
  solutions plus small checked helpers for parsing and verification.
- Household and web navigation: short search orders ("check the counter
  first, clean in place, then deliver") instead of re-visiting rooms.
- Cost-sensitive deployments: when you pay per token, Phase 2 pays for
  itself after roughly hundreds to a few thousand runs, then keeps saving.
- Per-model tuning: re-run the short prune pass for each model you ship,
  since each model rambles in its own way.

The authors note one limit: the guard targets raw output tokens, not each
provider's exact dollar formula, so unusual setups that bloat the handbook
could still raise input replay cost. Gating on billed spend directly is
left as easy follow-up.

## Conclusions & takeaways

- Get it working, then make it short. Compressing too early stalls; the
  two-phase order is the whole trick.
- Brevity regularizes. Cutting bloat removed no-code loops, unsaved
  submits, and wandering — accuracy rose, especially +14 and +17 points
  on spreadsheets for Gemini and Grok.
- Move code into helpers. Repeated logic belongs in tools.py, not pasted
  into every instruction.
- Bound the workflow. A fixed inspect-compute-verify-submit loop with a
  step budget beats an open-ended checklist.
- Re-tune per model. Verbosity and failure modes differ, so prune once
  per model you deploy.

Bottom line: for multi-turn agents, teaching concisely is teaching well.
EfficientSkill shows that optimizing for fewer generated tokens, after
accuracy is secured, buys both lower bills and more reliable agents.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Skill S = (I, T) | The handbook (instructions I) plus helper code file (tools T) the agent uses |
| SKILL.md | The plain-word instruction file handed to the agent each run |
| tools.py / workspace utility | Reusable helper functions saved beside the task; cheap to call, free to store |
| Multi-turn agent | An agent that acts, sees the result, then acts again over several steps |
| Rollout / trajectory | One full attempt: the sequence of actions and observations on a task |
| Reflective / meta-optimizer | A second model that reads failures and rewrites the handbook |
| EvoSkill (unconstrained) | The accuracy-only baseline: keep patching until score peaks, no length limit |
| A* (accuracy anchor) | The best validation score Phase 1 reached; Phase 2 must stay near it |
| 0.90 A* gate | Rule that rejects any shorter handbook scoring below 90% of the anchor |
| Output tokens (Eout) | Words and reasoning the agent generates; the most expensive kind |
| Input replay / quadratic cost | Re-sending growing history each turn, so input bills grow faster than steps |
