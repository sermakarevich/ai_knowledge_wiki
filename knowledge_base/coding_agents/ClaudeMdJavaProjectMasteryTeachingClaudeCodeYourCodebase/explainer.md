> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# CLAUDE.md Java Project Mastery: Teaching Claude Code Your Codebase - Java-HandsOn — In Plain Language
## What is this about?
Think of Claude Code as a skilled new hire who starts work with no memory.
Every time you open a fresh session, it forgets your project and has to guess.
CLAUDE.md is the onboarding note you leave on its desk so it starts smart.
It is a plain text file that lives at the top of your project, next to your code.
You save it in version control, so everyone on the team shares the same copy.
Claude Code reads it automatically at the start of every session.
It also picks up copies in parent folders and in subfolders you work in.
The content stays in its memory for the whole session as standing instructions.
In short: instead of re-explaining your project each time, you write it down once.
The guide uses a Java example to show what good looks like.
That example is a customer platform: Java 21, Maven 3.9, Spring Boot 3.3.
It also uses PostgreSQL 15, Spring Security 6, JPA/Hibernate, and Flyway.
The file teaches the stack, the build commands, the folder layout, and the rules.
It also teaches testing habits, forbidden moves, and fragile areas to avoid.
## Why does it matter?
Without this file, Claude Code learns only from the files it happens to open.
That view is narrow, so it fills in the gaps with plausible guesses.
The result often looks almost right but breaks team rules.
It may put a class in the wrong package or pick the wrong test library.
It may use field injection when your team requires constructor injection.
It may return raw database objects from a web controller instead of a DTO.
It may even touch a legacy module you wanted left alone.
That kind of output fails code review, fails CI, and wastes time on rework.
With the file, the assistant starts with your decisions already loaded.
It picks the right import style, the right Java features, and the right commands.
It writes code that fits your codebase from the first try.
It also avoids traps it could never have guessed, like a known race condition.
Teams benefit too: the same file doubles as a quick guide for new developers.
Reviewers spend less time correcting style and more time on real design.
The article calls this the single highest-leverage setup step for Java projects.
A small, cared-for file pays off across every session that follows.
## How does it work?
You create one file named CLAUDE.md at the project root and commit it.
When you run Claude Code in that folder, it finds and loads the file.
A subfolder can hold its own CLAUDE.md that adds to or overrides the root.
That keeps the root file short and lets each module explain its own quirks.
A good file has six core parts, each written in plain, strict language.
First, a short project overview: what the app does, in three to five sentences.
It must name exact versions so the AI picks modern syntax and correct imports.
For example, Spring Boot 3.3 means Jakarta EE 10, so it writes `jakarta.*`.
Java 21 means it can use records, sealed classes, and pattern matching.
Second, exact build and test commands, copied so they run as-is.
This is the most important section because wrong commands mislead the AI.
It lists build, unit tests, integration tests, coverage, style checks, and local run.
It also notes extras, like starting a database with Docker Compose first.
Third, the package layout: where controllers, services, models, and tests live.
Java teams organise code differently, so you must spell out your shape.
Fourth, coding conventions written as pass-or-fail rules, not vague advice.
Say "always constructor injection with final fields," not "write clean code."
Cover naming patterns, logging levels, null handling, and error responses.
Fifth, testing standards with a short example test for the AI to copy.
Name the frameworks: JUnit 5, Mockito, AssertJ, and Testcontainers.
Give the test-name pattern, such as method, condition, then expected result.
Sixth, negative instructions: explicit "do NOT" rules, each with a reason.
Forbid things like editing old database migrations or adding dependencies freely.
Flag risky zones, such as a legacy payment module or a flaky batch import.
Finally, keep the file short — about 150 to 250 lines — and keep it current.
Test it on real tasks, fix contradictions, and review it like normal code.
## Where can this be used?
Any Java project where Claude Code writes or edits code can use this pattern.
It fits Spring Boot REST APIs backed by a relational database.
It fits layered layouts, feature-grouped layouts, and hexagonal layouts.
It fits single-module apps and multi-module setups with per-service files.
It fits teams with strict review rules around injection, logging, and errors.
It fits projects with database migrations that must never be rewritten.
It fits codebases with legacy corners that need a "do not touch" warning.
It fits CI pipelines where test style and coverage rules are enforced.
It fits onboarding, since humans can read the same file the AI reads.
In each case the idea is the same: write down what "fits here" means.
Then every session, human or AI, starts from the same shared picture.
## Conclusions & takeaways
A generic assistant becomes a project-aware partner once it knows your rules.
The cheapest way to teach it is one focused file at the project root.
Six sections cover most needs: overview, commands, layout, style, tests, don'ts.
Advanced tricks — per-folder files, risk notes, examples — handle the rest.
Short beats exhaustive: every line should earn its place by changing output.
Vague advice does nothing; specific, checkable rules change behaviour.
Examples beat paragraphs because the AI copies shapes it can see.
Negative rules with reasons prevent confident but forbidden choices.
A stale file is worse than a short one, so update it as conventions change.
Treat it as living documentation, reviewed in pull requests like code.
Done well, it is a force multiplier: fitting code from day one, every session.
## Jargon decoder
| Term | What it means in plain language |
|---|---|
| CLAUDE.md | A Markdown note at the project root that Claude Code auto-loads as standing instructions. |
| Claude Code | An AI coding assistant that reads, writes, runs, and fixes code inside your project. |
| Spring Boot | A popular Java framework for building web APIs and services with less setup. |
| Maven | A build tool that compiles Java code, runs tests, and manages libraries. |
| JPA / Hibernate | Libraries that map Java objects to database tables so you query with objects. |
| Flyway migration | A versioned SQL script, like `V2__add_email.sql`, that updates the database step by step. |
| Constructor injection | Passing a class its helpers through its constructor, so dependencies are clear and final. |
| DTO (record) | A small, simple object that carries data over the API, often a Java record. |
| Problem Details (RFC 7807) | A standard error reply format for APIs, so clients get clean errors, not stack traces. |
| Testcontainers | A test helper that starts real services, like PostgreSQL, inside containers for tests. |
| Monorepo / multi-module | One repository holding several related services or modules, each possibly with own rules. |
| Checkstyle / JaCoCo | Tools that check code style rules and measure how much code tests actually cover. |
