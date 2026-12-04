> [[index|Wiki]] | [[summary|Summary]]
# The Validate Phase: How I Catch AI Code Issues Before They Reach My Tests - DEV CommunityNavigation menuSearchSearchCloseMore...Copy linkEnter fullscreen modeEx — Digest
## 1. [[wiki/01-why-validation-is-the-most-underrated-phase|Why Validation Is the Most Underrated Phase]]
**In one sentence:** The Validate phase is the static-analysis quality gate — Plan → Build → [Validate ×3] → [Test ×3] → Review → Document — that catches AI-generated code issues and auto-fixes them before they reach tests.
## Key points
- AI-generated code is fast but imperfect, so it gets no free pass from the same linters and static analysis applied to human-written code.
- Without a validate phase, imperfections land directly in the test agent (or worse, in review); validation is the quality gate that makes the rest of the pipeline trustworthy.
- Validation is purely static analysis — not running unit tests (the Test Agent's job), not running the application, no external service calls or DB connections — so it stays fast enough to retry 3 times without killing pipeline momentum or cost.
- Each agent does one thing well (SRP): Validation Agent runs only architecture tests (`mvn test -Dgroups=architecture -Dsurefire.failIfNoSpecifiedTests=false`) while the Test Agent runs everything except them (`mvn test -DExcludedGroups=architecture`), giving zero overlap.
- Java execution order is fastest-checks-first: `mvn compile -q` (fast-fail gate) → `mvn checkstyle:check` → `mvn pmd:check` → `mvn spotbugs:check` → architecture tests, because most Java static analysis tools require compiled bytecode.
- All tool outputs are normalized into one stable JSON violation schema (same contract as the JS version) with two severities — `error` fails validation and triggers the auto-fix retry loop, `warning` is logged but does not fail — and Java `fix_suggestion` values come from a rule-registry lookup map since Java tools cannot generate suggestions natively like ESLint.
- The auto-fix retry loop is hard-capped at 3 retries: feed structured violations to the LLM, re-validate, track violation-count diffing (escalate if the count is not going down) and regression detection (re-run from the last clean state if new violations appear), then halt and surface to a human if still failing.
- SonarQube (`mvn sonar:sonar`) is deliberately excluded from the validation agent because it is slow and expensive for a loop that may run 3 times and runs before a push, so SonarQube stays post-push in CI while SonarLint in connected mode runs locally in the IDE.
## The argument in five moves
1. AI-generated code needs the same linters and static analysis as human-written code, so the pipeline inserts Validate as the quality gate between Build and Test.
2. Validation is scoped to purely static analysis — no unit tests, no app runs, no external calls — keeping it fast and cheap enough to retry.
3. Java validation runs fastest-checks-first from compile through Checkstyle, PMD, SpotBugs to isolated ArchUnit architecture tests, with zero overlap with the Test Agent.
4. Heterogeneous tool outputs are normalized into one stable JSON violation schema with error-versus-warning semantics and a rule-registry for fix suggestions, enabling a reliable LLM auto-fix loop.
5. The fix loop retries up to 3 times with violation-count diffing and regression detection before escalating to a human, while slow SonarQube stays in post-push CI.
6. Clean, validated code reaches the Test Agent, so tests fight broken logic rather than bad structure and rarely need their own retries.
