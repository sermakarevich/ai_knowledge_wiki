> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Let AI Write Tests with Testcontainers and TDD
**In one sentence:** The chunk argues that the strongest insurance for AI-generated Java code is TDD plus Testcontainers with Spring Boot 3.1+ `@ServiceConnection`, combined with an engineered-fast feedback loop (Gradle cache, continuous build, DevTools, cheap test slices), MCP access to the running app, and Java/Spring-specific safety gates.
## Key points
- Spring Boot 3.1+ `@ServiceConnection` lets tests spin up real PostgreSQL (`postgres:16-alpine`) and Redis (`redis:7-alpine`) containers without touching configuration files, via a `TestcontainersConfiguration` with `@Bean` + `@ServiceConnection` and `.withReuse(true)`.
- Running `./gradlew bootTestRun` with `TestcontainersConfiguration` plus `testcontainers.reuse.enable=true` in `.testcontainers.properties` removes the "no local DB" wall and makes the second iteration onwards fast.
- Test granularity is prescribed as `@WebMvcTest` + MockMvc for the web layer, `@DataJpaTest` + Testcontainers for repositories, and `@SpringBootTest` + `@Import(TestcontainersConfiguration.class)` for integration, enforced in AGENTS.md with "do not use @SpringBootTest for controller tests; use the web slice."
- TDD is packaged as a `/tdd` slash command for red-green-refactor in one invocation; Claude Code reads `mvn test` / `./gradlew test` output and self-corrects, and a cited Parasoft AI-driven TDD case study reports unit test creation 100% faster and coverage on the most business-critical microservices rising from 20 to 85 percent within weeks.
- The Java/Spring AI loop is slowed by JVM startup, Spring bean initialization, and container boot, with unoptimized `./gradlew test` waits of 3-5 minutes; it is countered with `gradle.properties` (`org.gradle.daemon=true`, `parallel=true`, `caching=true`, `configuration-cache=true`, `jvmargs=-Xmx4g -XX:+UseG1GC`), shared cache servers (Develocity or OSS Build Cache node), `./gradlew test --continuous`, DevTools restarts 5-10x faster than cold start, and cheap slices (< 0.1 s pure unit, 0.3-0.8 s web slice, 0.5-1.5 s JPA slice, 5-15 s `@SpringBootTest`).
- Spring AI 1.1 (GA November 2025) `spring-ai-starter-mcp-server-webmvc` turns the Boot app into an MCP server where any method tagged `@McpTool` (e.g. `SpecTools.listSpecs` with `@McpToolParam`) becomes callable by AI, with OAuth2 via `org.springaicommunity:mcp-server-security-spring-boot` and `spring.security.oauth2.resourceserver.jwt.issuer-uri` (Streamable HTTP, Resource Indicators, Dynamic Client Registration; v0.1.8 as of April 2026), under the rule to never hand AI production credentials — only a Devcontainer-internal Testcontainers stack or read-only staging replica.
- Java/Spring-specific shipping gaps (CWE-502 deserialization via `ObjectInputStream.readObject()`, CWE-611 XXE via `DocumentBuilderFactory.newInstance()` as-is, SpEL injection via `@Value("#{...}")` / `@PreAuthorize("...")` including Spring4Shell CVE-2022-22965, CWE-117 log injection in the legacy of Log4Shell CVE-2021-44228, `http.csrf().disable()` / `permitAll()` / `@CrossOrigin(origins = "*")`, JPA raw-SQL concatenation) are caught with CodeQL Java/Kotlin pack, Semgrep Spring ruleset, SpotBugs Find Security Bugs, OWASP Dependency-Check and Trivy, plus `@Profile` / `application-{profile}.yml` credential isolation where AI only sees `application-test.yml` / `application-dev.yml`.
---
## Let AI Write Tests with Testcontainers and TDD
**Covers:** Let AI Write Tests with Testcontainers and TDD

The chunk states: "The strongest insurance for AI-generated code is the combination of test-driven development and Testcontainers."

Spring Boot 3.1 and later ship `@ServiceConnection`, which "lets you spin up real PostgreSQL or Redis containers in tests without ever touching configuration files."

