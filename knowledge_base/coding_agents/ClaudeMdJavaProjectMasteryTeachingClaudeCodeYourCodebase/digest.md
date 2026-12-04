> [[index|Wiki]] | [[summary|Summary]]
# CLAUDE.md Java Project Mastery: Teaching Claude Code Your Codebase - Java-HandsOn — Digest
## 1. [[wiki/01-claude-md-java-project-mastery|CLAUDE.md Java Project Mastery: Teaching Claude Code Your Codebase]]
**In one sentence:** A root-level CLAUDE.md file, committed to version control and auto-loaded by Claude Code every session, teaches it the Java stack, build commands, package layout, and enforceable conventions so it produces consistent code from the first interaction instead of relearning per session.
## Key points
- CLAUDE.md is a plain Markdown file at the project root, committed to version control, that Claude Code auto-reads at session start from the current and parent directories and keeps as persistent high-priority context, including during multi-step autonomous build-fix-test cycles.
- Without CLAUDE.md, Claude Code infers conventions on demand from files read in-session and misses non-obvious team decisions (why a pattern was chosen, areas under refactoring, banned libraries), producing almost-fitting output with wrong package names, test frameworks, or exception patterns.
- The project overview must be 3–5 sentences with explicit versions — example stack Java 21 | Maven 3.9 | Spring Boot 3.3 | PostgreSQL 15 plus Spring Security 6, JPA/Hibernate, Flyway — so Claude Code picks Jakarta `jakarta.*` (Jakarta EE 10) over `javax.*` and uses Java 21 records, sealed classes, pattern matching, and virtual threads.
- Build and test commands are the most consequential section: `mvn clean install`, `mvn clean install -DskipTests`, `mvn test`, `mvn verify -P integration` (requires local PostgreSQL via `docker-compose up -d db`), `mvn verify jacoco:report` (report at `target/site/jacoco/index.html`), `mvn checkstyle:check`, and `mvn spring-boot:run -Dspring-boot.run.profiles=local`.
- The package layout must be stated explicitly (layered vs. feature/domain vs. hexagonal) to avoid misplaced classes; the example uses `com.example.cms` with `api/controller`, `api/dto` (records), `domain/service`, `domain/model`, `domain/exception`, `infrastructure/persistence`, `infrastructure/external`, `config`, `security`, plus mirrored test packages and `application.yml` / `application-local.yml` / `db/migration` with `V1__..V2__..` naming.
- Coding conventions must be specific and review-rejectable, not vague: always constructor injection with final fields via `@RequiredArgsConstructor` (never `@Autowired` on fields); DTO/value-object records; `Optional<T>` for nullable public service returns and never `null`; SLF4J via `@Slf4j` with INFO/DEBUG/ERROR levels, never `System.out.println` or `e.printStackTrace()` and never logging secrets; custom exceptions extending `RuntimeException` handled by `@ControllerAdvice GlobalExceptionHandler` returning RFC 7807 Problem Details with no stack traces.
## 2. [[wiki/02-testing-standards|Testing Standards]]
**In one sentence:** Document exact test frameworks, example structures, and naming conventions plus explicit negative instructions, per-directory files, and known risks so Claude Code generates tests and code that fit the project instead of violating unseen constraints.
## Key points
- Testing conventions are high-impact to document because non-conforming tests fail in CI, require rework, and frustrate reviewers.
- An example test snippet showing class structure, annotations, method naming, and assertion style beats prose because Claude Code pattern-matches against examples.
- The prescribed stack is JUnit 5 (Jupiter) for structure, Mockito for mocking, AssertJ for all assertions — never JUnit assertions directly — and Testcontainers for integration tests needing real PostgreSQL.
- The test naming convention is `methodName_stateOrCondition_expectedBehaviour`, e.g. `createCustomer_validRequest_returnsCreatedCustomer`.
- Negative instructions must be specific with a reason, e.g. do NOT use Lombok `@Data` on JPA entities because of bidirectional-relationship hashCode cycles, not vague "do not use bad patterns".
- Per-directory CLAUDE.md files supplement or override the root file for the subdirectory in multi-module, monorepo, or distinct-area projects.
- Fragile areas must be flagged as standing cautions with exact handling rules, e.g. do NOT refactor the legacy payment module and do NOT fix the `CustomerImportService.importBatch()` race condition (Ticket #4421).
- Focused files of 150 to 250 lines outperform exhaustive 1,500-line files because every line carries equal weight and marginal detail dilutes critical conventions.
## 3. [[wiki/03-conclusion|Conclusion]]
**In one sentence:** CLAUDE.md is the single highest-leverage configuration step for making Claude Code effective on a Java project, turning a generic assistant into a project-aware partner — provided it is written with care and maintained as living documentation.
## Key points
- CLAUDE.md is framed as the single highest-leverage configuration step for Claude Code effectiveness in a Java project.
- It transforms Claude Code from a capable but generic coding assistant into a project-aware AI partner that understands conventions and respects constraints.
- The stated payoff is code that fits seamlessly into the existing codebase from day one.
- Six core sections cover the vast majority of tasks: project overview, build commands, package structure, coding conventions, testing standards, and negative instructions.
- Advanced techniques extend it for complex projects: per-directory files, architecture diagrams, risk documentation, and reference examples.
- A carefully written and current CLAUDE.md is described as a genuine force multiplier for Claude Code's effectiveness.
- It should be treated as living documentation that grows as the project evolves, team conventions mature, and experience reveals what Claude Code needs to know.
- Maintenance guidance: commit it, review it in PRs like any other file, and keep it focused on what actually affects output quality.
## The argument in five moves
1. Without a root CLAUDE.md, Claude Code relearns per session and misses unseen constraints, so commit an auto-loaded file that teaches stack, commands, layout, and conventions up front.
2. Specify the Java stack with explicit versions plus exact build/test commands and the package layout so version-sensitive choices and class placement are correct from the first interaction.
3. Make coding conventions review-rejectable and show testing standards by example with exact frameworks and naming so generated code and tests fit CI instead of needing rework.
4. Add explicit negative instructions with reasons, per-directory overrides, and flagged fragile areas and risks so Claude Code avoids reasonable-sounding but forbidden changes.
5. Keep the file focused at 150–250 lines, validate it against real tasks, and maintain it as living version-controlled documentation — the highest-leverage step that turns a generic assistant into a project-aware partner.
