[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Agent-Based Code Generation and Architectural Drift
**In one sentence:** AI agents generate code fast but drift architecturally via local optimization and verbosity, so ArchUnit executable tests in CI must enforce layer boundaries and project-specific structural agreements.
## Key points
- AI agents can quickly add endpoints, services, or repositories but do not necessarily follow project architecture, favoring local optimization, arbitrary abstractions, re-implementing existing solutions, and verbosity.
- Enforcing rules as tests/evals stops specific violations: controllers directly accessing repositories, services depending on controllers, and repositories depending on upper layers.
- ArchUnit analyzes Java bytecode and expresses rules for packages, classes, annotations, and dependencies as ordinary automated tests that fail the build on violation.
- Controllable checks include layer-dependency direction, class placement by name/annotation/inheritance, annotation presence/use (@Controller, @Service, @Repository), naming rules, cyclic-dependency prohibition, visibility, module/external-library restrictions, test placement, and inheritance/interface/specific-type calls.
- A hidden test suite running in CI but not exposed to the agent or its working context verifies genuine adherence rather than adaptation to known rules, complementing explicit structural rules.
- Example project layout (`Application.java`, controller, model, monitoring, repository, service, utils, validation) uses `testImplementation'com.tngtech.archunit:archunit-junit5:1.5.0'` and combines layer rules with repository-suffix naming, no-Spring-Web-in-services, and SAP rule that all DataProcessor implementations inherit StandardProcessor (standard rule plus custom ArchCondition).
- Comments note limits and extensions: layer predicates can be evaded by renaming, duplication of existing helpers is architecturally legal, semantic duplication needs linters like SonarQube, and agents inventing new top-level packages motivates a custom rule restricting new packages unless declared module boundaries.
---
## Agent-Based Code Generation and Architectural Drift
**Covers:** Agent-generated code drift vs architecture; ArchUnit tests enforcing layer boundaries

> "Today, an AI agent can quickly generate a significant amount of code: add new endpoints, services, or repositories. At the same time, it does not necessarily follow the project's architecture."

- Failure modes named: local optimization, arbitrary abstractions, avoiding importing ready-made solutions in favor of own implementations, verbosity.
- Consequence: "the problem of defining architectural boundaries is acute."
- Remedy: "Tests, and evals in a broader sense, are responsible for enforcing certain rules so that a controller does not start accessing a repository directly, a service does not receive a dependency on a controller, and a repository does not depend on upper layers."
- Claimed benefit: "This reduces the risk of unnoticed architectural drift and makes automated code generation more effective over a longer horizon."

## What Is ArchUnit
**Covers:** ArchUnit tests enforcing layer boundaries

> "ArchUnit is a library for testing the architecture of Java code. It analyzes bytecode and allows rules to be described for packages, classes, annotations, and dependencies between them."

- Rules are "represented as ordinary automated tests, which makes it possible to stop a build when the architecture is violated."

## What Checks Can Be Performed
**Covers:** ArchUnit tests enforcing layer boundaries

| Category | Check as stated in chunk |
|---|---|
| Layer direction | dependencies between layers and the direction of those dependencies |
| Layer prohibitions | prohibiting controllers from accessing repositories; prohibiting service dependencies on controllers; prohibiting repository dependencies on services and controllers |
| Placement | placing classes in packages based on name, annotation, or inheritance |
| Annotations | the presence and use of annotations (@Controller, @Service, @Repository) |
| Naming | class and package naming rules |
| Cycles | prohibiting cyclic dependencies between packages |
| Visibility | the visibility of classes, methods, and fields |
| Modules/libraries | dependencies between modules and restrictions on external libraries |
| Tests | the placement of tests and production classes |
| Types | inheritance, interface implementation, and calls to specific types |

> "Some architectural rules are worth implementing as a hidden test suite: they run in CI but are not exposed to the AI agent or included in its working context."

- Purpose stated: "These checks verify that a change genuinely follows the project's architectural principles rather than merely adapting to rules the agent already knows about."
- Relation: "The hidden suite should complement the explicit rules that describe the expected project structure."

## Example in a Project
**Covers:** ArchUnit tests enforcing layer boundaries

Project layout as given:

```
├── Application.java
├── controller
├── model
├── monitoring
├── repository
├── service
├── utils
└── validation
```

Dependency added to module's `build.gradle`:

```
testImplementation'com.tngtech.archunit:archunit-junit5:1.5.0'
```

Test composition as described: "combines restrictions on dependencies between layers with repository naming rules, a prohibition on Spring Web in services, and a project requirement for SAP processors: all DataProcessor implementations must inherit from StandardProcessor."

Rules listed (names verbatim from chunk body, code minified in source):

- `controllersDoNotAccessRepositories` — no classes in `..controller..` should depend on `..repository..`
- `servicesDoNotAccessControllers` — no classes in `..service..` should depend on `..controller..`
- `repositoriesDoNotAccessUpperLayers` — no classes in `..repository..` should depend on `..controller..`, `..service..`
- `repositoryInterfacesUseRepositorySuffix` — interfaces in `..repository..` should have simple name ending with `Repository`
- `servicesDoNotUseSpringWeb` — no classes in `..service..` should depend on `org.springframework.web..`
- `sapProcessorsUseTheStandardProcessingPipeline` — classes in `..sap.integration..` implementing `DataProcessor` should be assignable to `StandardProcessor`
- `customCondition` (`extend StandardProcessor`) + `dataProcessorsExtendStandardProcessors` — custom `ArchCondition<JavaClass>` emitting `"%s implements DataProcessor but does not extend StandardProcessor"` via `SimpleConditionEvent.violated` for a more descriptive error message.

## Conclusion
**Covers:** ArchUnit tests enforcing layer boundaries

> "ArchUnit, of course, does not completely eliminate the need for review and business logic testing, but it reliably protects agreements about the project's structure."

- "A small set of rules is especially useful in teams where code is created or modified by AI agents: CI can immediately identify architectural violations."
- "ArchUnit provides additional and almost unlimited flexibility through the ability to create custom conditions and rules, making it possible to adapt checks to the specific requirements of a project."

## Discussion attached to chunk
**Covers:** Agent-generated code drift vs architecture; limits of layer rules

- Comment (Raknaos): "a rule set catches architectural drift, but an agent optimising against the rules drifts in a way the rules cannot see" — example: "`Services must not depend on controllers` does not stop a service from calling something that is a controller under another name — it just moves the violation behind a package that satisfies the predicate"; "reinventing a utility instead of importing the existing one is architecturally legal, so no layer rule fires on it."
- Reply (l3o6): "There is no fully reliable static analysis method for semantic duplication. Code duplication can be detected reasonably well by advanced linters like SonarQube."
- Comment (Jo Do): "Architectural drift is the slow leak of agent-generated code, and executable rules are a good match for it because agents are tireless at re-violating whatever is not enforced" — proposes "a rule against new top-level packages without an explicit module boundary - agents love inventing a fresh home for code instead of finding the existing one, and import-level rules alone will not catch it."
- Reply (l3o6): "Agreed. A custom ArchUnit rule can help here by restricting new top-level packages unless they are explicitly declared as module boundaries."
