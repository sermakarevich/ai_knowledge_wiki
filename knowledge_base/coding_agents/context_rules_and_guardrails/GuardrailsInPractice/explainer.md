> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Guardrails in Practice — In Plain Language

## What is this about?

This is a practical recipe for keeping Java code clean and safe
when much of it is written with help from AI coding assistants.

The core idea is simple: write your team standards down once,
then let machines check them automatically, every time.

It has two halves that work together:

1. Tell the AI the rules up front, in a plain file called AGENTS.md.
2. Check its work automatically with tools, hooks, and tests
   so bad code is stopped before it can be merged or shipped.

In short: define standards once, let machines enforce them,
and debug with confidence.

## Why does it matter?

AI assistants are fast and helpful, but they are unpredictable.

Different tools — and even different versions of the same tool —
write code in different styles. A tiny change in your request
can produce a very different answer.

Left alone, that leads to code that is hard to read,
hard to review, and hard to trust, no matter who wrote it.

Written rules alone do not fix this. People and AI agents
both skim documentation, forget details, and miss subtle requirements.
Manual review is slow and every reviewer judges differently.

Guardrails fix this by making the right thing easy
and the wrong thing fail loudly — automatically, on every run.

Good context means fewer mistakes. Automatic checks mean
mistakes never make it into the shared codebase.

## How does it work?

Think of it as layers of safety nets, from your laptop to production.

**1. Give the AI good instructions.**

AGENTS.md is a short, plain-language file at the top of your project.
It tells any AI assistant — and any new human — how this project works:
style, commands, rules, and examples.

You can add smaller AGENTS.md files deeper in the project
for special cases. Broad rules live at the top,
specific exceptions live close to the code.

**2. Check style, bugs, and design with three tools.**

All three run together in one command, like `mvn verify`:

- Checkstyle checks the surface: names, spaces, line length.
- SpotBugs looks for hidden bug patterns: forgotten null checks,
  unclosed files, wrong comparisons, risky threading code.
- ArchUnit checks the design: are layers respected,
  are there tangled dependencies, are banned shortcuts used?

If any check fails, the build fails. No green build, no merge.
Style stops being a matter of opinion and becomes a test result.

**3. Let the AI fix its own mistakes.**

The loop is: AI writes code, the build checks it,
the error report goes back to the AI, the AI fixes it,
and the build runs again — until everything passes.

Only then does a human review the result,
focusing on what the code does, not where the brackets go.

**4. Catch problems early, on your own computer.**

Shared commands in a Makefile give everyone — human or AI —
the same simple words for building, testing, and formatting.

Git hooks run quick checks before each commit or push,
so problems are caught on the laptop, not days later in CI.

**5. Keep guardrails running in production.**

Even good code can misbehave when it runs.
Health checks restart stuck services,
resource limits stop one service from breaking the rest,
and cluster policies reject workloads that break the rules.

## Where can this be used?

Any team writing Java with AI help can use this pattern,
whether it is one developer or a large organization.

It is most useful where consistency matters:
many contributors, many AI tools, or long-lived code
that must stay readable for years.

Start small. Pick one project for one week:
add an AGENTS.md file, turn on the three build checks,
and wire up shared Git hooks through the Makefile.

The same layered thinking applies beyond Java:
write the rules once, enforce them with machines,
check early and often, and extend the checks
all the way to where the software actually runs.

## Conclusions & takeaways

- Prompts are fragile, but written standards last.
- Tell the AI the rules up front so it has to guess less.
- Turn team agreements into automatic, blocking checks.
- Move checks as far left as you can: laptop before CI, CI before production.
- Each layer catches what the last one missed.
- When machines hold the standard, people and AI agents can move faster.

## Jargon decoder

| Term | What it means in plain language |
|------|---------------------------------|
| Guardrail | An automatic rule that makes good work easy and bad work fail fast |
| AGENTS.md | A short project rulebook file that both humans and AI assistants can read |
| Checkstyle | A tool that checks code layout: names, spaces, and formatting |
| SpotBugs | A tool that finds common bug patterns in compiled code before it runs |
| ArchUnit | A tool that tests your design: layers, dependencies, and banned shortcuts |
| Makefile | A shared list of short commands for building, testing, and fixing the project |
| Git hook | A small script that runs a check automatically when you commit or push |
| CI | An automatic build and test service that blocks bad code from merging |
| Kubernetes probe | A health check that asks: is this service ready, and is it still alive? |
| Admission policy | A cluster rule that rejects workloads that do not meet the standards |