Verbatim container configuration from the chunk:

```java
@TestConfiguration(proxyBeanMethods = false)
class TestcontainersConfiguration {
    @Bean
    @ServiceConnection
    PostgreSQLContainer<?> postgresContainer() {
        return new PostgreSQLContainer<>("postgres:16-alpine").withReuse(true);
    }
    @Bean
    @ServiceConnection(name = "redis")
    GenericContainer<?> redisContainer() {
        return new GenericContainer<>("redis:7-alpine")
            .withExposedPorts(6379)
            .withReuse(true);
    }
}
// Use Testcontainers for local development too (src/test/java)
public class TestAppApplication {
    public static void main(String[] args) {
        SpringApplication.from(AppApplication::main)
            .with(TestcontainersConfiguration.class)
            .run(args);
    }}
```

Local-dev loop: "Run `./gradlew bootTestRun` and AI agents stop hitting the "no local DB" wall." "Set `testcontainers.reuse.enable=true` in `.testcontainers.properties` and the second iteration onwards is fast enough that the perceived feedback loop changes character entirely."

Test granularity rule:

| Test scope | Annotation | Notes in chunk |
|---|---|---|
| Web layer | `@WebMvcTest` plus MockMvc | Controller tests |
| Repository layer | `@DataJpaTest` plus Testcontainers | JPA tests |
| Integration | `@SpringBootTest` plus `@Import(TestcontainersConfiguration.class)` | Full-context tests |

Verbatim AGENTS.md line: "do not use @SpringBootTest for controller tests; use the web slice." The chunk says: "This single line stops AI from inflating CI time by reaching for the heaviest test type by default."

TDD with agents: "When running TDD with Claude Code or Codex, package the loop into a `/tdd` slash command so red-green-refactor is one invocation." "Claude Code in particular is good at reading `mvn test` or `./gradlew test` output, parsing stack traces, and self-correcting until tests pass; if your tests are right, the implementation quality from the AI is usually fine."

Exact cited result: "Parasoft has documented an AI-driven TDD case study where unit test creation became 100% faster and coverage on the most business-critical microservices climbed from 20 to 85 percent within weeks."

## Tighten the Feedback Loop — Gradle Build Cache and Spring Boot DevTools
**Covers:** Tighten the Feedback Loop — Gradle Build Cache and Spring Boot DevTools (Use the Gradle Cache and Daemon to the Fullest; Put AI on Continuous Build; Spring Boot DevTools and bootTestRun; Push Tests Toward the Cheap End; Manage AI-Side Timeouts)

Context claim: "Java plus Spring Boot has a longer AI feedback loop than TypeScript or Python, languages where AI has abundant training data and is at its strongest." Causes: "JVM startup, Spring bean initialization, and Testcontainers container boot are unavoidable overheads." Consequence: "Otherwise, every time Claude Code or Codex waits 3-5 minutes for `./gradlew test`, idle time accumulates without supervision and the experience stops feeling fast."

### Use the Gradle Cache and Daemon to the Fullest
Verbatim `gradle.properties` from the chunk:

```properties
org.gradle.daemon=true
org.gradle.parallel=true
org.gradle.caching=true
org.gradle.configuration-cache=true
org.gradle.jvmargs=-Xmx4g -XX:+UseG1GC
```

Mechanisms as stated in the chunk:

- `daemon`: keep Gradle resident so JVM startup is reused across invocations
- `parallel`: build sub-projects in a multi-module setup in parallel
- `caching`: build cache. Reuse outputs from any previously executed task
- `configuration-cache`: cache the parsed build configuration. Second-run startup drops to seconds

Team scale: "For larger teams, run a shared build cache server like Develocity or an OSS Build Cache node so CI and developer machines share artifacts. First-run builds also speed up several-fold."

### Put AI on Continuous Build
Command: `./gradlew test --continuous` (short form `-t`) in a separate terminal. "Gradle watches for file changes and re-runs only the affected tasks." "The moment an AI agent edits and saves a file, tests are running in the background, so the perceived feedback latency is essentially zero." Alternative noted: "A PostToolUse Hook in Claude Code that runs only the test for the edited file works as an alternative, but Continuous Build is simpler and harder to break."

