> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# AgentModernize Overview: Preserving Business Logic in Legacy Modernization
**In one sentence:** AgentModernize treats legacy modernization as behavioral preservation via four agents — Legacy Analyzer, Specification Generator, Modernization Transformer, and Equivalence Validator — joined by an inspectable Behavioral Specification Graph (BSG) that must be explicit before code generation, achieving 23.0–23.8% mean BER versus 12.4% and 4.5% for single-prompt baselines on LegacyModernize-8.
## Key points
- Modernization fails behaviorally, not syntactically: line-by-line COBOL-to-Java translation can compile and run while silently dropping edge-case handling, validation logic, and undocumented cross-module constraints.
- AgentModernize decomposes modernization into four agent-handled phases: (1) Legacy Analyzer extracts explicit and implicit rules, control flows, and operational constraints; (2) Specification Generator encodes them into BSGs with preconditions, postconditions, and invariants; (3) Modernization Transformer generates modern services from the BSG; (4) Equivalence Validator checks code against the BSG via generated tests and differential trace analysis with iterative correction.
- The BSG is the key intermediate artifact and "glass box" between understanding and generation: extracted logic is made explicit and inspectable before any code is written, with targeted correction loops on divergence instead of full re-generation.
- On LegacyModernize-8 (eight synthetic telecom and banking scenarios, fair protocol with tests generated from each method's own API surface, 3 trials, temperature 0.0, GPT-4o-mini), AgentModernize with feedback achieves 23.0% mean BER (non-zero on 5/8 scenarios, up to 53.3%) and without feedback 23.8%, versus 12.4% for SP-LLM (non-zero on 2/8) and 4.5% for CoT-LLM (2/8).
- The feedback loop is decisive for scenarios requiring iterative correction (S4, S6, S7) but regresses code in others (S2, S8); no single method dominates all scenarios.
- The bottleneck is code generation, not extraction: the BSG captures 92.3% of gold-standard rules with 90.2% precision.
- A cross-model study (GPT-4o, GPT-5.3-codex) finds the pipeline's benefit is inversely correlated with model capability — stronger models achieve higher BER with single-prompt methods than with the pipeline — while the pipeline's traceable artifacts (business rule inventory, BSG, equivalence reports) provide an audit trail for regulated industries that single-prompt approaches cannot match.
---
## Abstract: modernization as behavioral preservation
**Covers:** Abstract

Legacy modernization breaks business logic more often than most teams expect because most tools and LLM-based approaches treat it as syntax translation — convert COBOL to Java, swap PL/SQL for Python, ship it — losing implicit rules, edge-case handling, and cross-module constraints that keep production systems running until something fails in production.

AgentModernize is presented as a multi-agent framework with four agents for extraction, specification, code generation, and validation, whose Behavioral Specification Graph (BSG) forces extracted business logic to be explicit and inspectable before code generation.

| Method | Mean BER (GPT-4o-mini) | Scenarios with non-zero BER |
|---|---|---|
| AgentModernize with feedback | 23.0% | 5/8 (up to 53.3%) |
| AgentModernize without feedback | 23.8% | — (reported mean only in this chunk) |
| SP-LLM | 12.4% | 2/8 |
| CoT-LLM | 4.5% | 2/8 |

Evaluation protocol in this chunk: LegacyModernize-8 (eight synthetic telecom and banking scenarios), fair protocol where each method's tests are generated from its own API surface, 3 trials, temperature 0.0.

## I. Introduction: why syntax translation fails
**Covers:** Section I (Introduction), paragraphs 1–4

Core systems in telecommunications, finance, and healthcare run on 20–30-year-old COBOL batch jobs, PL/SQL contract logic, and shell-script provisioning workflows, refined through years of production experience, bug fixes, and regulatory adaptation, but expensive to maintain, hard to integrate, and fragile as original engineers retire.

Business rules are rarely documented; they live in control flow patterns, conditional branches, exception handlers, and configuration files. Consequences cited:

> "A line-by-line COBOL-to-Java translation can compile and run yet silently break edge-case handling, alter validation logic, or drop constraints that were never written down [4]."

Concrete example given verbatim in spirit:

> "We saw this firsthand in a telecom provisioning workflow where a syntactically correct translation passed compilation but silently dropped a suspended-account exemption that had been in production for fifteen years. The system looked modern and behaved differently."

Why single-prompt LLM conversion is brittle:

- Context windows cannot hold an entire legacy codebase.
- A single generation pass provides no way to verify behavior was preserved.
- A monolithic prompt conflates understanding, specification, transformation, and validation, tasks that benefit from separation.

## The four-agent pipeline and the BSG "glass box"
**Covers:** Section I, enumerated phases 1–4

1. **Legacy Analyzer** — extracts both explicit and implicit business rules, along with control flows and operational constraints, from legacy artifacts.
2. **Specification Generator** — encodes extracted logic into Behavioral Specification Graphs (BSGs), a structured intermediate representation with preconditions, postconditions, and invariants.
3. **Modernization Transformer** — generates modern service implementations from the BSG, preserving behavioral contracts.
4. **Equivalence Validator** — checks generated code against the BSG through automated test generation and differential trace analysis, feeding failures back for iterative correction.

Verbatim role of the BSG:

> "The BSG acts as a "glass box" between legacy understanding and modern generation: extracted business logic is explicit and inspectable before any code is written."

> "When the Validator detects a behavioral divergence, it triggers a targeted correction loop rather than a full re-generation."

## Contributions
**Covers:** Section I.A (Contributions)

- A **multi-agent framework** that decomposes legacy modernization into extraction, specification, transformation, and validation, with a feedback loop for iterative correction.
- **Behavioral Specification Graphs**, an intermediate representation that captures business rules, pre/post-conditions, data constraints, and control flow dependencies in an inspectable, verifiable form.
- An **automated equivalence checking approach** based on test oracle generation from BSG specifications, combined with differential trace analysis.
- An **empirical evaluation** on an eight-scenario benchmark (including a held-out banking scenario) with ablation and model comparison, showing that the multi-agent pipeline with feedback achieves the highest BER on scenarios requiring iterative correction, while revealing that feedback can regress code in other scenarios.

## Related work context in this chunk
**Covers:** Section II.A–II.C (as present in chunk 1/5)

- **Legacy modernization:** early frameworks from wrapping to full re-engineering and the horseshoe model (iterative abstraction, transformation, refinement); model-driven MoDisco with KDM/ADM requires manual effort rivaling modernization cost; industry tools (IBM Rational Asset Analyzer, Micro Focus Enterprise Analyzer, COBOL-to-Java transpilers) handle syntactic translation but "compile-and-run" is not behavioral equivalence and none publish behavioral equivalence metrics.
- **Design/workflow recovery and summarization:** Zou and Hung extract workflow structure from e-commerce applications; Zhang et al. survey code summarization; the Legacy Analyzer is closest to workflow recovery and the BSG is analogous to a structured code-level summary, but AgentModernize adds a closed loop with synthesis and differential testing — recovery/summarization stops at the human-readable artifact, whereas the BSG must be executable enough for downstream synthesis and testing.
- **BSG versus established IRs:** KDM/ADM encode legacy semantics; JML/Eiffel encode pre/post/invariants per method; BSG differs in three respects stated in the chunk: (1) designed for LLM-mediated extraction with per-rule confidence scoring and source traceability; (2) distinguishes explicit from implicit rules (absent from KDM/JML); (3) serves as an inspectable trust boundary between LLM extraction and LLM generation with no pre-LLM analog.
- **LLMs for SE:** Pan et al. found GPT-4 produces syntactically correct cross-language translations but introduces semantic bugs in complex control flows, consistent with low single-prompt BER here (12.4% SP-LLM, 4.5% CoT-LLM mean).
- **Scale argument:** for a self-contained utility function single-pass may work, but not for the cited example of "a 280-line COBOL provisioning workflow with thirteen interacting business rules and implicit logic buried in exception handlers."
- **Multi-agent LLMs:** MetaGPT (architect/engineer/tester), ChatDev (software-company dialogue), AgentCoder (generator plus adversarial test generator), and Self-Refine / Reflexion self-improvement via self-generated feedback, a principle the feedback loop shares.
