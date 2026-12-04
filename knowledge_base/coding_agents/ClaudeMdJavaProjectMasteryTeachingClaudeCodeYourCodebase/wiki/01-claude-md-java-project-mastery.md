> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# CLAUDE.md Java Project Mastery: Teaching Claude Code Your Codebase
**In one sentence:** A root-level CLAUDE.md file, committed to version control and auto-loaded by Claude Code every session, teaches it the Java stack, build commands, package layout, and enforceable conventions so it produces consistent code from the first interaction instead of relearning per session.
## Key points
- CLAUDE.md is a plain Markdown file at the project root, committed to version control, that Claude Code auto-reads at session start from the current and parent directories and keeps as persistent high-priority context, including during multi-step autonomous build-fix-test cycles.
- Without CLAUDE.md, Claude Code infers conventions on demand from files read in-session and misses non-obvious team decisions (why a pattern was chosen, areas under refactoring, banned libraries), producing almost-fitting output with wrong package names, test frameworks, or exception patterns.
- The project overview must be 3–5 sentences with explicit versions — example stack Java 21 | Maven 3.9 | Spring Boot 3.3 | PostgreSQL 15 plus Spring Security 6, JPA/Hibernate, Flyway — so Claude Code picks Jakarta `jakarta.*` (Jakarta EE 10) over `javax.*` and uses Java 21 records, sealed classes, pattern matching, and virtual threads.
- Build and test commands are the most consequential section: `mvn clean install`, `mvn clean install -DskipTests`, `mvn test`, `mvn verify -P integration` (requires local PostgreSQL via `docker-compose up -d db`), `mvn verify jacoco:report` (report at `target/site/jacoco/index.html`), `mvn checkstyle:check`, and `mvn spring-boot:run -Dspring-boot.run.profiles=local`.
- The package layout must be stated explicitly (layered vs. feature/domain vs. hexagonal) to avoid misplaced classes; the example uses `com.example.cms` with `api/controller`, `api/dto` (records), `domain/service`, `domain/model`, `domain/exception`, `infrastructure/persistence`, `infrastructure/external`, `config`, `security`, plus mirrored test packages and `application.yml` / `application-local.yml` / `db/migration` with `V1__..V2__..` naming.
- Coding conventions must be specific and review-rejectable, not vague: always constructor injection with final fields via `@RequiredArgsConstructor` (never `@Autowired` on fields); DTO/value-object records; `Optional<T>` for nullable public service returns and never `null`; SLF4J via `@Slf4j` with INFO/DEBUG/ERROR levels, never `System.out.println` or `e.printStackTrace()` and never logging secrets; custom exceptions extending `RuntimeException` handled by `@ControllerAdvice GlobalExceptionHandler` returning RFC 7807 Problem Details with no stack traces.
---
## 1. What Is CLAUDE.md and How Does Claude Code Use It?
CLAUDE.md is described as follows:

> "It is a plain Markdown file you place at the root of your project, committed to version control alongside your source code, and filled with the information Claude Code needs to be effective from the very first interaction of every session."

> "Think of it as onboarding documentation written specifically for an AI engineering partner — the equivalent of the README a new team member reads before their first day, but tailored for an agent that will be writing and modifying code."

Mechanism from the chunk:

| Step | Behavior |
|---|---|
| Placement | Root of project, committed to version control |
| Discovery | `claude` run in a project directory looks in current directory and parent directories |
| Lifetime | Content kept in working context throughout the entire session as persistent, high-priority context |
| Autonomous tasks | Standing instructions provide continuous guidance during multi-step build-fix-test cycles without constant prompting |

Without vs. with (verbatim logic): without it, Claude Code "must infer your project's conventions by reading source files on demand" and "makes assumptions based on what it sees — and what it sees is limited to the files it reads during the session"; with it, it "starts every session already knowing your architectural decisions, naming conventions, build and test commands, coding standards, and important constraints."

## 2. Project Overview
Rule: concise 3–5 sentences, but explicitly include Java version, build tool, main framework, and database.

Example block from the chunk:

> ## Project Overview
> Customer Management Platform — Spring Boot 3.3 REST API.
> Handles customer registration, profile management, and subscription
> lifecycle for an e-commerce platform. Consumed by the web frontend
> and mobile apps via REST.
>
> Java 21 | Maven 3.9 | Spring Boot 3.3 | PostgreSQL 15
> Spring Security 6 | JPA/Hibernate | Flyway migrations

