[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Empirical Study Setup (arXiv:2603.29919v2 empirical)
**In one sentence:** An empirical study of 55,315 public skills finds systemic bloat — 26.4% missing routing descriptions, over 60% non-actionable body content, and reference files injecting tens of thousands of tokens — motivating the two-stage SkillReducer framework that achieves 48% description and 39% body compression with 2.8% quality gain.
## Key points
- The study analyzes 55,315 publicly available skills and finds 26.4% lack routing descriptions entirely, forcing blind body evaluation during routing.
- Over 60% of skill body content is non-actionable background or examples, and reference-heavy skills can inject tens of thousands of tokens per invocation.
- SkillReducer Stage 1 optimizes the routing layer by compressing verbose descriptions and generating missing ones via adversarial delta debugging.
- SkillReducer Stage 2 restructures bodies via taxonomy-driven classification and progressive disclosure, separating actionable core rules from supplementary on-demand content, validated by faithfulness checks and a self-correcting feedback loop.
- Evaluated on 600 skills plus SkillsBench, SkillReducer achieves 48% mean description compression and 39% mean body token reduction while improving functional quality by 2.8%.
- Benefits transfer across five models from four families with mean retention 0.965 and generalize to an independent agent framework.
- At equivalent token budgets, SkillReducer outperforms LLMLingua, direct LLM compression, truncation, and random removal in a controlled baseline comparison.
---
## Motivation and contributions
The chunk states skills are intended to save tokens by encapsulating reusable knowledge loaded on demand, but as currently authored they often increase token consumption, a phenomenon termed skill bloat, analogous to software bloat, which inflates costs without improving performance. Contributions listed are: empirical study of 55,315 skills (Section III); two-stage SkillReducer combining delta-debugging description compression with taxonomy-driven progressive disclosure (Section IV); evaluation showing token reduction with preserved or improved quality and a less-is-more effect (Section V); and an open-source build-time preprocessing tool for skill authors to be released upon acceptance.

## Skill model and routing
A skill `s` consists of four components: description (`s.d`), a short routing text used to decide invocation for a user request; body (`s.b`), the main Markdown instruction document injected on invocation; references (`s.R`), optional documentation, templates, or API specs loaded alongside the body; and scripts, executable tool code stated to be out of scope because they do not consume context tokens the same way. Runtime behavior: the agent matches a user request against all descriptions, selects the best match, then injects the selected skill's body and references for the interaction duration. Architectures are monolithic, where all content loads at once, versus tiered, where a compact core is always loaded and supplementary modules are fetched on demand via tool calls such as `read_file`, following progressive disclosure; Stage 2 automates the monolithic-to-tiered transformation.

## Context constraints and prior compression
LLMs operate within a fixed 128K–200K token window holding system prompts, skill content, history, and codebase context, where one large skill plus references can consume tens of thousands of tokens and multiple active skills can dominate the budget. Prior families cited are token-level pruning such as LLMLingua which removes low-perplexity tokens, embedding-level Gisting which compresses prompts into learned soft tokens, and summarization-based direct LLM rewriting. The chunk argues skills mix actionable rules, examples, and background in one document and must preserve routing correctness plus task performance, motivating structure-aware rather than uniform token- or sentence-level pruning.

## Delta debugging background
Delta debugging with the DDMIN algorithm is defined as: given changes `U` and a monotone predicate `O`, find a 1-minimal subset `U* ⊆ U` such that `O(U*)` holds and no proper subset satisfies `O`, via binary partitioning that tests halves and recursively discards unnecessary elements so every remaining element is individually necessary. Stage 1 adapts this by treating semantic clauses in a routing description as changes and routing correctness as the predicate, motivated by routing equivalence being query-dependent and unverifiable by a fixed test suite, hence using an adversarially constructed oracle to simulate routing decisions to reach 1-minimal form and restore functionality for missing descriptions.

## Empirical study sources and description measurement
The study uses three sources: (1) Wild — 55,315 user-created skills crawled from public GitHub repositories, filtered for valid SKILL.md files and deduplicated by content hash; (2) SkillHub — 100 curated marketplace skills with editorial review; (3) Community — 620 skills shared on developer forums and social platforms, with full statistics deferred to Appendix C. For description quality, the chunk states all descriptions and bodies are tokenized with the `cl100k_base` tokenizer with distributions in Figure 1, and that the description is the primary routing signal matched against user requests.

## Body content distribution (Table I)
Table I, Distribution of content types across skill bodies, is reproduced exactly as:

| Core Rule | Background | Example | Template | Redundant |
|---|---|---|---|---|
| 5,817 | 6,156 | 1,948 | 1,141 | 45 |
| 38.5% | 40.7% | 12.9% | 7.6% | 0.3% |

Verbatim anchor quotes: "over 60% of the content consists of non-actionable background or examples", "26.4% of skills lack descriptions entirely, breaking the routing mechanism and forcing agents to evaluate bodies blindly", "removing non-essential content reduces distraction in the context window", and "maintaining an 86.0% pass rate on task-based evaluations and a 100% pass rate on SkillsBench".

**Covers:** paper context and empirical study setup (Sections I–III setup; Table I; Figure 1 distributions)
