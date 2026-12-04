> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benchmark Construction: We Build the Benchmark
**In one sentence:** The benchmark is built from SkillsBench expert-curated mappings by filtering 87 tasks to 75 core queries (24 single-skill, 51 multi-skill) evaluated against an ~80K-skill pool with Easy (78,361) and Hard (79,141, adding 780 LLM-generated distractors) tiers whose results are averaged.
## Key points
- The benchmark is built from SkillsBench (Li et al., 2026b), which provides expert-curated task–skill mappings rather than weakly inferred labels.
- Starting from 87 SkillsBench tasks, 12 generic-only cases whose labels contain only file-type skills (e.g., pdf or xlsx) are excluded, retaining 75 core queries: 24 single-skill and 51 multi-skill.
- Evaluation uses an ~80K-skill pool assembled from SkillsBench skills plus a large open-source skill collection spanning 51 categories, drawn from Claude Skill Registry Core (Majiayu000, 2026).
- Two robustness tiers are reported: Easy with 78,361 candidate skills, and Hard with 79,141 candidates after adding 780 LLM-generated distractor skills that are topically related but functionally distinct.
- All main results average Easy and Hard; the Hard additions are a controlled stress test rather than an estimate of synthetic-skill prevalence.
- The 780 Hard distractors are generated with three strategies: same domain but different problem, same technology but different use, and an over-generalized capability.
- The 75 core queries span 55 application domains across eight super-categories, with no single super-category exceeding 17%, targeting large registries with heavy overlap common in community ecosystems and internal tool catalogs.
---
## Benchmark construction
**Covers:** SkillBench benchmark construction method

Built from SkillsBench (Li et al., 2026b):

> "Benchmark construction. We build the benchmark from SkillsBench (Li et al., 2026b), which provides expert-curated task–skill mappings."

| Item | Value |
|---|---|
| Starting SkillsBench tasks | 87 |
| Excluded generic-only cases (labels contain only file-type skills, e.g., pdf or xlsx) | 12 |
| Retained core queries | 75 (24 single-skill and 51 multi-skill) |
| Skill pool source | SkillsBench skills plus large open-source collection spanning 51 categories, from Claude Skill Registry Core (Majiayu000, 2026) |
| Easy tier candidates | 78,361 |
| Hard tier candidates | 79,141 (Easy + 780 LLM-generated distractors) |
| Hard distractor property | Topically related but functionally distinct |
| Main-result aggregation | Average of Easy and Hard |

Hard-distractor generation strategies (all three stated in chunk):

1. Same domain but different problem
2. Same technology but different use
3. An over-generalized capability

Appendix routing stated in chunk: Appendix A reports the exact core-query selection protocol and a metadata audit of the pool, while Appendix B details distractor generation.

## Benchmark credibility and scope
**Covers:** SkillBench benchmark construction method

- SkillsBench provides expert-curated task–skill mappings rather than weakly inferred labels.
- The Easy/Hard split isolates two failure modes: standard large-pool retrieval in Easy, and confusion among functionally close but incorrect alternatives in Hard.
- Table 1 (cited in chunk) illustrates this design: Hard distractors are same-domain, same-technology, or over-generalized alternatives that remain superficially plausible but fail the required function.
- Verbatim scope claim: Hard distractors "serve as a targeted stress test for function-level confusion rather than an estimate of distractor prevalence in natural repositories."
- Coverage: 75 core queries span 55 application domains across eight super-categories, with no single super-category exceeding 17% (Appendix A).
- Practical target stated in chunk: "large skill registries with heavy overlap, common in community ecosystems and internal tool catalogs."

## Spillover contained in this chunk file (§3–§4 lead-in)
**Covers:** SkillBench benchmark construction method (note on chunk-file spillover)

The chunk file also contains the lead-in to Section 3 ("What signals drive skill selection?") and Section 4 ("SkillRouter: a compact body-aware routing recipe"), which are covered in full by their own chunk pages; only the benchmark-relevant framing is noted here:

- Current agent frameworks typically expose only a skill's name and description, implicitly assuming metadata is sufficient; the chunk tests this with `nd` (name+description only) versus `all-field` (name+description plus body prefix) on the main benchmark Easy/Hard average.
- Figure 1 (in chunk) reports body-removal Hit@1 drops: Qwen3-Emb-0.6B from 56.0% to 18.7%, Qwen3-Emb-8B from 64.0% to 25.3%, and Qwen3-Emb-8B × Qwen3-Rank-8B from 68.0% to 24.0%.
- Figure 2 (in chunk) summarizes the SkillRouter pipeline: bi-encoder retrieves top-20 from the ~80K pool, then a cross-encoder reranks using all skill fields; primary configuration is 0.6B + 0.6B = 1.2B parameters total.
- Bi-encoder training noted in chunk: fine-tuned Qwen3-Emb-0.6B on 37,979 synthetic (query, skill) pairs, with benchmark-labeled skills excluded from supervision; hard negatives are 10 per query (4 semantic neighbors + 3 BM25 lexical + 2 same-category taxonomy + 1 random different-category).

**Covers:** SkillBench benchmark construction method
