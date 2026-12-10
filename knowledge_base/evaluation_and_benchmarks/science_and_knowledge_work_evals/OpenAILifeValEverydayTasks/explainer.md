> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# @dair_ai — 2026-11-05T13:41:04+00:00 — In Plain Language

## What is this about?

This is about OpenAI's LifeVal project.

The basic question is simple: what everyday jobs would real people actually pay an AI assistant to do for them?

To answer it, OpenAI did two things.

First, they asked 3,837 people in the United States to rank 148 everyday life tasks by what they would pay an assistant to handle.

Second, they turned the most valuable tasks into 169 test tasks for AI agents.

Think of it like an exam for AI helpers, built from real life.

The exam covers things like managing money, moving to a new apartment, looking for a job, and finding childcare.

Each test is based on a real person who has done that task many times, using their own ChatGPT conversations, memories, and files.

In short: find out what people value, then build realistic tests around those exact jobs.

## Why does it matter?

Most AI tests check school-like skills: math, coding, quiz questions.

This one checks life skills: the messy jobs that eat up evenings and weekends.

That matters for three reasons.

First, it shows where the real demand is.

The 148 ranked tasks are worth over $1.7 trillion per year in total. That is not a small niche. That is a huge part of daily life.

Second, it shows where today's AI still fails.

Scores do rise from GPT-5.2 to GPT-6 Astra, so newer models are better. But the most common failure is still the same for every model: a wrong answer or a bad recommendation.

Often the correct fact was already there, sitting in the user's past chats, and the model simply missed it.

Third, it gives builders a clear target.

On test points tied only to past conversations, the win rate was 33%. On test points tied to saved memories, it was 48%.

So remembering is not enough. The assistant must also find and use what was said weeks ago.

That gap is where better products will win.

## How does it work?

LifeVal works in four steps.

Step 1: ask people what matters.

Survey 3,837 US consumers. Rank 148 life tasks by willingness to pay.
Add up the value: over $1.7 trillion per year.

Step 2: pick the most valuable tasks and make them testable.

Turn them into 169 agent tasks.

Each task is written by someone who has done it many times in real life. They bring their own ChatGPT conversations, memories, and files, so the test feels like a real situation, not a made-up puzzle.

Step 3: make each test fair and repeatable.

Every task ships with three things: a rubric, a working environment, and an offline copy of the web.

A rubric is a checklist for grading. The environment is the sandbox where the agent works. The offline web copy means the test does not break when real websites change.

Each task then passes three rounds of human review before it counts.

Step 4: run models and study the mistakes.

Test GPT-5.2 through GPT-6 Astra. Scores rise steadily, which is good.
Then look closely at failures.

The pattern: wrong answers often come from missed facts in past chats.
The lesson for builders is direct: test whether your agent actually
finds what the user told it weeks ago.

## Where can this be used?

This is useful anywhere an assistant must handle personal, ongoing jobs.

Personal finance help: budgets, bills, bank statements, tax papers.
The assistant must remember numbers and dates the user shared before.

Moving house: compare apartments, track costs, plan dates, read contracts.
Many small facts live across old messages and files.

Job search: track applications, tailor resumes, prepare for interviews, remember what the person wants and what they already tried.

Childcare and family logistics: find options, compare prices and hours, remember ages, locations, allergies, and preferences.

More broadly, it applies to any long-term assistant product: customer support with history, health and travel planning, small-business admin, or a home organizer.

The rule is the same: if the job lasts weeks and spreads across chats, files, and memories, LifeVal-style testing applies.

## Conclusions & takeaways

The big idea is plain: test AI on the life tasks people would pay for, not just on academic puzzles.

What we learn is also plain.

People place huge value on help with everyday tasks. Better models do score higher, from GPT-5.2 to GPT-6 Astra. But the top failure is still giving wrong answers because the model missed a fact from the user's own past chats.

The practical takeaway for anyone building assistants with memory: do not only check that facts are saved.

Check that the agent finds and uses them at the right moment,
especially facts from weeks ago.

That is the difference between an assistant that sounds smart
and one that is actually helpful in real life.

## Jargon decoder

| Term | What it means in plain words |
|---|---|
| LifeVal | OpenAI's test set for everyday life tasks, built from what people would pay for. |
| Agent task | A job the AI must do on its own, using tools, files, and memory, not just answer a quiz. |
| Willingness to pay | How much money a person would spend to get help with a task; used here to rank importance. |
| Rubric | A written grading checklist that says what counts as a good answer. |
| Working environment | A safe sandbox where the agent can click, read files, and work without breaking anything real. |
| Offline copy of the web | A frozen snapshot of web pages, so tests give the same result every time. |
| Human review | Real people checking each test three times for quality and fairness. |
| Past chats | Old conversations with the user, where useful facts may be buried. |
| Saved memories | Short notes the system has stored about the user, easier to read than full old chats. |
| Win rate | How often the model gets a test point right; 33% means about one in three. |
