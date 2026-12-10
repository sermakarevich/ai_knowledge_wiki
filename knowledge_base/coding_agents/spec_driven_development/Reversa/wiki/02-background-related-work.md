> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 2 Background and Related Work
**In one sentence:** The techniques for understanding software, generating documentation, and executing tasks with agents already exist, but there is no systematic bridge converting legacy systems without explicit specifications into traceable operational specifications for coding agents — and Reversa is proposed as that bridge.

## Key points
- The chunk's central claim is that the problem is not missing techniques for comprehension, documentation, or agentic execution, but the lack of a systematic bridge from legacy systems without explicit specifications to traceable operational specifications for coding agents.
- Reversa explicitly does not automatically recompile, restructure, or modernize the system; it derives technical documentation and operational specifications from existing evidence such as code, data, and implementation conventions.
- Reversa reuses the reverse-engineering and modernization tradition (metamodels, model-driven reverse engineering, domain-knowledge preservation) but changes the primary consumer from humans and analysis tools to coding agents needing actionable, traceable, and reviewable contracts.
- Repository-level LLM documentation work (RepoAgent [22], hierarchical function/file/package summarization [8], legacy-language documentation [9], knowledge-graph and benchmark context [3, 39]) treats the repository as the unit of analysis, but generated text is not automatically safe for agents.
- Macke and Doyle [23] empirically show incorrect documentation can harm LLM code understanding while missing or incomplete documentation does not cause the same type of harm, which the chunk uses to justify explicit confidence levels and gaps instead of presenting fragile inferences as facts.
- Unlike many requirements/specification approaches that start from available requirements, comments, or documentation (e.g., Xie et al. [37], Krishna et al. [18], ReqInOne [42]), Reversa starts from systems where operational knowledge is only implicit, and orients the specification toward coding agents with traceability, confidence, and explicit gaps.
- Downstream agent work (SWE-bench [15], SWE-agent [38], ChatDev [26], plus surveys of LLM agents for code generation, testing, debugging, and maintenance) assumes tasks, context, and correctness criteria are already available; Reversa supplies an earlier layer that reconstructs operational knowledge before maintenance, migration, or evolution is delegated to agents.

---
**Covers:** Section 2 Background and Related Work (pp. 3–4 in chunk)

## 2.1 Reverse engineering and program comprehension
**Covers:** Section 2.1

Reversa builds on reverse-engineering, architecture-description, and modernization work that treats existing systems as evidence sources for reconstructing structure, behavior, and modernization options. Cited foundations include program metamodels and intermediate representations for classifying and extending reverse-engineering tools [35], and model-driven reverse engineering for legacy information systems plus modernization studies emphasizing domain-knowledge preservation across technology-platform changes [27, 2, 25].

Scope delimitation stated in the chunk:

> "Reversa does not automatically recompile, restructure, or modernize the system; it derives technical documentation and operational specifications from existing evidence."

The chunk also cites empirical architecture-practice work showing persistent difficulties across requirements, design, construction, testing, and maintenance around knowledge management, documentation, tooling, and process [31], and draws the consequence:

> "before delegating maintenance, migration, or evolution to AI agents, operational knowledge about the system must be reconstructed."

Reversa's shift within this line: same modern reverse-engineering and modernization tradition, but the artifact's primary consumer changes from humans and analysis tools to coding agents that need actionable, traceable, and reviewable contracts.

## 2.2 Repository documentation and summarization with LLMs
**Covers:** Section 2.2

Recent work cited as treating the repository (not isolated functions) as the unit of analysis:
- RepoAgent: framework to generate, maintain, and update repository-level code documentation [22].
- Hierarchical summarization aggregating function, file, and package levels to support comprehension of business applications [8].
- LLM-generated documentation for legacy modernization, including legacy languages, showing promise of generated comments alongside the need for better evaluation metrics [9].
- Knowledge-graph and benchmark-oriented work making repository-level context a first-class object for code generation and evaluation [3, 39].

Safety caveat, citing Macke and Doyle [23]: incorrect documentation can harm LLM code understanding, while missing or incomplete documentation does not necessarily produce the same type of harm. The chunk's design consequence:

> "documentary claims should carry explicit confidence levels and gaps, rather than presenting fragile inferences as facts."

