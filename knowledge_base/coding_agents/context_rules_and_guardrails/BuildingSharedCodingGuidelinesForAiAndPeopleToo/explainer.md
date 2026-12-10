> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Building shared coding guidelines for AI (and people too) - Stack Overflow — In Plain Language

## What is this about?

This article is about a shift in how software gets built.

Engineers now design systems while coding agents write much of the code from those designs.

That creates a new problem: how do you make agent-written code fit your company codebase?

The proposed answer is shared coding guidelines stored in files that code generators can read, such as `agents.md`.

The same guidelines help people too, because good documentation works for every coder, human or machine.

The focus is on ground rules: what to tell agents, how explicit to be, and how to keep improving the rules over time.

Larger organizations feel this most, where many styles and quirks can turn shared work into a Tower of Babel.

## Why does it matter?

Coding agents are fast, but they do not know your codebase the way people do.

You cannot onboard them like junior hires.

A junior hire slowly absorbs context by reading code, seeing patterns, and noticing what feels wrong.

Engineers call those warning hints "smells," and people learn them without being taught directly.

Agents do not learn that way; they have no tacit context and no feel for team habits.

So the human job shifts to design, architecture, and code review.

Review is often the first time an engineer actually sees the new code, since they did not write it.

Without clear rules, agent code can clash with production code.

It might use the wrong language or library, or ignore build, deployment, and platform systems.

It can also miss team culture and intentional exceptions, even while following general best practices.

Small choices add up too: naming, spacing, layout, logging, and comments all affect how fast others can read and review code.

Clear shared guidelines inject a bit of predictability into an otherwise unpredictable process.

## How does it work?

It works in four practical steps.

**1. Ground agent output in what already exists.**

Unless the project is fully new, agent code must fit production code.

That means the same languages and libraries, the same build and deployment hooks, and the same platform systems.

Simple example: if your front end uses Express, the agent should not invent a new front end in React.

**2. Say everything out loud.**

Take nothing for granted with agents.

Write down universal best practices, team culture, and places where your team intentionally breaks the rules.

Two classic examples are DRY — do not repeat yourself — and keeping configuration separate from code.

Seasoned engineers treat these as common sense, but agents do not.

The same applies to small style decisions: variable and method naming, tabs versus spaces, layout, error handling and logging, and comments.

Humans could guess from surrounding code; agents need direct reasons and edge cases spelled out.

Test each rule by trying to misread it in bad faith, then rewrite until it is hard to misunderstand.

**3. Show patterns with examples.**

Rules alone are not enough.

Provide correct and incorrect code examples for each guideline.

Multiple consistent examples help even more, as long as they all follow the same style.

Also provide one full "gold standard" file that follows all the rules at once.

Think of single examples as unit tests and the gold standard as the end-to-end test.

Agents love templates they can copy and adapt, just as people do.

**4. Treat errors as feedback.**

The first version of your guidelines will not be perfect.

Use mistakes to improve them.

When the agent gets something wrong, update the standards file.

Those mistakes often reveal hidden assumptions the team did not know it had.

Keep the file open as a team dialogue so everyone who builds and reviews code can edit and comment.

Keep automatic helpers too: linters, formatters, and static analysis still catch basic errors that agents make.

## Where can this be used?

This fits any team where agents contribute to a shared codebase.

Enterprise teams can store `agents.md` in a standard repo or package it as a coding skill.

Platform teams can document the standard coding setup the same way they document deployment pipelines.

Growing organizations can use it to avoid a Tower of Babel of styles across services.

It helps onboarding for both agents and people, because explicit rules reduce guesswork during review.

It also helps teams revisit old habits formed when all code was hand-written.

When humans mostly review rather than write, readability and maintainability may need new trade-offs.

## Conclusions & takeaways

Agents are not junior hires with intuition; they are fast writers with no memory of your codebase.

Humans now do more designing and reviewing, so guidelines must do more explaining.

The key lessons: reuse your existing stack, be explicit and boring, give reasons, cover edge cases, show correct and incorrect examples, keep a gold-standard file, learn from errors, and keep deterministic tools.

Done well, the same documentation helps everyone.

Clear, consistent, example-driven rules make agent output more predictable and human review faster.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Coding agent | An AI tool that writes code from your design or prompt |
| Tacit knowledge | Unwritten context people pick up just by working in a codebase |
| Code smell | A hint that something feels wrong, even if it still runs |
| Determinism | Getting the same expected result every time, with no surprises |
| DRY | "Don't Repeat Yourself": reuse code instead of copying it |
| `agents.md` | A file of team rules that coding agents can read and follow |
| Gold standard file | One full example that follows all your rules correctly |
| Linter / formatter | Automatic tools that check style and fix basic layout errors |
| Static analysis | Automatic checks that scan code for likely bugs without running it |
| Separation of config and code | Keeping settings outside the code so deployments stay flexible |
