[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Why Validation Is the Most Underrated Phase
**In one sentence:** The Validate phase is the static-analysis quality gate — Plan → Build → [Validate ×3] → [Test ×3] → Review → Document — that catches AI-generated code issues and auto-fixes them before they reach tests.
## Key points
- AI-generated code is fast but imperfect, so it gets no free pass from the same linters and static analysis applied to human-written code.
- Without a validate phase, imperfections land directly in the test agent (or worse, in review); validation is the quality gate that makes the rest of the pipeline trustworthy.
- Validation is purely static analysis — not running unit tests (the Test Agent's job), not running the application, no external service calls or DB connections — so it stays fast enough to retry 3 times without killing pipeline momentum or cost.
- Each agent does one thing well (SRP): Validation Agent runs only architecture tests (`mvn test -Dgroups=architecture -Dsurefire.failIfNoSpecifiedTests=false`) while the Test Agent runs everything except them (`mvn test -DExcludedGroups=architecture`), giving zero overlap.
- Java execution order is fastest-checks-first: `mvn compile -q` (fast-fail gate) → `mvn checkstyle:check` → `mvn pmd:check` → `mvn spotbugs:check` → architecture tests, because most Java static analysis tools require compiled bytecode.
- All tool outputs are normalized into one stable JSON violation schema (same contract as the JS version) with two severities — `error` fails validation and triggers the auto-fix retry loop, `warning` is logged but does not fail — and Java `fix_suggestion` values come from a rule-registry lookup map since Java tools cannot generate suggestions natively like ESLint.
- The auto-fix retry loop is hard-capped at 3 retries: feed structured violations to the LLM, re-validate, track violation-count diffing (escalate if the count is not going down) and regression detection (re-run from last clean state if new violations appear), then halt and surface to a human if still failing.
- SonarQube (`mvn sonar:sonar`) is deliberately excluded from the validation agent because it is slow and expensive for a loop that may run 3 times and runs before a push, so SonarQube stays post-push in CI while SonarLint in connected mode runs locally in the IDE.
---
## Why validation is the most underrated phase
**Covers:** Series context and pipeline position

This is a deep-dive follow-up to How I Automate Parts of My SDLC with AI Agents; the short version is an agentic dev workflow (ADW) automating the full cycle: Plan → Build → Validate → Test → Review → Document, and this post focuses on the Validate phase.

> "Linters and static analysis exist for human written code why would AI-written code get a free pass?"

> "Without a validate phase, imperfections land directly in your test agent (or worse, in review)"

> "The validate phase is the quality gate that makes the rest of the pipeline trustworthy"

Pipeline position:

```
Plan → Build → [Validate ×3] → [Test ×3] → Review → Document
                    ↑
              You are here
```

## What validation is NOT (scope clarity)
**Covers:** Static-only separation of concerns

- Not running unit tests — that is the Test Agent's job (separate agent, separate concerns).
- Not running the application.
- No external service calls or DB connections.
- Purely static analysis — only the code itself is analyzed, nothing needs to execute.

> "This separation is intentional. Each agent does one thing well (SRP). Keeping validation static means it is fast enough to retry 3 times without killing your pipeline's momentum and not burning a hole in your wallet."

## JavaScript / TypeScript (the original)
**Covers:** ESLint-based validation

- ESLint with custom architectural rules.
- Custom rules enforce things like: no direct fetch in components, no model imports in routes.
- One command, JSON output, done.
- Custom claude commands encapsulate the exact flow each agent needs.

Example commands:

```
cd backend && npm run validate:architecture:json
cd frontend && npm run validate:architecture:json
```

## Java / Spring Boot (the new addition)
**Covers:** Tool parallels and execution order

The same philosophy, different tools:

| Concern | JS Tool | Java Tool |
|---|---|---|
| Architecture | ESLint custom rules | ArchUnit |
| Code style | ESLint | Checkstyle |
| Code smells | ESLint plugins | PMD |
| Bug patterns | — | SpotBugs |
| Fast fail gate | implicit | `mvn compile` |

Execution order matters — fastest checks first:

```
# 1. Fast fail — stop here if this breaks, no point running anything else
mvn compile -q
# 2. Style + formatting
mvn checkstyle:check
# 3. Code smells and complexity
mvn pmd:check
# 4. Bytecode-level bug patterns
mvn spotbugs:check
# 5. Architecture rules — only, isolated by JUnit tag
mvn test -Dgroups=architecture -Dsurefire.failIfNoSpecifiedTests=false
```

> "Why compile first? Most Java static analysis tools require compiled bytecode. A compile failure is also the cheapest signal — no point running ArchUnit on code that does not compile."

## Architecture rules with ArchUnit
**Covers:** Executable architecture tests isolated by tag

> "ArchUnit lets you write your architecture decisions as executable tests"

- These are not regular unit tests — they validate structure, not logic.
- Tag them separately so the Validation Agent and Test Agent have zero overlap.

Example (verbatim from chunk, whitespace collapsed in source):

```
@Tag("architecture") @AnalyzeClasses(packages="com.yourapp") class ArchitectureRules { // Controllers must not call repositories directly @ArchTest static final ArchRule no_direct_repo_in_controllers = noClasses().that().resideInAPackage("..controller..").should().dependOnClassesThat().resideInAPackage("..repository.."); // Services must not import Spring MVC annotations @ArchTest static final ArchRule services_must_not_use_mvc = noClasses().that().resideInAPackage("..service..").should().dependOnClassesThat().resideInAPackage("org.springframework.web.bind.annotation.."); // Naming conventions enforced @ArchTest static final ArchRule controllers_named_correctly = classes().that().resideInAPackage("..controller..").should().haveSimpleNameEndingWith("Controller"); // @Transactional only allowed on service layer @ArchTest static final ArchRule transactional_only_on_services = noClasses().that().resideOutsideOfPackage("..service..").should().beAnnotatedWith(Transactional.class); }
```

Separation commands:

```
# Validation Agent runs ONLY architecture tests
mvn test -Dgroups=architecture -Dsurefire.failIfNoSpecifiedTests=false
# Test Agent runs everything EXCEPT architecture tests
mvn test -DExcludedGroups=architecture
```

## The standardized violation schema — the secret sauce
**Covers:** Normalizing tool output to one JSON contract

> "I find each tool has its own output format — it can be noisy and inconsistent across tools"

> "The agent cannot reliably reason about what to fix if the input format varies per tool"

- Solution: normalize everything into one consistent JSON schema before feeding it into the fix loop.
- AI helps with normalization: a prompt with a few input/output format examples maps raw tool output to the schema.
- Same schema as the JS version — the contract does not change, only the tools that populate it do.
- Tools change but the schema is stable and consistent across languages — the key to making the pipeline tool-agnostic.

Example violations (verbatim):

```json
[{"rule":"ArchUnit/no-direct-repo-in-controllers","file":"src/main/java/com/app/controller/UserController.java","line":34,"column":null,"severity":"error","message":"Controllers should not import repositories directly. Use a service.","fix_suggestion":"Replace UserRepository injection with UserService. Controllers should only depend on the service layer."},{"rule":"checkstyle/MethodLength","file":"src/main/java/com/app/service/OrderService.java","line":87,"column":1,"severity":"warning","message":"Method length is 72 lines (max 50).","fix_suggestion":"Extract the validation logic into a private helper method to reduce method length."}]
```

Two severity levels, two behaviors:

| Severity | Behavior |
|---|---|
| `error` | Fails validation, triggers the auto-fix retry loop |
| `warning` | Logged and visible but does not fail the phase |

> "A note on fix_suggestion for Java: ESLint can generate suggestions natively. Java tools cannot. Instead, maintain a small rule registry — a lookup map of rule name → suggestion string that the normalizer uses when building the output. Upfront effort, but it pays off every retry cycle."

## The auto-fix retry loop
**Covers:** 3-retry fix loop with diffing and regression detection

- When violations are found the agent does not stop — it feeds the structured violations back to the LLM to fix, then re-validates.
- Hard cap at 3 retries before escalating to human intervention.

Flow (verbatim):

```
Build Output
     ↓
Run Validation Tools
     ↓
Normalize all output → JSON violations array
     ↓
violations.length > 0?
  YES → Feed violations to fix agent → Re-validate (max 3 attempts)
  NO  → Phase complete ✅
     ↓
Still failing after 3 retries? → Halt, surface to human 🛑
```

- Violation diffing between retries: track the count before and after each fix attempt; if the count is not going down, the agent is stuck — escalate instead of looping.
- Regression detection: if new violations appear that were not present before a fix attempt, the fix introduced a regression — treat as a separate signal and re-run from the last clean state rather than continuing forward.

Example pipeline output (verbatim):

```
Phase 3: Validation
======================================================================
SUCCESS
   Critical: 0, Warnings: 2, Attempts: 2

   Found 4 violations on first pass
   Auto-fixed: controller importing repository directly, method too long,
               missing @Override annotation, unused import
   Re-validated: CLEAN
```

## What about SonarQube?
**Covers:** Why SonarQube stays out of the validation loop

> "You might already have SonarQube running in CI — does it belong here too?"

> "Short answer: no, not inside the validation agent"

- `mvn sonar:sonar` is slow and expensive — a bad fit for a loop that may run 3 times.
- This agent runs before a push, so there is no Sonar result to even poll yet.
- SonarQube's natural home is post-push in CI, as a final safety net before merge.
- Instead, run SonarLint in connected mode locally in your IDE — same quality profile as your server, zero pipeline cost.
- Principle: order checks by cost — cheap and fast first, expensive later (or delegate to CI entirely); this is why compile runs before Checkstyle, and Checkstyle before ArchUnit.

## Before and after: what your Test Agent receives
**Covers:** Effect of validation on the Test Agent

Without a validation agent the test agent receives raw AI output that may include:

- A controller calling a repository directly (arch violation)
- A method that is 90 lines long (PMD)
- Unused imports (Checkstyle)
- A missing null check (SpotBugs)
- The test agent now has to fight bad structure AND broken tests simultaneously.

With a validation agent the test agent receives code that has already passed:

- Compile check
- Style and formatting rules
- Smell and complexity thresholds
- Bug pattern analysis
- Architectural boundaries

> "The test agent works with clean, well-structured code every time. That is why your test agent rarely needs all 3 of its own retries."

## Key takeaway
**Covers:** Summary argument

> "The validate phase is not about distrusting AI. It is about applying the same rigor to AI generated code that you apply to any code — the same linters, the same architectural rules, the same standards your team already agreed on. The difference is it runs automatically, fixes itself, and only escalates to you when it genuinely cannot resolve the issue."

> "The code that reaches your Test Agent has already been through a compile check, style validation, smell detection, bug pattern analysis, and your architecture rules. You are not reviewing raw AI output. You are reviewing code that has already been through the gauntlet."

## What's next
**Covers:** Planned Review Agent post

- Planned post on the Review Agent: why it is needed and how to apply more automation if issues are found during that phase.
- Review Agent question: did the AI actually build what the spec asked for?

**Covers:** Chunk 01-why-validation-is-the-most-underrated-phase — Why the Validate phase is the underrated quality gate catching AI code issues before tests
