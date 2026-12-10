[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Testing Standards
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
---
## Frameworks
- JUnit 5 (Jupiter) for test structure
- Mockito for mocking dependencies
- AssertJ for all assertions — never use JUnit assertions directly
- Testcontainers for integration tests requiring real PostgreSQL

## Unit Test Structure
```
@ExtendWith(MockitoExtension.class)
class CustomerServiceTest {
    @Mock CustomerRepository customerRepository;
    @Mock EmailService emailService;
    @InjectMocks CustomerService customerService;

    @Test
    void findById_existingCustomer_returnsCustomerResponse() { ... }

    @Test
    void findById_unknownId_throwsCustomerNotFoundException() { ... }
}
```

## Controller Test Structure
```
@WebMvcTest(CustomerController.class)
class CustomerControllerTest {
    @Autowired MockMvc mockMvc;
    @MockBean CustomerService customerService;
    ...
}
```

## Test Naming Convention
Pattern:
```
methodName_stateOrCondition_expectedBehaviour
```
Examples:
- `createCustomer_validRequest_returnsCreatedCustomer`
- `createCustomer_duplicateEmail_throwsConflictException`
- `findById_nonExistentId_returns404`

## Negative Instructions
Specific, actionable constraints with reasons attached — e.g. "Do NOT use Lombok @Data on JPA entities because it causes issues with bidirectional relationship hashCode cycles" — are required because without them Claude Code "may make reasonable-sounding choices that violate constraints it could not have known about."

### Do Not
- Do NOT use `@Data` (Lombok) on JPA entities — causes hashCode/equals issues with bidirectional relationships and Hibernate proxies
- Do NOT use `@Autowired` on fields — always constructor injection
- Do NOT use `@Transactional` on controller methods
- Do NOT add new Maven dependencies to pom.xml without asking first
- Do NOT modify any Flyway migration file that already exists in the repo (V1__, V2__, etc.) — create a new migration file instead
- Do NOT use `Optional.get()` without first checking `isPresent()`
- Do NOT return JPA entity objects directly from REST controllers — always map to a DTO first
- Do NOT use `System.out.println` or `e.printStackTrace()` anywhere

## Per-Directory CLAUDE.md Files
When Claude Code works in a subdirectory, it reads both the root CLAUDE.md and any CLAUDE.md in the current directory; the subdirectory file supplements or overrides root context. Use root for project-wide conventions and per-module files for module specifics rather than one file covering every module.
```
project-root/
  CLAUDE.md                   ← Project-wide: Java version, build commands,
                                 shared conventions, global Do Nots
  services/
    user-service/
      CLAUDE.md               ← User service specific: domain model details,
                                 specific patterns, which external APIs it calls
    order-service/
      CLAUDE.md               ← Order service specific: event patterns,
                                 Kafka topic names, idempotency requirements
    legacy-billing/
      CLAUDE.md               ← Legacy module: Java 8 style (no lambdas),
                                 NO unit tests currently (handle with caution),
                                 full rewrite planned Q3 — do not invest here
```

## Documenting Known Risks
### Legacy Payment Module (src/.../payment/legacy/)
- Written in Java 8 style — no lambdas, streams, or modern patterns
- Zero unit test coverage
- A complete rewrite is planned for Q3 2026
- Do NOT refactor this module. Do NOT add features.
- Any required changes: minimal, isolated, manually tested

### CustomerImportService.importBatch()
- Has a known race condition under concurrent load (Ticket #4421)
- Do NOT attempt to fix it — requires architectural redesign
- Ticket is tracked, fix is scoped for next quarter

### Database
- 'orders' and 'order_items' tables have 50M+ rows in production
- Any query without indexed WHERE clause will cause full table scan
- Always verify JPA-generated SQL with EXPLAIN before adding queries
- Avoid any query that fetches more than 1000 rows without pagination

## CLAUDE.md as Human Documentation
Writing CLAUDE.md surfaces and centralises tribal knowledge: a new developer can read it to learn standards, build commands, and special-handling areas from one file at the project root. To maximise readability for both Claude Code and humans, "use clear headings, keep prose concise, and favour specific examples over abstract descriptions."

## Keeping CLAUDE.md Focused and Current
- Most effective size is 150 to 250 lines, not an exhaustive 1,500-line document; marginal detail dilutes critical conventions since everything carries equal weight.
- Inclusion test: "would the absence of this information cause Claude Code to produce code that does not fit the project? If yes, include it."
- Review periodically — "once per sprint or before each new major development phase"; remove outdated content and add new libraries, testing approaches, or patterns as conventions evolve.

## Validating and Maintaining Your CLAUDE.md
- Validate by testing affected tasks: ask for a new service class and verify constructor injection; ask for a test and check structure, framework, and naming.
- Most common failure mode is Claude Code consistently ignoring instructions, usually because the instruction is ambiguous, conflicts with another instruction, or is contradicted by existing source files (e.g. CLAUDE.md says constructor injection while most classes use field injection) — fix by updating the instruction or the codebase, not leaving the contradiction.
- Keep CLAUDE.md in version control and update it when conventions change; a CLAUDE.md six months out of date is actively misleading.

**Covers:** Sections 6–12 (Testing Standards through Validating and Maintaining Your CLAUDE.md)
