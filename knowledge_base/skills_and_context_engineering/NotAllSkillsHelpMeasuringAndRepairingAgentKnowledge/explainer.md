> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Not All Skills Help: Measuring and Repairing Agent Knowledge — In Plain Language

## What is this about?

Many computer-using AI agents learn by saving tips from past wins.
A tip might say "always page through all results" or "double-check names before paying."
Bundled together, these tips form a skill library that is pasted into the prompt.

Until now, an AI judge decided which tips to keep and when to use them.
Nothing ever tested whether a tip actually helped.
This paper asks a simple question: what if some tips help sometimes and hurt other times?

The answer is yes — most tips do both.
The authors built a system called ASSAY that measures each tip, fixes the library, and then hides risky tips per task.

It was tested on 7 models from 4 providers, on two testbeds: AppWorld shopping-style computer tasks and retail customer-service chats.
Every model improved on AppWorld, with a new best score of 69.3% on the hardest split.

## Why does it matter?

Because good advice in the wrong place becomes bad advice.
A thorough-checking rule saves a messy shared-expense task but wastes time on a simple one-click buy.
A pagination rule helps when browsing many products but burns the step budget on a targeted purchase.

Three problems follow from judging tips by gut feeling alone:

- Helpful and harmful effects cancel out in the average, so a tip looks "fine" while quietly hurting half the tasks.
- On hard tasks, a full untested library can make the agent worse than having no library at all.
- Similarity search cannot fix this: a tip can look topically relevant and still be harmful.

Measuring instead of guessing turns the library from a grab-bag into a tool the agent can trust.
The biggest win comes not from deleting bad tips globally, but from matching tips to tasks at run time.

## How does it work?

Think of it as a small drug trial for tips: try tasks with and without each tip, then keep what works where.

**1. Measure with random masks.**
Run a small practice set (15 tasks) many times (12 random masks), each time randomly including each tip with 40% chance.
For each tip and task, compare success when the tip was present versus absent.
That difference is the causal score: positive means helped, negative means hurt.

**2. Repair the library offline.**
Average each tip's scores for a global score, and take max-minus-min for a variation score.
High variation means "helps here, hurts there" — over 90% of tips looked like this.
Then in order: split mixed tips into two conditional versions ("use IF browsing, avoid IF targeted buy"), retire near-useless tips, merge near-duplicates.
A safety gate keeps the old tip if the repair ever lowers practice-set scores.

**3. Hide risky tips per new task.**
For a new task, find the 8 most similar practice tasks, average their scores with similarity weights, and hide any tip predicted to hurt.
A few core safety templates are always kept, and if too many tips would be hidden, fall back to the full library.
On 417 hard tasks this hid about 5-6 tips per task, and was the largest source of gain (+7.5 points).

In short: the judge invents tips, but measurement decides what stays and what shows up.

## Where can this be used?

Anywhere an agent reuses pasted-in know-how:

- Shopping, email, calendar, and payment assistants where tasks range from one-step lookups to multi-step purchases.
- Customer-support bots where read-only questions are easy but returns, exchanges, and cancels need careful procedures.
- Any team that curates prompt libraries, playbooks, or memories and today relies only on an AI reviewer.
- Research groups comparing skill methods, since the same measure-fix-hide loop sits on top of any existing tip generator.

It needs no retraining — only a small practice set and about 180 trial runs per model — and it recomputes scores per model because what helps one model may not help another.

The limit: when the base model is already very strong on a domain, extra tips add little, and coverage of the practice set matters for hard new tasks.

## Conclusions & takeaways

- Most agent tips are conditionally helpful: they help on some tasks and hurt on others.
- Global averages hide this danger; you must measure per tip per task.
- The fix is measure, then restructure, then hide per task — with fallbacks so you never do worse.
- Result: consistent gains across models and testbeds, including state of the art without changing model weights.
- Practical rule: let creativity propose knowledge, but let experiments dispose it.

## Jargon decoder

| Term | What it means in plain words |
|------|-------------------------------|
| Skill library | A list of short reusable tips pasted into the agent's prompt. |
| Causal heterogeneity | One tip helps on some tasks and hurts on others. |
| Randomized masking | Randomly leaving tips in or out across trial runs to test their effect. |
| Attribution matrix | A table of scores showing whether each tip helped or hurt each practice task. |
| Global score | A tip's average effect across all practice tasks; can hide mixed effects. |
| Heterogeneity score | How much a tip's effect swings between its best and worst task. |
| Per-task masking | Hiding tips predicted to hurt this specific new task, just for that task. |
| Development gate | A safety check: keep the old version if a fix lowers practice-set success. |
