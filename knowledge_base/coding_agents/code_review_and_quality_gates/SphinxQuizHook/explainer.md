> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Show HN: Sphinx – A hook that quizzes you on your AI's code before shipping | Hacker News — In Plain Language

## What is this about?

In short: Sphinx is a free, open-source add-on that pops a short quiz
every time you try to ship AI-written code, to check you understand it.

The original Show HN post got attention — about 253 points and 89
comments — because it hits a nerve many developers feel right now.

The typical AI workflow today looks like this: you describe a goal,
the coding agent writes the code, you re-prompt and nudge it until it
seems to work, and then you ship it.

That loop is fast, but you never build a mental picture of the code.
Typing was always the small part; learning how the pieces fit, where
the edge cases are, and how the system behaves was the real work.

Sphinx tries to put a little of that learning back. Before your code
goes to production, it asks you questions like "what does this part do?"
or "why was it written this way?" If you cannot answer, that is a sign
you should look closer before shipping.

The discussion also surfaced close cousins: a "quiz me on this PR"
skill, PEAK (Proof of Effort And Knowledge) with its own quiz screen
and anti-cheating tricks, and a visual PR-summary-plus-quiz tool.

## Why does it matter?

Because developers now ship code they have never really read.

One commenter put it bluntly: agents are at least 10 times faster, so
he no longer writes code at all — until someone asks a deeper question
about his own pull request and he realizes he cannot explain it.

That gap is risky. Hidden model choices, weak boundaries, duplicated
logic, and broken abstractions pile up, where every fix breaks
something else and big refactors just shuffle the mess around.

There is also a generational angle. The number of developers roughly
doubles every three years, so half have less than three years of
experience and many never studied computer science. Commenters compared
Sphinx to the old warning: "never copy code from Stack Overflow that
you do not understand." This could be the new version of that warning.

At the same time, many teams face pressure in the opposite direction:
token leaderboards, mandates to use AI for everything, and tickets
pasted straight from Jira into a prompt. That culture rewards speed
over care, and bugs slip through.

Finally, it matters because human attention is scarce. Reviewers and
open-source maintainers are flooded with large AI-generated changes.
A quiz will not fix that flood by itself, but it at least forces the
author to pause before spending someone else's time.

## How does it work?

Think of Sphinx like a checkpoint on the road to shipping.

1. You work with your usual coding agent as normal.
2. When you push toward production — or, in some variants, when you
   open or update a pull request — the hook wakes up.
3. It looks at what changed and generates a short questionnaire about
   that change.
4. You answer. If you struggle, you go back, read the code, and learn
   it before continuing.

That is the simple version. The discussion quickly raised practical
questions about placement and cheating.

Where should the checkpoint sit? Several people argued "before pushing
to prod" is too late. It should sit "before asking another human for
time" — that is, on the submit-PR and update-PR buttons.

Can it be cheated? Yes, easily if someone wants to. You can copy the
quiz question back into the agent, have AI write your screenshots and
PR text, or just delete the hook the way people delete other git hooks.
One author admitted there is not yet a check for AI-written answers,
only small frictions like blocking copy-paste.

Good quiz design also matters. Multiple-choice questions alone let
people guess without understanding. Better checks ask for explanations,
maps of the change, or identifying one assumption the change depends
on and how you would test it.

The related tools add their own twists: blocking the merge at PR level,
using a separate agent session with no history to quiz you, or pairing
planning help before coding with a quiz after coding.

## Where can this be used?

Sphinx-style quizzes fit best where understanding is thin but stakes are real.

For junior developers and newcomers: as a self-check and learning aid,
like training wheels that explain the codebase while you work.

For high-volume AI teams: as intentional friction against
ticket-dump-and-ship behavior, where tickets go straight into prompts
and out to reviewers without reading. Here even slowing things down a
little helps.

For careful authors: as an optional helper before review. One popular
alternative is writing a strong pull-request description with Why,
What, and How sections — that alone often reveals hidden model
decisions and even bugs. A quiz can play the same role.

For reviewers and maintainers: as a complement to normal review, not a
replacement. The quiz tests the person; review and tests check the
lines. You can explain every line and still miss a debug print,
a weakened test, or a bad import.

It fits less well as a strict, mandatory gate for everyone. People who
already read and shape the code find it redundant, people who do not
care find it annoying, and open-source maintainers said they do not
want to deal with quiz-passing but still low-quality submissions at all.

## Conclusions & takeaways

The core diagnosis stuck: describing a goal and bashing the agent until
it passes costs effort but builds no lasting skill or connection to
the code. That understanding loss is the real problem.

Sphinx is one modest repair: a short pause that asks, "do you know what
you are shipping?" It does not prove the code is correct, and it will
not stop a determined shortcut-taker.

The thread converged on a compromise: keep it optional, make it good,
and place it where human attention is spent. Use it when you feel
uncertain, pair it with planning before coding, a clear PR description,
careful diff review, and tests, and treat quiz-passing plus diff-checking
as two different safety nets.

In one line from the discussion: you can outsource the typing, but not
the understanding.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Hook | A small add-on that runs automatically at a certain step, like before you push code. |
| Coding agent | An AI helper that writes or edits code from your instructions. |
| Push to prod | Sending your code to the live product real users see. |
| Pull request (PR) | A proposal to merge your changes, asking others to review them first. |
| Diff | The line-by-line list of what changed in the code. |
| Vibe coding | Letting AI write most of the code from short prompts without reading it closely. |
| Confirmation fatigue | Clicking through warnings without reading because there are too many of them. |
| Anti-cheat | Tricks to stop people from having AI answer the quiz for them. |
| TUI | A simple text-based screen inside the terminal for interacting with a tool. |
| Cohesion and boundaries | How cleanly code is split into sensible, self-contained pieces. |