### Spring Boot DevTools and bootTestRun
"Spring Boot DevTools added as `developmentOnly` watches the classpath and performs an automatic restart with a separate classloader. That is 5-10x faster than a cold start, so changes to `@RestController` responses or `@Service` logic land in seconds."

```groovy
dependencies {
    developmentOnly("org.springframework.boot:spring-boot-devtools")
}
```

"Combine `./gradlew bootTestRun` with Testcontainers `@ServiceConnection` (covered earlier) and the local DB also pays its startup cost only once. By the time the AI says "let me try it," the endpoint is already updated."

### Push Tests Toward the Cheap End
"The single biggest lever, in practice, is making tests physically cheap. `@SpringBootTest` boots the entire application context (5-10 seconds per test), while `@WebMvcTest` boots only the web layer and `@DataJpaTest` only the JPA layer (under 0.5 seconds per test)."

| Test type | Annotation | Per-test time |
|---|---|---|
| Pure unit | `@ExtendWith(MockitoExtension.class)` | < 0.1 s |
| Web slice | `@WebMvcTest` | 0.3-0.8 s |
| JPA slice | `@DataJpaTest` | 0.5-1.5 s |
| Integration | `@SpringBootTest` | 5-15 s |

Further levers: "Narrow execution with `./gradlew test --tests "com.example.app.design.*"`, parallelize with `maxParallelForks`, and push heavy JaCoCo measurement to CI only."

```groovy
tasks.test {
    useJUnitPlatform()
    maxParallelForks = (Runtime.getRuntime().availableProcessors() / 2).coerceAtLeast(1)
}
```

"The local feedback loop will not match TypeScript, but it gets close enough to feel useful."

### Manage AI-Side Timeouts
"Tightening the loop only helps if the AI does not sit blocked. Claude Code and Codex have default shell timeouts, so wrap commands explicitly with `timeout 60s ./gradlew test --tests TargetTest`, or run Continuous Build in a separate terminal and have the AI just read the result report at `build/reports/tests/test/index.html`." Purpose: "That keeps "the conversation stalls because the build is running" from happening."

## Hand the Running App to AI through Spring AI MCP
**Covers:** Hand the Running App to AI through Spring AI MCP

Claim: "AI coding agents do a lot just by reading source code, but giving them visibility into the running application's state pushes debugging accuracy up another level. That is what MCP enables, and Spring AI 1.1 (GA November 2025) ships `spring-ai-starter-mcp-server-webmvc`, which turns your Spring Boot application itself into an MCP server."

Verbatim tool example from the chunk:

```java
@Service
public class SpecTools {
    private final SpecQueryService specQueryService;
    public SpecTools(SpecQueryService specQueryService) {
        this.specQueryService = specQueryService;
    }
    @McpTool(description = "List design specs for a project")
    public List<SpecSummary> listSpecs(
        @McpToolParam(description = "Project ID") String projectId
    ) {
        return specQueryService.list(projectId);
    }}
```

"Any Java method tagged with `@McpTool` becomes a tool the AI can call from natural language." Worked example prompt: "investigate why recent user signups are failing and fix it" — "the AI queries the running database error log via MCP, identifies the validation error, refactors the source, and runs tests, all in one sitting."

OAuth2 in front of MCP: "add the Spring AI community's `org.springaicommunity:mcp-server-security-spring-boot` and configure `spring.security.oauth2.resourceserver.jwt.issuer-uri`." "Streamable HTTP, Resource Indicators, and Dynamic Client Registration all come along automatically." Version note: "As of April 2026, v0.1.8 is published with a Boot starter Quick Start; official integration into Spring AI proper is still on the roadmap."

Safety rule, verbatim: "The cardinal rule with MCP is: never hand AI production credentials. The only thing AI should physically touch is a Devcontainer-internal Testcontainers stack or a read-only staging replica. Anything else is a hazard you will regret."

## Ship AI-Generated Code Safely — Close the Java/Spring-Specific Gaps
**Covers:** Ship AI-Generated Code Safely — Close the Java/Spring-Specific Gaps

