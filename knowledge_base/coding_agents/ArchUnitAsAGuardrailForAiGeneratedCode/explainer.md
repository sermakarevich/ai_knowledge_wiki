> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# ArchUnit as a Guardrail for AI-Generated Code - DEV CommunityNavigation menuSearchSearchCloseMore...Copy linkEnter fullscreen modeExit fullscreen modeEnter full — In Plain Language

## What is this about?

This is about a simple problem with AI coding helpers.

An AI agent can write a lot of code very fast.
It can add new web endpoints, business logic, or database access in seconds.

But fast does not mean tidy.
The agent often ignores the project's agreed floor plan.
It puts code in the wrong place or connects parts that should stay separate.

The article suggests a fix: use ArchUnit.
ArchUnit is a Java library that checks your project's structure automatically.

You write down your architecture rules as normal automated tests.
If the AI breaks a rule, the test fails and the build stops.

Think of it like a fence with an alarm.
The AI can still write freely inside the yard,
but the moment it climbs over the fence, the alarm rings.

## Why does it matter?

AI agents fail in predictable ways.

They optimize for the task right in front of them,
not for the long-term health of the project.
They invent new abstractions instead of reusing what exists.
They rewrite a helper instead of importing it.
They write more code than needed.

Over time, that creates architectural drift.
Each small shortcut looks harmless on its own.
Together, they tangle the project.

Three classic examples from the piece:

- A controller starts talking to the database directly, skipping the service layer.
- A service starts depending on a controller, flipping the direction upside down.
- A repository starts depending on upper layers it should know nothing about.

Humans make these mistakes too, but humans get tired.
Agents never get tired, so they will re-break any rule that is not enforced.

Executable rules fix that.
They catch the violation in CI, right away,
before the bad pattern spreads to the rest of the codebase.

## How does it work?

ArchUnit reads your compiled Java code, the bytecode.
Then it asks questions like:
"Does anything in package A depend on package B?"
"Is this class in the right folder?"
"Does this name follow the agreed pattern?"

You express each answer as a test.
Pass means the architecture is intact.
Fail means the build stops.

The piece lists many kinds of checks you can write:

- Layer direction: which layer may use which other layer.
- Layer bans: for example, no controller-to-repository access.
- Placement: classes must live in the right package by name, annotation, or parent class.
- Annotations: `@Controller`, `@Service`, and `@Repository` must be used correctly.
- Naming: classes and packages must follow naming patterns.
- Cycles: packages must not depend on each other in a circle.
- Visibility: classes, methods, and fields must not be too open.
- Modules and libraries: limits on module links and outside libraries.
- Test placement: tests and production code must stay in their places.
- Types: rules about inheritance, interfaces, and calls to specific types.

One clever trick is the hidden test suite.
Some rules run in CI but are never shown to the AI agent.
That way the agent cannot just learn the wording of the test and work around it.
The hidden suite checks whether the change truly follows the spirit of the architecture.

The example project makes this concrete.
It has folders for `controller`, `service`, `repository`, `model`, `monitoring`, `utils`, and `validation`.
A single test dependency is added to `build.gradle`.
Then several rules run together, such as:

- controllers must not touch repositories;
- services must not touch controllers;
- repositories must not touch controllers or services;
- repository interfaces must end with `Repository`;
- services must not use Spring Web classes;
- every `DataProcessor` for SAP integration must extend `StandardProcessor`.

That last rule even uses a custom condition that prints a clear message like "this class implements DataProcessor but does not extend StandardProcessor."

## Where can this be used?

Any Java team that lets AI write or change code can use this.

It fits best where there is a clear layered design:
controllers on top, services in the middle, repositories at the bottom.
If you already tell newcomers "never call the database from the controller,"
you can turn that sentence into a test that never sleeps.

It is also useful when:

- many people or agents contribute at once and review cannot catch everything;
- a project has special local rules, like "all processors must use our standard pipeline";
- a team wants to ban certain libraries from certain layers, like web code inside services;
- a codebase keeps growing new top-level folders because the agent invents a fresh home instead of finding the existing one.

It does not replace code review or business-logic tests.
It only guards the structure: where things live and who may talk to whom.

## Conclusions & takeaways

AI generation is fast but leaky.
Without guardrails, small structural mistakes pile up into drift.

ArchUnit turns agreements about structure into tests that fail the build.
That makes automated generation useful over months, not just for one quick task.

A small set of rules goes a long way,
especially rules about layer direction, naming, and placement.
Custom rules add flexibility for project-specific needs.

There are limits.
An agent can rename a class to dodge a package-based rule.
Reinventing a helper is still legal from the architecture's point of view.
Catching copied logic needs tools like SonarQube.
Catching invented packages needs an explicit rule about module boundaries.

The bottom line from the piece:
ArchUnit reliably protects agreements about project structure,
but review and business-logic testing are still required.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| ArchUnit | A Java library that tests your code's structure, not just what it does |
| Architectural drift | Slow slide away from the agreed design, one small shortcut at a time |
| Layer | A level in the program, such as web handling, business logic, or database access |
| Controller / Service / Repository | Three common layers: take web requests, do the work, talk to the database |
| Bytecode | The compiled form of Java code that ArchUnit reads to check dependencies |
| CI (continuous integration) | An automatic machine that builds and tests every change |
| Hidden test suite | Architecture tests kept secret from the AI so it cannot game them |
| ArchCondition | A custom ArchUnit check with your own logic and error message |
| Cyclic dependency | Two packages depending on each other in a circle, which is hard to maintain |
| SonarQube | A separate code-quality tool that can spot duplicated or smelly code |
