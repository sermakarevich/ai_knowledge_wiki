> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skills vs Related Abstractions
**In one sentence:** Prompt templates alone are not skills, classical planning formalisms anticipate skill structure but assume symbolic state, and skills function as an agent's procedural memory that compresses procedures into reusable, reliable modules.
## Key points
- Prompt templates are static text fragments injected into the context window [27] with no applicability conditions, termination logic, or callable interfaces, so a template alone does not constitute a skill though it may form part of a skill's policy π.
- Hierarchical Task Networks (HTNs) [28] decompose tasks into sub-tasks with preconditions, mirroring hierarchical skill composition (§6.6.1).
- BDI (Belief-Desire-Intention) architectures [29] use reusable plan recipes with context conditions, which align with applicability conditions C and policy π.
- STRIPS/PDDL actions [30] make preconditions and effects explicit, anticipating skill applicability and termination conditions, but assume symbolic state whereas LLM skills act on natural-language observations and encode NL or hybrid policies.
- Anderson's ACT-R theory [8] distinguishes declarative memory (facts/episodes) from procedural memory (condition–action production rules), and experts differ from novices in procedural repertoire richness that frees working memory — the lens used for why skills matter.
- Without a skill layer, every task forces reasoning from first principles in a limited context window, re-deriving procedures; skills compress multi-step procedures into single retrievable units via chunking [31], reducing context-window load.
- SkillsBench [32] evidence: curated skills raise agent pass rates by 16.2 percentage points on average, while self-generated skills degrade performance by 1.3 pp, and a smaller model with curated skills can outperform a larger model without them — procedural memory as efficiency multiplier and partial substitute for scale.
- A verified curated skill is more reliable than an ad-hoc on-the-fly plan, "for the same reason that a tested library function is more reliable than inline code."
---
## Prompt templates are static
**Covers:** Skills vs tools, plans, memory, and prompt templates.

Prompt templates are "static text fragments injected into the context window [27]." They lack:

- applicability conditions
- termination logic
- callable interfaces

Claim: "A skill may contain a prompt template as part of its policy π, but a template alone does not constitute a skill."

## Classical AI planning formalisms
**Covers:** Skills vs tools, plans, memory, and prompt templates.

| Formalism | Mechanism | Mapping to skill abstraction |
|---|---|---|
| HTNs [28] | Methods decompose tasks into sub-tasks with preconditions | Mirrors hierarchical composition (§6.6.1) |
| BDI architectures [29] | Reusable plan recipes with context conditions | Align with C and π |
| STRIPS/PDDL actions [30] | Explicit preconditions and effects | Anticipates applicability and termination conditions |

Main difference is representational: "LLM-based skills act on natural-language observations and can encode policies as NL instructions or hybrid artifacts, while classical formalisms assume symbolic state." The formalization is kept representation-agnostic to connect these lines of work.

## Skills as procedural memory (§2.3)
**Covers:** Skills vs tools, plans, memory, and prompt templates.

Cognitive-science framing via Anderson's ACT-R [8]: declarative memory (facts and episodes) vs procedural memory (production rules encoding condition–action pairs). Experts differ from novices "less in what they know than in the richness of their procedural repertoire: action patterns that trigger automatically when conditions are met, freeing working memory for higher-level reasoning."

Analogous agent challenge: "Without a skill layer, every task requires the agent to reason from first principles within a limited context window, consuming tokens to re-derive procedures that could be stored and retrieved."

Role stated verbatim: "Skills serve as the procedural memory of the agent, compressing learned procedures into reusable modules that reduce the cognitive load on the model's context window, analogous to how chunking in human expertise compresses multi-step procedures into single retrievable units [31]."

Practical implication: value is reliability, not mere convenience — verified-across-contexts skill beats ad-hoc plan, like tested library function vs inline code. Supporting numbers from SkillsBench [32]: +16.2 pp average pass-rate gain from curated skills; −1.3 pp from self-generated skills encoding "incorrect or overly specific heuristics"; smaller model + curated skills can beat larger model without them. Interpretation given: "procedural memory serves as an efficiency multiplier and partially substitute for model scale."

## Methodology context present in chunk (§3–§3.3)
**Covers:** Skills vs tools, plans, memory, and prompt templates.

> Note: this chunk body interleaves later methodology text (two-column extraction); summarized here only as present, without importing outside facts.

- §3 / §3.1 Literature search: six databases — Google Scholar, Semantic Scholar, DBLP, ACM Digital Library, IEEE Xplore, arXiv; keyword queries including "agent skills, skill learning LLM, reusable agent behaviors, procedural knowledge agents, tool composition LLM, agent libraries, hierarchical agent policies"; forward/backward citation following from seed papers Voyager [33], ReAct [34], Reflexion [35], SWE-agent [2]; window January 2020–February 2025, with one concurrent exception SkillsBench [32] (February 2026); foundational cognitive-science [8][31], cognitive-architecture [9], RL [10] works included regardless of date.
- Inclusion if (i) introduces/implements/evaluates reusable procedural capabilities, (ii) addresses ≥1 lifecycle stage (discovery, refinement, distillation, storage, retrieval, execution, evaluation), or (iii) provides a benchmark where skills can be measured; excluded single-turn tool calling without procedural composition, pure prompt engineering without persistence/reuse, multi-agent coordination without skill abstraction, and fine-tuning-only for instruction following without explicit skill representation.
- §3.2 Corpus: ~180 candidates → 65 retained; 24 systems in Tables 2 and 5 in depth; corpus spans eight benchmark environments, seven design patterns, five representation categories.
- §3.3 Taxonomy development: bottom-up feature matrix (representation, acquisition, execution, storage, governance); clusters suggested seven design patterns (§5) and five representation categories (§5.10.1); three revision cycles until every deeply-analyzed system classified without forcing; representation × scope taxonomy orthogonal with scope from environments, validated by matrix coverage; patterns non-exclusive (e.g., marketplace-distributed plugin using metadata-driven loading with hybrid NL+code), composability treated as framework feature.