Premise: "As mentioned earlier, Java is one of the hardest languages for AI to produce secure code in. The reasons are structural: 30 years of training data carrying old unsafe patterns, the `javax` / `jakarta` split, and Java-specific vulnerability classes around deserialization, XXE, and SpEL. CI and review should focus on the patterns specific to Java and Spring, not the generic OWASP list."

| Vulnerability | Common AI mistake | Why it is Java/Spring-specific |
|---|---|---|
| CWE-502 (Insecure Deserialization) | `ObjectInputStream.readObject()` on untrusted input | Java's native serialization has been an RCE breeding ground for a decade. Apache Commons Collections and Spring4Shell are descendants |
| CWE-611 (XXE) | Calling `DocumentBuilderFactory.newInstance()` as-is | Java's standard XML parsers resolve external entities by default and need an explicit disallow-doctype-decl to be safe |
| SpEL Injection | User input flowing into `@Value("#{...}")` or `@PreAuthorize("...")` | Spring Expression Language evaluates strings dynamically. Spring4Shell (CVE-2022-22965) is in this family |
| CWE-117 (Log Injection) | `logger.info("input: " + userInput)` style unsanitized logs | The legacy of Log4Shell (CVE-2021-44228) |
| Loose Spring Security configuration | `http.csrf().disable()`, `permitAll()`, `@CrossOrigin(origins = "*")` | Tutorials are full of "just make it work" snippets that AI faithfully reproduces |
| JPA raw-SQL concatenation | `@Query("SELECT ... WHERE name = " + name)` | AI proposes string concatenation instead of derived queries or `?1` placeholders |

CI rule packs: "To catch these mechanically in CI, layer Java/Spring-specific rule packs on top of generic SAST. The CodeQL Java/Kotlin query pack covers SpEL injection, Spring Security bypass, and JPA query injection, and the Semgrep Spring ruleset catches `csrf().disable()` and `permitAll()` immediately. Adding SpotBugs Find Security Bugs gives you bytecode-level detection of XXE and SQL injection. OWASP Dependency-Check and Trivy then guard the Java-specific supply chain, blocking versions that still carry known CVEs like Log4j."

Credential isolation: "The other Java + Spring Boot-specific defense worth setting up is physical credential isolation via `@Profile` and `application-{profile}.yml`. AI agents only ever see `application-test.yml` (pointing at Testcontainers-backed internal DBs) and `application-dev.yml`. `application-prod.yml` lives outside the AI sandbox entirely."

```yaml
# application-test.yml — safe for AI to touch
spring:
  datasource:
    url: jdbc:tc:postgresql:16-alpine:///test
# application-prod.yml — physically out of the AI's reach
spring:
  datasource:
    url: ${DATABASE_URL}
    username: ${DATABASE_USERNAME}
    password: ${DATABASE_PASSWORD}
```

"Hide `application-prod*` via Devcontainer setup, `.gitignore`, and `.cursorignore`, and only ever boot with `--spring.profiles.active=test` or `dev`." Verbatim AGENTS.md lines: "do not edit anything under `@Profile("prod")`" and "production values are read only via environment variables."

## Wrapping Up
**Covers:** Wrapping Up

Verbatim stacking claim: "Accelerating Java and Spring Boot web app development with AI coding agents is not really about choosing the right model or tool. It is about three layers stacked from day one: a design AI can read (Spring Modulith plus hexagonal), a unified set of agent instruction files, and guardrails that physically restrain AI (ArchUnit, Modulith verify, Spotless, CI gates). That stack is where the bulk of the speedup comes from."

"On top of it, secure quality with Testcontainers and TDD, and hand the running app to AI through Spring AI 1.1's MCP Server. Once that is in place, AI agents stop being assistants and start behaving like autonomous teammates that hold the repository's context in their head."

"The role of an engineer is shifting from writing all the code yourself to designing the environment in which AI keeps writing high-quality code. Java and Spring Boot, with their explicit conventions and strong type system, are among the best-suited combinations for taking that shift on."

Closing line: "That is the lay of the land for accelerating Java and Spring Boot web app development with AI coding agents."
