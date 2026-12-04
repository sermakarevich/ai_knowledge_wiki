---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: The Validate Phase: How I Catch AI Code Issues Before They Reach My Tests - DEV CommunityNavigation menuSearchSearchCloseMore...Copy linkEnter fullscreen modeEx

### Q1. Where does the Validate phase sit in the pipeline and why does AI code get no free pass?

> [!tip]- Answer
> > The Validate phase sits as the quality gate between Build and Test in Plan → Build → [Validate ×3] → [Test ×3] → Review → Document, catching AI-generated code issues before they reach tests. AI-written code is fast but imperfect, so it faces the same linters and static analysis as human-written code rather than a free pass. Without this gate, imperfections land directly in the Test Agent or worse in Review, making the rest of the pipeline untrustworthy. See [[wiki/01-why-validation-is-the-most-underrated-phase|Why Validation Is the Most Underrated Phase]].

### Q2. What is validation NOT, and why does that scope make retries affordable?

> [!tip]- Answer
> > Validation is purely static analysis: no unit tests, no running the application, and no external service calls or DB connections. Running tests is the Test Agent's job, and this separation follows single-responsibility so each agent does one thing well. Keeping validation static keeps it fast and cheap enough to retry up to 3 times without killing pipeline momentum or cost. See [[wiki/01-why-validation-is-the-most-underrated-phase|Why Validation Is the Most Underrated Phase]].

### Q3. What is the Java validation execution order and why does compile come first?

> [!tip]- Answer
> > The Java order is fastest-checks-first: `mvn compile -q` as fast-fail gate → `mvn checkstyle:check` → `mvn pmd:check` → `mvn spotbugs:check` → architecture tests. Compile comes first because most Java static analysis tools require compiled bytecode, and a compile failure is the cheapest signal. There is no point running Checkstyle, PMD, SpotBugs, or ArchUnit on code that does not compile. See [[wiki/01-why-validation-is-the-most-underrated-phase|Why Validation Is the Most Underrated Phase]].

### Q4. How do the Validation Agent and Test Agent split ArchUnit architecture tests with zero overlap?

> [!tip]- Answer
> > ArchUnit encodes architecture decisions as executable tests, such as no repository imports in controllers, no Spring MVC annotations in services, controller naming conventions, and `@Transactional` only on services. These structural tests are tagged `@Tag("architecture")` to separate them from logic tests. The Validation Agent runs only them via `mvn test -Dgroups=architecture -Dsurefire.failIfNoSpecifiedTests=false` while the Test Agent runs everything except them via `mvn test -DExcludedGroups=architecture`. See [[wiki/01-why-validation-is-the-most-underrated-phase|Why Validation Is the Most Underrated Phase]].

### Q5. How does the standardized violation schema tame heterogeneous Java tool output?

> [!tip]- Answer
> > Each Java tool has its own noisy output format, so all outputs are normalized into one stable JSON violation contract shared with the JS version, making the pipeline tool-agnostic. Each violation carries rule, file, line, severity, message, and fix_suggestion, with `error` failing validation and triggering auto-fix while `warning` is only logged. Unlike ESLint, Java tools cannot generate suggestions natively, so the normalizer fills `fix_suggestion` from a rule-registry lookup map built with upfront effort that pays off every retry. See [[wiki/01-why-validation-is-the-most-underrated-phase|Why Validation Is the Most Underrated Phase]].

### Q6. How does the auto-fix retry loop work, including diffing and regression detection?

> [!tip]- Answer
> > When violations exist, the agent feeds the structured JSON violations to the LLM to fix, then re-validates, with a hard cap of 3 retries before halting and surfacing to a human. Violation-count diffing tracks counts before and after each attempt and escalates if the count is not going down because the agent is stuck. Regression detection treats newly appearing violations as a fix-introduced regression and re-runs from the last clean state rather than continuing forward. See [[wiki/01-why-validation-is-the-most-underrated-phase|Why Validation Is the Most Underrated Phase]].

### Q7. (Evaluation) Should a rushed Java team fold SonarQube into the Validate loop or skip Validate to reach tests faster?

> [!tip]- Answer
> > No, the team should keep Validate static and fast and leave SonarQube post-push in CI, not skip validation when rushed. SonarQube via `mvn sonar:sonar` is too slow and expensive for a loop that may run 3 times and runs before a push with nothing to poll, while SonarLint in connected mode already gives the same quality profile in the IDE for free. Skipping Validate only shifts arch violations, long methods, unused imports, and missing null checks to the Test Agent, which then fights bad structure plus broken logic instead of receiving clean code that rarely needs its own retries. See [[wiki/01-why-validation-is-the-most-underrated-phase|Why Validation Is the Most Underrated Phase]].
