[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Accelerating Java and Spring Boot Web App Development with AI Coding Agents — Repository Practices for the Claude Code and Codex Era
**In one sentence:** Tool and model choice contribute only 10–20% of AI coding-agent outcomes, so teams must shape the Spring Boot repository itself — readable design, unified instruction files, and mechanical CI guardrails — to get fast, type-safe, auditable output instead of "fast but broken" output.
## Key points
- Tool and model choice combined contribute "maybe 10 to 20 percent of the outcome"; the rest comes from shaping the codebase so the AI cannot misread it.
- Java is agent-friendly (annotations like @RestController/@Service/@Repository/@Transactional, strict types, explicit Maven/Gradle dependency graph, Controller → Service → Repository conventions) yet Veracode research cited puts Java at a 72% security failure rate (28% pass rate), the riskiest surveyed, due to training-data patterns like string-concatenated SQL and mixed javax.*/jakarta.* imports.
- The lever is a three-layer stack: a design the AI can read, a unified set of instruction files the AI reads, and CI guardrails that enforce both mechanically.
- The version baseline as of May 2026 is Spring Boot 4.0.x (leading edge) or 3.5.x (conservative, OSS support ends 2026/06/30) with Java 21 LTS (stable) or 25 LTS (modern), Gradle Kotlin DSL, and Eclipse Temurin or Amazon Corretto.
- The architecture sweet spot is Spring Modulith 2.0 plus hexagonal layers (domain → application → adapter.in/out) inside each module, with cross-module communication via Application Events (@ApplicationModuleListener) only, never direct @Autowired of another module's @Service.
- Per-agent instruction files (CLAUDE.md, AGENTS.md, .github/copilot-instructions.md, .cursor/rules/) must be unified via one source of truth plus symlinks, encoding rules like "this project uses Gradle Kotlin DSL; do not create pom.xml" and "never edit existing V*.sql files".
- Claude Code roles are encoded via four extension points (.claude/skills/, .claude/agents/, .claude/commands/, .claude/hooks/) plus five slash commands (/plan, /tdd, /code-review, /api-design, /build-fix), with dangerous work isolated in delegates such as the db-migrator subagent.
- CI must fail on layer crossing via Spotless + Spring Java Format, minimal Checkstyle, Error Prone + NullAway, ArchUnit + Spring Modulith verify, JaCoCo at 80% line / 70% branch, CodeQL + Semgrep, OWASP Dependency-Check + Trivy, Gitleaks + GitHub Push Protection, with `./gradlew check` as the single verification contract in AGENTS.md.
---
## Intro — the trap and the ordered playbook
**Covers:** Article header, date, and thesis (chunk lines 1–25)

In 2026, bringing "Claude Code, OpenAI Codex, Cursor, and GitHub Copilot into a Spring Boot team is an everyday conversation," alongside Spring Boot 4.0 and Java 25 LTS redraws of the stack and "AI-native from day one" agendas (Tadashi Shigeoka · Wed, January 28, 2026).

> "The trap most teams walk into is letting surface-level debates about tool selection or which model to use swallow all the discussion, while the actual repository remains untouched."

This post lays out "what to do, in order, when you want to run AI coding agents fast on a Java and Spring Boot web application: design, CI guardrails, Model Context Protocol (MCP) integration, and security," applying "equally to greenfield projects and modernization of existing codebases."

## Why Java and Spring Boot Need Some Setup Before the AI
**Covers:** "Why Java and Spring Boot Need Some Setup Before the AI" section

Java is "more agent-friendly than people give it credit for":

- "Annotation-driven programming with @RestController, @Service, @Repository, and @Transactional, the strict type system, and the explicit dependency graph declared by Maven and Gradle all act as readable context for an AI."
- "Spring Boot's layered conventions (Controller → Service → Repository) give the model a strong prior on 'what to write next.'"

Counterpoint with exact number:

| Claim | Value |
|---|---|
| Java security failure rate for AI-written code (Veracode research cited) | 72% (28% pass rate), "the riskiest of the surveyed languages" |
| Cited cause | Models pull training-data patterns: "SQL built by string concatenation, mixed javax.* and jakarta.* imports, Lombok-era boilerplate" |

> "So Java plus Spring Boot, left untreated, drifts into 'fast but broken' output. With proper setup, it becomes 'fast, type-safe, auditable' output."

## Pin the Design Up Front — Spring Modulith and Hexagonal
**Covers:** "Pin the Design Up Front — Spring Modulith and Hexagonal" section

> "The first decision is versions and architecture. As of May 2026, here is a sensible baseline."

| Item | Recommended | Why (verbatim) |
|---|---|---|
| Spring Boot | 4.0.x (leading edge) or 3.5.x (conservative) | "OSS support for 3.5.x ends 2026/06/30. New projects should target 4.0.x; pick 3.5.x only when third-party libs are not yet ready" |
| Java | 21 LTS (stable) or 25 LTS (modern) | "Virtual Threads and Pattern Matching are stable in 21. 25 is first-class in Spring Boot 4.0" |
| Build | Gradle Kotlin DSL | "Type-safe build.gradle.kts works well with IDE completion and prevents AI from inventing broken XML hierarchies" |
| JDK vendor | Eclipse Temurin or Amazon Corretto | "Free, well-supported, and the default in Codex / Devin sandboxes" |

Build-tool default warning:

> "Maven overwhelmingly dominates AI training data and Spring's official samples, so Codex and Cursor reach for pom.xml by default. If you go with Gradle, you have to write 'this project uses Gradle Kotlin DSL; do not create pom.xml' into your AGENTS.md or CLAUDE.md, or you will fight the same correction every session."

Architecture:

- "The current sweet spot is Spring Modulith 2.0 combined with hexagonal layers (domain → application → adapter.in/out) inside each module."
- "A flat layered monolith teaches AI agents to 'place code in the right layer' but lets them cross package boundaries the moment a feature grows. Going microservices on day one wastes operational budget. A modular monolith is the middle path: it gives you explicit boundaries for the AI, and you can carve a service out later by extracting a single module."

Module layout (verbatim from chunk):

```text
com.example.app├── AppApplication.java├── design/                       # 1 module = 1 feature (Bounded Context)│   ├── api/                      # Driving Port (@NamedInterface)│   ├── domain/                   # Spring-free│   │   ├── model/│   │   └── service/│   ├── application/              # Use cases│   └── adapter/│       ├── in/web/               # @RestController│       ├── in/event/             # @ApplicationModuleListener│       └── out/persistence/      # JPA / jOOQ├── catalog/├── workspace/└── shared/                       # Cross-module utility (kept minimal)
```

Boundary rules:

> "Direct sub-packages are public; everything else is package-private (Modulith's default). Cross-module communication goes through Application Events (@ApplicationModuleListener) only, never direct @Autowired of another module's @Service. With these two rules, the ArchUnit and Modulith verify checks introduced later will mechanically catch any boundary crossing the AI tries to commit."

## Keep Per-Agent Instruction Files Unified
**Covers:** "Keep Per-Agent Instruction Files Unified" section

> "Hand-maintaining a separate CLAUDE.md for Claude Code, AGENTS.md for Codex, .github/copilot-instructions.md for Copilot, and .cursor/rules/ for Cursor will drift, and each agent will start operating from different assumptions. Pick one as the source of truth and symlink the others to it, so Spring Boot-specific rules like 'use Gradle Kotlin DSL, never create pom.xml' or 'never edit existing V*.sql files' read identically from every agent's perspective."

## Add Roles with Claude Code Skills, Subagents, and Slash Commands
**Covers:** "Add Roles with Claude Code Skills, Subagents, and Slash Commands" section

Four extension points:

> "Claude Code has four extension points: .claude/skills/ (auto-loaded knowledge packs), .claude/agents/ (specialist agents with isolated context), .claude/commands/ (slash commands), and .claude/hooks/ (lifecycle hooks). Combined with AGENTS.md, they let you encode both repository-wide rules and task-specific lieutenants."

Directory layout (verbatim from chunk):

```text
.claude/├── agents/│   ├── spring-boot-engineer.md    # Implementation│   ├── test-automator.md          # JUnit 5 + Testcontainers│   ├── security-engineer.md       # Spring Security / OWASP (Opus recommended)│   ├── db-migrator.md             # Flyway script specialist│   └── code-reviewer.md           # PR reviewer (Sonnet)├── skills/│   ├── spring-boot-core/SKILL.md│   ├── jpa-patterns/SKILL.md│   ├── flyway-migrations/SKILL.md│   ├── spring-security/SKILL.md│   ├── testcontainers/SKILL.md│   └── archunit-rules/SKILL.md├── commands/│   ├── plan.md│   ├── tdd.md│   ├── code-review.md│   ├── api-design.md│   └── build-fix.md└── settings.local.json
```

db-migrator example (verbatim frontmatter + prompt from chunk):

```text
---name: db-migratordescription: Use when a schema change is needed. Adds a new Flyway V*.sql, never edits existing ones, regenerates jOOQ if used, runs tests.tools: Read, Grep, Glob, Edit, Write, Bashmodel: sonnet---You are a careful database migrator for Spring Boot + Flyway + PostgreSQL.When invoked:1. Inspect `src/main/resources/db/migration/` to find the latest version number.2. Create `V{yyyyMMddHHmm}__{snake_case_description}.sql` with idempotent DDL where possible.3. NEVER modify existing V*.sql files (Flyway checksum will break).4. Run `./gradlew flywayMigrate -Pdev` and `./gradlew test`.5. If using jOOQ, run `./gradlew generateJooq`.6. Summarize the change with rollback notes for the human reviewer.
```

Design consequences:

- "The pleasant part of this design is that the main Claude Code session never has to be told 'do not touch the database.' Database mutations only happen when you delegate to db-migrator."
- "Skills, on the other hand, hold conventions like 'to avoid the JPA N+1 problem on @OneToMany, use JOIN FETCH or @EntityGraph,' which Claude auto-loads as needed."
- "For slash commands, five cover most of the ground: /plan (drafting an implementation plan), /tdd (red-green-refactor loop), /code-review, /api-design, and /build-fix. Bundle them as a Claude Code plugin and you can ship the same workflow across the team."

## Bake the Guardrails into CI — Spotless, ArchUnit, Modulith verify
**Covers:** "Bake the Guardrails into CI — Spotless, ArchUnit, Modulith verify" section

> "The faster you let AI write code, the louder your CI quality gate has to be. The ideal is that the moment AI crosses a layer, reverses a dependency direction, or sneaks in a System.out.println, ./gradlew check immediately fails."

Minimum tool set (verbatim):

| Purpose | Tool | Why |
|---|---|---|
| Formatting | Spotless + Spring Java Format | "Same style as Spring's official codebase, applied automatically. Editor-independent, AI-output friendly" |
| Lint | Checkstyle (minimal rules) | "Spotless covers most of it; keep Checkstyle for naming and Javadoc" |
| Bug detection | Error Prone + NullAway | "Catch NPE and API misuse at compile time" |
| Architecture | ArchUnit + Spring Modulith verify | "CI fails the moment AI crosses a layer. The most important one" |
| Coverage | JaCoCo | "Enforce 80% line / 70% branch in CI" |
| SAST | CodeQL + Semgrep | "Combining the two raises detection coverage on OWASP-style issues" |
| Dependency scanning | OWASP Dependency-Check + Trivy | "NVD coverage plus filesystem and container scanning" |
| Secret scanning | Gitleaks + GitHub Push Protection | "Catch .env and API key leaks before push" |

ArchUnit + Modulith verify example (verbatim from chunk):

```java
@AnalyzeClasses(packages = "com.example.app", importOptions = DoNotIncludeTests.class)class ArchitectureTest {    @ArchTest    static final ArchRule layered = layeredArchitecture().consideringAllDependencies()        .layer("Domain").definedBy("..domain..")        .layer("Application").definedBy("..application..")        .layer("AdapterIn").definedBy("..adapter.in..")        .layer("AdapterOut").definedBy("..adapter.out..")        .whereLayer("Application").mayOnlyBeAccessedByLayers("AdapterIn")        .whereLayer("Domain").mayOnlyBeAccessedByLayers("Application", "AdapterOut");    @ArchTest    static final ArchRule domainIsFrameworkFree = noClasses()        .that().resideInAPackage("..domain..")        .should().dependOnClassesThat().resideInAnyPackage(            "org.springframework..", "jakarta.persistence..", "com.fasterxml.jackson..");    @ArchTest    static final ArchRule controllersDontCallRepositories = noClasses()        .that().resideInAPackage("..adapter.in.web..")        .should().dependOnClassesThat().resideInAPackage("..adapter.out.persistence..");    @Test    void modulesAreVerified() {        ApplicationModules.of(AppApplication.class).verify();    }}
```

> "ArchUnit rules look like declarative tests you can ship to CI. With these in place, Java code that calls a repository directly from a controller or annotates a domain class with @Entity triggers a build failure on the next push."

Pre-commit with Lefthook (verbatim from chunk):

> "For pre-commit, Lefthook is light (Go binary, cross-platform) and pairs well with Java backend projects."

```yaml
# lefthook.ymlpre-commit:  parallel: true  commands:    spotless:      glob: "*.java"      run: ./gradlew spotlessApply      stage_fixed: true    no-system-out:      glob: "src/main/java/**/*.java"      run: |        if grep -rn "System\.out\.println" {staged_files}; then          echo "System.out.println is forbidden. Use SLF4J Logger."; exit 1        fipre-push:  commands:    test:      run: ./gradlew check
```

Single verification contract (verbatim):

> "In AGENTS.md, set the contract explicitly: 'definition of done is compiled, tests pass, static analysis passes, dependency scan passes; the verification command is ./gradlew check.' When the verification command is single, Claude Code and Codex can decide for themselves when a task is finished, which removes a huge chunk of human handoff."
