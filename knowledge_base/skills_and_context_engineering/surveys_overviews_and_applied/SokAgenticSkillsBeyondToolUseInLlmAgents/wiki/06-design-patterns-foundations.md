> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Design Patterns Foundations: Workflow Enforcement, Self-Evolving Libraries, Hybrid Macros
**In one sentence:** This chunk describes Pattern-3 workflow enforcement that hard-gates agent behavior into prescribed sequences, Pattern-4 self-evolving skill libraries whose viability depends on automated verification (with self-generated skills averaging −1.3 pp per SkillsBench), and Pattern-5 hybrid NL+code macros that pair human-readable specifications with executable steps.
## Key points
- Code-based skills composed of function calls, imports, and control flow are brittle: they break when underlying APIs, UI elements, or environmental conditions change, requiring maintenance and version management (§4.4).
- Pattern-3 workflow-enforcement skills impose hard-gated processes — e.g., a TDD skill mandating write-tests-before-implementation, run the suite, and iterate until all tests pass — where the agent cannot skip or reorder steps.
- LATS (Language Agent Tree Search) [54] enforces a tree-search workflow combining planning, acting, and reflection in a structured loop, and systematic debugging skills enforce a diagnosis-before-fix methodology (reproduce bug, identify root cause, verify fix).
- Pattern-3 trades flexibility for reliability by constraining the action space to a proven sequence, reducing hallucination-driven shortcuts and providing an audit trail; it operates at the controller level and its governance surface is the rule set itself, compromisable via prompt injection.
- Pattern-4 self-evolving skill libraries distill successful trajectories into new or refined skills after each task, indexed by natural-language descriptions; CRADLE [40] adds explicit memory management linking skills to episodic context for environment-similarity retrieval.
- Voyager [33] is the canonical Pattern-4 example: it generates code-based skills, validates them through in-game execution, and incorporates verified skills into a persistent library.
- SkillsBench benchmark [32] reports self-generated skills average −1.3 pp relative to skill-free baselines with only one of five tested configurations showing any improvement, versus Voyager and Eureka succeeding in constrained environments with deterministic execution verification — so self-generation viability depends on domain specificity and automated verification, lest libraries accumulate "skill debt."
- Pattern-5 hybrid NL+code macros combine natural-language purpose/applicability/logic with executable code snippets, reference documents, or tool-calling sequences; e.g., Claude's skill system (markdown documents with instructions, code blocks, external-asset references) and ReAct [34] alternating NL reasoning with executable actions — flexible but risky where instructions conflict with code (boundary ambiguity).
---
## Code-skill brittleness
**Covers:** §5 (preceding Pattern-3 fragment)

Skills "also composed of function calls, imports, and control flow" suffer brittleness: "code skills break when underlying APIs, UI elements, or environmental conditions change, necessitating maintenance and version management (§4.4)."

## Pattern-3: Workflow Enforcement
**Covers:** §5.4

Workflow-enforcement skills "impose hard-gated processes on agent behavior, ensuring that the agent follows a prescribed methodology rather than improvising." Examples:

| Example | Mandated sequence |
|---|---|
| Test-driven development (TDD) skill | Write tests before implementation, run the test suite, iterate until all tests pass; the agent "cannot skip or reorder these steps" |
| LATS (Language Agent Tree Search) [54] | Tree-search workflow combining planning, acting, and reflection in a structured loop |
| Systematic debugging skills | Diagnosis-before-fix: reproduce the bug, identify root causes, verify the fix before declaring success |

Trade-off and level:

- "This pattern sacrifices flexibility for reliability. By constraining the agent's action space to a proven sequence, workflow enforcement reduces the probability of hallucination-driven shortcuts and provides a clear audit trail."
- "Pattern-3 operates at the controller level: it prescribes how the agent executes rather than constituting a reusable skill artifact itself. LATS exemplifies a workflow controller that can host skills from other patterns."
- Governance surface: "the rule set itself: if an attacker can modify the workflow rules (e.g., through prompt injection), the enforcement mechanism is compromised."

## Pattern-4: Self-Evolving Skill Libraries
**Covers:** §5.5

Mechanism: "Self-evolving skill libraries combine skill execution with automated quality assessment and library maintenance. After each task, the system evaluates whether the agent's behavior produced a successful trajectory worthy of distillation into a new skill or refinement of an existing one," indexed by natural-language descriptions. "CRADLE [40] extends this paradigm with explicit memory management, linking skills to episodic context to enable retrieval based on environmental similarity."

Canonical example: "Voyager [33] provides a canonical example: it generates code-based skills, validates them through in-game execution, and incorporates verified skills into a persistent library."

Quality-control tension with exact numbers:

- "The SkillsBench benchmark [32] reports that self-generated skills average −1.3 pp relative to skill-free baselines, with only one of five tested configurations showing any improvement, indicating that zero-shot self-generation without iterative verification can degrade performance in open-ended settings."
- Contrast: "This contrasts with Voyager and Eureka, where self-generated skills succeed in constrained environments with deterministic execution verification, suggesting the viability of self-generation depends critically on domain specificity and the availability of automated verification."
- Warning: "Without human oversight or robust verification, self-evolving libraries risk accumulating 'skill debt' analogous to technical debt in software systems."

## Pattern-5: Hybrid NL+Code Macros
**Covers:** §5.6

Definition: "Hybrid skills combine natural-language specifications with executable components within a single package. The natural-language component describes the skill's purpose, applicability conditions, and high-level logic in human-readable form, while the executable component provides code snippets, reference documents, or tool-calling sequences that implement concrete steps."

Production instances:

- "Claude's skill system, for example, defines skills as markdown documents that include natural-language instructions, code blocks, and references to external assets" — appearing "in production agent systems where skills must be both human-auditable and machine-executable."
- "The ReAct paradigm [34] represents a lightweight version: the agent alternates between natural-language reasoning ('I need to search for X') and executable actions (search API call), with the interleaving serving as an implicit hybrid skill."

Advantage and risk:

- "The advantage of hybrid skills is flexibility: the natural-language component provides context and handles edge cases through reasoning, while the code component provides determinism for well-understood steps."
- "The risk is boundary ambiguity: when instructions conflict with code, the agent must decide which to follow, creating potential for inconsistent behavior."

## Pattern trade-off summary (table header present in chunk)
**Covers:** Table 4 header

The chunk ends with the header "TABLE 4. PATTERN TRADE-OFF SUMMARY ACROSS FOUR DIMENSIONS. H = HIGH, M = MEDIUM, L = LOW." No table body rows are present in this chunk.

**Covers:** §5.4–§5.6 plus code-skill brittleness fragment (§5, §4.4 reference); plan coverage: early design patterns (workflow enforcement; self-evolving and hybrid portions as present in chunk).
