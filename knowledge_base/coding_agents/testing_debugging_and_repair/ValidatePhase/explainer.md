> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# The Validate Phase: How I Catch AI Code Issues Before They Reach My Tests - DEV CommunityNavigation menuSearchSearchCloseMore...Copy linkEnter fullscreen modeEx — In Plain Language

## What is this about?

This article describes one step in an AI-assisted coding pipeline: the Validate phase.

Think of the pipeline as an assembly line:

Plan → Build → Validate → Test → Review → Document.

The Validate phase sits right after the AI writes code (Build) and before anyone
runs the behavior tests (Test). Its only job is to check the shape of the code,
not what the code does.

In plain terms: before asking "does this code work correctly?", it asks
"is this code clean, well-formed, and following the team's rules?"

Validation here means purely static checks. Nobody runs the program, nobody runs
unit tests, and nobody calls outside services or databases. The tools only read
the code text and its compiled form.

For Java and Spring Boot, that means a fixed chain of checks: compile the code,
check style, check for smelly or overcomplicated code, scan for known bug
patterns, and finally check that architectural boundaries are respected.

## Why does it matter?

AI-generated code is fast, but it is not automatically good.

Without a Validate step, every style mistake, shortcut, or broken layering rule
flows straight into testing. The Test agent then has to fight two problems at
once: messy structure and possibly wrong behavior.

That is slow, expensive, and confusing. Worse, some structural problems slip past
tests entirely and only show up later in human review.

The article's core point is simple: AI-written code should get the same quality
checks as human-written code. No free pass.

Validation acts as a quality gate. It makes the rest of the pipeline trustworthy
because the Test agent always receives code that already compiles and already
follows the agreed structure.

It is also deliberately cheap and fast. Because it never runs the app or talks
to external systems, it can be repeated a few times without slowing everything
down or costing much money.

## How does it work?

The process has three main ideas: run cheap checks first, put every finding into
one common format, and automatically retry fixes a limited number of times.

First, checks run from fastest to slowest.

1. Compile the code (`mvn compile -q`). If it does not compile, stop immediately.
2. Check style and formatting with Checkstyle.
3. Check for code smells and excess complexity with PMD.
4. Scan compiled code for known bug patterns with SpotBugs.
5. Run architecture rules with ArchUnit, isolated by a test tag.

Compile comes first because most Java analysis tools need compiled output, and a
compile failure is the cheapest possible signal that something is wrong.

Second, every tool's output is translated into one stable JSON list of violations.

Each entry says which rule broke, which file and line are affected, how serious
it is, what the problem means, and what fix to try. The format stays the same
even if the underlying tools change, so the fixing agent always gets predictable
input.

Findings have two levels: `error` means validation fails and the fix loop starts,
while `warning` is recorded and shown but does not block progress.

Third, the agent tries to fix problems automatically, up to three times.

The loop is: run checks, normalize results, feed problems to the AI fixer,
re-check, and compare. If the number of problems is not going down, the agent is
stuck and should stop. If brand-new problems appear, the fix likely caused a
regression, so go back to the last clean state. After three failed attempts,
stop and ask a human for help.

Slow and expensive tools such as SonarQube are intentionally left out of this
loop. SonarQube belongs later, in CI after the code is pushed. Locally, the same
rules can be previewed with SonarLint in the editor at no pipeline cost.

## Where can this be used?

This pattern fits any team that lets AI write or change production code.

It is most useful in automated multi-agent workflows, where one agent writes
code, another validates it, another tests it, and another reviews it. Clear
boundaries keep each agent focused on one responsibility.

The same shape works beyond Java. The original version used ESLint for
JavaScript and TypeScript; the Java version swaps in Checkstyle, PMD, SpotBugs,
and ArchUnit. The shared violation format means only the tools change, not the
overall design.

It is also useful as a pre-push gate: fast local checks catch common mistakes
before code reaches shared CI, code review, or teammates.

It is not a replacement for behavior tests, integration tests, security review,
or human judgment. It only ensures the code is structurally sound enough to be
worth testing.

## Conclusions & takeaways

- Do not trust AI output blindly; apply the same linters and architecture rules
  you already apply to human-written code.
- Keep validation static-only so it stays fast and cheap enough to retry.
- Order checks by cost: cheapest and fastest first, slower checks later.
- Give every agent one clear job: validation checks structure, testing checks
  behavior, with no overlap between them.
- Normalize all tool output into one stable format so automated fixing is
  reliable across languages and tools.
- Retry automatically but with limits: at most three attempts, watch the trend,
  detect regressions, then escalate to a human.
- Keep slow tools like SonarQube in post-push CI, not inside a retry loop.
- Clean input makes every later step easier: tested and reviewed code is better
  when structural noise was already removed.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Validate phase | The pipeline step that checks code shape and rules before behavior tests run |
| Static analysis | Reading code without running it, to find style, structure, or likely-bug issues |
| Checkstyle | Java tool that checks formatting, naming, imports, and basic style rules |
| PMD | Java tool that flags overlong, overcomplicated, or smelly code |
| SpotBugs | Java tool that scans compiled code for common bug patterns |
| ArchUnit | Library for writing architecture rules as runnable tests, such as layer boundaries |
| Architecture test | A check that code structure follows design rules, not whether behavior is correct |
| Violation schema | The shared JSON format used to describe every problem the same way |
| Auto-fix retry loop | Automatic cycle of fixing reported problems and re-checking, up to three times |
| Regression detection | Noticing when a fix creates new problems and returning to the last good state |
| SonarQube | Heavier code-quality server usually run in CI after push, too slow for this loop |
| Single responsibility | Design idea that each agent or component should do one job well |
