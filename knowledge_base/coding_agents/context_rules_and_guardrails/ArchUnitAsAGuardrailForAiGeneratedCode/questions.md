---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: ArchUnit as a Guardrail for AI-Generated Code - DEV CommunityNavigation menuSearchSearchCloseMore...Copy linkEnter fullscreen modeExit fullscreen modeEnter full

### Q1. Why does AI-agent-generated code create architectural drift even when it correctly adds endpoints, services, or repositories?

> [!tip]- Answer
> > AI agents favor local optimization, arbitrary abstractions, re-implementing existing solutions instead of importing them, and verbosity, so each addition can violate the project's intended structure. The article states the agent does not necessarily follow the project architecture, making explicit boundary definition acute. Executable tests and evals must therefore enforce the rules so drift is caught rather than accumulating silently. See [[wiki/01-agent-based-code-generation-and-architectural-drift|Agent-Based Code Generation and Architectural Drift]].

### Q2. Which three layer-dependency violations must executable rules specifically forbid in the article's remedy?

> [!tip]- Answer
> > The remedy forbids controllers directly accessing repositories, services receiving a dependency on controllers, and repositories depending on upper layers such as services or controllers. These prohibitions turn architectural intent into tests that fail the change instead of allowing quiet drift. Enforcing them makes automated code generation more effective over a longer horizon. See [[wiki/01-agent-based-code-generation-and-architectural-drift|Agent-Based Code Generation and Architectural Drift]].

### Q3. What is ArchUnit and how does it enforce architecture in a Java build?

> [!tip]- Answer
> > ArchUnit is a library for testing Java architecture that analyzes bytecode and expresses rules for packages, classes, annotations, and dependencies between them. Rules are written as ordinary automated tests, so a violation fails the build. That mechanism lets teams gate AI-generated changes on structural agreements in CI. See [[wiki/01-agent-based-code-generation-and-architectural-drift|Agent-Based Code Generation and Architectural Drift]].

### Q4. What categories of checks can ArchUnit express beyond simple layer direction?

> [!tip]- Answer
> > Beyond layer direction, ArchUnit can check class placement by name, annotation, or inheritance; annotation presence and use such as @Controller, @Service, and @Repository; and class and package naming rules. It can also prohibit cyclic package dependencies, constrain visibility, restrict module and external-library dependencies, control test placement, and check inheritance, interface implementation, and calls to specific types. Together these cover placement, naming, cycles, visibility, and coupling in one test framework. See [[wiki/01-agent-based-code-generation-and-architectural-drift|Agent-Based Code Generation and Architectural Drift]].

### Q5. Why should some architectural rules run as a hidden test suite in CI rather than being visible to the AI agent?

> [!tip]- Answer
> > A hidden suite runs in CI but is not exposed to the agent or included in its working context, complementing the explicit rules describing expected structure. Its purpose is to verify that a change genuinely follows architectural principles rather than merely adapting to known rules. This guards against the agent optimizing its output to satisfy visible predicates while drifting elsewhere. See [[wiki/01-agent-based-code-generation-and-architectural-drift|Agent-Based Code Generation and Architectural Drift]].

### Q6. In the example project, which concrete ArchUnit rules combine layer, naming, library, and project-specific constraints?

> [!tip]- Answer
> > The example uses a layout with controller, model, monitoring, repository, service, utils, and validation plus `testImplementation'com.tngtech.archunit:archunit-junit5:1.5.0'`. Its tests combine `controllersDoNotAccessRepositories`, `servicesDoNotAccessControllers`, and `repositoriesDoNotAccessUpperLayers` with `repositoryInterfacesUseRepositorySuffix` and `servicesDoNotUseSpringWeb`. A project-specific SAP rule then requires every `DataProcessor` implementation in `..sap.integration..` to inherit `StandardProcessor`, implemented once as a standard rule and once as a custom `ArchCondition` with a descriptive violation message. See [[wiki/01-agent-based-code-generation-and-architectural-drift|Agent-Based Code Generation and Architectural Drift]].

### Q7. (Evaluation) A team relies only on the three layer-direction rules to govern AI agents and considers review optional — should they keep that setup?

> [!tip]- Answer
> > No, they should keep review and extend enforcement: layer predicates can be evaded by renaming a controller-like class so it sits behind a satisfying package, and reinventing a utility is architecturally legal so no layer rule fires. Semantic duplication has no fully reliable static-analysis fix but is detected reasonably well by linters like SonarQube, while agents inventing fresh top-level packages call for a custom rule restricting new packages unless declared module boundaries. ArchUnit therefore reliably protects structural agreements without eliminating review and business-logic testing. See [[wiki/01-agent-based-code-generation-and-architectural-drift|Agent-Based Code Generation and Architectural Drift]].