Why versions matter (from chunk): "Claude Code knows that Spring Boot 3.3 uses Jakarta EE 10, so imports should use jakarta.* rather than javax.*. It knows that Java 21 supports records, sealed classes, pattern matching, and virtual threads."

## 3. Build and Test Commands
Principle: "Be precise and complete" — list Maven profiles for test types, separately-started databases, and command order; "Do not assume Claude Code will figure out these details."

Exact commands from the chunk:

| Purpose | Command |
|---|---|
| Build (with tests) | `mvn clean install` |
| Build (skip tests) | `mvn clean install -DskipTests` |
| Unit tests only | `mvn test` |
| Integration tests | `mvn verify -P integration` |
| Coverage report | `mvn verify jacoco:report` |
| Checkstyle | `mvn checkstyle:check` |
| Run locally | `mvn spring-boot:run -Dspring-boot.run.profiles=local` |

Notes from the chunk:
- "NOTE: Integration tests require a local PostgreSQL instance. Start with: docker-compose up -d db"
- "Report at: target/site/jacoco/index.html"
- "If the commands are wrong or incomplete, the build output Claude Code reads will be misleading, and its ability to fix errors will be compromised."

## 4. Project Structure
Principle: describe the organisation explicitly because "even a small mismatch in package naming causes real friction"; Java teams vary (technical layer `controller, service, repository, model` vs. feature/domain `users, orders, billing, notifications` vs. hexagonal `domain, application, infrastructure`).

Example layout from the chunk:

```text
src/main/java/com/example/cms/
  api/
    controller/      — REST controllers (@RestController)
    dto/             — Request/Response objects (Java records)
  domain/
    service/         — Business logic (@Service)
    model/           — Domain entities and value objects
    exception/       — Domain-specific exceptions
  infrastructure/
    persistence/     — JPA entities and repositories
    external/        — External API clients
  config/            — Spring configuration classes
  security/          — Spring Security config and JWT handling

src/test/java/com/example/cms/
  api/controller/    — MockMvc controller tests (@WebMvcTest)
  domain/service/    — Unit tests for services (Mockito)
  infrastructure/    — JPA integration tests (@DataJpaTest)

src/main/resources/
  application.yml          — Base configuration
  application-local.yml    — Local dev overrides
  db/migration/            — Flyway SQL migration scripts (V1__..V2__.. naming)
```

## 5. Coding Conventions
Principle (verbatim logic): "be specific and actionable. Vague instructions like 'write clean code' or 'follow best practices' give Claude Code nothing to work with"; "Focus on the conventions that, if violated, would cause a code review rejection."

| Area | Rules from the chunk |
|---|---|
| Java Features | Java 21 features encouraged: records, sealed classes, text blocks, pattern matching in switch, sequenced collections; prefer immutable objects; records for DTOs and value objects; `Optional<T>` for nullable public service returns; never return `null` from public service/repository methods |
| Dependency Injection | ALWAYS constructor injection, never `@Autowired` on fields; all injected dependencies final; use `@RequiredArgsConstructor` (Lombok) or explicit constructor |
| Naming | Controllers `[Domain]Controller` (e.g. `CustomerController`); Services `[Domain]Service`; Repositories `[Domain]Repository`; Request DTOs `Create[Domain]Request` (e.g. `CreateCustomerRequest`); Response DTOs `[Domain]Response` (e.g. `CustomerResponse`); Exceptions `[Description]Exception` (e.g. `CustomerNotFoundException`) |
| Logging | SLF4J only via `@Slf4j` or `private static final Logger`; never `System.out.println`, never `e.printStackTrace()`; INFO = business operation entry/success; DEBUG = internal state/intermediate results; ERROR = caught exceptions with full stack trace; never log passwords, tokens, or full request/response bodies |
| Exception Handling | Custom exceptions extend `RuntimeException`; `@ControllerAdvice GlobalExceptionHandler` handles all REST errors; return RFC 7807 Problem Details; never expose stack traces or internal details in API error responses |

**Covers:** Chunk 01, article sections 1–5 (Table of Contents items 1–5: What Is CLAUDE.md and How Does Claude Code Use It; Project Overview; Build and Test Commands; Project Structure; Coding Conventions), Last Updated May 7, 2026.