Goal restated: not only explanatory text, but reverse documentation organized as an operational specification traceable to code and suitable for human validation.

## 2.3 Requirements and specification generation with LLMs
**Covers:** Section 2.3

Adjacent specification-generation work surveyed:
- Xie et al. evaluate LLMs for generating software specifications from comments or documentation, comparing multiple models with traditional approaches and analyzing failure cases [37].
- Krishna et al. evaluate GPT-4 and CodeLlama for generating, validating, and correcting software requirements specification documents [18].
- ReqInOne proposes a modular agent converting natural language into structured SRS artifacts via summarization, extraction, and requirements classification [42].
- Adjacent requirements-engineering mechanisms: generative AI, retrieval-augmented generation, use-case model generation, and cause-effect graph generation [1, 24, 11, 17].
- Formal-specification and assertion-generation works such as AutoReSpec, KerSpecGen, and RAG-driven assertion generation, emphasizing verifiable specifications and validation feedback [5, 34, 21], described as more localized or specialized than whole-legacy-system reverse documentation engineering.

Two stated differences of Reversa from this line:
1. Starting point: many of these works start from already-available requirements, comments, or documentation, while Reversa starts from existing systems where operational knowledge may be only implicit in code, data, and implementation conventions.
2. Contract orientation: Reversa specifications are oriented toward use by coding agents, with traceability, confidence, and explicit gaps as part of the contract.

## 2.4 Software agents and multi-agent workflows
**Covers:** Section 2.4

The chunk maps the downstream consumer — agents acting on real code — via surveys and systems:
- Surveys mapping hundreds of works on LLMs for SE and LLM-based agents (code generation, testing, debugging, maintenance, tool use, interaction with external environments) [41, 12, 13, 29, 20].
- Broadening beyond single-turn completion: code models, program synthesis, code-generation challenges, reasoning and planning, agent training, and practical prompting [7, 4, 33, 10, 32, 36].
- SWE-bench: real maintenance problems from issues and pull requests requiring repository comprehension, cross-file coordination, and test validation [15].
- SWE-agent: agent-computer interfaces affect agents that navigate, edit, and test repositories [38].
- Evaluation and governance needs: reproducible, explainable, effective evaluation settings [19]; connecting automation with governance, evidence, and process constraints [40, 28, 16].

Reversa's claimed layer relative to these works:

> "transforming implicit legacy knowledge into operational specifications that can guide those agents before maintenance, migration, or evolution is executed."

Multi-agent precedent cited: ChatDev shows role decomposition and communication can structure development workflows [26]; in Reversa, decomposition is applied to a different life-cycle phase — system mapping, technical analysis, rule extraction, architectural synthesis, specification writing, and confidence review.

## 2.5 Positioning synthesis
**Covers:** Section 2.5 and Table 1

Synthesis claim: the literature covers parts of the problem — reverse engineering recovers knowledge; LLM documentation/summarization produces repository-level explanations; requirements/specification generation explores formal or semi-formal artifacts; software agents execute real repository tasks — but their intersection remains underconsolidated:

> "converting legacy software without explicit specifications into traceable operational contracts, marked by confidence and gaps, to guide coding agents."

| Work line | Main focus | Typical consumer | Reversa position |
|---|---|---|---|
| Classical reverse engineering | Recover components, relationships, abstractions, and design | Engineers, architects, and analysis tools | Uses the conceptual basis, but directs the output to coding agents |
| Repository documentation with LLMs | Generate and maintain explanations at code and repository level | Human developers and technical documentation | Requires traceability, confidence, and gaps for operational use |
| Requirements and specification generation | Produce SRS, formal contracts, or semi-formal specifications | Analysts, verifiers, and requirements pipelines | Uses the legacy system as the primary source, not only requirements or comments |
| Software agents | Execute maintenance, testing, debugging, and development tasks | Repositories with defined tasks and correctness criteria | Provides an earlier layer of operational contracts for these agents |

Table 1: Comparison between related-work lines and the positioning of Reversa (as captioned in the chunk).

Closing positioning: Reversa does not replace classical reverse engineering, automatic documentation, SRS generation, or coding agents, but connects them through a reverse documentation engineering pipeline that treats legacy code as evidence, produces operational specifications as an intermediate artifact, and preserves human validation as an explicit part of the process.
