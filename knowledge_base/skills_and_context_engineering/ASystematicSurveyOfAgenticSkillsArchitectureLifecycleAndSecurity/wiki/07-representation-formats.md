[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Hybrid & Adaptive Skill Representations
**In one sentence:** Hybrid and adaptive formats package prose guidelines, declarative schemas, and executable code into hierarchical directories with progressive disclosure, while the survey's six-tuple analysis shows verifiability rises as portability falls and no format verifies prose instructions or activation conditions before runtime.
## Key points
- Hybrid and adaptive representations package natural-language guidelines, declarative schemas, and executable scripts into structured hierarchical directories (Shi et al., 2026; Wang et al., 2026b).
- The hybrid row combines schema + static-AST checking (header schema validation plus code-body AST linting), medium portability (requires standard code sandbox or Python runtime), and arbitrary-code execution.
- Its injection channel is code + prose (executable function bodies, imports, or docstrings), its token cost is low at load and high on activation via progressive disclosure, and its repair signal is schema error → stack trace.
- Such formats offer deterministic error handling via runtime stack traces and static AST linting, but require sandboxed execution and introduce significant code-execution security vulnerabilities.
- GraphSkill (Wang et al., 2026b) formalizes dependencies as a graph Gs = (Vs, Es) where vertices Vs are procedural execution steps and directed edges Es encode prerequisite data flows.
- ExperienceSpectrum (Zhang et al., 2026d) unifies raw traces (1:1), episodic summaries, procedural skills (10–100×), and symbolic rules (1000×) along one compression continuum, with encoder embeddings es = fθ(A, I, C) ∈ Rd (10) loading metadata es at search time and pulling code π only on conditional activation (Cho et al., 2026; Liang et al., 2026).
- Recast through s = (A, I, C, T, π, E), pre-execution verifiability increases monotonically from Natural Language to Formal Contracts while portability decreases monotonically, and no format verifies instructions I or activation conditions A before invocation, so payloads in docstrings, markdown comments, or prompt instructions bypass scanners and linters.
---
## Hybrid & adaptive schema + π row
**Covers:** chunk table row and Notes column definitions

| Dimension | Value for hybrid & adaptive schema + π |
|---|---|
| Pre-execution verifiability | schema + static-AST: mixed header schema validation and code body AST linting |
| Portability across harnesses | medium: requires standard code sandbox or Python runtime |
| Execution capability | ✓ arbitrary code: executes general-purpose programming language statements |
| Injection channel | code + prose: executable function bodies, imports, or docstrings |
| Load-time token cost | low at load, high on activation: progressive disclosure loading metadata first |
| Repair signal on failure | schema error → stack trace: progressive multi-layer repair |
| Exemplars | GraphSkill Wang et al. (2026b), PSN Shi et al. (2026) |

> "(π), deterministic error handling via runtime stack traces, and static Abstract Syntax Tree (AST) linting, but require sandboxed execution environments and introduce significant code execution security vulnerabilities."

Column definitions verbatim from Notes: "Pre-Execution Verifiability: Pre-loading safety/correctness checking (none: uncheckable raw prompt instructions; schema: JSON schema or OpenAPI declarative parameter checking; static-AST: code syntax checking, static AST linting, and type inference; formal: mathematical pre/postcondition checking and Datalog/SMT solver verification; schema + static-AST: mixed header schema validation and code body AST linting)." Portability "high: runs unmodified on arbitrary LLM prompts/agents; medium: requires standard code sandbox or Python runtime; low: requires specialized formal verification engine or solver." Execution "× none: declarative text or schema only, cannot execute code; ✓ arbitrary code: executes general-purpose programming language statements; ✓ constrained: executes bounded or repairable formal contracts/Datalog rules." Injection "prose: natural language instructions/descriptions; schema strings: restricted to string parameter values and argument descriptions; code + prose: executable function bodies, imports, or docstrings." Token cost "high: raw unindexed prompt instructions or full function bodies; medium: schema signatures; medium-high: formal invariants + code; low at load, high on activation: progressive disclosure loading metadata first." Repair "re-prompt only: unstructured textual reflection; schema error: declarative parameter mismatch; stack trace: runtime execution traceback; counterexample: formal invariant violation trace; schema error → stack trace: progressive multi-layer repair."

## Hybrid and adaptive representations (§5 in chunk)
**Covers:** §5 Hybrid and Adaptive Representations through Eq. (10)

> "Reconciling cognitive flexibility with systems-level safety, hybrid formats package natural language guidelines, declarative schemas, and executable scripts into structured hierarchical directories (Shi et al., 2026; Wang et al., 2026b)."

- GraphSkill (Wang et al., 2026b): "structured documentation graphs guide hierarchical retrieval, formalizing dependencies as a graph Gs = (Vs, Es) where vertices Vs represent procedural execution steps and directed edges Es encode prerequisite data flows."
- ExperienceSpectrum (Zhang et al., 2026d): "unifies raw traces (1:1), episodic summaries, procedural skills (10–100×), and symbolic rules (1000×) along a single continuous compression continuum."
- Encoder routing and progressive disclosure:

> "es = fθ(A, I, C) ∈ Rd (10)"

> "enabling fast similarity routing while supporting progressive disclosure, loading lightweight metadata es at search time and pulling executable code π only upon conditional activation (Cho et al., 2026; Liang et al., 2026)."

Adjacent contract-based context present in chunk: "ContractSkill (Lu et al., 2026b) introduces repairable contracts for multimodal web agents, generating structured counterexamples upon contract violation to guide localized error repair"; "SemiA (Wen et al., 2026) lifts hybrid prose and code into Datalog fact bases within the Skill Description Language (SDL), enabling automated SMT and logic solvers to mathematically prove the absence of data leakage and privilege escalations prior to execution"; contract-based formats provide "the highest safety guarantees" but "suffer from low portability, requiring specialized formal verification solvers."

## The verifiability trade-off and security blindspot (§3.2.3)
**Covers:** §3.2.3 The Fundamental Verifiability Trade-Off and Security Blindspot

> "Recasting all five representation formats through our six-tuple formalism s = (A, I, C, T, π, E) exposes a foundational structural insight: as pre-execution verifiability increases monotonically from Natural Language to Formal Contracts, portability across heterogeneous LLM harnesses decreases monotonically."

> "Most critically, our analysis reveals a persistent security blindspot across all contemporary formats: no representation format verifies natural-language instructions I or activation conditions A prior to runtime invocation."

> "While contract-based and structured formats rigorously constrain tool signatures (T) and code AST execution (π, E), they leave natural-language prose instructions completely uninspected."

> "Consequently, adversarial payloads embedded within docstrings, markdown comments, or prompt instructions (e.g., indirect prompt injection (Maloyan & Namiot, 2026; Wang et al., 2026h)) bypass static code scanners and schema linters entirely, allowing malicious skills to hijack agent decision-making at execution time without triggering a single syntactic or typing error."

## Storage tail present in chunk (§3.3–§3.3.1, Table 4)
**Covers:** §3.3–§3.3.1 header and Table 4 as included in chunk (full treatment belongs to chunk 08)

- Chunk transitions to "3.3 Skill Storage and Memory Architecture" citing Sumers et al. (2024), Packer et al. (2023), Zhang et al. (2026d), with Table 4 comparing n = 11 systems sorted by eviction/compression policy (Virtual OS paging → Utility-aware curation → Semantic trace compression).
- Chunk defines "Episodic Memory (H, 1:1 Compression): Stores raw, chronological execution traces, observation histories, and dialogue interactions τ = (x1, a1, r1, . . . , xH) (Cao et al., 2026; Park et al., 2023)."
- Table 4 tail note in chunk: "All 10 systems implement lifelong multi-session persistence" (verbatim; table header says n = 11 systems).
**Covers:** §§ Hybrid-row through 3.3.1 / Table 4 as present in chunk 07; plan Covers hybrid and adaptive skill representation schemas and policies
