> [[index|Wiki]] | [[summary|Summary]]
# ArchUnit as a Guardrail for AI-Generated Code - DEV CommunityNavigation menuSearchSearchCloseMore...Copy linkEnter fullscreen modeExit fullscreen modeEnter full — Digest
## 1. [[wiki/01-agent-based-code-generation-and-architectural-drift|Agent-Based Code Generation and Architectural Drift]]
**In one sentence:** AI agents generate code fast but drift architecturally via local optimization and verbosity, so ArchUnit executable tests in CI must enforce layer boundaries and project-specific structural agreements.
## Key points
- AI agents can quickly add endpoints, services, or repositories but do not necessarily follow project architecture, favoring local optimization, arbitrary abstractions, re-implementing existing solutions, and verbosity.
- Enforcing rules as tests/evals stops specific violations: controllers directly accessing repositories, services depending on controllers, and repositories depending on upper layers.
- ArchUnit analyzes Java bytecode and expresses rules for packages, classes, annotations, and dependencies as ordinary automated tests that fail the build on violation.
- Controllable checks include layer-dependency direction, class placement by name/annotation/inheritance, annotation presence/use (@Controller, @Service, @Repository), naming rules, cyclic-dependency prohibition, visibility, module/external-library restrictions, test placement, and inheritance/interface/specific-type calls.
- A hidden test suite running in CI but not exposed to the agent or its working context verifies genuine adherence rather than adaptation to known rules, complementing explicit structural rules.
- Example project layout (`Application.java`, controller, model, monitoring, repository, service, utils, validation) uses `testImplementation'com.tngtech.archunit:archunit-junit5:1.5.0'` and combines layer rules with repository-suffix naming, no-Spring-Web-in-services, and SAP rule that all DataProcessor implementations inherit StandardProcessor (standard rule plus custom ArchCondition).
- Comments note limits and extensions: layer predicates can be evaded by renaming, duplication of existing helpers is architecturally legal, semantic duplication needs linters like SonarQube, and agents inventing new top-level packages motivates a custom rule restricting new packages unless declared module boundaries.
## The argument in five moves
1. AI agents accelerate code generation but introduce architectural drift through local optimization, arbitrary abstractions, re-implementation, and verbosity.
2. Explicit executable rules are therefore required so controllers cannot access repositories, services cannot depend on controllers, and repositories cannot depend on upper layers.
3. ArchUnit provides that enforcement by analyzing Java bytecode and expressing package, class, annotation, and dependency rules as build-failing tests.
4. The checks are applied concretely — layer direction, placement, annotations, naming, cycles, visibility, module/library restrictions — including a hidden CI suite plus project-specific rules like repository-suffix naming, no Spring Web in services, and DataProcessor-must-extend-StandardProcessor.
5. Layer predicates alone remain evadable by renaming or reinventing helpers, so semantic duplication needs linters like SonarQube and new top-level packages need an explicit module-boundary rule.
6. With those custom conditions in place, ArchUnit reliably protects structural agreements and makes agent-driven generation effective over a longer horizon, without replacing review and business-logic testing.
